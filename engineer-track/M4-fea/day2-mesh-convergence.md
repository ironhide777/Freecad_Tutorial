# M4 · Day 2 — Mesh convergence and singularities

**Time:** ~2 h · **Output:** `results/convergence.csv`, a plot of result vs nodes, and one paragraph on what you trust.

## 1. Run the study
```python
M4_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M4-fea"
exec(open(M4_DIR + r"\convergence.py").read())
```
It solves the Day 1 cantilever at 20, 10, 6 and 4 mm max element size. Change the sizes with `SIZES = [...]` before the `exec`.

What it showed on 1.1.4:

| Max size | Nodes | Tip δ (hand 1.860) | σx mid-span (hand 46.88) | Peak von Mises at wall |
|---|---|---|---|---|
| 20 mm | 1 158 | 1.8624 | 47.09 | 96.0 |
| 10 mm | 4 818 | 1.8646 | 46.87 | 95.4 |
| 6 mm | 18 630 | 1.8655 | 46.87 | 106.5 |
| 4 mm | 52 083 | 1.8659 | 46.86 | 114.8 |

## 2. Read it
- **Deflection and mid-span stress converge.** Even the coarse mesh is within 0.5 %. These are real numbers.
- **Peak stress at the fixed face keeps climbing.** A fully fixed face stops Poisson contraction, which makes a re-entrant corner with theoretically infinite stress. Refining just finds a bigger number. That is a **singularity**, not a result.
- Other singularities: point loads, point/edge constraints, sharp re-entrant corners with no fillet (you'll see one in the nozzle bore on Day 4).

## 3. Rules you'll use for the rest of M4
- Refine until the quantity you report changes < 2–5 % between the last two meshes. Refine locally with a [Mesh region](https://wiki.freecad.org/FEM_MeshRegion), not everywhere.
- Report stress **away** from supports and loads (St-Venant: ~1 section depth away), or model the real fillet.
- Plot it: quantity vs node count (log x). A flat line is convergence; a line still going up is a singularity.

> **Tip:** Creo Simulate's p-adaptive "converged to 5 %" does the same thing automatically, by raising polynomial order. In FreeCAD you do it by h-refinement, and you have to choose the location yourself.

## Check
- [ ] Plot saved to `results/convergence.png`
- [ ] One paragraph: which numbers you'd put in a report, and which you would not

**Next:** [Day 3](day3-nozzle-setup.md)
