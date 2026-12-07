# M5 — CFD with CfdOF + OpenFOAM (Weeks 7–8)

**Projects:** (1) verification pipes (laminar and turbulent), (2) gate valve flow coefficient Cv at full and half opening (from the M2 valve), (3) EV battery cold plate (thermal-hydraulic).
**Skill shown:** CFD you can defend: every model is checked against a hand calc or a published correlation, meshes are converged, y+ is checked, and the result leads to a design decision.
**Tools (all free):** FreeCAD 1.1.4 with the [CfdOF workbench](https://wiki.freecad.org/CfdOF_Workbench) (installed from the Addon Manager), OpenFOAM (on Windows: blueCFD-Core 2024-1 = OpenFOAM 12, installed by CfdOF), ParaView for post-processing, Gmsh 4.15 (bundled with FreeCAD 1.1.4). Source and docs: [CfdOF on GitHub](https://github.com/jaheyns/CfdOF).

> Fluid properties, flow rates, valve dimensions and heat loads here are **placeholders** chosen for learning. For a real valve, Cv comes from a test to your licensed standard (e.g. IEC 60534 / ISA 75 test procedures). Do not copy standard tables into the repo; licensed values go in `*.local.csv` (git-ignored).

---

## Exit criteria

- [ ] CfdOF dependency checker is clean on your install, and `tools/foam_pipe.py laminar` reproduces `results/pipe-laminar.csv` (Day 1)
- [ ] Laminar pipe: pressure gradient within 1 % of Hagen–Poiseuille, centreline velocity 2U, entry length ≈ 0.06 Re·D (Day 2)
- [ ] Turbulent pipe: friction factor vs Colebrook, and you can explain why the error grows as y+ drops below 30 (Day 3)
- [ ] Mesh convergence: three meshes, ratio 2, observed order and GCI reported (`results/pipe-convergence.csv`) (Day 4)
- [ ] Valve: fluid volume extracted from the M2 valve; Cv at 100 % and 50 % opening with a pipe-only calibration run (Days 5–6)
- [ ] Cold plate: outlet temperature rise matches ṁ·cp·ΔT; pressure drop vs the laminar duct correlation (Day 7)
- [ ] Short report per project (setup, checks, result, decision) and a LEARNING-LOG entry (Day 8)

---

## Verified numbers

Physics checks run in the sandbox on **OpenFOAM v1912** (plain cases written by the Python scripts in `tools/`, same boundary conditions CfdOF writes). 2026-12-06/07. CSV files are in `results/`.

| Case | Quantity | CFD | Reference | Error |
|---|---|---|---|---|
| Laminar pipe D 10 mm, Re 100, 5° wedge 150×20 = 3000 cells, 73 it (Day 2) | dp/dx developed (x = 0.6–0.9 L) | 3.199 Pa/m | 32μU/D² = 3.194 Pa/m | +0.15 % |
| | Darcy f from wall shear | 0.6346 | 64/Re = 0.64 | −0.84 % (1st-order wall gradient) |
| | centreline u/U | 1.994 | 2 | −0.28 % |
| | entry length Le/D (99 % of u_c) | 5.75 | 0.06 Re = 6.0; Durst et al. 5.77 | −4.2 % / −0.3 % |
| Turbulent pipe Re 5×10⁴, L 100D, 400×16 = 6400 cells, k-ω SST + wall functions, 244 it (Day 3) | Darcy f from dp/dx | 0.01948 | Colebrook (smooth) 0.02089; Blasius 0.02113 | −6.8 % |
| | Darcy f from wall shear | 0.01925 | 0.02089 | −7.9 % |
| | first-cell y+; u_τ | 38.3; 0.2453 m/s | 30–300; 0.2555 m/s | in range; −4.0 % |
| | centreline u/U | 1.158 | ≈ 1.2 (1/7 power law 1.22) | flat turbulent profile |
| y+ study, 8 / 16 / 32 radial cells (Day 3) | Darcy f | 0.01989 / 0.01948 / 0.01817 | 0.02089 | −4.8 / −6.8 / −13.0 % at y+ 77 / 38 / 18.5 |
| Mesh convergence 40×5 / 80×10 / 160×20 (200 / 800 / 3200 cells) (Day 4) | dp/dx | 3.142 / 3.187 / 3.199 Pa/m | 3.194 Pa/m | −1.64 / −0.23 / +0.15 % |
| | medium→fine change; observed order p; GCI fine | 0.39 %; 1.86; 0.18 % | p ≈ 2 for 2nd-order schemes | Richardson 3.1945 Pa/m (+0.009 %) |
| Valve calibration: straight Ø50 pipe, water 2 m/s, Re 99 219, half model 24 120 cells, 376 it (Day 6) | Δp between taps (−200 → +400 mm) | 439.5 Pa | friction only 424.4 Pa | +3.5 % |
| | Darcy f | 0.0185 | Haaland 0.0179 | +3.5 % |
| Gate valve 100 % open (lift 55 mm, 98.1 % bore area), 33 161 cells, 1500 it (Day 6) | Δp of the valve (taps minus pipe) | 193.5 Pa | – | – |
| | K; Kv; Cv | 0.098; 320.0 m³/h·bar^-½; 370.0 US gpm·psi^-½ | typical gate valve K ≈ 0.15 full open | below the typical value; discussed in day6 |
| Gate valve 50 % travel (lift 27.5 mm, 44.8 % area), 33 295 cells, 1500 it (Day 6) | Δp of the valve | 5231 Pa | – | – |
| | K; Kv; Cv | 2.64; 61.55; 71.16 | typical K ≈ 2.1 at half open | same order |
| Cold plate, 1 of 4 channels, half model, laminar Re 518.6, 36 000 cells, buoyantSimpleFoam ρ const g = 0, 223 it (Day 7) | outlet bulk ΔT | 5.759 K | Q/(ṁcp) 5.759 K | −0.00 % |
| | heat picked up / mass flow | 50.00 W / 2.0771e-3 kg/s | 50 W / 2.0771e-3 | 0.00 % |
| | developed dp/dx (x 150–240 mm) | 198.0 Pa/m | 200.2 Pa/m | −1.09 % |
| | Darcy f·Re, aspect 0.5 | 61.51 | Shah & London 62.19 (exact series 62.192) | −1.09 % |
| | inlet–outlet Δp per channel | 57.3 Pa | 50.0 Pa developed only (+ entrance) | – |
| | max floor T (fluid only, no CHT) | 81.38 °C at outlet floor/side-wall corner | – (Richardson 81.96 °C) | – |
| Cold-plate mesh study, half cross-section 6×6 / 12×12 / 18×18 | f·Re | 58.59 / 61.51 / 62.10 | 62.19 | −5.79 / −1.09 / −0.15 % |
| | max floor T | 79.77 / 81.38 / 81.70 °C | Richardson 81.96 °C | – |
| make_coldplate.py (FreeCAD 1.1.4 headless) | plate / one-channel fluid volume | 72.000 / 4.5000 cm³ | 90 − 18 / 4.5 cm³ | 0 % |

Notes on the table:
- Cv = 1.156 Kv for water (SG = 1). Kv = Q[m³/h]·√(SG/Δp[bar]); Cv = Q[US gpm]·√(SG/Δp[psi]).
- The valve runs stopped at the 1500-iteration cap (residualControl not met) with the pressure residual (first corrector) at 9.3×10⁻⁶ (100 %) and 2.3×10⁻³ (50 %, unsteady wake); K varies only ±0.29 % over 300 extra iterations. Day 6 checks that the tap Δp has stopped changing (`results/valve-open*-dp-history.csv`).
- "Typical" valve K values are textbook ranges for gate valves, not a test of this valve. They are a sanity check only.
- The turbulent pipe under-predicts f by 5–8 % with wall functions. That is a known limit of the model on this mesh, and Day 3 is about seeing it, not hiding it.

**CfdOF itself (GUI route), sandbox status:** `tools/make_pipe_cfdof.py` builds the Day 2 pipe in CfdOF v1.37 on FreeCAD 1.1.4 (GUI on a virtual display). *Write mesh case* and *Write* (OpenFOAM case) both pass. The Gmsh mesh at 1 mm max size has **55 618 cells**, and `checkMesh` says *Mesh OK*. The CfdOF `Allmesh` script then stops at `transformPoints` because the sandbox OpenFOAM v1912 is older than CfdOF supports (2206+ / Foundation 9+). **The CfdOF solve itself is not verified in the sandbox.** Run it on your Windows install and compare with the script numbers above.

---

## Day plan (≈ 8 sessions)

| Day | Guide | What you do |
|---|---|---|
| 1 | [day1-install-and-check.md](day1-install-and-check.md) | Install CfdOF, OpenFOAM (blueCFD-Core), ParaView; dependency check; smoke test |
| 2 | [day2-laminar-pipe.md](day2-laminar-pipe.md) | Laminar pipe in CfdOF (GUI) and by script; Hagen–Poiseuille check |
| 3 | [day3-turbulent-pipe-and-yplus.md](day3-turbulent-pipe-and-yplus.md) | Turbulent pipe, k-ω SST, friction factor vs Colebrook, y+ |
| 4 | [day4-mesh-and-convergence.md](day4-mesh-and-convergence.md) | Mesh quality, three-mesh study, observed order, GCI |
| 5 | [day5-valve-geometry-and-mesh.md](day5-valve-geometry-and-mesh.md) | Extract the valve fluid volume from the M2 valve; mesh it |
| 6 | [day6-valve-cv.md](day6-valve-cv.md) | Valve Δp, K, Kv and Cv at 100 % and 50 % opening |
| 7 | [day7-cold-plate.md](day7-cold-plate.md) | Battery cold plate channel: ΔT, Δp, wall temperature |
| 8 | [day8-report-and-publish.md](day8-report-and-publish.md) | Reports, images, publish |

---

## Files in this folder

```
M5-cfd/
  README.md                    this plan + verified numbers
  day1 … day8-*.md             day guides, each with a Procedure section
  pipe-params.csv              Days 2–4: pipe diameter, fluid, Re, mesh counts (placeholders/assumptions)
  pipe-laminar-cfdof.FCStd     Day 2 answer key: the laminar pipe set up in CfdOF (made by make_pipe_cfdof.py)
  valve-cfd-params.csv         Days 5–6: water, line velocity (placeholder), mesh and solver settings
  valve-fluid.FCStd            Day 5: fluid volumes of the M2 valve (pipe only, 100 %, 50 %)
  cold-plate-params.csv, cold-plate.FCStd   Day 7 inputs and set-up (see day7)
  geometry/                    valve fluid volumes as half-model STEP and wall STL (small, committed)
  tools/foam_pipe.py           Days 1–4: plain-OpenFOAM pipe cases (laminar, turbulent, convergence, yplus, all)
  tools/make_pipe_cfdof.py     Day 2 answer key in CfdOF (needs the GUI; writes the CfdOF mesh + case)
  tools/make_valve_fluid.py    Day 5: builds the valve fluid volumes from the M2 parameters
  tools/valve_dp_history.py    Day 6: K / Δp at every saved iteration (is the answer settled?)
  tools/plot_m5_results.py     Day 8: charts from the CSVs (runs in FreeCAD's Python: matplotlib bundled)
  tools/foam_coldplate.py      Day 7 answer key: blockMesh + buoyantSimpleFoam + Python post (--study, --post)
  tools/make_coldplate.py      Day 7 FreeCAD geometry (writes cold-plate.FCStd, geometry/coldplate-channel.step)
  results/valve-cfd-report.md  Day 8: one-page report, valve answer key
  tools/foam_valve.py          Day 6: snappyHexMesh + simpleFoam valve runs and Cv
  tools/foamio.py              small OpenFOAM file reader used by foam_valve.py
  results/                     pipe-*.csv, pipe-convergence.png, valve-*.csv/png, cold-plate results, your images and reports
  cases/                       OpenFOAM run folders made by the scripts (git-ignored, re-run locally)
```
`cases/`, `processor*/` and `postProcessing/` are git-ignored. Re-run them locally.

Run a script from an **OpenFOAM terminal** (blueCFD-Core terminal on Windows, or a Linux shell with OpenFOAM sourced):
`python tools/foam_pipe.py laminar`. From the FreeCAD Python console the CfdOF answer key is
`M5_DIR = r"...\M5-cfd"; exec(open(M5_DIR + r"\tools\make_pipe_cfdof.py").read())`.

## Creo / Inventor map

| Creo Flow Analysis / Autodesk CFD (Inventor) | FreeCAD CfdOF |
|---|---|
| Flow project / design study | `CfdOF → Analysis container` |
| Fluid volume extraction | Part booleans on the valve body (Day 5, `make_valve_fluid.py`) |
| Physics / module selection (steady, turbulence model) | `CfdOF → Select models` |
| Material: water | `CfdOF → Add fluid properties` |
| Boundary conditions (inlet, outlet, wall, symmetry) | `CfdOF → Fluid boundary` |
| Initial conditions | `CfdOF → Initialise` |
| Mesh / mesh controls | `CfdOF → CFD mesh`, `CfdOF → Mesh refinement` |
| Solve, convergence monitor | `CfdOF → Solver job control` (Write → Run; residual plot) |
| Results, planes, probes | ParaView (opened from the Solver job control panel) |
| Automatic mesh adaption | Manual three-mesh study (Day 4) |

## Hand-off
- **From M4:** the pin-fin heatsink used an assumed film coefficient. The Day 7 cold plate is the CFD way to get one instead of assuming it.
- **From M2:** the valve geometry (bore, chamber, wedge) and the stroke finding from Day 5.
- **M6 (motion):** none directly; the valve stroke result feeds the M2 drawing revision.
- **M7 (Python):** `foam_pipe.py` and `foam_valve.py` are already parameter-driven. M7 wraps them into a sweep (e.g. Cv vs opening).

## References (free)
- [CfdOF Workbench (wiki)](https://wiki.freecad.org/CfdOF_Workbench) · [CfdOF on GitHub (README, demos)](https://github.com/jaheyns/CfdOF) · [FreeCAD forum, CfdOF board](https://forum.freecad.org/viewforum.php?f=37)
- [OpenFOAM user guide v12: blockMesh](https://doc.cfd.direct/openfoam/user-guide-v12/blockmesh) · [boundaries](https://doc.cfd.direct/openfoam/user-guide-v12/boundaries) · [mesh description](https://doc.cfd.direct/openfoam/user-guide-v12/mesh-description)
- [Hagen–Poiseuille equation](https://en.wikipedia.org/wiki/Hagen%E2%80%93Poiseuille_equation) · [Darcy friction factor formulae](https://en.wikipedia.org/wiki/Darcy_friction_factor_formulae) · [Law of the wall](https://en.wikipedia.org/wiki/Law_of_the_wall)
- [NASA: examining spatial (grid) convergence, GCI](https://www.grc.nasa.gov/WWW/wind/valid/tutorial/spatconv.html)
