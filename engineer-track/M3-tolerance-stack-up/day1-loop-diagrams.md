# M3 · Day 1 — Loop diagrams and input CSVs

**Time:** ~2–3 h · **Output:** `stacks/S1.csv`, `S2.csv`, `S3.csv` (+ `S3-bonus.csv`), and a loop diagram PNG for each.
**Study (30 min):** [Tolerance analysis (Wikipedia)](https://en.wikipedia.org/wiki/Tolerance_analysis) for the WC vs statistical idea · [GD&T, material condition](https://en.wikipedia.org/wiki/Geometric_dimensioning_and_tolerancing) for the MMC bonus in S3. The CSV format is documented in the header of [stacks/S1.csv](stacks/S1.csv).

## Method (same for every stack)
1. Name the **gap** and its requirement (e.g. S1: the wedge seats before the stem bottoms, so gap ≥ 0 → LSL = 0).
2. On the M2 section view, start at one side of the gap and walk part-to-part through **mating** surfaces only, back to the other side. Each step is one dimension.
3. Sign: + if the step goes in your chosen positive direction, − if against.
4. Use the dimension **as toleranced on your M2 detail drawings**. If a needed dimension isn't on a drawing, the drawing is incomplete: add it in M2.
5. Unequal limits (e.g. +0.05/−0): enter them as given. `stackup.py` converts them to mean ± equal bilateral.
6. Process: `normal` with `cpk` (1.0 = ±3σ, 1.33 = good machining) or `uniform` (unknown process / bought-in part).

> **Creo/Inventor map:** this is the same loop you would pick in Creo EZtolerance or the Inventor Tolerance Analysis add-in. Here you write it down yourself, so you see every assumption.

## The three stacks
| Stack | Path (suggested start) | GD&T to convert |
|---|---|---|
| S1 wedge seating | body seat centre → bonnet face → gasket → stem collar/stop → stem head → wedge T-slot → wedge seat line | wedge T-slot position (from M2 Day 6) → ± half the position tolerance |
| S2 gland travel | stuffing-box bottom → packing rings (n × ring height) → gland spigot → gland flange underside → bonnet top | none (all ± sizes) |
| S3 stem radial clearance | bonnet bore Ø/2 − stem Ø/2 − bore position/2 − bonnet location on body (register float) − stem runout | **position at MMC:** S3 = bonus not used; S3-bonus = full bonus added as if independent (pessimistic). Day 5 shows the right way (virtual condition). |

S3 is radial, so enter radii (half the diameter values and half the diameter tolerances).

---

## Procedure

### Required information
Every value below is a **PLACEHOLDER** already in the CSVs so the scripts run. Replace each with the limit on your own M2 drawing or supplier datasheet. Never paste values from paid standards (ISO 286 fit tables, ASME B4.1, API 600 tables) into the repo; if you must use licensed values, keep them in a `*.local.csv` copy (git-ignored).

| Stack | Quantity | Value in repo | Units | Where it comes from |
|---|---|---|---|---|
| S1 | Requirement | gap ≥ 0 (LSL 0) | mm | function: wedge seats before stem bottoms |
| S1 | body_seat_to_bonnet_face | 120.00 ±0.10, normal Cpk 1.0 | mm | M2 body drawing (`ch_h` = 120); tol PLACEHOLDER |
| S1 | bonnet_face_to_stem_nut_seat | 45.00 ±0.05, normal Cpk 1.0 | mm | M2 bonnet drawing; PLACEHOLDER |
| S1 | stem_thread_to_collar | 60.00 ±0.08, normal Cpk 1.33 | mm | M2 stem drawing; PLACEHOLDER |
| S1 | wedge_tslot_to_seat_face | 14.50 +0.05/−0, uniform | mm | M2 wedge drawing (T-slot position); PLACEHOLDER |
| S2 | Requirement | travel left ≥ 3.0 (LSL 3.0) | mm | packing supplier's re-tightening allowance; PLACEHOLDER |
| S2 | packing_ring_1/2/3_h | 3 × 8.00 ±0.25, uniform | mm | packing supplier installed height (bought-in → uniform); PLACEHOLDER |
| S2 | gland_spigot_l | 20.00 ±0.10, normal Cpk 1.0 | mm | M2 `gland_l` = 20; tol PLACEHOLDER |
| S2 | stuffing_box_depth | 40.00 +0.20/−0, normal Cpk 1.33 | mm | M2 `sb_depth` = 40; tol PLACEHOLDER |
| S3 | Requirement | radial clearance > 0 (LSL 0) | mm | function: stem must not bind or gall |
| S3 | bonnet guide bore | Ø20.14 +0.05/0 → radius 10.070 +0.025/0 | mm | M2 bonnet drawing; PLACEHOLDER |
| S3 | stem | Ø20.00 0/−0.04 → radius 10.000 +0/−0.020, Cpk 1.33 | mm | M2 `stem_d` = 20; tol PLACEHOLDER |
| S3 | bore position | Ø0.06 Ⓜ \| A \| B → ±0.030 radial (S3-bonus: Ø0.11 → ±0.055) | mm | M2 bonnet GD&T; PLACEHOLDER |
| S3 | register float | max diametral clearance 0.04 → ±0.020, uniform | mm | bonnet spigot in body recess; PLACEHOLDER |
| S3 | stem runout | 0.02 FIM → ±0.010 | mm | M2 stem GD&T; PLACEHOLDER |

### Before you start
- Open your M2 assembly `gate-valve.FCStd` ([File → Open](https://wiki.freecad.org/Std_Open)) and the M2 detail drawing PDFs.
- Edit → Preferences → General → **Units**: Unit system **Metric small parts & CNC**, Number of decimals **4** ([Preferences](https://wiki.freecad.org/Preferences_Editor)). With the default "Standard" system small values show in µm, which is confusing next to drawing values in mm.
- Open View → Panels → **Report view** and **Python console**. Errors and script output appear there.

### Steps
1. **Write the gap and its limit.** In a text editor, open `stacks/S1.csv`. Read the header comments.
   *You should see:* columns `name,sign,nominal,tol_plus,tol_minus,distribution,cpk,shift` (S2/S3 also have `source`).
2. **Make a section to trace the loop on.** Switch to the TechDraw workbench. TechDraw → Page → **New Page** ([PageDefault](https://wiki.freecad.org/TechDraw_PageDefault)). Select the valve body, bonnet, stem, wedge, gland in the tree, then TechDraw → TechDraw Views → **New View** ([View](https://wiki.freecad.org/TechDraw_View)), direction Front.
   *You should see:* a `View` object under the page in the tree and the outline on the sheet.
3. **Cut it.** Select the view on the page, then TechDraw → TechDraw Views → **Section View** ([SectionView](https://wiki.freecad.org/TechDraw_SectionView)). Section plane through the stem axis, looking from the front (Identifier `A`).
   *You should see:* section A–A with hatched solids. The stem axis, the seat line, the bonnet face and the stuffing box are all visible.
4. **Mark each loop step.** For every CSV row, add an arrow with TechDraw → Add Lines → **Leader Line** ([LeaderLine](https://wiki.freecad.org/TechDraw_LeaderLine)) from one mating face to the next. Label it with the CSV `name` and its sign using TechDraw → Annotations → **Rich Text Annotation** ([RichTextAnnotation](https://wiki.freecad.org/TechDraw_RichTextAnnotation)). Optional: add the real dimension with [Length Dimension](https://wiki.freecad.org/TechDraw_LengthDimension) to cross-check the nominal.
   *You should see:* a closed chain of arrows from one side of the gap to the other. If the chain jumps across a part without touching a mating face, a dimension is missing.
5. **Export the diagram.** TechDraw → Page → **Export Page as SVG** ([ExportPageSVG](https://wiki.freecad.org/TechDraw_ExportPageSVG)), then export the SVG to PNG in [Inkscape](https://inkscape.org/) (File → Export). Or use File → [Export PDF](https://wiki.freecad.org/Std_PrintPdf) and screenshot the area. Save as `stacks/S1-loop-section.png`.
6. **Quick schematic (always do this too).** Run the loop plotter. In the FreeCAD Python console:
   ```python
   M3_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M3-tolerance-stack-up"
   exec(open(M3_DIR + r"\tools\make_loop_diagram.py").read())
   ```
   It draws one arrow per CSV row (start = end of the previous arrow, length = sign × nominal) and the gap in red, using [matplotlib annotate](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.annotate.html).
   *You should see* in the Report view: `Wrote ...stacks/S1-loop.png | nominal gap 0.5`, then `4.0` for S2, `0.07` for S3 and S3-bonus. Open the PNG: the last arrow of S1 ends 0.5 mm right of the start line. A hand sketch on paper, photographed, is also fine.
7. **Fill your own values.** Edit each row with your drawing limits. Keep `tol_plus` and `tol_minus` positive. Set `distribution` and `cpk` per the Method above.
8. **Check the nominal gap.** In the Python console:
   ```python
   import sys; sys.path.insert(0, M3_DIR)
   from stackup import Stack
   print(Stack.from_csv(M3_DIR + r"\stacks\S1.csv", lsl=0.0).report())
   ```
   From a terminal in the M3 folder, `python3 stackup.py stacks/S1.csv 0` does the same if your system Python has numpy.
   *You should see:* `Stack S1  (nominal gap 0.5000, mean 0.4750)`. The nominal gap must equal the gap you measure on the nominal model (Tools → [Measure](https://wiki.freecad.org/Std_Measure)).

### Checkpoints (verified in FreeCAD 1.1.4 with the repo placeholders)
| Stack | Nominal gap | Mean gap (after unequal-limit conversion) |
|---|---|---|
| S1 | 0.5000 mm | 0.4750 mm |
| S2 | 4.0000 mm | 3.9000 mm |
| S3 / S3-bonus | 0.0700 mm | 0.0925 mm |

Not verified: the TechDraw section of your own `gate-valve.FCStd` (it is your M2 model). Menu paths in steps 2–5 are from the FreeCAD wiki pages linked.

### Common errors and fixes
- **`numpy` not found** when running `python3 stackup.py` with the system Python. Use the FreeCAD Python console or `freecadcmd`; numpy and matplotlib are bundled with FreeCAD 1.1.4.
- **Small values show in µm** (e.g. `10 µm`). Preferences → General → Units → *Metric small parts & CNC*, decimals 4.
- **Nominal gap is wrong sign.** One row has the wrong sign. Walk the loop again in one direction only.
- **Mean ≠ nominal** is not an error: unequal limits (S1 wedge +0.05/−0, S2 box +0.20/−0, S3 bore +0.025/0) move the mean.

### Outputs
- `stacks/S1.csv`, `stacks/S2.csv`, `stacks/S3.csv`, `stacks/S3-bonus.csv`
- `stacks/S1-loop.png` … `S3-bonus-loop.png` (schematic, from `tools/make_loop_diagram.py`)
- `stacks/S1-loop-section.png` … (your TechDraw section with arrows; optional but best for the portfolio)

**Next:** [Day 2](day2-hand-calc.md)
