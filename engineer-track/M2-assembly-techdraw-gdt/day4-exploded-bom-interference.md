# M2 · Day 4 — Exploded view, BOM, interference

**Time:** ~2 h · **Output:** an exploded view, `bom.csv`, an interference report.

## 1. Exploded view (30 min)
[Assembly → Exploded View](https://wiki.freecad.org/Assembly_CreateView). Add one step per part along +Z, in disassembly order: handwheel → gland → studs/nuts → bonnet → gasket → stem → wedge. Save a render to `renders/exploded.png` ([Std ViewScreenShot](https://wiki.freecad.org/Std_ViewScreenShot)). You will reuse this exploded view on the GA drawing.

## 2. BOM (30 min)
[Assembly → Bill of Materials](https://wiki.freecad.org/Assembly_CreateBom) (shortcut **O**). Read *Auto-population of BOM columns* on that page first: add **Material** and **Part No.** columns and fill them as properties on each Body so they flow into the BOM. Turn off "detail sub-assemblies" if the studs/nuts are grouped. The result is a Spreadsheet: right-click → Export → `bom.csv`. Keep the item numbers; the balloons use them on Day 5.

## 3. Interference (30 min)
FreeCAD has no one-click global interference check. Use [Part → Check Geometry](https://wiki.freecad.org/Part_CheckGeometry) on each part, then check pairs in the console:
```python
import itertools, FreeCAD as App
asm = App.ActiveDocument.getObject("Assembly")
parts = [o for o in asm.OutList if hasattr(o, "Shape") and o.Shape.Volume > 0]
for a, b in itertools.combinations(parts, 2):
    v = a.Shape.common(b.Shape).Volume
    if v > 1e-3: print(f"CLASH {a.Label} x {b.Label}: {v:.2f} mm³")
```
Run it at **closed** and **full open**. Expected "clashes" are thread engagement (stud/body) and the gasket if it's compressed; note those as intended. Fix anything else.

**Next:** [Day 5](day5-techdraw.md)
