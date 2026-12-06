"""make_loop_diagram.py - draw a schematic 1D vector-loop diagram from a stack CSV (M3 Day 1).

Each CSV row becomes one arrow: it starts where the previous arrow ended and points + (right)
or - (left) by sign * nominal. The red arrow at the bottom is the gap = sum(sign * nominal).
Rows with nominal 0 (position, float, runout) are drawn as a dot with their +/- tolerance.
This is the quick "hand sketch" version. For the portfolio, also draw the loop over a
TechDraw section view (see day1-loop-diagrams.md).

Run in the FreeCAD Python console:
    M3_DIR = r"C:\\path\\to\\engineer-track\\M3-tolerance-stack-up"
    exec(open(M3_DIR + r"\\tools\\make_loop_diagram.py").read())
or headless: freecadcmd tools/make_loop_diagram.py   (needs matplotlib, bundled with FreeCAD 1.1.4)
Optional before exec: STACKS = ["S1"] . Writes stacks/<stack>-loop.png.
"""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

M3_DIR = globals().get("M3_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(globals().get("__file__", "tools/x.py"))))
STACKS = globals().get("STACKS") or ["S1", "S2", "S3", "S3-bonus"]


def rows_of(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(l for l in f if l.strip() and not l.lstrip().startswith("#")))


for stack in STACKS:
    rows = rows_of(os.path.join(M3_DIR, "stacks", stack + ".csv"))
    n = len(rows)
    fig, ax = plt.subplots(figsize=(9, 0.7 * n + 2.2))
    x = 0.0
    span = max(abs(float(r["nominal"])) for r in rows) or 1.0
    for i, r in enumerate(rows):
        s, nom = int(r["sign"]), float(r["nominal"])
        tp, tm = float(r["tol_plus"]), float(r["tol_minus"])
        y = n - i
        tol = f"+{tp:g}/-{tm:g}" if tp != tm else f"±{tp:g}"
        label = f"{'+' if s > 0 else '−'} {r['name']}  {nom:g} {tol}"
        if nom == 0:
            ax.plot([x], [y], "o", color="#4a7bb7")
            ax.text(x + 0.02 * span, y + 0.15, label, fontsize=9)
        else:
            x2 = x + s * nom
            ax.annotate("", xy=(x2, y), xytext=(x, y),
                        arrowprops=dict(arrowstyle="->", color="#4a7bb7", lw=2))
            ax.text(min(x, x2), y + 0.15, label, fontsize=9)
            ax.plot([x, x], [y - 0.4, y + 0.4], color="grey", lw=0.6)
            x = x2
        ax.plot([x, x], [y - 0.4, y + 0.4], color="grey", lw=0.6)
    gap = sum(int(r["sign"]) * float(r["nominal"]) for r in rows)
    ax.annotate("", xy=(gap, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="<->", color="red", lw=2))
    ax.text(0, -0.5, f"gap = Σ(sign × nominal) = {gap:g} mm (red)", color="red", fontsize=10)
    ax.axvline(0, color="black", lw=0.8, ls=":")
    ax.set_ylim(-1, n + 1)
    ax.set_yticks([])
    ax.set_xlabel("position along the loop direction [mm]  (+ = right)")
    ax.set_title(f"{stack}: vector loop (schematic, from stacks/{stack}.csv)")
    fig.tight_layout()
    out = os.path.join(M3_DIR, "stacks", stack + "-loop.png")
    fig.savefig(out, dpi=120)
    plt.close(fig)
    print("Wrote", out, "| nominal gap", round(gap, 4))
