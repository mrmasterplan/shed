"""Builds the shed, piece by piece. See params.py for the coordinate system."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable

from build123d import (
    Align, Box, Cylinder, Face, FontStyle, Keep, Location, Plane, Rot, Shell, Text, Vector, Wire,
    extrude, split,
)

from . import params as P
from .doors import byko_double_door, genua_window
from .site import tubes
from .timber import Model

T = P.STUD[1]  # wall thickness (framing)
PLY = P.STUD[0]  # thickness of one 45 mm ply


# --------------------------------------------------------------------------
# Derived geometry
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class Geometry:
    deck_top: float  # top of floor deck
    tan: float
    cos: float
    y_start: float  # rafter tail (front, plumb cut)
    y_end: float  # rafter top end (back, plumb cut)
    z0: float  # rafter underside at y = 0

    def z_under(self, y: float) -> float:
        """Underside of the rafters at global y."""
        return self.z0 + y * self.tan

    @property
    def birdsmouth(self) -> float:
        return T * self.tan

    @property
    def front_top(self) -> float:  # top of front wall plates (global z)
        return self.z_under(0) + self.birdsmouth

    @property
    def back_top(self) -> float:
        return self.z_under(P.WIDTH - T) + self.birdsmouth


def geometry() -> Geometry:
    th = math.radians(P.ROOF_PITCH)
    tan, cos = math.tan(th), math.cos(th)
    deck_top = P.SILL[1] + P.FLOOR_SHEET[2]
    y_start, y_end = -P.EAVE_OVERHANG, P.WIDTH + P.BACK_OVERHANG
    above_rafter = P.ROOF_DECK_SHEET[2] + P.GREEN_ROOF_BUILDUP
    # highest point = the cap flashing on the top back corner of the roof edge
    top = P.HEIGHT_REF_Z + P.HEIGHT_LIMIT - P.FLASHING_T
    z0 = top - (y_end * tan + P.RAFTER[1] / cos + above_rafter * cos)
    return Geometry(deck_top, tan, cos, y_start, y_end, z0)


def layout(start: float, end: float, spacing: float, origin: float = 0.0) -> list[float]:
    """Centre lines on a regular grid (origin + k*spacing) strictly inside (start, end)."""
    k = math.floor((start - origin) / spacing) + 1
    out = []
    while (c := origin + k * spacing) < end:
        out.append(c)
        k += 1
    return out


def tiles(x0, x1, y0, y1, L, W, stagger=True):
    """Rectangles covering [x0,x1]x[y0,y1] with sheets of L x W, rows along x."""
    out = []
    row, y = 0, y0
    while y < y1 - 1:
        off = (L / 2) if (stagger and row % 2) else 0
        x = x0 - off
        while x < x1 - 1:
            a, b = max(x, x0), min(x + L, x1)
            if b - a > 1:
                out.append((a, b, y, min(y + W, y1)))
            x += L
        y += W
        row += 1
    return out


# --------------------------------------------------------------------------
# Foundation & floor
# --------------------------------------------------------------------------
def tube_number(i: int, j: int) -> int:
    """Site numbering of the sonotubes (used when digging and casting).

    i: index along X (0 = west/left end), j: index along Y (0 = front/south).
    Tube 1 is front-right (south-east). Numbers run front to back within each
    line of three, and the lines go from right (east) to left (west), so
    tube 3 is back-right and tube 15 is back-left (north-west).
    """
    return (P.ROD_COLS - 1 - i) * P.ROD_ROWS + j + 1


def rod_positions():
    """Yield (number, x, y) for every rod / sonotube, in site-number order."""
    pts = []
    for j in range(P.ROD_ROWS):
        y = P.SILL[0] / 2 + j * P.ROD_SPAN_Y / (P.ROD_ROWS - 1)
        for i in range(P.ROD_COLS):
            x = P.ROD_X0 + i * P.ROD_SPAN_X / (P.ROD_COLS - 1)
            pts.append((tube_number(i, j), x, y))
    return sorted(pts)


def foundation(m: Model):
    measured = tubes()
    for n, x, y in rod_positions():
        t = measured[n]
        m.cylinder("foundation/sonotube", x, y, t.bottom, t.top, P.SONOTUBE_DIAMETER,
                   "concrete", name=f"tube-{n:02d}",
                   note=f"rock {t.bottom:.0f}, ground {t.ground:.0f}, top {t.top:.0f}")
        m.cylinder("foundation/rod", x, y, t.bottom, P.ROD_STICKOUT, P.ROD_DIAMETER,
                   "steel", name=f"rod-{n:02d}")
        # number on top of the tube, readable from the front (south)
        label = extrude(Text(str(n), 110, font_style=FontStyle.BOLD), 10)
        m.solid("labels/tube", Location((x, y, t.top)) * label, "label", name=f"label-{n:02d}")


def ground_plane() -> tuple[float, float, float]:
    """Least-squares plane z = a + b*x + c*y through the ground level at all tubes."""
    import numpy as np

    measured = tubes()
    pts = [(x, y, measured[n].ground) for n, x, y in rod_positions()]
    A = np.array([(1, x, y) for x, y, _ in pts])
    z = np.array([z for *_, z in pts])
    a, b, c = np.linalg.lstsq(A, z, rcond=None)[0]
    return float(a), float(b), float(c)


def ground(m: Model):
    """Transparent terrain through the measured ground level at each tube.

    The tubes form a regular grid, so the surface is triangulated over that
    grid. It is extended by GROUND_MARGIN on every side; the heights on that
    outer edge come from the best-fit plane through all the tube readings.
    """
    measured = tubes()
    pos = {n: (x, y) for n, x, y in rod_positions()}
    xs = sorted({x for x, _ in pos.values()})
    ys = sorted({y for _, y in pos.values()})
    z = {pos[n]: t.ground for n, t in measured.items()}
    gx = [xs[0] - P.GROUND_MARGIN] + xs + [xs[-1] + P.GROUND_MARGIN]
    gy = [ys[0] - P.GROUND_MARGIN] + ys + [ys[-1] + P.GROUND_MARGIN]
    pa, pb, pc = ground_plane()

    def pt(i, j):
        x, y = gx[i], gy[j]
        if (x, y) in z:
            return (x, y, z[(x, y)])
        return (x, y, pa + pb * x + pc * y)

    faces = []
    for i in range(len(gx) - 1):
        for j in range(len(gy) - 1):
            a, b, c, d = pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)
            faces.append(Face(Wire.make_polygon([a, b, c], close=True)))
            faces.append(Face(Wire.make_polygon([a, c, d], close=True)))
    m.solid("ground/surface", Shell(faces), "ground", name="ground")


def floor(m: Model, g: Geometry):
    w, h = P.SILL
    rows = sorted({y for _, _, y in rod_positions()})
    for y in rows:
        m.block("floor/sill", 0, P.LENGTH, y - w / 2, y + w / 2, 0, h, material="treated",
                note=f"drill Ø{P.ROD_DIAMETER + 2} at rods, counterbore for washer+nut")
    # threshold beam under the west ends of the sills, on tubes 13-15
    tw, th = P.THRESHOLD_BEAM
    xw = P.ROD_X0
    m.block("floor/threshold-beam", xw - tw / 2, xw + tw / 2, 0, P.THRESHOLD_LENGTH, -th, 0,
            axis="y", material="treated", name="threshold-beam",
            note=f"under the sills across tubes 13-15; drill Ø{P.ROD_DIAMETER + 2} at rods")
    jt, jh = P.JOIST
    west = P.WEST_END_JOISTS * jt
    east = P.LENGTH - P.EAST_END_JOISTS * jt
    xs = [c - jt / 2 for c in layout(west, east, P.JOIST_SPACING)]
    for ya, yb in zip(rows, rows[1:]):
        for k in range(P.WEST_END_JOISTS):
            note = ("west end: on the threshold beam, 5 mm packers" if k < 2 else
                    "west end: screwed to the doubled joists, 10 mm on the threshold beam")
            m.block("floor/joist", k * jt, (k + 1) * jt, ya + w / 2, yb - w / 2, h - jh, h,
                    material="treated", note=note)
        for x in xs:
            m.block("floor/joist", x, x + jt, ya + w / 2, yb - w / 2, h - jh, h, material="treated",
                    note="joist hangers both ends")
        for k in range(P.EAST_END_JOISTS):
            m.block("floor/joist", east + k * jt, east + (k + 1) * jt, ya + w / 2, yb - w / 2,
                    h - jh, h, material="treated",
                    note="east end: plies screwed together, triple-width hangers")
    # ledgers for the deck edge on the inside of the front and back sills,
    # between the joists
    lw, lh = P.DECK_LEDGER
    joists = [(0, west)] + [(x, x + jt) for x in xs] + [(east, P.LENGTH)]
    for y0, y1 in ((w, w + lw), (P.WIDTH - w - lw, P.WIDTH - w)):
        for (_, a), (b, _) in zip(joists, joists[1:]):
            m.block("floor/ledger", a, b, y0, y1, h - lh, h, axis="x", material="treated",
                    note="deck edge bearing; cut to clear the joist hangers")
    # The deck is laid last, between the walls. It is tiled on the full-frame
    # 610 grid and clipped to the inside, so sheet ends still land on joists.
    for a, b, c, d in tiles(0, P.LENGTH, 0, P.WIDTH, *P.FLOOR_SHEET[:2]):
        a, b, c, d = max(a, T), min(b, P.LENGTH - T), max(c, T), min(d, P.WIDTH - T)
        if b - a > 1 and d - c > 1:
            m.sheet("floor/deck", a, b, c, d, h, P.FLOOR_SHEET[2])


# --------------------------------------------------------------------------
# Walls
# --------------------------------------------------------------------------
@dataclass
class Wall:
    name: str
    origin: tuple[float, float]
    direction: tuple[float, float]
    length: float
    top: Callable[[float], float]  # local s -> top of top plates (global z)

    @property
    def loc(self) -> Location:
        ox, oy = self.origin
        dx, dy = self.direction
        return Location(Plane(origin=(ox, oy, 0), x_dir=(dx, dy, 0), z_dir=(0, 0, 1)))


def walls(g: Geometry) -> list[Wall]:
    L, W = P.LENGTH, P.WIDTH
    return [
        Wall("front", (0, 0), (1, 0), L, lambda s: g.front_top),
        Wall("right", (L, T), (0, 1), W - 2 * T, lambda s: g.z_under(T + s)),
        Wall("back", (L, W), (-1, 0), L, lambda s: g.back_top),
        Wall("left", (0, W - T), (0, -1), W - 2 * T, lambda s: g.z_under(W - T - s)),
    ]


def wall(m: Model, w: Wall, g: Geometry):
    """German-style wall: posts at corners and openings, full-height diagonal
    braces (brace pairs in narrow bays), a few intermediate studs."""
    grp = f"wall-{w.name}"
    L = w.length
    z_bot = P.SILL[1]  # the walls stand on the sill beams; the deck goes in later
    zb = z_bot + PLY  # top of the bottom plate
    slope = (w.top(L) - w.top(0)) / L
    vplate = PLY * math.sqrt(1 + slope**2)  # vertical thickness of one sloped plate
    n_plates = P.TOP_PLATES_BY_WALL.get(w.name, P.TOP_PLATES)
    PW = P.POST[0]
    BW = P.BRACE[0]
    long_wall = w.name in ("front", "back")

    def under_plates(s: float) -> float:
        return w.top(s) - n_plates * vplate

    top_plane = Plane(origin=(0, 0, under_plates(0)), z_dir=(-slope, 0, 1))
    trim_top = [(top_plane, Keep.BOTTOM)]

    def vertical(s0, width, z0, z1, part, trims=()):
        """Vertical member s0..s0+width from z0 to z1 (inf = up to the plates)."""
        lo, hi = sorted((under_plates(s0), under_plates(s0 + width)))
        trims = list(trims)
        if z1 >= lo - 1e-6:
            z1 = hi
            if hi - lo > 1e-6:
                trims += trim_top
        if z1 - z0 < 30:
            return None
        return m.block(f"{grp}/{part}", s0, s0 + width, 0, T, z0, z1, axis="z", trims=trims)

    def s_plane(s, keep):  # vertical plane at s, normal +s
        return (Plane(origin=(s, 0, 0), z_dir=(1, 0, 0)), keep)

    braces = []  # (foot (s,z), head (s,z)) centre lines, for cutting studs

    def brace(foot, head, s_lo, s_hi, part, trims=()):
        """Brace from foot to head, trimmed to the bay s_lo..s_hi and between plates."""
        (sf, zf), (sh, zh) = foot, head
        m.stick(f"{grp}/{part}", (sf, T / 2, zf), (sh, T / 2, zh), (T, BW),
                extend=BW * 2,
                trims=[s_plane(s_lo, Keep.TOP), s_plane(s_hi, Keep.BOTTOM),
                       (Plane(origin=(0, 0, zb), z_dir=(0, 0, 1)), Keep.TOP)] + trim_top
                + list(trims))
        braces.append(((sf, zf), (sh, zh)))

    with m.at(w.loc):
        openings = [o for o in P.OPENINGS if o.wall == w.name]
        # occupied intervals along the wall: (s0, s1, kind)
        members: list[tuple[float, float, str]] = []
        gaps: list[tuple[float, float]] = []  # opening widths (not bays)
        cut_bottom = []
        for o in openings:
            a, b = o.pos - o.width / 2, o.pos + o.width / 2
            if a - PW < -1e-6 or b + PW > L + 1e-6:
                m.warnings.append(f"{o.name}: does not fit in the {w.name} wall with its posts")
            ro_bot = (P.SILL[1] if o.floor_cut else g.deck_top) + o.sill
            ro_top = ro_bot + o.height
            members += [(a - PW, a, "post"), (b, b + PW, "post")]
            gaps.append((a, b))
            if o.unit == "byko-double":
                byko_double_door(m, "door", a, b, ro_bot, open_deg=P.DOOR_OPEN)
            elif o.unit == "genua-550":
                genua_window(m, f"window/{o.name.replace(' ', '-')}", a, b, ro_bot, ro_top,
                             open_deg=P.WINDOW_OPEN)
            room = min(under_plates(a), under_plates(b)) - ro_top
            if o.header:
                hdr_h = P.HEADER[1]
                if room < hdr_h:
                    m.warnings.append(f"{o.name}: only {room:.0f} mm above the opening, "
                                      f"header needs {hdr_h}")
                for k in range(P.HEADER_PLIES):
                    m.block(f"{grp}/header", a, b, k * PLY, (k + 1) * PLY, ro_top, ro_top + hdr_h,
                            trims=trim_top if abs(slope) > 1e-9 else ())
                vertical(a + (b - a) / 2 - PLY / 2, PLY, ro_top + hdr_h, math.inf, "cripple")
            elif room < 0:
                m.warnings.append(f"{o.name}: {-room:.0f} mm too high for the {w.name} wall")
            else:
                # No header: a level board laid flat on top of the opening,
                # so the sheathing above the opening has something to be
                # screwed to. Where it would hit the sloped top plate, its top
                # is cut to the slope.
                hb = P.HEAD_BOARD[0]
                taper = [s for s in (a, b) if under_plates(s) - ro_top < hb]
                note = "level; top cut to the plate slope at the low end" if taper else ""
                m.block(f"{grp}/head-board", a, b, 0, T, ro_top, ro_top + hb, axis="x",
                        trims=trim_top if taper else (), note=note)
            if o.sill:
                m.block(f"{grp}/sill", a, b, 0, T, ro_bot - PLY, ro_bot, axis="x")
            else:
                cut_bottom.append((a, b))

        # wall ends: posts on the long walls; nailer studs on the gable walls
        # unless an opening post already sits there
        end_w = PW if long_wall else PLY
        for s0, s1 in ((0, end_w), (L - end_w, L)):
            if not any(a < s1 and s0 < b for a, b, _ in members):
                members.append((s0, s1, "post" if long_wall else "stud"))
        members.sort()

        # clear bays between members (excluding the openings themselves)
        bays = []
        for (a0, a1, _), (b0, b1, _) in zip(members, members[1:]):
            if b0 - a1 < 1 or any(abs(a1 - ga) < 1 and abs(b0 - gb) < 1 for ga, gb in gaps):
                continue
            if b0 - a1 > P.BRACE_MAX_BAY:  # split with a post in the middle
                mid = (a1 + b0) / 2
                members.append((mid - PW / 2, mid + PW / 2, "post"))
                bays += [(a1, mid - PW / 2), (mid + PW / 2, b0)]
            else:
                bays.append((a1, b0))

        for s0, s1, kind in members:
            vertical(s0, s1 - s0, zb, math.inf, kind)

        # braces
        studs = []  # intermediate stud positions (s0)
        for lo, hi in bays:
            width = hi - lo
            n = math.ceil(width / P.STUD_MAX_SPACING) - 1
            studs += [lo + width * (k + 1) / (n + 1) - PLY / 2 for k in range(n)]
            # head at the end of the bay nearer to the end of the wall
            head_s, foot_s = (lo, hi) if (lo + hi) / 2 < L / 2 else (hi, lo)
            height = under_plates(head_s) - zb
            if math.degrees(math.atan2(height, width)) <= P.BRACE_MAX_ANGLE:
                brace((foot_s, zb), (head_s, under_plates(head_s)), lo, hi, "brace")
            else:
                # Narrow bay: a pair of braces from the foot and the head of
                # the post at the wall-end side, meeting halfway up the post on
                # the other side (as in the Helden der Werkstatt plan). They
                # are cut to meet on a horizontal line at the post.
                s_meet = foot_s
                z_meet = (zb + under_plates(s_meet)) / 2
                mitre = Plane(origin=(0, 0, z_meet), z_dir=(0, 0, 1))
                brace((head_s, zb), (s_meet, z_meet), lo, hi, "brace", [(mitre, Keep.BOTTOM)])
                brace((head_s, under_plates(head_s)), (s_meet, z_meet), lo, hi, "brace",
                      [(mitre, Keep.TOP)])

        # intermediate studs, cut around any brace that crosses them
        for s0 in studs:
            sc = s0 + PLY / 2
            crossing = [(f, h) for f, h in braces if min(f[0], h[0]) < sc < max(f[0], h[0])]
            if not crossing:
                vertical(s0, PLY, zb, math.inf, "stud")
                continue
            (sf, zf), (sh, zh) = crossing[0]
            k = (zh - zf) / (sh - sf)
            dz = BW / 2 * math.sqrt(1 + k * k)
            lower = Plane(origin=(sf, 0, zf - dz), z_dir=(-k, 0, 1))
            upper = Plane(origin=(sf, 0, zf + dz), z_dir=(-k, 0, 1))
            z_at = [zf + (s - sf) * k for s in (s0, s0 + PLY)]
            vertical(s0, PLY, zb, max(z_at) - dz, "stud", trims=[(lower, Keep.BOTTOM)])
            vertical(s0, PLY, min(z_at) + dz, math.inf, "stud", trims=[(upper, Keep.TOP)])

        # bottom plate, split at door openings
        s = 0.0
        for a, b in sorted(cut_bottom) + [(L, L)]:
            if a - s > 1:
                m.block(f"{grp}/bottom-plate", s, a, 0, T, z_bot, z_bot + PLY)
            s = b

        # top plates (sloped on gable walls), plumb cut at the ends
        ends = [s_plane(0, Keep.TOP), s_plane(L, Keep.BOTTOM)]
        for k in range(n_plates):
            dz = k * vplate
            m.stick(f"{grp}/top-plate", (0, T / 2, w.top(0) - dz), (L, T / 2, w.top(L) - dz),
                    (T, PLY), align_z=Align.MAX, extend=100, trims=ends)


# --------------------------------------------------------------------------
# Roof
# --------------------------------------------------------------------------
def roof(m: Model, g: Geometry):
    rt, rh = P.RAFTER
    big = 10_000
    # wall top plates as cutters for the birdsmouths
    seats = [
        Location((-big / 2, 0, g.front_top - big)) * Box(2 * big, T, big, align=(Align.MIN,) * 3),
        Location((-big / 2, P.WIDTH - T, g.back_top - big)) * Box(2 * big, T, big, align=(Align.MIN,) * 3),
    ]
    plumb = [(Plane(origin=(0, g.y_start, 0), z_dir=(0, 1, 0)), Keep.TOP),
             (Plane(origin=(0, g.y_end, 0), z_dir=(0, 1, 0)), Keep.BOTTOM)]
    x0 = -P.GABLE_OVERHANG
    xs = [0] + [c - rt / 2 for c in layout(rt, P.LENGTH - rt, P.RAFTER_SPACING, origin=x0)] + [P.LENGTH - rt]
    for x in xs:
        p0 = (x + rt / 2, g.y_start, g.z_under(g.y_start))
        p1 = (x + rt / 2, g.y_end, g.z_under(g.y_end))
        m.stick("roof/rafter", p0, p1, (rt, rh), align_z=Align.MIN, extend=200, trims=plumb,
                note=f"birdsmouth {g.birdsmouth:.0f} deep").cut(*seats)

    # sloped frame on top of the rafters: x along building, y up the slope
    slope_len = (g.y_end - g.y_start) / g.cos
    z_top = g.z_under(g.y_start) + rh / g.cos
    loc = Location((x0, g.y_start, z_top), (math.degrees(math.atan(g.tan)), 0, 0))
    Lr = P.LENGTH + 2 * P.GABLE_OVERHANG
    dt = P.ROOF_DECK_SHEET[2]
    ew, eh = P.ROOF_EDGE_WIDTH, P.GREEN_ROOF_BUILDUP
    with m.at(loc):
        for a, b, c, d in tiles(0, Lr, 0, slope_len, *P.ROOF_DECK_SHEET[:2]):
            m.sheet("roof/deck", a, b, c, d, 0, dt)
        # raised edge on the deck at the back (full length) and the gables
        # (from the eave up). Top level with the soil. No edge at the eave.
        m.block("roof/edge", 0, Lr, slope_len - ew, slope_len, dt, dt + eh, axis="x", name="roof-edge-top")
        for x in (0, Lr - ew):
            m.block("roof/edge", x, x + ew, 0, slope_len - ew, dt, dt + eh, axis="y")
        lay = P.GREEN_ROOF_LAYERS
        w_in, y_top = Lr - 2 * ew, slope_len - ew  # between the gable edges; up to the back edge

        def flat(group, y0, y1, z0, h, material, name, note=""):
            m.solid(group, Location((ew, y0, z0)) * Box(w_in, y1 - y0, h, align=(Align.MIN,) * 3),
                    material, name=name, note=note)

        flat("roof/membrane", 0, y_top, dt, lay, "membrane", "membrane",
             f"{Lr * slope_len / 1e6:.1f} m² deck; up over the back and gable edges, "
             "over the eave edge onto the drip trim")
        # eave: separation profiles (perforated, so water passes) with gravel between
        pt, gs = P.SEPARATION_PROFILE, P.EAVE_GRAVEL_STRIP
        flat("roof/profile", 0, pt, dt + lay, P.SUBSTRATE, "metal", "profile-eave",
             "perforated aluminium separation profile at the eave edge")
        flat("roof/gravel", pt, gs - pt, dt + lay, P.SUBSTRATE, "gravel", "gravel",
             f"washed gravel strip, {w_in * (gs - 2 * pt) * P.SUBSTRATE / 1e9:.2f} m³")
        flat("roof/profile", gs - pt, gs, dt + lay, P.SUBSTRATE, "metal", "profile-soil",
             "perforated aluminium separation profile, gravel / soil")
        soil = w_in * (y_top - gs)
        flat("roof/soil", gs, y_top, dt + lay, P.SUBSTRATE, "soil", "soil",
             f"{soil / 1e6:.1f} m², {soil * P.SUBSTRATE / 1e9:.2f} m³")

    # fascia across the rafter tails, top level with the rafter tops so the
    # roof deck and the drip trim run over it; a half-round gutter hung on it
    fw, fh = P.FASCIA
    yf = g.y_start - fascia_out()  # fascia face, on the vertical battens
    z_ftop = fascia_top(g)
    o_fx = P.SHEATHING + P.COUNTER_BATTEN[1]  # out to the gable horizontal battens
    m.block("roof/fascia", x0 - o_fx, x0 + Lr + o_fx, yf, yf + fw, z_ftop - fh, z_ftop, axis="x",
            note="on the sheathing and vertical battens; gutter brackets screwed to it")
    # the gutter runs the full outside length
    x0, Lr = x0 - P.CLADDING, Lr + 2 * P.CLADDING
    y_tail = yf + fw
    r = P.GUTTER_DIAMETER / 2
    pipe = Cylinder(r, Lr, align=(Align.CENTER, Align.CENTER, Align.MIN)) - Cylinder(
        r - 1, Lr, align=(Align.CENTER, Align.CENTER, Align.MIN))
    half = split(Rot(0, 90, 0) * pipe, Plane.XY, keep=Keep.BOTTOM)
    # falls towards the downpipe at the west end: rim GUTTER_DROP below the
    # fascia top at the east end, GUTTER_FALL more at the west end
    fall = math.degrees(math.atan2(P.GUTTER_FALL, Lr))
    yc = y_tail - fw - r - 5
    z_west = z_ftop - P.GUTTER_DROP - P.GUTTER_FALL
    m.solid("roof/gutter", Location((x0, yc, z_west)) * (Rot(0, -fall, 0) * half),
            "metal", name="gutter",
            note=f"half-round Ø{P.GUTTER_DIAMETER}, on brackets, falls {P.GUTTER_FALL} mm to the west")
    # downpipe straight down from the outlet near the west end
    a, b, c = ground_plane()
    xd, rd = P.DOWNPIPE_X, P.DOWNPIPE_DIAMETER / 2
    z_bot = a + b * xd + c * yc + P.DOWNPIPE_ABOVE_GROUND
    z_top = z_west - r + (xd - x0) * P.GUTTER_FALL / Lr
    pipe = Cylinder(rd, z_top - z_bot, align=(Align.CENTER, Align.CENTER, Align.MIN)) - Cylinder(
        rd - 1, z_top - z_bot, align=(Align.CENTER, Align.CENTER, Align.MIN))
    m.solid("roof/downpipe", Location((xd, yc, z_bot)) * pipe, "metal", name="downpipe",
            note=f"Ø{P.DOWNPIPE_DIAMETER}, {z_top - z_bot:.0f} long; into a gravel soakaway")


def fascia_top(g: Geometry) -> float:
    """Top of the fascia: level with the roof deck top at the front wall face."""
    return g.z_under(g.y_start) + (P.RAFTER[1] + P.ROOF_DECK_SHEET[2]) / g.cos


# --------------------------------------------------------------------------
# Sheathing and cladding
# --------------------------------------------------------------------------
# Each outside face has a frame with x along the face, y up and z outwards,
# z = 0 on the outer face of the framing. The layers on the gable faces run
# past the corners to cover the ends of the same layers on the long faces.
FACES = [  # name, origin, direction, framing length, long face?
    ("front", (0, 0), (1, 0), P.LENGTH, True),
    ("right", (P.LENGTH, 0), (0, 1), P.WIDTH, False),
    ("back", (P.LENGTH, P.WIDTH), (-1, 0), P.LENGTH, True),
    ("left", (0, P.WIDTH), (0, -1), P.WIDTH, False),
]
BIG = 20_000


def cladding(m: Model, g: Geometry):
    cap = P.HEIGHT_REF_Z + P.HEIGHT_LIMIT - P.FLASHING_T  # under the cap flashing
    ga, gb, gc = ground_plane()

    def gravel_top(x, y):
        return min(ga + gb * x + gc * y, P.GRAVEL_TOP_MAX)
    above = P.RAFTER[1] + P.ROOF_DECK_SHEET[2] + P.GREEN_ROOF_BUILDUP

    def roof_top(y):  # top of the raised roof edge above global y (uncapped)
        return g.z_under(y) + above / g.cos

    f_top = fascia_top(g)
    f_bot = f_top - P.FASCIA[1]
    rafter_top = g.z_under(g.y_start) + P.RAFTER[1] / g.cos
    layers = [  # name, thickness, offset from the framing
        ("sheathing", P.SHEATHING),
        ("counter-batten", P.COUNTER_BATTEN[1]),
        ("batten", P.BATTEN[1]),
        ("board", P.BOARD[1]),
    ]
    offsets, o = {}, 0.0
    for name, t in layers:
        offsets[name] = (o, t)
        o += t

    C, FT = P.CLADDING, P.FLASHING_T
    for face, (ox, oy), (dx, dy), length, long_face in FACES:
        nx, ny = dy, -dx  # outward
        loc = Location(Plane(origin=(ox, oy, 0), x_dir=(dx, dy, 0), z_dir=(nx, ny, 0)))
        grp = f"cladding-{face}"
        holes, units = [], []
        for op in P.OPENINGS:
            if op.wall == face:
                a = op.pos - op.width / 2 + (0 if long_face else T)
                zb = (P.SILL[1] if op.floor_cut else g.deck_top) + op.sill
                holes.append((a, a + op.width, zb, zb + op.height))
                units.append(op.unit)

        def xy(u, d):  # face (u, outward d) -> global (x, y)
            return ox + dx * u + nx * d, oy + dy * u + ny * d

        def skirt_bottom(u0, u1):
            """Bottom of the boards between u0 and u1: SKIRT_GAP above the gravel."""
            d = C - P.BOARD[1] / 2
            return min(gravel_top(*xy(u0, d)), gravel_top(*xy(u1, d))) + P.SKIRT_GAP

        def extent(layer):
            o, t = offsets[layer]
            e = o if long_face else o + t
            return -e, length + e

        def top_line(layer):
            """(t0, k): top of the layer at u is t0 + k*u (before the cap)."""
            if face == "front":
                return (rafter_top if layer in ("sheathing", "counter-batten") else f_bot), 0.0
            if face == "back":
                return min(roof_top(P.WIDTH), cap), 0.0
            y0, y1 = oy, oy + dy  # global y at u = 0 and u = 1
            return roof_top(y0), roof_top(y1) - roof_top(y0)

        with m.at(loc):
            def cutters(layer):
                """Shapes (global) to cut off above the top line and the cap."""
                t0, k = top_line(layer)
                out = [Location((0, t0, -500), (0, 0, math.degrees(math.atan(k)))) *
                       Box(4 * BIG, BIG, 1000, align=(Align.CENTER, Align.MIN, Align.MIN))]
                if not long_face:
                    out.append(Location((0, cap, -500)) *
                               Box(4 * BIG, BIG, 1000, align=(Align.CENTER, Align.MIN, Align.MIN)))
                return [loc * c for c in out]

            def hole_cut(a, b, zb, zt, d, t):
                return loc * (Location((a, zb, d - 1)) * Box(b - a, zt - zb, t + 2, align=(Align.MIN,) * 3))

            def top_at(layer, u):
                t0, k = top_line(layer)
                return min(t0 + k * u, cap)

            def member(layer, u0, u1, z0, z1, along, material, note=""):
                """A batten or board, split where it crosses an opening fully,
                notched where it crosses it partly, and cut to the top line."""
                d, t = offsets[layer]
                segs, notches = [(u0, u1, z0, z1)], []
                for a, b, zb, zt in holes:
                    new = []
                    for p, q, r, s in segs:
                        if q <= a or p >= b or s <= zb or r >= zt:
                            new.append((p, q, r, s))
                        elif along == "y" and a <= p and q <= b:
                            new += [(p, q, r, zb), (p, q, zt, s)]
                        elif along == "x" and zb <= r and s <= zt:
                            new += [(p, a, r, s), (b, q, r, s)]
                        else:
                            new.append((p, q, r, s))
                            notches.append((a, b, zb, zt))
                    segs = new
                for p, q, r, s in segs:
                    if q - p < 1 or s - r < 1 or (along == "x" and q - p < 30) or (along == "y" and s - r < 30):
                        continue
                    if r >= max(top_at(layer, p), top_at(layer, q)) - 1:
                        continue
                    piece = m.block(f"{grp}/{layer}", p, q, r, s, d, d + t, axis=along,
                                    material=material, note=note)
                    piece.cut(*cutters(layer), *(hole_cut(*h, d, t) for h in notches))

            # sheathing, standing sheets
            d, t = offsets["sheathing"]
            u0, u1 = extent("sheathing")
            zmax = max(top_at("sheathing", u0), top_at("sheathing", u1))
            for a, b, c, e in tiles(u0, u1, 0, zmax, *P.SHEATHING_SHEET, stagger=False):
                if c >= max(top_at("sheathing", a), top_at("sheathing", b)) - 1:
                    continue
                p = m.sheet(f"{grp}/sheathing", a, b, c, e, d, t)
                p.cut(*cutters("sheathing"), *(hole_cut(*h, d, t) for h in holes))

            # vertical battens, evenly spaced at most COUNTER_BATTEN_SPACING
            bw = P.COUNTER_BATTEN[0]
            u0, u1 = extent("counter-batten")
            n = max(1, math.ceil((u1 - u0 - bw) / P.COUNTER_BATTEN_SPACING))
            for i in range(n + 1):
                a = u0 + i * (u1 - u0 - bw) / n
                member("counter-batten", a, a + bw, 0,
                       max(top_at("counter-batten", a), top_at("counter-batten", a + bw)) + 1,
                       "y", "treated")

            # horizontal battens, evenly spaced up to the lowest point of the
            # top; on the gables one more batten runs along the slope
            bh = P.BATTEN[0]
            u0, u1 = extent("batten")
            ztop = min(top_at("batten", u0), top_at("batten", u1)) - bh
            if not long_face:  # stay clear of the batten along the slope
                ztop -= bh / g.cos
            n = max(1, math.ceil(ztop / P.BATTEN_SPACING))
            for i in range(n + 1):
                z = i * ztop / n
                member("batten", u0, u1, z, z + bh, "x", "treated")
            if not long_face:
                d, t = offsets["batten"]
                t0, k = top_line("batten")
                m.stick(f"{grp}/batten", (u0, t0 + k * u0, d), (u1, t0 + k * u1, d), (bh, t),
                        up=(0, 0, 1), align_y=Align.MAX, align_z=Align.MIN, material="treated",
                        extend=bh,
                        trims=[(Plane(origin=(0, cap, 0), z_dir=(0, 1, 0)), Keep.BOTTOM),
                               (Plane(origin=(u0, 0, 0), z_dir=(1, 0, 0)), Keep.TOP),
                               (Plane(origin=(u1, 0, 0), z_dir=(1, 0, 0)), Keep.BOTTOM)],
                        note="along the roof slope, ends cut plumb")

            # skirt rails between the tubes, for the bottom ends of the boards
            # (only where the boards hang down far enough below the beams)
            rh_, rt_ = P.SKIRT_RAIL
            d, _ = offsets["batten"]
            tube_r = P.SONOTUBE_DIAMETER / 2
            ends = []
            for _, x, y in rod_positions():
                # tube centre in face coordinates; keep the tubes along this face
                u = (x - ox) * dx + (y - oy) * dy
                dist = (x - ox) * nx + (y - oy) * ny  # negative: inside the framing line
                if abs(dist) < tube_r + 1:
                    half = math.sqrt(max(tube_r**2 - (d - dist) ** 2, 0)) + 5
                    ends.append((u - half, u + half))
            u0, u1 = extent("batten")
            cuts = [u0] + [v for e in sorted(ends) for v in e] + [u1]
            for p, q in zip(cuts[::2], cuts[1::2]):
                if q - p < 100:
                    continue
                zp, zq = skirt_bottom(p, p) + 10, skirt_bottom(q, q) + 10
                if max(zp, zq) + rh_ > -5:
                    continue  # the boards are short here; the lowest batten holds them
                m.stick(f"{grp}/skirt-rail", (p, zp, d), (q, zq, d), (rh_, rt_), up=(0, 0, 1),
                        align_y=Align.MIN, align_z=Align.MIN, material="treated",
                        extend=rh_, trims=[(Plane(origin=(p, 0, 0), z_dir=(1, 0, 0)), Keep.TOP),
                                           (Plane(origin=(q, 0, 0), z_dir=(1, 0, 0)), Keep.BOTTOM)],
                        note="between the tubes, fixed to them with stainless angles")

            # boards with open joints, down to just above the gravel; the last
            # one ripped to fit
            bw, gap = P.BOARD[0], P.BOARD_GAP
            u0, u1 = extent("board")
            a = u0
            while a < u1 - 1:
                b = min(a + bw, u1)
                member("board", a, b, skirt_bottom(a, b),
                       max(top_at("board", a), top_at("board", b)) + 1, "y",
                       "timber", note="" if b - a > bw - 1 else "ripped to fit")
                a = b + gap

            # cap flashing over the raised roof edge and the top of the
            # cladding (back and gables), drip trim at the eave
            ew = P.ROOF_EDGE_WIDTH
            d_out = C + P.FLASHING_CLEAR  # inner face of the flashing leg
            if face == "back":
                e = d_out + FT
                m.block(f"{grp}/flashing", -e, length + e, cap, cap + FT, -ew, e, axis="x",
                        material="metal", note="cap flashing over the roof edge and cladding")
                m.block(f"{grp}/flashing", -e, length + e, cap - P.FLASHING_LEG, cap, d_out, e,
                        axis="x", material="metal", note="leg over the cladding")
            elif not long_face:
                t0, k = top_line("board")
                # from past the front cladding to where the back flashing starts
                ys = (-(d_out + FT), P.WIDTH - ew)
                ua, ub = sorted(((y - oy) * dy for y in ys))
                plumb = [(Plane(origin=(ua, 0, 0), z_dir=(1, 0, 0)), Keep.TOP),
                         (Plane(origin=(ub, 0, 0), z_dir=(1, 0, 0)), Keep.BOTTOM)]
                dm = (-ew + d_out + FT) / 2
                m.stick(f"{grp}/flashing", (ua, t0 + k * ua, dm), (ub, t0 + k * ub, dm),
                        (d_out + FT + ew, FT), up=(0, 1, 0), align_z=Align.MIN,
                        material="metal", extend=50, trims=plumb,
                        note="cap flashing over the roof edge and cladding, along the slope")
                m.stick(f"{grp}/flashing", (ua, t0 + k * ua, d_out), (ub, t0 + k * ub, d_out),
                        (P.FLASHING_LEG, FT), up=(0, 0, 1), align_y=Align.MAX, align_z=Align.MIN,
                        material="metal", extend=50, trims=plumb, note="leg over the cladding")
            else:  # front: drip trim from the roof deck over the fascia into the gutter
                ft = fascia_top(g)
                leg, lip = P.DRIP_TRIM
                e = P.SHEATHING + P.COUNTER_BATTEN[1]  # the gable layers stand up past this
                m.solid(f"{grp}/flashing",
                        # starts 3 mm out: the deck, edges and membrane are square
                        # to the slope and lean that far past the wall line
                        Location((0, ft, 3)) * Box(length, FT, e - 3, align=(Align.MIN,) * 3)
                        + Location((-e, ft, e)) * Box(length + 2 * e, FT, fascia_out() + 1 - e,
                                                       align=(Align.MIN,) * 3),
                        "metal", name=None, note="drip trim over the fascia top")
                F = fascia_out()
                m.block(f"{grp}/flashing", -e, length + e, ft - leg, ft, F, F + 1, axis="x",
                        material="metal", note="drip trim leg down the fascia")
                m.block(f"{grp}/flashing", -e, length + e, ft - leg - FT, ft - leg, F, F + 1 + lip,
                        axis="x", material="metal", note="drip trim lip over the gutter")

            # openings: window linings and sill / head flashings; a flashing
            # under the door threshold. The units' outer faces are 10 proud of
            # the framing.
            t_unit = 10
            sp, sleg = P.SILL_FLASHING
            R = P.REVEAL
            for (a, b, zb, zt), unit in zip(holes, units):
                if unit == "genua-550":
                    f0 = (zb + zt) / 2 - 275  # bottom of the window frame
                    m.block(f"{grp}/sill-flashing", a, b, f0 - FT, f0, t_unit, C + sp, axis="x",
                            material="metal", note="window sill flashing, falls outwards")
                    m.block(f"{grp}/sill-flashing", a, b, f0 - sleg, f0 - FT, C + sp - FT, C + sp,
                            axis="x", material="metal", note="drip leg")
                    m.block(f"{grp}/head-flashing", a, b, zt - FT, zt, P.SHEATHING, C + 5, axis="x",
                            material="metal", note="window head flashing, behind the foil above")
                    m.block(f"{grp}/head-flashing", a, b, zt - FT - P.HEAD_FLASHING_LEG, zt - FT,
                            C + 4, C + 5, axis="x", material="metal", note="drip leg")
                    m.block(f"{grp}/reveal", a, b, zt - FT - R, zt - FT, t_unit, C, axis="x",
                            note="window head lining")
                    for s0 in (a, b - R):
                        m.block(f"{grp}/reveal", s0, s0 + R, f0, zt - FT - R, t_unit, C, axis="y",
                                note="window side lining")
                elif unit == "byko-double":
                    m.block(f"{grp}/sill-flashing", a, b, zb, zb + FT, t_unit, C + 5, axis="x",
                            material="metal", note="under the door threshold, over the boards")
                    m.block(f"{grp}/sill-flashing", a, b, zb - 25, zb, C + 4, C + 5, axis="x",
                            material="metal", note="drip leg")

    # gravel strip along all four walls, from the framing line out
    w = C + P.GRAVEL_STRIP
    L, W = P.LENGTH, P.WIDTH
    nrm = (-gb, -gc, 1)
    below_ground = Plane(origin=(0, 0, ga), z_dir=nrm)
    for name, (x0, x1, y0, y1) in (("front", (-w, L + w, -w, 0)), ("back", (-w, L + w, W, W + w)),
                                   ("left", (-w, 0, 0, W)), ("right", (L, L + w, 0, W))):
        box = Location((x0, y0, -3000)) * Box(x1 - x0, y1 - y0, 3000, align=(Align.MIN,) * 3)
        top = split(split(box, bisect_by=below_ground, keep=Keep.BOTTOM),
                    bisect_by=Plane(origin=(0, 0, P.GRAVEL_TOP_MAX), z_dir=(0, 0, 1)),
                    keep=Keep.BOTTOM)
        lower = split(top, bisect_by=Plane(origin=(0, 0, ga - P.GRAVEL_DEPTH), z_dir=nrm),
                      keep=Keep.TOP)
        flat = split(top, bisect_by=Plane(origin=(0, 0, P.GRAVEL_TOP_MAX - P.GRAVEL_DEPTH),
                                          z_dir=(0, 0, 1)), keep=Keep.TOP)
        shape = lower + flat
        for p in m.group("foundation/sonotube"):
            shape = shape - p.shape
        m.solid("site/gravel-strip", shape, "gravel", name=f"gravel-strip-{name}",
                note=f"{P.GRAVEL_DEPTH} deep, {P.GRAVEL_STRIP} past the cladding")


# --------------------------------------------------------------------------
def build() -> tuple[Model, Geometry]:
    m = Model()
    g = geometry()
    ground(m)
    foundation(m)
    floor(m, g)
    for w in walls(g):
        wall(m, w, g)
    roof(m, g)
    cladding(m, g)
    return m, g


def roof_area(g: Geometry) -> float:
    return (P.LENGTH + 2 * P.GABLE_OVERHANG) * (g.y_end - g.y_start) / g.cos


def soil_area(g: Geometry) -> float:
    e = P.ROOF_EDGE_WIDTH
    return (P.LENGTH + 2 * P.GABLE_OVERHANG - 2 * e) * (
        (g.y_end - g.y_start) / g.cos - e - P.EAVE_GRAVEL_STRIP)


def gutter_out(g: Geometry) -> float:
    """Outer edge of the gutter, global y (negative: south of the framing)."""
    return g.y_start - fascia_out() - P.GUTTER_DIAMETER - 5


def fascia_out() -> float:
    """How far the fascia face stands out from the framing. The fascia sits on
    the vertical battens, so with 22 mm battens and boards (44) the 45 mm
    fascia stands 1 mm proud of the boards."""
    return max(P.CLADDING, P.SHEATHING + P.COUNTER_BATTEN[1] + P.FASCIA[0])


def summary(m: Model, g: Geometry) -> str:
    bb = m.to_compound().bounding_box()
    rows = [
        ("Footprint (sill beams)", f"{P.LENGTH} x {P.WIDTH} mm = {P.LENGTH * P.WIDTH / 1e6:.2f} m²"),
        ("Outside, incl. {} mm cladding".format(P.CLADDING), "{:.0f} x {:.0f} mm = {:.2f} m² (limit 5000 x 3000)".format(
            P.LENGTH + 2 * P.CLADDING, P.WIDTH + 2 * P.CLADDING,
            (P.LENGTH + 2 * P.CLADDING) * (P.WIDTH + 2 * P.CLADDING) / 1e6)),
        ("Outside across, incl. gutter", "{:.0f} mm (limit 3000; the owner accepts the gutter going over)".format(
            P.WIDTH + P.CLADDING - gutter_out(g))),
        ("Highest point above underside of sill beams", f"{bb.max.Z - P.HEIGHT_REF_Z:.0f} mm (limit {P.HEIGHT_LIMIT})"),
        ("Measured ground at the tubes", "{:.0f} (tube {}) to {:.0f} (tube {}) mm".format(
            *max(((t.ground, n) for n, t in tubes().items())),
            *min(((t.ground, n) for n, t in tubes().items())))),
        ("Floor deck above underside of sill beams", f"{g.deck_top:.0f} mm"),
        ("Roof pitch", f"{P.ROOF_PITCH}°"),
        ("Headroom at front wall (inside)", f"{g.z_under(T) - g.deck_top:.0f} mm under rafters"),
        ("Headroom at back wall (inside)", f"{g.z_under(P.WIDTH - T) - g.deck_top:.0f} mm under rafters"),
        ("Birdsmouth depth", f"{g.birdsmouth:.0f} mm"),
        ("Roof deck area (sloped)", f"{roof_area(g) / 1e6:.1f} m² (membrane: add turn-ups over the edges)"),
        ("Soil inside the edges", "{:.1f} m², {:.2f} m³ at {} mm".format(
            soil_area(g) / 1e6, soil_area(g) * P.SUBSTRATE / 1e9, P.SUBSTRATE)),
    ]
    out = ["## Key dimensions", "", "| | |", "|---|---|"] + [f"| {a} | {b} |" for a, b in rows]
    if m.warnings:
        out += ["", "## Warnings", ""] + [f"- {w}" for w in m.warnings]
    return "\n".join(out) + "\n"
