"""Create the 'Params' spreadsheet in the active document from valve-params.csv.
Run in the FreeCAD Python console:
    CSV_PATH = r'/path/to/valve-params.csv'; exec(open('/path/to/tools/make_params.py').read())
Or headless: freecadcmd tools/make_params.py  (creates gate-valve.FCStd next to the CSV)
"""
import csv, os
import FreeCAD as App

here = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
csv_path = globals().get("CSV_PATH") or os.path.join(here, "..", "valve-params.csv")

doc = App.ActiveDocument or App.newDocument("gate_valve")
sheet = doc.getObject("Params") or doc.addObject("Spreadsheet::Sheet", "Params")

for c, h in zip("ABCD", ("alias", "value", "group", "source")):
    sheet.set(f"{c}1", h)
with open(csv_path, newline="") as f:
    for i, r in enumerate(csv.DictReader(f), start=2):
        val = r["value"].strip()
        if r["unit"].strip():
            val = f"{val} {r['unit'].strip()}"          # unit-aware cell, e.g. '50 mm'
        sheet.set(f"A{i}", r["alias"])
        sheet.set(f"B{i}", val)
        sheet.set(f"C{i}", r["group"])
        sheet.set(f"D{i}", "'" + r["source"])            # leading ' keeps it as text
        sheet.setAlias(f"B{i}", r["alias"])
doc.recompute()
print("Params ready:", [sheet.getAlias(f"B{i}") for i in range(2, 6)], "...")

if not App.GuiUp and not doc.FileName:
    doc.saveAs(os.path.join(here, "..", "gate-valve.FCStd"))
