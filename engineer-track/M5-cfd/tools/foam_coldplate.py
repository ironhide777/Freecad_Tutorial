#!/usr/bin/env python3
"""M5 Day 7 answer key: battery cold-plate channel, laminar flow + heat pick-up, plain OpenFOAM.

One of N identical straight channels (cold-plate-params.csv), half width modelled (symmetry plane
at the channel centre). Water, laminar, steady. Solver: buoyantSimpleFoam with constant density
(rhoConst), constant cp/mu (hConst/const) and gravity switched off, i.e. forced convection with an
energy equation. This is the same solver CfdOF picks for "Steady + Laminar + Isothermal unticked".
Heat input: a uniform heat flux on the channel floor (externalWallHeatFluxTemperature, mode flux).
FLUID ONLY - no conjugate heat transfer: the aluminium plate, fins and cell contact resistance are
NOT modelled, so the wall temperature is the wetted-floor temperature, not the cell temperature.

Verified with OpenFOAM.com v1912 (Debian apt) on Linux. On Windows run it in a WSL / blueCFD-Core
terminal where `buoyantSimpleFoam -help` works.

  python3 tools/foam_coldplate.py            # mesh + solve + post
  python3 tools/foam_coldplate.py --post     # post-process the existing run only
  python3 tools/foam_coldplate.py --np 1     # serial (default 2 cores)
  python3 tools/foam_coldplate.py --study    # also 6x6 and 18x18 cross-section meshes (cases/coldplate-n6, -n18)
Case: cases/coldplate/ (git-ignored). Results: results/coldplate.csv

Checks written to the CSV:
  1. energy balance: outlet mass-weighted bulk dT  vs  hand dT = Q / (m_dot cp)
  2. developed dp/dx -> Darcy f*Re  vs  exact rectangular-duct series (Shah & London fRe = 62.19 at aspect 0.5)
  3. max heated-wall temperature (no hand value: thermally developing flow; sanity only)
Post-processing is done in Python (tools/foamio.py) because every function object in the apt build of
v1912 stops with: error in IOstream "sha1".
"""
import csv, math, os, shutil, subprocess, sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
import foamio  # noqa: E402

try:
    M5 = M5_DIR  # set in the FreeCAD / Python console before exec()
except NameError:
    M5 = os.environ.get("M5_DIR", os.path.dirname(TOOLS))

# Debian/Ubuntu apt OpenFOAM v1912 runs from /usr/bin but needs these (sourcing its bashrc fails)
if "WM_PROJECT_DIR" not in os.environ and os.path.isdir("/usr/share/openfoam/etc"):
    os.environ["WM_PROJECT_DIR"] = "/usr/share/openfoam"
    os.environ["FOAM_ETC"] = "/usr/share/openfoam/etc"


def params():
    p = {}
    for r in csv.DictReader(open(os.path.join(M5, "cold-plate-params.csv"))):
        try:
            p[r["alias"]] = float(r["value"])
        except ValueError:
            p[r["alias"]] = r["value"]
    return p


def derived(P):
    """hand numbers, per channel, SI"""
    d = {}
    mm = 1e-3
    w, h, L = P["ch_w"] * mm, P["ch_h"] * mm, P["ch_L"] * mm
    d["w"], d["h"], d["L"] = w, h, L
    d["A"] = w * h
    d["Dh"] = 4 * d["A"] / (2 * (w + h))
    d["Vdot_ch"] = P["Q_flow"] / 60000.0 / P["n_channels"]          # m^3/s per channel
    d["U"] = d["Vdot_ch"] / d["A"]
    d["mdot_ch"] = P["rho"] * d["Vdot_ch"]
    d["Re"] = P["rho"] * d["U"] * d["Dh"] / P["mu"]
    d["Q_ch"] = P["Q_heat"] / P["n_channels"]
    d["q"] = d["Q_ch"] / (w * L)                                    # W/m^2 on the floor
    d["dT_hand"] = d["Q_ch"] / (d["mdot_ch"] * P["cp"])
    d["Le_h"] = 0.05 * d["Re"] * d["Dh"]                            # hydrodynamic entrance (approx.)
    d["Le_t"] = 0.05 * d["Re"] * P["Pr"] * d["Dh"]                  # thermal entrance (approx.)
    d["fRe_exact"] = fre_rect(h / w)
    d["fRe_SL"] = fre_shah_london(min(h, w) / max(h, w))
    d["dpdx_hand"] = d["fRe_exact"] / d["Re"] * 0.5 * P["rho"] * d["U"] ** 2 / d["Dh"]
    return d


def fre_rect(alpha, nterms=200):
    """Darcy f*Re for fully developed laminar flow in a rectangle (exact Fourier series).
    Mean velocity for sides 2a x 2b (b <= a): u_m = -(dp/dx) b^2/(3 mu) [1 - 192 b/(pi^5 a) sum tanh(n pi a/2b)/n^5]"""
    a, b = 1.0, min(alpha, 1 / alpha)          # half-sides, b <= a
    s = sum(math.tanh(n * math.pi * a / (2 * b)) / n ** 5 for n in range(1, 2 * nterms, 2))
    um_over = b * b / 3.0 * (1 - 192 * b / (math.pi ** 5 * a) * s)   # u_m * mu / (-dp/dx)
    Dh = 4 * (2 * a * 2 * b) / (2 * (2 * a + 2 * b))
    return 2 * Dh ** 2 / um_over                                      # f_D Re = 2 (dp/dx) Dh^2 / (mu u_m)


def fre_shah_london(alpha):
    """Shah & London (1978) curve fit, Fanning fRe x 4 = Darcy"""
    return 4 * 24 * (1 - 1.3553 * alpha + 1.9467 * alpha ** 2 - 1.7012 * alpha ** 3
                     + 0.9564 * alpha ** 4 - 0.2537 * alpha ** 5)


HDR = """FoamFile
{{
    version 2.0; format ascii; class {cls}; object {obj};
}}
"""


def w(case, rel, body, cls="dictionary"):
    path = os.path.join(case, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(HDR.format(cls=cls, obj=os.path.basename(rel)) + body)


def run(case, cmd, log):
    print("  $", cmd, flush=True)
    with open(os.path.join(case, "log." + log), "w") as f:
        r = subprocess.run(cmd, shell=True, cwd=case, stdout=f, stderr=subprocess.STDOUT)
    if r.returncode:
        raise SystemExit(f"{cmd} failed, see {case}/log.{log}")


def write_case(case, P, d, np_):
    if os.path.isdir(case):
        shutil.rmtree(case)
    L, yw, h = d["L"], d["w"] / 2, d["h"]
    nx, ny, nz = int(P["nx"]), int(P["ny"]), int(P["nz"])
    TK = P["T_in"] + 273.15
    # x: flow, y: across (y=0 side wall, y=w/2 symmetry at channel centre), z: depth (z=0 heated floor)
    w(case, "system/blockMeshDict", f"""convertToMeters 1;
vertices ( (0 0 0) ({L} 0 0) ({L} {yw} 0) (0 {yw} 0)
           (0 0 {h}) ({L} 0 {h}) ({L} {yw} {h}) (0 {yw} {h}) );
blocks ( hex (0 1 2 3 4 5 6 7) ({nx} {ny} {nz}) simpleGrading (1 1 1) );
boundary
(
    inlet         {{ type patch;    faces ((0 4 7 3)); }}
    outlet        {{ type patch;    faces ((1 2 6 5)); }}
    heatedFloor   {{ type wall;     faces ((0 3 2 1)); }}
    adiabaticWall {{ type wall;     faces ((0 1 5 4) (4 5 6 7)); }}
    symmetry      {{ type symmetry; faces ((3 7 6 2)); }}
);
""")
    w(case, "system/controlDict", f"""application buoyantSimpleFoam;
startFrom startTime; startTime 0; stopAt endTime; endTime {int(P['iters'])}; deltaT 1;
writeControl timeStep; writeInterval {int(P['iters'])}; purgeWrite 0;
writeFormat ascii; writePrecision 10; writeCompression off; timeFormat general; timePrecision 6;
runTimeModifiable true;
// no functions{{}}: function objects crash in the apt v1912 build (sha1 IOstream error)
""")
    w(case, "system/fvSchemes", """ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; }
divSchemes
{
    default none;
    div(phi,U) bounded Gauss linearUpwind grad(U);
    div(phi,h) bounded Gauss linearUpwind grad(h);
    div(phi,K) bounded Gauss linear;
    div(((rho*nuEff)*dev2(T(grad(U))))) Gauss linear;
}
laplacianSchemes { default Gauss linear corrected; }
interpolationSchemes { default linear; }
snGradSchemes { default corrected; }
""")
    w(case, "system/fvSolution", """solvers
{
    p_rgh { solver GAMG; smoother GaussSeidel; tolerance 1e-10; relTol 0.01; }
    "(U|h)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-12; relTol 0.1; }
}
SIMPLE
{
    momentumPredictor yes;
    nNonOrthogonalCorrectors 0;
    residualControl { p_rgh 1e-6; U 1e-7; h 1e-7; }
}
relaxationFactors
{
    fields { rho 1; p_rgh 0.3; }
    equations { U 0.7; h 0.7; }
}
""")
    w(case, "system/decomposeParDict", f"""numberOfSubdomains {np_};
method hierarchical;
hierarchicalCoeffs {{ n ({np_} 1 1); delta 0.001; order xyz; }}
""")
    kappa = P["mu"] * P["cp"] / P["Pr"]
    w(case, "constant/thermophysicalProperties", f"""thermoType
{{
    type heRhoThermo; mixture pureMixture; transport const; thermo hConst;
    equationOfState rhoConst; specie specie; energy sensibleEnthalpy;
}}
mixture
{{
    specie {{ molWeight 18.0; }}
    equationOfState {{ rho {P['rho']}; }}
    thermodynamics {{ Cp {P['cp']}; Hf 0; }}
    transport {{ mu {P['mu']}; Pr {P['Pr']}; }}   // k = mu cp / Pr = {kappa:.4f} W/(m K)
}}
""")
    w(case, "constant/turbulenceProperties", "simulationType laminar;\n")
    w(case, "constant/g", "dimensions [0 1 -2 0 0 0 0];\nvalue (0 0 0);   // gravity off: forced convection only\n",
      cls="uniformDimensionedVectorField")
    w(case, "constant/hRef", "dimensions [0 1 0 0 0 0 0];\nvalue 0;\n", cls="uniformDimensionedScalarField")

    U = d["U"]
    w(case, "0/U", f"""dimensions [0 1 -1 0 0 0 0];
internalField uniform ({U} 0 0);
boundaryField
{{
    inlet         {{ type fixedValue; value uniform ({U} 0 0); }}
    outlet        {{ type inletOutlet; inletValue uniform (0 0 0); value uniform ({U} 0 0); }}
    heatedFloor   {{ type noSlip; }}
    adiabaticWall {{ type noSlip; }}
    symmetry      {{ type symmetry; }}
}}
""", cls="volVectorField")
    for fld, outlet in (("p_rgh", "type fixedValue; value uniform 1e5;"), ("p", "type calculated; value uniform 1e5;")):
        other = "type fixedFluxPressure; value uniform 1e5;" if fld == "p_rgh" else "type calculated; value uniform 1e5;"
        w(case, f"0/{fld}", f"""dimensions [1 -1 -2 0 0 0 0];
internalField uniform 1e5;
boundaryField
{{
    inlet         {{ {other} }}
    outlet        {{ {outlet} }}
    heatedFloor   {{ {other} }}
    adiabaticWall {{ {other} }}
    symmetry      {{ type symmetry; }}
}}
""", cls="volScalarField")
    w(case, "0/T", f"""dimensions [0 0 0 1 0 0 0];
internalField uniform {TK};
boundaryField
{{
    inlet         {{ type fixedValue; value uniform {TK}; }}
    outlet        {{ type inletOutlet; inletValue uniform {TK}; value uniform {TK}; }}
    heatedFloor
    {{
        type externalWallHeatFluxTemperature;
        mode flux;
        q uniform {d['q']};          // W/m^2 = Q_channel / (w L)
        kappaMethod fluidThermo;
        value uniform {TK};
    }}
    adiabaticWall {{ type zeroGradient; }}
    symmetry      {{ type symmetry; }}
}}
""", cls="volScalarField")


def solve(case, np_):
    run(case, "blockMesh", "blockMesh")
    run(case, "checkMesh", "checkMesh")
    if np_ > 1:
        run(case, "decomposePar -force", "decomposePar")
        run(case, f"mpirun --oversubscribe -np {np_} buoyantSimpleFoam -parallel", "buoyantSimpleFoam")
        run(case, "reconstructPar -latestTime", "reconstructPar")
        for dname in os.listdir(case):
            if dname.startswith("processor"):
                shutil.rmtree(os.path.join(case, dname))
    else:
        run(case, "buoyantSimpleFoam", "buoyantSimpleFoam")


def solver_info(case):
    it, conv, last = 0, False, {}
    for line in open(os.path.join(case, "log.buoyantSimpleFoam")):
        if line.startswith("Time = "):
            it = int(float(line.split()[2]))
        elif "Solving for" in line and "Initial residual" in line:
            var = line.split("Solving for ")[1].split(",")[0]
            last[var] = float(line.split("Initial residual = ")[1].split(",")[0])
        elif "SIMPLE solution converged" in line:
            conv = True
    return it, conv, last


def post(case, P, d):
    m = foamio.Mesh(case)
    t = foamio.latest_time(case)
    Uc, Ub = m.field("U", t)
    pc, _ = m.field("p", t)
    Tc, Tb = m.field("T", t)
    TK = P["T_in"] + 273.15
    rho, cp = P["rho"], P["cp"]

    # 1. outlet bulk temperature (mass-flow weighted) and energy balance
    mflux = sT = 0.0
    for i, f in enumerate(m.patch_faces("outlet")):
        a, _ = foamio.face_geom(m.pts, m.faces[f])
        mf = rho * (Ub["outlet"][i][0] * a[0] + Ub["outlet"][i][1] * a[1] + Ub["outlet"][i][2] * a[2])
        mflux += mf; sT += mf * Tb["outlet"][i]
    T_out = sT / mflux
    dT = T_out - TK
    mdot_full = 2 * mflux                   # half model -> full channel
    Q_absorbed = mdot_full * cp * dT        # W per channel

    # inlet mass flow check
    min_ = 0.0
    for i, f in enumerate(m.patch_faces("inlet")):
        a, _ = foamio.face_geom(m.pts, m.faces[f])
        min_ += -rho * (Ub["inlet"][i][0] * a[0])
    # 2. developed pressure gradient (area-averaged p on two internal planes)
    x1, x2 = P["x_dp1"] * 1e-3, P["x_dp2"] * 1e-3
    p1, _ = m.plane_average(m.plane_faces(0, x1), pc, 0)
    p2, _ = m.plane_average(m.plane_faces(0, x2), pc, 0)
    dpdx = (p1 - p2) / (x2 - x1)
    fD = dpdx * d["Dh"] / (0.5 * rho * d["U"] ** 2)
    fRe = fD * d["Re"]
    # inlet-to-outlet static dp (area average of inlet patch p minus outlet 1e5)
    _, pb = m.field("p", t)
    si = sa = 0.0
    for i, f in enumerate(m.patch_faces("inlet")):
        A = abs(foamio.face_geom(m.pts, m.faces[f])[0][0]); si += pb["inlet"][i] * A; sa += A
    dp_total = si / sa - 1e5

    # 3. heated-wall temperature
    Tw = Tb["heatedFloor"]
    imax = max(range(len(Tw)), key=lambda i: Tw[i])
    fmax = list(m.patch_faces("heatedFloor"))[imax]
    xmax = foamio.face_geom(m.pts, m.faces[fmax])[1]
    Aw = sum(abs(foamio.face_geom(m.pts, m.faces[f])[0][2]) for f in m.patch_faces("heatedFloor"))
    Tw_mean = sum(Tw[i] * abs(foamio.face_geom(m.pts, m.faces[f])[0][2])
                  for i, f in enumerate(m.patch_faces("heatedFloor"))) / Aw
    # outlet-end wall: mean over the last 1 mm row, and local h based on outlet bulk
    last = [(Tw[i], abs(foamio.face_geom(m.pts, m.faces[f])[0][2])) for i, f in enumerate(m.patch_faces("heatedFloor"))
            if foamio.face_geom(m.pts, m.faces[f])[1][0] > d["L"] - P["ch_L"] * 1e-3 / P["nx"]]
    Tw_end = sum(a * b for a, b in last) / sum(b for _, b in last)
    yc = max(foamio.face_geom(m.pts, m.faces[f])[1][1] for f in m.patch_faces("heatedFloor"))
    Tw_end_c = [Tw[i] for i, f in enumerate(m.patch_faces("heatedFloor"))
                if foamio.face_geom(m.pts, m.faces[f])[1][0] > d["L"] - P["ch_L"] * 1e-3 / P["nx"]
                and abs(foamio.face_geom(m.pts, m.faces[f])[1][1] - yc) < 1e-9][0]
    h_end = d["q"] / (Tw_end - T_out)
    Nu_end = h_end * d["Dh"] / (P["mu"] * cp / P["Pr"])

    it, conv, res = solver_info(case)
    return dict(cells=m.nCells, iters=it, converged=conv, res=res, T_out=T_out, dT=dT, Q_abs=Q_absorbed,
                mdot_out=mdot_full, mdot_in=2 * min_, dpdx=dpdx, fD=fD, fRe=fRe, dp_total=dp_total,
                Tw_max=Tw[imax], x_Tw_max=xmax[0], y_Tw_max=xmax[1], Tw_end_c=Tw_end_c, Tf_max=max(Tc), Tw_mean=Tw_mean, Tw_end=Tw_end, h_end=h_end, Nu_end=Nu_end)


def pct(a, b):
    return f"{100 * (a - b) / b:+.2f} %"


def write_results(P, d, r, study=None):
    os.makedirs(os.path.join(M5, "results"), exist_ok=True)
    path = os.path.join(M5, "results", "coldplate.csv")
    TK = P["T_in"] + 273.15
    res = ", ".join(f"{k} {v:.1e}" for k, v in r["res"].items())
    rows = [
        ("mesh cells (half channel)", r["cells"], "", "", f"{int(P['nx'])}x{int(P['ny'])}x{int(P['nz'])} blockMesh"),
        ("SIMPLE iterations", r["iters"], "", "", ("converged (residualControl met)" if r["converged"] else "hit endTime") + f"; final initial residuals {res}"),
        ("Re (Dh = %.1f mm, U = %.4f m/s)" % (d["Dh"] * 1e3, d["U"]), f"{d['Re']:.1f}", "", "", "hand, per channel"),
        ("heat flux on floor q [W/m2]", f"{d['q']:.1f}", "", "", "Q_channel / (w L)"),
        ("mass flow per channel [kg/s] (inlet / outlet)", f"{r['mdot_in']:.4e} / {r['mdot_out']:.4e}", f"{d['mdot_ch']:.4e}", pct(r["mdot_out"], d["mdot_ch"]), "2 x half model"),
        ("outlet bulk T [C]", f"{r['T_out'] - 273.15:.3f}", f"{P['T_in'] + d['dT_hand']:.3f}", "", "mass-flow weighted on outlet patch"),
        ("bulk dT [K]", f"{r['dT']:.3f}", f"{d['dT_hand']:.3f}", pct(r["dT"], d["dT_hand"]), "hand Q = m_dot cp dT"),
        ("heat absorbed per channel [W]", f"{r['Q_abs']:.2f}", f"{d['Q_ch']:.2f}", pct(r["Q_abs"], d["Q_ch"]), "energy balance"),
        (f"developed dp/dx [Pa/m] (x {P['x_dp1']:.0f}-{P['x_dp2']:.0f} mm)", f"{r['dpdx']:.2f}", f"{d['dpdx_hand']:.2f}", pct(r["dpdx"], d["dpdx_hand"]), "area-averaged p on two planes"),
        ("Darcy f*Re (aspect 0.5)", f"{r['fRe']:.2f}", f"{d['fRe_exact']:.2f}", pct(r["fRe"], d["fRe_exact"]), f"exact series; Shah & London fit {d['fRe_SL']:.2f}"),
        ("inlet-outlet static dp per channel [Pa]", f"{r['dp_total']:.2f}", f"{d['dpdx_hand'] * d['L']:.2f}", "", "reference = developed gradient x L (entrance adds extra)"),
        ("max heated-floor T [C]", f"{r['Tw_max'] - 273.15:.3f}", "", "", f"at x = {r['x_Tw_max'] * 1e3:.1f} mm, y = {r['y_Tw_max'] * 1e3:.3f} mm (floor/side-wall corner); fluid-only, no CHT"),
        ("mean heated-floor T [C]", f"{r['Tw_mean'] - 273.15:.3f}", "", "", "area-weighted"),
        ("floor T at outlet end [C] (row mean / channel centre)", f"{r['Tw_end'] - 273.15:.3f} / {r['Tw_end_c'] - 273.15:.3f}", "", "", "last 1 mm row"),
        ("max fluid cell T [C]", f"{r['Tf_max'] - 273.15:.3f}", "", "", "cell centres"),
        ("local h / Nu at outlet end", f"{r['h_end']:.0f} W/m2K / Nu {r['Nu_end']:.2f}", "", "", f"thermally developing: Le_t ~ {d['Le_t'] * 1e3:.0f} mm > L"),
    ]
    with open(path, "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["quantity", "cfd", "reference", "error", "note"])
        wr.writerows(rows)
        if study:
            wr.writerow([])
            wr.writerow(["mesh study (half channel, nx = %d)" % int(P["nx"]), "cells", "f*Re (error vs %.2f)" % d["fRe_exact"],
                         "max floor T [C]", "bulk dT [K]"])
            for n, rr in study:
                wr.writerow([f"{n} x {n} cross-section", rr["cells"], f"{rr['fRe']:.2f} ({pct(rr['fRe'], d['fRe_exact'])})",
                             f"{rr['Tw_max'] - 273.15:.3f}", f"{rr['dT']:.3f}"])
            if len(study) == 3:
                (n1, a), (n2, b), (n3, c) = study      # Richardson on max floor T, two finest meshes, p = 2
                rr_ = n3 / n2; ext = c["Tw_max"] + (c["Tw_max"] - b["Tw_max"]) / (rr_ ** 2 - 1)
                wr.writerow(["Richardson (p = 2, two finest) max floor T [C]", "", "", f"{ext - 273.15:.3f}", ""])
    print("wrote", path)
    for row in rows:
        print("  ", " | ".join(str(c) for c in row))


def main():
    args = sys.argv[1:]
    np_ = 2
    if "--np" in args:
        np_ = int(args[args.index("--np") + 1])
    P = params(); d = derived(P)
    print(f"hand: Dh {d['Dh']*1e3:.2f} mm  U {d['U']:.4f} m/s  Re {d['Re']:.1f}  q {d['q']:.0f} W/m2  "
          f"dT {d['dT_hand']:.3f} K  fRe exact {d['fRe_exact']:.3f} (S&L fit {d['fRe_SL']:.3f})  "
          f"Le_h {d['Le_h']*1e3:.0f} mm  Le_t {d['Le_t']*1e3:.0f} mm")
    case = os.path.join(M5, "cases", "coldplate")
    if "--post" not in args:
        write_case(case, P, d, np_)
        solve(case, np_)
    r = post(case, P, d)
    study = None
    if "--study" in args:      # same channel, cross-section 6x6 / base / 18x18 cells (base = cold-plate-params.csv)
        study = []
        for n in (6, int(P["ny"]), 18):
            if n == int(P["ny"]):
                study.append((n, r)); continue
            Pn = dict(P, ny=n, nz=n); cn = os.path.join(M5, "cases", f"coldplate-n{n}")
            if "--post" not in args:
                write_case(cn, Pn, d, np_); solve(cn, np_)
            study.append((n, post(cn, Pn, d)))
    write_results(P, d, r, study)


if __name__ == "__main__":
    main()
