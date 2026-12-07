#!/usr/bin/env python3
"""M5 Day 5-6 answer key: gate-valve Cv / Kv with plain OpenFOAM (blockMesh + snappyHexMesh + simpleFoam).

Needs: the STL files from tools/make_valve_fluid.py (geometry/valve-fluid-<case>-wall.stl) and
results/valve-fluid.csv (tap positions). Verified with OpenFOAM.com v1912 on Linux, 2 cores.
On Windows run it in a WSL / blueCFD-Core terminal where `simpleFoam -help` works.

  python3 tools/foam_valve.py                 # mesh + solve + post all three cases: pipe, open100, open50
  python3 tools/foam_valve.py open50          # one case
  python3 tools/foam_valve.py --post          # post-process existing runs only
Cases run in cases/valve-<case>/ (git-ignored). Results: results/valve-cv.csv

Method (ISA-75.02 / IEC 60534-2-3 idea, simplified):
  dp_taps(case) = area-weighted mean p in a slab at the upstream tap (2D before the inlet face)
                  minus the same at the downstream tap (6D after the outlet face)
  dp_valve      = dp_taps(valve case) - dp_taps(pipe case)  (removes straight-pipe friction, same mesh)
  K  = dp_valve / (0.5 rho V^2);  Kv = Q[m3/h] * sqrt(SG / dp[bar]);  Cv = Q[US gpm] * sqrt(SG / dp[psi])
"""
import csv, math, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M5 = os.environ.get("M5_DIR", HERE)
NP = 2

# Debian/Ubuntu apt OpenFOAM v1912 runs from /usr/bin but needs FOAM_ETC
if "WM_PROJECT_DIR" not in os.environ and os.path.isdir("/usr/share/openfoam/etc"):
    os.environ["WM_PROJECT_DIR"] = "/usr/share/openfoam"
    os.environ["FOAM_ETC"] = "/usr/share/openfoam/etc"

def params():
    p = {}
    for r in csv.DictReader(open(os.path.join(M5, "valve-cfd-params.csv"))):
        try: p[r["alias"]] = float(r["value"])
        except ValueError: p[r["alias"]] = r["value"]
    return p

def geom():
    return {r["case"]: r for r in csv.DictReader(open(os.path.join(M5, "results", "valve-fluid.csv")))}

HDR = """FoamFile
{{
    version 2.0; format ascii; class {cls}; {loc}object {obj};
}}
"""
def w(case, rel, body, cls="dictionary", loc=""):
    path = os.path.join(case, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    obj = os.path.basename(rel)
    open(path, "w").write(HDR.format(cls=cls, obj=obj, loc=loc) + body)

def run(case, cmd, log):
    print("  $", cmd)
    with open(os.path.join(case, "log." + log), "w") as f:
        r = subprocess.run(cmd, shell=True, cwd=case, stdout=f, stderr=subprocess.STDOUT)
    if r.returncode:
        raise SystemExit(f"{cmd} failed, see {case}/log.{log}")

def setup(name, g, P):
    case = os.path.join(M5, "cases", f"valve-{name}")
    if os.path.isdir(case): shutil.rmtree(case)
    os.makedirs(os.path.join(case, "constant", "triSurface"))
    shutil.copy(os.path.join(M5, "geometry", f"valve-fluid-{name}-wall.stl"),
                os.path.join(case, "constant", "triSurface", "wall.stl"))
    mm = 1e-3; h = P["cell"] * mm
    x0, x1 = float(g["x_in"]) * mm, float(g["x_out"]) * mm
    # one background box for every case (same cells in the pipe), big enough for the M2 cavity
    y1, z1 = 0.050, 0.125
    z0 = z1 - math.ceil((z1 + 0.036) / h - 1e-9) * h      # below the cavity floor (z = -35 mm)
    nx, ny, nz = round((x1 - x0) / h), math.ceil(y1 / h - 1e-9), round((z1 - z0) / h)
    y1 = ny * h
    w(case, "system/blockMeshDict", f"""convertToMeters 1;
vertices ( ({x0} 0 {z0}) ({x1} 0 {z0}) ({x1} {y1} {z0}) ({x0} {y1} {z0})
           ({x0} 0 {z1}) ({x1} 0 {z1}) ({x1} {y1} {z1}) ({x0} {y1} {z1}) );
blocks ( hex (0 1 2 3 4 5 6 7) ({nx} {ny} {nz}) simpleGrading (1 1 1) );
boundary
(
    inlet    {{ type patch;    faces ((0 4 7 3)); }}
    outlet   {{ type patch;    faces ((1 2 6 5)); }}
    symmetry {{ type symmetry; faces ((0 1 5 4)); }}
    outer    {{ type wall;     faces ((3 7 6 2) (0 3 2 1) (4 5 6 7)); }}
);
""")
    w(case, "system/surfaceFeatureExtractDict", """wall.stl
{
    extractionMethod extractFromSurface;
    includedAngle 150;
    subsetFeatures { nonManifoldEdges no; openEdges yes; }
    writeObj no;
}
""")
    lvl = int(P["surf_level"])
    w(case, "system/snappyHexMeshDict", f"""castellatedMesh true; snap true; addLayers false;
geometry {{ wall.stl {{ type triSurfaceMesh; name valveWall; }} }};
castellatedMeshControls
{{
    maxLocalCells 200000; maxGlobalCells 400000; minRefinementCells 0; maxLoadUnbalance 0.1;
    nCellsBetweenLevels {int(P.get("n_between", 1))};
    features ( {{ file "wall.eMesh"; level {lvl}; }} );
    refinementSurfaces {{ valveWall {{ level ({lvl} {lvl}); patchInfo {{ type wall; }} }} }}
    resolveFeatureAngle 30;
    refinementRegions {{ }}
    locationInMesh ({x0 + 0.0513} 0.0117 0.0013);
    allowFreeStandingZoneFaces true;
}}
snapControls {{ nSmoothPatch 3; tolerance 2.0; nSolveIter 50; nRelaxIter 5; nFeatureSnapIter 10;
               implicitFeatureSnap false; explicitFeatureSnap true; multiRegionFeatureSnap false; }}
addLayersControls {{ relativeSizes true; layers {{ }} expansionRatio 1.2; finalLayerThickness 0.5;
    minThickness 0.1; nGrow 0; featureAngle 60; nRelaxIter 3; nSmoothSurfaceNormals 1; nSmoothNormals 3;
    nSmoothThickness 10; maxFaceThicknessRatio 0.5; maxThicknessToMedialRatio 0.3; minMedialAxisAngle 90;
    nBufferCellsNoExtrude 0; nLayerIter 50; }}
meshQualityControls {{ maxNonOrtho 65; maxBoundarySkewness 20; maxInternalSkewness 4; maxConcave 80;
    minVol 1e-13; minTetQuality 1e-15; minArea -1; minTwist 0.02; minDeterminant 0.001; minFaceWeight 0.05;
    minVolRatio 0.01; minTriangleTwist -1; nSmoothScale 4; errorReduction 0.75; relaxed {{ maxNonOrtho 75; }} }}
mergeTolerance 1e-6;
""")
    w(case, "system/decomposeParDict", f"numberOfSubdomains {NP};\nmethod hierarchical;\n"
      f"coeffs {{ n ({NP} 1 1); order xyz; }}\nhierarchicalCoeffs {{ n ({NP} 1 1); order xyz; }}\n")
    # ---- physics: water, k-omega SST, wall functions ----
    U = P["U_bulk"]; nu = P["nu"]; D = 0.05
    k = 1.5 * (P["turb_I"] * U) ** 2; Lm = P["turb_L"] * D
    om = math.sqrt(k) / (0.09 ** 0.25 * Lm)
    w(case, "constant/transportProperties", f"transportModel Newtonian;\nnu {nu};\n")
    w(case, "constant/turbulenceProperties", "simulationType RAS;\nRAS { RASModel kOmegaSST; turbulence on; printCoeffs off; }\n")
    def field(nm, cls, dim, internal, inlet, outlet, wall):
        w(case, f"0/{nm}", f"""dimensions {dim};
internalField uniform {internal};
boundaryField
{{
    inlet    {{ {inlet} }}
    outlet   {{ {outlet} }}
    symmetry {{ type symmetry; }}
    "(valveWall|outer)" {{ {wall} }}
}}
""", cls=cls)
    field("U", "volVectorField", "[0 1 -1 0 0 0 0]", f"({U} 0 0)", f"type fixedValue; value uniform ({U} 0 0);",
          "type inletOutlet; inletValue uniform (0 0 0); value uniform (0 0 0);", "type noSlip;")
    field("p", "volScalarField", "[0 2 -2 0 0 0 0]", "0", "type zeroGradient;", "type fixedValue; value uniform 0;", "type zeroGradient;")
    field("k", "volScalarField", "[0 2 -2 0 0 0 0]", k, f"type fixedValue; value uniform {k};",
          f"type inletOutlet; inletValue uniform {k}; value uniform {k};", f"type kqRWallFunction; value uniform {k};")
    field("omega", "volScalarField", "[0 0 -1 0 0 0 0]", om, f"type fixedValue; value uniform {om};",
          f"type inletOutlet; inletValue uniform {om}; value uniform {om};", f"type omegaWallFunction; value uniform {om};")
    field("nut", "volScalarField", "[0 2 -1 0 0 0 0]", 0, "type calculated; value uniform 0;",
          "type calculated; value uniform 0;", "type nutkWallFunction; value uniform 0;")
    w(case, "system/controlDict", f"""application simpleFoam;
startFrom latestTime; startTime 0; stopAt endTime; endTime {int(P['iters'])}; deltaT 1;
writeControl timeStep; writeInterval {int(P['iters'])}; purgeWrite 1; writeFormat ascii; writePrecision 8;
writeCompression off; timeFormat general; timePrecision 6; runTimeModifiable true;
""")
    w(case, "system/fvSchemes", """ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; grad(U) cellLimited Gauss linear 1; }
divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U);
             div(phi,k) bounded Gauss upwind; div(phi,omega) bounded Gauss upwind;
             div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear limited 0.5; }
interpolationSchemes { default linear; }
snGradSchemes { default limited 0.5; }
wallDist { method meshWave; }
""")
    w(case, "system/fvSolution", """solvers
{
    p { solver GAMG; smoother GaussSeidel; tolerance 1e-7; relTol 0.05; }
    "(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-8; relTol 0.1; }
}
SIMPLE { nNonOrthogonalCorrectors 1; consistent yes;
         residualControl { p 1e-4; U 1e-5; "(k|omega)" 1e-5; } }
relaxationFactors { equations { U 0.9; ".*" 0.7; } fields { p 1.0; } }
""")
    return case

def mesh_and_solve(case):
    run(case, "blockMesh", "blockMesh")
    run(case, "surfaceFeatureExtract", "surfaceFeatureExtract")
    run(case, "decomposePar -force", "decomposePar0")
    run(case, f"mpirun --oversubscribe -np {NP} snappyHexMesh -overwrite -parallel", "snappyHexMesh")
    run(case, "reconstructParMesh -constant", "reconstructParMesh")
    run(case, "checkMesh", "checkMesh")
    run(case, "decomposePar -force", "decomposePar")     # again, so 0/ matches the snapped patches
    run(case, f"mpirun --oversubscribe -np {NP} simpleFoam -parallel", "simpleFoam")
    run(case, "reconstructPar -latestTime", "reconstructPar")

# ---------------- post-processing (pure Python, see foamio.py) ----------------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import foamio

def iters_and_res(case):
    log = open(os.path.join(case, "log.simpleFoam"), errors="ignore").read()
    it = re.findall(r"^Time = (\d+)", log, re.M)
    pres = re.findall(r"Solving for p, Initial residual = ([0-9.e+-]+)", log)
    conv = "converged in" in log
    return int(it[-1]) if it else 0, float(pres[-1]) if pres else float("nan"), conv

def post(name, g, P):
    case = os.path.join(M5, "cases", f"valve-{name}")
    m = foamio.Mesh(case)
    p, pb = m.field("p"); _, phib = m.field("phi") if False else (None, None)
    phi_in, phi_out = flux(case, m, "inlet"), flux(case, m, "outlet")
    rho = P["rho"]
    xu, xd = float(g["x_tap_up"]) * 1e-3, float(g["x_tap_dn"]) * 1e-3
    fu, fd = m.plane_faces(0, xu), m.plane_faces(0, xd)
    pu, Au = m.plane_average(fu, p, 0); pd, Ad = m.plane_average(fd, p, 0)
    Q = -2 * phi_in; Qout = 2 * phi_out           # m3/s, full valve (two halves)
    it, pres, conv = iters_and_res(case)
    return dict(case=name, cells=m.nCells, iterations=it, converged=conv, p_residual=pres, Q_m3s=Q,
                mass_imbalance=(Q - Qout) / Q, tap_area_ratio=2 * Au / (math.pi * 0.025 ** 2),
                dp_taps_Pa=rho * (pu - pd))

def flux(case, m, patch):
    t = foamio.latest_time(case)
    _, bf = foamio.read_field(case, t, "phi", m.nInt, m.boundary)
    return sum(bf[patch])

def main():
    P = params(); G = geom()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    names = args or ["pipe", "open100", "open50"]
    if "--post" not in sys.argv:
        for n in names:
            print(f"== {n}"); case = setup(n, G[n], P); mesh_and_solve(case)
    rows = {n: post(n, G[n], P) for n in ["pipe", "open100", "open50"]
            if os.path.isdir(os.path.join(M5, "cases", f"valve-{n}"))}
    rho, U, D = P["rho"], P["U_bulk"], 0.05
    A = math.pi * D * D / 4
    pipe = rows.get("pipe")
    out = []
    for n, r in rows.items():
        Vb = r["Q_m3s"] / A
        r["V_bore_ms"] = Vb
        r["Re"] = Vb * D / P["nu"]
        if n == "pipe":
            L = (float(G[n]["x_tap_dn"]) - float(G[n]["x_tap_up"])) * 1e-3
            Re = r["Re"]
            f_h = (-1.8 * math.log10(6.9 / Re)) ** -2                 # Haaland, smooth pipe
            r["dp_hand_friction_Pa"] = f_h * L / D * 0.5 * rho * Vb ** 2
            r["f_cfd"] = r["dp_taps_Pa"] / (L / D * 0.5 * rho * Vb ** 2); r["f_haaland"] = f_h
        elif pipe:
            dpv = r["dp_taps_Pa"] - pipe["dp_taps_Pa"] * (r["Q_m3s"] / pipe["Q_m3s"]) ** 2
            SG = rho / 999.0
            r["dp_valve_Pa"] = dpv
            r["K"] = dpv / (0.5 * rho * Vb ** 2)
            r["Kv_m3h_bar"] = r["Q_m3s"] * 3600 * math.sqrt(SG / (dpv / 1e5))
            r["Cv_gpm_psi"] = r["Q_m3s"] * 15850.32 * math.sqrt(SG / (dpv / 6894.757))
            r["Cv_over_Kv"] = r["Cv_gpm_psi"] / r["Kv_m3h_bar"]
        out.append(r)
    keys = []
    for r in out:
        for k in r:
            if k not in keys: keys.append(k)
    os.makedirs(os.path.join(M5, "results"), exist_ok=True)
    with open(os.path.join(M5, "results", "valve-cv.csv"), "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=keys); wr.writeheader()
        for r in out:
            wr.writerow({k: (f"{v:.5g}" if isinstance(v, float) else v) for k, v in r.items()})
    for r in out:
        print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})

if __name__ == "__main__":
    main()
