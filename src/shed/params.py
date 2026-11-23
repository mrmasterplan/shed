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
ROD_STICKOUT = 85  # rod above concrete; nut + washer counterbored into the sill
# beam so nothing protrudes above it (the floor deck sits directly on top).
SONOTUBE_DIAMETER = 250  # ASSUMPTION
SONOTUBE_DEPTH = 400  # ASSUMPTION: from top of concrete down to rock
GROUND_Z = -200  # ASSUMPTION: terrain level relative to top of concrete

# --------------------------------------------------------------------------
# Sill beams (10x10 on each row of rods)
# --------------------------------------------------------------------------
SILL = (100, 100)  # width (Y) x height (Z)
LENGTH = 5000  # sill beam length = building length
# Sill beams are centred on the rod rows, so the building is
# ROD_SPAN_Y + one beam width wide.
WIDTH = ROD_SPAN_Y + SILL[0]  # 2800
ROD_X0 = (LENGTH - ROD_SPAN_X) / 2  # 150: beam overhang past the end rods

# --------------------------------------------------------------------------
# Floor
# --------------------------------------------------------------------------
JOIST = (45, 95)  # hung between sill beams, top flush with beam tops
FLOOR_SHEET = (2440, 1220, 22)  # length, width, thickness (plywood / OSB)
JOIST_SPACING = FLOOR_SHEET[0] / 4  # 610 c/c so sheet ends land on a joist

# --------------------------------------------------------------------------
# Walls
# --------------------------------------------------------------------------
STUD = (45, 95)  # thickness along wall x depth of wall
STUD_SPACING = 600
TOP_PLATES = 2  # double top plate
HEADER = (45, 145)  # each ply, on edge; two plies + a filler make a header
HEADER_PLIES = 2

# --------------------------------------------------------------------------
# Roof: mono-pitch, rising from the front wall (y=0) to the back wall
# --------------------------------------------------------------------------
HEIGHT_LIMIT = 2500  # above GROUND_Z, highest point of the building
ROOF_PITCH = 10.0  # degrees. ASSUMPTION: check minimum for chosen roofing
RAFTER = (45, 145)  # thickness x depth
EAVE_OVERHANG = 250  # horizontal, past front wall outer face
BACK_OVERHANG = 150  # horizontal, past back wall outer face
GABLE_OVERHANG = 100  # roof deck / battens past gable walls
ROOF_DECK_SHEET = (2440, 1220, 18)
RAFTER_SPACING = ROOF_DECK_SHEET[0] / 4
BATTEN = (50, 25)  # width x height, runs along X across the rafters
BATTEN_SPACING = 500
ROOFING_THICKNESS = 20  # corrugated steel incl. profile height

# --------------------------------------------------------------------------
# Openings. `wall` is one of "front", "back", "left", "right".
# `pos` is the distance from the left end of the wall *as seen from outside*
# to the centre of the opening. `width`/`height` are the rough opening
# (framing) size; `sill` is the bottom of the opening above the floor deck.
# --------------------------------------------------------------------------


@dataclass
class Opening:
    name: str
    wall: str
    pos: float
    width: float
    height: float
    sill: float = 0.0  # 0 = door


OPENINGS: list[Opening] = [
    # ASSUMPTION: placeholders to be moved around.
    Opening("door", "right", pos=1750, width=1200, height=1400),
    Opening("window front", "front", pos=2500, width=900, height=500, sill=700),
    Opening("window back", "back", pos=1500, width=600, height=600, sill=1000),
]

# --------------------------------------------------------------------------
# Purchasing
# --------------------------------------------------------------------------
# Stock lengths available per cross-section (mm). Edit to match the supplier.
STOCK_LENGTHS = {
    "default": [3000, 3600, 4200, 4800, 5400],
}
KERF = 4  # saw blade allowance per cut
