"""All design parameters for the shed. Units: millimetres, degrees.

Coordinate system
-----------------
* Origin at the outer corner of the sill beams (front-left when looking at the
  front wall from outside).
* X runs along the 5 m length, Y across the 2.8 m width (front y=0, back
  y=WIDTH), Z is up.
* z = 0 is the top of the concrete sonotubes, i.e. the underside of the sill
  beams.

Values marked ASSUMPTION are guesses that should be checked against the
real build / pencil sketches.
"""

from dataclasses import dataclass

# --------------------------------------------------------------------------
# Foundation (as built)
# --------------------------------------------------------------------------
ROD_ROWS = 3  # rows along X
ROD_COLS = 5  # rods per row
ROD_SPAN_X = 4700  # c/c first to last rod along a row
ROD_SPAN_Y = 2700  # c/c first to last row
ROD_DIAMETER = 20  # M20 A4 threaded rod
ROD_STICKOUT = 85  # rod top above the beam underside (z=0); nut + washer
# counterbored into the sill beam so nothing protrudes above it.
SONOTUBE_DIAMETER = 200  # owner, 2026-12-05: sticks out 50 past the framing
# Tube heights, ground and rock levels come from docs/concrete.csv (see
# site.py). LASER_ZERO is the laser reading (cm) of the beam underside: 2 cm
# above the top of tube 1, which was cast to ground level at reading 100.
LASER_ZERO = 98
GROUND_MARGIN = 2000  # how far the ground surface is drawn past the tubes

# --------------------------------------------------------------------------
# Sill beams (10x10 on each row of rods)
# --------------------------------------------------------------------------
SILL = (100, 100)  # width (Y) x height (Z)
# The rods sit at the ends of the beams, so the beam frame is the rod grid
# plus one beam width: 4800 x 2800.
LENGTH = ROD_SPAN_X + SILL[0]  # 4800
# Sill beams are centred on the rod rows, so the building is
# ROD_SPAN_Y + one beam width wide.
WIDTH = ROD_SPAN_Y + SILL[0]  # 2800
ROD_X0 = (LENGTH - ROD_SPAN_X) / 2  # 50: rods centred in the beam ends
# Wall build-up outside the framing (owner, 2026-12-05), from the frame out:
# 18 mm sheathing, a UV-stable facade foil rated for open joints (not drawn),
# vertical battens (so water running down the foil isn't trapped), horizontal
# battens, and vertical boards with open joints. The sheets stand upright.
SHEATHING = 18  # plywood / OSB; spans the studs, which are up to 1.2 m apart
SHEATHING_SHEET = (1220, 2440)  # along the wall x up the wall
COUNTER_BATTEN = (45, 22)  # vertical battens, width x thickness: AB-treated 22x45 stock (owner, 2026-12-05)
COUNTER_BATTEN_SPACING = 600  # ASSUMPTION: at most, centre to centre
BATTEN = (45, 22)  # horizontal battens, height x thickness: AB-treated 22x45 stock (owner, 2026-12-05)
BATTEN_SPACING = 600  # ASSUMPTION: at most, centre to centre
BOARD = (120, 22)  # ASSUMPTION: cladding boards, width x thickness
BOARD_GAP = 8  # ASSUMPTION: open joint between the boards
# Thickness of everything outside the framing, on every face. Outside size =
# 4968 x 2968: inside the 5 x 3 m limit (the gutter sticks out past it).
CLADDING = SHEATHING + COUNTER_BATTEN[1] + BATTEN[1] + BOARD[1]  # 84

# Bottom of the walls (owner, 2026-12-05): a gravel strip along all four
# walls, and the cladding boards carried on down to just above it, closing
# off the space under the shed. The open joints ventilate it; stainless mesh
# behind the boards below the beams keeps mice out (not drawn). Below the
# beams there are no battens (the tubes are in the way): the bottom ends of
# the boards are held by treated rails between the tubes.
GRAVEL_STRIP = 300  # ASSUMPTION: width past the cladding face (it starts at the framing line)
GRAVEL_DEPTH = 100  # ASSUMPTION
GRAVEL_TOP_MAX = -100  # ASSUMPTION: dug down where the ground is higher (the south-east corner)
SKIRT_GAP = 50  # ASSUMPTION: the boards end this far above the gravel
SKIRT_RAIL = (45, 22)  # height x thickness, same 22x45 stock, in the horizontal batten layer

# Flashings and trims (owner, 2026-12-05). ASSUMPTION for all the sizes.
FLASHING_T = 1  # coated steel / aluminium (~0.7 mm), drawn 1 mm; counts towards the height
FLASHING_LEG = 50  # cap flashing: down over the top of the cladding boards
FLASHING_CLEAR = 2  # between the boards and a flashing leg
DRIP_TRIM = (25, 15)  # eave: leg down the fascia face, then a lip out over the gutter
REVEAL = 22  # timber lining boards round the windows (thickness)
SILL_FLASHING = (30, 30)  # window sill / below the door: past the board face, drip leg
HEAD_FLASHING_LEG = 15  # window head flashing: drip leg just past the board face

# --------------------------------------------------------------------------
# Floor
# --------------------------------------------------------------------------
# Threshold beam under the west ends of the sill beams, across tubes 13-15
# (cast 10 cm lower to make room). Carries the wide door's threshold and the ramp.
THRESHOLD_BEAM = (100, 100)  # along X x height
THRESHOLD_LENGTH = WIDTH  # ASSUMPTION: flush with the outside of the sills
# The floor deck is laid last (owner, 2026-12-05): the walls stand on the
# sill beams and end joists, and the deck is fitted between the walls. The
# deck edges need their own bearing inside the wall line (owner OK 2026-12-05):
# * gable ends: the end joists are three plies (135), so the 95 bottom plate
#   and a 40 mm deck bearing both sit on them.
# * long walls: 45 x 45 ledgers on the inside of the front and back sill
#   beams, between the joists, top flush with the beam top.
# West end: the first two plies (doubled under the door threshold) rest on
# the threshold beam (no hangers). ASSUMPTION: 5 mm packers between them, since
# the joists are 95 high and their tops are flush with the 100 high sills. The
# third ply is screwed to them and bears 10 mm on the threshold beam.
WEST_END_JOISTS = 3
EAST_END_JOISTS = 3  # ASSUMPTION: plies screwed together, in triple-width hangers
DECK_LEDGER = (45, 45)  # width (into the room) x height

JOIST = (45, 95)  # hung between sill beams, top flush with beam tops
FLOOR_SHEET = (2440, 1220, 22)  # length, width, thickness (plywood / OSB)
JOIST_SPACING = FLOOR_SHEET[0] / 4  # 610 c/c so sheet ends land on a joist

# --------------------------------------------------------------------------
# Walls
# --------------------------------------------------------------------------
# "German style" framing (owner's choice 2026-11-24): fewer, heavier members
# and large triangles instead of relying on sheathing for bracing.
STUD = (45, 95)  # intermediate studs: thickness along wall x depth of wall
STUD_MAX_SPACING = 1200  # studs evenly spaced in each bay, at most this far apart
POST = (95, 95)  # long-wall corners, both sides of openings, bay-splitting posts
BRACE = (95, 95)  # diagonal braces: in-plane width x wall depth
BRACE_MAX_BAY = 2400  # a clear bay wider than this gets a post in the middle
# A single diagonal steeper than this (from horizontal) is replaced by a pair
# of braces from the foot and head of the wall-end post, meeting halfway up the
# post on the other side of the bay (Helden der Werkstatt plan).
BRACE_MAX_ANGLE = 60
TOP_PLATES = 2  # double top plate
# Walls with a different number of top plates. The west gable wall carries no
# roof load (the end rafter spans front to back), so one plate gives the door
# more height.
TOP_PLATES_BY_WALL = {"left": 1}
HEADER = (45, 145)  # each ply, on edge, between the opening posts
HEADER_PLIES = 2
# Openings without a header get a level board laid flat on top of the rough
# opening (height x wall depth), to screw the sheathing to. Where it would hit
# the sloped top plate its top is cut to the slope (owner, 2026-11-25).
HEAD_BOARD = (45, 95)

# --------------------------------------------------------------------------
# Roof: mono-pitch, rising from the front wall (y=0) to the back wall
# --------------------------------------------------------------------------
HEIGHT_LIMIT = 2500  # highest point of the building, above HEIGHT_REF_Z
# The 2.5 m is measured from the underside of the main sill beams (model zero),
# i.e. the top of the foundation (owner's decision 2026-11-24, see DESIGN.md).
HEIGHT_REF_Z = 0
ROOF_PITCH = 4.2  # degrees. Owner's choice 2026-11-25; the west door fits up to ~4.45° (see DESIGN.md)
RAFTER = (45, 145)  # thickness x depth
# No overhangs at the back and the gables (owner, 2026-11-25): the roof stops
# flush with the outer face of the wall framing. The cladding runs up over the
# rafter ends to the flashing, which comes from the green roof over the raised
# edge and down onto the outside of the wall.
# Eave (front): outside gutter (owner, 2026-12-05). A 100 mm overhang was
# tried and didn't look right: the roof stays flush here too, and only the
# gutter sticks out (as in the Archigreen detail).
EAVE_OVERHANG = 0  # horizontal, past front wall outer face
BACK_OVERHANG = 0  # horizontal, past back wall outer face
GABLE_OVERHANG = 0  # roof deck past gable walls
ROOF_DECK_SHEET = (2440, 1220, 18)
RAFTER_SPACING = ROOF_DECK_SHEET[0] / 4
# Green roof on the deck. The height limit counts to the top of the soil and
# the edge; plants don't count.
GREEN_ROOF_LAYERS = 10  # ASSUMPTION: membrane + root barrier + drainage/protection mat
SUBSTRATE = 50  # soil, 30-50 mm planned; the max is used for height and load
ROOF_EDGE_WIDTH = 45  # timber edge round the roof, top level with the soil
# (back and gables; none at the eave)
# Eave (owner, 2026-12-05): no raised edge. The membrane runs over the deck
# edge onto a drip trim into an outside gutter. Bought perforated metal
# separation profiles on the membrane: one at the eave edge, one between the
# gravel strip and the soil (as in the Archigreen detail).
EAVE_GRAVEL_STRIP = 300  # ASSUMPTION: eave edge to the soil profile, along the slope
SEPARATION_PROFILE = 2  # ASSUMPTION: aluminium thickness; top level with the soil
FASCIA = (45, 145)  # ASSUMPTION: over the sheathing and vertical battens at the
# top of the front wall, face flush with the cladding boards, top level with
# the roof deck top. The boards and horizontal battens stop under it.
GUTTER_DIAMETER = 100  # ASSUMPTION: half-round; ~13 m² of roof drains into it
GUTTER_DROP = 30  # ASSUMPTION: gutter rim below the top of the fascia
GUTTER_FALL = 12  # ASSUMPTION: east end to west end (~1:400, 2.5 mm/m)
# Downpipe at the west end (owner, 2026-12-05), straight down the south wall.
DOWNPIPE_X = 100  # ASSUMPTION: centre, from the west end of the framing
DOWNPIPE_DIAMETER = 75  # ASSUMPTION: round, usual with a 100 half-round gutter
DOWNPIPE_ABOVE_GROUND = 100  # ASSUMPTION: drawn stopping here, over a gravel soakaway (not drawn)
GREEN_ROOF_BUILDUP = GREEN_ROOF_LAYERS + SUBSTRATE  # on top of the roof deck

# --------------------------------------------------------------------------
# Openings. `wall` is one of "front", "back", "left", "right".
# `pos` is the distance from the left end of the wall *as seen from outside*
# to the centre of the opening. `width`/`height` are the rough opening
# (framing) size; `sill` is the bottom of the opening above the floor deck.
# --------------------------------------------------------------------------


# Window: Genua / RODA top-hung window 550 x 550, untreated pine, D56 profile,
# double glazing, opens outwards (BAUHAUS 1008583). Both windows the same size
# and height. ASSUMPTION: 10 mm fitting gap all round.
WINDOW_UNIT = 550
WINDOW_RO = WINDOW_UNIT + 20
WINDOW_SILL = 1000  # owner OK 2026-11-25: bottom of the rough opening above the floor deck
WINDOW_OPEN = 0  # sash opening angle in degrees, to check it in the model


@dataclass
class Opening:
    name: str
    wall: str
    pos: float
    width: float
    height: float
    sill: float = 0.0  # 0 = door
    # False: no header; the top plate (and the roof above) is
    # the head. Only for walls that don't carry roof load.
    header: bool = True
    # True: the opening starts on the beams / end joists (z = top of sill
    # beams, where the walls stand) instead of on the floor deck.
    floor_cut: bool = False
    # Bought unit to draw in the opening (see doors.py), or None.
    unit: str | None = None


OPENINGS: list[Opening] = [
    # BYKO / Palmako double door, rough opening 150 x 200, against the back
    # (north) end of the west wall with one post between it and the corner.
    Opening("door", "left", pos=POST[0] + 1500 / 2, width=1500, height=2000,
            header=False, floor_cut=True, unit="byko-double"),
    Opening("window front", "front", pos=2500, width=WINDOW_RO, height=WINDOW_RO,
            sill=WINDOW_SILL, unit="genua-550"),
    Opening("window back", "back", pos=1500, width=WINDOW_RO, height=WINDOW_RO,
            sill=WINDOW_SILL, unit="genua-550"),
]

# Door leaves' opening angle in degrees, (left, right) seen from outside. The
# door opens outwards; the right (south) leaf is the active one.
DOOR_OPEN = (0, 0)

# --------------------------------------------------------------------------
# Purchasing
# --------------------------------------------------------------------------
# Stock lengths available per cross-section (mm). Edit to match the supplier.
STOCK_LENGTHS = {
    "default": [3000, 3600, 4200, 4800, 5400],
}
KERF = 4  # saw blade allowance per cut
