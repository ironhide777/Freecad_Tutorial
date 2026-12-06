# M3 · Day 5 — Decide, close the loop, publish

**Time:** ~2–3 h · **Output:** a results table and decisions in the M3 README, revised tolerances on the M2 drawings, before/after plots, and a LinkedIn-ready summary.
**Study:** `results/S3-mmc-check.txt` (made by [tools/s3_mmc_check.py](tools/s3_mmc_check.py)) · [GD&T, material condition](https://en.wikipedia.org/wiki/Geometric_dimensioning_and_tolerancing)

Rules of thumb to argue with:
- Tighten the **largest contributor** first (contribution chart). Loosen dims that contribute < 5 %, since they cost money for nothing.
- A **nominal** change is free; a tighter tolerance costs machining time. Try a nominal shift first when the spread is fine but the mean sits too close to the limit.
- Safety- or pressure-related (S1 shut-off): design to WC, or show a statistical result with a stated Cpk and ppm target.
- S3 with the MMC bonus: show how much the bonus buys, which justifies the Ⓜ modifier on the drawing.

---

## Procedure

### Required information
| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Day 2–4 results | `results/summary.csv`, `stackup-handcalc.FCStd`, `results/model-check.txt` | – | earlier days |
| Requirement per stack | S1 gap ≥ 0 · S2 travel ≥ 3.0 · S3 clearance > 0 | mm | Day 1 (S2 is a PLACEHOLDER) |
| Acceptance rule | WC for pressure/safety functions (S1); statistical with stated Cpk + ppm target allowed for S2/S3 | – | your company / client practice; assumption here |
| ppm target | e.g. < 100 ppm (PLACEHOLDER) | ppm | your quality plan |
| Bore MMC / LMC, position tol | Ø20.14 / Ø20.19, Ø0.06 Ⓜ | mm | M2 bonnet drawing (PLACEHOLDER) |
| Cost of a change | qualitative: nominal change free; tighter machined tol = cost; bought-in part tol = supplier change | – | engineering judgement |

### Before you start
- Run Day 3 with the defaults so `results/` holds seed 1, n = 1,000,000 numbers.
- Open `results/summary.csv` (spreadsheet app or FreeCAD Spreadsheet → [Import Spreadsheet](https://wiki.freecad.org/Spreadsheet_Import)) and the four `*-contrib.png` charts.

### Steps
1. **Fill the decision table** from `results/summary.csv`.
   *You should see* (repo placeholders, verified):

   | Stack | Requirement | WC | RSS ± | MC σ / ppm / Z | Top contributor | Verdict |
   |---|---|---|---|---|---|---|
   | S1 | gap ≥ 0 | 0.2200 .. 0.7300 | 0.1397 | 0.0447 / 0 / 10.6 | body_seat_to_bonnet_face 55.6 % | **Pass on WC** (margin 0.22 mm) |
   | S2 | travel ≥ 3.0 | **2.9500** .. 4.8500 | 0.4555 | 0.2536 / 0 / 3.55 | 3 packing rings, 32.4 % each | **Fails WC by 0.05 mm**; statistically fine |
   | S3 | clearance > 0 | 0.0100 .. 0.1750 | 0.0407 | 0.0164 / 0 / 5.65 | register_float 49.7 %, bore_position 37.3 % | **Pass on WC** (thin: 0.01 mm) |
   | S3-bonus | clearance > 0 | **−0.0150** .. 0.2000 | 0.0615 | 0.0225 / 5 / 4.12 | bore_position 66.7 % | Wrong model of the bonus (see step 3) |

2. **S2 — pick the cheapest fix.** The rings drive 97 % of the variance but are bought-in (a supplier change). The box depth and spigot length are yours. The mean (3.90) is fine; only the WC corner fails. So shift a **nominal**: gland spigot 20.00 → **20.10** ±0.10. Copy `stacks/S2.csv` to `stacks/S2-rev1.csv`, edit `gland_spigot_l` nominal to `20.10`, add `("S2-rev1", 3.0, None)` to `STACKS` in `run_stacks.py`, and run it.
   *You should see:* `S2-rev1` WC **3.0500** .. 4.9500 (pass), MC mean 3.9999, σ 0.2536, 0 ppm, Z 3.94. Check the upper end still lets the gland flange start square on the packing (no USL was set; set one if your design needs it).
3. **S3 — model the MMC bonus correctly.** Run the MMC check:
   ```python
   M3_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M3-tolerance-stack-up"
   exec(open(M3_DIR + r"\tools\s3_mmc_check.py").read())
   ```
   or headless `freecadcmd tools/s3_mmc_check.py`.
   *You should see* (`results/S3-mmc-check.txt`):
   - Bore virtual condition VC = MMC − t = 20.14 − 0.06 = **20.08 mm**.
   - True worst-case clearance with MMC = VC/2 − stem max/2 − float − runout = **0.0100 mm**, the same as S3 without bonus.
   - Example: a bore measured at 20.17 gets 0.03 bonus → position zone Ø**0.09**; its inner boundary stays at VC/2 = 10.040.
   - Scrap: RFS (no bonus) **5535 ppm**, MMC **2912 ppm**. Min clearance of accepted parts 0.0300 mm (RFS) vs 0.0260 mm (MMC), never below 0.0100.

   **Decision:** keep Ⓜ on the bore position. It halves position scrap (saves ~2600 ppm of bonnets) and does not reduce the worst-case clearance, because the bonus only comes with a bigger bore. S3-bonus (bonus added as an independent ±) is too pessimistic: it gives −0.015 mm, a clearance that cannot happen. Use it only to show the trap.
4. **S3 — optional robustness change.** register_float is the top contributor. Tighten the bonnet register max diametral clearance 0.04 → 0.03 (float ±0.020 → ±0.015) in a copy `stacks/S3-rev1.csv`.
   *You should see:* WC 0.0150 .. 0.1700, σ 0.0145, Z 6.39; contributions now bore_position 47.7 %, register_float 35.8 %. Decide if 0.005 mm more WC margin is worth a tighter spigot/recess fit. (It may not be; say so.)
5. **S1 — decide.** S1 passes WC with 0.22 mm margin and Z 10.6. Do not tighten anything. Candidate to loosen: `wedge_tslot_to_seat_face` (10.4 %), only if the shop asks. S1 is a shut-off function, so the WC pass is the one you sign.
6. **Before/after plots.** With `S2-rev1` (and `S3-rev1` if used) in `STACKS`, run `run_stacks.py`. Put `results/S2-hist.png` and `results/S2-rev1-hist.png` side by side in the README.
7. **Close the loop in M2.** Change the gland drawing (spigot 20.10 ±0.10) and, if adopted, the bonnet register clearance. Re-export the PDFs ([Export PDF](https://wiki.freecad.org/Std_PrintPdf)). Update `gland_l` in M2 `valve-params.csv` so model, drawings and analysis agree. Then re-run Day 4 (`model_check.py`): S2 WC min should read 3.0500 mm.
8. **Publish.**
   - M3 README: method, assumptions (from Day 2), results table, plots, one paragraph per decision.
   - Short guide section: *How to do a stack-up with FreeCAD + Python*, linking the day files rather than repeating them.
   - Tick the exit criteria; LEARNING-LOG entry; status → Done in the engineer-track README.
   - LinkedIn post: problem → 3 methods → what changed → plot (S2 before/after is the clearest picture).

### Checkpoints (verified, FreeCAD 1.1.4, seed 1, n = 1,000,000)
| Case | WC min | WC max | MC σ | ppm | Z |
|---|---|---|---|---|---|
| S2 as drawn | 2.9500 | 4.8500 | 0.2536 | 0 | 3.55 |
| S2-rev1 (gland 20.10) | 3.0500 | 4.9500 | 0.2536 | 0 | 3.94 |
| S3 as drawn | 0.0100 | 0.1750 | 0.0164 | 0 | 5.65 |
| S3-rev1 (float ±0.015) | 0.0150 | 0.1700 | 0.0145 | 0 | 6.39 |
| S3 MMC check | VC 20.08, true WC 0.0100 | – | – | scrap RFS 5535 / MMC 2912 | – |

The rev1 numbers were run in the console with the attribute changed in memory (`s.dims[3].nominal = 20.10`, `s.dims[3].tol_plus = tol_minus = 0.015`); the `*-rev1.csv` files are yours to create. Not verified: the M2 drawing update and the S2 re-check on your real model.

### Common errors and fixes
- **The rev CSV gives the same numbers as before.** It was not added to `STACKS` in `run_stacks.py`, or the console still holds an old `N`/`SEED`.
- **ppm looks better than WC suggests** (S2: 0 ppm but WC fails). Not a bug: uniform rings have no tail. Quote WC and Z, and say which rule you sign to.
- **Summing the bonus as a ±** (S3-bonus) gives a negative WC that cannot happen. Use the virtual-condition check instead.
- **Drawing and CSV disagree** after a change. Change the CSV, the M2 `valve-params.csv` and the drawing in the same session, then re-run Days 2–4.

### Outputs
- `stacks/S2-rev1.csv` (and `S3-rev1.csv` if used), updated `results/summary.csv` and plots
- `results/S3-mmc-check.txt`
- M3 README results + decisions, M2 drawing PDFs re-exported, LEARNING-LOG entry

**Hand-off:** S3 clearance → M4 (FEA contact/gap) · `stackup.py` → M8 workbench core.
