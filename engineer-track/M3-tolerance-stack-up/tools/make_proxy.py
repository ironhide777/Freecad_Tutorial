"""make_proxy.py - build m3-proxy.FCStd: a tiny, Params-driven stand-in for the M2 valve
(bonnet with stuffing box + guide bore, packing, gland, stem) so model_check.py can be
tested before your own gate-valve.FCStd is finished. Answer key / test rig for M3 Day 4.

Params come from ../M2-assembly-techdraw-gdt/valve-params.csv (same as M2 make_params.py)
plus the M3 aliases below. Run:  freecadcmd tools/make_proxy.py
or in the console:  M3_DIR = r"..."; exec(open(M3_DIR + r"\\tools\\make_proxy.py").read())
"""
import csv, os
import FreeCAD as App
import Part

M3_DIR = globals().get("M3_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(globals().get("__file__", "tools/x.py"))))
CSV_PATH = globals().get("CSV_PATH") or os.path.join(M3_DIR, "..", "M2-assembly-techdraw-gdt", "valve-params.csv")
# M3 additions (PLACEHOLDER, add the same aliases to your own M2 Params sheet)
M3_ALIASES = [
    ("pack_ring_h", "8 mm", "packing installed height per ring (supplier)"),
    ("pack_n", "3", "number of packing rings"),
    ("guide_bore_d", "20.14 mm", "bonnet stem guide bore (S3)"),
    ("pos_e", "0 mm", "S3 test offset: bore position deviation (0 = nominal)"),
    ("reg_float", "0 mm", "S3 test offset: bonnet register float"),
    ("runout_e", "0 mm", "S3 test offset: stem runout"),
]

doc = App.newDocument("m3_proxy")
P = doc.addObject("Spreadsheet::Sheet", "Params")
for c, h in zip("ABCD", ("alias", "value", "group", "source")):
    P.set(f"{c}1", h)
i = 2
with open(CSV_PATH, newline="") as f:
    for r in csv.DictReader(f):
        val = r["value"].strip() + (f" {r['unit'].strip()}" if r["unit"].strip() else "")
        P.set(f"A{i}", r["alias"]); P.set(f"B{i}", val); P.set(f"C{i}", r["group"]); P.set(f"D{i}", "'" + r["source"])
        P.setAlias(f"B{i}", r["alias"]); i += 1
for alias, val, note in M3_ALIASES:
    P.set(f"A{i}", alias); P.set(f"B{i}", val); P.set(f"C{i}", "M3"); P.set(f"D{i}", "'" + note)
    P.setAlias(f"B{i}", alias); i += 1
doc.recompute()

def cyl(name, r_expr, h_expr, z_expr="0 mm", x_expr=None):
    o = doc.addObject("Part::Cylinder", name)
    o.setExpression("Radius", r_expr); o.setExpression("Height", h_expr)
    o.setExpression(".Placement.Base.z", z_expr)
    if x_expr:
        o.setExpression(".Placement.Base.x", x_expr)
    return o

# Bonnet: plain cylinder, top at z = bonnet_h, stuffing box pocket from the top, guide bore below it
blank = cyl("BonnetBlank", "50 mm", "Params.bonnet_h")
box = cyl("StuffingBoxTool", "Params.sb_d / 2", "Params.sb_depth + 1 mm", "Params.bonnet_h - Params.sb_depth")
bore = cyl("GuideBoreTool", "Params.guide_bore_d / 2", "Params.bonnet_h + 2 mm", "-1 mm")
cut1 = doc.addObject("Part::Cut", "BonnetCut1"); cut1.Base, cut1.Tool = blank, box
bonnet = doc.addObject("Part::Cut", "Bonnet"); bonnet.Base, bonnet.Tool = cut1, bore
# Packing stack sits on the stuffing-box bottom
packing = cyl("Packing", "Params.sb_d / 2", "Params.pack_n * Params.pack_ring_h", "Params.bonnet_h - Params.sb_depth")
# Gland: spigot rests on the packing, flange on top of the spigot
spigot = cyl("GlandSpigot", "Params.sb_d / 2 - 0.25 mm", "Params.gland_l",
             "Params.bonnet_h - Params.sb_depth + Params.pack_n * Params.pack_ring_h")
flange = cyl("GlandFlange", "35 mm", "10 mm",
             "Params.bonnet_h - Params.sb_depth + Params.pack_n * Params.pack_ring_h + Params.gland_l")
gland = doc.addObject("Part::MultiFuse", "Gland"); gland.Shapes = [spigot, flange]
# Stem: offset in +X by the S3 deviations (0 at nominal)
stem = cyl("Stem", "Params.stem_d / 2", "Params.bonnet_h + 60 mm", "-20 mm",
           "Params.pos_e + Params.reg_float + Params.runout_e")
doc.recompute()
out = os.path.join(M3_DIR, "m3-proxy.FCStd")
doc.saveAs(out)
print("Saved", out, "| states:", {o.Name: o.State for o in doc.Objects if o.State != ['Up-to-date'] and o.State})
