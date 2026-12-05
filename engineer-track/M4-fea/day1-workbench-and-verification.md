# M4 · Day 1 — FEM workflow and verification

**Time:** ~2–3 h · **Output:** `cantilever.FCStd` built by hand, `results/verification.csv`.
**Study first:** [FEM tutorial](https://wiki.freecad.org/FEM_tutorial) (the whole GUI workflow on one page) · [FEM Install](https://wiki.freecad.org/FEM_Install)

## 1. Check the solver and mesher
- Edit → Preferences → FEM → CalculiX: the `ccx` path is filled in (bundled). Gmsh tab: the same. See [FEM Preferences](https://wiki.freecad.org/FEM_Preferences).
- Set Preferences → General → Units to **Standard (mm, kg, s, degree)** so results read in mm and MPa.

## 2. Build the cantilever by hand (the same one the script checks)
1. Part → Box: Length 500, Width 20, Height 40 (X is the beam axis).
2. FEM workbench → [Analysis container](https://wiki.freecad.org/FEM_Analysis). It adds a CalculiX solver.
3. [Material solid](https://wiki.freecad.org/FEM_MaterialSolid): steel, E = 210000 MPa, ν = 0.3.
4. [Fixed](https://wiki.freecad.org/FEM_ConstraintFixed) on the face at x = 0.
5. [Force](https://wiki.freecad.org/FEM_ConstraintForce) 1000 N on the face at x = 500, direction: pick the top face, reverse so it points −Z.
6. [Gmsh mesh](https://wiki.freecad.org/FEM_MeshGmshFromShape): max size 5 mm, **element order 2nd**.
7. Solver → Run ([Solver run](https://wiki.freecad.org/FEM_SolverRun)). Double-click the result → displacement magnitude, then σxx.

> **Tip:** Never use 1st-order tets (tet4) for bending. They lock and give deflections 30–70 % too small. 2nd order (tet10) is the default for a reason.

## 3. Hand check
- δ = FL³ / 3EI = 1.860 mm, with I = bh³/12.
- σx at mid-span top = M·c / I = 46.9 MPa. Probe a node at x = 250 on the top face. Don't read the max at the wall (that's Day 2).

## 4. Run the verification suite
In the FreeCAD Python console (or `freecadcmd` from a terminal):
```python
M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
exec(open(M4_DIR + r"\fem_verify.py").read())
```
Each case prints FEA, hand calc and % error, and the table lands in `results/verification.csv`. Run one case with `CASES = ['modal']` before the `exec`. Expected numbers are in the [M4 README](README.md).

Read the code once. Each case is ~30 lines and is the same 7 steps as your GUI build. That is the bridge to M7.

## Check
- [ ] Your GUI tip deflection matches 1.86 mm within 1 %
- [ ] All 5 script cases within 1 %. If one isn't, fix the install before going further.

**Next:** [Day 2](day2-mesh-convergence.md)
