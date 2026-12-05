"""
M4 FEA verification suite: FreeCAD FEM + CalculiX against textbook hand calcs.

Each case builds a simple solid, meshes it with Gmsh, solves it with CalculiX and
compares one number with a closed-form answer. If these pass on your install,
you can trust the toolchain before you model anything real.

Cases
  cantilever  static   tip deflection + bending stress at mid-span   (Euler-Bernoulli)
  lame        static   hoop stress at the bore of a thick cylinder   (Lame)
  modal       modal    1st bending frequency of a cantilever         (Euler-Bernoulli)
  buckling    buckling critical load of a fixed-free column      (Euler)
  fin         thermal  tip temperature of a pin fin, adiabatic tip   (fin equation)

Run (FreeCAD 1.1.4, no GUI needed):
  freecadcmd -c "CASES=['cantilever']; exec(open(r'<repo>/engineer-track/M4-fea/fem_verify.py').read())"
or from the FreeCAD Python console with the same line (leave CASES out to run all).

Units: mm, N, MPa, s, K (FreeCAD's internal mm-t-s system).
Results go to results/verification.csv next to this file.
"""
import csv
import math
import os
import re
import tempfile

import FreeCAD as App
import ObjectsFem
from femmesh.gmshtools import GmshTools
from femtools import ccxtools

try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:  # exec() from the console has no __file__
    HERE = globals().get("M4_DIR", os.getcwd())

E = 210000.0      # MPa, steel
NU = 0.3
RHO = 7.85e-9     # t/mm^3 (= 7850 kg/m^3)


# ---------------------------------------------------------------- helpers
def steel(doc, an, k=None):
    m = ObjectsFem.makeMaterialSolid(doc, "Steel")
    mat = m.Material
    mat.update({"Name": "Steel", "YoungsModulus": f"{E} MPa", "PoissonRatio": str(NU),
                "Density": "7850 kg/m^3"})
    if k is not None:  # thermal case
        mat.update({"ThermalConductivity": f"{k} W/m/K", "SpecificHeat": "500 J/kg/K",
                    "ThermalExpansionCoefficient": "12 um/m/K"})
    m.Material = mat
    an.addObject(m)


def setup(doc, shape_obj, analysis_type="static", mesh_mm=5.0):
    an = ObjectsFem.makeAnalysis(doc, "Analysis")
    s = ObjectsFem.makeSolverCalculiXCcxTools(doc, "CalculiX")
    s.AnalysisType = analysis_type
    s.WorkingDir = tempfile.mkdtemp(prefix="m4_")
    an.addObject(s)
    me = ObjectsFem.makeMeshGmsh(doc, "Mesh")
    me.Shape = shape_obj
    me.CharacteristicLengthMax = f"{mesh_mm} mm"
    me.ElementOrder = "2nd"          # tet10: never use linear tets for bending
    an.addObject(me)
    return an, s, me


def solve(doc, an, s, me):
    doc.recompute()
    GmshTools(me).create_mesh()
    fea = ccxtools.FemToolsCcx(an, s)
    fea.update_objects()
    fea.setup_working_dir(s.WorkingDir)
    fea.setup_ccx()
    msg = fea.check_prerequisites()
    if msg:
        raise RuntimeError(msg)
    fea.purge_results()
    fea.write_inp_file()
    fea.ccx_run()
    fea.load_results()
    res = [o for o in an.Group if o.isDerivedFrom("Fem::FemResultObject")]
    return fea, res, me.FemMesh.NodeCount


def face(obj, pred):
    """Name of the first face whose centre of mass satisfies pred(x, y, z)."""
    for i, f in enumerate(obj.Shape.Faces):
        c = f.CenterOfMass
        if pred(c.x, c.y, c.z):
            return f"Face{i + 1}"
    raise ValueError("face not found")


def nearest(result, mesh, pt, field):
    """Value of a result field at the mesh node closest to pt."""
    nodes = mesh.FemMesh.Nodes
    nid = min(nodes, key=lambda n: (nodes[n] - pt).Length)
    return field[result.NodeNumbers.index(nid)]


# ---------------------------------------------------------------- cases
def case_cantilever(mesh_mm=5.0):
    L, b, h, F = 500.0, 20.0, 40.0, 1000.0
    doc = App.newDocument("cantilever")
    box = doc.addObject("Part::Box", "Beam")
    box.Length, box.Width, box.Height = L, b, h
    doc.recompute()
    an, s, me = setup(doc, box, "static", mesh_mm)
    steel(doc, an)
    fx = ObjectsFem.makeConstraintFixed(doc, "Fixed")
    fx.References = [(box, face(box, lambda x, y, z: abs(x) < 1e-6))]
    an.addObject(fx)
    f = ObjectsFem.makeConstraintForce(doc, "Load")
    f.References = [(box, face(box, lambda x, y, z: abs(x - L) < 1e-6))]
    f.Force = f"{F} N"
    f.Direction = (box, [face(box, lambda x, y, z: abs(z - h) < 1e-6)])
    f.Reversed = True                 # push down (-Z)
    an.addObject(f)
    fea, (r,), n = solve(doc, an, s, me)
    I = b * h ** 3 / 12
    tip = max(r.DisplacementLengths)
    # mid-span, top fibre, away from the fixed-face singularity
    sx = nearest(r, me, App.Vector(L / 2, b / 2, h), r.NodeStressXX)
    global LAST_PEAK_VM  # noqa: PLW0603
    LAST_PEAK_VM = max(r.vonMises)    # sits on the fixed face: a singularity (Day 2)
    App.closeDocument(doc.Name)
    return [("tip deflection [mm]", tip, F * L ** 3 / (3 * E * I), n),
            ("sigma_x mid-span top [MPa]", sx, F * (L / 2) * (h / 2) / I, n)]


def case_lame(mesh_mm=3.0):
    ri, ro, t, p = 50.0, 80.0, 20.0, 10.0        # quarter ring, 20 mm slice, 10 MPa
    doc = App.newDocument("lame")
    outer = doc.addObject("Part::Cylinder", "Outer")
    outer.Radius, outer.Height, outer.Angle = ro, t, 90
    inner = doc.addObject("Part::Cylinder", "Inner")
    inner.Radius, inner.Height, inner.Angle = ri, t, 90
    ring = doc.addObject("Part::Cut", "Ring")
    ring.Base, ring.Tool = outer, inner
    doc.recompute()
    an, s, me = setup(doc, ring, "static", mesh_mm)
    steel(doc, an)

    def sym(name, pred, axis):
        d = ObjectsFem.makeConstraintDisplacement(doc, name)
        d.References = [(ring, face(ring, pred))]
        for a in "xyz":
            setattr(d, f"{a}Free", a != axis)
        an.addObject(d)

    sym("SymX", lambda x, y, z: abs(x) < 1e-6, "x")         # cut face on YZ plane
    sym("SymY", lambda x, y, z: abs(y) < 1e-6, "y")         # cut face on XZ plane
    sym("SymZ", lambda x, y, z: abs(z) < 1e-6, "z")         # bottom: plane strain-ish slice
    pr = ObjectsFem.makeConstraintPressure(doc, "Pressure")
    bore = [f"Face{i + 1}" for i, fc in enumerate(ring.Shape.Faces)
            if hasattr(fc.Surface, "Radius") and abs(fc.Surface.Radius - ri) < 1e-6]
    pr.References = [(ring, bore[0])]
    pr.Pressure = f"{p} MPa"
    an.addObject(pr)
    fea, (r,), n = solve(doc, an, s, me)
    a = math.radians(45)
    pt = App.Vector(ri * math.cos(a), ri * math.sin(a), t / 2)
    # hoop stress on the 45 deg line = (sxx + syy)/2 - sxy  (rotate tensor by 45 deg)
    sxx = nearest(r, me, pt, r.NodeStressXX)
    syy = nearest(r, me, pt, r.NodeStressYY)
    sxy = nearest(r, me, pt, r.NodeStressXY)
    hoop = (sxx + syy) / 2 - sxy
    App.closeDocument(doc.Name)
    return [("hoop stress at bore [MPa]", hoop, p * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2), n)]


def case_modal(mesh_mm=5.0):
    L, b, h = 500.0, 20.0, 40.0
    doc = App.newDocument("modal")
    box = doc.addObject("Part::Box", "Beam")
    box.Length, box.Width, box.Height = L, b, h
    doc.recompute()
    an, s, me = setup(doc, box, "frequency", mesh_mm)
    s.EigenmodesCount = 3
    steel(doc, an)
    fx = ObjectsFem.makeConstraintFixed(doc, "Fixed")
    fx.References = [(box, face(box, lambda x, y, z: abs(x) < 1e-6))]
    an.addObject(fx)
    fea, res, n = solve(doc, an, s, me)
    f1 = min(r.EigenmodeFrequency for r in res)
    I, A = h * b ** 3 / 12, b * h          # weak axis (b) bends first
    hand = 1.875104 ** 2 / (2 * math.pi) * math.sqrt(E * I / (RHO * A * L ** 4))
    App.closeDocument(doc.Name)
    return [("1st bending frequency [Hz]", f1, hand, n)]


def case_buckling(mesh_mm=4.0):
    L, b, P = 400.0, 10.0, 1000.0             # 10 x 10 square column, 1 kN reference load
    doc = App.newDocument("buckling")
    box = doc.addObject("Part::Box", "Column")
    box.Length, box.Width, box.Height = b, b, L
    doc.recompute()
    an, s, me = setup(doc, box, "buckling", mesh_mm)
    s.BucklingFactors = 1
    steel(doc, an)
    fx = ObjectsFem.makeConstraintFixed(doc, "Fixed")
    fx.References = [(box, face(box, lambda x, y, z: abs(z) < 1e-6))]
    an.addObject(fx)
    f = ObjectsFem.makeConstraintForce(doc, "Load")
    top = face(box, lambda x, y, z: abs(z - L) < 1e-6)
    f.References = [(box, top)]
    f.Force = f"{P} N"
    f.Direction = (box, [top])
    f.Reversed = True                 # compress (-Z)
    an.addObject(f)
    fea, res, n = solve(doc, an, s, me)
    dat = os.path.join(s.WorkingDir, me.Name + ".dat")
    with open(dat) as fh:   # ccx writes "B U C K L I N G   F A C T O R   O U T P U T"
        txt = fh.read()
    m = re.search(r"F A C T O R\s+O U T P U T.*?FACTOR\s+1\s+(\S+)", txt, re.S)
    factor = float(m.group(1))
    I = b ** 4 / 12
    App.closeDocument(doc.Name)
    return [("critical load [N]", factor * P, math.pi ** 2 * E * I / (4 * L ** 2), n)]


def case_fin(mesh_mm=2.0):
    d, L, k, hc = 10.0, 100.0, 50.0, 25.0      # pin fin: 10 mm dia, 100 mm, k=50 W/mK, h=25 W/m2K
    Tb, Tinf = 373.15, 293.15
    doc = App.newDocument("fin")
    cyl = doc.addObject("Part::Cylinder", "Fin")
    cyl.Radius, cyl.Height = d / 2, L
    doc.recompute()
    an, s, me = setup(doc, cyl, "thermomech", mesh_mm)
    s.ThermoMechType = "pure heat transfer"
    s.ThermoMechSteadyState = True
    steel(doc, an, k=k)
    it = ObjectsFem.makeConstraintInitialTemperature(doc, "T0")
    it.initialTemperature = f"{Tinf} K"
    an.addObject(it)
    tb = ObjectsFem.makeConstraintTemperature(doc, "Base")
    tb.References = [(cyl, face(cyl, lambda x, y, z: abs(z) < 1e-6))]
    tb.Temperature = f"{Tb} K"
    an.addObject(tb)
    hf = ObjectsFem.makeConstraintHeatflux(doc, "Convection")
    hf.References = [(cyl, face(cyl, lambda x, y, z: 1 < z < L - 1))]   # side only, tip adiabatic
    hf.ConstraintType = "Convection"
    hf.AmbientTemp = f"{Tinf} K"
    hf.FilmCoef = f"{hc} W/m^2/K"
    an.addObject(hf)
    fea, (r,), n = solve(doc, an, s, me)
    tip = nearest(r, me, App.Vector(0, 0, L), r.Temperature)
    m = math.sqrt(4 * hc / (k * d * 1e-3))     # 1/m
    hand = Tinf + (Tb - Tinf) / math.cosh(m * L * 1e-3)
    App.closeDocument(doc.Name)
    return [("tip temperature [K]", tip, hand, n)]


CASE_FUNCS = {"cantilever": case_cantilever, "lame": case_lame, "modal": case_modal,
              "buckling": case_buckling, "fin": case_fin}


def run(cases=None):
    rows = []
    for name in cases or CASE_FUNCS:
        for label, fea, hand, nodes in CASE_FUNCS[name]():
            err = 100 * (fea - hand) / hand
            rows.append([name, label, f"{fea:.4g}", f"{hand:.4g}", f"{err:+.2f}", nodes])
            App.Console.PrintMessage(f"{name:10s} {label:30s} FEA {fea:10.4g}  hand {hand:10.4g}  err {err:+6.2f} %  ({nodes} nodes)\n")
    out = os.path.join(HERE, "results")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "verification.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["case", "quantity", "fea", "hand", "error_pct", "nodes"])
        w.writerows(rows)
    return rows


if not globals().get("NO_RUN"):          # convergence.py loads this file with NO_RUN=True
    run(globals().get("CASES"))
