"""
M4 Day 3-4 answer key: quarter model of a cylindrical shell with a radial nozzle,
set up for a linear static pressure analysis in FreeCAD FEM + CalculiX.

Build it yourself in the GUI first (Day 3 guide). Use this script to check your setup.

  freecadcmd -c "M4_DIR=r'<repo>/engineer-track/M4-fea'; SOLVE=True; exec(open(M4_DIR+'/tools/make_nozzle.py').read())"

Reads ../nozzle-params.csv. Saves nozzle.FCStd (set-up only) and, with SOLVE=True,
nozzle-solved.FCStd (mesh + results, git-ignored). Open either in the GUI.
Symmetry: x = 0 (plane through nozzle axis, across the shell) and y = 0 (plane through both axes).
Open-ended shell and nozzle: pressure thrust is applied as a tensile (negative) pressure on the cut ends.
"""
import csv
import math
import os
import tempfile

import FreeCAD as App
import Part
import ObjectsFem

M4_DIR = globals().get("M4_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = {r["name"]: float(r["value"]) for r in csv.DictReader(open(os.path.join(M4_DIR, "nozzle-params.csv")))}

ri, t = P["shell_id"] / 2, P["shell_t"]
ro = ri + t
rni, tn = P["nozzle_id"] / 2, P["nozzle_t"]
rno = rni + tn
Ls, H, p = P["shell_half_len"], P["nozzle_proj"], P["pressure"]

# ---------------------------------------------------------------- geometry
X, Z = App.Vector(1, 0, 0), App.Vector(0, 0, 1)
outer = Part.makeCylinder(ro, 2 * Ls, App.Vector(-Ls, 0, 0), X).fuse(Part.makeCylinder(rno, H, App.Vector(), Z))
if P["fillet_r"] > 0:
    # the shell/nozzle intersection curve: edges that lie on both outer surfaces
    def on_both(e):
        return all(abs(math.hypot(v.y, v.z) - ro) < 0.01 and abs(math.hypot(v.x, v.y) - rno) < 0.01
                   for v in e.discretize(9))
    jn = [e for e in outer.Edges if on_both(e)]
    outer = outer.makeFillet(P["fillet_r"], jn)
inner = Part.makeCylinder(ri, 2 * Ls + 2, App.Vector(-Ls - 1, 0, 0), X).fuse(Part.makeCylinder(rni, H + 2, App.Vector(), Z))
solid = outer.cut(inner)
quarter = solid.common(Part.makeBox(Ls + 10, ro + H, 2 * (ro + H), App.Vector(0, 0, -(ro + H))))
quarter = quarter.removeSplitter()

doc = App.newDocument("nozzle")
geo = doc.addObject("Part::Feature", "ShellNozzle")
geo.Shape = quarter
doc.recompute()

def faces(pred):
    return [f"Face{i + 1}" for i, f in enumerate(geo.Shape.Faces) if pred(f)]

def is_cyl(f, r):
    return hasattr(f.Surface, "Radius") and abs(f.Surface.Radius - r) < 1e-6

def planar_at(f, axis, val):
    c = f.CenterOfMass
    return f.Surface.__class__.__name__ == "Plane" and abs(getattr(c, axis) - val) < 1e-6

# ---------------------------------------------------------------- analysis
an = ObjectsFem.makeAnalysis(doc, "Analysis")
s = ObjectsFem.makeSolverCalculiXCcxTools(doc, "CalculiX")
s.AnalysisType = "static"
s.WorkingDir = tempfile.mkdtemp(prefix="m4_nozzle_")
an.addObject(s)

m = ObjectsFem.makeMaterialSolid(doc, "Steel")
mat = m.Material
mat.update({"Name": "Carbon steel (generic)", "YoungsModulus": "200000 MPa", "PoissonRatio": "0.3",
            "Density": "7850 kg/m^3"})
m.Material = mat
an.addObject(m)

for name, axis, val in [("SymX", "x", 0.0), ("SymY", "y", 0.0)]:
    d = ObjectsFem.makeConstraintDisplacement(doc, name)
    d.References = [(geo, f) for f in faces(lambda f: planar_at(f, axis, val))]
    for a in "xyz":
        setattr(d, f"{a}Free", a != axis)
    an.addObject(d)

# z is free on both symmetry planes, so one point must stop rigid-body Z motion.
# Use a single vertex far from the nozzle: fixing a whole face would stop the shell growing radially.
vz = [f"Vertex{i + 1}" for i, v in enumerate(geo.Shape.Vertexes)
      if abs(v.X - Ls) < 1e-6 and abs(v.Y) < 1e-6 and abs(v.Z + ro) < 1e-6]
endz = ObjectsFem.makeConstraintDisplacement(doc, "PointZ")
endz.References = [(geo, vz[0])]
endz.xFree, endz.yFree, endz.zFree = True, True, False
an.addObject(endz)

pr = ObjectsFem.makeConstraintPressure(doc, "InternalPressure")
pr.References = [(geo, f) for f in faces(lambda f: is_cyl(f, ri) or is_cyl(f, rni))]
pr.Pressure = f"{p} MPa"
an.addObject(pr)

# open-end thrust: axial stress = p*ri^2/(ro^2-ri^2), applied as a pull (negative pressure)
for name, axis, val, a, b in [("ShellThrust", "x", Ls, ri, ro), ("NozzleThrust", "z", H, rni, rno)]:
    th = ObjectsFem.makeConstraintPressure(doc, name)
    th.References = [(geo, f) for f in faces(lambda f: planar_at(f, axis, val))]
    th.Pressure = f"{p * a ** 2 / (b ** 2 - a ** 2)} MPa"
    th.Reversed = True
    an.addObject(th)

me = ObjectsFem.makeMeshGmsh(doc, "Mesh")
me.Shape = geo
me.ElementOrder = "2nd"
me.HighOrderOptimize = "Optimization"   # avoids "nonpositive jacobian" on curved tet10s
me.CharacteristicLengthMax = f"{P['mesh_far']} mm"
an.addObject(me)
reg = ObjectsFem.makeMeshRegion(doc, me, P["mesh_junction"], "JunctionRefine")
reg.References = [(geo, f) for f in faces(lambda f: f.BoundBox.XMax < rno * 2.5 and f.BoundBox.ZMin > 0
                                         and not planar_at(f, "z", H) and not planar_at(f, "x", 0.0)
                                         and not planar_at(f, "y", 0.0))]
doc.recompute()

doc.saveAs(os.path.join(M4_DIR, "nozzle.FCStd"))      # set-up only, small: this one goes in git
print("saved", doc.FileName)
if globals().get("SOLVE"):
    from femmesh.gmshtools import GmshTools
    from femtools import ccxtools
    GmshTools(me).create_mesh()
    fea = ccxtools.FemToolsCcx(an, s)
    fea.update_objects()
    fea.setup_working_dir(s.WorkingDir)
    fea.setup_ccx()
    msg = fea.check_prerequisites()
    if msg:
        raise RuntimeError(msg)
    fea.purge_results(); fea.write_inp_file(); fea.ccx_run(); fea.load_results()
    r = [o for o in an.Group if o.isDerivedFrom("Fem::FemResultObject")][0]
    nodes = me.FemMesh.Nodes
    # far-field check on the shell bore, opposite the nozzle (bottom, y = 0 plane), mid-length
    pt = App.Vector(0.55 * Ls, 0, -ri)
    i = r.NodeNumbers.index(min(nodes, key=lambda n: (nodes[n] - pt).Length))
    hoop_fea, axial_fea = r.NodeStressYY[i], r.NodeStressXX[i]
    hoop_lame = p * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2)
    axial_hand = p * ri ** 2 / (ro ** 2 - ri ** 2)
    print(f"far-field axial: FEA {axial_fea:.1f} MPa, hand {axial_hand:.1f} MPa")
    peak = max(r.vonMises)
    pk_node = r.NodeNumbers[list(r.vonMises).index(peak)]
    print(f"nodes {me.FemMesh.NodeCount}")
    print(f"far-field hoop at bore: FEA {hoop_fea:.1f} MPa, Lame {hoop_lame:.1f} MPa")
    print(f"peak von Mises {peak:.1f} MPa at {nodes[pk_node]}  ->  SCF ~ {peak / hoop_lame:.2f}")
    doc.saveAs(os.path.join(M4_DIR, "nozzle-solved.FCStd"))   # large, git-ignored
    print("saved", doc.FileName)
