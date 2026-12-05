"""A tiny timber-framing layer on top of build123d.

Every physical item is a `Piece` with a local frame whose X axis runs along
the length of the piece. That lets us report true lengths for sloped members
and detect angled / notched ends for the cut list.
"""

from __future__ import annotations

import math
from collections import Counter, defaultdict
from contextlib import contextmanager
from dataclasses import dataclass, field

from build123d import (
    Align,
    Box,
    Color,
    Compound,
    Cylinder,
    Keep,
    Location,
    Plane,
    Shape,
    Vector,
    split,
)

COLORS = {
    "concrete": "#9e9e9e",
    "steel": "#4a4a4a",
    "timber": "#d9b382",
    "treated": "#9bae7a",  # pressure treated (sill, joists)
    "sheet": "#e6cf9c",
    "roofing": "#5b6770",
    "membrane": "#2b2b2b",
    "soil": "#5d7a2e",
    "gravel": "#b8b2a6",
    "metal": "#a9b0b5",
    "label": "#d62728",
    "door": "#e8d9a8",
    "hardwood": "#8b5a2b",
    "glass": ("#a8d8ea", 0.4),
    "ground": ("#5c3a1e", 0.25),
}


@dataclass
class Piece:
    name: str
    group: str
    material: str
    section: tuple[float, ...]  # timber: (w, h); sheet: (thickness,)
    shape: Shape
    frame: Location  # local frame; X along the piece
    note: str = ""

    @property
    def local_bbox(self):
        return self.shape.moved(self.frame.inverse()).bounding_box()

    @property
    def length(self) -> float:
        return self.local_bbox.size.X

    @property
    def is_square_cut(self) -> bool:
        """True when the piece is a plain rectangular prism."""
        s = self.local_bbox.size
        return math.isclose(self.shape.volume, s.X * s.Y * s.Z, rel_tol=1e-4)

    def cut(self, *others: Shape) -> "Piece":
        for o in others:
            self.shape = self.shape - o
        return self

    def trim(self, plane: Plane, keep: Keep = Keep.BOTTOM) -> "Piece":
        """Cut the piece with a plane, keeping the side behind/in front of it."""
        self.shape = split(self.shape, bisect_by=plane, keep=keep)
        return self


def _frame(p0: Vector, p1: Vector, up: Vector) -> Location:
    x = (p1 - p0).normalized()
    z = up - x * up.dot(x)
    if z.length < 1e-9:
        raise ValueError("up hint is parallel to the member")
    return Location(Plane(origin=p0, x_dir=x, z_dir=z.normalized()))


@dataclass
class Model:
    pieces: list[Piece] = field(default_factory=list)
    _loc: Location = field(default_factory=Location)
    _counters: Counter = field(default_factory=Counter)
    warnings: list[str] = field(default_factory=list)

    # ---- placement ------------------------------------------------------
    @contextmanager
    def at(self, loc: Location):
        """Build pieces in a local coordinate system (e.g. a wall's)."""
        prev = self._loc
        self._loc = prev * loc
        try:
            yield
        finally:
            self._loc = prev

    def _name(self, group: str, name: str | None) -> str:
        if name:
            return name
        self._counters[group] += 1
        return f"{group}-{self._counters[group]:02d}"

    # ---- builders -------------------------------------------------------
    def stick(
        self,
        group: str,
        p0,
        p1,
        section: tuple[float, float],
        up=(0, 0, 1),
        *,
        align_y: Align = Align.CENTER,
        align_z: Align = Align.CENTER,
        material: str = "timber",
        name: str | None = None,
        note: str = "",
        trims: list[tuple[Plane, Keep]] = (),
        extend: float = 0,
    ) -> Piece:
        """A prismatic member from p0 to p1.

        section = (w, h): w is measured along local Y, h along local Z, where
        local Z is `up` made perpendicular to the member axis. `align_y` /
        `align_z` say where the p0-p1 line sits in the cross-section
        (MIN = on the -Y / bottom face, CENTER, MAX).

        `trims` are (plane, keep) pairs in the current frame's coordinates,
        used for plumb cuts, sloped tops etc. `extend` lengthens the raw
        member at both ends before trimming.
        """
        p0, p1, up = Vector(p0), Vector(p1), Vector(up)
        w, h = section
        local = _frame(p0, p1, up)
        box = Location((-extend, 0, 0)) * Box(
            (p1 - p0).length + 2 * extend, w, h, align=(Align.MIN, align_y, align_z)
        )
        shape = local * box
        for plane, keep in trims:
            shape = split(shape, bisect_by=plane, keep=keep)
        frame = self._loc * local
        piece = Piece(
            self._name(group, name), group, material, (w, h), self._loc * shape, frame, note
        )
        self.pieces.append(piece)
        return piece

    def block(self, group, x0, x1, y0, y1, z0, z1, axis: str | None = None, **kw) -> Piece:
        """Axis-aligned (in the current frame) timber running along `axis`
        ("x", "y" or "z"; default: the longest side)."""
        dims = {"x": x1 - x0, "y": y1 - y0, "z": z1 - z0}
        axis = axis or max(dims, key=dims.get)
        if axis == "x":
            p0, p1, up = (x0, (y0 + y1) / 2, z0), (x1, (y0 + y1) / 2, z0), (0, 0, 1)
            sec = (dims["y"], dims["z"])
            kw.setdefault("align_z", Align.MIN)
        elif axis == "y":
            p0, p1, up = ((x0 + x1) / 2, y0, z0), ((x0 + x1) / 2, y1, z0), (0, 0, 1)
            sec = (dims["x"], dims["z"])
            kw.setdefault("align_z", Align.MIN)
        else:
            p0, p1, up = (x0, (y0 + y1) / 2, z0), (x0, (y0 + y1) / 2, z1), (1, 0, 0)
            sec = (dims["y"], dims["x"])
            kw.setdefault("align_z", Align.MIN)
        return self.stick(group, p0, p1, sec, up, **kw)

    def sheet(self, group, x0, x1, y0, y1, z0, t, material="sheet", **kw) -> Piece:
        """A flat panel lying in the current frame's XY plane."""
        frame = self._loc * Location((x0, y0, z0))
        box = Box(x1 - x0, y1 - y0, t, align=(Align.MIN,) * 3)
        piece = Piece(self._name(group, kw.get("name")), group, material, (t,), frame * box, frame)
        self.pieces.append(piece)
        return piece

    def solid(self, group, shape: Shape, material, name=None, note="") -> Piece:
        frame = self._loc
        piece = Piece(self._name(group, name), group, material, (), frame * shape, frame, note)
        self.pieces.append(piece)
        return piece

    def cylinder(self, group, x, y, z0, z1, d, material, **kw) -> Piece:
        cyl = Cylinder(d / 2, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        return self.solid(group, Location((x, y, z0)) * cyl, material, **kw)

    # ---- queries --------------------------------------------------------
    def group(self, prefix: str) -> list[Piece]:
        return [p for p in self.pieces if p.group.startswith(prefix)]

    def to_compound(self) -> Compound:
        groups = defaultdict(list)
        for p in self.pieces:
            s = p.shape
            s.label = p.name
            c = COLORS.get(p.material, "#cccccc")
            s.color = Color(*c) if isinstance(c, tuple) else Color(c)
            groups[p.group.split("/")[0]].append(s)
        children = []
        for g, shapes in groups.items():
            c = Compound(children=shapes)
            c.label = g
            children.append(c)
        top = Compound(children=children)
        top.label = "shed"
        return top
