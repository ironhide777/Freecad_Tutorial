"""
M4 Day 2: mesh convergence on the cantilever from fem_verify.py.

Shows the two behaviours you must be able to tell apart:
  - a real result (tip deflection, mid-span stress) settles as the mesh gets finer
  - a singularity (peak von Mises on the fully fixed face) keeps climbing

Run:
  freecadcmd -c "M4_DIR=r'<repo>/engineer-track/M4-fea'; exec(open(M4_DIR+'/convergence.py').read())"
Writes results/convergence.csv.
"""
import csv
import os

M4_DIR = globals().get("M4_DIR") or os.path.dirname(os.path.abspath(__file__))
SIZES = globals().get("SIZES", [20.0, 10.0, 6.0, 4.0])   # mm, Gmsh max element size

g = {"M4_DIR": M4_DIR, "NO_RUN": True}          # load fem_verify without running it
exec(open(os.path.join(M4_DIR, "fem_verify.py")).read(), g)

rows = []
for h in SIZES:
    (_, tip, tip_hand, n), (_, sx, sx_hand, _) = g["case_cantilever"](mesh_mm=h)
    peak = g["LAST_PEAK_VM"]
    rows.append([h, n, round(tip, 4), round(sx, 2), round(peak, 1)])
    print(f"h={h:5.1f} mm  nodes={n:7d}  tip={tip:.4f} (hand {tip_hand:.4f})  "
          f"sx_mid={sx:.2f} (hand {sx_hand:.2f})  peak_vM_root={peak:.1f}")

os.makedirs(os.path.join(M4_DIR, "results"), exist_ok=True)
with open(os.path.join(M4_DIR, "results", "convergence.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["mesh_mm", "nodes", "tip_mm", "sigma_x_mid_MPa", "peak_vonMises_root_MPa"])
    w.writerows(rows)
