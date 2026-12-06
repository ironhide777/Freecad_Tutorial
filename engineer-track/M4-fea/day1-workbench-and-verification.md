# M4 · Day 1 — FEM workflow and verification

**Time:** ~2–3 h · **Output:** `cantilever.FCStd` built by hand, `results/verification.csv`.
**Study first:** [FEM tutorial](https://wiki.freecad.org/FEM_tutorial) (the whole GUI workflow on one page) · [FEM Install](https://wiki.freecad.org/FEM_Install) · [FEM Workbench](https://wiki.freecad.org/FEM_Workbench)

## The idea in one paragraph
Before you trust a contour plot, prove the toolchain on problems with a known answer. Today you build one cantilever by hand (the FreeCAD version of a Creo Simulate / Inventor Stress Analysis study), then run a script that checks five classic cases: static, thick cylinder, modal, buckling and thermal.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Beam length × width × height | 500 × 20 × 40 | mm | textbook test case (X = beam axis) |
| E, ν | 210 000 MPa, 0.3 | – | generic steel |
| Density | 7850 | kg/m³ | generic steel (needed for modal) |
| Tip force | 1000 | N | test case, −Z |
| Mesh | 5 mm max, 2nd order (tet10) | – | enough for < 0.5 % here (Day 2) |

**Hand calcs:**
- I = bh³/12 = 20 × 40³/12 = 106 667 mm⁴
- Tip deflection δ = FL³ / 3EI = **1.860 mm**
- σx at mid-span, top fibre = M·c / I = 1000 × 250 × 20 / 106 667 = **46.88 MPa**

### 2. Before you start
- Install check: `Edit → Preferences → FEM`. On the **CalculiX** tab the `ccx` binary path is filled in (bundled). On the **Gmsh** tab the `gmsh` path is filled in. See [FEM Preferences](https://wiki.freecad.org/FEM_Preferences).
- Units: `Edit → Preferences → General → Units` → **Standard (mm, kg, s, degree)**. Results then read in mm and MPa.
- New document, save it as `cantilever.FCStd` in `engineer-track/M4-fea/`.

### 3. Steps

1. **Geometry.** Part workbench → [Cube](https://wiki.freecad.org/Part_Box). In the Property view: Length `500`, Width `20`, Height `40`.
   - *You should see:* a box from (0, 0, 0) to (500, 20, 40).
2. **Analysis container.** Switch to the FEM workbench. `Model → New Analysis` ([FEM Analysis](https://wiki.freecad.org/FEM_Analysis)).
   - *You should see:* `Analysis` in the tree with a CalculiX solver inside. If there is no solver: `Solve → Solver CalculiX`.
   - Creo map: the Analysis is your "Study"; everything inside it belongs to this load case.
3. **Material.** `Model → Materials → Solid Material` ([Material solid](https://wiki.freecad.org/FEM_MaterialSolid)). Pick a steel card or type E `210000 MPa`, Poisson `0.3`, density `7850 kg/m^3`. Leave references empty (one body = whole body).
4. **Fixed end.** `Model → Mechanical Boundary Conditions and Loads → Fixed Boundary Condition` ([Fixed](https://wiki.freecad.org/FEM_ConstraintFixed)). Click the face at x = 0 → *Add* → OK.
   - *You should see:* hatch symbols on that face.
5. **Load.** `Model → Mechanical Boundary Conditions and Loads → Force Load` ([Force](https://wiki.freecad.org/FEM_ConstraintForce)). Select the face at x = 500. Force `1000 N`. *Direction*: click the button, then the **top** face (normal +Z). Tick *Reverse direction* so it points −Z.
   - *You should see:* arrows pointing down on the end face.
   - The force is spread over the face. 1000 N on the face, not per node.
6. **Mesh.** Select the Cube → `Mesh → Mesh From Shape by Gmsh` ([Gmsh mesh](https://wiki.freecad.org/FEM_MeshGmshFromShape)). *Max element size* `5 mm`, *Element order* **2nd**. *Apply*, then OK.
   - *You should see:* a mesh object in the Analysis and the node/element count in the dialog (about **28 000 nodes**; answer key 28 069).
7. **Solve.** Select the solver → `Solve → Run Solver` ([Solver run](https://wiki.freecad.org/FEM_SolverRun)). Or double-click the solver: *Write .inp file* → *Run CalculiX*.
   - *You should see:* `CalculiX finished without error` in the report view, and `CCX_Results` in the tree.
8. **Read the result.** Double-click `CCX_Results` ([Result show](https://wiki.freecad.org/FEM_ResultShow)).
   - *Abs displacement* max: **1.866 mm** (hand 1.860, +0.3 %).
   - *Stress xx*: probe the top face at x = 250. **46.8 MPa** (hand 46.88).
   - Don't read the max stress at the wall. That's Day 2.
9. **Optional: the modern post-processing.** `Results → Post Pipeline From Result` ([Post pipeline](https://wiki.freecad.org/FEM_PostPipelineFromResult)). Colour by *von Mises Stress*, add `Results → Warp Filter` ([Warp](https://wiki.freecad.org/FEM_PostFilterWarp)) to exaggerate the deflection.

> **Tip:** Never use 1st-order tets (tet4) for bending. They lock and give deflections 30–70 % too small. 2nd order (tet10) is the default for a reason.

### 4. Run the verification suite
In the FreeCAD Python console (`View → Panels → Python console`) or `freecadcmd` from a terminal:
```python
M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
exec(open(M4_DIR + r"\fem_verify.py").read())
```
Each case prints FEA, hand calc and % error, and the table lands in `results/verification.csv`. Run one case with `CASES = ['modal']` before the `exec`.

Read the code once. Each case is ~30 lines and is the same steps as your GUI build. That's the bridge to M7.

### 5. Checkpoints (verified on FreeCAD 1.1.4, CalculiX, tet10)

| Case | FEA | Hand | Error | Nodes |
|---|---|---|---|---|
| Cantilever tip deflection | 1.866 mm | 1.860 mm | +0.30 % | 28 069 |
| Cantilever σx mid-span top | 46.79 MPa | 46.88 MPa | −0.18 % | 28 069 |
| Thick ring 50/80, 10 MPa, hoop at bore (Lamé) | 22.84 MPa | 22.82 MPa | +0.10 % | 18 885 |
| Cantilever mode 1 | 67.01 Hz | 66.84 Hz | +0.25 % | 28 220 |
| Column 10 × 10 × 400, fixed-free (Euler) | 2701 N | 2699 N | +0.09 % | 8 642 |
| Pin fin Ø10 × 100, tip temperature | 329.9 K | 329.9 K | +0.01 % | 8 988 |

The solid deflects 0.3 % more than beam theory because it includes shear deformation. That's expected.

### 6. Common errors and fixes
| What you see | Cause | Fix |
|---|---|---|
| "CalculiX binary not found" | ccx path empty in preferences. | `Edit → Preferences → FEM → CalculiX`: point to the bundled `ccx` (Windows: `bin\ccx.exe` in the FreeCAD folder). |
| Deflection 30–70 % low | Element order 1st (tet4). | Gmsh dialog → *Element order* 2nd, re-mesh. |
| "nonpositive jacobian" | Curved tet10 inverted on thin walls. | Mesh property *High Order Optimize* = `Optimization`, re-mesh. |
| Load points up | *Reverse direction* not ticked. | Edit the Force (double-click), tick it. |
| No result after Run | Old results or a stale mesh. | `Results → Purge Results`, re-mesh, run again. |

### 7. Outputs
- `engineer-track/M4-fea/cantilever.FCStd` (un-solved set-up; purge results before committing)
- `results/verification.csv` (from `fem_verify.py`)

## Check
- [ ] Your GUI tip deflection matches 1.86 mm within 1 %
- [ ] All 5 script cases within 1 %. If one isn't, fix the install before going further.

**Next:** [Day 2](day2-mesh-convergence.md)
