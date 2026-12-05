# M1 — Setup, Sketcher, Part Design and Parameters

**Duration:** ~2 weeks · **Version:** FreeCAD 1.1.4 · **Before this:** Part 1 workbook, or experience in another CAD tool

## Objectives
By the end of M1 you can:
1. Configure FreeCAD to feel like Creo/Inventor (navigation, units, templates, toolbars).
2. Explain FreeCAD's document model: Document → Body → Origin → Features → Tip.
3. Build fully constrained sketches and know how the solver reports DOF and conflicts.
4. Model any machined part with Part Design features, datums and patterns.
5. Drive a model from parameters (VarSet / Spreadsheet aliases + expressions).
6. Build a family of parts from a **Configuration table** (FreeCAD's family table).
7. Avoid topological-naming breakage by design.

## Part A — Setup (day 1)
Full step-by-step guide: [partA-setup.md](partA-setup.md)
- [ ] Install FreeCAD 1.1.4 from freecad.org/downloads.php
- [ ] Navigation: **Siemens NX** (Creo feel) or **Revit** (Inventor feel). See the cheat sheet.
- [ ] Preferences → General → Units: Standard (mm, kg, s, degree), decimals = 3
- [ ] Preferences → Display → Navigation: Zoom at cursor ON
- [ ] Start a new document, open Part Design, explore Tree view, Property editor, Report view and Python console (View → Panels)
- [ ] Check: rebuild a simple part you know (from your old CAD tool or the workbook) in under an hour

## Part B — Sketcher deep dive (days 2–3)
Full step-by-step guide: [partB-sketcher.md](partB-sketcher.md)
- Constraints: coincident, point-on-object, horizontal/vertical, parallel, perpendicular, tangent, equal, symmetric, distance, radius/diameter, angle, lock.
- Construction geometry, external geometry, carbon copy.
- Reading the solver: DOF count, redundant and conflicting constraints.
- Expressions inside constraints (`=Params.Bore / 2`).

**Exercise B1:** A bracket profile, fully constrained, every dimension driven by named parameters.

## Part C — Part Design (days 4–6)
Full step-by-step guide: [partC-part-design.md](partC-part-design.md)
- Body, Origin, Tip, single-solid rule.
- Pad, Pocket, Revolution, Groove, Hole, Loft, Pipe, Helix, Fillet, Chamfer, Draft, Thickness.
- Datum plane / line / point, Local Coordinate System, attachment modes and offsets.
- Linear / Polar Pattern, Mirrored, MultiTransform.
- ShapeBinder / SubShapeBinder to reference another Body.

**Exercise C1:** A pump shaft with keyway, circlip groove and threaded end (Revolution + Groove + Pocket + Hole).
**Exercise C2:** A sheet-metal style enclosure shell using Thickness, then holes patterned on a datum.

## Part D — Parameters and families (days 7–9)
Full step-by-step guide: [partD-parameters-families.md](partD-parameters-families.md)
Extra: [inch hex bolt with size, thread series, length and material drop-downs](partD-extra-inch-fastener.md)
- VarSet vs Spreadsheet: when to use each.
- Aliases and expressions (`<<Params>>.OD`).
- Spreadsheet **Configuration table**: one row per variant, switch with a single property.
- App Links to place several variants side by side.

**Exercise D1:** Bolt family (M6–M20) from one table.

## Part E — Project: ASME B16.5 weld-neck flange family (days 10–14)
Full step-by-step guide: [partE-flange-family.md](partE-flange-family.md)
Build one flange model that switches NPS and pressure class from a table.

- Fill `flange-table.csv` from your copy of ASME B16.5 (dimensions are not reproduced here).
- Import it into a Spreadsheet with `tools/make_flange_table.py`, turn it into a Configuration table.
- Model: revolved hub/flange profile, raised face, bolt holes on a polar pattern, bore.
- Every dimension comes from the table. No hard numbers in sketches.

**Acceptance criteria**
- [ ] Switching NPS/class rebuilds with zero errors for every row
- [ ] All sketches fully constrained and attached to Origin/datum planes
- [ ] STEP export of 3 variants
- [ ] Renders/GIF of the family switching
- [ ] Write-up: what Creo/Inventor workflow this replaces and what was different

## What to publish
- `.FCStd` + `.step` files in `M1-setup-and-parametric-modelling/project/`
- GIF of the configuration switching
- LinkedIn post: problem → method → result → GIF

## Notes
Add discoveries and gotchas to `../LEARNING-LOG.md` as you go.
