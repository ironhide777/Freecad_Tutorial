# M1 · Part A — Setup (day 1)

**Time:** ~2 h · **Output:** FreeCAD set up to feel like Creo/Inventor, plus a saved preferences backup.

| Step | Do | Study |
|---|---|---|
| 1 | Install 1.1.4 (AppImage / installer). Run it once, then close and reopen it so the config files are written. | — |
| 2 | Edit → Preferences → **Display → Navigation**: style **Siemens NX** (Creo-like) or **Revit** (Inventor-like). Turn on *Zoom at cursor*, set orbit = *Rounded*. Mouse map is in the [cheat sheet](../cheatsheets/creo-inventor-to-freecad.md). | [Mouse navigation](https://wiki.freecad.org/Mouse_navigation) |
| 3 | **General → Units:** *Standard (mm/kg/s/degree)*, decimals 3. | [Units](https://wiki.freecad.org/Units) |
| 4 | **Part Design** preferences: turn off *Allow multiple solids* (it should be off by default; this keeps you honest). **Sketcher:** turn on *Auto remove redundants*. | [Part Design prefs](https://wiki.freecad.org/PartDesign_Preferences) · [Sketcher prefs](https://wiki.freecad.org/Sketcher_Preferences) |
| 5 | View → Panels: dock **Tree view**, **Property view**, **Report view** and **Python console**. Report view = your Creo message log. Python console echoes every click as code, which is free API lessons for M7. | [Property editor](https://wiki.freecad.org/Property_editor) · [Report view](https://wiki.freecad.org/Report_view) · [Python console](https://wiki.freecad.org/Python_console) |
| 6 | Optional: build a custom toolbar with the 10 tools you use most. | [Customize](https://wiki.freecad.org/Std_DlgCustomize) |
| 7 | Back up the settings: **Preferences → General → Preference Packs → Save new…** (your own pack, so you can restore it or share it). | [Preferences Editor](https://wiki.freecad.org/Preferences_Editor) |

## Mental model to memorise (the Creo/Inventor differences)
**Document → Body → Origin → Features → Tip.**
- A **Body** = one Creo part = **one solid**.
- **Tip** = Creo's *Insert here* arrow ([Move Tip](https://wiki.freecad.org/PartDesign_MoveTip)).
- There is no separate part file per component unless you want one.

Read [Part Design workbench](https://wiki.freecad.org/PartDesign_Workbench) (intro only) and [Topological naming problem](https://wiki.freecad.org/Topological_naming_problem) (10 min). That page is why you'll attach sketches to datums, not faces.

## Check
- [ ] Rebuild one simple part from your Creo days in < 1 h. Log 3 things that felt different in LEARNING-LOG.

**Next:** [Part B](partB-sketcher.md)
