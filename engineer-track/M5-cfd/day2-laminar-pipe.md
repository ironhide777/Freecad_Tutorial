# M5 · Day 2 — Laminar pipe: CfdOF workflow + Hagen–Poiseuille check

**Time:** ~2.5 h · **Output:** `pipe-laminar-cfd.FCStd` (your GUI case), `results/pipe-laminar.csv`, `results/day2-pipe-velocity.png`, one paragraph comparing CFD with the hand calc.
**Study:** [CfdOF Workbench](https://wiki.freecad.org/CfdOF_Workbench) · [Hagen–Poiseuille equation](https://en.wikipedia.org/wiki/Hagen%E2%80%93Poiseuille_equation) · [Entrance length](https://en.wikipedia.org/wiki/Entrance_length_%28fluid_dynamics%29) · [Reynolds number](https://en.wikipedia.org/wiki/Reynolds_number) · [OpenFOAM boundaries](https://doc.cfd.direct/openfoam/user-guide-v12/boundaries)

## The idea in one paragraph
Before you trust CFD on a valve, run a case with an exact answer. Fully developed laminar pipe flow has one: dp/dx = 32μU/D², centreline velocity 2U, and the profile develops within about 0.06·Re·D of the inlet. Today you set the pipe up in CfdOF through the GUI (this is the workflow you will reuse on the valve), and you run the same physics as a scripted OpenFOAM case that has been checked to 0.15 %. If your GUI result and the script disagree, the GUI set-up is wrong, not the physics.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Pipe bore D | 10 | mm | `pipe-params.csv` (assumption: small test pipe) |
| Pipe length L | 150 (= 15 D) | mm | `pipe-params.csv`; must be longer than the entry length (~6 D) |
| Fluid | water ~20 °C | – | assumption |
| Density ρ | 998.2 | kg/m³ | `pipe-params.csv` (water at 20 °C; check your datasheet for other fluids) |
| Kinematic viscosity ν | 1.0×10⁻⁶ | m²/s | `pipe-params.csv` |
| Dynamic viscosity μ = ρν | 9.982×10⁻⁴ | Pa·s (kg/m/s) | derived; CfdOF asks for μ |
| Target Reynolds number | 100 | – | study plan (well below 2300) |
| Inlet velocity U = Re·ν/D | 0.01 | m/s | derived |
| Outlet pressure | 0 (gauge) | Pa | choice; only differences matter in incompressible flow |
| Hand calc dp/dx = 32μU/D² | 3.194 | Pa/m | Hagen–Poiseuille |
| Hand calc Δp over 150 mm | ≈ 0.54 | Pa | f·L/D·½ρU² = 0.479 Pa plus entry loss ≈ 1.25·½ρU² = 0.062 Pa (entry K from the textbook range 1.2–1.3) |
| Gmsh max cell size | 1 | mm | mesh choice (10 cells across the bore; coarse on purpose) |

### 2. Before you start
- Day 1 done: the CfdOF dependency checker is clean.
- `File → New`. Save it now as `M5-cfd/pipe-laminar-cfd.FCStd` (CfdOF names the case folder after the solver's case name, and needs a saved document for relative paths).
- Units: `Edit → Preferences → General → Units` = *Standard (mm, kg, s, degree)*. CfdOF converts to metres when it writes the case.

### 3. Steps (CfdOF GUI)

1. **Pipe geometry.** Switch to [Part](https://wiki.freecad.org/Part_Workbench). `Part → Primitives → Cylinder` ([Part Cylinder](https://wiki.freecad.org/Part_Cylinder)). In the *Property* view: *Radius* `5 mm`, *Height* `150 mm`.
2. **Point it along +X.** `Edit → Placement…` ([Std Placement](https://wiki.freecad.org/Std_Placement)): *Rotation axis* Y (`0, 1, 0`), *Angle* `90°` → *OK*.
   - *You should see:* the cylinder from x = 0 to x = 150. Check with `View → Toggle axis cross`, or click the faces and read the status bar:
     **Face1** = curved wall, **Face2** = end at x = 0 (inlet), **Face3** = end at x = 150 (outlet) (verified on 1.1.4).
3. **Analysis container.** Switch to the **CfdOF** workbench. `CfdOF → Analysis container`.
   - *You should see:* `CfdAnalysis` in the tree containing `PhysicsModel`, `FluidProperties`, `InitialiseFields` and `CfdSolver`. It is the active analysis (like an active FEM analysis in M4).
4. **Physics.** Double-click `PhysicsModel` (or `CfdOF → Select models`). *Time*: **Steady**. *Flow*: **Isothermal**. *Phase*: **Single phase**. *Viscous*: **Laminar** (the default is *Reynolds Averaged Navier-Stokes* with kOmegaSST; change it). *OK*.
5. **Fluid.** Double-click `FluidProperties` (`CfdOF → Add fluid properties`). Pick *Water* from *Predefined fluid library* if offered, then overwrite: *Material name* `Water 20C M5`, *Density* `998.2 kg/m^3`, *Dynamic viscosity* `9.982e-4 kg/m/s`. *OK*.
6. **Inlet.** `CfdOF → Fluid boundary`. In *Boundary face list*: click **Face2** in the 3D view → **Add**. Label it `inlet` (F2 in the tree, or the label at the top). *Type*: **Inlet**. *Sub-type*: **Uniform velocity**. *Velocity*: choose **Cartesian components (X,Y,Z)**, enter `0.01 m/s, 0, 0` (positive X goes into the pipe). *OK*.
7. **Outlet.** `CfdOF → Fluid boundary`, select **Face3** → *Add*. Label `outlet`. *Type* **Outlet**, *Sub-type* **Static pressure**, *Pressure* `0 Pa`. *OK*.
8. **Wall.** `CfdOF → Fluid boundary`, select **Face1** → *Add*. Label `wall`. *Type* **Wall**, *Sub-type* **No-slip (viscous)**. *OK*.
   - *You should see:* three boundary objects under `CfdAnalysis`, each face highlighted when you select its object. Every face of the solid must belong to one boundary; an unassigned face becomes a default wall (you can tick *Use as default boundary condition for unselected faces* on the wall instead).
9. **Initialise.** Double-click `InitialiseFields` (`CfdOF → Initialise`). Untick *Potential flow*. *Velocity*: **Specify values (X,Y,Z)** `0.01, 0, 0 m/s`. *Pressure*: tick **Use value from boundary** and pick `outlet`. *OK*.
   - Do this **after** step 7: the outlet must exist to be picked. If you skip the pick, *Write* fails with "No boundary selected to copy initial pressure value from" (hit while testing).
10. **Mesh.** Select `Pipe` in the tree → `CfdOF → CFD mesh`. In the task panel: *Mesh utility* **gmsh (tetrahedral)**, *Base element size* `1 mm`. Press **Write mesh case**, then **Run mesher**. When it finishes press **Check Mesh**, and **Load surface mesh** to see it.
    - *You should see:* about **55 600 cells** and *Mesh OK* in the status box (sandbox: 55 618 cells, `checkMesh` *Mesh OK*, 3 boundary patches).
11. **Solver settings.** Select `CfdSolver`. In the *Property* view: *Max Iterations* `2000`, *Convergence Tol* `1e-5` (the default 1e-3 stops too early for a 0.1 % check).
12. **Write and run.** Double-click `CfdSolver` (`CfdOF → Solver job control`). Press **Write** (writes `<output dir>/pipe_laminar/` or your case name), then **Run**. A residual plot opens.
    - *You should see:* residuals for Ux, Uy, Uz, p dropping steadily; the run stops when all fall below 1e-5 (a few hundred iterations on this mesh). On Foundation 12 (blueCFD) the log shows `foamRun -solver incompressibleFluid`; on ESI versions `simpleFoam`.
13. **Look at the result.** In the same panel press **ParaView** (in *Results*). In ParaView: *Apply*, colour by `U`. Then `Filters → Data Analysis → Plot Over Line` from `(0, 0, 0)` to `(0.15, 0, 0)` (ParaView works in metres) → *Apply*.
    - *You should see:* centreline velocity rising from 0.01 m/s to a plateau near **0.02 m/s** by x ≈ 0.06 m (6 D), and `p` falling linearly after that.
    - **Units trap:** CfdOF writes incompressible `p` as **kinematic pressure** (p/ρ, m²/s²). Multiply by 998.2 to get Pa. Expected inlet value ≈ 0.55 Pa → about `5.5e-4` in ParaView.
14. **Read the gradient.** On the Plot Over Line, take `p` at x = 0.09 and 0.135 m, divide the difference by 0.045 m, multiply by ρ. Compare with **3.194 Pa/m**. Save a picture of the velocity colour plot as `results/day2-pipe-velocity.png` (ParaView `File → Save Screenshot`).

### 3b. Script routes (answer keys)
- **Same CfdOF case, built for you** (FreeCAD GUI Python console, CfdOF installed):
  ```python
  M5_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M5-cfd"
  FOAM_DIR = r""        # only if CfdOF preferences have no OpenFOAM folder yet, e.g. r"C:\blueCFD-Core\2024\OpenFOAM-12"
  exec(open(M5_DIR + r"\tools\make_pipe_cfdof.py").read())
  ```
  It builds steps 1–11, saves `pipe-laminar-cfdof.FCStd`, writes the mesh case and the OpenFOAM case into `cases/cfdof/`. Then open the mesh task panel → *Run mesher*, and *Solver job control* → *Run*.
- **Plain OpenFOAM reference** (OpenFOAM terminal), the verified numbers:
  ```bash
  python tools/foam_pipe.py laminar
  ```
  A 2D axisymmetric **wedge** (5°, one cell thick, 150 × 20 cells). Same fluid, same inlet/outlet/wall conditions, `simpleFoam` with second-order schemes. Fields are read in Python; wall shear comes from the first-cell velocity gradient.

### 4. Checkpoints

| Quantity | Script (wedge, 3000 cells) | Hand calc | Error | Verified? |
|---|---|---|---|---|
| Iterations to converge (residuals 1e-6) | 73 | – | – | yes (v1912) |
| dp/dx, developed (x = 0.6–0.9 L) | 3.199 Pa/m | 3.194 Pa/m | +0.15 % | yes |
| Darcy f from wall shear | 0.6346 | 64/Re = 0.64 | −0.84 % | yes |
| Centreline u/U at x = 0.9 L | 1.994 | 2.0 | −0.28 % | yes |
| Entry length Le/D (99 % of u_c) | 5.75 | 0.06 Re = 6.0 (Durst et al.: 5.77) | −4.2 % | yes |
| Static pressure 0.5 mm from the inlet | 0.553 Pa | ≈ 0.54 Pa | ≈ +2 % | yes (read from the script case) |
| CfdOF GUI case: mesh | 55 618 tets, *Mesh OK* | – | – | yes (sandbox, gmsh 4.15) |
| CfdOF GUI case: dp/dx, u_c/U | expect within ~2–3 % of the hand calc on the 1 mm tet mesh | 3.194 Pa/m, 2.0 | – | **not verified** (CfdOF solve needs OpenFOAM ≥ 2206/9; sandbox has v1912) |

Write down your GUI numbers next to the script numbers. A tet mesh with 10 cells across the bore is coarser than the wedge, so a few % is normal; 20 % means a set-up error (see below).

### 5. Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| *Write* fails: "No boundary selected to copy initial pressure value from" | *Initialise → Use value from boundary* ticked with no boundary picked | pick `outlet` in `InitialiseFields` (step 9). Hit while testing `make_pipe_cfdof.py`. |
| "OpenFOAM installation path not set and not detected" | CfdOF preferences have no OpenFOAM folder | Day 1 step 6, or `FOAM_DIR` in the script. Hit in the sandbox. |
| Flow goes the wrong way, or p rises along the pipe | inlet velocity entered as `-0.01`, or inlet/outlet faces swapped | inlet is Face2 (x = 0) and velocity +X; or use *Magnitude and normal* (normal points into the domain) |
| dp/dx about 1000× too small | reading kinematic `p` as Pa | multiply ParaView `p` by ρ = 998.2 |
| dp/dx about 1000× too large or Re wrong | Base element size or radius typed in m vs mm | keep FreeCAD in mm; CfdOF scales to m when it writes |
| Run stops after a few dozen iterations, result still changing | *Convergence Tol* left at 1e-3 | set `1e-5` |
| Result looks like plug flow (u_c/U ≈ 1.2) | *Viscous* left on RANS | set **Laminar** in `PhysicsModel` |
| *Run mesher* greyed out | mesh case not written | press **Write mesh case** first |
| (Sandbox only) `Allmesh` stops at `transformPoints`: "Expected 0 arguments but found 1" | OpenFOAM v1912 is older than CfdOF supports | not expected on blueCFD 2024 / OpenFOAM 12 |
| (Script, v1912 only) Uz residual stalls at ~1e-2 | wedge: Uz is a near-zero component, its normalised residual is noise | `foam_pipe.py` leaves U out of `residualControl`, converges on p |

### 6. Outputs
- `M5-cfd/pipe-laminar-cfd.FCStd` — your GUI case (set-up only; the run folder lives under `cases/`, git-ignored).
- `results/pipe-laminar.csv` — script reference numbers (committed).
- `results/day2-pipe-velocity.png` — ParaView velocity plot of your GUI case.
- LEARNING-LOG: your GUI dp/dx and u_c/U vs the script and the hand calc, in one line each.
