# M5 · Day 7 — Battery cold plate: coolant ΔT, pressure drop and wall temperature

**Time:** ~3–4 h (script solve ~1 min on 2 cores; CfdOF solve a few minutes) · **Output:** `cold-plate-mine.FCStd`, `results/coldplate.csv`, a temperature picture of the channel floor, and a one-paragraph decision on flow rate.
**Study:** [Hydraulic diameter](https://en.wikipedia.org/wiki/Hydraulic_diameter) · [Nusselt number](https://en.wikipedia.org/wiki/Nusselt_number) · [Specific heat capacity](https://en.wikipedia.org/wiki/Specific_heat_capacity) · [Conjugate heat transfer](https://en.wikipedia.org/wiki/Conjugate_convective_heat_transfer) · [Laminar fRe for non-circular ducts (Muzychka & Yovanovich; rectangular-duct table from Shah & London)](https://www.mhtlab.uwaterloo.ca/pdf_papers/mhtl02-11.pdf) · [OpenFOAM boundaries (CFD Direct)](https://doc.cfd.direct/openfoam/user-guide-v12/boundaries) · [CfdOF on GitHub](https://github.com/jaheyns/CfdOF)

## The idea in one paragraph
An EV cold plate is an aluminium plate with coolant channels under the cells. Two numbers decide it: how hot the coolant gets (that is just an energy balance, Q = ṁ·cp·ΔT, and the CFD must hit it to 0.1 %), and how hot the **wall** gets (that needs CFD, because the flow here is laminar and still thermally developing at the outlet). A third number, pressure drop, sizes the pump. Today you model **one of four channels, half of it** (symmetry at the channel centre), put the heat in as a uniform flux on the channel floor, and check the result against two hand numbers. The model is **fluid only**: no aluminium, no conjugate heat transfer (CHT). Say that next to every wall temperature you report.

> **Creo / Inventor map:** this is the Creo Flow Analysis / Inventor CFD (Autodesk CFD) "internal flow + heat source on a wall" set-up. The physics and the checks are the same; CfdOF just shows you the OpenFOAM files underneath.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Channels | 4 straight, parallel | – | **PLACEHOLDER** design choice |
| Channel section w × h | 6 × 3 (aspect h/w = 0.5) | mm | **PLACEHOLDER** design choice |
| Heated length L | 250 | mm | **PLACEHOLDER** = module length under the cells |
| Plate (picture only) | 250 × 60 × 6, pitch 15, channel floor 1.5 above the bottom | mm | **PLACEHOLDER** |
| Total coolant flow | 0.5 | L/min | **PLACEHOLDER** pump / system spec |
| Total heat load | 200 | W | **PLACEHOLDER** cell heat at your duty cycle (cell datasheet / pack model) |
| Inlet temperature | 25 | °C | **PLACEHOLDER** chiller set-point |
| Water ρ, μ, cp, Pr at 25 °C | 997, 8.9e-4, 4180, 6.13 (k = 0.607 W/mK) | kg/m³, Pa·s, J/kgK, – | any water table (a water–glycol mix needs its own datasheet values) |
| Cell temperature limit | **PLACEHOLDER** | °C | cell datasheet (not used in the solve; used in *Decide*) |

All in [`cold-plate-params.csv`](cold-plate-params.csv). Change a value there and both scripts follow.

**Hand calcs (per channel):**
- Area A = 6 × 3 = 18 mm², wetted perimeter P = 18 mm → **Dh = 4A/P = 4.00 mm**
- Flow per channel = 0.5 / 4 = 0.125 L/min = 2.083e-6 m³/s → **U = 0.1157 m/s**, ṁ = ρ·V̇ = **2.077e-3 kg/s**
- **Re = ρUDh/μ = 518.6** → laminar (well below ~2300)
- Heat per channel Q = 200 / 4 = 50 W on the floor (6 × 250 mm) → **q = 33 333 W/m²**
- **Outlet bulk ΔT = Q / (ṁ·cp) = 50 / (2.077e-3 × 4180) = 5.759 K** → outlet 30.76 °C
- Developed friction: rectangular duct, aspect 0.5, **Darcy f·Re = 62.19** (Shah & London 1978, textbook; the linked Muzychka & Yovanovich paper tabulates Fanning fRe 15.55 at aspect 0.50, × 4 = 62.2; the script also sums the exact Fourier series: 62.192) → f = 0.1199 → **dp/dx = f/Dh · ½ρU² = 200.2 Pa/m**
- Entrance lengths: hydrodynamic ≈ 0.05·Re·Dh = **104 mm** (so measure dp/dx from 150 to 240 mm); thermal ≈ 0.05·Re·Pr·Dh = **636 mm** > 250 mm, so the flow is **thermally developing all the way**. That is why there is no simple hand value for the wall temperature.

**Half model.** The channel is mirror-symmetric about its centre plane (y = w/2). Model 3 × 3 × 250 mm. It carries **half the flow (1.042e-6 m³/s) and half the heat (25 W)**; the flux stays **33 333 W/m²** because the floor area halves too. Do not halve the flux.

**What "fluid only" leaves out.** In the real plate the heat goes into the aluminium first and spreads to the side walls and the lid, so the wetted area that carries heat is 18 mm per channel, not 6. The fluid-only floor temperature is therefore **pessimistic**. A CHT model (solid + fluid, `chtMultiRegionFoam`) is the next step; CfdOF's case writer does not offer a CHT solver (it picks simpleFoam, pimpleFoam, buoyantSimpleFoam, buoyantPimpleFoam, interFoam and similar), so that step is plain OpenFOAM.

### 2. Before you start
- Day 1 done (CfdOF dependency checker clean), Day 2 done (you know the CfdOF boundary dialog).
- `File → New`, save as `M5-cfd/cold-plate-mine.FCStd`.
- Units: `Edit → Preferences → General → Units` = *Standard (mm, kg, s, degree)*. Type temperatures with the unit (`298.15 K`).
- Optional: run the geometry answer key first and look at it (`Macro → Macros…` → [Std DlgMacroExecute](https://wiki.freecad.org/Std_DlgMacroExecute), or the [Python console](https://wiki.freecad.org/Python_console)):
  ```python
  M5_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M5-cfd"
  exec(open(M5_DIR + r"\tools\make_coldplate.py").read())
  ```
  *You should see:* `cold-plate.FCStd` with `Plate` (72.000 cm³, one valid solid), `Channel1..4`, `Fluid_1ch` (4.5000 cm³) and `Fluid_half` (2.2500 cm³); `geometry/coldplate-channel.step` written. (Verified headless on FreeCAD 1.1.4.)

### 3. Steps (CfdOF GUI)

1. **Fluid body.** Switch to [Part](https://wiki.freecad.org/Part_Workbench). `Part → Primitives → Cube` ([Part Box](https://wiki.freecad.org/Part_Box)). In the *Property* view: *Length* `250 mm` (x), *Width* `6 mm` (y), *Height* `3 mm` (z). Rename it `Channel`.
   - *You should see:* a thin bar along +X. Click faces and read the status bar (verified on 1.1.4 with `make_coldplate.py`):
     **Face1** x = 0 (inlet, 18 mm²) · **Face2** x = 250 (outlet) · **Face3** y = 0 and **Face4** y = 6 (side walls, 750 mm²) · **Face5** z = 0 (**floor, heated**, 1500 mm²) · **Face6** z = 3 (lid).
   - We model the **full** channel in CfdOF (no symmetry face to cut). It costs 2× cells and saves a Part Cut. The half version is `Fluid_half` in the answer key if you want it (Face4 = symmetry, *Constraint → Symmetry*).
   - Want the plate too? `Part → Primitives → Cube` 250 × 60 × 6, four channel cubes, then `Part → Boolean → Cut` ([Part Cut](https://wiki.freecad.org/Part_Cut)). The plate is not meshed today.
2. **Analysis container.** Switch to **CfdOF**. `CfdOF → Analysis container`.
   - *You should see:* `CfdAnalysis` with `PhysicsModel`, `FluidProperties`, `InitialiseFields`, `CfdSolver`.
3. **Physics.** Double-click `PhysicsModel` (`CfdOF → Select models`). *Time*: **Steady**. *Flow*: **untick Isothermal** (this switches on the energy equation; CfdOF then writes `buoyantSimpleFoam` on OpenCFD/ESI builds, `foamRun -solver fluid` on Foundation ≥ 11 — from the CfdOF source). *Phase*: **Single phase**. *Viscous*: **Laminar**. *Gravity (X,Y,Z)*: **`0, 0, 0`** — the CfdOF default is (0, −9.81, 0), which here points across the channel and adds buoyant secondary flow the hand calc doesn't have. *OK*.
4. **Fluid.** Double-click `FluidProperties`. Leave *Compressible* **unticked**. *Predefined fluid library*: **Water** (the *WaterIncompressible* card: temperature-dependent polynomials for density, cp, viscosity, conductivity). *OK*.
   - At 25 °C the card gives ρ 996.6, cp 4182, μ 8.92e-4, k 0.605 (Pr 6.16): within 0.3 % of our table values. **But** μ falls to 3.9e-4 at 77 °C, so near the hot floor CfdOF's water is thinner than the script's constant-property water. Expect a slightly lower Δp and wall temperature than the checkpoints below. To match the script exactly, type single constants in the polynomial fields (`997`, `4180`, `8.9e-4`, `0.607`) — *unverified*: the case writer checks polynomial coefficients; one coefficient should pass.
5. **Inlet.** `CfdOF → Fluid boundary`. *Boundary face list*: click **Face1** → *Add*. Label `inlet`. *Boundary* **Inlet**, *Sub-type* **Volumetric flow rate**, *Volume flow rate* `2.0833e-6 m^3/s` (= 0.125 L/min, one full channel). *Thermal* tab: *Type* **Fixed temperature**, *Temperature* `298.15 K`. *OK*.
6. **Outlet.** `CfdOF → Fluid boundary`, **Face2** → *Add*. Label `outlet`. **Outlet**, **Static pressure**, *Pressure* `0 Pa`. (Thermal: leave the default; an outlet takes the temperature that flows out.) *OK*.
7. **Heated floor.** `CfdOF → Fluid boundary`, **Face5** → *Add*. Label `heatedFloor`. **Wall**, **No-slip (viscous)**. *Thermal* tab: *Type* **Fixed heat flux**, *Heat flux* `33333 W/m^2`. *OK*.
   - Same thing another way: *Type* **Fixed total power**, *Power* `50 W`. Use one, not both. On the half body it would be 25 W.
8. **Other walls.** `CfdOF → Fluid boundary`, **Face3, Face4, Face6** → *Add*. Label `adiabaticWall`. **Wall**, **No-slip (viscous)**, *Thermal* **Adiabatic**. Tick *Use as default boundary condition for unselected faces*. *OK*.
   - *You should see:* four boundary objects; all six faces used once.
9. **Initialise.** Double-click `InitialiseFields`. *Velocity*: **Specify values (X,Y,Z)** `0.1157, 0, 0 m/s` (or leave *Potential flow*). *Pressure*: **Use value from boundary** → `outlet`. *Thermal → Temperature*: `298.15 K` (or *Use value from boundary* → `inlet`). *OK*.
10. **Mesh.** Select `Channel` → `CfdOF → CFD mesh`. *Mesh utility* **cfMesh**, *Base element size* `0.5 mm` for a first look. **Write mesh case** → **Run mesher** → **Check Mesh**.
    - *You should see:* roughly 12 × 6 × 500 = **36 000 cells** (estimate, not run in the sandbox), *Mesh OK*.
    - 0.5 mm puts only 6 cells over the 3 mm depth. The script's 6-cells-per-half-width run (same cell size) reads **f·Re 5.8 % low**. For the checkpoint numbers use `0.25 mm` (~288 000 cells, still minutes on a desktop) — see the mesh study in §4.
11. **Solver settings.** Select `CfdSolver`. *Max Iterations* `2000`, *Convergence Tol* `1e-5` (the script converged in 223 iterations to 1e-6…1e-7).
12. **Write and run.** Double-click `CfdSolver` (`CfdOF → Solver job control`). **Write**, then **Run**.
    - *You should see:* residuals for Ux, Uy, Uz, p_rgh **and h** (enthalpy) falling. If `h` is missing, *Isothermal* is still ticked (step 3).
13. **Outlet bulk temperature (ParaView).** Press the **ParaView** button (in *Results*). *Apply*. Then:
    - `Filters → Alphabetical → Slice`: *Normal* `1, 0, 0`, *Origin* `0.2499, 0, 0` (metres) → *Apply*.
    - `Filters → Alphabetical → Calculator`, *Attribute Type* Cell Data, expression `U_X*T`, name `UT` → *Apply*.
    - `Filters → Alphabetical → Integrate Variables` → *Apply*. Bulk T = ∫UT dA / ∫U_X dA.
    - *You should see:* **≈ 303.91 K (30.76 °C), ΔT ≈ 5.76 K**. Off by more than ~1 %? Check the flux value, the face, and that only one heat boundary is on the floor.
14. **Pressure drop.** `Filters → Data Analysis → Plot Over Line` from `(0, 0.003, 0.0015)` to `(0.25, 0.003, 0.0015)` (channel centre line). Read `p` at x = 0.15 and 0.24 m → dp/dx. The buoyant solver works in Pa, but CfdOF may add a reference pressure, so use **differences** only (inlet minus outlet ≈ 57 Pa for one channel). Compare with **200.2 Pa/m**.
15. **Wall temperature.** `Filters → Alphabetical → Extract Block` → tick the `heatedFloor` patch → colour by `T`. Read the range in the colour legend (or the *Information* tab).
    - *You should see:* the floor hottest at the **outlet end, in the corners where the floor meets the side walls** (slowest fluid). Max ≈ **354.5 K (81.4 °C)** with constant properties; a few kelvin lower with the temperature-dependent water card. Save the picture as `results/day7-floor-temperature.png` (`File → Save Screenshot`).

Steps 4–15 on the user's OpenFOAM build (blueCFD-Core / OpenFOAM v2206+) are **not run in the sandbox** (the sandbox OpenFOAM v1912 is older than CfdOF accepts). The numbers to aim for come from the script route below, which uses the same solver family, BCs and fluid.

### 3b. Script route (answer key, verified)
From an OpenFOAM terminal (WSL, blueCFD-Core shell, or Linux) in `M5-cfd/`:
```bash
python3 tools/foam_coldplate.py            # blockMesh + buoyantSimpleFoam (2 cores) + Python post, ~1 min
python3 tools/foam_coldplate.py --study    # also the 6x6 and 18x18 cross-section meshes (~5 min)
python3 tools/foam_coldplate.py --post     # re-read an existing run only
```
- **Mesh:** `blockMesh`, half channel 3 × 3 × 250 mm, 12 × 12 × 250 = **36 000** hex cells, *Mesh OK* (non-orthogonality 0).
- **Solver:** `buoyantSimpleFoam` with `rhoConst` / `hConst` / `const` transport (constant ρ, cp, μ, Pr) and **g = (0 0 0)**: forced convection with an energy equation. Laminar. Second-order `linearUpwind` convection.
- **BCs:** inlet fixed velocity 0.1157 m/s, 298.15 K; outlet `p_rgh` 1e5 Pa, `inletOutlet` for U and T; floor `externalWallHeatFluxTemperature` (*mode flux*, q 33 333 W/m², *kappaMethod fluidThermo*); side wall and lid no-slip, adiabatic; centre plane `symmetry`.
- **Post** is pure Python (`tools/foamio.py`): mass-weighted bulk T on the outlet patch, area-averaged `p` on the planes x = 150 and 240 mm, floor face temperatures. (OpenFOAM function objects crash in the sandbox's v1912 build; newer versions don't need this, but the Python numbers are the reference.)
- **Writes** `results/coldplate.csv`. Run folder `cases/coldplate/` (git-ignored).

### 4. Checkpoints (verified: OpenFOAM v1912, 36 000 cells, 223 iterations, all residuals < 1e-7)

| Quantity | CFD | Hand / reference | Error |
|---|---|---|---|
| Mass flow per channel | 2.0771e-3 kg/s (inlet = outlet) | 2.0771e-3 | 0.00 % |
| Outlet bulk temperature | **30.759 °C** | 30.759 °C | – |
| Bulk ΔT | **5.759 K** | Q/(ṁcp) **5.759 K** | −0.00 % |
| Heat picked up | 50.00 W | 50 W | −0.00 % |
| Developed dp/dx (150–240 mm) | **198.0 Pa/m** | 200.2 Pa/m | −1.09 % |
| Darcy f·Re | **61.51** | 62.19 (Shah & London; exact series 62.192) | −1.09 % |
| Inlet–outlet Δp, one channel | 57.3 Pa | 50.0 Pa developed-only | entrance adds 7.3 Pa ≈ 1.1 × ½ρU² |
| Max floor temperature | **81.38 °C** | – (fluid only) | at x = 249.5 mm, floor/side-wall corner |
| Mean floor temperature | 60.75 °C | – | |
| Floor T at outlet end: row mean / channel centre | 73.56 / 68.76 °C | – | |
| Local h, Nu at outlet end (row mean) | 779 W/m²K, Nu 5.13 | – | developing; Nu still falling |

**Mesh study** (`--study`, same nx = 250; verified):

| Cross-section cells (half) | Cells | f·Re | Error | Max floor T | Bulk ΔT |
|---|---|---|---|---|---|
| 6 × 6 | 9 000 | 58.59 | −5.79 % | 79.77 °C | 5.759 K |
| 12 × 12 (baseline) | 36 000 | 61.51 | −1.09 % | 81.38 °C | 5.759 K |
| 18 × 18 | 81 000 | 62.10 | −0.15 % | 81.70 °C | 5.759 K |

- Richardson extrapolation of the max floor temperature (p = 2, two finest meshes): **81.96 °C**. The baseline is 0.6 K below it; quote **≈ 82 °C**.
- **ΔT does not depend on the mesh at all.** It is a conservation law; if it is off, a boundary condition is wrong, not the mesh.
- The wall-temperature peak sits in a corner, so it is the slowest number to converge. The pressure gradient converges fast once there are ≥ 12 cells across.

### 5. Common errors and fixes
| What you see | Cause | Fix |
|---|---|---|
| ΔT exactly 2× or ½ the hand value | Half model with full heat (or full flow), or flux halved as well as area. | Half model: half flow, half power, **same** flux. The script compares 2 × half-model mass flow with the per-channel ṁ. |
| ΔT 3× too big | Heat flux put on floor **and** side walls / lid. | Only the floor gets the flux; everything else *Adiabatic*. |
| No `h` residual, T stays at 298.15 K | *Isothermal* still ticked in `PhysicsModel`. | Untick it (step 3); re-*Write* the case. |
| Velocity swirls across the channel, wall T a bit lower than expected | Default gravity (0, −9.81, 0) left on: buoyancy-driven secondary flow. | *Gravity* `0, 0, 0` for the forced-convection check. Turn it on later only with the real orientation of the plate. |
| f·Re 5–6 % low | Only 6 cells over the depth (0.5 mm base size). **Hit in the mesh study.** | 0.25 mm base size, or boundary layers. |
| dp/dx too high | Pressure planes inside the entrance region (< ~104 mm). At 1 L/min the entrance is ~207 mm and the 150–240 mm window reads f·Re +2.6 % (**hit** in the flow study). | Window after 0.05·Re·Dh, or a longer channel for the check. |
| `error in IOstream "sha1"` from postProcess / functions | Function objects broken in the Debian apt OpenFOAM v1912 used in the sandbox. | The script never uses them; it post-processes in Python. Not an issue on blueCFD / v2206+. |
| `mpirun` refuses to start 2 ranks | Fewer free slots than ranks (another job running). | The script passes `--oversubscribe`; or `--np 1`. |

### 6. Outputs
- `cold-plate-mine.FCStd` (your CfdOF set-up, un-solved; commit it). Answer key: `cold-plate.FCStd` + `geometry/coldplate-channel.step` from `tools/make_coldplate.py`.
- `results/coldplate.csv` (script; checkpoints + mesh study), `results/day7-floor-temperature.png` (your ParaView picture).
- `cases/coldplate*/` is git-ignored. Re-run the script to get it back.

---

## Decide
- **Coolant ΔT is not the problem.** 5.8 K across the plate at 0.5 L/min. Pump power is tiny: ~57 Pa per channel (straight channels only; manifolds, fittings and the rest of the loop add more — get those from the loop layout).
- **Wall superheat is the problem.** Fluid-only, the floor reaches ~82 °C at the outlet corners: ~51 K above the outlet coolant. That is mostly laminar film resistance (h ≈ 780 W/m²K with all the heat through 6 mm of floor).
- **Flow study (verified extra run, 1.0 L/min, not stored in the CSV):** ΔT halves to 2.88 K, max floor T drops to **70.4 °C (−11 K)**, Δp rises to **129.6 Pa (×2.3)**. Doubling the flow buys less than you'd hope, because laminar h only rises with the thinner developing boundary layer.
- **Placeholder decision:** don't buy the extra flow yet. Run the CHT version first (heat spreading into the side walls and lid triples the wetted heated area), then compare the cell-side temperature with the **cell datasheet limit (PLACEHOLDER)**. If it is still too hot: more, narrower channels or internal fins before more pump.

> **Tip:** Report every cold-plate temperature with three labels: *fluid only / CHT*, *constant / temperature-dependent properties*, and the mesh. The same "81 °C" can mean very different things.

## Check
- [ ] Bulk ΔT within 0.5 % of Q/(ṁcp) (script: 0.00 %)
- [ ] f·Re within 2 % of 62.19 on your finest mesh (script: −1.09 % at 12 × 12, −0.15 % at 18 × 18)
- [ ] Max floor temperature quoted with "fluid only, no CHT" and the mesh used
- [ ] Flow-rate decision written with its placeholders named

**Next:** [Day 8](day8-report-and-publish.md)
