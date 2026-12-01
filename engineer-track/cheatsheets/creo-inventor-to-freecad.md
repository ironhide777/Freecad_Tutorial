# Creo / Inventor → FreeCAD

## Mouse navigation
FreeCAD has no "Creo" or "Autodesk Inventor" style, but two built-in styles match them.
Set it: right-click empty 3D view → Navigation styles, or Edit → Preferences → Display → Navigation.

| Action | Creo | Autodesk Inventor | FreeCAD "Siemens NX" (Creo feel) | FreeCAD "Revit" (Inventor feel) |
|---|---|---|---|---|
| Rotate | MMB drag | Shift + MMB drag | MMB drag | Shift + MMB drag |
| Pan | Shift + MMB drag | MMB drag | Shift + MMB drag | MMB drag |
| Zoom | Wheel / Ctrl + MMB | Wheel | Wheel | Wheel |
| Re-centre | — | — | MMB click | MMB click |

- "OpenInventor" style in FreeCAD is modelled on the Open Inventor 3D library, **not** Autodesk Inventor. Avoid it.
- If wheel zoom feels reversed (Inventor users), tick **Invert zoom** in Navigation preferences. Turn on **Zoom at cursor**.

## Concepts
| Creo / Inventor | FreeCAD |
|---|---|
| Part file | Body (PartDesign) inside a document; one solid per Body |
| Model tree / Browser | Tree view + Property editor (Data and View tabs) |
| Insert mode (Creo) / End of Part (Inventor) | Set Tip (right-click a feature) |
| Parameters + Relations / iLogic params | Expressions on any property, VarSet, Spreadsheet aliases |
| Family table / iPart | Spreadsheet **Configuration table** (one row per variant) |
| Skeleton model / Derived part | Master sketch, ShapeBinder / SubShapeBinder |
| Extrude | Pad / Pocket |
| Revolve | Revolution / Groove |
| Sweep | Additive / Subtractive Pipe |
| Blend / Loft | Additive / Subtractive Loft |
| Shell | Thickness |
| Hole | Hole (threads, counterbore, countersink, standards) |
| Pattern | Linear / Polar Pattern, Mirrored, MultiTransform |
| Datum plane / axis / point / CSYS | Datum Plane / Line / Point, Local Coordinate System |
| Used edges / Project geometry | External geometry in Sketcher |
| Simplified rep / Level of detail | Visibility, Links, Assembly sub-assemblies |
| Drawing (.drw / .idw) | TechDraw page |

## Habits that save you from broken models
- Attach sketches to the Body's Origin planes or datum planes, not to generated faces.
- Drive dimensions from one parameter source (VarSet or Spreadsheet), not hard numbers.
- Fully constrain every sketch (solver message shows zero DOF and the sketch turns green).
- Keep feature count low and name features meaningfully (F2 to rename).
- Recompute (Ctrl+R) after big parameter changes and check for red/blue warning icons.
