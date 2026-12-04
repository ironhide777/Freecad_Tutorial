# M1 · Part E — Project: weld-neck flange family (days 10–14)

**Output:** `project/flange-family.FCStd`, 3 STEP variants, a GIF of the switch, and a write-up. **M2 reuses this flange profile and bolt pattern for the valve end flanges.**
Standards note: fill `flange-table.csv` from **your licensed ASME B16.5** copy. Never commit real values to this public repo: keep them in a local `flange-table.local.csv` (add it to `.gitignore`) and point `CSV_PATH` at it.

## Day 10 — Table → Configuration table
1. Fill at least 6 rows (e.g. NPS 1, 2, 3, 4 × Class 150/300) in your local CSV. `Config` = a name like `NPS2_CL150`.
2. In FreeCAD (new document):
   ```python
   CSV_PATH = r"<repo>/engineer-track/M1-setup-and-parametric-modelling/flange-table.local.csv"
   exec(open(r"<repo>/engineer-track/M1-setup-and-parametric-modelling/tools/make_flange_table.py").read())
   ```
   [tools/make_flange_table.py](tools/make_flange_table.py) (tested in 1.1.4) builds sheet `FlangeTable`: headings in row 1, row 2 aliased with the heading names, variants from row 3.
3. Create Body `Flange`. Right-click **FlangeTable A2 → Configuration Table**, as in Part D ([tutorial](https://wiki.freecad.org/Configuration_Tables)).
4. Values are unitless mm. In length fields that's fine; in mixed formulas multiply by `1 mm`.

## Days 11–12 — Model (feature order)
| # | Feature | Driven by |
|---|---|---|
| 1 | **Profile sketch** on XZ: half-section of flange + hub + raised face, closed on the Z axis. Construction lines for bore and RF. | O, C, X, A, Y, B, R, RF_Height |
| 2 | **Revolution** 360° about Z | — |
| 3 | **Bolt hole sketch** on XY datum (offset to the flange back face by expression): one circle Ø`BoltHoleDia_mm` at radius `W_BoltCircle_mm/2`, at angle `=180 deg / FlangeTable.BoltCount` (straddles the centreline) | W, BoltHoleDia, BoltCount |
| 4 | **Pocket** through all → **Polar Pattern**, occurrences `=FlangeTable.BoltCount` | BoltCount |
| 5 | Chamfer/fillet the hub weld bevel last | design choice |

*Name the profile sketch `FlangeProfile` and the hole sketch `BoltHole`: M2 Day 1 carbon-copies them.*
Check that **C** includes or excludes the RF height the way your edition of B16.5 defines it. It changed between editions, and the drawing must say which.

## Day 13 — Test, publish files
- Script the switch test (as Part D step 6): every Config → recompute → print volume, no errors.
- 3 variants as Links → STEP: select → File → Export (`.step`) ([Export](https://wiki.freecad.org/Std_Export)).
- GIF: loop the Configuration + `Gui.ActiveDocument.ActiveView.saveImage(...)` per variant (same as M2 Day 3), then join the frames with ImageMagick or ScreenToGif.

## Day 14 — Write-up
README results: GIF, a table of the variants (names only, no standard dims), and the *Creo Family Table → FreeCAD Configuration table* comparison. Add LinkedIn post + LEARNING-LOG entries. Tick the acceptance criteria in the M1 README.

## What M2 takes from M1
| M2 item | From |
|---|---|
| Params spreadsheet + aliases (`make_params.py`) | Part B/D |
| Flange profile + bolt holes (half-pitch start, polar) | Part E sketches `FlangeProfile`, `BoltHole` |
| Skeleton LCS + SubShapeBinder | Part C, exercise C3 |
| Mirrored outlet flange, fillets last, datum-attached sketches | Part C TNP rules |

**Next milestone:** [M2](../M2-assembly-techdraw-gdt/README.md)
