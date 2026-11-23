"""Parametric timber model of a 3 x 5 m shed.

    uv run shed show     # send the model to the OCP CAD Viewer
    uv run shed export   # write out/ (STEP, glTF) and CUTLIST.md
"""

import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _build():
    from .build import build

    t = time.time()
    m, g = build()
    print(f"built {len(m.pieces)} pieces in {time.time() - t:.1f}s", file=sys.stderr)
    for w in m.warnings:
        print(f"WARNING: {w}", file=sys.stderr)
    return m, g


def show(groups: list[str]):
    from ocp_vscode import show as ocp_show

    m, _ = _build()
    c = m.to_compound()
    if groups:
        c.children = [ch for ch in c.children if any(ch.label.startswith(gr) for gr in groups)]
    ocp_show(c, names=None)


def export():
    from build123d import export_gltf, export_step

    from .build import summary
    from .cutlist import timber_report

    m, g = _build()
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    c = m.to_compound()
    export_step(c, out / "shed.step")
    export_gltf(c, str(out / "shed.glb"), binary=True, linear_deflection=0.5, angular_deflection=0.5)
    report = timber_report(m)
    head, rest = report.split("\n", 1)
    (ROOT / "CUTLIST.md").write_text(head + "\n\n" + summary(m, g) + rest)
    print(f"wrote {out}/shed.step, {out}/shed.glb, CUTLIST.md", file=sys.stderr)


def main():
    args = sys.argv[1:]
    cmd = args[0] if args else "show"
    if cmd == "show":
        show(args[1:])
    elif cmd == "export":
        export()
    else:
        print(__doc__)
        sys.exit(1)
