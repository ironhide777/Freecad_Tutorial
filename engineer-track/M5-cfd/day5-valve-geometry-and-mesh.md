# M5 · Day 5 — Valve fluid volume and mesh

**Time:** ~3 h · **Output:** the water volume inside your M2 gate valve (full open and 50 % travel), half-model STEP and wall STL files, and a checked mesh of about 33 000 cells.
**Study:** [CfdOF workbench](https://wiki.freecad.org/CfdOF_Workbench) · [Part Cut](https://wiki.freecad.org/Part_Cut) · [Part Common](https://wiki.freecad.org/Part_Common) · [Part Refine shape](https://wiki.freecad.org/Part_RefineShape) · [Mesh from shape](https://wiki.freecad.org/Mesh_FromPartShape) · [snappyHexMesh (CFD Direct user guide)](https://doc.cfd.direct/openfoam/user-guide-v12/snappyhexmesh)

## The idea in one paragraph
CFD meshes the **water**, not the steel. So the first job is the "negative" of the valve: pipe bore + body cavity − wedge − stem. You already have every dimension in M2's `valve-params.csv`, so the fluid volume is a few Part booleans. The valve is symmetric about the vertical plane through the pipe axis, so model half of it and put a symmetry condition on the cut face. That halves the cells. Straight pipe is added upstream and downstream so the pressure taps sit where a valve test rig would put them (2D before and 6D after the valve), and the inlet and outlet are far enough away not to disturb the valve.

> **Creo / Inventor map.** Creo: build a block, then *Merge/Cutout* the valve assembly out of it (or use the flow-volume tool in Creo Flow Analysis). Inventor: *Derive* the assembly into a part, then *Combine → Cut*. In FreeCAD it is `Part → Boolean → Cut` on plain solids, and the result stays parametric.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Bore d | 50 | mm | M2 `valve-params.csv` `bore_d` (**PLACEHOLDER** – set from your valve spec) |
| Face-to-face | 200 | mm | M2 `ftf` (**PLACEHOLDER** – your licensed ASME B16.10) |
| Chamber outside W × L × H (X × Y × Z above the axis) | 70 × 110 × 120 | mm | M2 `ch_w`, `ch_l`, `ch_h` (design choice) |
| Body wall t | 8 | mm | M2 `wall_t` (**PLACEHOLDER** – your licensed ASME B16.34) |
| Cavity = chamber − 2t | 54 × 94, ends round (R 27) | mm | M2 Day 1 obround cavity |
| Cavity floor | z = −35 (bore_d/2 + 10 below the axis) | mm | M2 Day 1 |
| Wedge disc Ø × thickness | 66 × 22 | mm | M2 `wedge_d` (= bore_d + 16), `wedge_t` |
| Stem Ø | 20 | mm | M2 `stem_d` |
| Stroke (full lift) | 55 | mm | M2 `stroke` (see the design finding below: it should be ≥ 58) |
| Lift for "50 % travel" | 27.5 | mm | stroke / 2 |
| Upstream tap / extra pipe before it | 2D = 100 / 4D = 200 | mm | test-rig practice (ISA-75.02 / IEC 60534-2-3 idea) |
| Downstream tap / extra pipe after it | 6D = 300 / 2D = 100 | mm | same |
| Inlet, taps, outlet x positions | −400, −200, +400, +500 | mm | from the rows above (valve centre at x = 0) |
| Background cell size | 5 | mm | `valve-cfd-params.csv` `cell` (mesh choice) |
| Wall refinement | level 1 (5 / 2 = 2.5 mm) | – | `valve-cfd-params.csv` `surf_level` |
| Point inside the fluid (for snappyHexMesh) | (−348.7, 11.7, 1.3) | mm | any point in the pipe, not on a cell face |

**Simplifications** (say them in your Day 8 report): the wedge is a flat disc (the 5° seat taper and the seat pockets are ignored), the stem is a plain cylinder, no fillets, and the cavity is the M2 obround. These change the loss coefficient; they're fine for learning the method, not for a datasheet.

### 2. Before you start
- Open `engineer-track/M2-assembly-techdraw-gdt/valve-params.csv` next to FreeCAD so you can read the values.
- New document, save it as `engineer-track/M5-cfd/valve-fluid-mine.FCStd`.
- `Edit → Preferences → General → Units`: *Standard (mm, kg, s, degree)*. Workbench: **Part**.
- Axes used everywhere in M5: flow along **+X**, stem along **+Z**, valve centre at the origin, symmetry plane **y = 0**.

### 3. Steps

**A. Build the full fluid volume (full open, lift 55 mm)**

1. **Pipe.** `Part → Primitives → Cylinder` ([Part Cylinder](https://wiki.freecad.org/Part_Cylinder)). In the property editor: *Radius* `25 mm`, *Height* `900 mm`. *Placement* ([Std Placement](https://wiki.freecad.org/Std_Placement)): *Position* x `−400`, y `0`, z `0`; *Axis* (0, 1, 0), *Angle* `90°` (turns the Z cylinder onto +X).
   - *You should see:* a 900 mm rod from x = −400 to x = +500 along the red axis.
2. **Cavity, straight part.** `Part → Primitives → Cube` ([Part Box](https://wiki.freecad.org/Part_Box)): *Length* `54`, *Width* `40`, *Height* `155`, *Position* (−27, −20, −35).
3. **Cavity, round ends.** Two cylinders, *Radius* `27`, *Height* `155`, axis Z (default): one at (0, 20, −35), one at (0, −20, −35).
4. **Join the cavity.** Select the box and both cylinders → `Part → Boolean → Union` ([Part Fuse](https://wiki.freecad.org/Part_Fuse)).
   - *You should see:* an obround "racetrack" pillar 54 wide (X), 94 long (Y), from z = −35 to z = +120.
5. **Pipe + cavity.** Select the pipe and the cavity union → `Part → Boolean → Union`.
6. **Wedge.** Cylinder *Radius* `33`, *Height* `22`, *Position* (−11, 0, 55), *Axis* (0, 1, 0) *Angle* `90°` (a disc facing the flow, centred at x = 0, lifted 55 mm).
7. **Stem.** Cylinder *Radius* `10`, *Height* `75`, *Position* (0, 0, 55) (it runs from the wedge centre to 10 mm above the bonnet face, z = 130).
8. **Solid parts.** Select wedge and stem → `Part → Boolean → Union`.
9. **Water = pipe/cavity − solid.** Select the pipe/cavity union **first**, then the wedge/stem union → `Part → Boolean → Cut` ([Part Cut](https://wiki.freecad.org/Part_Cut)). Then `Part → Copy → Refine Shape` ([Part RefineShape](https://wiki.freecad.org/Part_RefineShape)) to merge the split faces.
   - *You should see:* a pipe with a tall pocket in the middle, and a disc-shaped hole in the pocket where the wedge sits. Rotate the view: the wedge bottom still dips **3 mm into the bore** (see the design finding).
10. **Measure the volume.** Select the refined shape and type in the [Python console](https://wiki.freecad.org/Python_console) (`View → Panels → Python console`):
    ```python
    Gui.Selection.getSelection()[0].Shape.Volume / 1000   # cm3
    ```
    - *You should see:* **2265.5** cm³. Hand check (below) gives 2265.46.

**B. 50 % travel**

11. Copy the wedge and stem cylinders (or edit them): wedge *Position* z `27.5`, stem *Position* z `27.5` and *Height* `102.5`. Recompute.
    - *You should see:* volume **2256.9** cm³. The wedge now covers more than half the bore: open area 44.8 % (the disc is round, so half the lift does not give half the area).

**C. Half model and face names**

12. **Cut in half.** `Part → Primitives → Cube`: *Length* `2000`, *Width* `1000`, *Height* `2000`, *Position* (−1000, 0, −1000) (everything with y ≥ 0). Select the fluid **then** the box → `Part → Boolean → Intersection` ([Part Common](https://wiki.freecad.org/Part_Common)). `Part → Copy → Refine Shape` again.
    - *You should see:* half the fluid, a flat face on y = 0, **16 faces** in total (4 for the plain pipe), half volume **1132.75** cm³ (open100) / **1128.43** cm³ (open50).
13. **Find the faces** you will need on Day 6. Click each one and read the name in the status bar:
    - inlet = flat face at x = −400, outlet = flat face at x = +500, symmetry = the flat face on y = 0, wall = all the rest.
    - The answer key gets: inlet `Face16`, outlet `Face6`, symmetry `Face5`, wall the other 13 (same numbers for both lifts). Your numbers can differ if you built in another order; the CSV `results/valve-fluid.csv` lists the key's.
14. **Answer key (all three cases at once, plus exports):**
    ```python
    M5_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M5-cfd"
    exec(open(M5_DIR + r"\tools\make_valve_fluid.py").read())
    ```
    It builds `Fluid_pipe` (no valve, the friction baseline), `Fluid_open100` and `Fluid_open50`, saves `valve-fluid.FCStd`, the files in `geometry/`, and `results/valve-fluid.csv`. About 3–12 s. Its last line prints the wedge-in-bore check.

**D. Export**

15. **STEP (for CfdOF or another CFD code).** Select the half fluid → `File → Export…` ([Std Export](https://wiki.freecad.org/Std_Export)) → type *STEP with colors (\*.step \*.stp)* → `geometry/valve-fluid-open100-half.step`.
16. **STL (for plain snappyHexMesh).** snappyHexMesh wants the **wall surface only**, in **metres**, with the inlet and outlet left open (blockMesh supplies those faces). Switch to the Mesh workbench: `Meshes → Mesh From Shape` ([Mesh FromPartShape](https://wiki.freecad.org/Mesh_FromPartShape)) → *Standard*, *Surface deviation* `0.05 mm`, *Angular deviation* `15°`. Then delete the end-cap triangles (`Meshes → Remove Components Manually`), `Meshes → Scale` by 0.001, and `Meshes → Export Mesh…` ([Mesh Export](https://wiki.freecad.org/Mesh_Export)). The scaling and cap removal are fiddly by hand; the answer-key script does both (it meshes the **full** fluid, 2 mm longer at each end so the STL pokes through the blockMesh end faces).
    - *You should see:* `valve-fluid-open100-wall.stl`, 1310 triangles (142 for the plain pipe). OpenFOAM's `surfaceCheck` on it: bounding box (−0.402 −0.047 −0.035) to (0.502 0.047 0.12) m, 1 unconnected part, no illegal triangles.

**E. Mesh, route 1: CfdOF in the GUI (your Windows PC)**

17. Switch to the **CfdOF** workbench. `CfdOF → Analysis container`.
18. Select `Fluid_open100` (the half solid) in the tree → `CfdOF → CFD mesh`. In the task panel:
    - *Mesh utility:* `snappyHexMesh`
    - *Base element size:* `5 mm`
    - *Point in mesh (X,Y,Z):* `-348.7 mm`, `11.7 mm`, `1.3 mm`
    - *Edge detection:* `Explicit`
    - *You should see:* a `CFDMesh` object under the analysis.
19. **Wall refinement.** Select the `CFDMesh` object → `CfdOF → Mesh refinement` → *Surface refinement*, *Relative element size* `0.5` (= level 1, 2.5 mm). Under *References*, add every wall face (all faces except inlet, outlet and symmetry).
20. Open the mesh object again → **Write mesh case** → **Run mesher**. When it finishes → **Load surface mesh** to see it, then **Check Mesh**.
    - *You should see:* "Mesh OK." in the check output. Cell count in the low tens of thousands (CfdOF meshes the half solid directly, so expect a number near, not equal to, the script's 33 161).
21. Repeat for `Fluid_open50` and `Fluid_pipe` (each gets its own analysis container, or its own document).

**F. Mesh, route 2: the verified script (OpenFOAM terminal)**

22. In a terminal where `simpleFoam -help` works (blueCFD-Core terminal on Windows, or Linux/WSL), from `engineer-track/M5-cfd/`:
    ```bash
    python3 tools/foam_valve.py open50      # writes cases/valve-open50, meshes AND solves (~4 min on 2 cores)
    ```
    To mesh only, write the case from Python and run the mesh tools yourself:
    ```bash
    python3 -c "import sys; sys.path.insert(0,'tools'); import foam_valve as f; P=f.params(); G=f.geom(); f.setup('open50', G['open50'], P)"
    cd cases/valve-open50
    blockMesh && surfaceFeatureExtract && snappyHexMesh -overwrite && checkMesh
    ```
    - *You should see:* blockMesh 59 400 cells (one 5 mm box for every case), snappyHexMesh keeps the ones inside the water: **33 295** for open50, "Mesh OK." Serial snappyHexMesh took 14 s on the test machine. `setup()` deletes and rewrites `cases/valve-open50`, so don't run it on a case you want to keep.
23. Open it in ParaView to look (Day 8 shows how): background cells 5 mm, one level of 2.5 mm cells along every wall, the cut faces of the wedge snapped to the surface.

### 4. Checkpoints (verified on FreeCAD 1.1.4 + OpenFOAM v1912, re-run 2026-12-07)

**Geometry** (`results/valve-fluid.csv`; hand check: pipe + obround cavity − overlap − wedge − stem outside the wedge)

| Case | Lift | Open area | Fluid volume (full) | Hand | Half volume | Faces (half) | STL triangles |
|---|---|---|---|---|---|---|---|
| pipe | – | 100 % | 1767.15 cm³ | π·25²·900 = 1767.15 | 883.57 | 4 | 142 |
| open100 | 55 mm | 98.1 % | 2265.51 cm³ | 2350.90 − 75.27 − 10.17 = 2265.46 | 1132.75 | 16 | 1310 |
| open50 | 27.5 mm | 44.8 % | 2256.87 cm³ | 2350.90 − 75.27 − 18.81 = 2256.82 | 1128.43 | 16 | 1310 |

(2350.90 = pipe 1767.15 + cavity 689.78 − pipe/cavity overlap 106.03; wedge π·33²·22 = 75.27; only the part of the stem above the wedge counts.)

**Mesh** (plain snappyHexMesh, `cases/valve-*/log.checkMesh`)

| Case | Cells | Max non-orthogonality | Max skewness | Max aspect ratio | checkMesh | Mesh time (2 cores) |
|---|---|---|---|---|---|---|
| pipe | 24 120 | 31.3° | 0.97 | 4.63 | Mesh OK | 4.8 s |
| open100 | 33 161 | 44.0° | 2.69 | 4.63 | Mesh OK | 9.5 s |
| open50 | 33 295 | 47.9° | 2.71 | 4.63 | Mesh OK | 9.6 s |

Limits used: non-orthogonality < 65°, skewness < 4 (snappyHexMesh quality settings in the script). These meshes are **coarse**: at 50 % travel the gap under the wedge is 19.5 mm (25 − (33 − 27.5)) and has only **5 cells** across it at the centre (three 5 mm cells and two 2.5 mm wall cells). Day 6 shows what that does to K.

**Unverified:** the CfdOF route (steps 17–21) was not run in the sandbox. CfdOF 1.37 needs OpenFOAM 2206 or newer and the sandbox has v1912, so its mesher can't be called there. The menu and field names are from the CfdOF 1.37.4 task panels.

### 5. Common errors and fixes (hit while building the answer key)

| What you see | Cause | Fix |
|---|---|---|
| snappyHexMesh fills the **outside** of the valve, or the whole box, with cells | The STL leaked: the first STL was written face by face, and the faces at the pipe ends were dropped too, leaving holes in the wall. | Mesh the whole solid in one go (`MeshPart.meshFromShape`) and remove **only** the two end caps. `surfaceCheck` must say 1 unconnected part. |
| Boundary conditions for the wall don't apply, or OpenFOAM complains about the name `wall` | A patch named `wall` collides with OpenFOAM's built-in `wall` patch group. | Name it something else: the script uses `valveWall`. |
| `#includeEtc "caseDicts/mesh/generation/meshQualityDict"` not found | That file is missing in some packaged OpenFOAM installs. | Write the meshQualityControls inline (the script does). |
| decomposePar / snappyHexMesh fail on `method scotch` | scotch is not in the Debian v1912 package. | `method hierarchical; n (2 1 1);` in decomposeParDict. |
| (not hit, but common) Mesh is empty or meshes the wrong side | *Point in mesh* is outside the water, or exactly on a cell face. | Use a point in the pipe with odd decimals, e.g. (−348.7, 11.7, 1.3) mm. |
| Wedge in the 100 % case still touches the flow | Not a mesh error: the M2 stroke is too short. | See the design finding. |
| (not hit, but common) Boolean Cut removes the wrong body | Selection order: the first selected is the base. | Select the pipe/cavity union first, then the wedge/stem. |
| STL in mm: the mesh is 1000× too big, nothing snaps | OpenFOAM works in metres. | Scale the mesh by 0.001 before export (the script does). |

### 6. Outputs
- `valve-fluid-mine.FCStd` (yours) · `valve-fluid.FCStd` (answer key, from the script)
- `geometry/valve-fluid-{pipe,open100,open50}-half.step` · `geometry/valve-fluid-{pipe,open100,open50}-wall.stl` (small, commit them)
- `results/valve-fluid.csv`
- `cases/valve-*/` meshes are git-ignored (rebuild them with the script)

---

## Design finding: the wedge never clears the bore

At full open the wedge is lifted by `stroke` = 55 mm, so its bottom edge is at 55 − 33 = **22 mm** above the axis. The bore top is at 25 mm. The wedge still sits **3.0 mm inside the bore** and blocks 1.9 % of the flow area (open area 98.1 %). The script prints: `wedge bottom at full open is -3.0 mm from the bore top`.

For a full-bore gate the wedge must clear the bore completely:

> stroke ≥ bore_d/2 + wedge_d/2 = 25 + 33 = **58 mm** (plus a few mm of clearance, e.g. 60 mm).

M2's note said "stroke = bore_d + clearance". That forgot that the wedge disc is 16 mm bigger than the bore (it has to overlap the seats). This is exactly the kind of thing a fluid-volume check catches before metal is cut. **Action:** raise `stroke` in M2's `valve-params.csv` to 60 in your fork, re-check the stem length and handwheel turns (stroke / pitch) in M2/M3, then re-run Day 5 and Day 6. The answer key keeps 55 so its numbers match this guide.

**Next:** [Day 6 — boundary conditions, solve and Cv](day6-valve-cv.md)
