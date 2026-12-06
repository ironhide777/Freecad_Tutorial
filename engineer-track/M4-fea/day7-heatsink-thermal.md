# M4 · Day 7 — Pin-fin heatsink (steady-state thermal)

**Time:** ~3 h · **Output:** `heatsink-mine.FCStd`, `results/heatsink.csv`, base temperature vs fin height, fin efficiency vs the fin equation, the h ± 30 % band.
**Study:** [Fin (extended surface)](https://en.wikipedia.org/wiki/Fin_(extended_surface)) · [Temperature](https://wiki.freecad.org/FEM_ConstraintTemperature) · [Heat flux / convection](https://wiki.freecad.org/FEM_ConstraintHeatflux) · [Initial temperature](https://wiki.freecad.org/FEM_ConstraintInitialTemperature) · [CalculiX solver](https://wiki.freecad.org/FEM_SolverCalculiX)

## Verify first
`fem_verify.py` case `fin`: steel pin fin Ø10 × 100, k = 50 W/mK, h = 25 W/m²K, base 100 °C, air 20 °C, adiabatic tip. Tip temperature θ_tip = θ_b / cosh(mL) → **329.9 K** both ways (+0.01 %).
Solver settings that matter: analysis type **thermomech**, *ThermoMech Type* = **pure heat transfer**, *ThermoMech Steady State* ticked. The material needs thermal conductivity, specific heat and expansion (CalculiX wants all three even for pure heat transfer).

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Base | 60 × 60 × 5 | mm | design choice (PLACEHOLDER) |
| Pins | 6 × 6, Ø4, pitch 10 | mm | design choice |
| Pin height | 25 (study 15 / 35) | mm | design choice |
| Power | **5 PLACEHOLDER** | W | your component's dissipation (datasheet) |
| Heat-input patch | 10 × 10, base centre | mm | component footprint (datasheet) |
| Film coefficient h | **40 PLACEHOLDER** | W/m²K | assumption: light fan (natural convection ≈ 5–10). M5 CFD checks it. |
| Ambient | 25 | °C | assumption |
| k, cp, ρ (Al 6061-T6) | 167, 896, 2700 | W/mK, J/kgK, kg/m³ | material datasheet |
| Expansion α | 23.6 | µm/mK | datasheet (CalculiX needs it, unused here) |

All in [`heatsink-params.csv`](heatsink-params.csv).

**Model a quarter.** x = 0 and y = 0 are symmetry planes. The quarter is 30 × 30 × 5 with 3 × 3 pins at x, y = 5, 15, 25. It takes **1.25 W** on a **5 × 5** patch at the corner (0, 0) of the underside.
- Heat flux on the patch: 1.25 W / 25 mm² = 0.05 W/mm² = **50 000 W/m²**.
- In pure heat transfer a symmetry plane is a face with **no** boundary condition (adiabatic). The underside is adiabatic too: the component sits there and all heat enters through the patch.

**Hand calcs (fin equation):**
- m = √(hP/kA) = √(4h/kD) = √(4 × 40 / (167 × 0.004)) = 15.5 1/m
- Corrected length Lc = H + D/4 = 26 mm (convecting tip); mLc = 0.40
- Fin efficiency η = tanh(mLc)/(mLc) = **0.949**
- Lumped base temperature: θ_b = Q / [h (A_base + N η A_fin)] → T_b = **33.1 °C** (no spreading resistance)

### 2. Before you start
- New document, save as `heatsink-mine.FCStd` in `engineer-track/M4-fea/`.
- Units: Edit → Preferences → General → Units → **Standard (mm, kg, s, degree)**. Type temperatures with their unit, e.g. `298.15 K`.
- Add a Spreadsheet (M1 skill) with `pin_h = 25` so the height study is one edit.

### 3. Steps

1. **Base.** Part Design → `Part Design → Create body`. Sketch on XY: rectangle from (0, 0) to (30, 30). [Pad](https://wiki.freecad.org/PartDesign_Pad) 5 mm.
   - *You should see:* a 30 × 30 × 5 plate with one corner at the origin.
2. **Pins.** Sketch on the top face: 9 circles Ø4 at x, y ∈ {5, 15, 25}. Pad `=Spreadsheet.pin_h`.
   - *You should see:* 3 × 3 pins. The pins at x = 5 and y = 5 are 5 mm from the symmetry planes, i.e. half a pitch: the mirror image makes the full 6 × 6 array.
3. **Heat-input patch (imprint a face).** The heat must go into a 5 × 5 face, so the underside must be split.
   - Part workbench → `Part → Primitives → Plane`: Length 5, Width 5, at the origin (on z = 0).
   - Select the Body, then the Plane → `Part → Split → Boolean Fragments`. Then `Part → Compound → Explode Compound` and use the **solid** child from here on.
   - *You should see:* the underside shows a 5 × 5 face at the corner, separate from the rest.
   - The answer key does the same with `shape.generalFuse([patch])` and keeps `Solids[0]`.
4. **Analysis.** FEM workbench → `Model → New Analysis`.
5. **Solver.** Select CalculiX. *Analysis Type* = `thermomech`, *ThermoMech Type* = `pure heat transfer`, *ThermoMech Steady State* = `true`.
6. **Material.** `Model → Materials → Solid Material`. Pick an aluminium 6061 card, or type: thermal conductivity `167 W/m/K`, specific heat `896 J/kg/K`, expansion `23.6 µm/m/K`, density `2700 kg/m^3`, E `68900 MPa`, ν `0.33`.
7. **Initial temperature.** `Model → Thermal Boundary Conditions and Loads → Initial Temperature`: `298.15 K`. (Steady state still needs a start value.)
8. **Heat input.** `Model → Thermal Boundary Conditions and Loads → Heat Flux Load`. Select the 5 × 5 patch face. *Constraint Type* = `DFlux`, *DFlux* = `50000 W/m^2`.
   - *You should see:* one face highlighted on the underside.
9. **Convection.** Another `Heat Flux Load`. Select **every air-side face**: base top, the two outer sides (x = 30, y = 30), and the side + tip of all 9 pins (21 faces). *Constraint Type* = `Convection`, *Film Coefficient* = `40 W/m^2/K`, *Ambient Temperature* = `298.15 K`.
   - Do **not** select the two symmetry faces or the underside.
   - *You should see:* 21 references in the list. Faster: box-select the whole top in a top view, then remove what doesn't belong.
10. **Mesh.** `Mesh → Mesh From Shape by Gmsh`: *Max element size* `2 mm`, *Element order* `2nd`. Property *High Order Optimize* = `Optimization`.
    - *You should see:* about **35 500 nodes**. Gmsh refines the Ø4 pins by curvature on its own.
11. **Solve.** `Solve → Run Solver`. A few seconds.
12. **Read the result.** Double-click `CCX_Results` → *Temperature*. Or `Results → Post Pipeline From Result`, colour by Temperature.
    - *You should see:* hottest at the patch corner, **35.1 °C (308.2 K)**; temperature falls off towards the outer pins and the pin tips.
13. **Energy balance.** Heat out = h ∫(T − T∞) dA over the convection faces must equal 1.25 W. The GUI doesn't sum this for you. The script does it (step 15). Rough GUI check: mean surface ΔT ≈ 1.25 / (h × convecting area).
14. **Study.** Change `pin_h` to 15 and 35, recompute, re-mesh, re-run. Then put h back to 25 mm and run h = 28 and 52 (−/+ 30 %).
15. **Answer key:**
    ```python
    M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
    SOLVE = True                 # False = build and save heatsink.FCStd only
    # CASES = ["base"]           # or any of base, H15, H35, h-30, h+30
    exec(open(M4_DIR + r"\tools\make_heatsink.py").read())
    ```
    It solves all five cases (about 2 minutes), integrates the heat leaving every convecting face, finds the fin efficiency of the pin nearest the source and writes `results/heatsink.csv`.

### 4. Checkpoints (verified on FreeCAD 1.1.4, CalculiX, tet10)

| Case | Nodes | T max | T patch mean | T base, lumped hand | η fin FEA | η fin hand | Mass (full) |
|---|---|---|---|---|---|---|---|
| H 25, h 40 (baseline) | 35 507 | **35.07 °C** | 34.72 °C | 33.06 °C | **0.9485** | **0.9493** | 79.1 g |
| H 15 | 27 076 | 37.95 | 37.60 | 35.93 | 0.9795 | 0.9801 | 66.9 g |
| H 35 | 45 302 | 33.54 | 33.19 | 31.53 | 0.9069 | 0.9079 | 91.4 g |
| h 28 (−30 %) | 35 446 | 38.40 | 38.05 | 36.39 | 0.9632 | 0.9639 | 79.1 g |
| h 52 (+30 %) | 35 494 | 33.27 | 32.93 | 31.26 | 0.9342 | 0.9353 | 79.1 g |

- **Fin efficiency:** FEA vs tanh(mLc)/(mLc) within **0.1 %** in every case. η_FEA = fin heat / (h × fin area × root ΔT), root ΔT = mean of the nodes on the root circle.
- **Energy balance:** convected 1.2425 W vs 1.25 W in (−0.6 %). The script integrates over flat mesh facets, and their area is 0.62 % less than the true curved area. So the solver balance itself is exact; the gap is the post-processing.
- **Mesh:** 3 mm mesh gives T max 35.07, T patch 34.71 °C. Converged.
- **Hand vs FEA base temperature:** FEA patch is ~1.7 K hotter than the lumped hand calc. That is the spreading resistance from a 10 × 10 source into a 60 × 60 base. The fin equation can't see it; FEA can.

### 5. Common errors and fixes
| What you see | Cause | Fix |
|---|---|---|
| CalculiX error about missing material data | Thermal analysis without specific heat or expansion in the card. | Fill conductivity, specific heat **and** expansion. |
| Everything sits at the initial temperature | Steady state off, or analysis type left at `static`. | `thermomech` + `pure heat transfer` + steady state. |
| Temperature far too high, rising with every refinement | No convection face, or the heat flux type left as convection. | Check both Heat Flux Load objects: one `DFlux`, one `Convection`. |
| Heat goes in over the whole underside | Patch not imprinted, so DFlux went on the full face. | Step 3: split the underside first. 4 × too much power if you miss it. |
| Results 4 × too hot | Full 5 W put on the quarter model. | Quarter model = 1.25 W = 50 000 W/m² on 5 × 5. |
| Headless post-processing takes minutes | `FemMesh.Nodes` rebuilds the whole node dict each call. | Read it once into a variable (the script does). |

### 6. Outputs
- `heatsink-mine.FCStd` (your build, un-solved, commit it)
- `results/heatsink.csv` (script), a plot `results/heatsink-study.png` (T max vs pin height, with the h ± 30 % band)
- `heatsink-solved.FCStd` is git-ignored. Re-solve locally.

---

## Decide
- 15 → 25 mm pins: −2.9 K for +12 g. 25 → 35 mm: −1.5 K for +12 g. The fins are already ~95 % efficient, so extra height buys less each time.
- The h ± 30 % band at 25 mm is 33.3–38.4 °C. **That band is wider than the whole 25 → 35 mm gain.** h is the biggest uncertainty here, not the mesh and not the fin height.
- Placeholder decision: keep 25 mm pins and get h measured (M5 CFD) before adding mass.

> **Tip:** Inventor Nastran / Creo Simulate thermal give the same answer with the same h. The tool doesn't know h either. Always state the h you assumed next to the temperature.

## Check
- [ ] Fin case within 1 %, energy balance closes (with the facet-area note)
- [ ] Design study plotted, choice made with its h assumption stated

**Next:** [Day 8](day8-report-publish.md)
