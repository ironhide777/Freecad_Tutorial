"""M5 Day 8 answer key: report charts from the results CSVs (matplotlib).

Run with any Python that has matplotlib. FreeCAD's own Python has it, so the easiest way is the
FreeCAD Python console:
    M5_DIR = r"C:\\path\\to\\Freecad_Tutorial\\engineer-track\\M5-cfd"; exec(open(M5_DIR + r"\\tools\\plot_m5_results.py").read())
or a terminal:  python tools/plot_m5_results.py
Reads:  results/valve-cv.csv, results/valve-open50-dp-history.csv, results/valve-open100-dp-history.csv,
        results/pipe-convergence.csv, and cases/valve-*/log.simpleFoam if the runs are on disk
Writes: results/valve-residuals.csv and results/valve-velocity.png (only when cases/ exist), results/valve-cv.png,
        results/valve-convergence.png, results/pipe-convergence.png
"""
import csv, os, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

if "M5_DIR" in globals():
    M5 = M5_DIR
elif "__file__" in globals():
    M5 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
else:
    M5 = os.getcwd()
RES = os.path.join(M5, "results")

def rows(name):
    path = os.path.join(RES, name)
    return list(csv.DictReader(open(path))) if os.path.isfile(path) else []

# ---------- 1. residual history from the solver logs -> results/valve-residuals.csv ----------
res = []
for case in ["pipe", "open100", "open50"]:
    log = os.path.join(M5, "cases", f"valve-{case}", "log.simpleFoam")
    if not os.path.isfile(log):
        continue
    for blk in re.split(r"^Time = ", open(log, errors="ignore").read(), flags=re.M)[1:]:
        it = int(blk.split()[0])
        p = re.search(r"Solving for p, Initial residual = ([0-9.e+-]+)", blk)
        u = re.search(r"Solving for Ux, Initial residual = ([0-9.e+-]+)", blk)
        if p and u and (it % 10 == 0 or it == 1):
            res.append(dict(case=case, iteration=it, p_initial_residual=float(p.group(1)),
                            Ux_initial_residual=float(u.group(1))))
if res:
    with open(os.path.join(RES, "valve-residuals.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
else:
    res = [dict(case=r["case"], iteration=int(r["iteration"]), p_initial_residual=float(r["p_initial_residual"]),
                Ux_initial_residual=float(r["Ux_initial_residual"])) for r in rows("valve-residuals.csv")]

# ---------- 2. valve K and Cv vs typical gate-valve values ----------
cv = {r["case"]: r for r in rows("valve-cv.csv")}
if "open100" in cv and "open50" in cv:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8))
    labels = ["100 % open", "50 % travel"]
    k_cfd = [float(cv["open100"]["K"]), float(cv["open50"]["K"])]
    k_typ = [0.15, 2.1]                                   # typical gate valve, open literature (text in Day 6)
    x = range(2)
    a1.bar([i - 0.2 for i in x], k_cfd, 0.4, label="CFD (this model)")
    a1.bar([i + 0.2 for i in x], k_typ, 0.4, label="typical gate valve", color="0.7")
    for i, v in enumerate(k_cfd):
        a1.text(i - 0.2, v, f"{v:.3g}", ha="center", va="bottom", fontsize=9)
    a1.set_xticks(list(x)); a1.set_xticklabels(labels); a1.set_ylabel("loss coefficient K [-]")
    a1.set_title("K = dp / (0.5 rho V^2)"); a1.legend(fontsize=8)
    c = [float(cv["open100"]["Cv_gpm_psi"]), float(cv["open50"]["Cv_gpm_psi"])]
    kv = [float(cv["open100"]["Kv_m3h_bar"]), float(cv["open50"]["Kv_m3h_bar"])]
    a2.bar([i - 0.2 for i in x], c, 0.4, label="Cv [US gpm/psi^0.5]")
    a2.bar([i + 0.2 for i in x], kv, 0.4, label="Kv [m3/h/bar^0.5]")
    for i in x:
        a2.text(i - 0.2, c[i], f"{c[i]:.0f}", ha="center", va="bottom", fontsize=9)
        a2.text(i + 0.2, kv[i], f"{kv[i]:.0f}", ha="center", va="bottom", fontsize=9)
    a2.set_xticks(list(x)); a2.set_xticklabels(labels); a2.set_title("Flow coefficients (Cv = 1.156 Kv)")
    a2.legend(fontsize=8)
    fig.suptitle("NPS 2 gate valve (M2 placeholder dims), water 2 m/s, Re 9.9e4, k-omega SST", fontsize=10)
    fig.tight_layout(); fig.savefig(os.path.join(RES, "valve-cv.png"), dpi=130); plt.close(fig)
    print("wrote results/valve-cv.png")

# ---------- 3. convergence: residuals + dp history ----------
h50, h100 = rows("valve-open50-dp-history.csv"), rows("valve-open100-dp-history.csv")
if res or h50:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8))
    for case, col in [("pipe", "C2"), ("open100", "C0"), ("open50", "C3")]:
        r = [d for d in res if d["case"] == case]
        if r:
            a1.semilogy([d["iteration"] for d in r], [d["p_initial_residual"] for d in r], col, label=f"{case} p")
    a1.axhline(1e-4, color="k", ls="--", lw=0.8); a1.text(30, 1.3e-4, "residualControl p 1e-4", fontsize=8)
    a1.set_xlabel("iteration"); a1.set_ylabel("initial residual"); a1.set_title("Residuals"); a1.legend(fontsize=8)
    for h, col, lab in [(h50, "C3", "open50"), (h100, "C0", "open100")]:
        if h:
            k = [float(d["K"]) for d in h]; m = sum(k) / len(k)
            a2.plot([int(d["iteration"]) for d in h], [v / m for v in k], col + "o-", ms=3,
                    label=f"{lab}: K mean {m:.3g}, spread +/-{(max(k) - min(k)) / 2 / m * 100:.2f} %")
    a2.set_ylim(0.99, 1.01); a2.set_xlabel("iteration"); a2.set_ylabel("K / mean K")
    a2.set_title("Valve K history (the number you report)"); a2.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(RES, "valve-convergence.png"), dpi=130); plt.close(fig)
    print("wrote results/valve-convergence.png")

# ---------- 4. pipe mesh convergence (Day 4) ----------
pc = rows("pipe-convergence.csv")
pts = []
for r in pc:
    m = re.search(r"\((\d+)x(\d+), (\d+) cells\)", r["quantity"])
    if m and r["quantity"].startswith("dp/dx"):
        pts.append((int(m.group(3)), float(r["cfd"]), float(r["reference"])))
if pts:
    fig, ax = plt.subplots(figsize=(5.5, 3.8))
    ax.semilogx([p[0] for p in pts], [p[1] for p in pts], "o-", label="CFD laminar pipe, Re 100")
    ax.axhline(pts[0][2], color="k", ls="--", lw=0.8, label=f"Hagen-Poiseuille {pts[0][2]:.4g} Pa/m")
    for n, v, ref in pts:
        ax.annotate(f"{(v - ref) / ref * 100:+.2f} %", (n, v), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8)
    ax.margins(x=0.15, y=0.2)
    ax.set_xlabel("cells"); ax.set_ylabel("dp/dx [Pa/m]"); ax.set_title("Pipe mesh convergence (Day 4)")
    ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(os.path.join(RES, "pipe-convergence.png"), dpi=130)
    plt.close(fig); print("wrote results/pipe-convergence.png")

# ---------- 5. velocity on the symmetry plane (needs the solved cases on disk) ----------
def sym_plane(case):
    import sys
    sys.path.insert(0, os.path.join(M5, "tools"))
    import foamio
    m = foamio.Mesh(case)
    U, _ = m.field("U")
    polys, vals = [], []
    for f in m.patch_faces("symmetry"):
        polys.append([(m.pts[i][0] * 1000, m.pts[i][2] * 1000) for i in m.faces[f]])
        u = U[m.owner[f]]; vals.append((u[0] ** 2 + u[1] ** 2 + u[2] ** 2) ** 0.5)
    return polys, vals

cases = [c for c in ["open100", "open50"] if os.path.isdir(os.path.join(M5, "cases", f"valve-{c}"))]
if cases:
    from matplotlib.collections import PolyCollection
    fig, axs = plt.subplots(len(cases), 1, figsize=(7.5, 2.4 * len(cases)), squeeze=False)
    for ax, c in zip(axs[:, 0], cases):
        polys, vals = sym_plane(os.path.join(M5, "cases", f"valve-{c}"))
        pc = PolyCollection(polys, array=vals, cmap="viridis", edgecolors="face", linewidths=0.2)
        pc.set_clim(0, 5); ax.add_collection(pc)
        ax.set_xlim(-150, 300); ax.set_ylim(-40, 125); ax.set_aspect("equal")
        k = cv.get(c, {}).get("K", "")
        ax.set_title(f"{c}: |U| on the symmetry plane (K = {float(k):.3g})" if k else c, fontsize=10)
        ax.set_ylabel("z [mm]")
        fig.colorbar(pc, ax=ax, label="|U| [m/s]", fraction=0.04, pad=0.02)
    axs[-1, 0].set_xlabel("x [mm] (flow left to right; pipe ends at -400 and +500 not shown)")
    fig.tight_layout(); fig.savefig(os.path.join(RES, "valve-velocity.png"), dpi=130); plt.close(fig)
    print("wrote results/valve-velocity.png")
