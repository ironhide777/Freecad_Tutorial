# M1 · Part D — Parameters and families (days 7–9)

**Time:** ~5 h · **Output:** `project/D1-bolt-family.FCStd` (M6–M20 from one table) + your rule for VarSet vs Spreadsheet.
**Study:** [Spreadsheet workbench](https://wiki.freecad.org/Spreadsheet_Workbench) · [VarSet](https://wiki.freecad.org/Std_VarSet) · [Expressions](https://wiki.freecad.org/Expressions) · **[Configuration Tables tutorial](https://wiki.freecad.org/Configuration_Tables)** (do it once as written, 30 min) · [App Link](https://wiki.freecad.org/App_Link)

## Decide once
| Use | When |
|---|---|
| **VarSet** | a few scalar inputs that the user tweaks in the Property view; scripted access |
| **Spreadsheet** | many params, derived formulas, tables, CSV import (**M2 `Params` is a spreadsheet**) |
| **Configuration table** | discrete variants (bolt sizes, NPS/class) selected from a drop-down |

Syntax you'll use daily: `Params.bore_d` (by name) · `<<Params>>.bore_d` (by label, needed after you relabel) · units inside: `=Params.t * 2 + 1 mm`.

## Exercise D1: Bolt family
1. Spreadsheet laid out as in the tutorial: headings in row 1, **row 2 empty**, variants from row 3 (M6, M8, M10, M12, M16, M20). Columns: `d`, `k` (head height), `s` (across flats), `L`. Use your company or free catalogue values; the shape matters, not exact data.
2. Model: hex head (Pad of a hexagon, `s` driven) + shank (Pad on head face datum) + chamfer.
3. Right-click **A2 → Configuration Table** → binds a **Configuration** property to the Body. Alias row 2 cells = headings.
4. Drive the constraints with `Sheet.d`, etc. Switch the Configuration, and it rebuilds.
5. Place 3 variants side by side: **Links** of the Body ([Make link](https://wiki.freecad.org/Std_LinkMake)), each with its own Configuration (that's the *variant link* idea in the tutorial).
6. Optional script: loop over variants and print the volume, as an API warm-up:
   ```python
   b = App.ActiveDocument.Body
   for c in b.getEnumerationsOfProperty("Configuration"):
       b.Configuration = c; App.ActiveDocument.recompute(); print(c, round(b.Shape.Volume, 1))
   ```

## Check
- [ ] Every variant rebuilds green · 3 Links shown with different sizes
- [ ] LEARNING-LOG: Configuration table vs Creo Family Table / Inventor iPart (what's missing, what's better)

**Next:** [Part E](partE-flange-family.md)
