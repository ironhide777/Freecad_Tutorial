# M3 · Day 3 — Monte Carlo with stackup.py

**Time:** ~2–3 h · **Output:** `run_stacks.py`, `results/summary.csv`, a report, histogram and contribution chart per stack.
**Study:** the docstring in [stackup.py](stackup.py) · [numpy random Generator](https://numpy.org/doc/stable/reference/random/generator.html) · [Process capability / Cpk](https://en.wikipedia.org/wiki/Process_capability_index) · [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method) · [Z-score](https://en.wikipedia.org/wiki/Standard_score)

## How stackup.py samples
- `normal`: mean = mid-limit + `shift`, σ = tol / (3·Cpk).
- `uniform`: flat between mid-limit ± tol (bought-in parts, unknown process). A uniform input has **no tail**: it never goes past its limit.
- gap = Σ sign × sample, vectorised in numpy (no Python loops). ppm = 10⁶ × share of samples outside LSL/USL.
- Contribution = σᵢ² / Σσ² (variance share). This is what to tighten first.

---

## Procedure

### Required information
| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Stack CSVs | `stacks/S1.csv`, `S2.csv`, `S3.csv`, `S3-bonus.csv` | mm | Day 1 |
| LSL / USL per stack | S1 0 / – · S2 3.0 / – · S3 0 / – · S3-bonus 0 / – | mm | Day 1 requirement; set in the `STACKS` list in `run_stacks.py` |
| Sample count `N` | 1,000,000 (default) | – | your choice; ≥ 100,000 for the exit criteria |
| Random seed `SEED` | 1 (default) | – | any integer; same seed = same numbers every run |
| Cpk per normal row | 1.0 or 1.33 in the repo | – | PLACEHOLDER: supplier/shop capability data if you have it |

### Before you start
- FreeCAD 1.1.4 bundles **numpy** and **matplotlib**. Check in the Python console (View → Panels → Python console): `import numpy, matplotlib; print(numpy.__version__)`. No error = ready.
- Your system Python may not have numpy. Use the FreeCAD console, `freecadcmd`, or FreeCAD's bundled `python` (in the FreeCAD `bin` folder).
- Close `stackup-handcalc.FCStd` if it is open; nothing here needs a document.

### Steps
1. **Write your own `run_stacks.py` first** (~20 lines): loop over the stacks with their LSL/USL → `Stack.from_csv` → print `report()` → `plot("results/Sx")` → one row each into `results/summary.csv` (WC min/max, RSS ±, MC mean/σ, ppm). Then compare with the answer key [run_stacks.py](run_stacks.py).
2. **Run the answer key in the FreeCAD console:**
   ```python
   M3_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M3-tolerance-stack-up"
   exec(open(M3_DIR + r"\run_stacks.py").read())
   ```
   It takes ~30 s for 4 stacks at n = 1,000,000 (plots included).
   *You should see* in the console, per stack: `Worst case`, `RSS`, `MRSS (1.5)`, `Monte Carlo: mean …, sigma …, range …, out of spec … ppm (n=1000000, seed=1)` and the contribution list; last line `Wrote …\results\summary.csv`.
3. **Change the sample count or seed.** Set the variables before `exec`:
   ```python
   N = 100_000; SEED = 7; PLOTS = False
   exec(open(M3_DIR + r"\run_stacks.py").read())
   ```
   Headless from a terminal in the M3 folder:
   ```
   freecadcmd run_stacks.py
   freecadcmd -c "N=100000; SEED=7; PLOTS=False; exec(open('run_stacks.py').read())"
   ```
   *You should see (N = 100,000, SEED = 7):* S1 σ 0.0446, S2 mean 3.9007, S3-bonus **10 ppm**. The analytic WC/RSS lines do not change. Re-run with the defaults afterwards (`N = 1_000_000; SEED = 1; PLOTS = True`) so `results/` holds the published numbers.
4. **One stack only, from the console** (good for what-ifs):
   ```python
   import sys; sys.path.insert(0, M3_DIR)
   from stackup import Stack
   s = Stack.from_csv(M3_DIR + r"\stacks\S1.csv", name="S1", lsl=0.0)
   print(s.report(1_000_000, seed=1))
   s.plot(M3_DIR + r"\results\S1-test", 1_000_000)   # S1-test-hist.png, S1-test-contrib.png
   ```
5. **Convergence.** Run S3-bonus at n = 10k, 100k, 1M, with seeds 1 and 2:
   ```python
   s = Stack.from_csv(M3_DIR + r"\stacks\S3-bonus.csv", lsl=0.0)
   for n in (10_000, 100_000, 1_000_000):
       for seed in (1, 2):
           print(n, seed, s.monte_carlo(n, seed)["ppm_out"])
   ```
   *You should see:* 10k → 0 / 0 ppm, 100k → 0 / 20 ppm, 1M → 5 / 11 ppm. With only 5–20 failing samples the ppm is noise. σ is stable (0.0221–0.0226). When ppm is 0 or a handful of events, report the **Z-score** = (mean − LSL)/σ instead.
6. **What-ifs** (this is where the insight comes from). Change one attribute in the console, re-run `s.monte_carlo(1_000_000)`:
   - **Cpk on the top contributor:** `s.dims[0].cpk = 1.33` on S1 `body_seat_to_bonnet_face`. *You should see:* σ 0.0447 → 0.0389, Z 10.63 → 12.21.
   - **Mean shift** (tool wear, setup): S1 `s.dims[0].shift = -0.03` and `s.dims[2].shift = 0.024` (0.3 × tol, both in the direction that closes the gap). *You should see:* MC mean 0.4209, σ 0.0447, mean − 3σ = 0.2869. That is **below** the RSS minimum (0.3353) but above MRSS (0.2654). This is why MRSS exists.
   - **Uniform vs normal:** S2 rings `for d in s.dims[:3]: d.distribution = "normal"`. *You should see:* σ 0.2536 → 0.1503, Z 3.55 → 5.99. Treating bought-in rings as normal makes S2 look much better than you can prove.
   To keep a what-if, copy the CSV (e.g. `stacks/S1-cpk133.csv`), edit it, and add a line to `STACKS` in `run_stacks.py`.
7. **Look at the plots.** Open `results/S2-hist.png`: the histogram stops at 3.09 mm, short of the LSL line at 3.0, while the WC dotted line sits at 2.95. Open `results/S3-contrib.png`: `register_float` is the longest bar.

### Checkpoints (verified, FreeCAD 1.1.4 headless, seed 1, n = 1,000,000)
| Stack | MC mean | MC σ | MC min | ppm out | Z (LSL) | Top contributor |
|---|---|---|---|---|---|---|
| S1 | 0.4749 | 0.0447 | 0.2689 | 0 | 10.63 | body_seat_to_bonnet_face 55.6 % |
| S2 | 3.8999 | 0.2536 | 3.0895 | 0 | 3.55 | each packing ring 32.4 % |
| S3 | 0.0925 | 0.0164 | 0.0251 | 0 | 5.65 | register_float 49.7 % (bore_position 37.3 %) |
| S3-bonus | 0.0925 | 0.0225 | −0.0111 | 5 | 4.12 | bore_position 66.7 % |

Sanity tests that pass: MC mean = analytic mean (0.4749 vs 0.4750); for S1 (all normal) MC σ = √Σσᵢ² from the Day 2 sheet (0.0447).

**Why S2 has Z 3.55 but 0 ppm:** a normal curve at Z 3.55 would give ~190 ppm. The three rings are uniform, so the sum has short tails and never reaches 3.0 in a million samples (min 3.0895). The WC limit (2.95) can only happen if all five parts sit at their worst limit together. Say this in the README; don't quote the normal-curve ppm.

### Common errors and fixes
- **`ModuleNotFoundError: numpy`** with the system `python3`. Use the FreeCAD console, `freecadcmd`, or FreeCAD's bundled `python`.
- **Edits to `stackup.py` are ignored** in the same FreeCAD session. `run_stacks.py` calls `importlib.reload(stackup)`; in your own snippets do `import importlib, stackup; importlib.reload(stackup)`.
- **`matplotlib missing - skipping plots`**: only on a Python without matplotlib. Run inside FreeCAD 1.1.4 (bundled), or `pip install matplotlib`.
- **Different numbers from the table**: check `N` and `SEED` are back to 1,000,000 and 1. Variables set before an earlier `exec` stay in the console.

### Outputs
- `results/summary.csv` (one row per stack: WC, RSS, MRSS, MC mean/σ/min, ppm, Z, top contributor)
- `results/S1-report.txt`, `S2-…`, `S3-…`, `S3-bonus-report.txt`
- `results/S1-hist.png`, `results/S1-contrib.png` (and the same for S2, S3, S3-bonus)

**Next:** [Day 4](day4-model-check.md)
