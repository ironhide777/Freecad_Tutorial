"""M5 Day 5 answer key: gate-valve internal fluid volume ("negative" of the valve).

Builds the water volume inside the M2 gate valve from ../../M2-assembly-techdraw-gdt/valve-params.csv:
  pipe bore + body cavity - wedge - stem, with straight pipe extensions so the pressure taps sit
  2D upstream and 6D downstream of the end faces (ISA/IEC style test section).
Cases (wedge lift above the closed position):
  pipe   no valve at all: straight pipe of the same length (friction baseline)
  open100  lift = stroke                (full open)
  open50   lift = stroke / 2            (50 % travel)
Outputs (in M5_DIR):
  valve-fluid.FCStd                     all cases as Part features (open it, look, measure)
  geometry/valve-fluid-<case>-half.step half model (y >= 0), faces: inlet, outlet, symmetry, wall -> CfdOF route
  geometry/valve-fluid-<case>-wall.stl  wall surface only, metres, ends extended 2 mm -> snappyHexMesh route
  results/valve-fluid.csv               lift, open area, volumes, tap positions
Run in the FreeCAD Python console:
    M5_DIR = r"C:\\path\\to\\Freecad_Tutorial\\engineer-track\\M5-cfd"; exec(open(M5_DIR + r"\\tools\\make_valve_fluid.py").read())
or headless:  freecadcmd tools/make_valve_fluid.py
Simplifications (say them in your report): wedge = flat disc (the 5 deg seat taper and the seat
pockets are ignored), stem = plain cylinder through the cavity, no fillets, cavity = obround
offset of the chamber by wall_t (as in M2 Day 1).
"""
import csv, math, os
import FreeCAD as App
import Part, Mesh, MeshPart

if "M5_DIR" in globals():
    M5 = M5_DIR
elif "__file__" in globals():
    M5 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
else:
    M5 = os.getcwd()
CSV = os.path.join(M5, "..", "M2-assembly-techdraw-gdt", "valve-params.csv")

# ---------- read the M2 parameters (simple '=' expressions allowed) ----------
P = {}
with open(CSV, newline="") as f:
    for r in csv.DictReader(f):
        v = r["value"].strip()
        if v.startswith("="):
            v = v[1:].replace("mm", "")
            v = eval(v, {}, dict(P))
        P[r["alias"].strip()] = float(v)

D = P["bore_d"]; R = D / 2
ftf = P["ftf"]
cav_w = P["ch_w"] - 2 * P["wall_t"]           # cavity along flow (X)
cav_l = P["ch_l"] - 2 * P["wall_t"]           # cavity across flow (Y)
cav_top = P["ch_h"]                           # bonnet face
cav_bot = -(R + 10.0)                         # M2 Day 1: pocket to bore_d/2 + 10 below the axis
wedge_d, wedge_t, stem_d, stroke = P["wedge_d"], P["wedge_t"], P["stem_d"], P["stroke"]

UP_TAP, DN_TAP = 2 * D, 6 * D                 # taps from the end faces
UP_DEV, DN_EXTRA = 4 * D, 2 * D               # extra pipe before the upstream tap / after the downstream tap
x_in = -ftf / 2 - UP_TAP - UP_DEV
x_out = ftf / 2 + DN_TAP + DN_EXTRA
x_tap_up, x_tap_dn = -ftf / 2 - UP_TAP, ftf / 2 + DN_TAP
CASES = globals().get("CASES", {"pipe": None, "open100": stroke, "open50": stroke / 2})

V = App.Vector
def pipe(x0, x1, r=R):
    return Part.makeCylinder(r, x1 - x0, V(x0, 0, 0), V(1, 0, 0))

def cavity():
    # obround: straight sides along Y, semicircle ends (radius cav_w/2) at +/-Y
    h = cav_top - cav_bot; rr = cav_w / 2; s = cav_l / 2 - rr
    box = Part.makeBox(cav_w, 2 * s, h, V(-rr, -s, cav_bot))
    c1 = Part.makeCylinder(rr, h, V(0, s, cav_bot)); c2 = Part.makeCylinder(rr, h, V(0, -s, cav_bot))
    return box.fuse([c1, c2]).removeSplitter()

def open_area_fraction(lift, n=400):
    """bore circle area not covered by the wedge disc (radius wedge_d/2 centred at z = lift)."""
    rw = wedge_d / 2; free = 0; tot = 0
    for i in range(n):
        for j in range(n):
            y = -R + (i + .5) * D / n; z = -R + (j + .5) * D / n
            if y * y + z * z <= R * R:
                tot += 1
                if y * y + (z - lift) ** 2 > rw * rw:
                    free += 1
    return free / tot

def fluid(lift, ext=0.0):
    f = pipe(x_in - ext, x_out + ext)
    if lift is None:
        return f
    f = f.fuse(cavity())
    wedge = Part.makeCylinder(wedge_d / 2, wedge_t, V(-wedge_t / 2, 0, lift), V(1, 0, 0))
    stem = Part.makeCylinder(stem_d / 2, cav_top + 10 - lift, V(0, 0, lift))
    return f.cut(wedge.fuse(stem)).removeSplitter()

def half(shape):
    big = 1000
    return shape.common(Part.makeBox(2 * big, big, 2 * big, V(-big, 0, -big))).removeSplitter()

def name_faces(sh):
    out = {}
    for i, fc in enumerate(sh.Faces, 1):
        c = fc.CenterOfMass; n = None
        if abs(c.x - x_in) < 1e-6 and fc.Surface.__class__.__name__ == "Plane": n = "inlet"
        elif abs(c.x - x_out) < 1e-6 and fc.Surface.__class__.__name__ == "Plane": n = "outlet"
        elif fc.BoundBox.YLength < 1e-6 and abs(fc.BoundBox.YMax) < 1e-6: n = "symmetry"
        else: n = "wall"
        out.setdefault(n, []).append(f"Face{i}")
    return out

os.makedirs(os.path.join(M5, "geometry"), exist_ok=True)
os.makedirs(os.path.join(M5, "results"), exist_ok=True)
doc = App.newDocument("valve_fluid")
rows = []
for case, lift in CASES.items():
    full = fluid(lift)
    hf = half(full)
    obj = doc.addObject("Part::Feature", f"Fluid_{case}"); obj.Shape = hf
    faces = name_faces(hf)
    hf.exportStep(os.path.join(M5, "geometry", f"valve-fluid-{case}-half.step"))
    # wall-only STL for snappyHexMesh: full model, ends extended 2 mm, scaled to metres
    ext = fluid(lift, ext=2.0)
    m = MeshPart.meshFromShape(Shape=ext, LinearDeflection=0.05, AngularDeflection=0.2618, Relative=False)
    ends = (x_in - 2.0, x_out + 2.0)                         # drop only the two end caps
    caps = [i for i, f in enumerate(m.Facets)
            if any(all(abs(pt[0] - xe) < 1e-6 for pt in f.Points) for xe in ends)]
    m.removeFacets(caps)
    mat = App.Matrix(); mat.scale(0.001, 0.001, 0.001); m.transform(mat)
    m.write(os.path.join(M5, "geometry", f"valve-fluid-{case}-wall.stl"))
    af = 1.0 if lift is None else open_area_fraction(lift)
    rows.append(dict(case=case, lift_mm="" if lift is None else round(lift, 2), open_area_frac=round(af, 3),
                     fluid_volume_full_cm3=round(full.Volume / 1000, 2), half_volume_cm3=round(hf.Volume / 1000, 2),
                     n_faces_half=len(hf.Faces), faces=" ".join(f"{k}:{'+'.join(v)}" for k, v in faces.items()),
                     stl_triangles=m.CountFacets, x_in=x_in, x_tap_up=x_tap_up, x_tap_dn=x_tap_dn, x_out=x_out))
    print(case, rows[-1])
doc.recompute()
doc.saveAs(os.path.join(M5, "valve-fluid.FCStd"))
with open(os.path.join(M5, "results", "valve-fluid.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
gap = stroke - R - wedge_d / 2
print(f"wedge bottom at full open is {gap:+.1f} mm from the bore top (negative = wedge still in the bore)")
