# M2 · Day 6 — GD&T to ASME Y14.5-2018

**Time:** ~3 h · **Output:** GD&T on the Body, Stem and Wedge sheets, plus a short rationale per callout.
**Study (30 min):** [TechDraw GD&T](https://wiki.freecad.org/TechDraw_Geometric_dimensioning_and_tolerancing): symbol table + Unicode, tolerance indicator, datum feature. For general GD&T theory refresh: [GD&T overview (Wikipedia)](https://en.wikipedia.org/wiki/Geometric_dimensioning_and_tolerancing).

## Tools (FreeCAD 1.1 has no native FCF tool)
| Need | How | Link |
|---|---|---|
| Datum feature symbol | Balloon → Shape *Square*, End symbol *Filled triangle*, Kink length 0 | [Balloon](https://wiki.freecad.org/TechDraw_Balloon) |
| Feature control frame | Balloon → Shape *Rectangle*; text like `⌖\|⌀0.2Ⓜ\|A\|B` (each `\|` starts a new cell). Insert symbols with Customize Format Label. | [Customize Format Label](https://wiki.freecad.org/TechDraw_ExtensionCustomizeFormat) |
| Basic dimension | Dimension → **Theoretically exact** (draws the box) | [Length dimension](https://wiki.freecad.org/TechDraw_LengthDimension) |
| Alternative | **Templater** addon → Tolerance Frame tool. Compare it with the balloon route. | [Templater](https://codeberg.org/chennes/Templater) |

Tip: set the default Balloon shape to Rectangle in [Preferences](https://wiki.freecad.org/TechDraw_Preferences) for this session.

## Callouts to apply
| Part | Datum / control | Function it protects |
|---|---|---|
| Body | **A** = inlet flange face (flatness), **B** = bore axis, **C** = bonnet face | Sealing on the pipe flange; bonnet joint |
| Body | ⟂ C to A; bonnet holes ⌖ Ø at MMC \| C \| B (basic BC + angles) | Studs assemble; even gasket load |
| Body | Seat faces: ⌓ surface profile \| A \| B | Wedge contact = shut-off |
| Stem | ↗ circular runout of the packing Ø to its own axis | Packing life, no leak |
| Wedge | ⌓ profile of the seat faces; ⌖ of the T-slot to the wedge centre | Seats evenly; feeds M3 stack S1 |

For each row, write 1–2 lines in the M2 README: *why this control and not a ± dimension*. That paragraph is the portfolio value.

## Finish M2
- [ ] Re-export PDFs/DXFs · STEP export of the assembly ([Std Export](https://wiki.freecad.org/Std_Export))
- [ ] README results section: renders, GIF, drawing thumbnails, "FreeCAD vs Creo/Inventor" notes (e.g. no native FCF, no global interference, BOM via Assembly)
- [ ] Tick the M2 exit criteria; LEARNING-LOG entry; status → Done in engineer-track README

**Next milestone:** [M3 tolerance stack-up](../M3-tolerance-stack-up/README.md). Your Day 6 tolerances are its inputs.
