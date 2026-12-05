# M4 · Day 3 — Shell + nozzle: geometry, symmetry and loads

**Time:** ~3 h · **Output:** `nozzle-mine.FCStd` built by you, solved, and compared with `nozzle.FCStd` (the answer key).
**Study:** [Cylinder stress (Lamé, thin wall)](https://en.wikipedia.org/wiki/Cylinder_stress) · [Displacement constraint](https://wiki.freecad.org/FEM_ConstraintDisplacement) · [Pressure](https://wiki.freecad.org/FEM_ConstraintPressure) · [Mesh region](https://wiki.freecad.org/FEM_MeshRegion)

Dimensions and load: [`nozzle-params.csv`](nozzle-params.csv) (placeholders: shell 600 ID × 12, nozzle 150 ID × 10, 8 mm outer fillet, 2 MPa).

## 1. Geometry (Part Design or Part, your choice)
- Shell along X, nozzle along +Z on top, both axes through the origin. Model shell half length 600 mm: it must be well over 2.5·√(R·t) (≈ 150 mm here) so the cut end doesn't disturb the junction.
- Fillet the outside junction, then keep only **x ≥ 0, y ≥ 0** (a quarter). Both cut planes are planes of symmetry for this geometry and load.

## 2. Constraints
| Face | Constraint | Why |
|---|---|---|
| Cut face on x = 0 | Displacement: x fixed, y and z free | symmetry |
| Cut faces on y = 0 | Displacement: y fixed, x and z free | symmetry |
| One vertex at the shell end, bottom | Displacement: z fixed | stops rigid-body Z motion only |

> **Tip:** Don't fix Z on the whole end face. That stops the shell growing radially and ovalises it. The answer key first did exactly that: the far-field hoop stress came out 54 MPa at the top and 48 at the side instead of 51 everywhere. One vertex is enough.

## 3. Loads
- **Pressure** on the shell bore and the nozzle bore.
- **End thrust** (the model is cut, so the missing closed ends must be replaced): a pull on each cut end face, σ = p·ri² / (ro² − ri²). Shell end: 24.5 MPa, nozzle end: 2 × 75² / (85² − 75²) = 7.03 MPa. Apply it as a Pressure with **Reversed** ticked (a negative pressure pulls).

## 4. Mesh and solve
- Gmsh, 2nd order, max size 16 mm, plus a Mesh region of 4 mm on the junction faces.
- If CalculiX stops with **"nonpositive jacobian"**, set the mesh property *High Order Optimize* to *Optimization* and re-mesh. Curved tet10s on thin walls get inverted otherwise.
- ~100 k nodes, about a minute.

## 5. Check the far field before you look at the junction
Probe the shell bore opposite the nozzle, half way to the end:
- hoop ≈ p(ro² + ri²)/(ro² − ri²) = 51.0 MPa (answer key: 51.5)
- axial ≈ 24.5 MPa (answer key: 24.7)

If these are off, the constraints or thrust are wrong. Don't go on to the junction until they match.

## Answer key
```python
M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
SOLVE = True   # False = build and save the set-up only
exec(open(M4_DIR + r"\tools\make_nozzle.py").read())
```
Change the CSV, re-run, and the whole model follows. That's M1's parameter idea applied to analysis.

**Next:** [Day 4](day4-nozzle-results.md)
