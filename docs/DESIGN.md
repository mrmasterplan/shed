# Design record

This document holds what is known, what has been decided (and why), what is
only assumed, and what is still open. Update it as answers come in. The numbers
themselves live in [src/shed/params.py](../src/shed/params.py).

Legend: ✅ confirmed · ⚠️ assumption (in the model, needs checking) · ❓ open

---

## 1. Purpose

- Now: shelter, storage for tools and equipment, and occasional overnight stays
  while saving up to build a house on the site.
- Later: **boat shed**, once the house exists. Choices that affect the boat
  (door width, floor strength, a clear length inside) should keep this in mind.

## 2. Site

- ✅ Coastal Iceland. At the highest tide the water is roughly **10 m** away.
  Expect salt spray, strong wind and driving rain.
- ✅ Rock lies just below the topsoil.
- ✅ All steel is **A4 (316) stainless** because of the sea.
- ✅ Q-SITE-1: The **back wall** (the high side of the roof) faces **north,
  towards the sea**. So front = south, right = east, left = west (right and
  left as seen from the front). In the model, +X is east and +Y is north.
- ❓ Q-SITE-1b: Where do the prevailing and storm winds come from?
- ❓ Q-SITE-2: Which way does the view or path from the future house come?
  This decides where the boat door goes.
- ❓ Q-SITE-3: Is the ground sloping or level around the foundation?

## 3. Regulations

- ✅ Small outbuilding rule (as understood): up to **15 m²** and up to **2.5 m**
  high.
- ✅ **Size:** beam frame **4800 × 2800**. With the 84 mm wall build-up
  outside the framing (§6, Q-WALL-2; it was a 50 mm budget until
  2026-12-05, then 90 with 25 mm battens), the outside is **4968 × 2968**,
  32 mm inside the 5 × 3 m limit each way (14.75 m²). The gutter sticks
  out past it at the front (3074 across).
- ✅ Q-REG-1: **The 2.5 m is measured from the underside of the main sill
  beams (model z = 0) to the highest point of the building.** (Decision
  2026-11-24.) Background: a builder said sheds like this are normally only
  challenged if a neighbour complains. Measuring from the highest point of
  the foundation is almost certainly fine, and a small overshoot would
  probably not bother anyone. The ground falls away below the beams (by up to
  480 mm at tube 15), so measured from the ground the shed is taller than
  2.5 m.
- ❓ Q-REG-2: Is the 15 m² measured to the outside of the walls (including
  cladding), or as the inside floor area? Since 2026-12-05 there is an
  outside gutter at the front. As modelled (no overhang, 100 mm gutter,
  84 mm wall build-up) the outside width including the gutter is
  **3074 mm**, over the limit.
  The owner assumes a gutter going over would be OK; if not, the fallback
  is the inside gutter (§7, Q-ROOF-4).
- ❓ Q-REG-3: Any other conditions, such as distance to the plot boundary,
  distance to the shoreline, fire separation from the future house, or a
  ban on sleeping in it? Write down the source (regulation section or link)
  when found.

## 4. Foundation (as built) ✅

- **Tube numbering (used on site):** tube 1 is front-right (south-east).
  The count goes front to back along each line of three, and the lines go
  from right to left (east to west). Tube 3 is back-right and tube 15 is
  back-left (north-west). Seen from above, with north up:

  ```
          WEST                              EAST
  north   15 ----- 12 ----- 9 ----- 6 ----- 3    back wall (sea)
           |        |       |       |       |
          14 ----- 11 ----- 8 ----- 5 ----- 2
           |        |       |       |       |
  south   13 ----- 10 ----- 7 ----- 4 ----- 1    front wall
  ```

  The model draws these numbers on the tube tops (group `labels`) and names
  the pieces `tube-NN` and `rod-NN`. ❓ Q-FND-4: Confirm in the viewer that
  the numbering matches the site.
- 15 rods in **3 rows × 5**, on a regular grid **2700 × 4700 mm** centre to
  centre (rows 1350 apart, rods within a row 1175 apart).
- Each rod: **M20 A4 threaded rod** cast in a sonotube that goes down to the
  rock surface. **12 mm rods** were epoxied 300 mm into holes drilled in the
  rock and cast into the same sonotube.
- ✅ Sonotube diameter **200 mm** (owner, 2026-12-05). Centred under the
  sill beams, the tubes stick out 50 mm past the wall framing, into the
  batten layers of the cladding (§6) but 18 mm short of the boards.
- ✅ **Site levels** are in [concrete.csv](concrete.csv), measured with a
  laser level at an arbitrary height. Readings are in cm below the laser line
  (bigger = lower). They were taken to estimate concrete, so the real tube
  tops are slightly lower (except tube 1), but not by much. The model reads
  the file directly (`src/shed/site.py`).
  - Tube 1 was cast to ground level (reading 100).
  - **Model zero (underside of the sill beams) = 2 cm above the top of tube 1
    = reading 98** (`LASER_ZERO`), leaving a gap for water to run off.
  - The other tubes were cast to stop at or below the beams. Tubes 13–15 were
    cast a further 10 cm lower to make room for the threshold beam (§5).
  - Derived levels (mm, model z):

    | Tube | Rock | Ground | Tube top | Gap to the beam above |
    |---:|---:|---:|---:|---:|
    | 1 | -250 | -20 | -20 | 20 |
    | 2 | -580 | -250 | -120 | 120 |
    | 3 | -730 | -330 | -120 | 120 |
    | 4 | -400 | -90 | -90 | 90 |
    | 5 | -470 | -290 | -120 | 120 |
    | 6 | -760 | -420 | -120 | 120 |
    | 7 | -650 | -190 | -120 | 120 |
    | 8 | -570 | -320 | -120 | 120 |
    | 9 | -730 | -470 | -120 | 120 |
    | 10 | -860 | -290 | -120 | 120 |
    | 11 | -710 | -350 | -120 | 120 |
    | 12 | -930 | -460 | -120 | 120 |
    | 13 | -980 | -320 | -220 | 120 (to threshold beam) |
    | 14 | -830 | -360 | -220 | 120 (to threshold beam) |
    | 15 | -1170 | -480 | -220 | 120 (to threshold beam) |

  - The ground falls about 460 mm from the south-east corner (tube 1) to the
    north-west (tube 15), i.e. towards the sea and the west end.
  - Best-fit plane through the 15 ground readings: the ground falls about
    **93 mm/m towards the north** (the sea) and **40 mm/m towards the west**,
    about 10 % (5.8°) overall.
  - The model draws the ground as a transparent brown surface through these
    points (group `ground`). It extends 2 m beyond the tubes, and the outer
    edge follows the best-fit plane.
- ❓ Q-FND-1b: How do the beams bear on the tubes across the 90–120 mm gap
  (levelling nuts and washers on the rods, packers, grout)? This decides
  whether nuts are needed under the beams, and the rod lengths.
- ❓ Q-FND-2: How far does each M20 rod stick up above the concrete now?
- ❓ Q-FND-3: Damp-proof layer (e.g. EPDM strip) between concrete and timber?

## 5. Floor

- ✅ **Threshold beam:** an extra 100 × 100 beam runs across tubes 13–15
  (west end, front to back), **under** the three sill beams (z -100 to 0). It
  stiffens the threshold of the wide door in the west wall and helps carry
  the ramp up to that end.
  - ⚠️ Length 2800, flush with the outside of the sills. Could be longer if
    the ramp needs it.

- ✅ **100 × 100 beams, 4.8 m long**, one on each row of rods. The rods go
  through the beams 50 mm from each end (rod grid 4700 × 2700 + one beam
  width), so the frame is **4800 × 2800 mm**. (Corrected 2026-11-24: an
  earlier version had the beams 5 m long, overhanging the end rods by 150.)
- ✅ **Joists span between the beams** (not on top), to keep as much height as
  possible.
- ⚠️ Joists 45 × 95, tops flush with the beam tops, in **joist hangers**, at
  610 mm centres. The clear span is only 1250 mm, so this is generous.
- ⚠️ The nut and washer on each rod are **counterbored into the beam** so the
  floor deck can sit flat on top. Rod cut off below the beam top.
- ⚠️ Floor deck 22 mm sheets, 2440 × 1220, rows staggered.
- ⚠️ Beams and joists pressure-treated.
- ✅ West end: the end joist is **doubled** (x = 0–90) under the door
  threshold and **rests on the threshold beam** (x = 0–100, under the
  sills) instead of hanging in hangers. The west gable wall stands right
  above the threshold beam.
  - ⚠️ The joists are 95 high with tops flush with the 100 high sills, so
    the model assumes 5 mm packers between them and the threshold beam.
- ❓ Q-FLR-1: Floor material (plywood, OSB, boards)? Thickness? Must it
  carry a boat on a trailer or stands later?
- ❓ Q-FLR-2: Insulate the floor now or later? Cover the underside against
  wind (and mice)? With the deck laid last (below), insulation can go in
  from above before the deck.
- ✅ **The floor deck goes in last (owner, 2026-12-05)**, after the walls
  are closed, so the frame and roof can stand through a winter with nothing
  that holds water. The walls stand on the sill beams and end joists. See
  [BUILD_SEQUENCE.md](BUILD_SEQUENCE.md).
- ✅ Q-FLR-4: What carries the deck edges along the walls? (The bottom
  plates cover 95 of the 100 mm sill beams.) **Decided (2026-12-05):**
  - **Gable ends:** the end joists are **three plies** (0–135 at the west,
    4665–4800 at the east), so the bottom plate (95) and a 40 mm deck
    bearing both sit on them. At the west end the third ply is screwed to
    the doubled joists and bears 10 mm on the threshold beam. ⚠️ At the
    east end the plies are screwed together in triple-width hangers.
  - **Long walls:** **45 × 45 treated ledgers** on the inside of the front
    and back sill beams, between the joists, tops flush with the beams
    (the deck edge gets 50 mm bearing). ⚠️ Cut short to clear the joist
    hanger flanges.
  - The deck (inside 4610 × 2610) is laid on the full-frame 610 grid, so
    sheet ends still land on joists.

## 6. Walls

- ✅ **"German style" framing** (decision 2026-11-24): fewer, heavier members
  and large triangles, not thin studs held square only by sheathing and its
  screws. The reason is the coastal site: erosion (salt, damp) and extreme
  wind. In the model (`wall()` in build.py):
  - ✅ Wall depth stays **95**. **95 × 95 posts** at the long-wall corners,
    both sides of every opening, and in the middle of any clear bay wider
    than 2.4 m.
  - ✅ **Full-height diagonal braces** in every clear bay between posts,
    corner to corner.
  - ✅ **Narrow bays** (where one diagonal would be steeper than 60°): a
    **pair of braces** from the foot and the head of the post at the
    wall-end side, meeting halfway up the post on the other side, as in the
    inspiration plan (Helden der Werkstatt *Gartenhaus selber bauen*,
    <https://heldenderwerkstatt.de/wp-content/uploads/2023/03/Gartenhaus-selber-bauen-V1.pdf>).
    The two braces are cut to meet on a horizontal line at the post. This
    replaced knee braces (2026-11-24): the owner didn't like them.
    - North wall, east bay: about 44°, meeting on the window post.
    - West wall, south bay: about 48°, meeting on the door post.
  - Why the 60° limit: a brace resists racking by its axial force. The
    steeper it is, the less of that force acts sideways and the more it
    lifts the post foot. Racking stiffness per metre of wall height peaks
    at about 35–45° and is roughly halved at 60°. Usual advice: about 45°,
    never steeper than about 60°.
  - ⚠️ Braces are 95 × 95 and lean out towards the wall ends (heads at the
    ends, feet towards the middle), so each wall has braces both ways.
  - ⚠️ Intermediate studs 45 × 95, evenly spaced in each bay, at most 1.2 m
    apart. Where a stud crosses a brace it's cut in two around it.
  - ⚠️ Openings: a two-ply 45 × 145 header and a 45 × 95 sill rail between the
    posts (housed or screwed into the posts), one cripple above the header.
    No jack studs.
  - ⚠️ Gable walls end in 45 × 95 nailer studs against the long-wall corner
    posts.
  - ⚠️ Long walls run the full 4.8 m. Gable walls fit between them. Walls
    stand on the sill beams and end joists (✅ 2026-12-05, floor deck
    last, §5); studs 22 mm longer than before, window sills still 1000
    above the deck. Bottom plate 45 × 95, double top plate (single on
    the west wall).
  - Current layout: front wall `\ | window | /`. Back wall: two braced
    bays, the window, then a narrow bay with a brace pair (`<`). East wall `\ | /`
    around a centre post. West wall: the door, then a narrow bay
    with a brace pair.
- ✅ Q-WALL-1: see above.
- Q-WALL-2: Build-up from outside in.
  - ✅ **Cladding: vertical boards with open joints** (owner, 2026-12-05):
    one layer of identical boards with a few mm gap between them, over a
    ventilated cavity. Options considered: board-on-board (the overlapping
    Scandinavian type), board-and-batten, tongue-and-groove, open joints.
  - ✅ **Wind barrier: a UV-stable facade foil rated for open joints**, so
    rain and daylight through the gaps don't harm it. The same foil can
    stand uncovered for a long time, which serves Stop D. A neighbouring
    house on the site has stood with only foil on sheathing for over a
    year.
  - ✅ **Sheathing: 18 mm** plywood / OSB (owner, 2026-12-05), sheets
    standing upright. 18 mm spans the studs, which are up to 1.2 m apart,
    without extra studs. It makes a solid skin for Stop D.
  - ✅ **Vertical battens 22 × 45** at most 600 c/c on the foil, then
    **horizontal battens 22 × 45** at most 600 c/c for the boards (AB-treated
    stock in all three shops; owner, 2026-12-05, Q-BUY-4), so water
    running down the foil isn't trapped. Both pressure-treated (the gaps
    let rain in behind the boards).
  - ⚠️ **Boards 22 × 120 with an 8 mm gap**; the last board on each face
    is ripped to fit. Species / treatment not chosen.
  - ✅ **Cladding allowance = the sum of the layers** (owner, 2026-12-05):
    18 + 22 + 22 + 22 = **84 mm** (`CLADDING` in params.py follows the
    layers). The plan limits allow up to about 100 per side.
  - **Drawn in the model** (groups `cladding-front`, `-right`, `-back`,
    `-left`): sheathing sheets, both batten layers and the boards, cut
    around the rough openings. The foil is not drawn.
    - ⚠️ Corners: the gable faces' layers run past the corners and cover
      the ends of the long faces' layers (see Q-WALL-3).
    - ⚠️ Tops: on the gables, everything runs up to the top of the raised
      roof edge, cut to the slope, with one batten along the slope; at
      the back, up to the top of the edge (2499). The cap flashing over
      the edge covers the top (§7). At the front the sheathing and
      vertical battens run up over the rafter ends, and the horizontal
      battens and boards stop under the fascia.
    - Bottom: the sheathing and both batten layers start at the underside
      of the sill beams (z = 0); the boards go on down (Q-WALL-6).
    - ⚠️ Openings: every layer is cut to the rough opening (see the
      linings and flashings below).
  - ✅ Q-WALL-6: The bottom of the walls (owner, 2026-12-05): **a gravel
    strip along all four walls, and the boards carried on down to just
    above it, closing off the space under the shed.**
    - ⚠️ Gravel strip 300 mm past the cladding (it starts at the framing
      line, under the boards), 100 mm deep, its top at the ground. Where
      the ground is higher than 100 below the beams (the south-east corner,
      ground -20 at tube 1) it's dug down to -100.
    - ⚠️ The boards end 50 mm above the gravel; their bottoms step with
      the ground, board by board.
    - ⚠️ Below the beams there are no battens: the tubes stand 50 mm out,
      in the batten layers. **Treated 22 × 45 rails between the tubes**, in
      the horizontal batten layer and fixed to the tube sides with stainless
      angles, hold the bottom ends of the boards. Where the boards hang less
      than about 100 below the beams the rail is left out.
    - ⚠️ Stainless mesh behind the boards below the beams keeps mice out
      (not drawn). The open joints ventilate the space under the floor,
      which matters now that it's closed off.
  - ✅ **Linings and flashings at the openings** (owner, 2026-12-05: cover
    the gap between the sheathing and the cladding). The door and window
    frames' outer faces are 10 mm proud of the framing, so 80 mm back from
    the face of the boards. ⚠️ In the model:
    - Windows: 22 mm timber linings round the opening (sides and head),
      from the window frame out to the face of the boards; a metal head
      flashing over the head lining, tucked up behind the foil, with a
      15 mm drip leg past the boards; a metal sill flashing under the
      frame, 30 mm past the boards with a 30 mm drip leg (drawn level; it
      should fall outwards).
    - Door: a metal flashing under the threshold, out over the boards
      below it with a 25 mm drip leg. No linings at the sides or head (not
      asked for; see Q-OPN-4).
  - ✅ Q-OPN-4: The door frame sits 80 mm back from the face of the boards
    and the door opens outwards, so the leaves stop at about 90° against
    the cladding beside the opening. **Decided (owner, 2026-12-05): keep
    the door where it is.** The recess keeps driving rain off the joints
    round the frame. Because of that:
    - **Hold-open hooks or stays** for both leaves: the wind would
      otherwise slam them against the board edges. (Not drawn.)
    - The flashing under the threshold must **fall outwards** so the rain
      that lands on the ledge runs off (drawn level in the model).
    - A leaf at 90° stands clear of the frame, so the clear width isn't
      reduced.
  - ❓ Insulation (now or later?), vapour barrier, inside lining?
- ❓ Q-WALL-3: How should the corners be built?
- ✅ Q-WALL-4: Diagonal braces (see above). ❓ Sheathing as well?
- ❓ Q-WALL-5: How are the walls anchored to the sill beams / rods (storm
  uplift)?

## 7. Roof

- ✅ **Mono-pitch**, rising from the front wall to the back wall, with the
  door in the left gable wall (looks right in the model, 2026-11-23).
- ✅ **Green roof** (2026-11-24): 30–50 mm of soil, with an edge round the
  roof at the same height as the soil. The plants don't count towards the
  height. The model uses:
  - 18 mm roof deck
  - ⚠️ 10 mm for membrane + root barrier + drainage/protection mat
  - 50 mm soil (the top of the range, for height and load)
  - a 45 mm wide timber edge at the back and the gables, 60 mm high (top
    level with the soil), ripped from 45 × 95. **No edge at the eave**
    since 2026-12-05 (Q-ROOF-4): perforated aluminium separation profiles
    with a ⚠️ 300 mm gravel strip between them hold the soil back, and the
    membrane runs over the deck edge onto a drip trim.
  - The highest point (2.5 m) is the top of the cap flashing on the edge
    at the back (✅ the flashing counts, 2026-12-05).
  - ✅ **Cap flashing** (owner, 2026-12-05) over the raised edge and the
    top of the cladding on the back and both gables: ⚠️ coated steel or
    aluminium (~0.7 mm, drawn 1 mm), from the inner face of the edge out
    over the boards, with a 50 mm leg down over them (2 mm clear). On the
    gables it follows the slope and stops where the back flashing begins.
    The membrane runs up over the edge under it.
- ✅ **4.2°** (owner, 2026-11-25, see Q-ROOF-2), rafters 45 × 145 at 610 mm centres with birdsmouths on both
  long walls.
- ✅ **No overhangs (2026-11-25):** the roof stops
  flush with the outer face of the wall framing. The eave is flush too: a 100 mm
  eave overhang was tried on 2026-12-05 and didn't look right; only the
  gutter sticks out (Q-ROOF-4). The cladding / weather protection
  runs up over the rafter ends to the flashing, which comes from the green
  roof, over the raised edge and down onto the outside of the wall. (At
  the eave the cladding stops under the fascia instead, and a drip trim
  takes the water into the gutter.)
  - Compared with the old overhangs (250 front, 150 back, 100 gables), the
    back edge, which is the highest point, is 150 mm further in. That lets
    the whole roof sit about 11 mm higher at 4.2° (8 mm at 3°).
  - ⚠️ The deck and the raised edge are square to the slope, so at the
    front (low) edge their top outer corner leans about 6 mm past the
    framing face. The flashing and cladding cover it.
- The roof height is **solved from the height limit**: the highest point is set
  exactly to `HEIGHT_REF_Z + HEIGHT_LIMIT` (= 2500 above the beam underside), and the wall heights follow from that.
- ✅ Q-ROOF-1: Mono-pitch, sloping across the 2.8 m width.
- ✅ Q-ROOF-2: Pitch? The owner wants it low (for headroom) but not flat.
  **Decided: 4.2° (2026-11-25)**, about 1:14. The west door (§9) fits up to
  about 4.45° (with no overhangs), so 8 mm spare at 4.2°. Birdsmouths are
  7 mm deep.
  Model results (the back is fixed by the height limit, so a lower pitch
  mostly lifts the front):

  | Pitch | Fall | Headroom front | Headroom back |
  |---:|---:|---:|---:|
  | 10° | 1:6 | 1677 | 2137 |
  | 5° | 1:11 | 1918 | 2146 |
  | 4.2° | 1:14 | 1956 | 2148 |
  | 4° | 1:14 | 1966 | 2148 |
  | 3° | 1:19 | 2013 | 2150 |
  | 2° | 1:29 | 2060 | 2152 |
  | 1.5° | 1:38 | 2084 | 2152 |

  (No overhangs, 2026-11-25.)

  General membrane and green-roof practice treats about 1:40 (≈1.5°) as the
  minimum *finished* fall, and designers aim steeper to allow for rafter sag
  and tolerances; ponding is bad for the membrane and for sedum. Suggested
  was **3°**, with 2° as the floor; 4.2° gives more margin for drainage. Check the minimum given by the membrane /
  green-roof supplier.
- ✅ Q-ROOF-3: Green roof (see above). ❓ Which membrane and which
  green-roof system (sedum mat or loose substrate)?
- ✅ Q-ROOF-4: Overhangs and gutters. Back and gables: **no overhang**
  (2026-11-25, see above); the cladding covers the rafter ends and a
  flashing covers the raised edge, so no barge boards. Eave: **outside
  gutter (owner, 2026-12-05)**, option B in
  [gutter_options.md](gutter_options.md), chosen for simple construction
  (no holes in the membrane). In the model:
  - ✅ **No eave overhang** (owner, 2026-12-05): a 100 mm overhang was
    tried and didn't look right. As in the Archigreen detail, the deck
    stops at the wall face and only the drip trim and gutter stick out.
  - ⚠️ 45 × 145 fascia at the top of the front wall, fixed over the
    sheathing and vertical battens (which run up over the rafter ends and
    close the gaps between the rafters). With 22 mm battens and boards
    (44) its face stands 1 mm proud of the cladding boards; its top level with the roof deck top; the drip
    trim runs from the deck over it. The horizontal battens and boards stop
    under it.
  - ⚠️ 100 mm half-round gutter hanging on the fascia, rim 30 below its top
    at the east end.
  - ⚠️ **Gutter fall 12 mm** from east to west (about 1:400, 2.5 mm/m). A
    level gutter does still drain (the depth of the water drives the flow),
    but water stands in it: it freezes, and the fine soil washed off the
    green roof settles in it. A small fall keeps it flushed. The usual range
    is about 1:350 to 1:600. ⚠️ In the model the drip trim runs from the
    roof deck over the fascia top, 25 mm down its face, then a 15 mm lip
    out over the gutter. The rim is 30 below the fascia top at the east
    end and 42 at the west end, so the lip stays above it.
  - ⚠️ Two 2 mm aluminium separation profiles (eave edge; gravel / soil)
    and a 300 mm washed gravel strip.
  - ✅ Q-ROOF-8: **Downpipe at the west end** (owner, 2026-12-05). The
    ground also falls to the west. ⚠️ In the model: Ø75 round, straight
    down the south wall, centre 100 from the west end of the framing,
    drawn stopping 100 above the ground.
  - ✅ Q-ROOF-8b: At the foot of the downpipe: a **gravel soakaway**
    (owner, 2026-12-05), at the south-west corner, near the door and ramp
    on the west wall. Not drawn. ⚠️ Size and depth not set: rock lies just
    below the topsoil (about 660 mm down at tube 13), so it will be shallow;
    the ground falls away to the north and west.
  - ✅ Q-ROOF-9: The gaps between the rafters above the front wall plate:
    with no overhang the fascia covers them (2026-12-05).
- ❓ Q-ROOF-5: Rafter size? Snow load for the site? A green roof is heavy:
  50 mm of saturated soil plus layers is very roughly 70–100 kg/m², on top of
  snow. The rafters (45 × 145 at 610 over ~2.7 m) and the 18 mm deck should
  be checked for this.
- ❓ Q-ROOF-6: Roof ventilation if it gets insulated later?
- ❓ Q-ROOF-7: How are the rafters tied down (hurricane ties, screws)?

## 8. Height budget

This is the tightest limit in the design. The 2.5 m runs from the underside
of the sill beams (Q-REG-1). With the placeholder roof (10° mono-pitch):

| Item | Value |
|---|---|
| Highest point above underside of sill beams | 2500 (at the limit) |
| Floor deck above underside of sill beams | 122 |
| Headroom at front wall, under rafters | ~1665 |
| Headroom at back wall, under rafters | ~2125 |

Things that change it, roughly:
- Every 10 mm less between the beam underside and the floor surface adds
  10 mm everywhere.
- A lower pitch evens out the front and back heights: about 50 mm per degree
  at the low wall.
- A thinner roof build-up (rafter + deck + battens + roofing) adds height
  everywhere.
- A gable roof puts the most height in the middle and less at the walls.
- Cutting the back overhang shorter lowers the highest point (done: no
  overhangs since 2026-11-25).

❓ Q-HGT-1: What headroom is needed? Standing at the door? Along one side to
sleep or work? For the boat?

## 9. Openings

**Windows** ✅ (2026-11-24): the north and south windows are the same unit
at the same height: **Genua / RODA top-hung window 550 × 550**, untreated
pine, BAUHAUS 1008583, 59,995 kr.
<https://www.bauhaus.is/gluggi-toppstyrdur-550-x-550-mm-omedhondladur>
- From the maker's declaration of performance (RODA DoP D56:24-387): pine D56
  profile (56 mm deep) with a 24 mm double-glazed unit, made for **outward
  opening**. Uw ≈ 1.5 W/m²K, wind resistance class C3, watertightness AE1100.
- The face widths of the frame (~55) and sash (~50) are ⚠️ scaled from the
  photo.
- ⚠️ Rough opening 570 × 570 (10 mm fitting gap all round).
- ✅ **Sill height 1000 above the floor deck** (bottom of the rough opening).
  ✅ Q-OPN-2b: kept as modelled (owner, 2026-11-25); it has little effect on
  the rest of the design.
- Drawn in the model (`genua_window` in doors.py). `WINDOW_OPEN` swings the
  sash out.

Window positions are ✅ OK as placed (2026-11-23). The door size is still a
placeholder. Current openings (`pos` = centre, from the left end of the wall
seen from outside; sizes are rough opening):

| Name | Wall | pos | Width | Height | Sill |
|---|---|---:|---:|---:|---:|
| door (BYKO 150×200) | left (gable, west) | 845 | 1500 | 2000 | 0, on the beams |
| window front | front | 2500 | 570 | 570 | 1000 |
| window back | back | 1500 | 570 | 570 | 1000 |

- ✅ The door is in the west gable wall, wider than a standard door. Door
  units of **145 cm** have been found. ❓ Exact unit and size to follow; the
  model still uses a 1200 × 1400 placeholder.
- Candidate door (2026-11-24): BYKO / Palmako *Útihurð geymslu tvöföld
  með gluggum*, VNR 0114066,
  <https://byko.is/vara/utihurd-geymslu-tvofold-147x197cm-h-krossvidur-med-glugga-248195>
  - Frame 147 × 197 cm, **rough opening 150 × 200 cm**. Double leaf, a
    window in each, right-hand opening ("hægri opnun").
  - Glulam frame 44 × 105, hardwood threshold. Leaves: 10 mm pine ply /
    40 mm EPS / 10 mm pine ply. Lock, handles and hinges included.
  - Delivered untreated: paint it, and seal between the glazing beads and
    the cladding, before outdoor use.
  - Not stated on the page: opening in or out, threshold height, price.
  - **Fit check (model, door pushed against the back wall with one stud
    between):** with a normal 145 mm header it needs ~2235 mm under the
    rafters, which is not available at any pitch. Without a header it fits:
    the west gable wall doesn't carry the roof (the end rafter spans front to
    back on the long walls), so the top plate and end rafter can serve as the
    head (to be confirmed by a structural check). Room above the opening at
    its low (front) side:

    | Pitch | Double top plate | Single top plate |
    |---:|---:|---:|
    | 1.5° | 2018 | 2063 |
    | 2° | 2002 | 2047 |
    | 3° | 1971 | 2016 |
    | 4° | 1939 | 1984 |
    | 10° | 1747 | ~1790 |

    So it fits at **3° with a single top plate on the west wall**, or at 2°
    with a double plate. More margin: put the threshold on the sill /
    threshold beam instead of the floor deck (+22), go slightly over 2.5 m,
    or use a thinner roof build-up.
  - ✅ **Decided (2026-11-24):** cut the floor deck out under the door, so
    the threshold sits on the beams and end joist (z = 100, +22 mm), and use
    a **single top plate** on the west wall with **no header** (+45 mm).
    Then the door fits up to about 4.45° (with no overhangs, 2026-11-25;
    it was about 4.1° with the old overhangs). Spare at the south (low)
    door post:

    | Pitch | Spare above the 2000 opening |
    |---:|---:|
    | 2° | 73 |
    | 3° | 43 |
    | 3.5° | 28 |
    | 4° | 14 |
    | 4.2° | 8 |
    | 4.45° | 0 |

  - ✅ **Head board (2026-11-25):** with no header there was nothing above
    the door to screw the sheathing to. A **45 × 95 laid flat and level on
    top of the rough opening** (z 2100–2145), between the door posts. The
    sloped top plate leaves 114 mm above the opening at the north post but
    only 35 at the south post, so the board's top is **cut to the plate
    slope at the south end**: the last ~180 mm, down to 35 high at the end.
    The wedge above the rest of the board stays open.
  - In the model: rough opening y = 1160–2660 (s = 45–1545 from the back
    corner), one full-height stud each side, and the bottom plate and floor
    deck cut out across the opening.
  - **Drawn in the model** (group `door`, `src/shed/doors.py`):
    - glulam frame 44 × 105 (1470 × 1970) and a hardwood threshold 28 × 95
      (from the maker's build-up drawing)
    - two equal 60 mm leaves (10 ply + 40 EPS + 10 ply), with three hinges
      each on the outside face
    - a window in each leaf with 2 × 3 panes, about 415 × 650, its top about
      225 below the top of the frame (⚠️ scaled from the product photo)
    - a handle on the right leaf
    - ⚠️ The frame is set 10 mm proud of the outer face of the framing (into
      the 50 mm cladding zone). The threshold sits on the beams, 6 mm above
      the floor deck.
    - `DOOR_OPEN = (left, right)` in params.py swings the leaves open (in
      degrees) to check clearances, e.g. against the ramp.
  - ✅ The door **opens outwards**. The **right leaf seen from outside (the
    south leaf, towards the middle of the shed) opens first**, which is the
    convenient side.
  - ✅ Q-OPN-1c: Under the threshold the **end joist is doubled**. That leaves
    no room for joist hangers, which is why there is a cross beam under the
    sill beams at this end: it **carries the end joists**. (Exact geometry:
    see Q-FLR-3.)
- ❓ Q-OPN-1: Door: exact position, width and height? Single or double
  doors? Opening outward (better against driving rain)? Is it the future boat
  door? If so, how wide must it be for the boat?
- ❓ Q-OPN-2: Windows: how many, which walls, sizes and sill heights? Bought
  units (which sizes are available?) or home-made?
- ❓ Q-OPN-3: Any other openings: vents, stovepipe, a hatch?

## 10. Materials and purchasing

- ⚠️ Stock lengths assumed for every section: 3000, 3600, 4200, 4800, 5400.
- ⚠️ Saw kerf 4 mm.
- Q-BUY-1 (part): The owner buys from BYKO, Húsasmiðjan and BAUHAUS. A
  first price list with alternatives is in [BUDGET.md](BUDGET.md)
  (priced items ≈ 1.51 M ISK incl. door and facade foil, 2026-12-05). BYKO
  cuts timber to any length 1.2–6.6 m in 30 cm steps.
- ✅ Q-BUY-4: None of the shops sells a 25 mm treated batten; all sell
  AB-treated 22×45. **Both batten layers and the skirt rails are 22 × 45**
  (owner, 2026-12-05). Cladding 84 instead of 90.
- ❓ Q-BUY-5: No stainless joist hangers found in the three shops (only
  galvanised). The owner's reasoning for galvanised: the A4 steel was
  chosen in the foundation because it meets ground moisture; the hangers
  are dry and don't touch the A4 rods or bolts, so there's no galvanic
  contact. Note from Claude: the joists and sills are AB (copper-based)
  treated timber, which corrodes zinc faster, so the hangers should be
  **hot-dip galvanised** (not thin pre-galvanised), fixed with the maker's
  galvanised nails or screws, and the space under the floor is closed off
  by the skirt on a salty coast. Awaiting the owner's decision.
- ⚠️ Facade foil priced as Siga Majvest 700 SOB (BYKO), made for open
  joints. No 22 mm plywood found: floor priced as 21 mm TG4.
- ❓ Q-BUY-2: Which timber is treated and which is untreated?
- ❓ Q-BUY-3: Should screws, nails, hangers, ties, membranes and the like be
  listed too?

## 11. Build sequence

The order of work and the places to stop for a season are in
[BUILD_SEQUENCE.md](BUILD_SEQUENCE.md).

## 12. Not modelled yet

- The facade foil, the mesh under the shed; insulation, inside lining
- Gutter brackets, the corner details of the flashings and cladding
  (Q-WALL-3)
- The ramp at the west door
- Hardware: joist hangers, ties, nuts, washers, screws
- Drawings (elevations and plan views) exported as SVG/PDF for the build. A
  first attempt was dropped for now, see the log below.
- Cost estimate

---

## Decision log

Newest first. Record the reasons, not only the numbers.

| Date | Decision | Why |
|---|---|---|
| 2026-12-05 | Battens and skirt rails 22 × 45 instead of 25 × 50; cladding 84 | None of the three shops sells 25 mm treated battens; 22 × 45 AB-treated is stock everywhere and cheaper (≈ 203 kr/m). The thinner build-up only helps the 5 × 3 m limit. |
| 2026-12-05 | Door stays 80 mm back from the face of the cladding; hold-open hooks, threshold flashing falls outwards | The recess shelters the joints round the frame. The leaves stop at about 90°, which doesn't narrow the opening; hooks keep the wind from slamming them. |
| 2026-12-05 | Gravel strip along the walls; boards carried down to 50 above it on rails between the tubes, closing off the space under the shed | Owner's choice: keeps rain splash off the boards and closes the space under the floor. The open joints keep it ventilated; mesh keeps mice out. The tubes (Ø200, owner) stand in the batten layers, so rails between them carry the board ends. |
| 2026-12-05 | Cap flashing on the back and gables, drip trim at the eave, window linings with head and sill flashings, flashing under the door; the flashing counts towards the 2.5 m | Owner asked for flashings along the top and something to close the gap between the sheathing and the boards at the openings. Counting the flashing keeps the true highest point at 2500 (the roof sits 1 mm lower). |
| 2026-12-05 | Build stages in the model (`shed show stage N` / `stage C`) | Owner wants to see the model at every step of the build sequence. |
| 2026-12-05 | 18 mm sheathing under the foil; cladding allowance set to the build-up (90 mm); sheathing, battens and boards drawn | 18 mm spans the 1.2 m stud spacing and gives a strong skin for Stop D. The allowance follows the layers so the outside size stays true (4980 × 2980, inside the limit). Drawing it gives quantities. The fascia moved out to sit flush with the boards. |
| 2026-12-05 | Cladding: vertical boards with open joints over a UV-stable facade foil | The dearer foil is offset by fewer boards to cut and nail, and it can stand uncovered as a weather stop (Stop D). The owner has seen a neighbouring house stand with foil on sheathing for over a year. |
| 2026-12-05 | Gravel soakaway at the foot of the downpipe | Owner's choice. |
| 2026-12-05 | Downpipe at the west end; gutter falls 12 mm east to west | Owner's choice for the downpipe; the ground falls that way too. A level gutter drains but holds standing water that freezes and collects silt from the green roof, so a small fall (~1:400) is modelled. |
| 2026-12-05 | No eave overhang after all; the fascia sits on the rafter ends in the cladding zone | The 100 mm overhang didn't look right to the owner. Only the gutter needs to stick out. It also brings the width including the gutter down to 3000. |
| 2026-12-05 | Eave: outside gutter, no raised edge; separation profiles and a gravel strip hold the soil; 100 mm eave overhang with a fascia | The simplest to build: the membrane runs flat over the edge with no outlets through it, and the roof can't hold water. The owner accepts going over 3 m across (about 3100) and falls back on the inside gutter if that's not OK. The overhang is drawn to see how it looks. |
| 2026-12-05 | Deck edges: triple end joists at both gables, 45 × 45 ledgers on the long sill beams | The walls now stand on the beams, and the bottom plates cover almost all of the beams and end joists, so the deck edges needed their own bearing. Triple joists reuse the joist section; the ledgers fit between the joist hangers. |
| 2026-12-05 | Floor deck laid last; walls stand on the sill beams and end joists | The site is remote and work will stop for months at a time. The floor deck is what suffers most from rain; without it the bare frame (Stop B) and the roofed frame with open walls (Stop C) can stand through a winter. No workshop, so walls are stick-built in place rather than assembled on the deck. |
| 2026-11-25 | Window sill height stays 1000 above the floor deck | The owner is happy with it as modelled, and it has little effect on the rest of the design. |
| 2026-11-25 | Roof pitch 4.2° (was 3°, suggested) | The owner's choice after seeing it in the model. Steeper fall drains the green roof better; with no overhangs the west door still fits (8 mm spare), at the cost of ~57 mm headroom at the front wall. |
| 2026-11-25 | No roof overhangs: the roof stops flush with the framing on all four sides | The owner will run the cladding up over the rafter ends to a flashing that comes over the raised edge from the green roof. It also brings the highest point in, so the roof sits ~11 mm higher and the west door fits up to ~4.45° instead of ~4.1°. |
| 2026-11-25 | West door: level 45 × 95 head board laid flat on the rough opening, its top cut to the plate slope at the south end | Something to screw the sheathing to above the door. A level 45 board hits the sloped plate by 10 mm at the south end; trimming only that end keeps the 2000 rough opening and the pitch margin. |
| 2026-11-24 | Narrow bays: a pair of braces meeting halfway up the opening post, replacing knee braces | The owner disliked the knee braces. This is the pattern from the Helden der Werkstatt plan, and keeps both braces near 45°. |
| 2026-11-24 | German-style wall framing: 95×95 posts, full-height diagonals and knee braces, few 45×95 studs; wall depth stays 95 | The coastal site is erosive with extreme wind; the owner doesn't trust sheathing-braced thin-stud walls. Keeping 95 depth keeps the door fit and the inside size. |
| 2026-11-24 | North and south windows: the same Genua 550 × 550 top-hung window at the same height | Owner's choice. |
| 2026-11-24 | Door moved 50 mm south (rough opening starts 95 from the north corner) | Room for a 95 × 95 post between the door and the corner. |
| 2026-11-24 | Frame 4800 × 2800 (rods 50 mm from the beam ends); 50 mm cladding budget → 4900 × 2900 outside. West end joist doubled, resting on the threshold beam | The owner's original plan, corrected in the model. Keeps 100 mm margin to the 5 × 3 m limit. The gable wall stands over the threshold beam, which carries the end joists where there's no room for hangers. |
| 2026-11-24 | West door: BYKO 150×200 double door against the back corner; floor deck cut out under it; single top plate and no header on the west wall. Model pitch set to 3° (suggested) | Gains 67 mm so the 2 m door fits under a low roof. The west gable wall carries no roof load. |
| 2026-11-24 | Green roof, 30–50 mm soil, an edge level with the soil; plants don't count towards the height | The owner's choice. Corrugated steel and battens removed from the model. |
| 2026-11-24 | Height limit (2.5 m) measured from the underside of the main sill beams | The owner's reading of the rule, backed up by a builder: sheds like this are rarely challenged unless a neighbour complains. Gains 200 mm of headroom compared with the earlier assumed reference. |
| 2026-11-24 | Model zero = underside of the sill beams = laser reading 98 (2 cm above tube 1) | Tube 1 sits at ground level. A 2 cm gap lets water run off under the beam. |
| 2026-11-24 | 100 × 100 threshold beam across tubes 13–15, under the sills | Stronger threshold for the wide west door, and support for the ramp. Tubes 13–15 were cast 10 cm lower for it. |
| 2026-11-23 | Back wall (high side) = north = sea side. Window positions accepted | Given by the owner. |
| 2026-11-23 | Mono-pitch roof rising front → back. Door moved from the right to the left gable wall | Seen in the 3D view: the shape is right but was mirrored. Moving the door and flipping the slope give the same building turned 180°. Moving the door was the simpler change. |
| 2026-11-23 | Modelling tool: build123d (Python), viewed with the VS Code OCP CAD Viewer | Code in git, scripted changes, real solids, STEP export to FreeCAD/Onshape, cut lists from the same pieces that are drawn. |
| 2026-11-23 | Joist and rafter spacing 610 mm (sheet length / 4) | Sheet ends always land on a joist or rafter. |
| 2026-11-23 | Nuts counterbored into the sill beams | The floor deck sits directly on the beams, so nothing can stick up. |
| 2026-11-23 | SVG drawings dropped for now | The first attempt was slow and buggy. Revisit when the design has settled. |

## Session notes

Short notes on what was done and what's next, so work can be picked up later.

- **2026-12-05:** Wrote [BUILD_SEQUENCE.md](BUILD_SEQUENCE.md) with stopping
  points A–D. Owner decided the floor deck goes in last. Model not changed
  yet.
- **2026-12-05 (2):** Model updated: walls on the sill beams, triple end
  joists, ledgers on the long sills, deck inset between the walls
  (Q-FLR-4 ✅). Headroom and the height are unchanged. Only rods overlap
  (through tubes and beams, as expected). Owner looked at two gutter options
  (docs/gutter_options.md).
- **2026-12-05 (3):** Outside gutter chosen (Q-ROOF-4 ✅). Modelled a
  100 mm eave overhang, fascia, half-round gutter, separation profiles and
  gravel strip; eave timber edge removed. gutter_options.md turned into the
  comparison. Height, headroom and the door fit unchanged; outside width
  3100. **Next:** look at the eave in the viewer (overhang or none);
  Q-ROOF-8 (downpipe), Q-ROOF-9 (closing the eave between the rafters).
- **2026-12-05 (4):** Eave overhang removed (owner: didn't look right);
  fascia now on the rafter ends, in the cladding zone. Width including the
  gutter 3000. Q-ROOF-9 settled by the fascia. **Next:** Q-ROOF-8
  (downpipe).
- **2026-12-05 (5):** Downpipe at the west end (Q-ROOF-8 ✅); gutter given a
  12 mm fall to it; downpipe drawn. **Next:** Q-ROOF-8b (where the water
  goes on the ground).
- **2026-12-05 (6):** Gravel soakaway at the downpipe (Q-ROOF-8b ✅).
  Started on sheathing and cladding (Q-WALL-2): the owner wants vertical
  boards and asked about overlapping vs. gapped boards. **Next:** choose the
  cladding type, sheathing or not, and the cladding thickness budget.
- **2026-12-05 (7):** Open-joint vertical boards over a UV-stable facade
  foil (Q-WALL-2, part). **Next:** sheathing, the cladding allowance.
- **2026-12-05 (8):** 18 mm sheathing; allowance 90 mm. Drew sheathing,
  battens and boards on all four faces, cut round the openings; fascia and
  gutter moved out with the cladding (3085 across incl. gutter). No
  overlaps (except rods). `shed export` now writes the cut list before the
  3D files: measuring pieces after the glTF export had become very slow.
  **Next:** Q-WALL-6 (cladding above the ground), Q-WALL-3 (corners).
- **2026-12-05 (9):** Sonotubes Ø200. Gravel strip, boards down to it on
  skirt rails between the tubes (Q-WALL-6 ✅). Cap flashing (back,
  gables), eave drip trim, window linings and head / sill flashings, door
  flashing. The flashing now counts towards the height (roof 1 mm lower,
  headroom 1955 / 2147, door spare 7). Build stages added:
  `uv run shed show stage N` (0–8) or `stage A`–`D`, documented in
  BUILD_SEQUENCE.md. Fascia and drip trim moved to step 7 (they sit on the
  front wall's cladding layers). No overlaps (except rods).
  **Next:** Q-OPN-4 (door opening angle), Q-WALL-3 (corners).
- **2026-12-05 (10):** Door stays where it is (Q-OPN-4 ✅), with hold-open
  hooks and the threshold flashing falling outwards. **Next:** Q-WALL-3
  (corners).
- **2026-12-05 (11):** First budget from the three shops' web pages
  ([BUDGET.md](BUDGET.md)): ≈ 1.34 M ISK for the priced items. BYKO prices
  could not be read; door, facade foil, green roof and flashings not priced.
  Model not changed. **Next:** Q-WALL-3 (corners); check batten thickness
  with the shops.
- **2026-12-05 (12):** Budget redone with all three shops read in a
  headless browser: ≈ 1.51 M ISK incl. door (153,499) and Majvest 700 facade
  foil (123,183). 22×45 treated battens found (Q-BUY-4), no stainless
  hangers (Q-BUY-5). Model not changed. **Next:** Q-BUY-4, Q-BUY-5,
  Q-WALL-3.
- **2026-12-05 (13):** Battens and skirt rails 22 × 45 (Q-BUY-4 ✅):
  cladding 84, outside 4968 × 2968, 3074 across with the gutter. The
  45 mm fascia now stands 1 mm proud of the boards (it sits on the vertical
  battens). No overlaps (except rods). Owner asked about galvanised hangers
  (Q-BUY-5, notes added) and ways to cut cost. **Next:** Q-BUY-5, cost
  cuts, Q-WALL-3.
- **2026-12-05 (14):** Ways to cut the cost written up in
  [BUDGET.md](BUDGET.md#ways-to-cut-the-cost) as options; none chosen.
  **Next:** Q-BUY-5, Q-WALL-3.

- **2026-11-25 (4):** Window sill height 1000 confirmed (Q-OPN-2b ✅).
  **Next:** gutters (Q-ROOF-4); the owner asked to be reminded of this.
- **2026-11-25 (3):** Pitch set to 4.2° (Q-ROOF-2 ✅). **Next:** window
  sill height (Q-OPN-2b), gutters.
- **2026-11-25 (2):** Removed all roof overhangs. Owner tried 4.2° to see
  how it looks: at 4.2° with the old overhangs the door was 3 mm too high,
  with no overhangs it has 8 mm spare.
  **Next:** decide the pitch (Q-ROOF-2), window sill height (Q-OPN-2b).
- **2026-11-25 (1):** Added a head board above the west door (owner's
  input), tapered at the south end to clear the top plate. No overlaps.
  **Next:** window sill height (Q-OPN-2b).
- **2026-11-24 (10):** Replaced the knee braces in the two narrow bays with
  plan-style brace pairs. **Next:** window sill height (Q-OPN-2b).
- **2026-11-24 (9):** Walls reframed in German style (posts, diagonals,
  knee braces). Both windows replaced with the Genua 550 unit, drawn in the
  model. All framing, door and window pieces checked for overlaps (none).
  **Next:** window sill height (Q-OPN-2b), and whether to add sheathing
  too.
- **2026-11-24 (8):** Drew the BYKO door in the model from the product
  photo and build-up drawing, with leaves that can be swung open.
- **2026-11-24 (7):** Corrected the frame to 4800 × 2800 (it was
  5000 × 2800). Doubled the west end joist on the threshold beam. **Next:**
  confirm the 5 mm packers, the pitch, Q-FND-1b.
- **2026-11-24 (6):** Modelled the BYKO door with the floor cut and a
  single plate; pitch set to 3° (fits up to ~4.2°). **Next:** confirm the
  pitch, the threshold support (Q-OPN-1c), and Q-FND-1b.
- **2026-11-24 (5):** Checked the BYKO 150 × 200 double door against the
  west wall (see §9). It fits only without a header and at a low pitch.
  **Next:** decide the pitch and whether to frame the west wall without a
  header.
- **2026-11-24 (4):** Roof changed to a green roof. Compared headroom
  at pitches from 1.5° to 10° (see Q-ROOF-2). **Next:** choose the pitch
  (3° suggested), then the door (Q-OPN-1) and Q-FND-1b.
- **2026-11-24 (3):** Height reference set to the underside of the sill
  beams (Q-REG-1). Headroom is now about 1665 at the front and 2125 at the
  back. **Next:** Q-FND-1b, the door size (Q-OPN-1), roof pitch and material
  (Q-ROOF-2, Q-ROOF-3).
- **2026-11-24 (2):** The ground beyond the tubes now follows the
  best-fit plane instead of being extended level.
- **2026-11-24:** Added the site levels from `docs/concrete.csv`: measured
  tube tops and rock depths, a transparent ground surface, and the threshold
  beam. **Next:** how the beams bear across the gap above the tubes
  (Q-FND-1b), the door size (Q-OPN-1), and which ground level the 2.5 m is
  measured from (Q-REG-1).
- **2026-11-23 (3):** Orientation fixed (back = north = sea). Added the
  site's tube numbers 1–15 to the model for checking. **Next:** confirm the
  numbering (Q-FND-4), then give the ground height at each tube (Q-FND-1).
- **2026-11-23 (2):** Saw the model in the OCP viewer. Size and roof shape
  confirmed. Door moved to the left gable wall. **Next:** Q-SITE-1 (how the
  model's front, back, left and right line up with the site), then the door
  size and the height rule.
- **2026-11-23:** Chose the tool. Built a prototype with the as-built
  foundation and floor, and placeholder walls, roof and openings. Generated
  cut list. **Next:** answer the open questions, starting with the height
  rule (Q-REG-1, Q-FND-1), roof shape (Q-ROOF-1..3) and the door
  (Q-OPN-1), because they set the overall shape.
