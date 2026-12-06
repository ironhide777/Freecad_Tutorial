# M4 · Day 6 — Valve stem buckling (M2 valve)

**Time:** ~2–3 h · **Output:** `stem-buckling-mine.FCStd`, `results/stem-buckling.csv`, a table of Euler vs Johnson vs FEA, the stem safety factor.
**Study:** [Euler's critical load](https://en.wikipedia.org/wiki/Euler%27s_critical_load) · [Johnson's parabolic formula](https://en.wikipedia.org/wiki/Johnson%27s_parabolic_formula) · [CalculiX solver (buckling analysis)](https://wiki.freecad.org/FEM_SolverCalculiX) · [Displacement](https://wiki.freecad.org/FEM_ConstraintDisplacement)

## The idea in one paragraph
A linear buckling run gives a **factor**: critical load = factor × applied load. It is the FEA version of Euler, so it has Euler's blind spot: it ignores yield. A stocky stem fails by inelastic buckling first. Below the transition slenderness the **Johnson** formula governs, and FEA (like Euler) **over-predicts** the load. That is the main lesson of the day.

`fem_verify.py` case `buckling` already proved the toolchain: 10 × 10 × 400 fixed-free column, FEA 2701 N vs Euler π²EI/4L² = 2699 N (+0.09 %).

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Stem major diameter | 20 | mm | M2 `valve-params.csv` → `stem_d` |
| Thread | Tr20 × 4 (lead 4) | – | M2 `stem_pitch` |
| Thread **root** (minor) diameter `d_root` | 15.5 | mm | your thread standard (the minor diameter buckles, not the major) |
| Unsupported length `L` | 263 | mm | M2: `ch_h` + `gasket_t` + `bonnet_h` = 120 + 3 + 140 (stem nut to wedge, valve closed) |
| End fixity factor `K` | 0.7 | – | assumption: stem nut end fixed, wedge end pinned and guided |
| E, ν | 200 000 MPa, 0.3 | – | generic stem steel datasheet |
| Yield strength σy | **450 PLACEHOLDER** | MPa | your supplier certificate / licensed material spec |
| Design pressure p | **2 PLACEHOLDER** | MPa | same placeholder as the nozzle |
| Mean seat diameter | **56 PLACEHOLDER** | mm | `bore_d` + 6 |
| Seat friction factor | **0.3 PLACEHOLDER** | – | assumption |
| Packing friction | **1000 PLACEHOLDER** | N | assumption; get it from the packing supplier |
| Operator rim force | **400 PLACEHOLDER** | N | assumption |
| Handwheel diameter | 160 | mm | M2 `hw_d` |
| Thread mean diameter, flank half-angle, friction | 18 mm, 15°, **0.17 PLACEHOLDER** | – | thread geometry; friction is an assumption |

All of these are in [`stem-params.csv`](stem-params.csv). Licensed values (yield from a code table, a supplier friction factor) go in a `stem-params.local.csv` that git ignores.

**Thrust hand calc (write each term in your report):**
- Seat friction: p × π/4 × 56² × 0.3 = **1478 N**
- Stem ejection: p × π/4 × 20² = **628 N**
- Packing: **1000 N**
- Required closing thrust: **3106 N ≈ 3.1 kN**
- What an operator can push in (power-screw relation, collar friction ignored): rim torque 400 × 80 = 32.0 N·m → **14.2 kN**. The stem must survive this overload, not only the 3.1 kN.

**Column hand calc:**
- A = π·15.5²/4 = 188.7 mm², I = π·15.5⁴/64 = 2833 mm⁴, r = √(I/A) = 3.875 mm
- Slenderness KL/r = 0.7 × 263 / 3.875 = **47.5**
- Transition Cc = √(2π²E/σy) = **93.7**. KL/r < Cc, so **Johnson governs**.
- Euler, K = 0.7: π²EI/(KL)² = **165.0 kN** (exact fixed-pinned K = 0.6992: 165.4 kN)
- Johnson: σy·A·[1 − σy(KL/r)²/(4π²E)] = **74.0 kN**

### 2. Before you start
- Open FreeCAD 1.1.4, new document. Save it as `stem-buckling-mine.FCStd` in `engineer-track/M4-fea/`.
- Units: Edit → Preferences → General → Units → **Standard (mm, kg, s, degree)**.
- Open [`stem-params.csv`](stem-params.csv) next to FreeCAD.
- Workbenches: Part (geometry), then FEM.

### 3. Steps

1. **Geometry.** Part workbench → Part → Primitives → [Cylinder](https://wiki.freecad.org/Part_Cylinder). Properties: Radius `7.75`, Height `263`. It sits on the XY plane, axis +Z.
   - z = 0 is the **wedge** end. z = 263 is the **stem nut** end.
   - *You should see:* one solid with three faces (bottom Face3, top Face2, side Face1 in the answer key).
   - Why a plain cylinder: the threaded length is what buckles, and its stiffness is the root diameter. A model with the major diameter over-predicts Pcr by (20/15.5)⁴ ≈ 2.8×.
2. **Analysis.** Switch to FEM. `Model → New Analysis`. *You should see:* `Analysis` in the tree with a CalculiX solver inside it.
3. **Solver settings.** Select the CalculiX solver. In the Property view set:
   - *Analysis Type* = `buckling`
   - *Buckling Factors* = `1`
   - *You should see:* the solver label unchanged; the properties hold the values.
4. **Material.** `Model → Materials → Solid Material`. Pick a generic steel, or type E `200000 MPa`, Poisson `0.3`, density `7850 kg/m^3`. No reference needed (one body).
5. **Fixed end (stem nut).** `Model → Mechanical Boundary Conditions and Loads → Fixed Boundary Condition`. Click the **top** face (z = 263) → Add → OK.
   - *You should see:* hatch symbols on the top face.
6. **Pinned end (wedge).** `Model → Mechanical Boundary Conditions and Loads → Displacement Boundary Condition`. Select the **bottom** face (z = 0).
   - Displacement x: untick *Unspecified*, value `0 mm`. Displacement y: the same. Displacement z: leave *Unspecified* (free). Rotations: leave free.
   - *You should see:* arrows on the bottom face in X and Y only.
   - Fixing x and y over the whole face still lets the face rotate about X and Y, so it behaves as a pin. (Python: `xFree = False`, `yFree = False`, `zFree = True`.)
7. **Load.** `Model → Mechanical Boundary Conditions and Loads → Force Load`. Select the **bottom** face. Force `3106 N`. Direction: click *Direction* and pick the **top** face (its normal is +Z), so the force pushes the wedge end up into the stem. Leave *Reverse direction* off.
   - *You should see:* arrows on the bottom face pointing **into** the stem (+Z).
   - Wrong direction = tension. CalculiX then reports a **negative** factor. Flip *Reverse direction* and re-run.
8. **Mesh.** Select the Cylinder → `Mesh → Mesh From Shape by Gmsh`. *Max element size* `2.5 mm`, *Element order* `2nd`. Apply → OK. Then set the mesh property *High Order Optimize* = `Optimization`.
   - *You should see:* about **28 600 nodes** (answer key: 28 557).
9. **Solve.** Select the solver → `Solve → Run Solver` (or double-click the solver and press *Run*). About 10–20 s.
   - *You should see:* `CCX_Results` in the tree. The factor is in the `.dat` file (`ccx_dat_file` text object in the tree, or the solver working folder): `B U C K L I N G   F A C T O R   O U T P U T`, mode 1 ≈ **52.36**.
10. **Mode shape.** Double-click `CCX_Results` → Displacement → *Abs displacement*. Tick *Show* and raise the factor. *You should see:* a half-wave bow with its peak nearer the pinned end (fixed-pinned shape). The magnitude is arbitrary (eigenvector), only the shape matters.
11. **Mesh check.** Re-mesh at 4 mm and 1.5 mm and re-run. The factor should change < 1 %.
12. **Answer key (headless or Python console):**
    ```python
    M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
    SOLVE = True   # False = build and save stem-buckling.FCStd only
    exec(open(M4_DIR + r"\tools\make_stem_buckling.py").read())
    ```
    It prints the thrust terms, the column hand calcs, the FEA factor and the safety factors, and writes `results/stem-buckling.csv`.

### 4. Checkpoints (verified on FreeCAD 1.1.4, CalculiX, tet10)

| Check | FEA | Hand | Difference |
|---|---|---|---|
| Buckling factor, 2.5 mm mesh (28 557 nodes) | 52.36 → Pcr 162.6 kN | Euler K = 0.6992: 165.4 kN | −1.7 % |
| Mesh 4 mm / 2.5 mm / 1.5 mm | 52.66 / 52.36 / 52.24 | – | converged (0.2 % last step) |
| Johnson (σy 450 placeholder) | – | 74.0 kN | governs (KL/r 47.5 < Cc 93.7) |
| SF = 74.0 kN / 3.1 kN required | **23.8** | | |
| SF = 74.0 kN / 14.2 kN handwheel overload | **5.2** | | |
| SF if you trusted FEA only (162.6 / 14.2) | 11.4 | | **unconservative × 2.2** |

Why FEA is ~2 % under Euler: the solid includes shear deformation (Timoshenko correction ≈ −1.3 % at L/d = 17) and 3D end effects. Euler is a thin-beam limit. A 2 % gap here is physics, not error.

### 5. Common errors and fixes
| What you see | Cause | Fix |
|---|---|---|
| `ValueError: Values need to be unique` while loading results | You asked for 2 buckling factors. A round bar buckles in a **pair** of equal modes, the two factors print identical, and 1.1.4 can't build the result pipeline. Hit at 4 mm mesh in testing. | Set *Buckling Factors* = 1. The second mode is the same load in the other direction. |
| Negative buckling factor | Force pulls (tension). | Tick/untick *Reverse direction* on the Force. |
| Factor ≈ 2.8 × too high | Modelled the major diameter Ø20. | Use the root diameter for the threaded length. |
| Factor 4 × too low / too high vs your hand calc | Wrong end conditions (fixed-free is K = 2, pinned-pinned K = 1). | Check: Fixed at the nut, x/y only at the wedge. |
| Solver stops: rigid-body / singular matrix | Bottom face has no x/y restraint, or nothing fixed. | Re-check steps 5–6. |

### 6. Outputs
- `engineer-track/M4-fea/stem-buckling-mine.FCStd` (your build; commit the un-solved set-up)
- `results/stem-buckling.csv` (from the script) and your own `results/stem-buckling-report.md` (Day 8)
- `stem-buckling-solved.FCStd` is git-ignored (~30 MB). Re-solve it locally.

---

## Decide
Safety factor = min(Pcr) / thrust. Here Johnson governs, so SF = 5.2 against the 14 kN handwheel overload with the placeholder yield. If it were low, compare: bigger stem, a bonnet bushing (shorter unsupported L), a stem material with higher yield (moves Johnson up; Euler does not care), or lower packing friction.

> **Tip:** Creo Simulate and Inventor give the same "buckling load factor". Neither checks yield for you. Always put the slenderness and Cc next to the factor in your report.

## Check
- [ ] Table with all three methods and which one governs
- [ ] Safety factor stated with its assumptions (K, thrust terms, yield placeholder)

**Next:** [Day 7](day7-heatsink-thermal.md)
