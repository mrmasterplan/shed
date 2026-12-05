"""Parametric timber model of a 3 x 5 m shed.

    uv run shed show            # send the model to the OCP CAD Viewer
    uv run shed show roof       # only the groups whose names start with "roof"
    uv run shed show stage 4    # as built at the end of step 4 (docs/BUILD_SEQUENCE.md)
    uv run shed show stage C    # at a stop: A, B, C or D
    uv run shed export          # write out/ (STEP, glTF) and CUTLIST.md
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


VIEWER_HELP = """\
No OCP CAD Viewer is running. In VS Code:
  1. Open the command palette (Cmd+Shift+P)
  2. Run "OCP CAD Viewer: Open viewer"  (or click the OCP icon in the
     activity bar and press the viewer button)
  3. Run `uv run shed show` again.
"""


def _viewer_running(ports=range(3939, 3950)) -> bool:
    import socket

    for port in ports:
        with socket.socket() as s:
            s.settimeout(0.2)
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return True
    return False


def show(groups: list[str]):
    if not _viewer_running():
        print(VIEWER_HELP, file=sys.stderr)
        sys.exit(1)
    from ocp_vscode import show as ocp_show

    from .stages import STAGES, parse, stage_of

    m, _ = _build()
    if "stage" in groups:
        i = groups.index("stage")
        step = parse(groups[i + 1])
        groups = groups[:i] + groups[i + 2:]
        m.pieces = [p for p in m.pieces if stage_of(p) <= step]
        title, stop = STAGES[step]
        print(f"step {step}{f' (stop {stop})' if stop else ''}: {title}", file=sys.stderr)
    c = m.to_compound()
    if groups:
        c.children = [ch for ch in c.children if any(ch.label.startswith(gr) for gr in groups)]
    ocp_show(c, names=None)


def export():
    from build123d import export_gltf, export_step

    from .build import summary
    from .cutlist import timber_report

    from .stages import stage_of

    m, g = _build()
    for p in m.pieces:  # every piece must belong to a build step
        stage_of(p)
    # The report measures every piece; do it before the 3D export, which
    # meshes the shapes and makes measuring them afterwards very slow.
    report = timber_report(m)
    head, rest = report.split("\n", 1)
    (ROOT / "CUTLIST.md").write_text(head + "\n\n" + summary(m, g) + rest)
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    c = m.to_compound()
    export_step(c, out / "shed.step")
    export_gltf(c, str(out / "shed.glb"), binary=True, linear_deflection=0.5, angular_deflection=0.5)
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
