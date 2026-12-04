# M2 · Day 3 — Assembly and motion

**Time:** ~3 h · **Output:** `Assembly` with grounded body, all joints, wedge travels the full stroke when you turn the handle. A GIF of it opening.

**Study first (20 min):** [Assembly workbench](https://wiki.freecad.org/Assembly_Workbench), especially the **vise example**. It is the same mechanism as a rising-stem valve (lever screw = stem, movable jaw = wedge, crank = handle).

## Steps
1. **Assembly → New Assembly.** Drag the Bodies into it, or use [Insert Component](https://wiki.freecad.org/Assembly_InsertLink). Ground **ValveBody** ([Toggle Grounded](https://wiki.freecad.org/Assembly_ToggleGrounded)).
2. Add a non-solid helper **`Handle`** (Part → Primitives → Line, or a wire like the vise's `Crank`) on the stem axis above the bonnet. It carries the input rotation.
3. Joints, in this order (pick the LCS / circular edges so the joint frame lands on the stem axis):

| Joint | Between | Notes | Wiki |
|---|---|---|---|
| Fixed | Gasket – ValveBody | on `LCS_BonnetFace` | [Fixed](https://wiki.freecad.org/Assembly_CreateJointFixed) |
| Fixed | Bonnet – Gasket | offset `gasket_t` if you skipped the gasket | |
| Revolute | Handle – Bonnet | on the stem axis | [Revolute](https://wiki.freecad.org/Assembly_CreateJointRevolute) |
| Slider | Wedge – ValveBody | along Z; **Min = 0, Max = `stroke`** (check the sign) | [Slider](https://wiki.freecad.org/Assembly_CreateJointSlider) |
| Screw | Wedge (slider) – Handle (revolute) | pitch = `stem_pitch` | [Screw](https://wiki.freecad.org/Assembly_CreateJointScrew) |
| Cylindrical | Stem – Bonnet bore | | [Cylindrical](https://wiki.freecad.org/Assembly_CreateJointCylindrical) |
| Parallel | Stem – Handle | transfers rotation, as in the vise | |
| Distance (0) | Stem head face – Wedge T-slot face | stem rises with the wedge | |
| Fixed | Handwheel – Stem | on the square end | |
| Fixed | Gland – Bonnet | at the stuffing-box top, offset ≈ `sb_depth − packing` | |
| Fixed | Studs/nuts | to their holes | |

4. Drag the handwheel or wedge: the wedge should travel 0 → `stroke` and stop at the limits. **Solve Assembly** if it lags.
5. **GIF:** change the wedge **Slider** to **Fixed** (as the wiki's *Drive the crank* section does), then loop its offset in the Python console:
   ```python
   import FreeCAD as App, FreeCADGui as Gui
   j = App.ActiveDocument.getObjectsByLabel("Fixed_Wedge")[0]   # your joint label
   v = Gui.ActiveDocument.ActiveView
   for i, z in enumerate(range(0, 56, 2)):                      # 0 → stroke
       j.Offset1.Base.z = z            # if it moves the wrong way, use -z or Offset2
       App.ActiveDocument.recompute(); Gui.updateGui()
       v.saveImage(f"/tmp/frames/f{i:03d}.png", 1200, 800, "White")
   ```
   Then `magick -delay 6 -loop 0 /tmp/frames/*.png renders/opening.gif` (ImageMagick) or ScreenToGif on Windows. Change the joint back to Slider afterwards.
   *1.1 also has* [Assembly → Simulation](https://wiki.freecad.org/Assembly_CreateSimulation) *for motion playback; try it and log how it compares.*

## Gotchas
- One joint frame on the wrong edge flips the part: use the **reverse** button in the joint task panel.
- Redundant constraints (Slider + Cylindrical on the same axis chain) make the solver jumpy. The wiki's crank *Note* explains it.
- Fasteners as Links: ground them via Fixed joints, or put them in a sub-assembly with the bonnet.

**Next:** [Day 4](day4-exploded-bom-interference.md)
