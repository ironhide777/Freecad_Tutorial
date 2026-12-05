# M1 · Part D extra — Inch hex bolt with four configuration tables

**Time:** ~2 h · **Output:** `tools/FASTENERS_INCH.FCStd`, rebuilt by [`tools/make_fastener_inch.py`](tools/make_fastener_inch.py).
**Study:** [Configuration Tables](https://wiki.freecad.org/Configuration_Tables) · [Expressions](https://wiki.freecad.org/Expressions) · [Additive prism](https://wiki.freecad.org/PartDesign_AdditivePrism) · [Subtractive helix](https://wiki.freecad.org/PartDesign_SubtractiveHelix)

This grows the single-table bolt from Part D into a family you'd actually use: pick **size, thread series, length and material** separately, and the model, pitch, thread length, load capacity and mass all follow.

![1/2-13 UNC x 2-1/2 in, A193 B7](images/fastener-inch-half-unc.png)

## What drives what

| Drop-down on the Body | Sheet | Columns (row 2 aliases) |
|---|---|---|
| `Size` 1/4 … 1-1/2 | `Sizes` | `D_in`, `tpi_unc`, `tpi_unf`, `tpi_8un`, `head_w_in`, `head_h_in` |
| `Series` UNC / UNF / 8UN | `Series` | `series_idx` |
| `Length` 1 … 8 in (1/4 steps) | `Lengths` | `L_in` |
| `Material` | `Materials` | `density`, `E_GPa`, `yield_ksi`, `tensile_ksi` |

`Calc` converts once to mm and holds every derived value; features only ever read `Calc`:
- `pitch = 25.4 mm / tpi`. The TPI comes from the series (`series_idx == 0 ? tpi_unc : …`); 8UN falls back to UNC below 1 in.
- `thread_len`: hex-bolt rule 2D + 1/4 in (2D + 1/2 in over 6 in long), capped at the bolt length, so short bolts come out fully threaded.
- `As_in2 = 0.7854 (D − 0.9743/n)²` (tensile stress area) → `yield_kip`, `tensile_kip`, `tensile_kN`.

`Report` reads the finished Body: the designation (e.g. `1/2-13 UNC x 2-1/2 in, ASTM A193 B7`) and `mass_kg` from `Body.Shape.Volume`. It has to be a separate sheet. If `Calc` read the Body while the Body reads `Calc`, FreeCAD reports a **cyclic dependency**.

## Geometry (no sketches to break)
Head = additive prism (6 sides, circumradius = across-flats / √3) · Shank = additive cylinder · Tip = additive cone (chamfer = 1 pitch) · Thread = subtractive helix of a 60° V profile, `Pitch = Calc.pitch`. The only sketch is the thread profile, and every vertex is located by an expression from the origin.

![1-1/4-8 8UN x 6 in, A320 L7](images/fastener-inch-114-8un.png)

## Run it
```python
TOOLS_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M1-setup-and-parametric-modelling\tools"
TEST = True      # optional: rebuilds 5 configurations and prints them
exec(open(TOOLS_DIR + r"\make_fastener_inch.py").read())
```
Tested in 1.1.4. All 5 test configurations are valid, and the stress areas match the published UNC/UNF values (1/2-13: 0.1419 in², 1/2-20: 0.1600 in², 1-1/4-8: 1.000 in²).

## Do it by hand once (the point of the exercise)
1. Build the `Sizes` table yourself and use right-click → **Configuration table** on it, as in the wiki tutorial.
2. Add a second sheet (`Series`) and a second configuration table **on the same Body**. A Body can carry several drop-downs.
3. Compare it with the script's file. The script does the same two expressions the GUI writes: `Body.<Prop>.Enum = Sheet.cells[<<A3:|>>]`, and the row-2 bind `tuple(.cells; <<B>> + str(hiddenref(Body.<Prop>) + 3); …)`.

> **Tip:** Keep the drop-down names clean and consistent (`1/2`, not `1 / 2 INCH`). They're shown to users and used as strings in the designation.

> **Tip:** Don't name aliases `L`, `P`, `W`, `h`, `c` or `D`. Several are unit symbols, and FreeCAD rejects them with "Invalid alias".

## Data rules
- Head dimensions in `fasteners-inch.csv` are **placeholders** (W = 1.5D + 1/16, H = 0.7D), not ASME B18.2.1 values. Put licensed values in `tools/fasteners-inch.local.csv` (same columns, git-ignored). The script uses it automatically.
- TPI per series and the stress-area formula are general thread data. Material strengths in `fastener-materials.csv` are typical minimums. Check the ASTM/SAE spec for your size range.

## Check
- [ ] Switch all four drop-downs; the bolt and `Report.designation` update
- [ ] UNC vs UNF on the same size: pitch and `As_in2` change, the head doesn't
- [ ] LEARNING-LOG: how this compares to a Creo family table / Inventor iPart with several key columns
