# M4 · Day 8 — Report and publish

**Time:** ~2–3 h · **Output:** four short reports in `results/`, images, updated README, LinkedIn post.
**Study:** [Warp filter](https://wiki.freecad.org/FEM_PostFilterWarp) · [Clip region](https://wiki.freecad.org/FEM_PostFilterClipRegion) · [Cut function](https://wiki.freecad.org/FEM_PostFilterCutFunction) · [Post pipeline](https://wiki.freecad.org/FEM_PostPipelineFromResult)

## The idea in one paragraph
A reviewer trusts an analysis because of its checks, not its colours. Each report shows the hand-calc agreement and the mesh study first, then the one number that matters, then a decision.

---

## Procedure

### 1. Required information

| Item | Where it comes from |
|---|---|
| Verification numbers | `results/verification.csv` (Day 1), `results/convergence.csv` (Day 2) |
| Nozzle: far field, SCF, SCL results | Day 3 checkpoint table, `results/nozzle-linearization.csv` |
| SCARA: deflection, stress, modes 1–3 | `results/scara-link.csv` |
| Stem: Euler / Johnson / FEA, safety factors | `results/stem-buckling.csv` |
| Heatsink: T vs pin height, η, h band | `results/heatsink.csv` |
| Assumptions and placeholders | the four `*-params.csv` files (say which values are PLACEHOLDER) |
| Allowables | your licensed code, written as symbols (S, 1.5S…) only |

### 2. Before you start
- Re-solve any model you need an image of (solved files are git-ignored): `SOLVE = True` + the script, or `Solve → Run Solver` in your own file.
- Set the 3D view background to plain white (`Edit → Preferences → Display`), so images print well.

### 3. Steps

1. **Deformed-shape image.** Select the result → `Results → Post Pipeline From Result` → select the pipeline → `Results → Warp Filter`. Set the factor so the shape is visible (e.g. 500 for the SCARA link). Colour by von Mises. Keep the colour bar in the image.
   - *You should see:* the SCARA link bending down at the elbow, the red spot at the window-1 corner.
2. **Section through the hot spot.** Pipeline → `Results → Function Cut Filter` (plane through the nozzle axis, normal Y), or `Results → Region Clip Filter` to cut away half.
3. **Thermal image.** Heatsink pipeline coloured by Temperature, isometric view from below to show the patch.
4. **Mode shapes.** SCARA modal results 1–3, each with a Warp filter. Title each image with its frequency (55.4 / 125.5 / 624 Hz in the answer key).
5. **Save images:** `Tools → Save image…` ([Std ViewScreenShot](https://wiki.freecad.org/Std_ViewScreenShot)), or a window screenshot. Name them as in Outputs.
6. **One plot per study:** convergence (Day 2), SCF vs fillet (Day 4), T max vs pin height with the h ± 30 % band (Day 7). Plot from the CSVs (spreadsheet or matplotlib).
7. **Write the four reports** (headings below). One to two pages each.
8. **Update the M4 README:** tick the exit criteria. Then add a LEARNING-LOG entry and set M4 to Done in the engineer-track table (in your fork).
9. **Commit** the `.FCStd` set-ups (not the solved files), the reports, CSVs and images.

### Report headings (same every time)
1. **Purpose:** the question the analysis answers.
2. **Model:** geometry simplifications, material, symmetry, constraints and loads (a screenshot with the constraint icons visible).
3. **Verification:** hand calc vs FEA (far field, mode 1, Euler…) and the mesh convergence result.
4. **Results:** the number that matters, where, and why it's trustworthy.
5. **Decision:** pass/fail vs your criterion, and the change you'd make.
6. **Limitations:** linear material, no contact, assumed h, K-factor, placeholders…

### 4. Checkpoints (the answer-key numbers each report should carry, FreeCAD 1.1.4)

| Report | Verification line | Result line |
|---|---|---|
| Nozzle | far field 51.5 / 24.7 MPa vs 51.0 / 24.5; SCL 0 membrane 50.02 vs 50.0 | SCF 3.35 (peak 170.9 at the sharp inside corner); SCL 1 hoop membrane 95.5 MPa |
| SCARA link | σx 3.953 vs 3.955 MPa; δ +10 % vs stepped beam; f₁ 55.4 vs 58.6 Hz | δ 0.156 mm, peak 7.1 MPa (SF 39), f₁ 55.4 Hz → motion content < ~18–27 Hz |
| Stem | Pcr FEA 162.6 kN vs Euler 165.4 kN (−1.7 %) | Johnson 74.0 kN governs; SF 23.8 (3.1 kN) / 5.2 (14.2 kN handwheel) |
| Heatsink | η 0.9485 vs 0.9493; energy balance −0.6 % = facet-area error | T max 35.1 °C at h 40; band 33.3–38.4 °C for h ± 30 % |

### 5. Common errors and fixes
| What you see | Cause | Fix |
|---|---|---|
| Saved view image is blank (hit on the headless test machine, not on a normal desktop) | Off-screen rendering without OpenGL. | Grab the window instead (screenshot). |
| 30 MB files in `git status` | Solved files. | They're git-ignored (`*-solved.FCStd`); purge results (`Results → Purge Results`) before saving a set-up you commit. |

### 6. Outputs
- `results/nozzle-report.md`, `results/scara-link-report.md`, `results/stem-buckling-report.md`, `results/heatsink-report.md` (they appear on the study site automatically)
- Images: `results/nozzle-vm.png`, `results/nozzle-scl.png`, `results/scara-deformed.png`, `results/scara-mode1.png` … `mode3.png`, `results/stem-mode1.png`, `results/heatsink-temp.png`
- Plots: `results/convergence.png`, `results/nozzle-scf-fillet.png`, `results/heatsink-study.png`

## Publish
- LinkedIn: one image + "verified against hand calcs to < 1 %, here's the repo" goes further than a pretty contour plot.

**Hand-off:** heatsink h → M5 CFD · SCARA mode 1 → M6 speed limit · headless scripts → M7.
