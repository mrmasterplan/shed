"""Bought door units, modelled in a wall's local frame (s along the wall from
the left end seen from outside, t into the building from the outer face of the
framing, z up).

Dimensions for the BYKO / Palmako double door (VNR 0114066) come from the
product page and its build-up drawing. The window size and position were
scaled from the product photo, taking the frame width of 1470 as scale.
"""

from __future__ import annotations

from build123d import Align, Box, Cylinder, Location, Shape

from .timber import Model

MIN3 = (Align.MIN,) * 3


def _box(s0, s1, t0, t1, z0, z1) -> Shape:
    return Location((s0, t0, z0)) * Box(s1 - s0, t1 - t0, z1 - z0, align=MIN3)


# BYKO / Palmako double door, frame 1470 x 1970, rough opening 1500 x 2000
FRAME_W, FRAME_H = 1470, 1970
FRAME = (44, 105)  # glulam frame: face width x depth
THRESHOLD = (28, 95)  # hardwood: height x depth
LEAF_T = 60  # 10 ply + 40 EPS + 10 ply
GAP = 3  # around and between the leaves
WINDOW = (415, 650)  # w x h, scaled from the photo
WINDOW_TOP = 225  # from the top of the frame, scaled from the photo
PANES = (2, 3)  # columns x rows
BAR = 20  # glazing bar width
HANDLE_Z = 1030  # above the bottom of the frame, scaled from the photo


def byko_double_door(m: Model, group: str, a: float, b: float, z0: float,
                     t_out: float = -10, open_deg: tuple[float, float] = (0, 0)):
    """Place the door in the rough opening s = a..b, frame bottom at z0.

    t_out is the outer face of the frame (negative = proud of the framing,
    into the cladding zone). open_deg = (left leaf, right leaf) as seen from
    outside; the door opens outwards and the right leaf is the active one.
    """
    fw, fd = FRAME
    s0 = (a + b) / 2 - FRAME_W / 2
    s1 = s0 + FRAME_W
    z1 = z0 + FRAME_H
    t_in = t_out + fd

    # frame: jambs, head, threshold
    m.solid(group, _box(s0, s0 + fw, t_out, t_in, z0, z1), "door", name="door-jamb-left")
    m.solid(group, _box(s1 - fw, s1, t_out, t_in, z0, z1), "door", name="door-jamb-right")
    m.solid(group, _box(s0 + fw, s1 - fw, t_out, t_in, z1 - fw, z1), "door", name="door-head")
    th, tdepth = THRESHOLD
    m.solid(group, _box(s0 + fw, s1 - fw, t_out, t_out + tdepth, z0, z0 + th), "hardwood",
            name="door-threshold")

    # leaves
    lz0, lz1 = z0 + th + GAP, z1 - fw - GAP
    inner0, inner1 = s0 + fw + GAP, s1 - fw - GAP
    leaf_w = (inner1 - inner0 - GAP) / 2
    leaves = [("left", inner0, inner0 + leaf_w, inner0, -1),
              ("right", inner1 - leaf_w, inner1, inner1, +1)]
    for (side, l0, l1, hinge_s, sign), angle in zip(leaves, open_deg):
        # rotate about the hinge line on the outer face; positive angle = outwards
        swing = (Location((hinge_s, t_out, 0)) * Location((0, 0, 0), (0, 0, sign * angle))
                 * Location((-hinge_s, -t_out, 0)))
        lt0, lt1 = t_out, t_out + LEAF_T
        ww, wh = WINDOW
        wc = (l0 + l1) / 2
        wz1 = z1 - WINDOW_TOP
        wz0 = wz1 - wh
        hole = _box(wc - ww / 2, wc + ww / 2, lt0 - 1, lt1 + 1, wz0, wz1)
        leaf = _box(l0, l1, lt0, lt1, lz0, lz1) - hole
        m.solid(group, swing * leaf, "door", name=f"door-leaf-{side}")
        glass = _box(wc - ww / 2, wc + ww / 2, lt0 + 28, lt0 + 32, wz0, wz1)
        m.solid(group, swing * glass, "glass", name=f"door-glass-{side}")
        cols, rows = PANES
        bars = None
        for i in range(1, cols):
            x = wc - ww / 2 + i * ww / cols
            bar = _box(x - BAR / 2, x + BAR / 2, lt0 + 10, lt1 - 10, wz0, wz1)
            bars = bar if bars is None else bars + bar
        for j in range(1, rows):
            z = wz0 + j * wh / rows
            bar = _box(wc - ww / 2, wc + ww / 2, lt0 + 10, lt1 - 10, z - BAR / 2, z + BAR / 2)
            bars = bar if bars is None else bars + bar
        if bars is not None:
            m.solid(group, swing * bars, "door", name=f"door-bars-{side}")
        # hinges: three on the outer face at the hinge edge
        for hz in (lz0 + 150, lz0 + (lz1 - lz0) * 0.62, lz1 - 150):
            hs = hinge_s if sign < 0 else hinge_s - 84
            m.solid(group, swing * _box(hs, hs + 84, lt0 - 5, lt0, hz - 57, hz + 57), "steel",
                    name=None)
        if side == "right":  # handle + cylinder near the meeting edge, both faces
            hs = l0 + 60
            hz = z0 + HANDLE_Z
            for tface, d in ((lt0, -1), (lt1, +1)):
                # rose: 12 mm proud of the face; lever: 18 mm beyond that
                t_a, t_b = sorted((tface, tface + d * 12))
                rose = (Location((hs, t_a, hz), (-90, 0, 0))
                        * Cylinder(25, t_b - t_a, align=(Align.CENTER, Align.CENTER, Align.MIN)))
                l_a, l_b = sorted((tface + d * 12, tface + d * 30))
                lever = _box(hs - 9, hs + 130, l_a, l_b, hz - 9, hz + 9)
                m.solid(group, swing * (rose + lever), "steel", name=None)


# Genua / RODA top-hung window 550 x 550 (BAUHAUS 1008583): pine D56 profile,
# 24 mm double glazing, opens outwards. Face widths scaled from the photo.
WIN_SIZE = 550
WIN_DEPTH = 56
WIN_FRAME = 55  # frame face width
WIN_SASH = 50  # sash face width
WIN_GLASS = 24


def genua_window(m: Model, group: str, a: float, b: float, z0: float, z1: float,
                 t_out: float = -10, open_deg: float = 0):
    """Window centred in the rough opening s = a..b, z = z0..z1.

    The sash is hinged at the top on the outer face; open_deg swings it out.
    """
    sc, zc = (a + b) / 2, (z0 + z1) / 2
    h = WIN_SIZE / 2
    s0, s1, f0, f1 = sc - h, sc + h, zc - h, zc + h
    t_in = t_out + WIN_DEPTH
    fw = WIN_FRAME
    frame = _box(s0, s1, t_out, t_in, f0, f1) - _box(s0 + fw, s1 - fw, t_out - 1, t_in + 1,
                                                    f0 + fw, f1 - fw)
    name = group.split("/")[-1]
    m.solid(group, frame, "door", name=f"{name}-frame")
    # sash in the frame opening, flush with the outer face
    q0, q1, r0, r1 = s0 + fw + 2, s1 - fw - 2, f0 + fw + 2, f1 - fw - 2
    swing = (Location((0, t_out, r1)) * Location((0, 0, 0), (-open_deg, 0, 0))
             * Location((0, -t_out, -r1)))
    sw = WIN_SASH
    sash = _box(q0, q1, t_out, t_out + 45, r0, r1) - _box(q0 + sw, q1 - sw, t_out - 1,
                                                          t_out + 46, r0 + sw, r1 - sw)
    m.solid(group, swing * sash, "door", name=f"{name}-sash")
    glass = _box(q0 + sw - 10, q1 - sw + 10, t_out + 10, t_out + 10 + WIN_GLASS,
                 r0 + sw - 10, r1 - sw + 10)
    m.solid(group, swing * glass, "glass", name=f"{name}-glass")
