# M4 — FEA with FreeCAD FEM + CalculiX (Weeks 5–6)

**Projects:** (1) pressure vessel shell with a radial nozzle, (2) SCARA arm link (static + modal), (3) valve stem buckling (from the M2 valve), (4) pin-fin heatsink (thermal).
**Skill shown:** FEA you can defend: every model is checked against a hand calc, meshes are converged, singularities are recognised, and results lead to a design decision.
**Tools (all free):** FreeCAD 1.1.4 FEM workbench, CalculiX (`ccx`) and Gmsh, both bundled with the FreeCAD AppImage / Windows installer. Check: [FEM Install](https://wiki.freecad.org/FEM_Install).

> Design pressures, dimensions and materials here are **placeholders** chosen for learning. Allowable stresses and stress categories come from your licensed code (e.g. ASME VIII Div 2 Part 5). Do not copy code tables into the repo.

---

## Exit criteria

- [ ] `fem_verify.py` passes on your install: 5 cases within 1 % of the hand calc (`results/verification.csv`)
- [ ] Mesh convergence study done, and you can show a real result converging and a singularity diverging (`results/convergence.csv`)
- [ ] Nozzle: far-field hoop and axial stress match the hand calc; SCF reported; stress linearised along one stress classification line (SCL)
- [ ] SCARA link: deflection, peak stress and first 3 natural frequencies vs the motor/drive excitation
- [ ] Stem: FEA buckling load vs Euler and Johnson; safety factor against the closing thrust
- [ ] Heatsink: base temperature and fin efficiency vs the fin equation; one design change that reduces the temperature
- [ ] Short report per project (setup, checks, result, decision) and a LEARNING-LOG entry

---

## Verified on FreeCAD 1.1.4 (CalculiX, tet10, headless)

| Case | Quantity | FEA | Hand calc | Error |
|---|---|---|---|---|
| Cantilever 500×20×40, 1 kN | tip deflection | 1.866 mm | 1.860 mm | +0.30 % |
| | σx mid-span, top fibre | 46.79 MPa | 46.88 MPa | −0.18 % |
| Thick ring ri 50 / ro 80, 10 MPa | hoop stress at bore (Lamé) | 22.84 MPa | 22.82 MPa | +0.10 % |
| Cantilever, modal | 1st bending frequency | 67.01 Hz | 66.84 Hz | +0.25 % |
| Column 10×10×400, fixed-free | critical load (Euler) | 2701 N | 2699 N | +0.09 % |
| Pin fin Ø10×100, h = 25 W/m²K | tip temperature | 329.9 K | 329.9 K | +0.01 % |
| Shell + nozzle (placeholder dims, 2 MPa) | far-field hoop / axial | 51.5 / 24.7 MPa | 51.0 / 24.5 MPa | +1.0 / +0.8 % |

The solid deflects 0.3 % more than beam theory because it includes shear deformation; that is expected.

---

## Day plan (≈ 8 sessions)

| Day | Guide | What you do |
|---|---|---|
| 1 | [day1-workbench-and-verification.md](day1-workbench-and-verification.md) | FEM workflow in the GUI on a cantilever; run `fem_verify.py` |
| 2 | [day2-mesh-convergence.md](day2-mesh-convergence.md) | Convergence study; singularities vs real stress |
| 3 | [day3-nozzle-setup.md](day3-nozzle-setup.md) | Shell + nozzle, quarter symmetry, pressure + end thrust |
| 4 | [day4-nozzle-results.md](day4-nozzle-results.md) | SCF, stress linearisation, fillet study, decision |
| 5 | [day5-scara-link.md](day5-scara-link.md) | Robot arm link: static, self-weight, modal |
| 6 | [day6-stem-buckling.md](day6-stem-buckling.md) | Valve stem buckling vs Euler / Johnson |
| 7 | [day7-heatsink-thermal.md](day7-heatsink-thermal.md) | Pin-fin heatsink, steady-state thermal |
| 8 | [day8-report-publish.md](day8-report-publish.md) | Reports, images, publish |

---

## Files in this folder

```
M4-fea/
  README.md                this plan + verified numbers
  fem_verify.py            5 verification cases (static, Lamé, modal, buckling, thermal)
  convergence.py           mesh convergence on the cantilever
  nozzle-params.csv        placeholder shell/nozzle dimensions and load
  tools/make_nozzle.py     answer key: builds and (optionally) solves the nozzle model
  nozzle.FCStd             set-up only (geometry, constraints, mesh settings), made by the script
  results/                 verification.csv, convergence.csv, your images and reports
```
`*-solved.FCStd` files (mesh + results, tens of MB) are git-ignored. Re-solve them locally.

## Creo / Inventor map

| Creo Simulate / Inventor Stress Analysis | FreeCAD FEM |
|---|---|
| Study / Simulation | Analysis container ([FEM Analysis](https://wiki.freecad.org/FEM_Analysis)) |
| Material assignment | [Material solid](https://wiki.freecad.org/FEM_MaterialSolid) |
| Constraint / Fixed | [Fixed](https://wiki.freecad.org/FEM_ConstraintFixed), [Displacement](https://wiki.freecad.org/FEM_ConstraintDisplacement) (symmetry = one direction fixed) |
| Load: force / pressure / gravity | [Force](https://wiki.freecad.org/FEM_ConstraintForce), [Pressure](https://wiki.freecad.org/FEM_ConstraintPressure), [Self weight](https://wiki.freecad.org/FEM_ConstraintSelfWeight) |
| Mesh control (local) | [Mesh region](https://wiki.freecad.org/FEM_MeshRegion) |
| Creo p-adaptive convergence | Manual h-refinement study (Day 2) |
| Results window / probes | [Result show](https://wiki.freecad.org/FEM_ResultShow), [Data along line](https://wiki.freecad.org/FEM_PostFilterDataAlongLine) |
| Stress linearisation (Creo: via measures) | [Linearized stresses](https://wiki.freecad.org/FEM_PostFilterLinearizedStresses) (FreeCAD 1.0+) |

## Hand-off
- **M5 (CFD):** the heatsink geometry and film coefficient assumption get checked with a CFD run.
- **M6 (motion):** the SCARA link natural frequency limits how fast the arm can move.
- **M7 (Python):** `fem_verify.py` and `make_nozzle.py` are already headless FEM scripts. M7 turns them into a parameter sweep.

## References (free)
- [FEM Workbench](https://wiki.freecad.org/FEM_Workbench) · [FEM tutorial](https://wiki.freecad.org/FEM_tutorial) · [FEM scripting tutorial](https://wiki.freecad.org/FEM_Tutorial_Python)
- [CalculiX solver in FreeCAD](https://wiki.freecad.org/FEM_SolverCalculiX) · [CalculiX manual](http://www.dhondt.de/)
