# M4 · Day 5 — SCARA arm link: static and modal

**Time:** ~3 h · **Output:** `scara-link-mine.FCStd`, `results/scara-link.csv`, deflection/stress table, first 3 mode shapes (images), a speed-limit note for M6.
**Study:** [Gravity load (self weight)](https://wiki.freecad.org/FEM_ConstraintSelfWeight) · [Centrifugal load](https://wiki.freecad.org/FEM_ConstraintCentrif) · [CalculiX solver (frequency analysis)](https://wiki.freecad.org/FEM_SolverCalculiX) · [Boolean Fragments](https://wiki.freecad.org/Part_BooleanFragments)

## The idea in one paragraph
A robot link is rarely limited by stress. It is limited by **stiffness** (how far the tool point sags) and by its **first natural frequency** (the arm rings at the end of every fast move). You'll show both, check each against a beam hand calc, and hand the frequency to M6.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Bore-to-bore length `link_L` | 300 | mm | design choice (PLACEHOLDER) |
| Width (in the plane of motion, Y) × thickness (vertical, Z) | 60 × 25 | mm | design choice |
| Shoulder bore / elbow bore | Ø35 / Ø30 | mm | bearing OD from your bearing datasheet (PLACEHOLDER) |
| Two through windows | 90 × 30, R8 corners, starting at x = 45 and x = 165 | mm | design choice (leaves two 15 mm flanges) |
| Payload + forearm + elbow motor | **3 PLACEHOLDER** | kg | your mass budget |
| Dynamic factor on the payload | **2** | – | assumption (acceleration allowance) |
| Al 6061-T6: E, ν, ρ | 68 900 MPa, 0.33, 2700 kg/m³ | – | material datasheet |
| Yield | **276** | MPa | datasheet minimum-typical; use your supplier cert |
| Mesh size | 4 | mm | Gmsh max element size, tet10 |

All in [`scara-params.csv`](scara-params.csv). Payload force F = 3 × 9.81 × 2 = **58.86 N**.

**Hand calcs (in the script):**
- Stepped cantilever built in at the shoulder bore edge (x = 17.5), load at the elbow bore centre (x = 300). Unit-load method: δ = F ∫ (L − x)² / (E I(x)) dx with I = (net width) t³/12 in the windows. → **0.1349 mm**.
- Bending stress at mid window 1 (x = 90), flange top fibre: σ = F (L − x)(t/2) / I_window → **3.955 MPa**.
- First frequency (Rayleigh, static tip-load shape): f = (1/2π) √(k / (M_payload + 0.2357 m_link)), k = 1/δ_unit. Vertical: **58.6 Hz**. In-plane (full-width I with the windows removed from the web): **172 Hz**.

### 2. Before you start
- New document, save as `scara-link-mine.FCStd` in `engineer-track/M4-fea/`.
- Units: **Standard (mm, kg, s, degree)**.
- Spreadsheet with the values above (M1 skill), so the model follows the CSV.

### 3. Steps — static case

1. **Link geometry (Part Design).** Body → sketch on XY: a 300 × 60 slot (two R30 ends, centres at (0, 0) and (300, 0)), bores Ø35 at (0, 0) and Ø30 at (300, 0). [Pad](https://wiki.freecad.org/PartDesign_Pad) 25 mm. Sketch two 90 × 30 rectangles with R8 corners, centred on y = 0, from x = 45 and x = 165; [Pocket](https://wiki.freecad.org/PartDesign_Pocket) *Through all*.
   - *You should see:* volume 346 700 mm³, mass **0.936 kg** (Part → Measure, or `Body.Shape.Volume` in the console).
2. **Analysis.** `Model → New Analysis`. Solver *Analysis Type* = `static`.
3. **Material.** `Model → Materials → Solid Material`: E `68900 MPa`, ν `0.33`, density `2700 kg/m^3`.
4. **Fixture.** `Model → Mechanical Boundary Conditions and Loads → Fixed Boundary Condition`. Select the **Ø35 shoulder bore** face.
   - *You should see:* hatch symbols inside the shoulder bore only.
   - This is a stiff approximation of a bearing. Note it in the report.
5. **Payload.** `Model → Mechanical Boundary Conditions and Loads → Force Load`. Select the **Ø30 elbow bore** face. Force `58.86 N`. Direction: pick the **top** face of the link, tick *Reverse direction* (→ −Z).
   - *You should see:* arrows on the elbow bore pointing down.
6. **Self weight.** `Model → Mechanical Boundary Conditions and Loads → Gravity Load`. Properties: *Gravity Direction* (0, 0, −1), *Gravity Acceleration* 9806.65 mm/s² (default).
7. **Mesh.** `Mesh → Mesh From Shape by Gmsh`: *Max element size* `4 mm`, *Element order* `2nd`, property *High Order Optimize* = `Optimization`.
   - *You should see:* about **51 500 nodes**.
8. **Solve.** `Solve → Run Solver`.
9. **Read it.** Double-click `CCX_Results`.
   - Displacement z, averaged over the elbow bore: **0.156 mm** down (payload + gravity); 0.149 mm with the payload only (delete or deactivate the Gravity Load and re-run).
   - Peak von Mises **7.1 MPa** (payload + gravity). With the payload only it is 6.6 MPa at (51, 15, 25): the top edge of the window-1 corner radius nearest the shoulder. SF on yield = 276 / 7.1 = **39**.
   - σxx at x = 90, top face, middle of a flange (y ≈ 22.5): **3.95 MPa**. Probe it with `Results → Line Clip Filter` across the flange, or read the node in the console.

### 4. Steps — modal case (with the payload as mass)

10. **Payload slug.** Part workbench → `Part → Primitives → Cylinder`: radius 15, height 25, position (300, 0, 0). It fills the elbow bore.
11. **Join without fusing.** Select the link and the slug → `Part → Split → Boolean Fragments`. Set its property *Mode* = `CompSolid`.
    - *You should see:* one object with two solids that share the bore face (the mesh will be continuous there).
12. **New analysis.** `Model → New Analysis` (a second one). Solver: *Analysis Type* = `frequency`, *Eigenmodes Count* = `6`, low limit 0, high limit 1 000 000 Hz.
13. **Two materials.** `Model → Materials → Solid Material` twice:
    - `Al6061T6` → reference the **link solid**, density 2700 kg/m³.
    - `PayloadSlug` → reference the **slug solid**, E and ν as aluminium, density = 3 kg / 17 671 mm³ = **169 765 kg/m³**. Silly density, correct mass. It's how you add a lumped mass with plain solids.
14. **Fixture.** Fixed Boundary Condition on the shoulder bore (as step 4). No loads in a modal run.
15. **Mesh + solve.** Gmsh 4 mm, 2nd order, then `Solve → Run Solver`.
    - *You should see:* ~53 400 nodes, and **six** result objects, one per mode.
    - "Getting mesh data" can take a few minutes on this model; see Common errors.
16. **Mode shapes.** Double-click each result, Displacement, *Show* with a large factor. Save an image of modes 1–3.
17. **Answer key:**
    ```python
    M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
    SOLVE = True                 # False = build scara-link.FCStd + scara-link-modal.FCStd only
    # MESH = 8                   # optional: coarser mesh for a quick run
    exec(open(M4_DIR + r"\tools\make_scara_link.py").read())
    ```
    Both cases, ~5 minutes headless. Writes `results/scara-link.csv`.

### 5. Checkpoints (verified on FreeCAD 1.1.4, CalculiX, tet10, 4 mm mesh)

| Check | FEA | Hand | Diff. |
|---|---|---|---|
| σxx flange top, x = 90 (payload only) | 3.953 MPa | 3.955 MPa | −0.1 % |
| Elbow bore deflection (payload only) | 0.1485 mm | 0.1349 mm | +10.1 % |
| Elbow bore deflection, payload + gravity | 0.156 mm | – | gravity adds 5 % |
| Peak von Mises, payload + gravity | 7.11 MPa | – | SF 38.8 on 276 MPa |
| Mode 1, vertical bending | **55.4 Hz** | 58.6 Hz | −5.5 % |
| Mode 2, in-plane bending | 125.5 Hz | 172 Hz | −27 % |
| Mode 3, torsion | 624 Hz | – | |

Modes 4–6 (953, 1211, 1288 Hz) are in the CSV; their labels come from a simple displacement test in the script, so check them by eye.

How to read the gaps:
- **Stress matches (−0.1 %):** the section and the moment are right.
- **Deflection +10 %:** the beam calc is clamped at the bore edge. The real link also bends and shears in the bore eyes, and the window ends are not sharp steps. Within 10 % is the expected range for this simplification. Mode 1 is lower by about √1.10, consistent with that.
- **In-plane −27 %:** the hand calc assumes the two 15 mm flanges act as one deep beam. Across a long window they bend partly on their own (frame / Vierendeel action), so the real in-plane stiffness is lower. This is an inference from the geometry, not a separate check. It's the kind of thing FEA is for.
- If mode 1 is ~0 Hz, the fixture is missing: that's a rigid-body mode.

### 6. Common errors and fixes
| What you see | Cause | Fix |
|---|---|---|
| Console: `Error in get_femelement_sets_from_group_data -- > femelements_count_ok() failed!` and `ERROR: femelement_table != count_femelements` | Two materials referencing **Solids**. FreeCAD first tries the Gmsh groups, finds none for solids, then falls back to a geometric search. | Harmless. It is followed by `found Volumes: ...` and the solve runs. The fallback is slow (~150 s at 4 mm). |
| Modal result has 3 kg missing (f much too high) | Slug fused into the link (Part Fusion) so only one material exists. | Use Boolean Fragments, Mode CompSolid, and one material per solid. |
| Deflection read at the far edge of the elbow eye is ~15 % higher | That edge is 30 mm past the load point; the tip slope adds to it. | Average z over the elbow bore, where the load acts. |
| Peak stress keeps rising as you refine | You're reading the edge of the fixed bore (a singularity, Day 2). | Report the window-corner stress, away from the fixture. |

### 7. Outputs
- `scara-link-mine.FCStd` (your build, un-solved)
- `results/scara-link.csv`, `results/scara-mode1.png` … `mode3.png`
- `scara-link-solved.FCStd`, `scara-link-modal-solved.FCStd` are git-ignored. Answer-key set-ups: `scara-link.FCStd`, `scara-link-modal.FCStd`.

---

## Why it matters for M6
Rule of thumb: keep the first mode > 2–3 × the highest move frequency you command, or the arm rings at the end of every move. With f₁ = 55 Hz (placeholder link + 3 kg), keep commanded motion content below about **18–27 Hz**. Write that limit into the M6 notes.

> **Tip:** Inventor "Modal analysis" and Creo Simulate "Modal" give the same numbers if you add the payload as a lumped mass. Check that FreeCAD's mode 1 isn't a rigid-body (0 Hz) mode.

## Check
- [ ] Static result within 10 % of the cantilever hand calc, stress within 1 %
- [ ] Modes 1–3 tabled with images; mode 1 vs hand calc; the M6 limit written down

**Next:** [Day 6](day6-stem-buckling.md)
