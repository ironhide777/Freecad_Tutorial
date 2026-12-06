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
| Nozzle SCL far field (Day 4) | hoop / axial membrane (linearised) | 50.02 / 24.59 MPa | p·ri/t 50.0 / 24.51 MPa | +0.04 / +0.3 % |
| Nozzle SCL beside nozzle (Day 4) | hoop membrane / M+B inside; SCF from peak | 95.5 / 97.8 MPa; 3.35 | – | GUI *Stress Linearization Plot* **not verified** (headless script only) |
| SCARA link, 58.9 N + gravity (Day 5) | σx flange top, x = 90 (payload only) | 3.953 MPa | 3.955 MPa | −0.1 % |
| | elbow bore deflection (payload only) | 0.1485 mm | 0.1349 mm (stepped beam) | +10.1 % (eyes + clamp idealisation) |
| | peak von Mises, payload + gravity | 7.11 MPa (SF 38.8) | – | – |
| SCARA link + 3 kg, modal | mode 1 vertical / mode 2 in-plane / mode 3 torsion | 55.4 / 125.5 / 624 Hz | 58.6 / 172 Hz (Rayleigh) | −5.5 / −27 % (in-plane: windows) |
| Valve stem Ø15.5 × 263, K 0.7 (Day 6) | buckling load | 162.6 kN | Euler 165.4 kN (K = 0.6992) | −1.7 % (shear); Johnson **74.0 kN governs** |
| | SF vs 3.1 kN required / 14.2 kN handwheel | – | 23.8 / 5.2 (Johnson) | yield 450 MPa placeholder |
| Pin-fin heatsink ¼, 5 W, h 40 (Day 7) | fin efficiency, pin nearest source | 0.9485 | 0.9493 (tanh mLc / mLc) | −0.1 % |
| | energy balance | 1.2425 W out | 1.25 W in | −0.6 % (= facet-area error −0.62 %) |
| | T max, pin 15 / 25 / 35 mm | 37.95 / 35.07 / 33.54 °C | lumped base 35.9 / 33.1 / 31.5 °C | FEA +1.7 K (spreading) |
| | T max at h −30 % / +30 % | 38.40 / 33.27 °C | – | – |

The solid deflects 0.3 % more than beam theory because it includes shear deformation; that is expected.
Days 5–7 numbers: answer-key scripts run headless on 1.1.4 on 2026-12-06 (CSV files in `results/`). Mesh checks: stem factor 52.66 / 52.36 / 52.24 at 4 / 2.5 / 1.5 mm; heatsink T max 35.07 °C at both 3 and 2 mm.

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
  README.md                   this plan + verified numbers
  day1 … day8-*.md            day guides, each with a Procedure section
  fem_verify.py               5 verification cases (static, Lamé, modal, buckling, thermal)
  convergence.py              mesh convergence on the cantilever
  nozzle-params.csv           placeholder shell/nozzle dimensions and load
  scara-params.csv            placeholder SCARA link, payload, Al 6061-T6
  stem-params.csv             M2 stem (Tr20x4 root), thrust terms, placeholder yield
  heatsink-params.csv         placeholder pin-fin heatsink, power, h, Al 6061-T6
  tools/make_nozzle.py        answer key: builds and (SOLVE=True) solves the nozzle
  tools/nozzle_linearize.py   headless stress linearisation along 3 SCLs (needs nozzle-solved.FCStd)
  tools/make_scara_link.py    answer key: SCARA link static (payload + gravity) and modal (3 kg slug)
  tools/make_stem_buckling.py answer key: stem buckling vs Euler / Johnson, thrust and safety factors
  tools/make_heatsink.py      answer key: quarter heatsink + pin height / h study
  nozzle.FCStd, scara-link.FCStd, scara-link-modal.FCStd, stem-buckling.FCStd, heatsink.FCStd
                              set-ups only (geometry, constraints, mesh settings), made by the scripts
  results/                    verification.csv, convergence.csv, nozzle-linearization.csv,
                              scara-link.csv, stem-buckling.csv, heatsink.csv, your images and reports
```
`*-solved.FCStd` files (mesh + results, 20–30 MB) are git-ignored. Re-solve them locally.
Run any script from the FreeCAD Python console: `M4_DIR = r"...\M4-fea"; SOLVE = True; exec(open(M4_DIR + r"\tools\make_heatsink.py").read())`, or headless with `freecadcmd -c "..."`.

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
