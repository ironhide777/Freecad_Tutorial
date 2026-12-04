# M1 · Part C — Part Design (days 4–6)

**Time:** ~6 h · **Output:** `project/C1-pump-shaft.FCStd`, `project/C2-enclosure.FCStd`, and a TNP-safe habit.
**Study:** [Creating a simple part with PartDesign](https://wiki.freecad.org/Creating_a_simple_part_with_PartDesign) (skim) · [Feature editing](https://wiki.freecad.org/Feature_editing) (read fully; it covers attachment and order rules).

## Creo/Inventor → FreeCAD map (look up only what you don't know)
| You know | FreeCAD | Wiki |
|---|---|---|
| Extrude / Cut | Pad / Pocket | [Pad](https://wiki.freecad.org/PartDesign_Pad) · [Pocket](https://wiki.freecad.org/PartDesign_Pocket) |
| Revolve / Revolve cut | Revolution / Groove | [Revolution](https://wiki.freecad.org/PartDesign_Revolution) · [Groove](https://wiki.freecad.org/PartDesign_Groove) |
| Hole (std) | Hole (threads, counterbores) | [Hole](https://wiki.freecad.org/PartDesign_Hole) |
| Blend / Sweep | Additive Loft / Pipe | [Loft](https://wiki.freecad.org/PartDesign_AdditiveLoft) · [Pipe](https://wiki.freecad.org/PartDesign_AdditivePipe) |
| Shell | Thickness | [Thickness](https://wiki.freecad.org/PartDesign_Thickness) |
| Datum plane/axis/CSYS | Datum Plane / Line / **Local Coordinate System** | [Plane](https://wiki.freecad.org/PartDesign_Plane) · [Line](https://wiki.freecad.org/PartDesign_Line) · [LCS](https://wiki.freecad.org/PartDesign_CoordinateSystem) |
| Placement refs | **Attachment** (mode + offset) | [Attachment editor](https://wiki.freecad.org/Part_EditAttachment) |
| Pattern / Mirror | Linear / Polar / Mirrored / MultiTransform | [Polar](https://wiki.freecad.org/PartDesign_PolarPattern) · [Mirrored](https://wiki.freecad.org/PartDesign_Mirrored) · [MultiTransform](https://wiki.freecad.org/PartDesign_MultiTransform) |
| Copy geometry / skeleton refs | **SubShapeBinder** | [SubShapeBinder](https://wiki.freecad.org/PartDesign_SubShapeBinder) |

## TNP-safe rules (M2 depends on these)
1. Attach sketches to **Origin planes, datum planes or LCS**, never to a model face.
2. Patterns and mirrors **before** fillets/chamfers. Fillets go last.
3. Polar pattern start angle by expression (e.g. half-pitch `=180 deg / n`). *M2 bolt holes use exactly this.*
4. Cross-body references only through **SubShapeBinder** from a skeleton body (*M2 Day 1 pattern*).

## Exercises
- **C1 Pump shaft:** one revolved profile (Revolution) → circlip Groove → keyway Pocket on a **datum plane tangent to the shaft** (offset = r, by expression) → threaded end with Hole (or a cosmetic Ø and a note). Every size is an alias.
- **C2 Enclosure:** Pad a box → **Thickness** (open top) → Pad 4 bosses using one sketch + Polar/MultiTransform → holes on an LCS. Change the wall `t`; Thickness must survive.
- **C3 Skeleton mini-test (30 min, preview of M2):** Body `Skeleton` with one LCS → second body uses a **SubShapeBinder** of that LCS → sketch on the binder. Move the LCS; the second body follows.

## Check
- [ ] C1/C2 survive a flex test with zero errors
- [ ] Every sketch is attached to a datum (Property view → Attachment shows no `Face` refs)
- [ ] C3 binder follows the LCS

**Next:** [Part D](partD-parameters-families.md)
