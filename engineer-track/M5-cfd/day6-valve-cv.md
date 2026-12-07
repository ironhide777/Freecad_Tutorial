# M5 · Day 6 — Valve boundary conditions, solve, and Cv / Kv

**Time:** ~3–4 h (three solves of ~4 min each on 2 cores) · **Output:** `results/valve-cv.csv` with K, Kv and Cv at 100 % and 50 % travel, and a pressure-drop history that proves the number has settled.
**Study:** [Flow coefficient (Cv, Kv)](https://en.wikipedia.org/wiki/Flow_coefficient) · [Minor losses in pipe flow](https://en.wikipedia.org/wiki/Minor_losses_in_pipe_flow) · [k-ω and SST models](https://en.wikipedia.org/wiki/K-omega_turbulence_model) · [Law of the wall](https://en.wikipedia.org/wiki/Law_of_the_wall) · [Borda–Carnot equation](https://en.wikipedia.org/wiki/Borda%E2%80%93Carnot_equation) · [OpenFOAM boundaries (CFD Direct)](https://doc.cfd.direct/openfoam/user-guide-v12/boundaries) · [CfdOF on GitHub](https://github.com/jaheyns/CfdOF)

## The idea in one paragraph
A valve datasheet gives one number: the flow coefficient. Cv is the US gallons per minute of water that pass with 1 psi drop; Kv is the m³/h with 1 bar drop. CFD gets it the way a test rig does: push a known flow through, read the pressure at a tap 2D upstream and 6D downstream, and take away what the same length of straight pipe would lose. That last step is the one people forget, and on a full-open gate it is **70 %** of the measured drop. Two more lessons today: the solver "not converging" is not the same as the answer not being ready, and a CFD number that disagrees with a handbook needs a reason, not a shrug.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Fluid | water, 20 °C | – | assumption (`valve-cfd-params.csv`) |
| Density ρ | 998.2 | kg/m³ | water at 20 °C (CfdOF library "Water": 998) |
| Kinematic viscosity ν | 1.004 × 10⁻⁶ | m²/s | water at 20 °C (CfdOF: μ 1.003 × 10⁻³ Pa·s) |
| Specific gravity SG | 998.2 / 999 = 0.9992 | – | reference water 999 kg/m³ (≈ 15.6 °C / 60 °F, the Cv test basis) |
| Inlet velocity U | **2.0 PLACEHOLDER** | m/s | your line design velocity (water lines are often 1–3 m/s) |
| Bore Reynolds number | ≈ 99 000 | – | U·D/ν: fully turbulent, so K is nearly constant with flow |
| Inlet turbulence: intensity I, length scale l | 5 %, 3.5 mm (0.07 D) | – | assumption; gives k = 1.5(U·I)² = 0.015 m²/s², ω = √k / (0.09^0.25 · l) = 63.9 1/s |
| Outlet pressure | 0 (gauge) | Pa | only differences matter |
| Turbulence model | k-ω SST with wall functions | – | CfdOF default RANS model |
| Iteration cap | 1500 | – | `valve-cfd-params.csv` `iters` |
| Residual targets | p 1e-4; U, k, ω 1e-5 | – | script `residualControl` (CfdOF: one *ConvergenceTol*, default 1e-3) |
| Tap planes | x = −200 mm (2D before the face) and x = +400 mm (6D after) | mm | Day 5 |
| Unit factors | 1 m³/s = 3600 m³/h = 15 850.3 US gpm; 1 bar = 10⁵ Pa; 1 psi = 6894.76 Pa | – | definitions |

**Formulas** (put these in your report):

- Valve-only drop: Δp_valve = Δp_taps(valve) − Δp_taps(pipe) · (Q_valve/Q_pipe)²
- Loss coefficient: K = Δp_valve / (½ ρ V²), V = Q / (π D²/4)
- **Kv = Q[m³/h] · √(SG / Δp[bar])**
- **Cv = Q[US gpm] · √(SG / Δp[psi])**
- **Cv = 1.156 · Kv** (unit conversion only, so any result must show this ratio)
- Cross-check from K (Crane-style, d in inches): Cv ≈ 29.9 d² / √K

### 2. Before you start
- Day 5 done: `valve-fluid.FCStd` with `Fluid_pipe`, `Fluid_open100`, `Fluid_open50` (half models), meshes written.
- **CfdOF route:** CfdOF workbench, the analysis container and CFD mesh from Day 5 open. OpenFOAM installed through `CfdOF → Open preferences` (Day 1).
- **Script route:** a terminal where `simpleFoam -help` works, in `engineer-track/M5-cfd/`.
- You need **three** solves: the plain pipe (baseline), open100 and open50, all with the same mesh settings so the pipe friction cancels.

### 3. Steps

**A. Physics (CfdOF, once per analysis)**

1. `CfdOF → Select models`. *Time:* `Steady`. *Flow:* `Isothermal`, `Single phase`. *Viscous:* `Reynolds Averaged Navier-Stokes`, *Model* `kOmegaSST`. Leave *Gravity* at 0 (it doesn't change an incompressible single-phase Δp).
2. `CfdOF → Add fluid properties`. *Predefined fluid library:* `Water` (isothermal). Check density 998 kg/m³, dynamic viscosity 1.003e-3 kg/m/s.

**B. Boundary conditions** (`CfdOF → Fluid boundary`, one object per row; pick faces with *Boundary face list* → select in the 3D view → *Add*)

| Name | Faces (answer key) | *Boundary* / *Sub-type* | Values | Script (OpenFOAM) equivalent |
|---|---|---|---|---|
| Inlet | x = −400 (`Face16`) | `Inlet` / `Uniform velocity` | *Cartesian components* (2, 0, 0) m/s. *Turbulence specification* `Intensity & Length Scale`: I `5 %`, l `3.5 mm` | U fixedValue (2 0 0); k, ω fixedValue 0.015, 63.9 |
| Outlet | x = +500 (`Face6`) | `Outlet` / `Static pressure` | *Pressure* `0 Pa` | p fixedValue 0; U, k, ω inletOutlet |
| Symmetry | y = 0 (`Face5`) | `Constraint` / `Symmetry` | – | symmetry |
| Walls | all other faces | `Wall` / `No-slip (viscous)` | tick *Use as default boundary condition for unselected faces* | noSlip; kqRWallFunction, omegaWallFunction, nutkWallFunction |

   - *You should see:* four boundary objects in the analysis; coloured faces in the 3D view; no face left uncoloured.

3. `CfdOF → Initialise`: *Velocity* `Potential flow` (or *Specify values* (2, 0, 0) m/s), *Pressure* `Use value from boundary`, *Turbulence* `Use values from boundary`.
4. **Pressure monitors.** `CfdOF → Reporting function` → `Probes`. *Sample field name* `p`, *Probe location* (−200, 5, 0) mm. A second one at (400, 5, 0) mm. They plot live during the solve (step 7).
5. `CfdOF → Solver job control` → select the solver object, in the property editor: *MaxIterations* `1500`, *ConvergenceTol* `1e-4`, *SteadyWriteInterval* `20`, *PurgeWrite* `0` (keeps every 20th iteration for the Δp history). Tick *Solve in Parallel*, *Number of Parallel Cores* `2` (or your core count).
6. **Write** → **Run**. A residual plot opens.
   - *You should see:* residuals fall 2–3 decades in the first 200 iterations. For the plain pipe they keep falling and the run stops on its own (376 iterations in the answer key). For the valves see step 9.
7. Repeat steps 1–6 for the plain pipe (`Fluid_pipe`, inlet/outlet/symmetry/wall faces from `results/valve-fluid.csv`) and for open50.

**C. The verified script route (same physics)**

8. ```bash
   python3 tools/foam_valve.py              # pipe, open100, open50: mesh + solve + post, ~9 min total on 2 cores
   python3 tools/foam_valve.py --post       # re-read solved cases only, ~3 s
   ```
   - *You should see:* `results/valve-cv.csv` and one printed line per case (numbers in the checkpoints). Solve wall time on the 2-core test machine: pipe 41 s, open100 240 s, open50 245 s.

**D. Judge convergence by the answer, not only the residuals**

9. **Read the residuals.** Open `cases/valve-<case>/log.simpleFoam` (or the CfdOF residual plot).
   - **pipe:** p initial residual 1e-7 at 376 iterations. Stopped by itself ("converged in" is in the log).
   - **open100:** p residual drops to 9e-6 by iteration ~900 and then stays flat; Ux 3e-7. But Uy (1.3e-5) and Uz (4.5e-5) sit just above the 1e-5 target, so the run hits the 1500 cap. That's "flat, not falling": converged in practice.
   - **open50:** p residual stalls at **2–3e-3** from iteration ~200 and wiggles there until 1500. The flow under a half-closed wedge sheds a wake that is really unsteady; a steady solver can't settle it. The residuals will never meet any target you set.
10. **Monitor the quantity you report.** For open50, residuals can't tell you if K is ready. The pressure drop can. Save more than the last iteration and plot Δp against iterations:
    - CfdOF: the two probes from step 4 (difference × ρ, see the kinematic-pressure note in Common errors), or the saved iterations from step 5.
    - Script: continue the solved case 300 iterations, saving every 20:
      ```bash
      cp -r cases/valve-open50 /tmp/open50-cont && cd /tmp/open50-cont
      foamDictionary system/controlDict -entry endTime -set 1800
      foamDictionary system/controlDict -entry writeInterval -set 20
      foamDictionary system/controlDict -entry purgeWrite -set 0
      mpirun -np 2 simpleFoam -parallel > log.cont && reconstructPar
      cd - && python3 tools/valve_dp_history.py /tmp/open50-cont results/valve-open50-dp-history.csv --name open50
      ```
      (The answer key edited controlDict with `sed`; `foamDictionary` is the tidy way. 300 iterations took 20 s.)
    - *You should see:* open50 K between **2.631 and 2.646** over 16 saves, mean 2.638, spread **±0.29 %**. open100 K = 0.0977 at every save (Δp constant to 0.1 Pa). The 1500-iteration value (2.641) sits inside the band. **Rule:** if the reported quantity moves less than ~1 % over the last few hundred iterations and the mass imbalance is small, report it (with the band) even when residuals are flat.
11. **Mass balance.** `mass_imbalance` in `valve-cv.csv`: pipe −2e-9, open100 4e-8, open50 −5.8e-5. All far below 0.1 %, so the flow rate is right.

**E. Get Δp at the taps and compute K, Kv, Cv**

12. **Δp at the taps.** Area-average p on the planes x = −200 mm and x = +400 mm, upstream minus downstream, times ρ (simpleFoam's p is per unit density).
    - ParaView (Day 8): `Slice` (normal X, origin −0.2) → `Integrate Variables` → p_integral / Area. Same at 0.4.
    - The script does this in Python (`tools/foamio.py`, `plane_average`), because v1912's function objects crash.
13. **Flow rate.** Use the flux through the inlet, × 2 for the half model: Q = 3.9119 × 10⁻³ m³/s, **not** U × πD²/4 = 3.927 × 10⁻³. The snapped inlet is a faceted circle, 0.4 % smaller, so the bore velocity is V = 1.9923 m/s.
14. **Baseline.** pipe: Δp_taps = 439.52 Pa over 600 mm (12 D). Hand check, Haaland smooth pipe at Re 99 219: f = 0.01785 → Δp = f (L/D) ½ρV² = 424.45 Pa. CFD f = 0.01849, **+3.6 %**. Good enough, and the error cancels in the next step because the valve meshes are built from the same background mesh.
15. **Worked example, full open.**
    - Δp_valve = 633.02 − 439.52 = **193.50 Pa** (Q ratio 1).
    - ½ρV² = 0.5 × 998.2 × 1.9923² = 1981.0 Pa → **K = 0.0977**.
    - Q = 3.9119e-3 × 3600 = 14.083 m³/h; Δp = 0.0019351 bar → Kv = 14.083 × √(0.9992 / 0.0019351) = **320.0**.
    - Q = 3.9119e-3 × 15 850.3 = 62.005 gpm; Δp = 0.028066 psi → Cv = 62.005 × √(0.9992 / 0.028066) = **370.0**.
    - Cv / Kv = **1.156** ✓. Cross-check: 29.9 × 1.9685² / √0.0977 = 370.7 (+0.2 %) ✓.
16. **50 % travel:** Δp_valve = 5670.83 − 439.52 = **5231.3 Pa** → K **2.641**, Kv **61.55**, Cv **71.16** (cross-check 71.30, +0.2 %).
17. **What Cv means in use:** Q[gpm] = Cv √(Δp[psi]/SG). At 1 psi across the valve, full open passes ~370 gpm; at 50 % travel ~71 gpm (19 % of full flow at 45 % open area: a gate valve is a poor throttling valve).

### 4. Checkpoints (verified, OpenFOAM v1912 on 2 cores, 2026-12-06; Δp history 2026-12-07)

| Case | Cells | Iterations | Residual state | Δp taps | Δp valve | K | Kv [m³/h/√bar] | Cv [gpm/√psi] |
|---|---|---|---|---|---|---|---|---|
| pipe | 24 120 | 376 | converged (p 1e-7) | 439.5 Pa (hand 424.4, +3.6 %) | – | f 0.0185 (Haaland 0.0179) | – | – |
| open100 | 33 161 | 1500 (cap) | flat: p 9e-6, Uz 4.5e-5 | 633.0 Pa | 193.5 Pa | **0.0977** | **320.0** | **370.0** |
| open50 | 33 295 | 1500 (cap) | stalled: p 2.3e-3 | 5670.8 Pa | 5231.3 Pa | **2.641** (history 2.631–2.646) | **61.55** | **71.16** |

Re 99 219, V 1.9923 m/s, Q 3.9119 L/s in all three. Cv/Kv = 1.1561 in both valve rows.

**Comparison with published typical values.** Handbook tables (e.g. the Engineering ToolBox minor-loss table and Crane TP-410, which gives K = 8 f_T ≈ 0.15 for a 2 in full-open gate) list a gate valve at about **K ≈ 0.15 fully open** and **K ≈ 2.1 half closed**. These are cited as typical values; the pages block automated checks, so look them up yourself before you quote them.

| | CFD (this model) | Typical | Ratio |
|---|---|---|---|
| Full open | 0.098 | ~0.15 | 0.65 |
| 50 % travel / half closed | 2.64 | ~2.1 | 1.26 |

**Unverified:** the CfdOF solve itself (steps 1–7) was not run in the sandbox (CfdOF 1.37 needs OpenFOAM 2206+; the sandbox has v1912). The physics, BCs and numbers come from the script route, which writes the same kind of case. Expect your CfdOF numbers to be close but not identical: its mesh, schemes and default relaxation (U 0.7, p 0.3) differ. No mesh study was done on the valve (see discussion).

### 5. Discussion: why the numbers differ from the handbook

- **Full open is lower (0.098 vs ~0.15).** Our body is idealised: smooth round bore straight through, no seat rings, no seat pockets or body neck. Real valves lose energy in the recesses where the wedge seats. The 3 mm wedge intrusion (Day 5 design finding) adds a little loss and still doesn't reach 0.15.
- **50 % travel is higher (2.64 vs ~2.1).** Four reasons, biggest first:
  1. *"Half" is not the same thing.* 50 % travel of a disc that is 16 mm bigger than the bore leaves only **44.8 %** of the area open. Handbook "half closed" rows don't say how they define it.
  2. *Geometry.* A flat, square-edged disc and the M2 placeholder cavity, not a tapered wedge with guided seats. A quick bound for a sudden contraction then expansion with open-area ratio a = 0.448: K = (1/(Cc·a) − 1)². With no vena contracta (Cc = 1, Borda–Carnot) K = 1.52; with a sharp orifice (Cc ≈ 0.62) K = 6.8. CFD's 2.64 sits inside, at an effective Cc ≈ 0.85. That's plausible for a gate-shaped opening.
  3. *Coarse mesh.* 5 mm background, 2.5 mm at the walls: only **5 cells** across the 19.5 mm gap under the wedge, and the jet and its separation are resolved poorly. First-cell y+ ≈ 120 in the pipe (estimate from the friction factor), fine for wall functions there, but wall functions are crude on the wedge edge where the flow separates. **Exercise:** set `surf_level` to 2 in `valve-cfd-params.csv` (1.25 mm at the walls), re-run open50, and see how far K moves. If it moves more than a few %, the mesh is not converged and K needs a band.
  4. *Steady RANS on an unsteady wake.* The Δp history shows only ±0.29 %, so this is the smallest effect here.
- **The take-away for a report:** quote K = 2.6 ± (mesh band) for *this geometry*, state the simplifications, and say it is ~25 % above the handbook "half closed" value for the reasons above. Never adjust the model until it matches a handbook number.

### 6. Common errors and fixes (hit while building the answer key)

| What you see | Cause | Fix |
|---|---|---|
| Full-open K ≈ 0.32 instead of 0.098 | Δp_taps (633 Pa) used directly: 12 D of pipe friction (440 Pa) was left in. | Subtract the pipe baseline from the same mesh (step 15). |
| Kv and Cv half of the expected value | Flux read from the half model only. | Q = 2 × inlet flux for a half model with a symmetry plane. |
| Δp about 1000× too small (CfdOF probes, ParaView) | simpleFoam solves kinematic pressure p/ρ (m²/s²); CfdOF converts your outlet pressure to p/ρ too. | Multiply by ρ = 998.2. |
| Run stops at 1500 iterations, "not converged" | open100: Uy/Uz residuals flat just above 1e-5; open50: unsteady wake. | Check the Δp history (step 10). Don't keep raising the iteration cap. |
| `postProcess -func` or controlDict `functions` crash: `error in IOstream "sha1"` | Bug in the Debian OpenFOAM v1912 package. | The script reads the fields in Python (`tools/foamio.py`). On OpenFOAM 2206+ (CfdOF) probes work normally (unverified here). |
| K changes with the inlet velocity you type | Not at Re ≈ 10⁵ (it barely moves). If it does, the flow is not turbulent or the run is not settled. | Check Re > ~10⁴ and the Δp history. |
| Cv/Kv not 1.156 | Mixed units (litres, imperial gallons, kPa). | 1 m³/s = 15 850.3 **US** gpm; 1 psi = 6894.76 Pa. |

### 7. Outputs
- `results/valve-cv.csv` (all three cases: cells, iterations, residual, Q, Δp, K, Kv, Cv, Cv/Kv)
- `results/valve-open50-dp-history.csv`, `results/valve-open100-dp-history.csv` (K at every 20th iteration from 1500 to 1800)
- `tools/foam_valve.py` (mesh + solve + post), `tools/valve_dp_history.py` (Δp history), `valve-cfd-params.csv`
- `cases/valve-*/` are git-ignored

**Next:** [Day 7 — battery cold plate](day7-cold-plate.md)
