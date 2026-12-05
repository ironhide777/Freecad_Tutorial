# M4 · Day 8 — Report and publish

**Time:** ~2–3 h · **Output:** four short reports in `results/`, images, updated README, LinkedIn post.

## 1. One report per project (1–2 pages each)
Use the same headings every time. A reviewer reads them in this order:
1. **Purpose:** the question the analysis answers.
2. **Model:** geometry simplifications, material, symmetry, constraints and loads (a screenshot with the constraint icons visible).
3. **Verification:** hand calc vs FEA (far field, mode 1, Euler...) and the mesh convergence result.
4. **Results:** the number that matters, where, and why it's trustworthy.
5. **Decision:** pass/fail vs your criterion, and the change you'd make.
6. **Limitations:** linear material, no contact, assumed h, K-factor...

Save as `results/nozzle-report.md`, `scara-link-report.md`, `stem-buckling-report.md`, `heatsink-report.md`. They appear on the study site automatically.

## 2. Images that work
- Contour with the deformed shape (exaggerated) and a scale bar: [Warp filter](https://wiki.freecad.org/FEM_PostFilterWarp).
- A clip or cut through the hot spot: [Clip region](https://wiki.freecad.org/FEM_PostFilterClipRegion), [Cut function](https://wiki.freecad.org/FEM_PostFilterCutFunction).
- One plot per study (convergence, SCF vs fillet, base T vs fin height).

## 3. Publish
- Tick the exit criteria in the [M4 README](README.md), set M4 to **Done** in the engineer-track table, add a LEARNING-LOG entry.
- Commit the `.FCStd` set-ups (not the solved files) and the reports.
- LinkedIn: one image + "verified against hand calcs to < 1 %, here's the repo" goes further than a pretty contour plot.

**Hand-off:** heatsink h → M5 CFD · SCARA mode 1 → M6 speed limit · headless scripts → M7.
