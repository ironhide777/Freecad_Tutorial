# M4 · Day 3 — Shell + nozzle: geometry, symmetry and loads

**Time:** ~3 h · **Output:** `nozzle-mine.FCStd` built by you, solved, and compared with `nozzle.FCStd` (the answer key).
**Study:** [Cylinder stress (Lamé, thin wall)](https://en.wikipedia.org/wiki/Cylinder_stress) · [Displacement constraint](https://wiki.freecad.org/FEM_ConstraintDisplacement) · [Pressure](https://wiki.freecad.org/FEM_ConstraintPressure) · [Mesh region](https://wiki.freecad.org/FEM_MeshRegion)

## The idea in one paragraph
This is the oil & gas classic: a radial nozzle in a pressurised shell. Model a quarter, replace the cut-off ends with the right loads, and prove the far field against Lamé **before** you look at the junction.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Shell ID × wall | 600 × 12 | mm | **PLACEHOLDER** design choice (not from a code table) |
| Nozzle ID × wall | 150 × 10 | mm | **PLACEHOLDER** |
| Nozzle top above the shell axis | 500 | mm | must be > shell OD/2 |
| Outer weld fillet at the junction | 8 | mm | **PLACEHOLDER** (0 = sharp) |
| Shell model half length | 600 | mm | must be ≫ 2.5√(R·t) ≈ 150 mm so the cut end doesn't disturb the junction |
| Design pressure p | **2 PLACEHOLDER** | MPa | your design basis |
| Steel E, ν | 200 000 MPa, 0.3 | – | generic carbon steel |
| Mesh | 16 mm global, 4 mm on the junction | mm | study choice |

All in [`nozzle-params.csv`](nozzle-params.csv). Allowables and stress categories come from your licensed code (e.g. ASME VIII Div 2 Part 5). Don't copy code tables into the repo; put licensed values in `nozzle-params.local.csv` (git-ignored).

**Hand calcs (ri = 300, ro = 312):**
- Hoop at the shell bore (Lamé): p(ro² + ri²)/(ro² − ri²) = **51.0 MPa**
- Axial (closed ends): p·ri²/(ro² − ri²) = **24.5 MPa**
- End thrust to apply on the cut shell end: the same 24.5 MPa, as a pull
- End thrust on the cut nozzle end: 2 × 75² / (85² − 75²) = **7.03 MPa**, as a pull

### 2. Before you start
- New document, save as `nozzle-mine.FCStd` in `engineer-track/M4-fea/`. Units Standard (mm, kg, s, degree).
- Workbenches: Part (solids and booleans), then FEM.

### 3. Steps

1. **Shell and nozzle solids.** Part workbench → Cylinder ×2 for the outside: shell R 312, H 1200, placed at (−600, 0, 0), direction X; nozzle R 85, H 500, at the origin, direction Z. `Part → Boolean → Union` them.
2. **Outer fillet.** [Part Fillet](https://wiki.freecad.org/Part_Fillet) on the intersection edge, radius 8.
3. **Bores.** Cylinder R 300, H 1202 along X; Cylinder R 75, H 502 along Z. Union them, then `Part → Boolean → Cut` (outer minus inner).
4. **Quarter.** Part → Box from (0, 0, −812) with size 610 × 812 × 1624 (covers x ≥ 0, y ≥ 0). `Part → Boolean → Intersection` with the shell. Then `Part → Create a copy → Refine shape`.
   - *You should see:* a quarter shell with half a nozzle on top. Both cut planes (x = 0 and y = 0) are planes of symmetry for this geometry and load.
5. **Analysis + material.** FEM → `Model → New Analysis`. `Model → Materials → Solid Material`: E `200000 MPa`, ν `0.3`, density `7850 kg/m^3`. Solver *Analysis Type* = `static`.
6. **Symmetry X.** `Model → Mechanical Boundary Conditions and Loads → Displacement Boundary Condition`. Select **all** faces on the plane x = 0. Displacement x: `0 mm` (untick *Unspecified*). y and z: leave *Unspecified*.
7. **Symmetry Y.** Same, on **all** faces on y = 0: Displacement y `0 mm`, x and z unspecified.
8. **Rigid-body Z.** One more Displacement Boundary Condition on **one vertex**: the bottom outer corner of the shell end, (600, 0, −312). Displacement z `0 mm`, x and y unspecified.
   - *You should see:* three displacement objects. Z is now held at one point only.
9. **Internal pressure.** `Model → Mechanical Boundary Conditions and Loads → Pressure Load`. Select the shell bore and the nozzle bore faces. Pressure `2 MPa`.
   - *You should see:* pressure arrows on both bore faces.
10. **End thrust.** Pressure Load on the shell end face (x = 600): `24.5 MPa`, tick *Reverse direction* (a negative pressure pulls). Another on the nozzle end face (z = 500): `7.03 MPa`, *Reverse direction*.
    - *You should see:* arrows on both end faces. With *Reverse direction* ticked the load pulls (check: far-field axial must come out +24.5, step 14).
11. **Mesh.** `Mesh → Mesh From Shape by Gmsh`: *Max element size* `16 mm`, *Element order* 2nd. Property *High Order Optimize* = `Optimization`.
12. **Local refinement.** `Mesh → Mesh Refinement`: select the faces near the junction (nozzle bore, nozzle outside near the shell, fillet, shell faces near the nozzle), element size `4 mm`. Re-mesh.
    - *You should see:* about **98 000 nodes**, small elements around the junction only.
13. **Solve.** `Solve → Run Solver`. About a minute.
14. **Far-field check.** Double-click the result. Probe the shell bore opposite the nozzle, half way to the end: (330, 0, −300).
    - *Stress yy* (hoop there) **51.5 MPa** (Lamé 51.0)
    - *Stress xx* (axial) **24.7 MPa** (hand 24.5)
    - If these are off, the constraints or thrust are wrong. Don't go on to the junction until they match.
15. **Answer key:**
    ```python
    M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
    SOLVE = True   # False = build and save the set-up only
    exec(open(M4_DIR + r"\tools\make_nozzle.py").read())
    ```
    Change the CSV, re-run, and the whole model follows. That's M1's parameter idea applied to analysis.

### 4. Checkpoints (verified on FreeCAD 1.1.4, re-run 2026-12-06)

| Check | FEA | Hand | Error |
|---|---|---|---|
| Nodes | 98 103 | – | – |
| Far-field hoop at bore | 51.5 MPa | 51.0 MPa (Lamé) | +1.0 % |
| Far-field axial | 24.7 MPa | 24.5 MPa | +0.8 % |
| Peak von Mises (Day 4 topic) | 170.9 MPa at (74.9, 3.9, 300.0), the inside corner | – | SCF ≈ 3.35 |

### 5. Common errors and fixes
| What you see | Cause | Fix |
|---|---|---|
| Far-field hoop 54 at the top and 48 at the side instead of 51 everywhere | Z fixed on the whole end face: it stops the shell growing radially and ovalises it. The answer key did this first. | Fix Z on **one vertex**, not a face. |
| CalculiX: "nonpositive jacobian" | Curved tet10s inverted on the thin wall. | *High Order Optimize* = `Optimization`, re-mesh. |
| Axial stress ≈ 0 far from the nozzle | End thrust missing. | Step 10, with *Reverse direction* ticked. |
| Axial stress ≈ 49 MPa | End thrust pushing instead of pulling. | Untick/tick *Reverse direction* so the arrows point away from the end face. |
| Solver: rigid-body motion / singular matrix | No Z restraint anywhere. | Step 8. |

### 6. Outputs
- `nozzle-mine.FCStd` (your set-up, un-solved, commit it)
- `nozzle.FCStd` = answer-key set-up; `nozzle-solved.FCStd` is git-ignored

**Next:** [Day 4](day4-nozzle-results.md)
