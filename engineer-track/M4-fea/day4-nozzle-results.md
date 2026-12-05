# M4 · Day 4 — Nozzle results: SCF, linearisation, decision

**Time:** ~3 h · **Output:** results table, linearisation plot, fillet comparison, a short decision note in `results/nozzle-report.md`.
**Study:** [Stress concentration](https://en.wikipedia.org/wiki/Stress_concentration) · [Linearized stresses filter](https://wiki.freecad.org/FEM_PostFilterLinearizedStresses) · [Data along line](https://wiki.freecad.org/FEM_PostFilterDataAlongLine) · [Clip scalar](https://wiki.freecad.org/FEM_PostFilterClipScalar)

## 1. Where is the peak and is it real?
- Answer key result: peak von Mises **170.9 MPa** at the **inside** corner where the nozzle bore meets the shell bore. SCF ≈ 170.9 / 51.0 ≈ **3.35**.
- That inside corner is sharp in the model, so per Day 2 it's a singularity-like spot. Re-mesh at 3, 2 and 1.5 mm there. If it keeps climbing, either model the real inside radius or don't report the peak; use linearised stress instead.

## 2. Linearise through the wall (the code way)
Pressure-vessel codes don't judge the peak node. They split the stress through the wall along a **stress classification line (SCL)** into membrane (Pm / PL), membrane + bending (PL + Pb) and peak (F) parts.
1. Create a [result pipeline](https://wiki.freecad.org/FEM_PostPipelineFromResult).
2. Add [Linearized stresses](https://wiki.freecad.org/FEM_PostFilterLinearizedStresses) along a line from the shell bore to the shell OD, normal to the wall, at the nozzle edge on the y = 0 plane. Repeat on the nozzle wall.
3. Record membrane and membrane + bending. Compare with **your** licensed code's allowables (e.g. ASME VIII Div 2 Part 5). Write the allowable as a symbol (S, 1.5S, 3S...) in the repo, not a number copied from the code.

## 3. Design study (pick one)
- Fillet 0 → 8 → 16 mm (edit `fillet_r`, re-run the script): plot SCF vs fillet.
- Nozzle wall 10 → 14 mm (a reinforcement alternative to a pad).
- Change only one variable at a time and keep the junction mesh size fixed.

## 4. Decide
In 5 lines: does the junction pass with the placeholder geometry? If not, what's the cheapest change? Which result did you trust and why (mesh study, far-field check)?

> **Tip:** Creo users: this is the Creo Simulate "measure along a curve" workflow. In FreeCAD the filter does the membrane/bending split for you, so check its membrane value against a hand average along the same line once.

## Check
- [ ] Far-field check done (Day 3), peak location explained, SCL results tabled
- [ ] One design change compared before/after

**Next:** [Day 5](day5-scara-link.md)
