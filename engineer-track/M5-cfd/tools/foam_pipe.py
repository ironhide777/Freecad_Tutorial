"""M5 CFD - verification pipes in plain OpenFOAM (2D axisymmetric wedge, blockMesh + simpleFoam).

Cases (Day 2-4 of M5):
  laminar      Re = 100   -> dp vs Hagen-Poiseuille, centreline 2U, developing length ~0.06 Re D
  turbulent    Re = 5e4   -> Darcy friction factor vs Colebrook (smooth), y+ of the first cell
  convergence  laminar pipe on 3 meshes (ratio 2) -> % change + Roache GCI
  yplus        turbulent pipe with 8 / 16 / 32 radial cells -> wall-function y+ sensitivity

Run (any shell where OpenFOAM is on PATH, e.g. blueCFD-Core terminal on Windows, or Linux):
    python foam_pipe.py laminar        (or turbulent / convergence / yplus / all)
or from the FreeCAD Python console:
    M5_DIR = r"C:\\...\\engineer-track\\M5-cfd"; CASE = "laminar"; exec(open(M5_DIR + r"\\tools\\foam_pipe.py").read())

Needs: blockMesh, checkMesh and simpleFoam (ESI) or foamRun (Foundation 11+, e.g. blueCFD-Core 2024-1).
Tested on OpenFOAM.com v1912; the foamRun branch is untested
and Python 3 with the standard library only. Inputs: pipe-params.csv next to this folder.
Outputs: cases/<name>/ (git-ignored run dirs) and results/<name>.csv.
"""
import csv, math, os, re, shutil, subprocess, sys

try:
    BASE = M5_DIR  # noqa: F821  (set in the FreeCAD console before exec)
except NameError:
    BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RESULTS = os.path.join(BASE, "results")
CASES = os.path.join(BASE, "cases")
WEDGE_DEG = 5.0  # total wedge angle (+-2.5 deg), CfdOF/OpenFOAM convention

ENV = dict(os.environ)
if "WM_PROJECT_DIR" not in ENV and os.path.isfile("/usr/share/openfoam/etc/controlDict"):
    ENV["WM_PROJECT_DIR"] = "/usr/share/openfoam"  # Debian/Ubuntu apt package


def read_params():
    p = {}
    with open(os.path.join(BASE, "pipe-params.csv"), newline="") as f:
        for r in csv.DictReader(f):
            try:
                p[r["name"]] = float(r["value"])
            except ValueError:
                p[r["name"]] = r["value"]
    return p


HDR = """FoamFile
{{ version 2.0; format ascii; class {cls}; object {obj}; }}
"""


def w(case, rel, cls, obj, body):
    path = os.path.join(case, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(HDR.format(cls=cls, obj=obj) + body)


def run(case, *cmd):
    log = os.path.join(case, "log." + cmd[0])
    with open(log, "w") as f:
        r = subprocess.run(list(cmd) + ["-case", case], stdout=f, stderr=subprocess.STDOUT, env=ENV)
    if r.returncode != 0:
        raise RuntimeError("%s failed, see %s" % (" ".join(cmd), log))
    return log


# ---------------------------------------------------------------- case writer
def write_case(case, D, L, nu, U, nx, nr, grade_r, turbulent, iters, Iturb=0.05):
    """grade_r = (cell at wall)/(cell at axis); < 1 clusters cells at the wall."""
    if os.path.isdir(case):
        shutil.rmtree(case)
    R = D / 2
    a = math.radians(WEDGE_DEG / 2)
    c, s = R * math.cos(a), R * math.sin(a)
    w(case, "system/blockMeshDict", "dictionary", "blockMeshDict", f"""
convertToMeters 1;
vertices ( (0 0 0) ({L} 0 0) ({L} {c} {-s}) (0 {c} {-s}) ({L} {c} {s}) (0 {c} {s}) );
blocks ( hex (0 1 2 3 0 1 4 5) ({nx} {nr} 1) simpleGrading (1 {grade_r} 1) );
edges ( arc 3 5 (0 {R} 0) arc 2 4 ({L} {R} 0) );
boundary
(
  inlet  {{ type patch; faces ((0 0 5 3)); }}
  outlet {{ type patch; faces ((1 2 4 1)); }}
  wall   {{ type wall;  faces ((3 5 4 2)); }}
  front  {{ type wedge; faces ((0 3 2 1)); }}
  back   {{ type wedge; faces ((0 1 4 5)); }}
  axis   {{ type empty; faces ((0 1 1 0)); }}
);
mergePatchPairs ();
""")
    w(case, "system/controlDict", "dictionary", "controlDict", f"""
application simpleFoam; startFrom startTime; startTime 0; stopAt endTime; endTime {iters};
deltaT 1; writeControl timeStep; writeInterval {iters}; purgeWrite 1;
writeFormat ascii; writePrecision 10; timePrecision 6; runTimeModifiable true;
""")
    w(case, "system/fvSchemes", "dictionary", "fvSchemes", """
ddtSchemes { default steadyState; }
gradSchemes { default Gauss linear; }
divSchemes { default none; div(phi,U) bounded Gauss linearUpwindV grad(U);
  div(phi,k) bounded Gauss upwind; div(phi,omega) bounded Gauss upwind;
  div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear corrected; }
interpolationSchemes { default linear; }
snGradSchemes { default corrected; }
wallDist { method meshWave; }
""")
    w(case, "system/fvSolution", "dictionary", "fvSolution", """
solvers {
  p { solver GAMG; smoother GaussSeidel; tolerance 1e-9; relTol 0.05; }
  "(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-10; relTol 0.1; }
}
SIMPLE { nNonOrthogonalCorrectors 0; consistent yes;
  residualControl { p 1e-6; "(k|omega)" 1e-6; } }
// no U entry: on a wedge the Uz residual is normalised noise on a zero component and never drops
relaxationFactors { equations { U 0.9; ".*" 0.7; } }
""")
    w(case, "constant/transportProperties", "dictionary", "transportProperties",
      f"\ntransportModel Newtonian;\nnu {nu};\n")
    # OpenFOAM Foundation 11+ (e.g. blueCFD-Core 2024-1 = OpenFOAM-12) reads these two names instead;
    # older/ESI versions ignore them. Unverified in the sandbox (v1912 only).
    w(case, "constant/physicalProperties", "dictionary", "physicalProperties",
      f"\nviscosityModel constant;\nnu [0 2 -1 0 0 0 0] {nu};\n")
    w(case, "constant/momentumTransport", "dictionary", "momentumTransport",
      "\nsimulationType RAS;\nRAS { model kOmegaSST; turbulence on; printCoeffs off; }\n" if turbulent
      else "\nsimulationType laminar;\n")
    if turbulent:
        w(case, "constant/turbulenceProperties", "dictionary", "turbulenceProperties",
          "\nsimulationType RAS;\nRAS { RASModel kOmegaSST; turbulence on; printCoeffs off; }\n")
    else:
        w(case, "constant/turbulenceProperties", "dictionary", "turbulenceProperties",
          "\nsimulationType laminar;\n")
    wedge = "front { type wedge; } back { type wedge; } axis { type empty; }"
    w(case, "0/U", "volVectorField", "U", f"""
dimensions [0 1 -1 0 0 0 0]; internalField uniform ({U} 0 0);
boundaryField {{ inlet {{ type fixedValue; value uniform ({U} 0 0); }}
  outlet {{ type zeroGradient; }} wall {{ type noSlip; }} {wedge} }}
""")
    w(case, "0/p", "volScalarField", "p", f"""
dimensions [0 2 -2 0 0 0 0]; internalField uniform 0;
boundaryField {{ inlet {{ type zeroGradient; }} outlet {{ type fixedValue; value uniform 0; }}
  wall {{ type zeroGradient; }} {wedge} }}
""")
    if turbulent:
        k = 1.5 * (U * Iturb) ** 2
        om = math.sqrt(k) / (0.09 ** 0.25 * 0.07 * D)
        for fld, val, wbc, dim in (("k", k, "kqRWallFunction", "[0 2 -2 0 0 0 0]"),
                                   ("omega", om, "omegaWallFunction", "[0 0 -1 0 0 0 0]")):
            w(case, "0/" + fld, "volScalarField", fld, f"""
dimensions {dim}; internalField uniform {val};
boundaryField {{ inlet {{ type fixedValue; value uniform {val}; }} outlet {{ type zeroGradient; }}
  wall {{ type {wbc}; value uniform {val}; }} {wedge} }}
""")
        w(case, "0/nut", "volScalarField", "nut", f"""
dimensions [0 2 -1 0 0 0 0]; internalField uniform 0;
boundaryField {{ inlet {{ type calculated; value uniform 0; }} outlet {{ type calculated; value uniform 0; }}
  wall {{ type nutkWallFunction; value uniform 0; }} {wedge} }}
""")


# ---------------------------------------------------------------- readers
def last_time(case):
    ts = [d for d in os.listdir(case) if re.fullmatch(r"[0-9.eE+-]+", d) and d != "0"]
    return max(ts, key=float)


def _block(txt, start):
    n = int(re.search(r"\s*(\d+)\s*\(", txt[start:]).group(1))
    i = txt.index("(", start) + 1
    return n, i


def read_internal(case, t, fld):
    txt = open(os.path.join(case, t, fld)).read()
    m = re.search(r"internalField\s+nonuniform\s+List<(\w+)>", txt)
    n, i = _block(txt, m.end())
    j = txt.index("\n)", i)
    body = txt[i:j]
    if m.group(1) == "vector":
        return [tuple(map(float, v.split())) for v in re.findall(r"\(([^()]*)\)", body)]
    return list(map(float, body.split()))


def read_patch(case, t, fld, patch):
    txt = open(os.path.join(case, t, fld)).read()
    b = txt[txt.index("boundaryField"):]
    p = b[re.search(r"\b%s\b\s*\{" % patch, b).end():]
    m = re.search(r"value\s+nonuniform\s+List<(\w+)>", p)
    n, i = _block(p, m.end())
    body = p[i:p.index("\n)", i)]
    if m.group(1) == "vector":
        return [tuple(map(float, v.split())) for v in re.findall(r"\(([^()]*)\)", body)]
    return list(map(float, body.split()))


def ncells(case):
    log = open(os.path.join(case, "log.blockMesh")).read()
    return int(re.search(r"nCells:\s*(\d+)", log).group(1))


def iterations(case):
    name = "log.simpleFoam" if os.path.isfile(os.path.join(case, "log.simpleFoam")) else "log.foamRun"
    log = open(os.path.join(case, name)).read()
    conv = re.search(r"SIMPLE solution converged in (\d+)", log)
    times = re.findall(r"^Time = (\d+)s?$", log, re.M)
    return (int(conv.group(1)) if conv else int(times[-1])), bool(conv)


def _foam_list(path):
    txt = open(path).read()
    txt = txt[txt.index("}", txt.index("FoamFile")) + 1:]
    m = re.search(r"\n(\d+)\s*\n\(", txt)
    return txt[m.end():txt.rindex(")")]


def mesh_geom(case):
    """Cell centres (mean of cell points) and wall-patch data from constant/polyMesh (ascii)."""
    pm = os.path.join(case, "constant", "polyMesh")
    pts = [tuple(map(float, v.split())) for v in re.findall(r"\(([^()]*)\)", _foam_list(os.path.join(pm, "points")))]
    faces = [tuple(map(int, v.split())) for v in re.findall(r"\d+\(([^()]*)\)", _foam_list(os.path.join(pm, "faces")))]
    owner = list(map(int, _foam_list(os.path.join(pm, "owner")).split()))
    neigh = list(map(int, _foam_list(os.path.join(pm, "neighbour")).split()))
    nc = max(owner) + 1
    cp = [set() for _ in range(nc)]
    for fi, f in enumerate(faces):
        cp[owner[fi]].update(f)
        if fi < len(neigh):
            cp[neigh[fi]].update(f)
    C = []
    for s_ in cp:
        n = len(s_)
        C.append(tuple(sum(pts[i][k] for i in s_) / n for k in range(3)))
    btxt = open(os.path.join(pm, "boundary")).read()
    m = re.search(r"\bwall\s*\{[^}]*nFaces\s+(\d+);[^}]*startFace\s+(\d+);", btxt)
    nF, sF = int(m.group(1)), int(m.group(2))
    wall = []
    for fi in range(sF, sF + nF):
        f = faces[fi]
        fc = tuple(sum(pts[i][k] for i in f) / len(f) for k in range(3))
        c = owner[fi]
        y = math.hypot(fc[1], fc[2]) - math.hypot(C[c][1], C[c][2])   # wall-normal distance to cell centre
        wall.append((fc, c, y))
    return C, wall


def wall_data(case, t, nu, turbulent):
    """Per wall face: x, tau_w/rho (kinematic), y (first cell centre), y+ (OpenFOAM yPlus definition)."""
    C, wall = mesh_geom(case)
    U = read_internal(case, t, "U")
    nutw = read_patch(case, t, "nut", "wall") if turbulent else [0.0] * len(wall)
    out = []
    for (fc, c, y), nt in zip(wall, nutw):
        tau = (nu + nt) * U[c][0] / y
        out.append((fc[0], tau, y, y * math.sqrt(abs(tau)) / nu))
    return C, out


def axial_profile(case, t):
    """Cells of the first radial row (next to the axis): x, u_axis, p."""
    C, _ = mesh_geom(case)
    U = read_internal(case, t, "U")
    p = read_internal(case, t, "p")
    rmin = min(math.hypot(c[1], c[2]) for c in C)
    rows = [(c[0], u[0], pp) for c, u, pp in zip(C, U, p) if math.hypot(c[1], c[2]) < rmin * 1.01]
    return sorted(rows), rmin


def interp(xs, ys, x):
    for k in range(len(xs) - 1):
        if xs[k] <= x <= xs[k + 1]:
            f = (x - xs[k]) / (xs[k + 1] - xs[k])
            return ys[k] + f * (ys[k + 1] - ys[k])
    raise ValueError(x)


def solve_and_read(case, extra_funcs=()):
    run(case, "blockMesh")
    run(case, "checkMesh")
    if shutil.which("simpleFoam", path=ENV.get("PATH")):
        run(case, "simpleFoam")
    elif shutil.which("foamRun", path=ENV.get("PATH")):   # Foundation 11+: solver modules
        run(case, "foamRun", "-solver", "incompressibleFluid")
    else:
        raise RuntimeError("neither simpleFoam nor foamRun on PATH: open an OpenFOAM terminal first")
    # Cell centres, wall shear and y+ are computed in Python from polyMesh + fields (see mesh_geom).
    # Reason: on the Debian OpenFOAM v1912 package every function object (postProcess -func ...,
    # or a functions{} entry in controlDict) stops with: error in IOstream "sha1".
    return last_time(case)


def colebrook(Re, eps_D=0.0):
    f = 0.02
    for _ in range(50):
        f = (-2 * math.log10(eps_D / 3.7 + 2.51 / (Re * math.sqrt(f)))) ** -2
    return f


def write_csv(name, rows):
    os.makedirs(RESULTS, exist_ok=True)
    path = os.path.join(RESULTS, name)
    with open(path, "w", newline="") as f:
        cw = csv.writer(f)
        cw.writerow(["quantity", "cfd", "reference", "error_pct", "note"])
        cw.writerows(rows)
    print("wrote", path)
    for r in rows:
        print("  ", r)


# ---------------------------------------------------------------- cases
def laminar_metrics(case, D, L, nu, U):
    t = solve_and_read(case)
    prof, rmin = axial_profile(case, t)
    xs = [r[0] for r in prof]; us = [r[1] for r in prof]; ps = [r[2] for r in prof]
    x1, x2 = 0.6 * L, 0.9 * L                           # fully developed zone (Le ~ 6D)
    dpdx = (interp(xs, ps, x1) - interp(xs, ps, x2)) / (x2 - x1)   # kinematic, m2/s2 per m
    dpdx_hp = 32 * nu * U / D ** 2
    uc = interp(xs, us, 0.9 * L)
    # centreline from the first row: correct the parabola for r = rmin (u = 2U(1 - r^2/R^2))
    uc_axis = uc / (1 - (rmin / (D / 2)) ** 2)
    target = 0.99 * uc
    Le = next(x for x, u, _p in prof if u >= target)
    _, wd = wall_data(case, t, nu, False)
    tw = [abs(r[1]) for r in wd if x1 <= r[0] <= x2]
    f_cfd = 8 * (sum(tw) / len(tw)) / U ** 2
    it, conv = iterations(case)
    return dict(dpdx=dpdx, dpdx_hp=dpdx_hp, uc=uc_axis, Le=Le, f=f_cfd, cells=ncells(case), iters=it, conv=conv)


def case_laminar(P):
    D, L, nu, Re = P["D"], P["L_lam"], P["nu"], P["Re_lam"]
    U = Re * nu / D
    case = os.path.join(CASES, "pipe-laminar")
    write_case(case, D, L, nu, U, int(P["nx_lam"]), int(P["nr_lam"]), 1.0, False, 4000)
    m = laminar_metrics(case, D, L, nu, U)
    Le_durst = D * (0.619 ** 1.6 + (0.0567 * Re) ** 1.6) ** (1 / 1.6)
    rho = P["rho"]
    rows = [
        ["Re", Re, Re, 0, "U = %.4g m/s, D = %g m, nu = %g m2/s" % (U, D, nu)],
        ["cells", m["cells"], "", "", "iterations %d, converged %s" % (m["iters"], m["conv"])],
        ["dp/dx developed [Pa/m] (rho*kinematic)", round(m["dpdx"] * rho, 5), round(m["dpdx_hp"] * rho, 5),
         round(100 * (m["dpdx"] / m["dpdx_hp"] - 1), 2), "Hagen-Poiseuille 32 mu U / D^2, x = 0.6L..0.9L"],
        ["Darcy f from wall shear", round(m["f"], 5), round(64 / Re, 5), round(100 * (m["f"] * Re / 64 - 1), 2), "64/Re"],
        ["centreline u / U", round(m["uc"] / U, 4), 2.0, round(100 * (m["uc"] / U / 2 - 1), 2), "at x = 0.9L"],
        ["developing length Le/D (99 % of u_c)", round(m["Le"] / D, 2), 0.06 * Re, round(100 * (m["Le"] / D / (0.06 * Re) - 1), 1),
         "0.06 Re; Durst 2005 gives %.2f" % (Le_durst / D)],
    ]
    write_csv("pipe-laminar.csv", rows)
    return rows


def case_turbulent(P, nr=None, name="pipe-turbulent", write=True):
    D, L, nu, Re, rho = P["D"], P["L_turb"], P["nu"], P["Re_turb"], P["rho"]
    U = Re * nu / D
    nr = nr or int(P["nr_turb"])
    case = os.path.join(CASES, name)
    write_case(case, D, L, nu, U, int(P["nx_turb"]), nr, P["grade_turb"], True, 3000)
    t = solve_and_read(case)
    prof, rmin = axial_profile(case, t)
    xs = [r[0] for r in prof]; ps = [r[2] for r in prof]; us = [r[1] for r in prof]
    x1, x2 = 0.7 * L, 0.95 * L
    dpdx = (interp(xs, ps, x1) - interp(xs, ps, x2)) / (x2 - x1)
    f_dp = dpdx * 2 * D / U ** 2
    _, wd = wall_data(case, t, nu, True)
    tw = [abs(r[1]) for r in wd if x1 <= r[0] <= x2]
    f_tau = 8 * (sum(tw) / len(tw)) / U ** 2
    yp_dev = [r[3] for r in wd if x1 <= r[0] <= x2]
    f_cb = colebrook(Re)
    f_bl = 0.316 / Re ** 0.25
    utau = U * math.sqrt(f_cb / 8)
    # first-cell centre height from the mesh (wall-adjacent cell)
    it, conv = iterations(case)
    rows = [
        ["Re", Re, Re, 0, "U = %.4g m/s, D = %g m, L/D = %g" % (U, D, L / D)],
        ["cells", ncells(case), "", "", "iterations %d, converged %s; kOmegaSST + wall functions" % (it, conv)],
        ["Darcy f from dp/dx", round(f_dp, 5), round(f_cb, 5), round(100 * (f_dp / f_cb - 1), 2), "Colebrook smooth; x = 0.7L..0.95L"],
        ["Darcy f from wall shear", round(f_tau, 5), round(f_cb, 5), round(100 * (f_tau / f_cb - 1), 2), "Blasius 0.316/Re^0.25 = %.5f" % f_bl],
        ["dp/dx [Pa/m]", round(dpdx * rho, 2), round(f_cb * rho * U ** 2 / (2 * D), 2), round(100 * (f_dp / f_cb - 1), 2), "rho = %g" % rho],
        ["y+ first cell (developed, mean)", round(sum(yp_dev) / len(yp_dev), 1), "30-300", "", "min %.1f max %.1f (wall-function range)" % (min(yp_dev), max(yp_dev))],
        ["u_tau [m/s]", round(math.sqrt(sum(tw) / len(tw)), 4), round(utau, 4), round(100 * (math.sqrt(sum(tw) / len(tw)) / utau - 1), 2), "u_tau = U sqrt(f/8)"],
        ["centreline u / U", round(interp(xs, us, 0.95 * L) / U, 4), "~1.2", "", "turbulent profile is flat (1/7 power law gives 1.22)"],
    ]
    if write:
        write_csv(name + ".csv", rows)
    return dict(nr=nr, cells=ncells(case), f_dp=f_dp, f_tau=f_tau, f_cb=f_cb,
                yp=sum(yp_dev) / len(yp_dev), y1=sum(r[2] for r in wd) / len(wd), iters=it)


def case_yplus(P, nrs=(8, 16, 32)):
    """Wall-function sensitivity: same turbulent pipe, first-cell y+ ~80 / ~40 / ~20."""
    rows = []
    for nr in nrs:
        m = case_turbulent(P, nr, "pipe-yplus-nr%d" % nr, write=False)
        rows.append(["f from dp/dx, nr = %d (%d cells)" % (nr, m["cells"]), round(m["f_dp"], 5), round(m["f_cb"], 5),
                     round(100 * (m["f_dp"] / m["f_cb"] - 1), 2),
                     "y+ %.1f, first-cell centre %.3f mm, f(wall shear) %.5f, iters %d" % (m["yp"], 1000 * m["y1"], m["f_tau"], m["iters"])])
    write_csv("pipe-yplus.csv", rows)
    return rows


def case_convergence(P):
    D, L, nu, Re, rho = P["D"], P["L_lam"], P["nu"], P["Re_lam"], P["rho"]
    U = Re * nu / D
    nx0, nr0 = int(P["nx_conv"]), int(P["nr_conv"])
    res = []
    for k, tag in enumerate(("coarse", "medium", "fine")):
        nx, nr = nx0 * 2 ** k, nr0 * 2 ** k
        case = os.path.join(CASES, "pipe-conv-" + tag)
        write_case(case, D, L, nu, U, nx, nr, 1.0, False, 6000)
        m = laminar_metrics(case, D, L, nu, U)
        m["tag"], m["nx"], m["nr"] = tag, nx, nr
        res.append(m)
    exact = 32 * nu * U / D ** 2
    rows = []
    for m in res:
        rows.append(["dp/dx %s (%dx%d, %d cells) [Pa/m]" % (m["tag"], m["nx"], m["nr"], m["cells"]),
                     round(m["dpdx"] * rho, 6), round(exact * rho, 6), round(100 * (m["dpdx"] / exact - 1), 3),
                     "u_c/U %.4f, Le/D %.2f, iters %d" % (m["uc"] / U, m["Le"] / D, m["iters"])])
    f1, f2, f3 = res[2]["dpdx"], res[1]["dpdx"], res[0]["dpdx"]   # fine, medium, coarse
    r = 2.0
    e32, e21 = f3 - f2, f2 - f1
    p_obs = math.log(abs(e32 / e21)) / math.log(r) if e21 != 0 and e32 / e21 > 0 else float("nan")
    gci = 1.25 * abs(e21 / f1) / (r ** p_obs - 1) * 100
    f_ext = f1 + e21 / (r ** p_obs - 1)
    rows += [
        ["% change medium->fine", round(100 * abs(e21 / f1), 3), "< 1", "", "acceptance used in M5"],
        ["observed order p", round(p_obs, 2), 2.0, "", "2nd-order schemes -> expect ~2"],
        ["GCI fine [%]", round(gci, 3), "", "", "Roache, Fs = 1.25, r = 2"],
        ["Richardson extrapolated dp/dx [Pa/m]", round(f_ext * rho, 6), round(exact * rho, 6), round(100 * (f_ext / exact - 1), 3), "vs exact HP"],
    ]
    write_csv("pipe-convergence.csv", rows)
    return rows


def main(which):
    P = read_params()
    if which in ("laminar", "all"):
        case_laminar(P)
    if which in ("turbulent", "all"):
        case_turbulent(P)
    if which in ("convergence", "all"):
        case_convergence(P)
    if which in ("yplus", "all"):
        case_yplus(P)


if __name__ == "__main__" and len(sys.argv) > 1:
    main(sys.argv[1])
else:
    try:
        main(CASE)  # noqa: F821
    except NameError:
        pass
