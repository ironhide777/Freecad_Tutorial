# M5 · Day 3 — Turbulent pipe, k-ω SST and y+

**Time:** ~2.5 h · **Output:** `results/pipe-turbulent.csv`, `results/pipe-yplus.csv`, your GUI turbulent case, one paragraph on what y+ did to the friction factor.
**Study:** [Darcy friction factor formulae](https://en.wikipedia.org/wiki/Darcy_friction_factor_formulae) · [Colebrook equation](https://en.wikipedia.org/wiki/Colebrook_equation) · [Law of the wall (y+)](https://en.wikipedia.org/wiki/Law_of_the_wall) · [CfdOF Workbench](https://wiki.freecad.org/CfdOF_Workbench)

## The idea in one paragraph
Real pipes and valves run turbulent. A RANS model (k-ω SST here, CfdOF's default) does not resolve the eddies; it models them, and near the wall it usually uses **wall functions** that assume the log law. Wall functions are only valid when the first cell centre sits in the log layer, roughly **30 < y+ < 300**. Today you check the friction factor against Colebrook and then deliberately move y+ out of that band to see the error grow. This is the single most common way a "converged" CFD result is still wrong.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Pipe bore D | 10 | mm | `pipe-params.csv` |
| Length (script) | 1000 (= 100 D) | mm | `pipe-params.csv`; developed by ~40–60 D in turbulent flow |
| Length (GUI case) | 600 (= 60 D) | mm | choice: keeps the 3D tet mesh small |
| Fluid | water, ρ 998.2 kg/m³, ν 1.0×10⁻⁶ m²/s (μ 9.982×10⁻⁴ Pa·s) | – | as Day 2 |
| Reynolds number | 50 000 | – | `pipe-params.csv` |
| Inlet velocity U = Re·ν/D | 5.0 | m/s | derived |
| Inlet turbulence intensity I | 5 | % | assumption (typical pipe inlet) |
| Inlet length scale l = 0.07 D | 0.7 | mm | assumption (common rule for pipes) |
| Wall | smooth (roughness 0) | – | assumption; for commercial steel use ε ≈ 0.045 mm from your datasheet |
| Hand calc f (Colebrook, smooth) | 0.02089 | – | Colebrook, solved iteratively (Blasius 0.316 Re^-0.25 = 0.02113) |
| Hand calc dp/dx = f/D·½ρU² | 26 067 | Pa/m | derived |
| Friction velocity u_τ = U√(f/8) | 0.2555 | m/s | derived |
| First-cell centre for y+ = 40: y = y+·ν/u_τ | 0.157 | mm | derived; the script's 16 radial cells give 0.156 mm |
| Wall-function band | 30–300 | y+ | common guidance; check your model's documentation |

### 2. Before you start
- Day 2 GUI case working. Save a copy: `File → Save As…` → `pipe-turbulent-cfd.FCStd`.
- Hand calc first. Colebrook in the Python console (3 lines):
  ```python
  import math; Re, f = 5e4, 0.02
  for _ in range(50): f = (-2*math.log10(2.51/(Re*math.sqrt(f))))**-2
  f, 5*math.sqrt(f/8)        # -> (0.02089, 0.2555)
  ```

### 3. Steps (CfdOF GUI)

1. **Longer pipe.** Select `Pipe` → *Height* `600 mm`. The faces keep their numbers (Face2 inlet, Face3 outlet), so the boundaries stay attached; click each boundary object to check its face is still highlighted.
2. **Physics.** Double-click `PhysicsModel`. *Viscous*: **Reynolds Averaged Navier-Stokes**; *Model*: **kOmegaSST**. *OK*.
3. **Inlet.** Double-click `inlet`. *Velocity* `5 m/s, 0, 0`. In the turbulence part: *Turbulence specification* → **Intensity & Length Scale**; *Turbulence intensity (I)* `5 %`, *Length scale (l)* `0.7 mm`. *OK*.
4. **Wall.** `wall` stays **No-slip (viscous)**. CfdOF writes k-ω SST wall functions on walls (`nutkWallFunction`, `omegaWallFunction`), the same as the script.
5. **Initialise.** `InitialiseFields`: *Velocity* `5, 0, 0 m/s`; *Turbulence*: tick *Use values from boundary* → `inlet`. Pressure still from `outlet`.
6. **Mesh.** Double-click `Pipe_Mesh`: *Base element size* `1.5 mm` → **Write mesh case** → **Run mesher** → **Check Mesh**. Expect roughly 100 000 tetrahedra (55 618 at 1 mm × 150 mm scales to about this; not run in the sandbox).
7. **Solver.** `CfdSolver`: *Max Iterations* `2000`, *Convergence Tol* `1e-4`. **Write** → **Run**.
   - *You should see:* residuals for p, U, k, omega falling; turbulent runs take a few hundred iterations.
8. **Friction factor.** ParaView: `Plot Over Line` along the axis `(0,0,0)` → `(0.6,0,0)`. Take kinematic `p` at x = 0.42 and 0.57 m, Δp/Δx·ρ = dp/dx, then **f = (dp/dx)·D / (½ρU²)** with ½ρU² = 12 478 Pa.
9. **y+.** In the blueCFD terminal, in the case folder:
   ```bash
   foamPostProcess -solver incompressibleFluid -func yPlus -latestTime   # OpenFOAM 12 (blueCFD 2024)
   # simpleFoam -postProcess -func yPlus -latestTime                     # ESI v2206+
   ```
   It prints min / max / average y+ on `wall`. Or add `CfdOF → Reporting function` objects for forces/probes; y+ is easiest from the command line.
   - *You should see:* average y+ well above 30 on this tet mesh. Write the number down; a tet mesh without prism layers puts the first cell centre a few tenths of a mm from the wall.

### 3b. Script route (verified reference)
In an OpenFOAM terminal:
```bash
python tools/foam_pipe.py turbulent     # 400 x 16 wedge, 6400 cells, ~10 s in the sandbox
python tools/foam_pipe.py yplus         # 8 / 16 / 32 radial cells, same L and Re
```
Same physics as the GUI case: k-ω SST, `kqRWallFunction` / `omegaWallFunction` / `nutkWallFunction` on the wall, k and ω at the inlet from I = 5 % and l = 0.07 D. The script reads the fields itself: f from the developed pressure gradient (x = 0.7–0.95 L) and from wall shear, y+ from the first-cell centre distance and u_τ.

### 4. Checkpoints (script, OpenFOAM v1912, verified 2026-12-06)

| Quantity | CFD | Reference | Error |
|---|---|---|---|
| Iterations (residuals p, k, ω < 1e-6) | 244 | – | – |
| Darcy f from dp/dx | 0.01948 | Colebrook 0.02089 | −6.8 % |
| Darcy f from wall shear | 0.01925 | 0.02089 | −7.9 % |
| dp/dx | 24 303 Pa/m | 26 067 Pa/m | −6.8 % |
| First-cell y+ (developed) | 38.3 | 30–300 | in band |
| u_τ | 0.2453 m/s | 0.2555 m/s | −4.0 % |
| Centreline u/U | 1.158 | ≈ 1.2 (1/7 power law 1.22) | flat profile, as expected |

**y+ study** (`results/pipe-yplus.csv`):

| Radial cells | Cells | First-cell centre | y+ | f (dp/dx) | Error vs Colebrook | Iterations |
|---|---|---|---|---|---|---|
| 8 | 3 200 | 0.312 mm | 76.9 | 0.01989 | −4.8 % | 186 |
| 16 | 6 400 | 0.156 mm | 38.3 | 0.01948 | −6.8 % | 244 |
| 32 | 12 800 | 0.078 mm | 18.5 | 0.01817 | −13.0 % | 570 |

**Read it:**
- **Refining is not always better.** The finest mesh is the *worst* here: at y+ 18.5 the first cell sits in the buffer layer, where the log-law wall function is wrong. With wall functions you refine the core, not the first cell.
- 5–8 % low on f inside the band is typical for standard wall functions in a smooth pipe. Report it as a model uncertainty; don't tune it away.
- **GUI case:** f and y+ on your tet mesh are **not verified** in the sandbox. Expect f within roughly 10 % of Colebrook if y+ is in band. If y+ < 30, coarsen near the wall or add boundary layers; if you need y+ ≈ 1 (low-Re treatment), that needs prism layers (`CfdOF → Mesh refinement` → *Boundary layers*, cfMesh or snappyHexMesh) and many more cells.
- Optional, **unverified**: a low-Re run (y+ ≈ 1, graded wedge) was started in the sandbox and did not finish in the time allowed, so there is no reference number for it.

### 5. Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| f 20–40 % too low, profile very flat | y+ far below 30 with wall functions (fine wall cells) | coarsen near the wall or go to a proper low-Re mesh (y+ ≈ 1) |
| f much too high, k blows up near the inlet | inlet k/ω unrealistic (e.g. intensity 50 %, or length scale typed in m instead of mm) | I = 5 %, l = 0.7 mm |
| Pressure gradient still changing along the "developed" zone | pipe too short for turbulent development | read dp/dx in the last third only, or lengthen to 80–100 D |
| Residuals stall around 1e-3 | tet mesh + RANS; normal on coarse tets | check that dp/dx between two points has stopped changing (that is the real convergence test), then raise the iteration cap |
| `foamPostProcess` not found | ESI OpenFOAM | `simpleFoam -postProcess -func yPlus` |
| (Sandbox, v1912 only) `error in IOstream "sha1"` from `postProcess -func yPlus` | Debian v1912 package bug | the script computes y+ in Python |
| (Script, v1912) Uz residual ≈ 0.3 never drops | wedge: Uz is noise on a zero component | U left out of `residualControl`; converge on p, k, ω |

### 6. Outputs
- `results/pipe-turbulent.csv`, `results/pipe-yplus.csv` — script numbers (committed).
- `pipe-turbulent-cfd.FCStd` — your GUI case (set-up only).
- `results/day3-yplus.png` (optional) — plot f vs y+ from `pipe-yplus.csv`.
- LEARNING-LOG: your GUI f and y+ against Colebrook, and one line on the y+ lesson.
