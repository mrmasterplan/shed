"""Construction stages, as in docs/BUILD_SEQUENCE.md: which pieces are in
place at the end of each step. `uv run shed show stage N` shows the model at
the end of step N (or at a stop: A, B, C, D)."""

from __future__ import annotations

from .timber import Piece

# step: (title, stop)
STAGES = {
    0: ("Concrete foundations (as built)", None),
    1: ("Undercarriage: sill beams, threshold beam, joists, deck ledgers", "A"),
    2: ("Walls, stick-built on the beams", None),
    3: ("Rafters, tied down", "B"),
    4: ("Roof deck, raised edge and membrane", "C"),
    5: ("Wall sheathing and facade foil (one wall at a time)", "D"),
    6: ("Door and windows with their head and sill flashings, floor deck", None),
    7: ("Outside: battens, boards down to the gravel, window linings, fascia, drip trim, "
        "gutter, downpipe, cap flashing, gravel strip", None),
    8: ("Green roof: separation profiles, gravel and soil", None),
}
STOPS = {stop: step for step, (_, stop) in STAGES.items() if stop}

# (group prefix, step); the first match wins
RULES = [
    ("ground", 0), ("labels", 0), ("foundation", 0),
    ("floor/deck", 6), ("floor/", 1),
    ("wall-", 2),
    ("roof/rafter", 3),
    ("roof/deck", 4), ("roof/edge", 4), ("roof/membrane", 4),
    ("roof/profile", 8), ("roof/gravel", 8), ("roof/soil", 8),
    ("roof/", 7),
    ("cladding-", None),  # see below
    ("door", 6), ("window", 6),
    ("site/", 7),
]


def stage_of(p: Piece) -> int:
    for prefix, step in RULES:
        if p.group.startswith(prefix):
            if prefix == "cladding-":
                if p.group.endswith("/sheathing"):
                    return 5
                if p.group.endswith(("/head-flashing", "/sill-flashing")):
                    return 6  # fitted with the units; the head flashing goes behind the foil
                return 7
            return step
    raise ValueError(f"{p.name}: no build stage for group {p.group!r}")


def parse(arg: str) -> int:
    """A step number (0-8) or a stop letter (A-D)."""
    if arg.upper() in STOPS:
        return STOPS[arg.upper()]
    step = int(arg)
    if step not in STAGES:
        raise ValueError(f"no step {step}")
    return step
