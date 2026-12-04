# M2 · Day 5 — TechDraw: GA + detail drawings

**Time:** ~4 h · **Output:** 4 sheets (GA, Body, Stem, Wedge) as PDF + DXF.
**Study:** [TechDraw workbench](https://wiki.freecad.org/TechDraw_Workbench) (tool index) and [General examples](https://wiki.freecad.org/TechDraw_General_Examples).

## 0. Set up for ASME once (10 min)
[TechDraw Preferences](https://wiki.freecad.org/TechDraw_Preferences): Dimensions → Standard and Style = **ASME inlined**. Projection = **Third angle**. Units mm. Decimal places 2.

## 1. GA sheet
1. New page from template: **ANSI B landscape** ([Page from template](https://wiki.freecad.org/TechDraw_PageTemplate)). Fill the title block ([Fill template fields](https://wiki.freecad.org/TechDraw_FillTemplateFields)).
2. [Projection group](https://wiki.freecad.org/TechDraw_ProjectionGroup) of the **Assembly**: front, top and an iso.
3. [Section view](https://wiki.freecad.org/TechDraw_SectionView) through the stem axis (front view → section A-A). It shows the wedge, seats, stem and packing. Set hatch on the cut faces.
4. [Balloons](https://wiki.freecad.org/TechDraw_Balloon) on each part, with text = the BOM item number.
5. BOM table: select the BOM spreadsheet → [Spreadsheet View](https://wiki.freecad.org/TechDraw_SpreadsheetView). Set the cell range.
6. Overall dims only: face-to-face, height open/closed, handwheel Ø.

## 2. Detail sheets (Body, Stem, Wedge)
- Views + sections + a [Detail view](https://wiki.freecad.org/TechDraw_DetailView) of the seat pocket.
- [Dimensions](https://wiki.freecad.org/TechDraw_Dimension): tolerances are in the dimension dialog. Read [Length dimension → Tolerancing](https://wiki.freecad.org/TechDraw_LengthDimension) for Equal tolerance, Over/Under tolerance and Arbitrary tolerance text. For a fit, use arbitrary text such as `f7` on the stem Ø and `H8` on the bonnet bore (choose the limits from your own fit table; don't copy ISO 286 into the repo).
- Stem thread: [Cosmetic thread, bolt side](https://wiki.freecad.org/TechDraw_ExtensionThreadBoltSide) + a note "Tr20×4 – 7e" (or your choice).
- Leave room for the Day 6 GD&T frames.

## 3. Export
Each page: [Export PDF](https://wiki.freecad.org/Std_PrintPdf) and [Export DXF](https://wiki.freecad.org/TechDraw_ExportPageDXF) into `drawings/`.

## Checks
- [ ] Every part has a balloon, and every balloon matches a BOM row
- [ ] Sections are hatched and the section line is labelled
- [ ] Changing `bore_d` updates the drawings (check that dims re-attach; re-pick any broken one and log it, since TechDraw references can break like TNP)

**Next:** [Day 6](day6-gdt.md)
