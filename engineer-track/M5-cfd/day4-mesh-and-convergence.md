# M5 · Day 4 — Mesh quality and grid convergence (GCI)

**Time:** ~2.5 h · **Output:** `results/pipe-convergence.csv`, `results/pipe-convergence.png`, your own GUI mesh table, and a one-line uncertainty statement ("dp/dx = 3.199 Pa/m ± 0.18 % numerical").
**Study:** [NASA: examining spatial (grid) convergence](https://www.grc.nasa.gov/WWW/wind/valid/tutorial/spatconv.html) · [Richardson extrapolation](https://en.wikipedia.org/wiki/Richardson_extrapolation) · [OpenFOAM mesh description](https://doc.cfd.direct/openfoam/user-guide-v12/mesh-description) · [blockMesh](https://doc.cfd.direct/openfoam/user-guide-v12/blockmesh)

## The idea in one paragraph
Same lesson as M4 Day 2, different numbers. A CFD result has a discretisation error that shrinks as the mesh gets finer. You measure it with three meshes refined by a constant ratio r, compute the observed order p (should be close to the scheme's order, 2 here), and report the Grid Convergence Index (GCI, Roache) as the numerical uncertainty. Before that, you check the mesh is valid at all: `checkMesh` and its non-orthogonality, skewness and aspect ratio. Creo Flow / Autodesk CFD hide this behind "automatic mesh adaptation"; here you do it by hand and you know what it means.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Case | Day 2 laminar pipe, Re 100 | – | `pipe-params.csv` |
| Script meshes (wedge) | 40×5, 80×10, 160×20 (200 / 800 / 3200 cells) | cells | `pipe-params.csv` (`nx_conv`, `nr_conv`, doubled twice) |
| Refinement ratio r (script) | 2 | – | doubling in x and r |
| GUI meshes (gmsh tets) | base size 2.0, 1.41, 1.0 (and 0.71) | mm | choice: r = √2 per step, ~2.8× cells |
| Quantity tracked | developed dp/dx (x = 0.6–0.9 L) | Pa/m | Day 2 |
| Exact value | 3.194 | Pa/m | 32μU/D² |
| Safety factor Fs in GCI | 1.25 | – | Roache, for three-grid studies |
| Acceptance used in M5 | < 1 % change medium → fine, and GCI fine < 1 % | % | study choice; your company procedure may set its own |
| checkMesh limits (OpenFOAM defaults) | non-orthogonality warn > 70°, skewness > 4 (internal), aspect ratio > 1000 | ° / – | OpenFOAM `checkMesh` messages |

Formulas (f₁ fine, f₂ medium, f₃ coarse):
- observed order **p = ln((f₃ − f₂)/(f₂ − f₁)) / ln r**
- **GCI_fine = Fs·|(f₂ − f₁)/f₁| / (rᵖ − 1)**
- Richardson extrapolated value **f_ext = f₁ + (f₁ − f₂)/(rᵖ − 1)**

### 2. Before you start
- Day 2 GUI case (`pipe-laminar-cfd.FCStd`) solved once.
- A spreadsheet with columns: base size, cells, checkMesh max non-orthogonality, max skewness, total volume, dp/dx, u_c/U.

### 3. Steps (CfdOF GUI)

1. **Read the mesh check you already have.** Open `pipe-laminar-cfd.FCStd`, double-click `Pipe_Mesh`, press **Check Mesh**.
   - *You should see* (1 mm, sandbox): **55 618 cells**, max non-orthogonality **65.9°** (average 22.8°), max skewness **0.79**, max aspect ratio **7.2**, *Mesh OK*.
   - Non-orthogonality 65° is high but below the 70° warning. Tets are always worse here than hexes (the wedge mesh is 0°). CfdOF's schemes include non-orthogonal correction, so it is acceptable for this check.
2. **Check the volume.** In the `checkMesh` output: *Total volume*. Exact bore volume = π·5²·150 = **11 781 mm³**. The mesh facets the circle, so it is smaller: 11 725 mm³ at 1 mm (−0.47 %). A smaller effective bore at fixed inlet velocity raises dp/dx: keep it in mind when you read the trend.
3. **Coarse mesh.** *Base element size* `2 mm` → **Write mesh case** → **Run mesher** → **Check Mesh**. Then `CfdSolver` → **Write** → **Run**. Record dp/dx and u_c/U as on Day 2 (Plot Over Line, kinematic p × 998.2).
4. **Medium mesh.** `1.41 mm`, same steps.
5. **Fine mesh.** `1 mm` (your Day 2 result). Optional extra level `0.71 mm` (~175 000 cells; minutes per run on a laptop).
   - *You should see* these mesh numbers (sandbox, gmsh 4.15; solves not run):

   | Base size | Cells | Max non-ortho | Max skewness | Total volume (exact 11 781 mm³) |
   |---|---|---|---|---|
   | 2.0 mm | 8 016 | 60.6° | 0.97 | 11 497 mm³ (−2.4 %) |
   | 1.41 mm | 22 321 | 64.5° | 0.90 | 11 667 mm³ (−1.0 %) |
   | 1.0 mm | 55 618 | 65.9° | 0.79 | 11 725 mm³ (−0.47 %) |
   | 0.71 mm | 174 962 | 65.8° | 0.89 | 11 758 mm³ (−0.20 %) |

6. **Compute p and GCI** for your three GUI results with r = √2 (unstructured tets are not exactly self-similar, so use the cell-count ratio as a check: r_eff = (N_fine/N_medium)^(1/3) ≈ 1.36). Use the formulas above, or put your three numbers into the script's formula (Python console):
   ```python
   import math
   f3, f2, f1, r = 3.10, 3.17, 3.19, 2**0.5        # <- replace with YOUR coarse, medium, fine dp/dx
   p = math.log((f3-f2)/(f2-f1))/math.log(r); gci = 1.25*abs((f2-f1)/f1)/(r**p-1)*100
   p, gci, f1 + (f1-f2)/(r**p-1)
   ```
   If (f₃ − f₂) and (f₂ − f₁) have opposite signs the convergence is **oscillatory**; p is meaningless, and you report the spread of the three values as the uncertainty.
7. **Plot** dp/dx against cell count (log x-axis) with the exact value as a dashed line. Save `results/day4-gui-convergence.png`.

### 3b. Script route (verified reference)
```bash
python tools/foam_pipe.py convergence      # three wedge meshes, ~5 s in the sandbox
```
Writes `cases/pipe-conv-{coarse,medium,fine}/` and `results/pipe-convergence.csv`. The plot `results/pipe-convergence.png` is committed.

### 4. Checkpoints (script, OpenFOAM v1912, verified 2026-12-06)

| Mesh | Cells | Iterations | dp/dx | vs exact 3.194 | u_c/U | Le/D |
|---|---|---|---|---|---|---|
| coarse 40×5 | 200 | 68 | 3.142 Pa/m | −1.64 % | 1.949 | 6.19 |
| medium 80×10 | 800 | 70 | 3.187 Pa/m | −0.23 % | 1.985 | 5.91 |
| fine 160×20 | 3 200 | 72 | 3.199 Pa/m | +0.15 % | 1.994 | 5.67 |

| Result | Value | Expected |
|---|---|---|
| Change medium → fine | 0.39 % | < 1 % ✔ |
| Observed order p | 1.86 | ≈ 2 (second-order schemes) ✔ |
| GCI fine | 0.18 % | – |
| Richardson extrapolated dp/dx | 3.1945 Pa/m | exact 3.1942 (+0.009 %) ✔ |
| checkMesh (all three wedge meshes) | non-orthogonality 0°, max skewness 0.33, max aspect ratio 7.5, *Mesh OK* | – |

**Read it:**
- **The fine mesh overshoots the exact value by 0.15 %**, yet the Richardson value lands within 0.01 %. The error vs exact changes sign between medium and fine, so "error of the finest mesh" alone would mislead you about how good the mesh is. That is why you report GCI from the trend, not "error vs exact" from one mesh: on a real valve there is no exact value.
- **Report it like this:** "dp/dx = 3.199 Pa/m, numerical uncertainty GCI 0.18 % (three meshes, r = 2, p = 1.86)."
- GUI tet results: **not verified** in the sandbox (CfdOF solve needs OpenFOAM ≥ 2206 / 9). Expect a slower, less tidy trend than the wedge, and the volume error above adds a bias of the same order on the coarse mesh.

### 5. Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| p comes out 4–6 or negative | meshes not in the asymptotic range, or oscillatory convergence | add a finer level; if signs alternate, report the spread instead of GCI |
| GCI looks tiny but the answer is off by 5 % | the error is in the model or set-up (wrong BC, laminar vs RANS, y+), not the mesh | GCI only measures discretisation error; Days 2–3 checks catch model errors |
| `checkMesh`: "***Number of non-orthogonality errors" or skewness errors | bad tets at the curved wall / sharp edges | smaller base size, or snappyHexMesh / cfMesh (hex-dominant) in the mesh panel |
| Cell count barely changes when you halve the base size | gmsh uses a size field from the geometry (curvature) as well | check *Base element size* units (mm) and that the mesh case was re-written before *Run mesher* |
| Iterations explode on the finest mesh | convergence tolerance too strict for tets | judge convergence by dp/dx no longer changing; keep the same tolerance on all three meshes |
| (Script) results identical on two meshes | old `cases/` folder reused | the script deletes and rewrites each case; delete `cases/pipe-conv-*` by hand if you edited it |

### 6. Outputs
- `results/pipe-convergence.csv`, `results/pipe-convergence.png` — script study (committed).
- `results/day4-gui-convergence.png` — your GUI tet study (dp/dx vs cells).
- Your mesh table (cells, non-orthogonality, skewness, volume, dp/dx) in the Day 8 report.
- LEARNING-LOG: the one-line uncertainty statement for the script and for your GUI study.
