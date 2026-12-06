"""run_stacks.py - solve every M3 stack with stackup.py and write the results folder.

Answer key for M3 Day 3 (try writing your own ~20-line version first).
Run from the FreeCAD Python console:
    M3_DIR = r"C:\\path\\to\\Freecad_Tutorial\\engineer-track\\M3-tolerance-stack-up"
    exec(open(M3_DIR + r"\\run_stacks.py").read())
or headless:  freecadcmd run_stacks.py      (or plain python3 with numpy + matplotlib)
Optional variables set before exec: N (Monte Carlo samples, default 1,000,000), SEED (random seed,
default 1 - same seed = same numbers every run), PLOTS (default True).
Headless with options:  freecadcmd -c "N=100000; SEED=7; exec(open('run_stacks.py').read())"
Writes: results/summary.csv, results/<stack>-report.txt, results/<stack>-hist.png, results/<stack>-contrib.png
"""
import csv, os, sys

M3_DIR = globals().get("M3_DIR") or os.path.dirname(os.path.abspath(globals().get("__file__", "run_stacks.py")))
if M3_DIR not in sys.path:
    sys.path.insert(0, M3_DIR)
import importlib, stackup
importlib.reload(stackup)          # pick up edits when re-run in the same FreeCAD session
from stackup import Stack

N = int(globals().get("N", 1_000_000))
SEED = int(globals().get("SEED", 1))
PLOTS = globals().get("PLOTS", True)

# stack file, LSL, USL  (requirements are PLACEHOLDERS - see each CSV header)
STACKS = [
    ("S1", 0.0, None),        # wedge seats before the stem bottoms: gap >= 0
    ("S2", 3.0, None),        # gland follower travel left >= 3.0 mm
    ("S3", 0.0, None),        # stem radial clearance > 0, position at MMC, bonus not used
    ("S3-bonus", 0.0, None),  # same, full bonus added as if independent (pessimistic comparison)
]

res_dir = os.path.join(M3_DIR, "results")
os.makedirs(res_dir, exist_ok=True)
rows = []
for name, lsl, usl in STACKS:
    s = Stack.from_csv(os.path.join(M3_DIR, "stacks", name + ".csv"), name=name, lsl=lsl, usl=usl)
    rep = s.report(N, SEED)
    print(rep, "\n")
    with open(os.path.join(res_dir, name + "-report.txt"), "w") as f:
        f.write(rep + "\n")
    wc, rs, mr, mc = s.worst_case(), s.rss(), s.rss(1.5), s.monte_carlo(N, SEED)
    z = (mc["mean"] - lsl) / mc["sigma"] if lsl is not None else float("nan")
    top = max(s.contributions().items(), key=lambda kv: kv[1])
    rows.append([name, lsl, usl, round(s.nominal, 4), round(s.mean, 4),
                 round(wc["min"], 4), round(wc["max"], 4), round(wc["tol"], 4),
                 round(rs["tol"], 4), round(rs["min"], 4), round(mr["tol"], 4), round(mr["min"], 4),
                 round(mc["mean"], 4), round(mc["sigma"], 4), round(mc["min"], 4), round(mc["ppm_out"], 1),
                 round(z, 2), N, f"{top[0]} ({top[1]:.1f} %)"])
    if PLOTS:
        try:
            s.plot(os.path.join(res_dir, name), N, SEED)
        except ImportError:
            print("matplotlib missing - skipping plots for", name)

with open(os.path.join(res_dir, "summary.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["stack", "LSL", "USL", "nominal", "mean", "WC_min", "WC_max", "WC_tol",
                "RSS_tol", "RSS_min", "MRSS_tol", "MRSS_min", "MC_mean", "MC_sigma", "MC_min",
                "MC_ppm_out", "Z_LSL", "MC_n", "top_contributor"])
    w.writerows(rows)
print("Wrote", os.path.join(res_dir, "summary.csv"))
