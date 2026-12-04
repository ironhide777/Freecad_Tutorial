"""Build a Configuration-table-ready spreadsheet from flange-table.csv.

Run in the FreeCAD Python console (or freecadcmd):
    CSV_PATH = r"<repo>/engineer-track/M1-setup-and-parametric-modelling/flange-table.csv"
    exec(open(r"<repo>/engineer-track/M1-setup-and-parametric-modelling/tools/make_flange_table.py").read())
Or headless:  freecadcmd tools/make_flange_table.py

Layout made (the one the wiki "Configuration Tables" tutorial needs):
    row 1 = headings from the CSV
    row 2 = empty, aliased with the heading names (filled by the binding)
    row 3.. = one row per flange variant (first column = variant name)
Then do the one manual step: right-click cell A2 -> Configuration Table.
"""
import csv, os
import FreeCAD as App

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
CSV = globals().get("CSV_PATH") or os.path.join(HERE, "..", "flange-table.csv")
OUT = os.path.join(os.path.dirname(os.path.abspath(CSV)), "project", "flange-family.FCStd")


def col(i):  # 0 -> A, 25 -> Z, 26 -> AA
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


rows = [r for r in csv.reader(open(CSV)) if r and not r[0].startswith("#")]
head, data = rows[0], rows[1:]
if not data:
    raise SystemExit("flange-table.csv has no data rows yet - fill it from your licensed ASME B16.5 copy.")

doc = App.ActiveDocument or App.newDocument("flange_family")
sh = doc.getObject("FlangeTable") or doc.addObject("Spreadsheet::Sheet", "FlangeTable")
for c, h in enumerate(head):
    sh.set(f"{col(c)}1", h)
    if c:  # first column (Config) keeps no alias
        sh.setAlias(f"{col(c)}2", h)
for r, row in enumerate(data, start=3):
    for c, v in enumerate(row):
        sh.set(f"{col(c)}{r}", ("'" + v) if c == 0 else v)
doc.recompute()
os.makedirs(os.path.dirname(OUT), exist_ok=True)
if not doc.FileName:
    doc.saveAs(OUT)
print(f"FlangeTable: {len(data)} variants, {len(head) - 1} aliases in row 2 -> {doc.FileName}")
print("Next: right-click A2 -> Configuration Table (see M1 Part E guide).")
