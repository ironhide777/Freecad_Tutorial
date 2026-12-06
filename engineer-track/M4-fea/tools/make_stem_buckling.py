"""
M4 Day 6 answer key: valve stem (M2 gate valve) linear buckling with CalculiX,
compared with Euler and Johnson, and a safety factor against the stem thrust.

  freecadcmd -c "M4_DIR=r'<repo>/engineer-track/M4-fea'; SOLVE=True; exec(open(M4_DIR+'/tools/make_stem_buckling.py').read())"

Reads ../stem-params.csv (placeholders). Saves stem-buckling.FCStd (set-up only) and,
with SOLVE=True, stem-buckling-solved.FCStd (git-ignored) and results/stem-buckling.csv.

Model: plain cylinder of the thread ROOT diameter, axis Z, z = 0 at the wedge end.
  top face  (z = L, stem nut)  Fixed                          -> fixed end
  bottom face (z = 0, wedge)   Displacement x, y fixed (z free) -> pinned, guided end
  bottom face                  Force = closing thrust, pushing +Z (compression)
Units: mm, N, MPa (FreeCAD internal).
"""
import csv
import math
import os
import re
import tempfile

import FreeCAD as App
import Part
import ObjectsFem

M4_DIR = globals().get("M4_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = {r["name"]: float(r["value"]) for r in csv.DictReader(open(os.path.join(M4_DIR, "stem-params.csv")))}
SOLVE = globals().get("SOLVE", False)

d, L, K, E, SY = P["d_root"], P["L"], P["K"], P["E"], P["yield"]

# ---------------------------------------------------------------- thrust (hand calc, placeholders)
F_seat = P["p_design"] * math.pi / 4 * P["seat_dm"] ** 2 * P["mu_seat"]   # disc friction on the seat
F_eject = P["p_design"] * math.pi / 4 * P["stem_d"] ** 2                 # pressure pushing the stem out
F_pack = P["packing_F"]
F_req = F_seat + F_eject + F_pack                                         # required closing thrust
# what an operator can push into the stem: power-screw torque relation (trapezoidal thread)
T_hw = P["rim_F"] * P["hw_d"] / 2                                        # N.mm
dm, l, mu = P["d_mean"], P["lead"], P["mu_thread"]
sec = 1 / math.cos(math.radians(P["thread_half_angle"]))
F_hw = T_hw / (dm / 2 * (l + math.pi * mu * dm * sec) / (math.pi * dm - mu * l * sec))

# ---------------------------------------------------------------- column hand calcs
A = math.pi * d ** 2 / 4
I = math.pi * d ** 4 / 64
r = math.sqrt(I / A)
slender = K * L / r
Cc = math.sqrt(2 * math.pi ** 2 * E / SY)                                 # Euler/Johnson transition
P_euler = math.pi ** 2 * E * I / (K * L) ** 2
P_euler_exact = math.pi ** 2 * E * I / (0.6992 * L) ** 2                  # exact fixed-pinned K
P_johnson = SY * A * (1 - SY * slender ** 2 / (4 * math.pi ** 2 * E))
P_governs = P_johnson if slender < Cc else P_euler

# ---------------------------------------------------------------- model
doc = App.newDocument("stem_buckling")
geo = doc.addObject("Part::Feature", "Stem")
geo.Shape = Part.makeCylinder(d / 2, L, App.Vector(0, 0, 0), App.Vector(0, 0, 1))
doc.recompute()


def face_at_z(z):
    return [f"Face{i + 1}" for i, f in enumerate(geo.Shape.Faces)
            if f.Surface.__class__.__name__ == "Plane" and abs(f.CenterOfMass.z - z) < 1e-6]


an = ObjectsFem.makeAnalysis(doc, "Analysis")
s = ObjectsFem.makeSolverCalculiXCcxTools(doc, "CalculiX")
s.AnalysisType = "buckling"
s.BucklingFactors = 1                       # a round bar buckles in a PAIR of equal modes; asking for 2
                                            # can give two identical factors and 1.1.4 then fails to load
                                            # the results ("Values need to be unique")
s.WorkingDir = tempfile.mkdtemp(prefix="m4_stem_")
an.addObject(s)
m = ObjectsFem.makeMaterialSolid(doc, "StemSteel")
mat = m.Material
mat.update({"Name": "Stem steel (generic)", "YoungsModulus": f"{E} MPa", "PoissonRatio": str(P["nu"]),
            "Density": "7850 kg/m^3"})
m.Material = mat
an.addObject(m)
me = ObjectsFem.makeMeshGmsh(doc, "Mesh")
me.Shape = geo
me.ElementOrder = "2nd"
me.HighOrderOptimize = "Optimization"
me.CharacteristicLengthMax = f"{P['mesh']} mm"
an.addObject(me)
fx = ObjectsFem.makeConstraintFixed(doc, "FixedStemNut")
fx.References = [(geo, f) for f in face_at_z(L)]
an.addObject(fx)
pin = ObjectsFem.makeConstraintDisplacement(doc, "PinnedWedgeEnd")
pin.References = [(geo, f) for f in face_at_z(0.0)]
pin.xFree, pin.yFree, pin.zFree = False, False, True
an.addObject(pin)
fo = ObjectsFem.makeConstraintForce(doc, "ClosingThrust")
fo.References = [(geo, f) for f in face_at_z(0.0)]
fo.Force = f"{F_req:.1f} N"
fo.Direction = (geo, face_at_z(L))          # top face normal = +Z: push the wedge end up into the stem
fo.Reversed = False
an.addObject(fo)
doc.recompute()
doc.saveAs(os.path.join(M4_DIR, "stem-buckling.FCStd"))
print("saved", doc.FileName)

print(f"thrust: seat {F_seat:.0f} + ejection {F_eject:.0f} + packing {F_pack:.0f} = {F_req:.0f} N;"
      f" handwheel max {F_hw:.0f} N (rim torque {T_hw / 1000:.1f} N.m)")
print(f"A {A:.1f} mm2, I {I:.0f} mm4, r {r:.3f} mm, KL/r {slender:.1f}, transition Cc {Cc:.1f}")
print(f"Euler (K={K}) {P_euler:.0f} N, Euler (K=0.6992) {P_euler_exact:.0f} N, Johnson {P_johnson:.0f} N")

if SOLVE:
    from femmesh.gmshtools import GmshTools
    from femtools import ccxtools
    GmshTools(me).create_mesh()
    fea = ccxtools.FemToolsCcx(an, s)
    fea.update_objects(); fea.setup_working_dir(s.WorkingDir); fea.setup_ccx()
    msg = fea.check_prerequisites()
    if msg:
        raise RuntimeError(msg)
    fea.purge_results(); fea.write_inp_file(); fea.ccx_run(); fea.load_results()
    txt = open(os.path.join(s.WorkingDir, me.Name + ".dat")).read()
    blk = txt.split("B U C K L I N G   F A C T O R   O U T P U T")[1]
    factors = [float(x) for x in re.findall(r"^\s+\d+\s+(\S+)\s*$", blk, re.M)]
    P_fea = factors[0] * F_req
    doc.saveAs(os.path.join(M4_DIR, "stem-buckling-solved.FCStd"))
    rows = [
        ["closing thrust required (seat+ejection+packing) [N]", F_req, ""],
        ["max thrust from handwheel (power screw) [N]", F_hw, ""],
        ["slenderness KL/r [-]", slender, ""],
        ["Euler/Johnson transition Cc [-]", Cc, ""],
        ["buckling factor 1 [-]", factors[0], ""],
        ["Pcr FEA = factor x thrust vs Euler K=0.7 [N]", P_fea, P_euler],
        ["Pcr FEA vs Euler exact K=0.6992 [N]", P_fea, P_euler_exact],
        ["Pcr Johnson [N]", P_johnson, ""],
        ["SF = Pcr governing / required thrust [-]", P_governs / F_req, ""],
        ["SF = Pcr governing / handwheel thrust [-]", P_governs / F_hw, ""],
        ["SF FEA-only / handwheel thrust (unconservative) [-]", P_fea / F_hw, ""],
    ]
    os.makedirs(os.path.join(M4_DIR, "results"), exist_ok=True)
    with open(os.path.join(M4_DIR, "results", "stem-buckling.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["quantity", "value", "compare", "error_pct"])
        for q, a, b in rows:
            err = f"{100 * (a - b) / b:+.2f}" if b != "" and "Pcr" in q else ""
            w.writerow([q, f"{a:.4g}", f"{b:.4g}" if b != "" else "", err])
            print(f"{q:55s} {a:12.4g} {b if b == '' else round(b, 1)!s:>12} {err}")
    print(f"nodes {me.FemMesh.NodeCount}, governing: {'Johnson' if slender < Cc else 'Euler'}")
