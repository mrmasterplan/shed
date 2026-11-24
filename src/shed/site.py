"""Site measurements from docs/concrete.csv.

The CSV was measured with a laser level on a tripod at an arbitrary height.
Readings are in cm *below* the laser line (bigger = lower). Columns:

    hole no.                    site tube number (see docs/DESIGN.md §4)
    bottom                      reading at the bottom of the hole (rock)
    top                         reading at ground level next to the hole
    tube height above hole      how far the cast tube stands above the ground
    depth                       bottom - top

Model zero (z = 0) is the underside of the sill beams. It is set 2 cm above
the top of tube 1, which was finished at ground level (see LASER_ZERO in
params.py).
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

from . import params as P

CSV = Path(__file__).resolve().parents[2] / "docs" / "concrete.csv"


@dataclass(frozen=True)
class Tube:
    number: int
    bottom: float  # z of rock at the bottom of the hole (mm)
    ground: float  # z of ground at the hole (mm)
    top: float  # z of the top of the cast concrete (mm)


def _z(reading_cm: float) -> float:
    return (P.LASER_ZERO - reading_cm) * 10


def tubes() -> dict[int, Tube]:
    out = {}
    with CSV.open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            n = int(row["hole no."])
            top = float(row["top"])
            out[n] = Tube(
                number=n,
                bottom=_z(float(row["bottom"])),
                ground=_z(top),
                top=_z(top - float(row["tube height above hole"])),
            )
    return out
