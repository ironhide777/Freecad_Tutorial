"""
M1 Part D/E extra: parametric INCH hex bolt driven by four configuration tables.

    Size      1/4 ... 1-1/2           (fasteners-inch.csv, or fasteners-inch.local.csv if present)
    Series    UNC / UNF / 8UN         (pitch = 1 / TPI; 8UN falls back to UNC below 1 in)
    Length    1 in ... 8 in, 1/4 steps
    Material  SAE J429 Gr 5/8, ASTM A193 B7, A320 L7, A193 B8M, A453 660   (fastener-materials.csv)

Pick a value from each drop-down on the Body (Data tab, group "Configuration") and the bolt rebuilds:
head, shank, chamfered tip and a real 60 deg thread (subtractive helix) whose pitch follows the series.
The Calc sheet gives pitch, thread length, tensile stress area and load capacity; the Report sheet\ngives the designation and the mass from the model volume.

Run in the FreeCAD Python console (or freecadcmd):
    TOOLS_DIR = r"C:\\path\\to\\Freecad_Tutorial\\engineer-track\\M1-setup-and-parametric-modelling\\tools"
    exec(open(TOOLS_DIR + r"\\make_fastener_inch.py").read())
Saves FASTENERS_INCH.FCStd in TOOLS_DIR. Set TEST = True first to rebuild a few configurations and check them.

Head proportions in the shipped CSV are PLACEHOLDERS (not ASME B18.2.1 values). Put licensed values in
fasteners-inch.local.csv (same columns, git-ignored) and re-run. Material strengths are typical minimums:
check the ASTM/SAE spec for your size range before using them.
"""
import csv
import os

import FreeCAD as App
import Part
import Sketcher

TOOLS_DIR = globals().get("TOOLS_DIR") or os.path.dirname(os.path.abspath(__file__))


def read_csv(name):
    local = os.path.join(TOOLS_DIR, name.replace(".csv", ".local.csv"))
    path = local if os.path.exists(local) else os.path.join(TOOLS_DIR, name)
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh)), path


def frac(x):
    """2.25 -> '2-1/4 in'"""
    whole, rem = int(x), round((x - int(x)) * 16)
    if rem == 0:
        return f"{whole} in"
    num, den = rem, 16
    while num % 2 == 0:
        num, den = num // 2, den // 2
    return f"{whole}-{num}/{den} in" if whole else f"{num}/{den} in"


doc = App.newDocument("FASTENERS_INCH")
part = doc.addObject("App::Part", "BOLT_INCH")
body = doc.addObject("PartDesign::Body", "Body")
body.Label = "BOLT"
part.addObject(body)


def config_table(sheet_name, prop, header, rows):
    """Build a FreeCAD 1.x configuration table: row 1 = headers, row 2 = live (bound) row,
    row 3+ = one configuration per row, column A = the name shown in the drop-down."""
    sh = doc.addObject("Spreadsheet::Sheet", sheet_name)
    cols = [chr(ord("A") + i) for i in range(len(header))]
    for c, h in zip(cols, header):
        sh.set(f"{c}1", h)
    for r, row in enumerate(rows, start=3):
        for c, v in zip(cols, row):
            sh.set(f"{c}{r}", str(v) if c != "A" else "'" + str(v))
    for c, h in zip(cols[1:], header[1:]):
        sh.setAlias(f"{c}2", h)
    body.addProperty("App::PropertyEnumeration", prop, "Configuration", f"{sheet_name} configuration")
    body.setExpression(f".{prop}.Enum", f"{sheet_name}.cells[<<A3:|>>]")
    doc.recompute()                       # fill the drop-down before binding row 2 to it
    sh.set("A2", f"=hiddenref(Body.{prop}.String)")
    last = cols[-1]
    sh.setExpression(f".cells.Bind.B2.{last}2",
                     f"tuple(.cells; <<B>> + str(hiddenref(Body.{prop}) + 3); "
                     f"<<{last}>> + str(hiddenref(Body.{prop}) + 3))")
    return sh


sizes, size_src = read_csv("fasteners-inch.csv")
mats, _ = read_csv("fastener-materials.csv")

config_table("Sizes", "Size", ["size", "D_in", "tpi_unc", "tpi_unf", "tpi_8un", "head_w_in", "head_h_in"],
             [[r["size"], r["D_in"], r["tpi_unc"], r["tpi_unf"], r["tpi_8un"], r["head_w_in"], r["head_h_in"]]
              for r in sizes])
config_table("Series", "Series", ["series", "series_idx"], [["UNC", 0], ["UNF", 1], ["8UN", 2]])
config_table("Lengths", "Length", ["length", "L_in"],
             [[frac(1 + 0.25 * i), 1 + 0.25 * i] for i in range(29)])          # 1 in ... 8 in
config_table("Materials", "Material", ["material", "density", "E_GPa", "yield_ksi", "tensile_ksi"],
             [[r["material"], r["density_kg_m3"], r["E_GPa"], r["yield_ksi"], r["tensile_ksi"]] for r in mats])

# ---------------------------------------------------------------- derived values
calc = doc.addObject("Spreadsheet::Sheet", "Calc")
derived = [
    ("major_d", "=Sizes.D_in * 25.4 mm", "major diameter"),
    ("major_r", "=major_d / 2", ""),
    ("tpi", "=Series.series_idx == 0 ? Sizes.tpi_unc : (Series.series_idx == 1 ? Sizes.tpi_unf : "
            "(Sizes.tpi_8un > 0 ? Sizes.tpi_8un : Sizes.tpi_unc))", "threads per inch"),
    ("pitch", "=25.4 mm / tpi", "pitch"),
    ("thread_depth", "=0.6134 * pitch", "thread depth (external, approx.)"),
    ("tip_chamfer", "=pitch", "tip chamfer"),
    ("bolt_len", "=Lengths.L_in * 25.4 mm", "length under head"),
    ("LT_std", "=(Lengths.L_in <= 6 ? 2 * Sizes.D_in + 0.25 : 2 * Sizes.D_in + 0.5) * 25.4 mm",
     "hex bolt thread-length rule (2D + 1/4 in, or + 1/2 in over 6 in long)"),
    ("thread_len", "=LT_std < bolt_len - pitch ? LT_std : bolt_len - pitch", "modelled thread length"),
    ("full_thread", "=LT_std < bolt_len - pitch ? 0 : 1", "1 = threaded to the head"),
    ("head_w", "=Sizes.head_w_in * 25.4 mm", "head across flats"),
    ("head_h", "=Sizes.head_h_in * 25.4 mm", "head height"),
    ("As_in2", "=0.7854 * (Sizes.D_in - 0.9743 / tpi) ^ 2", "tensile stress area, in^2"),
    ("yield_kip", "=As_in2 * Materials.yield_ksi", "load at yield, kip"),
    ("tensile_kip", "=As_in2 * Materials.tensile_ksi", "minimum tensile load, kip"),
    ("tensile_kN", "=tensile_kip * 4.44822", "minimum tensile load, kN"),
]
calc.set("A1", "name"); calc.set("B1", "value"); calc.set("C1", "meaning")
for i, (alias, expr, note) in enumerate(derived, start=2):
    calc.set(f"A{i}", alias)
    calc.set(f"B{i}", expr)
    calc.setAlias(f"B{i}", alias)
    calc.set(f"C{i}", note)
doc.recompute()

# ---------------------------------------------------------------- geometry (primitives = no sketch to break)
xy = (body.Origin.OriginFeatures[3], [""])   # XY_Plane
origin_z = (body.Origin.OriginFeatures[2], [""])   # Z_Axis

head = body.newObject("PartDesign::AdditivePrism", "Head")
head.Polygon = 6
head.setExpression("Circumradius", "Calc.head_w / sqrt(3)")
head.setExpression("Height", "Calc.head_h")
head.setExpression(".AttachmentOffset.Base.z", "-Calc.head_h")

shank = body.newObject("PartDesign::AdditiveCylinder", "Shank")
shank.setExpression("Radius", "Calc.major_r")
shank.setExpression("Height", "Calc.bolt_len - Calc.tip_chamfer")

tip = body.newObject("PartDesign::AdditiveCone", "Tip")
tip.setExpression("Radius1", "Calc.major_r")
tip.setExpression("Radius2", "Calc.major_r - Calc.tip_chamfer")
tip.setExpression("Height", "Calc.tip_chamfer")
tip.setExpression(".AttachmentOffset.Base.z", "Calc.bolt_len - Calc.tip_chamfer")

for f in (head, shank, tip):
    f.AttachmentSupport = [xy]
    f.MapMode = "FlatFace"

# thread groove profile on XZ (sketch x = radius, sketch y = axial position)
sk = body.newObject("Sketcher::SketchObject", "ThreadProfile")
sk.AttachmentSupport = [(body.Origin.OriginFeatures[4], [""])]   # XZ_Plane
sk.MapMode = "FlatFace"
pts = [App.Vector(8, 40, 0), App.Vector(8, 44, 0), App.Vector(5, 42, 0)]
for a, b in ((0, 1), (1, 2), (2, 0)):
    sk.addGeometry(Part.LineSegment(pts[a], pts[b]), False)
sk.addConstraint([Sketcher.Constraint("Coincident", 0, 2, 1, 1),
                  Sketcher.Constraint("Coincident", 1, 2, 2, 1),
                  Sketcher.Constraint("Coincident", 2, 2, 0, 1)])
z0 = "(Calc.bolt_len - Calc.thread_len)"
exprs = [("DistanceX", 0, 1, "Calc.major_r + 0.1 * Calc.pitch"), ("DistanceY", 0, 1, f"{z0} - 0.4119 * Calc.pitch"),
         ("DistanceX", 0, 2, "Calc.major_r + 0.1 * Calc.pitch"), ("DistanceY", 0, 2, f"{z0} + 0.4119 * Calc.pitch"),
         ("DistanceX", 1, 2, "Calc.major_r - Calc.thread_depth"), ("DistanceY", 1, 2, z0)]
for typ, geo, pos, expr in exprs:
    p = pts[{(0, 1): 0, (0, 2): 1, (1, 2): 2}[(geo, pos)]]
    i = sk.addConstraint(Sketcher.Constraint(typ, -1, 1, geo, pos, p.x if typ == "DistanceX" else p.y))
    sk.setExpression(f"Constraints[{i}]", expr)

thread = body.newObject("PartDesign::SubtractiveHelix", "Thread")
thread.Profile = sk
thread.ReferenceAxis = origin_z
thread.Mode = "pitch-height-angle"
thread.setExpression("Pitch", "Calc.pitch")
thread.setExpression("Height", "Calc.thread_len + 2 * Calc.pitch")
sk.Visibility = False

# Report sheet: reads the finished Body, so it must be a separate sheet (Calc feeds the Body; a
# Body -> Calc -> Body loop is a cyclic dependency).
rep = doc.addObject("Spreadsheet::Sheet", "Report")
for i, (alias, expr) in enumerate([
        ("designation", "=hiddenref(Body.Size.String) + <<->> + str(Calc.tpi) + << >> + hiddenref(Body.Series.String) "
                        "+ << x >> + hiddenref(Body.Length.String) + <<, >> + hiddenref(Body.Material.String)"),
        ("mass_kg", "=Body.Shape.Volume / 1e9 * Materials.density"),
        ("tensile_kip", "=Calc.tensile_kip"),
        ("yield_kip", "=Calc.yield_kip")], start=1):
    rep.set(f"A{i}", alias)
    rep.set(f"B{i}", expr)
    rep.setAlias(f"B{i}", alias)
doc.recompute()

out = os.path.join(TOOLS_DIR, "FASTENERS_INCH.FCStd")
doc.saveAs(out)
App.Console.PrintMessage(f"saved {out}  (sizes from {os.path.basename(size_src)})\n")

if globals().get("TEST"):
    for size, series, length, mat in [("1/4", "UNC", "1 in", "SAE J429 Grade 5"),
                                      ("1/2", "UNC", "2-1/2 in", "ASTM A193 B7"),
                                      ("1/2", "UNF", "2-1/2 in", "ASTM A193 B7"),
                                      ("1-1/4", "8UN", "6 in", "ASTM A320 L7"),
                                      ("7/8", "8UN", "8 in", "ASTM A193 B8M Class 1")]:
        body.Size, body.Series, body.Length, body.Material = size, series, length, mat
        doc.recompute()
        doc.recompute()     # second pass: mass uses the rebuilt volume
        ok = body.Shape.isValid() and all(f.isValid() for f in body.Group)
        App.Console.PrintMessage(
            f"TEST {rep.designation:55s} P={calc.pitch.Value:.3f} mm  thread={calc.thread_len.Value:.1f} mm  "
            f"As={calc.As_in2:.4f} in2  Fu={calc.tensile_kip:.1f} kip  mass={rep.mass_kg:.3f} kg  "
            f"valid={ok}\n")
    body.Size, body.Series, body.Length, body.Material = "1/2", "UNC", "2-1/2 in", "ASTM A193 B7"
    doc.recompute()
    doc.save()
