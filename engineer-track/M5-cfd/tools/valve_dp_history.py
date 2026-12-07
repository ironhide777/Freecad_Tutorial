#!/usr/bin/env python3
"""M5 Day 6 answer key: valve pressure-drop history (is dp still moving?).

Reads every saved iteration folder of a solved valve case and prints / writes the tap pressure
drop, the valve-only dp and K at each one. Use it after a run that saved more than the last
iteration (controlDict: writeInterval 20; purgeWrite 0 -- or CfdOF Solver: SteadyWriteInterval 20,
PurgeWrite 0), then reconstructPar if the run was parallel.

  python3 tools/valve_dp_history.py cases/valve-open50                  # prints the table
  python3 tools/valve_dp_history.py cases/valve-open50 results/valve-open50-dp-history.csv
  python3 tools/valve_dp_history.py <any case dir> out.csv --name open50  # case name for the tap positions

Needs results/valve-fluid.csv (tap positions) and results/valve-cv.csv (pipe-only dp and flow)
from make_valve_fluid.py / foam_valve.py. Pure Python (tools/foamio.py), no OpenFOAM call.
"""
import csv, math, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M5 = os.environ.get("M5_DIR", HERE)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import foamio

def main():
    argv = sys.argv[1:]
    name = None
    if "--name" in argv:
        i = argv.index("--name"); name = argv[i + 1]; del argv[i:i + 2]
    case = argv[0]
    out = argv[1] if len(argv) > 1 else None
    name = name or os.path.basename(os.path.normpath(case)).replace("valve-", "")
    rho = 998.2
    for r in csv.DictReader(open(os.path.join(M5, "valve-cfd-params.csv"))):
        if r["alias"] == "rho": rho = float(r["value"])
    g = {r["case"]: r for r in csv.DictReader(open(os.path.join(M5, "results", "valve-fluid.csv")))}[name]
    cv = {r["case"]: r for r in csv.DictReader(open(os.path.join(M5, "results", "valve-cv.csv")))}
    dp_pipe, Q = float(cv["pipe"]["dp_taps_Pa"]), float(cv["pipe"]["Q_m3s"])
    V = Q / (math.pi * 0.05 ** 2 / 4)
    m = foamio.Mesh(case)
    fu = m.plane_faces(0, float(g["x_tap_up"]) * 1e-3)
    fd = m.plane_faces(0, float(g["x_tap_dn"]) * 1e-3)
    times = sorted((d for d in os.listdir(case)
                    if d != "0" and d.replace(".", "").isdigit() and os.path.isfile(os.path.join(case, d, "p"))),
                   key=float)
    rows = []
    for t in times:
        p, _ = m.field("p", t)                       # kinematic p (m2/s2) from simpleFoam
        pu, _ = m.plane_average(fu, p, 0); pd, _ = m.plane_average(fd, p, 0)
        dpt = rho * (pu - pd); dpv = dpt - dp_pipe
        rows.append(dict(iteration=int(float(t)), dp_taps_Pa=round(dpt, 1), dp_valve_Pa=round(dpv, 1),
                         K=round(dpv / (0.5 * rho * V * V), 4)))
        print(rows[-1])
    if len(rows) > 1:
        ks = [r["K"] for r in rows]
        mean = sum(ks) / len(ks)
        print(f"K mean {mean:.4f}, min {min(ks):.4f}, max {max(ks):.4f}, "
              f"spread +/-{(max(ks) - min(ks)) / 2 / mean * 100:.2f} % over {len(ks)} saves")
    if out:
        with open(out, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
    main()
