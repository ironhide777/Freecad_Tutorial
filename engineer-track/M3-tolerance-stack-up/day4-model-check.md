# M3 · Day 4 — Check the stack against the CAD model

**Time:** ~2–3 h · **Output:** `model_check.py`, with the WC min/max gap measured in `gate-valve.FCStd` matching the Day 2 numbers.

**Idea:** the M2 model is driven by `Params`. Push every loop dimension to the limit that **shrinks** the gap → recompute → measure. Then push them to the limits that **grow** it. If the model's gap ≠ your WC result, your loop is missing (or double-counting) a dimension. That discovery is the lesson; log it.

## Steps
1. Make sure every loop dimension is a `Params` alias. Add any that are hard-coded in M2.
2. `model_check.py` skeleton (pattern tested in FreeCAD 1.1.4):
   ```python
   import csv, FreeCAD as App
   doc = App.openDocument(r"<repo>/engineer-track/M2-assembly-techdraw-gdt/gate-valve.FCStd")
   P = doc.getObject("Params")
   # map CSV name -> Params alias (fill in yours)
   ALIAS = {"wedge_tslot_to_seat_face": "wedge_t", ...}
   def set_limits(csv_path, shrink=True):
       for r in csv.DictReader(l for l in open(csv_path) if not l.startswith("#")):
           s, nom = int(r["sign"]), float(r["nominal"])
           lo, hi = nom - float(r["tol_minus"]), nom + float(r["tol_plus"])
           val = (lo if s > 0 else hi) if shrink else (hi if s > 0 else lo)
           P.set(P.getCellFromAlias(ALIAS[r["name"]]), f"{val} mm")
       doc.recompute()
   set_limits("stacks/S1.csv", shrink=True)
   a, b = doc.getObject("Stem"), doc.getObject("Bonnet")   # the two gap faces' parts
   print("WC min gap (model):", a.Shape.distToShape(b.Shape)[0])
   ```
   For a gap between two specific faces, use `a.Shape.Faces[i].distToShape(b.Shape.Faces[j])`. Find the face indices by clicking the face and reading the status bar (`Face12` → index 11).
3. Close the model **without saving**, or reload the nominal `valve-params.csv` with `make_params.py`.
4. The assembly must re-solve after parameter changes. If a joint flips, recompute twice or run **Solve Assembly**.

Reference: [Topological data scripting](https://wiki.freecad.org/Topological_data_scripting) (shapes, faces, `distToShape`) · [Std Measure](https://wiki.freecad.org/Std_Measure) to cross-check by hand.

## Check
- [ ] Model WC min/max = Day 2 WC ± 0.001 mm for S1 and S2 (S3 radial: check with a section and Std Measure)

**Next:** [Day 5](day5-decide-publish.md)
