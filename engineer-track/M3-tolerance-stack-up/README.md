# M3 — Tolerance Stack-up (Week 4)

**Project:** stack-up analysis of the M2 gate valve, using worst case, RSS and Monte Carlo, with the results checked against the FreeCAD model.
**Skill shown:** turning a GD&T drawing into a quantified fit/function decision, the work a design reviewer signs off on.
**Tools (all free):** FreeCAD 1.1.4 (Spreadsheet, TechDraw, Measure, Python console / `freecadcmd`). `numpy` and `matplotlib` are bundled with FreeCAD 1.1.4 (tested); your system Python may not have them, so run the scripts through FreeCAD.

> Inputs come from your M2 detail drawings. Do not copy tolerance tables from paid standards (ISO 286 fit tables, ASME B4.1, etc.) into the repo. Enter the limits you chose in `stacks/*.csv`.

---

## Exit criteria

- [ ] 3 stacks defined, each with a loop diagram (PNG) and an input CSV
- [ ] Each stack solved 3 ways: worst case, RSS, and Monte Carlo (≥ 100,000 samples)
- [ ] Contribution / sensitivity chart per stack (which tolerance drives the result)
- [ ] Hand calc in a FreeCAD Spreadsheet that matches the Python result to 3 decimals
- [ ] Model check: drive the M2 model to the worst-case extremes and measure the gap in FreeCAD; it matches the WC result
- [ ] Design decision per stack: pass/fail vs requirement, predicted % out of spec (ppm), and the tolerance you would change and why
- [ ] `stackup.py`: a reusable module (this becomes the engine of the M8 custom workbench)
- [ ] LEARNING-LOG.md entry

---

## Verified on FreeCAD 1.1.4 (headless, seed 1, n = 1,000,000)

All inputs are **PLACEHOLDERS** (see each CSV header). Hand-calc sheet = `stackup.py` to 3 decimals for every stack (`tools/make_handcalc.py` → `ALL MATCH`).

| Stack | LSL | Mean | WC min .. max | RSS ± | MRSS ± (min) | MC mean / σ | ppm out | Z | Top contributor |
|---|---|---|---|---|---|---|---|---|---|
| S1 wedge seating | 0 | 0.4750 | 0.2200 .. 0.7300 | 0.1397 | 0.2096 (0.2654) | 0.4749 / 0.0447 | 0 | 10.63 | body_seat_to_bonnet_face 55.6 % |
| S2 gland travel | 3.0 | 3.9000 | **2.9500** .. 4.8500 (fails WC) | 0.4555 | 0.6833 (3.2167) | 3.8999 / 0.2536 | 0 | 3.55 | each packing ring 32.4 % |
| S3 stem clearance (no bonus) | 0 | 0.0925 | 0.0100 .. 0.1750 | 0.0407 | 0.0610 (0.0315) | 0.0925 / 0.0164 | 0 | 5.65 | register_float 49.7 %, bore_position 37.3 % |
| S3-bonus (bonus as independent ±) | 0 | 0.0925 | **−0.0150** .. 0.2000 | 0.0615 | 0.0922 (0.0003) | 0.0925 / 0.0225 | 5 | 4.12 | bore_position 66.7 % |

| Check | Model / script | Expected | Result |
|---|---|---|---|
| S2 WC min / max on `m3-proxy.FCStd` (`model_check.py`, `distToShape`) | 2.9500 / 4.8500 mm | 2.9500 / 4.8500 mm | MATCH |
| S2 nominal on proxy | 4.0000 mm | 4.0000 mm | MATCH |
| S3 WC min on proxy (stem offset 0.06 in a Ø20.14 bore) | 0.0100 mm | 0.0100 mm | MATCH |
| S3 nominal on proxy | 0.0700 mm | 0.0700 mm | MATCH |
| GUI Tools → Measure, S2 WC min (two flat faces) / S3 WC min (two cylinders) | 2.9500 / 0.0100 mm | same | MATCH |
| S3 MMC (`tools/s3_mmc_check.py`): bore VC | 20.14 − 0.06 = 20.08 mm | – | true WC min 0.0100 mm |
| S3 MMC: bore at 20.17 | bonus 0.03 → zone Ø0.09 | – | inner boundary stays at VC/2 |
| S3 scrap, RFS vs MMC | 5535 vs 2912 ppm | – | min accepted clearance 0.0300 vs 0.0260 mm |

Notes: S2 has Z 3.55 but 0 ppm because the uniform rings give a bounded tail (MC min 3.0895); a normal curve would wrongly predict ~190 ppm. S3-bonus is the trap: the bonus only comes with a larger bore, so adding it as an independent ± invents a negative clearance. **Not verified:** S1 (and S2/S3) on the real M2 `gate-valve.FCStd`; this needs the M2 aliases `pack_ring_h`, `pack_n`, `guide_bore_d` (and S1 stem-stop / T-slot aliases) first. See [Day 4](day4-model-check.md).

---

## The three stacks (from the M2 valve)

| # | Stack | Requirement (function) | Why it matters |
|---|-------|------------------------|----------------|
| S1 | Wedge-to-seat closing position: stem thread engagement + wedge T-slot + body seat location | Wedge seats before the stem bottoms out (gap ≥ 0) | Leak-tight shut-off |
| S2 | Gland follower travel: stuffing box depth − packing stack height − follower length | Follower has compression travel left (≥ 3.0 mm, PLACEHOLDER) | Packing can be re-tightened in service |
| S3 | Stem in bonnet bore + bonnet location on body (position tolerance at MMC) | Stem radial clearance > 0 at worst case | Stem doesn't bind or gall |

S3 brings in GD&T: convert the position tolerance to an equivalent ± radial value, and include the **bonus tolerance** at MMC. Compare the results with and without the bonus.

---

## Day plan (≈ 5 sessions)

### Day 1 — Theory refresh + loop diagrams
Full step-by-step guide: [day1-loop-diagrams.md](day1-loop-diagrams.md)
- 1D vector loop: pick the gap, choose a positive direction, list each dimension with sign (+/−), nominal and ± tolerance. Convert unequal limits to mean ± equal bilateral first.
- Draw the loop over a TechDraw section view of the GA (leader lines + labels), and a quick schematic with `tools/make_loop_diagram.py` → `stacks/S1-loop.png`, etc.
- Fill `stacks/S1.csv`: `name, sign, nominal, tol_plus, tol_minus, distribution, cpk`.

### Day 2 — Worst case and RSS by hand (FreeCAD Spreadsheet)
Full step-by-step guide: [day2-hand-calc.md](day2-hand-calc.md)
- WC: gap_nom = Σ(sign·nominal); WC tolerance = Σ|tol|.
- RSS: √Σ tol², assuming each tolerance = ±3σ (centred, normal). Note that assumption in the README.
- Modified RSS: × 1.5 (Bender factor) as a pragmatic middle ground; explain when you'd use it.
- Build it as a Spreadsheet with aliases, so it is parametric and lives in the `.FCStd`.
- *Creo/Inventor map:* Creo has EZtolerance/CETOL and Inventor has the Tolerance Analysis add-in. Here you build the equivalent yourself, which is the point of the portfolio piece.

### Day 3 — Monte Carlo in Python
Full step-by-step guide: [day3-monte-carlo.md](day3-monte-carlo.md)
- `stackup.py`: read the CSV → sample each dimension (normal from Cpk, uniform, or a shifted mean) → compute the gap → stats (mean, σ, min/max, % < 0 → ppm).
- 100k–1M samples with numpy (vectorised, no loops). `N` and `SEED` are set before running `run_stacks.py`.
- Plots: a histogram with the LSL/USL lines, and a contribution bar chart (σᵢ²/σ²_total for RSS, or correlation²) per input.
- Run it from the FreeCAD Python console *and* from the command line (`freecadcmd` / plain Python), the first step toward M7 automation.

### Day 4 — Close the loop with the CAD model
Full step-by-step guide: [day4-model-check.md](day4-model-check.md)
- Practise on `m3-proxy.FCStd` (GUI Measure + `model_check.py`), then make the M2 driving dimensions spreadsheet-aliased (add `pack_ring_h`, `pack_n`, `guide_bore_d`).
- Script: set every dimension to its worst-case-min (then max) limit → `doc.recompute()` → measure the gap with `shape1.distToShape(shape2)[0]` → compare with the WC number.
- Anything that doesn't match means a dimension is missing from the loop. That is the real lesson; log it.

### Day 5 — Decide, document, publish
Full step-by-step guide: [day5-decide-publish.md](day5-decide-publish.md)
- For each stack, state pass/fail, the predicted ppm, and the cheapest fix (loosen what doesn't matter, tighten the top contributor).
- Re-run with the revised tolerance and show before/after.
- Update the M2 detail drawings if a tolerance changed (keep the drawings and the analysis in sync), then re-export the PDFs.
- README: a results table, plots, and a one-page "how to do a stack-up in FreeCAD + Python" guide for the repo.

---

## Deliverables in this folder

```
M3-tolerance-stack-up/
  README.md                this plan + verified numbers
  day1..day5-*.md          step-by-step guides (Procedure section in each)
  stackup.py               WC / RSS / MRSS / Monte Carlo engine (Stack.from_csv, worst_case, rss, monte_carlo, report, plot)
  run_stacks.py            runs all stacks -> results/ (set N, SEED, PLOTS before exec)
  model_check.py           drives a Params model to WC limits, measures with distToShape, restores it
  stacks/S1.csv S2.csv S3.csv S3-bonus.csv   inputs (PLACEHOLDER limits)
  stacks/*-loop.png        schematic loop diagrams (tools/make_loop_diagram.py)
  results/summary.csv      one row per stack
  results/*-report.txt     console report per stack
  results/*-hist.png, *-contrib.png          histograms + contribution charts
  results/S3-mmc-check.txt MMC bonus / virtual condition check
  results/model-check.txt  model vs stackup.py
  results/day4-measure-*.png                 GUI Measure screenshots (proxy)
  stackup-handcalc.FCStd   Spreadsheet hand calc (S1, S2, S3, S3-bonus, Summary)
  m3-proxy.FCStd           small Params-driven bonnet/gland/stem model for Day 4
  tools/                   answer keys and test rigs (below)
```

| Tool | What it does | Day |
|---|---|---|
| [tools/make_loop_diagram.py](tools/make_loop_diagram.py) | draws `stacks/<stack>-loop.png` from a CSV | 1 |
| [tools/make_handcalc.py](tools/make_handcalc.py) | builds `stackup-handcalc.FCStd` and checks it against `stackup.py` | 2 |
| [run_stacks.py](run_stacks.py) | WC/RSS/MRSS/MC for all stacks, plots, `summary.csv` | 3 |
| [tools/make_proxy.py](tools/make_proxy.py) | builds `m3-proxy.FCStd` from M2 `valve-params.csv` + M3 aliases | 4 |
| [model_check.py](model_check.py) | model WC check (`DOC_PATH`, `CHECKS` overridable) | 4 |
| [tools/s3_mmc_check.py](tools/s3_mmc_check.py) | MMC bonus done right: virtual condition, scrap RFS vs MMC | 5 |

Every script runs in the FreeCAD Python console (`M3_DIR = r"..."; exec(open(M3_DIR + r"\run_stacks.py").read())`) or headless (`freecadcmd run_stacks.py` from this folder).

**Suggested M2 additions** (for the real-model check): add `pack_ring_h` (8 mm), `pack_n` (3) and `guide_bore_d` (20.14 mm) to `M2-assembly-techdraw-gdt/valve-params.csv` and drive the packing, gland position and guide bore from them.

## Hand-off
- **M4 (FEA):** the worst-case stem clearance from S3 sets the contact/gap condition you'll check.
- **M8 (custom workbench):** `stackup.py` becomes the core of the *Tolerance Stack-up workbench*. Keep its API clean now: `Stack.from_csv()`, `.worst_case()`, `.rss()`, `.monte_carlo(n)`.

## References (free)
- Shape distance in Python: [Topological data scripting](https://wiki.freecad.org/Topological_data_scripting)
- [Spreadsheet workbench](https://wiki.freecad.org/Spreadsheet_Workbench) · [Expressions](https://wiki.freecad.org/Expressions)
- [Std Measure](https://wiki.freecad.org/Std_Measure) · [TechDraw section view](https://wiki.freecad.org/TechDraw_SectionView)
- [Headless FreeCAD](https://wiki.freecad.org/Headless_FreeCAD)
- [numpy random sampling](https://numpy.org/doc/stable/reference/random/generator.html)
