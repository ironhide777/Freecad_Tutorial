# M3 · Day 3 — Monte Carlo with stackup.py

**Time:** ~2–3 h · **Output:** `run_stacks.py`, `results/summary.csv`, a histogram and contribution chart per stack.
**Study:** the docstring in [stackup.py](stackup.py) · [numpy random Generator](https://numpy.org/doc/stable/reference/random/generator.html) · [Process capability / Cpk](https://en.wikipedia.org/wiki/Process_capability_index)

## Tasks
1. **run_stacks.py** (write it yourself, ~20 lines): loop over S1–S3 with their LSL/USL → `Stack.from_csv` → `report()` to the console, `plot("results/Sx")`, and one row each into `results/summary.csv` (WC min/max, RSS ±, MC mean/σ, ppm).
2. **Convergence:** run n = 10k, 100k and 1M. ppm stabilises only when out-of-spec events are not rare; if ppm is 0 at 1M, report the **Z-score** = (mean − LSL)/σ instead.
3. **What-ifs** (this is where the insight comes from):
   - Set Cpk 1.0 → 1.33 on the top contributor. How much does ppm move?
   - Add a `shift` (mean shift, e.g. 0.3 × tol) on 2 dims. Does MC now sit outside RSS? Compare it with MRSS.
   - Switch a bought-in part to `uniform`.
4. **Run it 2 ways:** plain `python3 run_stacks.py`, and inside FreeCAD (`import sys; sys.path.append(r"<repo>/engineer-track/M3-tolerance-stack-up")`). Check `import matplotlib` in the FreeCAD console; if it is missing, plot outside FreeCAD. ([Headless FreeCAD](https://wiki.freecad.org/Headless_FreeCAD) is a preview of M7.)

## Check
- [ ] MC mean ≈ analytic mean; MC σ ≈ RSS tol / 3 when all inputs are Cpk 1 normal (sanity test of the code)

**Next:** [Day 4](day4-model-check.md)
