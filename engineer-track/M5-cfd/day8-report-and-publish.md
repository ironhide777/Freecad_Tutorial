# M5 · Day 8 — Post-processing, report and publish

**Time:** ~3 h · **Output:** contour images from ParaView, charts from the CSVs, a one-page report per project (pipe verification, valve Cv, cold plate), and a GitHub/LinkedIn post.
**Study:** [ParaView download](https://www.paraview.org/download/) · [ParaView user guide](https://docs.paraview.org/en/latest/) · [OpenFOAM + ParaView (CFD Direct)](https://doc.cfd.direct/openfoam/user-guide-v12/paraview) · [Matplotlib](https://matplotlib.org/stable/) · [Std ViewScreenShot](https://wiki.freecad.org/Std_ViewScreenShot) · [GitHub Markdown basics](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

## The idea in one paragraph
A reviewer believes a CFD result because of its checks, not its colours. So the report leads with verification (hand calc, calibration run, mass balance, the history of the number you report), then gives the one number that matters, then a decision. Contour plots are there to show the flow makes physical sense (jet under the wedge, recirculation behind it), not to prove anything. The same rule as M4 Day 8, applied to fluids.

---

## Procedure

### 1. Required information

| Item | Where it comes from |
|---|---|
| Pipe checks: dp/dx, f, u_c/U, Le/D, y+, GCI | `results/pipe-laminar.csv`, `pipe-turbulent.csv`, `pipe-yplus.csv`, `pipe-convergence.csv` (Days 2–4) |
| Valve: cells, iterations, Δp, K, Kv, Cv | `results/valve-cv.csv` (Day 6) |
| Valve: is the number settled? | `results/valve-open50-dp-history.csv`, `valve-open100-dp-history.csv` (Day 6 step 10) |
| Valve geometry and design finding | `results/valve-fluid.csv` and Day 5 (stroke 55 → ≥ 58 mm) |
| Cold plate | `results/coldplate.csv` and the Day 7 checkpoints |
| Assumptions and placeholders | `pipe-params.csv`, `valve-cfd-params.csv`, `cold-plate-params.csv`, M2 `valve-params.csv` (say which values are PLACEHOLDER) |
| Typical values you compare with | textbooks/handbooks you cite by name (e.g. gate valve K ≈ 0.15 full open, ≈ 2.1 half closed). Quote, don't copy tables. |

### 2. Before you start
- Solved cases on disk: CfdOF's case folder (set in `CfdOF → Open preferences`, *Default output directory*) or `cases/valve-*` from the scripts. They are git-ignored, so re-run Day 6 if you cloned fresh.
- ParaView installed (CfdOF's dependency installer offers it; Day 1).
- In ParaView: `Edit → Settings → Color Palette` → *White Background*, so images print well.

### 3. Steps

**A. Open the results in ParaView**

1. **From CfdOF:** double-click the solver object → **ParaView** button (it opens the `pv.foam` file CfdOF writes in the case folder).
   **From a script case:** in the case folder create an empty file named `case.foam` (Windows: right-click → New → Text Document, rename it; Linux: `touch case.foam`, or run `paraFoam`). Then `File → Open` → `case.foam`.
2. In the *Properties* panel: *Mesh Regions* tick `internalMesh` and `symmetry` (shown as `patch/symmetry` in newer readers); *Cell Arrays* p, U, k, nut. If the case was run in parallel and not reconstructed, set *Case Type* `Decomposed Case`. Click **Apply**. Use the time toolbar → **Last Frame**.
   - *You should see:* the half pipe with the cavity tower in the middle. Iteration 1500 for the valves (1800 if you kept the Day 6 continuation).

**B. Images that tell the story**

3. **Velocity on the symmetry plane.** Select the reader → *Mesh Regions* only `symmetry` → colour by `U` *Magnitude*, range 0–5 m/s (`Rescale to Custom Range`).
   - *You should see:* at 50 % travel a jet up to ~4 m/s under the wedge (max 4.04 m/s in the answer key; 2.37 m/s at full open), hugging the bottom of the pipe for 3–5 D downstream, and a slow zone above it. At 100 % open the flow barely notices the cavity.
4. **Whole valve.** `Filters → Alphabetical → Reflect` (*Plane* `Y Min`) turns the half model into a full one for the picture.
5. **Streamlines.** `Filters → Alphabetical → Stream Tracer` on the internal mesh, *Seed Type* `Line`, from (−0.3, 0, −0.02) to (−0.3, 0, 0.02). Shows the swirl in the cavity at 50 %.
6. **Pressure along the pipe.** `Filters → Alphabetical → Plot Over Line` from (−0.4, 0.001, 0) to (0.5, 0.001, 0). Plot `p` × ρ. The tap Δp is the drop from x = −0.2 to x = 0.4.
   - *You should see:* a straight friction slope upstream, a step at the valve, recovery over a few D after it, then the same slope again. This is why the downstream tap sits 6D away.
7. **Check a number in ParaView.** `Filters → Alphabetical → Slice` (*Normal* 1, 0, 0; *Origin* −0.2, 0, 0) → `Filters → Alphabetical → Integrate Variables` → p ÷ Area. Repeat at x = 0.4. The difference × 998.2 should equal `dp_taps_Pa` in `valve-cv.csv` (633.0 Pa at 100 %, 5670.8 Pa at 50 %) to within a few Pa (ParaView averages on the cut through cells; the script averages on cell faces).
8. **Save the image:** `File → Save Screenshot…` → PNG, 1600 × 800, into `results/` (names in Outputs).
   FreeCAD 3D views (geometry, mesh): `Tools → Save image…` ([Std ViewScreenShot](https://wiki.freecad.org/Std_ViewScreenShot)).

**C. Charts from the CSVs (matplotlib, no ParaView needed)**

9. FreeCAD ships matplotlib, so run the chart script in the FreeCAD [Python console](https://wiki.freecad.org/Python_console):
   ```python
   M5_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M5-cfd"
   exec(open(M5_DIR + r"\tools\plot_m5_results.py").read())
   ```
   or from a terminal with any Python that has matplotlib: `python tools/plot_m5_results.py`.
   - *You should see:* `wrote results/valve-cv.png`, `valve-convergence.png`, `pipe-convergence.png`, and (if `cases/valve-*` exist) `valve-velocity.png` plus `results/valve-residuals.csv`. About 3 s.
   - `valve-cv.png`: K next to the typical values (0.098 vs 0.15; 2.64 vs 2.1) and Cv/Kv bars (370/320 and 71/62).
   - `valve-convergence.png`: left, the p residual for the three runs (pipe falls to 1e-7, open100 flattens at 9e-6, open50 stalls at ~2e-3); right, K ÷ mean over iterations 1500–1800 (open50 ±0.29 %, open100 flat). This one picture answers "is it converged?".
   - `pipe-convergence.png`: dp/dx vs cells with the Hagen–Poiseuille line (−1.63 / −0.23 / +0.15 %).
   - `valve-velocity.png`: |U| on the symmetry plane at 100 % and 50 %, drawn straight from the OpenFOAM files (a ParaView-free fallback for the report).

**D. Write the one-page reports**

10. One page per project, same headings every time (copy the template below into `results/<project>-report.md`). The worked valve example is `results/valve-cfd-report.md`.
11. Fill the **Verification** table first. If a check fails, stop and fix the model; don't write the Results section around it.
12. Put the **placeholder** warning in the Model section in plain words.

**E. Publish**

13. **Commit** (in your fork): the `.FCStd` set-ups, `geometry/`, `*-params.csv`, `tools/`, `results/*.csv`, `results/*.png`, `results/*-report.md`. **Not** `cases/` (git-ignored, hundreds of MB once solved); check `git status` shows no `processor*` or `polyMesh` folders.
    ```bash
    git add engineer-track/M5-cfd
    git status        # no cases/, processor*/, postProcessing/
    git commit -m "M5: CFD verification pipes, valve Cv, cold plate"
    git push
    ```
14. **README:** tick the exit criteria in `engineer-track/M5-cfd/README.md`. Add images to it with `![Valve K and Cv](results/valve-cv.png)` ([GitHub Markdown](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)). Add a LEARNING-LOG entry and set M5 to Done in the engineer-track table.
15. **LinkedIn** (one image + three lines works best). Draft:
    > Free, open-source CFD on a gate valve I modelled in FreeCAD: fluid volume from the parametric CAD, OpenFOAM k-ω SST, pipe-friction calibration run (+3.6 % vs Haaland), and a pressure-drop history to prove the answer had settled. Result: K 0.098 / Cv 370 full open, Cv 71 at 50 % travel, and a design finding: the wedge never fully cleared the bore (stroke 55 → 58 mm). Repo: <your GitHub link>.
    Use `valve-velocity.png` or a ParaView screenshot of the jet under the wedge, plus `valve-cv.png`. Say "placeholder geometry" in the post; an honest limitation reads better than a polished claim.

### One-page CFD report template

```markdown
# CFD report — <component>, <question>
**Author / date / tools / files:** …

## 1. Purpose
The one question, e.g. "Cv of the valve at 100 % and 50 % travel".

## 2. Model
Geometry source and simplifications (say PLACEHOLDER) · symmetry · fluid properties ·
boundary conditions (inlet, outlet, walls, symmetry) · physics (steady/transient, turbulence model,
wall treatment) · mesh (mesher, sizes, cells, checkMesh) · one picture with the BC faces visible.

## 3. Verification
| Check | CFD | Reference | Error |
Hand calc or correlation · calibration run · mass/energy balance · mesh study (or "not done") ·
history of the reported quantity · y+ range.

## 4. Results
The number that matters (table) · one contour image · one chart · comparison with published
typical values, and the reason for any difference.

## 5. Decision
Pass/fail against your criterion, the design change, what you'd use in the line calc.

## 6. Limitations
Placeholders · physics left out · mesh · what a real test/standard would need.
```

### 4. Checkpoints (verified 2026-12-07)

| Check | Result |
|---|---|
| `tools/plot_m5_results.py` in FreeCAD 1.1.4's Python (matplotlib 3.10.8), headless and via `exec` with `M5_DIR` | 4 PNGs + `valve-residuals.csv` (340 rows) in ~3 s |
| Numbers on the charts | K 0.0977 / 2.64; Cv 370 / 71; Kv 320 / 62; open50 K spread ±0.29 % (mean 2.638); pipe −1.63 / −0.23 / +0.15 % |
| `python3 tools/foam_valve.py --post` (re-reads solved cases) | 2.6 s, `valve-cv.csv` identical to the Day 6 run |
| Report numbers each project must carry | pipe: dp/dx +0.15 %, GCI 0.18 %, turbulent f −6.8 % at y+ 38 · valve: calibration +3.6 %, K 0.098 / 2.64, Cv 370 / 71, stroke finding · cold plate: the Day 7 checkpoint table |

**Unverified:** the ParaView steps (A–B) were not run in the sandbox (no ParaView there); menu names are ParaView's standard `Filters → Alphabetical` entries, and the CfdOF **ParaView** button and `pv.foam` file are from the CfdOF 1.37.4 source. Matplotlib in the Windows FreeCAD 1.1.4 build is expected (CfdOF itself depends on it) but was only checked in the Linux build.

### 5. Common errors and fixes

| What you see | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'matplotlib'` (hit on the test machine's system Python) | The system Python has no matplotlib. | Run the script inside FreeCAD (console `exec`), or `pip install matplotlib`. |
| `NameError: __file__` when you `exec` a script in the FreeCAD console | `exec` has no file name. | Set `M5_DIR = r"..."` first (the scripts use it). |
| Charts missing `valve-velocity.png` | `cases/` not on disk (fresh clone). | Re-run Day 6, or skip it and use a ParaView image. |
| ParaView shows p about 1000× too small | simpleFoam's p is kinematic (p/ρ). | Multiply by ρ = 998.2 in a Calculator filter or in the label. |
| ParaView opens with only iteration 0 | Parallel run, not reconstructed. | `reconstructPar`, or *Case Type* `Decomposed Case`. |
| Saved FreeCAD view image is blank (hit on the headless test machine, not on a normal desktop) | Off-screen rendering without OpenGL. | Grab the window instead (screenshot). |
| Hundreds of MB in `git status` | Solved case folders. | They are git-ignored (`engineer-track/M5-cfd/cases/`, `processor*/`, `postProcessing/`); never `git add -f` them. |

### 6. Outputs
- Reports: `results/pipe-verification-report.md`, `results/valve-cfd-report.md` (answer key provided), `results/coldplate-report.md`
- Charts: `results/valve-cv.png`, `results/valve-convergence.png`, `results/pipe-convergence.png`, `results/valve-velocity.png` (from `tools/plot_m5_results.py`), `results/valve-residuals.csv`
- ParaView images (yours): `results/valve-open50-velocity.png`, `results/valve-open50-streamlines.png`, `results/valve-pressure-line.png`, plus the Day 7 cold-plate temperature image
- README exit criteria ticked; LEARNING-LOG entry

**Hand-off:** valve stroke finding → M2 drawing revision · `foam_valve.py` → M7 (Cv vs opening sweep) · cold-plate film coefficient → replaces M4's assumed h.
