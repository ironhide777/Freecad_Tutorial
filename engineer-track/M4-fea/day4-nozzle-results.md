# M4 · Day 4 — Nozzle results: SCF, linearisation, decision

**Time:** ~3 h · **Output:** results table, linearisation along two SCLs, fillet comparison, a short decision note in `results/nozzle-report.md`.
**Study:** [Stress concentration](https://en.wikipedia.org/wiki/Stress_concentration) · [Linearized stresses filter](https://wiki.freecad.org/FEM_PostFilterLinearizedStresses) · [Data along line](https://wiki.freecad.org/FEM_PostFilterDataAlongLine) · [Clip scalar](https://wiki.freecad.org/FEM_PostFilterClipScalar) · [Post pipeline](https://wiki.freecad.org/FEM_PostPipelineFromResult)

## The idea in one paragraph
Pressure-vessel codes don't judge the peak node. They split the stress through the wall along a **stress classification line (SCL)** into membrane (Pm / PL), membrane + bending (PL + Pb) and peak (F) parts, and compare each with its own allowable. Today you find the peak, decide whether it's real, and linearise.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Solved nozzle model | `nozzle-solved.FCStd` or your `nozzle-mine.FCStd` | – | Day 3 (re-run `make_nozzle.py` with `SOLVE = True`) |
| Reference stress for SCF | 51.0 | MPa | Lamé hoop at the bore (Day 3) |
| SCL 1: shell wall beside the nozzle | (100, 0, 300) → (100, 0, 312) | mm | 15 mm outside the nozzle OD, on y = 0, through the shell wall |
| SCL 2: nozzle wall above the junction | (75, 0, 332) → (85, 0, 332) | mm | 20 mm above the shell OD, through the nozzle wall |
| SCL 0: far-field check | (330, 0, −300) → (330, 0, −312) | mm | opposite the nozzle; should give pure Lamé membrane |
| Allowables | S, 1.5S, 3S as **symbols** | – | your licensed code (e.g. ASME VIII Div 2 Part 5). No numbers from the code in the repo. |

The y = 0 plane contains both axes. For a radial nozzle under pressure that is where the junction stress is highest.

### 2. Before you start
- Open `nozzle-solved.FCStd` (or re-solve: Day 3, step 15).
- FEM workbench. Units Standard (mm, kg, s, degree).
- Keep the Day 3 far-field numbers in front of you: hoop 51.0, axial 24.5 MPa.

### 3. Steps

1. **Pipeline.** Select `CCX_Results` → `Results → Post Pipeline From Result`. Colour by *von Mises Stress*.
   - *You should see:* the peak at the **inside** corner where the nozzle bore meets the shell bore: **170.9 MPa** at (74.9, 3.9, 300.0). SCF ≈ 170.9 / 51.0 = **3.35**.
2. **Isolate the hot spot.** Select the pipeline → `Results → Scalar Clip Filter`, von Mises, keep values above 100 MPa. *You should see:* only a small region round the inside corner.
3. **Is the peak real?** That inside corner is sharp in the model, so (Day 2) it's a singularity-like spot. Re-mesh the junction refinement at 3, 2 and 1.5 mm (`Mesh → Mesh Refinement` object, *Characteristic Length*). If the peak keeps climbing, either model the real inside radius or don't report the peak: use linearised stress.
4. **Line data.** Select the pipeline → `Results → Line Clip Filter` (the old "Data along line"). Point 1 `(100, 0, 300)`, Point 2 `(100, 0, 312)`, Resolution `40`. Field: the σyy stress component (hoop on this plane). *Apply*.
   - *You should see:* a plot of σyy through the wall; it is nearly flat, around 93–98 MPa.
5. **Linearise (GUI).** With the Line Clip Filter selected → `Results → Stress Linearization Plot`. It works on **one scalar component**: pick a stress component (yy here), not von Mises. Read membrane and membrane + bending.
6. **Repeat** on SCL 2 (nozzle wall) with *Stress yy* and *Stress zz*, and on SCL 0 as a check.
7. **Headless check of the same numbers (all six components at once):**
   ```python
   M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
   exec(open(M4_DIR + r"\tools\nozzle_linearize.py").read())
   ```
   It samples the CalculiX nodal stresses along each SCL with the tet10 shape functions and applies
   membrane σm = (1/t)∫σ dx and bending σb = (6/t²)∫σ(t/2 − x) dx (+ at the start point = inside surface).
   Output: `results/nozzle-linearization.csv`, including the von Mises of the linearised tensor.
8. **Classify** (your code's words, symbols only): SCL 1 membrane → PL vs 1.5S; membrane + bending → PL + Pb (+ Q) vs its limit; total − (M + B) → F (fatigue only).

### 4. Checkpoints (verified headless on FreeCAD 1.1.4 with `tools/nozzle_linearize.py`)

| SCL | Component | Membrane | Bending | M + B inside | M + B outside |
|---|---|---|---|---|---|
| 0 far field (t 12) | σyy hoop | **50.02** | 1.43 | 51.45 | 48.59 |
| | σxx axial | **24.59** | 0.11 | 24.70 | 24.47 |
| 1 shell beside nozzle (t 12) | σyy hoop | **95.52** | 2.27 | 97.79 | 93.25 |
| | σxx | 32.50 | −20.41 | 12.09 | 52.91 |
| | von Mises of linearised tensor | 84.99 | – | 93.66 | 81.09 |
| 2 nozzle wall (t 10) | σyy hoop | 49.88 | 20.76 | 70.64 | 29.11 |
| | σzz axial | 20.66 | 29.55 | 50.21 | −8.90 |
| | von Mises of linearised tensor | 43.95 | – | 64.15 | 34.54 |

All MPa. The far-field membrane checks the method: the through-wall average of the Lamé hoop stress is exactly p·ri/t = 2 × 300/12 = **50.0** (FEA 50.02); axial p·ri²/(ro² − ri²) = 24.51 (FEA 24.59).

**Not verified:** the GUI `Results → Stress Linearization Plot` itself. The sandbox GUI could not be started for this run, so its dialog and numbers were not checked. Use step 7 to check what it shows you; the formulas are the standard ones.

### 5. Common errors and fixes
| What you see | Cause | Fix |
|---|---|---|
| Script: `no element at Vector (100, 0, 300)` (hit while testing) | An end point lies on the faceted curved surface, a hair outside the elements, and the search box was too small. | The script nudges points 0.001 × t into the wall and searches ±20 mm. In the GUI, keep end points exactly on the surfaces or 0.01 mm inside. |
| Linearising von Mises | Von Mises is not a tensor component; its "membrane" has no meaning. | Pick a stress component (xx, yy, zz…), or use the script's von Mises of the linearised tensor. |
| Peak grows with every refinement | Sharp inside corner (singularity). | Model the real radius, or report linearised values only. |

### 6. Outputs
- `results/nozzle-linearization.csv` (script), screenshots of the GUI linearisation plot for SCL 1 and 2
- `results/nozzle-report.md` (Day 8 headings), SCF and the fillet study plot

---

## Design study (pick one)
- Fillet 0 → 8 → 16 mm (edit `fillet_r` in the CSV, re-run `make_nozzle.py`): plot SCF vs fillet.
- Nozzle wall 10 → 14 mm (a reinforcement alternative to a pad).
- Change only one variable at a time and keep the junction mesh size fixed.
(Not run in the answer key; your numbers.)

## Decide
In 5 lines: does the junction pass with the placeholder geometry? If not, what's the cheapest change? Which result did you trust and why (mesh study, far-field check)?

> **Tip:** Creo users: this is the Creo Simulate "measure along a curve" workflow. In FreeCAD the filter does the membrane/bending split for you; check its membrane value once against the script or a hand average along the same line.

## Check
- [ ] Far-field check done (Day 3), peak location explained, SCL results tabled
- [ ] One design change compared before/after

**Next:** [Day 5](day5-scara-link.md)
