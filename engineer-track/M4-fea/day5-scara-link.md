# M4 · Day 5 — SCARA arm link: static and modal

**Time:** ~3 h · **Output:** `scara-link.FCStd`, deflection/stress table, first 3 mode shapes (images), a note on speed limits for M6.
**Study:** [Self weight](https://wiki.freecad.org/FEM_ConstraintSelfWeight) · [Centrifugal load](https://wiki.freecad.org/FEM_ConstraintCentrif) · [CalculiX solver (frequency analysis)](https://wiki.freecad.org/FEM_SolverCalculiX)

## 1. Model the link (Part Design, M1 skills)
Choose your own numbers and put them in a spreadsheet (placeholders to start):
- Aluminium 6061-T6 link, 300 mm between bearing bores, 60 × 25 mm section, 2 lightening pockets.
- Bore 1 (shoulder): Ø 35, bore 2 (elbow): Ø 30.
- Payload + forearm at the elbow: 3 kg.

## 2. Static case
- Fixed on the shoulder bore face (stiff approximation; note it in the report). Better: fix a small rigid ring, or the bearing seat faces only.
- Force at the elbow bore = payload × g × dynamic factor (start with 2, for acceleration).
- Add Self weight.
- Report: tip deflection, max von Mises **away from the bore edges**, and safety factor on yield. Hand check: treat it as a cantilever with the pocketed section's I at the root.

## 3. Modal case
- Copy the analysis, set solver analysis type to **frequency**, 6 modes. Keep the same fixture, add the payload as a point mass, or (simpler) raise the link density to account for it and say so.
- Hand check mode 1 with the cantilever formula: f₁ = (1.875²/2π)·√(EI/ρAL⁴). The verification suite already proved this to 0.25 %.
- Mode shapes: in-plane bending, out-of-plane bending, torsion. Which one is lowest, and why (section aspect ratio)?

## 4. Why it matters for M6
A rule of thumb: keep the first mode > 2–3 × the highest move frequency you command, or the arm rings at the end of every move. Write the frequency limit into the M6 notes.

> **Tip:** Inventor "Modal analysis" gives the same numbers. Check that FreeCAD's mode 1 isn't a rigid-body (0 Hz) mode. If it is, the fixture is missing.

## Check
- [ ] Static result within 10 % of the cantilever hand calc (pockets explain the gap)
- [ ] Modes 1–3 tabled with images; mode 1 vs hand calc

**Next:** [Day 6](day6-stem-buckling.md)
