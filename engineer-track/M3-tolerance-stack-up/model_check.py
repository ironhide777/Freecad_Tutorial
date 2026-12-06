"""model_check.py - drive a Params-driven FreeCAD model to the worst-case limits of a stack
and measure the gap, then compare with stackup.py. M3 Day 4.

Run in the FreeCAD Python console (set the variables you need first, then exec):
    M3_DIR = r"C:\\path\\to\\engineer-track\\M3-tolerance-stack-up"
    exec(open(M3_DIR + r"\\model_check.py").read())
or headless: freecadcmd model_check.py
Defaults check S2 and S3 on m3-proxy.FCStd (made by tools/make_proxy.py). For your own
M2 model set DOC_PATH and CHECKS before exec (ALIAS map + the two faces to measure between;
faces as tuples, e.g. ("planar", "Gland", (0, 0, -1)) or ("cyl", "Bonnet", "smallest")).
The model is restored to its nominal values and never saved.
"""
import csv, os, sys
import FreeCAD as App

M3_DIR = globals().get("M3_DIR") or os.path.dirname(os.path.abspath(globals().get("__file__", "model_check.py")))
if M3_DIR not in sys.path:
    sys.path.insert(0, M3_DIR)
import importlib, stackup
importlib.reload(stackup)
DOC_PATH = globals().get("DOC_PATH") or os.path.join(M3_DIR, "m3-proxy.FCStd")
SHEET = globals().get("SHEET", "Params")

# ---------- face pickers (prefer geometry rules over Face numbers: numbers can change on recompute) ----------
def planar_face(obj_name, normal, pick="largest"):
    """Planar face of obj whose outward normal is ~normal; pick 'largest' area, or 'Face12' style name."""
    def f(doc):
        shp = doc.getObject(obj_name).Shape
        if pick.startswith("Face"):
            return shp.getElement(pick)
        n = App.Vector(*normal)
        cands = [fc for fc in shp.Faces if fc.Surface.TypeId == "Part::GeomPlane"
                 and fc.normalAt(*fc.Surface.parameter(fc.CenterOfMass)).getAngle(n) < 1e-3]
        return max(cands, key=lambda fc: fc.Area)
    return f

def cyl_face(obj_name, pick="largest"):
    """Cylindrical face of obj: 'largest' area, 'smallest' radius, or a 'Face12' style name."""
    def f(doc):
        shp = doc.getObject(obj_name).Shape
        if pick.startswith("Face"):
            return shp.getElement(pick)
        cands = [fc for fc in shp.Faces if fc.Surface.TypeId == "Part::GeomCylinder"]
        if pick == "smallest":
            return min(cands, key=lambda fc: fc.Surface.Radius)
        return max(cands, key=lambda fc: fc.Area)
    return f

# ---------- what to check: stack, LSL, CSV row -> (Params alias, scale), faces ----------
CHECKS = globals().get("CHECKS") or [
    {"stack": "S2", "lsl": 3.0,
     "alias": {"packing_ring_1_h": ("pack_ring_h", 1), "packing_ring_2_h": ("pack_ring_h", 1),
               "packing_ring_3_h": ("pack_ring_h", 1), "gland_spigot_l": ("gland_l", 1),
               "stuffing_box_depth": ("sb_depth", 1)},
     "face_a": planar_face("Gland", (0, 0, -1)),      # flange underside (largest -Z face)
     "face_b": planar_face("Bonnet", (0, 0, 1))},     # bonnet top (largest +Z face)
    {"stack": "S3", "lsl": 0.0, "cases": ("min",),    # radial: CSV rows are radii, Params are diameters
     "alias": {"bonnet_bore_r": ("guide_bore_d", 2), "stem_r": ("stem_d", 2),
               "bore_position": ("pos_e", 1), "register_float": ("reg_float", 1),
               "stem_runout": ("runout_e", 1)},
     "face_a": cyl_face("Stem"),
     "face_b": cyl_face("Bonnet", "smallest")},       # guide bore = smallest cylinder in the bonnet
]

def _face(spec):
    """A face picker, or a tuple you can type before exec (helpers not defined yet):
    ("planar", "Gland", (0, 0, -1))  ("planar", "Gland", (0, 0, -1), "Face7")  ("cyl", "Bonnet", "smallest")"""
    if callable(spec):
        return spec
    kind, *args = spec
    return planar_face(*args) if kind == "planar" else cyl_face(*args)

for _c in CHECKS:
    _c["face_a"], _c["face_b"] = _face(_c["face_a"]), _face(_c["face_b"])

def limit_values(csv_path, shrink):
    """Per CSV row: the limit that shrinks (or grows) the gap. sign +1 shrinks at its low limit."""
    rows = [r for r in csv.DictReader(l for l in open(csv_path) if l.strip() and not l.startswith("#"))]
    out = {}
    for r in rows:
        s, nom = int(r["sign"]), float(r["nominal"])
        lo, hi = nom - float(r["tol_minus"]), nom + float(r["tol_plus"])
        out[r["name"]] = (lo if s > 0 else hi) if shrink else (hi if s > 0 else lo)
    return out

def apply(doc, sheet, alias_map, values):
    wanted = {}
    for name, val in values.items():
        alias, scale = alias_map[name]
        v = round(val * scale, 6)
        if alias in wanted and abs(wanted[alias] - v) > 1e-9:
            raise ValueError(f"rows sharing alias {alias} need different values ({wanted[alias]} vs {v})")
        wanted[alias] = v
    for alias, v in wanted.items():
        cell = sheet.getCellFromAlias(alias)
        unit = " mm" if "mm" in sheet.getContents(cell) else ""
        sheet.set(cell, f"={v}{unit}")      # leading '=' : a typed '-0.03 mm' would be stored as TEXT
    doc.recompute(); doc.recompute()          # twice: lets assemblies/links settle
    return wanted

doc = App.openDocument(DOC_PATH)
sheet = doc.getObject(SHEET)
results = []
for chk in CHECKS:
    csv_path = os.path.join(M3_DIR, "stacks", chk["stack"] + ".csv")
    st = stackup.Stack.from_csv(csv_path, lsl=chk["lsl"]).worst_case()
    cells = {a: sheet.getCellFromAlias(a) for a, _ in chk["alias"].values()}
    saved = {c: sheet.getContents(c) for c in cells.values()}
    try:
        meas = {}
        cases = chk.get("cases", ("min", "max"))
        for case, shrink in (("min", True), ("max", False)):
            if case not in cases:
                continue
            apply(doc, sheet, chk["alias"], limit_values(csv_path, shrink))
            meas[case] = chk["face_a"](doc).distToShape(chk["face_b"](doc))[0]
        for case in cases:
            ok = abs(meas[case] - st[case]) <= 0.001
            line = (f"{chk['stack']} WC {case}: model {meas[case]:.4f} mm | stackup.py {st[case]:.4f} mm | "
                    f"{'MATCH' if ok else 'DIFFERENT - a loop dimension is missing or double-counted'}")
            print(line); results.append(line)
    finally:
        for c, txt in saved.items():
            sheet.set(c, txt)
        doc.recompute()
    nominal = chk["face_a"](doc).distToShape(chk["face_b"](doc))[0]
    line = f"{chk['stack']} nominal (model restored): {nominal:.4f} mm"
    print(line); results.append(line)

App.closeDocument(doc.Name)               # never saved: the model keeps its nominal values
os.makedirs(os.path.join(M3_DIR, "results"), exist_ok=True)
with open(os.path.join(M3_DIR, "results", "model-check.txt"), "w") as fh:
    fh.write(f"model_check.py on {os.path.basename(DOC_PATH)}\n" + "\n".join(results) + "\n")
