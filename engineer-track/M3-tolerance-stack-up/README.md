# M3 — Tolerance Stack-up (Week 4)

**Project:** stack-up analysis of the M2 gate valve, using worst case, RSS and Monte Carlo, with the results checked against the FreeCAD model.
**Skill shown:** turning a GD&T drawing into a quantified fit/function decision, the work a design reviewer signs off on.
**Tools (all free):** FreeCAD 1.1.4 (Spreadsheet, Python console), Python 3 with `numpy` (bundled with FreeCAD), and `matplotlib` for plots (check with `import matplotlib` in the FreeCAD Python console; if it is missing, run the scripts in a normal Python install).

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

## The three stacks (from the M2 valve)

| # | Stack | Requirement (function) | Why it matters |
|---|-------|------------------------|----------------|
| S1 | Wedge-to-seat closing position: stem thread engagement + wedge T-slot + body seat location | Wedge seats before the stem bottoms out (gap ≥ 0) | Leak-tight shut-off |
| S2 | Gland follower travel: stuffing box depth − packing stack height − follower length | Follower has compression travel left (≥ X mm) | Packing can be re-tightened in service |
| S3 | Stem in bonnet bore + bonnet location on body (position tolerance at MMC) | Stem radial clearance > 0 at worst case | Stem doesn't bind or gall |

S3 brings in GD&T: convert the position tolerance to an equivalent ± radial value, and include the **bonus tolerance** at MMC. Compare the results with and without the bonus.

---

## Day plan (≈ 5 sessions)

### Day 1 — Theory refresh + loop diagrams
Full step-by-step guide: [day1-loop-diagrams.md](day1-loop-diagrams.md)
- 1D vector loop: pick the gap, choose a positive direction, list each dimension with sign (+/−), nominal and ± tolerance. Convert unequal limits to mean ± equal bilateral first.
- Draw the loop over a TechDraw section view of the GA (screenshot + arrows). Save it as `stacks/S1-loop.png`, etc.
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
- 100k–1M samples with numpy (vectorised, no loops).
- Plots: a histogram with the LSL/USL lines, and a contribution bar chart (σᵢ²/σ²_total for RSS, or correlation²) per input.
- Run it from the FreeCAD Python console *and* from the command line (`freecadcmd` / plain Python), the first step toward M7 automation.

### Day 4 — Close the loop with the CAD model
Full step-by-step guide: [day4-model-check.md](day4-model-check.md)
- Make the M2 driving dimensions spreadsheet-aliased (already planned in M2's `valve-params`).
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
  README.md               plan + results
  stackup.py              WC / RSS / MRSS / Monte Carlo engine
  run_stacks.py           runs all stacks, writes results + plots
  model_check.py          drives the FCStd to extremes and measures
  stacks/S1.csv S2.csv S3.csv
  stacks/S1-loop.png ...  loop diagrams
  results/summary.csv
  results/*.png           histograms + contribution charts
  stackup-handcalc.FCStd  spreadsheet version
```

## Hand-off
- **M4 (FEA):** the worst-case stem clearance from S3 sets the contact/gap condition you'll check.
- **M8 (custom workbench):** `stackup.py` becomes the core of the *Tolerance Stack-up workbench*. Keep its API clean now: `Stack.from_csv()`, `.worst_case()`, `.rss()`, `.monte_carlo(n)`.

## References (free)
- Shape distance in Python: https://wiki.freecad.org/Topological_data_scripting
- Spreadsheet workbench: https://wiki.freecad.org/Spreadsheet_Workbench
- numpy random sampling: https://numpy.org/doc/stable/reference/random/generator.html
