# M1 · Part B — Sketcher (days 2–3)

**Time:** ~4 h · **Output:** `project/B1-bracket.FCStd`, a fully constrained bracket whose every dimension comes from aliases.
**Study:** [Sketcher workbench](https://wiki.freecad.org/Sketcher_Workbench) (tool index) · [Sketcher tutorial](https://wiki.freecad.org/Sketcher_tutorial). Skim; you know sketching, so you only need the FreeCAD names.

## Only what is different from Creo/Inventor
- **No auto-dimension / intent manager.** Every DOF must be killed by you. The task panel shows the **DOF count**, and the sketch turns **green** when it's fully constrained. Aim for green every time.
- **Red = conflicting, magenta = redundant.** Click the message link in the task panel to select the culprits.
- **Construction geometry** ([toggle](https://wiki.freecad.org/Sketcher_ToggleConstruction)) for centrelines and bolt circles. Use **Symmetric** ([link](https://wiki.freecad.org/Sketcher_ConstrainSymmetric)) about a construction axis instead of pairs of distances.
- **External geometry** ([link](https://wiki.freecad.org/Sketcher_External)) = Creo "Use edge". Prefer projecting **datum planes/axes**, not model edges (TNP).
- **Carbon copy** ([link](https://wiki.freecad.org/Sketcher_CarbonCopy)) = copy another sketch's geometry + constraints. *M2 uses this to reuse your flange profile.*
- **Expressions in constraints:** click the **f(x)** button in the constraint dialog, then type `=Params.bore_d / 2`. See [Expressions](https://wiki.freecad.org/Expressions).
- Broken sketch after an edit → [Validate sketch](https://wiki.freecad.org/Sketcher_ValidateSketch).

## Exercise B1: Bracket
1. Make a spreadsheet `Params`. Give aliases to: `w`, `h`, `t`, `hole_d`, `hole_pitch`, `r_out` (right-click a cell → Properties → Alias, or [Set alias](https://wiki.freecad.org/Spreadsheet_SetAlias)).
2. Sketch an L-bracket profile with 2 holes and outer fillets. Use one symmetric constraint on the hole pair.
3. Drive every dimension with an expression. Use **zero** typed numbers, except 0/90° geometric constraints.
4. Flex test: change `w` and `hole_pitch`. The sketch must stay green.

## Check (you'll need all of these in M2 Day 1)
- [ ] You can read the DOF count and clear red/magenta constraints without guessing
- [ ] Expressions with units work (`=Params.t * 2`)
- [ ] One carbon copy done between two sketches

**Next:** [Part C](partC-part-design.md)
