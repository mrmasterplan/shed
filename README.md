# Shed

A parametric 3D model of a timber shed (4.8 × 2.8 m frame, inside the 3 × 5 m limit) on a coastal site in Iceland,
built down to each piece of timber. The model is used to decide where doors and
windows go, to work out the framing around them and the roof, and to produce a
cut list and shopping list.

The shed will be used for shelter, tool storage and occasional overnight stays
until a house is built on the site. After that it will be the boat shed.

- **Design facts, decisions, assumptions and open questions:** [docs/DESIGN.md](docs/DESIGN.md)
- **Build sequence and stopping points:** [docs/BUILD_SEQUENCE.md](docs/BUILD_SEQUENCE.md)
  (each step can be shown in the viewer: `uv run shed show stage N`)
- **Current cut list and shopping list (generated):** [CUTLIST.md](CUTLIST.md)
- **Rough materials budget (BYKO, Húsasmiðjan, BAUHAUS):** [docs/BUDGET.md](docs/BUDGET.md)

> **Status:** the foundation and floor match what has been built. The walls,
> roof and openings are **placeholders** until the real design is filled in
> (see the open questions in [docs/DESIGN.md](docs/DESIGN.md)).

## Tooling

The model is Python code using [build123d](https://build123d.readthedocs.io), a
CAD library built on OpenCascade, the same geometry kernel FreeCAD uses. It was
chosen because:

- The model is plain text in git, so every change can be reviewed and reverted.
- Changes can be scripted from a written description, for example with Claude Code.
- It produces real solids, so angled cuts, birdsmouths and notches are exact,
  and STEP export lets the model be opened in FreeCAD, Onshape and others.
- Cut lists and shopping lists are computed from the same pieces that are drawn.

The alternatives considered were FreeCAD (GUI plus Python), OpenSCAD (only
simple solids, awkward for cut lists), SketchUp (the free version can't run
scripts) and Onshape (browser-based, can't be scripted from here).

## Getting started

Requirements: [uv](https://docs.astral.sh/uv/), plus VS Code with the
**OCP CAD Viewer** extension (`bernhard-42.ocp-cad-viewer`).

```sh
uv sync                 # install dependencies (first time)
uv run shed show        # send the model to the OCP CAD Viewer
uv run shed show roof   # only the groups whose names start with "roof"
uv run shed show stage 4  # as built at the end of step 4 (or a stop: stage C)
uv run shed export      # write CUTLIST.md and out/shed.step, out/shed.glb
```

`shed show` needs the viewer to be open first: in VS Code press Cmd+Shift+P and
run **OCP CAD Viewer: Open viewer**. In the viewer's tree, each group
(foundation, floor, wall-front, …, roof) and each piece can be shown or hidden.

`out/` is not in git. Open `out/shed.step` in FreeCAD or Onshape if you want
to measure or edit the model by hand there.

## Project layout

| File | Purpose |
|---|---|
| [src/shed/params.py](src/shed/params.py) | **Every dimension and design choice.** Most changes start here. |
| [src/shed/build.py](src/shed/build.py) | Builds the foundation, floor, walls (with openings) and roof from the params. Also holds the key-dimensions summary. |
| [src/shed/doors.py](src/shed/doors.py) | Bought units drawn in their openings: the BYKO double door and the Genua 550 window. |
| [src/shed/timber.py](src/shed/timber.py) | The modelling layer: `Model`, `Piece`, `stick()`, `block()`, `sheet()`, trims and cuts. |
| [src/shed/stages.py](src/shed/stages.py) | Which build step (docs/BUILD_SEQUENCE.md) each group of pieces belongs to. |
| [src/shed/cutlist.py](src/shed/cutlist.py) | Cut list, stock-length optimiser, sheet counts, and the CUTLIST.md report. |
| [src/shed/\_\_init\_\_.py](src/shed/__init__.py) | The `shed` command line (`show`, `export`). |
| [docs/DESIGN.md](docs/DESIGN.md) | Design record: site, rules, decisions, assumptions, open questions. |

## Model conventions

- Units are **millimetres** and **degrees**.
- **Origin** is the outer corner of the sill beams at the front-left, seen from
  outside the front wall. **X** runs along the 4.8 m length, **Y** across the
  2.8 m width (front wall at y = 0, back wall at y = 2800), **Z** is up.
  On site: **back = north = sea side**, so +X points east and +Y points north.
- **z = 0** is the top of the concrete sonotubes, which is the underside of the
  sill beams. The 2.5 m height limit is measured from here
  (`HEIGHT_REF_Z`). The measured ground comes from docs/concrete.csv.
- The sonotubes are numbered 1–15 as on site (see docs/DESIGN.md §4).
  `uv run shed show foundation labels` shows just the tubes with their numbers.
- The walls are named `front` (south), `right` (east), `back` (north), `left` (west), going round the
  building anticlockwise when seen from above. An opening's `pos` is measured
  from the **left end of the wall as seen from outside** to the centre of the
  opening.
- Every piece of timber is a `Piece` with its own local frame whose X axis runs
  along its length. That is how the cut list gets true lengths for sloped
  pieces and spots ends that aren't square ("angled").
- Pieces are named `group/part-NN`, for example `wall-front/stud-03`. Those
  names appear in the viewer, in CUTLIST.md and in the cutting plans.
- Sheet-goods spacing follows the sheet size: joists and rafters are at 610 mm
  centres (2440 / 4), so sheet ends always land on a joist or rafter.

## What the model checks

`uv run shed export` (and `show`) prints warnings, which are also written into
CUTLIST.md, for:

- an opening too close to a wall end for its posts
- a header that doesn't fit between an opening and the top plates

The key-dimensions table in CUTLIST.md shows the highest point above ground
(against the 2.5 m limit), the headroom at each wall, the floor height and the
birdsmouth depth.

## Working with Claude Code

Typical requests:

- "Move the front window 300 mm to the left and make it 1000 wide."
- "Change the roof to a gable roof with the ridge along the length, 20° pitch."
- "Use 45×120 studs and add 10 mm cladding battens and 22 mm cladding."
- "What is the tallest door I can fit in the right wall?"

Record design decisions in [docs/DESIGN.md](docs/DESIGN.md) (decision log), so
the reasons are kept alongside the numbers in `params.py`.
