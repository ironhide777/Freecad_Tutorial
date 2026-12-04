# M3 · Day 1 — Loop diagrams and input CSVs

**Time:** ~2–3 h · **Output:** `stacks/S1.csv`, `S2.csv` and `S3.csv`, plus a loop diagram PNG for each.
**Study (30 min):** [Tolerance analysis (Wikipedia)](https://en.wikipedia.org/wiki/Tolerance_analysis) for the WC vs statistical idea. The CSV format is documented in the header of [stacks/S1.csv](stacks/S1.csv).

## Method (same for every stack)
1. Name the **gap** and its requirement (e.g. S1: wedge seats before the stem bottoms, so gap ≥ 0 → LSL = 0).
2. On the M2 section view, start at one side of the gap and walk part-to-part through **mating** surfaces only, back to the other side. Each step is one dimension.
3. Sign: + if the step goes in your chosen positive direction, − if against.
4. Use the dimension **as toleranced on your M2 detail drawings**. If a needed dimension isn't on a drawing, the drawing is incomplete: add it in M2.
5. Unequal limits (e.g. +0.05/−0): enter them as given. `stackup.py` converts them to mean ± equal bilateral.
6. Process: `normal` with `cpk` (1.0 = ±3σ, 1.33 = good machining) or `uniform` (unknown process / bought-in part).

## The three stacks
| Stack | Path (suggested start) | GD&T to convert |
|---|---|---|
| S1 wedge seating | body seat centre → bonnet face → gasket → stem collar/stop → stem head → wedge T-slot → wedge seat line | wedge T-slot position (from Day 6) → ± half the position tolerance |
| S2 gland travel | stuffing-box bottom → packing rings (n × ring height) → gland spigot → gland flange underside → bonnet top | none (all ± sizes) |
| S3 stem radial clearance | bonnet bore Ø/2 − stem Ø/2 − bore position/2 − bonnet location on body (stud clearance) | **position at MMC:** add the bonus = (actual size − MMC size). Run it once without the bonus and once with the bonus at its worst value. |

S3 is radial, so enter radii (half the diameter tolerances). For the MMC bonus concept see the [GD&T article, material condition section](https://en.wikipedia.org/wiki/Geometric_dimensioning_and_tolerancing).

## Loop diagram
Export the GA section ([Export SVG](https://wiki.freecad.org/TechDraw_ExportPageSVG)) and draw the arrows in Inkscape (free), or add arrows directly in TechDraw with [Leader lines](https://wiki.freecad.org/TechDraw_LeaderLine). Label each arrow with its CSV `name`. Save as `stacks/S1-loop.png`, etc.

## Check
- [ ] `python3 stackup.py stacks/S1.csv 0` runs, and the nominal gap matches what you measure in the model (Std Measure).

**Next:** [Day 2](day2-hand-calc.md)
