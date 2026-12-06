# M4 · Day 2 — Mesh convergence and singularities

**Time:** ~2 h · **Output:** `results/convergence.csv`, a plot of result vs nodes, and one paragraph on what you trust.
**Study:** [Mesh region (Mesh Refinement)](https://wiki.freecad.org/FEM_MeshRegion) · [Gmsh mesh](https://wiki.freecad.org/FEM_MeshGmshFromShape) · [Stress concentration](https://en.wikipedia.org/wiki/Stress_concentration)

## The idea in one paragraph
A real result settles as the mesh gets finer. A singularity keeps climbing. You must be able to tell them apart before you report any peak stress. Creo Simulate's p-adaptive "converged to 5 %" does this automatically by raising polynomial order. In FreeCAD you do it by h-refinement, and you choose where.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Model | Day 1 cantilever, 1 kN tip load | – | `cantilever.FCStd` |
| Mesh sizes | 20, 10, 6, 4 | mm | study plan (halve roughly each time) |
| Quantities to track | tip δ, σx mid-span top, peak von Mises at the wall | – | one real displacement, one real stress, one suspect peak |
| Acceptance | < 2–5 % change between the last two meshes | – | common practice; your company procedure may set it |

### 2. Before you start
- Open `cantilever.FCStd` from Day 1. Units Standard (mm, kg, s, degree).
- Make a table (spreadsheet or paper): mesh size, nodes, tip δ, σx mid, peak vM.

### 3. Steps

1. **Coarsest mesh.** Double-click the mesh object in the tree. *Max element size* `20 mm`, *Element order* 2nd → *Apply*.
   - *You should see:* about **1 160 nodes**.
2. **Solve.** `Solve → Run Solver`.
3. **Record three numbers.** Double-click the result:
   - *Abs displacement* max → tip δ.
   - *Stress xx* at x = 250, top face → σx mid. Use `Results → Post Pipeline From Result` then `Results → Data at Point Clip Filter` at (250, 10, 40), or the Python console (see step 6).
   - *von Mises* max → peak (it sits on the fixed face).
4. **Refine and repeat.** 10, 6, 4 mm. Re-mesh (*Apply* in the Gmsh dialog), run, record.
5. **Plot.** Each quantity vs node count, log x-axis. Save `results/convergence.png`.
6. **Script version (same study, headless):**
   ```python
   M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
   # SIZES = [20, 10, 6, 4, 3]     # optional
   exec(open(M4_DIR + r"\convergence.py").read())
   ```
   It re-uses the cantilever from `fem_verify.py` and writes `results/convergence.csv`.
7. **Local refinement (practice for Day 3).** `Mesh → Mesh Refinement` ([Mesh region](https://wiki.freecad.org/FEM_MeshRegion)): select the fixed face, size `2 mm`, keep the global size at 10 mm. Re-mesh. *You should see:* small elements only near the wall. Expect the peak at the wall to climb again while δ stays put (not in the verified table; check it yourself).

### 4. Checkpoints (verified on FreeCAD 1.1.4)

| Max size | Nodes | Tip δ (hand 1.860) | σx mid-span (hand 46.88) | Peak von Mises at wall |
|---|---|---|---|---|
| 20 mm | 1 158 | 1.8624 | 47.09 | 96.0 |
| 10 mm | 4 818 | 1.8646 | 46.87 | 95.4 |
| 6 mm | 18 630 | 1.8655 | 46.87 | 106.5 |
| 4 mm | 52 083 | 1.8659 | 46.86 | 114.8 |

**Read it:**
- **Deflection and mid-span stress converge.** Even the coarse mesh is within 0.5 %. These are real numbers.
- **Peak stress at the fixed face keeps climbing.** A fully fixed face stops Poisson contraction, which makes a re-entrant corner with theoretically infinite stress. Refining just finds a bigger number. That's a **singularity**, not a result.
- Other singularities: point loads, point/edge constraints, sharp re-entrant corners with no fillet (you'll see one in the nozzle bore on Day 4).

### 5. Common errors and fixes
| What you see | Cause | Fix |
|---|---|---|
| Node count doesn't change when you edit the size | The mesh wasn't regenerated. | Press *Apply* in the Gmsh dialog (or `Results → Purge Results`, then re-mesh). |
| Mid-span stress jumps around between meshes | You read the max of the face, not the same point each time. | Probe the same coordinates every time (filter or script). |
| Peak "converges" at 20 mm then jumps | Too few points on the curve to judge. | Use at least 4 meshes; judge the trend, not one pair. |

### 6. Outputs
- `results/convergence.csv`, `results/convergence.png`
- One paragraph in your notes: which numbers you'd put in a report, and which you wouldn't.

## Rules you'll use for the rest of M4
- Refine until the quantity you report changes < 2–5 % between the last two meshes. Refine locally with a Mesh Refinement, not everywhere.
- Report stress **away** from supports and loads (St-Venant: ~1 section depth away), or model the real fillet.
- Plot it: quantity vs node count (log x). A flat line is convergence; a line still going up is a singularity.

## Check
- [ ] Plot saved to `results/convergence.png`
- [ ] One paragraph: which numbers you'd put in a report, and which you would not

**Next:** [Day 3](day3-nozzle-setup.md)
