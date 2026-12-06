# M3 · Day 2 — Worst case, RSS and MRSS by hand (FreeCAD Spreadsheet)

**Time:** ~2 h · **Output:** `stackup-handcalc.FCStd` with one sheet per stack plus a Summary sheet, matching `stackup.py` to 3 decimals.
**Study:** [Spreadsheet workbench](https://wiki.freecad.org/Spreadsheet_Workbench) · [Expressions](https://wiki.freecad.org/Expressions) (function list, `<<Label>>` references) · [Set alias](https://wiki.freecad.org/Spreadsheet_SetAlias)

## The formulas
- **Mean of a row** (unequal limits → equal bilateral): mean = nominal + (tol+ − tol−)/2, tol = (tol+ + tol−)/2.
- **WC:** gap_mean = Σ(sign·mean); WC tolerance = Σ tol → WC range = gap_mean ± wc_tol.
- **RSS:** √Σ tol², assuming each tolerance = ±3σ, independent, centred, roughly normal.
- **Modified RSS:** 1.5 × RSS (Bender factor), a pragmatic allowance for shifted means.
- **Statistical σ per row:** normal → tol / (3·Cpk); uniform → tol / √3. σ_stack = √Σσ². Z = (gap_mean − LSL)/σ_stack.

## Write down the assumptions (README)
- RSS assumes each tolerance = ±3σ, independent, centred, roughly normal.
- MRSS factor 1.5 (Bender) is a pragmatic allowance for shifted means; say when you'd trust it.
- WC is the right answer when the count is small (< 4–5 dims) or when a failure is safety-critical. That is a fair call for an offshore pressure-retaining valve.

> **Creo/Inventor map:** Creo has EZtolerance/CETOL and Inventor has the Tolerance Analysis add-in. Here you build the equivalent yourself in a parametric sheet that lives in the `.FCStd`, which is the point of the portfolio piece.

---

## Procedure

### Required information
| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| Each row: name, sign, nominal, tol+, tol−, distribution, Cpk | as in `stacks/S*.csv` | mm | Day 1 CSVs (your M2 drawing limits; repo values are PLACEHOLDERS) |
| LSL per stack | S1 0 · S2 3.0 · S3 0 · S3-bonus 0 | mm | requirement from Day 1 (PLACEHOLDER for S2) |
| MRSS factor | 1.5 | – | Bender; an assumption, state it |

### Before you start
- Edit → Preferences → General → Units: **Metric small parts & CNC**, decimals **4**.
- Switch to the **Spreadsheet** workbench (workbench selector in the toolbar).
- File → New. Save at once as `stackup-handcalc.FCStd` in the M3 folder.

### Sheet layout (one row per dimension, row 1 = headers)
| Col | Header | Formula in row *i* (row 2 shown) |
|---|---|---|
| A | name | text, e.g. `body_seat_to_bonnet_face` |
| B | sign | `1` or `-1` |
| C | nominal | `120` |
| D | tol_plus | `0.1` |
| E | tol_minus | `0.1` |
| F | mean | `=C2 + (D2 - E2) / 2` |
| G | tol | `=(D2 + E2) / 2` |
| H | sign*nominal | `=B2 * C2` |
| I | sign*mean | `=B2 * F2` |
| J | tol^2 | `=G2 ^ 2` |
| K | distribution | text `normal` or `uniform` |
| L | cpk | `1` |
| M | sigma | normal: `=G2 / (3 * L2)` · uniform: `=G2 / sqrt(3)` |
| N | sigma^2 | `=M2 ^ 2` |
| O | contrib % | `=100 * N2 / sum(N2:N5)` (N5 = last data row) |

Totals block, starting **two rows below the last data row** (S1: rows 2–5 are data, totals start at row 7; S2/S3: rows 2–6, totals from row 8). Put the alias name as text in column A and the formula in column B, then give the B cell that alias:

| A (text) | B (formula), S1 ranges | Alias on B |
|---|---|---|
| gap_nominal | `=sum(H2:H5)` | `gap_nominal` |
| gap_mean | `=sum(I2:I5)` | `gap_mean` |
| wc_tol | `=sum(G2:G5)` | `wc_tol` |
| wc_min | `=gap_mean - wc_tol` | `wc_min` |
| wc_max | `=gap_mean + wc_tol` | `wc_max` |
| rss_tol | `=sqrt(sum(J2:J5))` | `rss_tol` |
| rss_min | `=gap_mean - rss_tol` | `rss_min` |
| mrss_tol | `=1.5 * rss_tol` | `mrss_tol` |
| mrss_min | `=gap_mean - mrss_tol` | `mrss_min` |
| sigma_stat | `=sqrt(sum(N2:N5))` | `sigma_stat` |
| lsl | `0` | `lsl` |
| z_lsl | `=(gap_mean - lsl) / sigma_stat` | `z_lsl` |

### Steps
1. **Create the sheet.** Spreadsheet → **New Spreadsheet** ([CreateSheet](https://wiki.freecad.org/Spreadsheet_CreateSheet)).
   *You should see:* `Spreadsheet` in the tree. Select it, press **F2**, rename it `S1`.
2. **Open it.** Double-click `S1` in the tree.
   *You should see:* a grid tab with a **Contents** field and an **Alias** field above the grid.
3. **Headers.** Click A1 and type `name`, Tab, `sign`, Tab … through O1 `contrib %` (table above).
4. **Data rows.** Type the four S1 rows from `stacks/S1.csv` into A2:E5, K2:L5. Type formulas F–J and M–O for row 2, then copy row 2's F2:J2 and M2:O2 (Ctrl+C) and paste into rows 3–5 (Ctrl+V). References shift with the row.
   *You should see:* F2 = `120`, G2 = `0.1`, F5 = `14.525` (wedge +0.05/−0), M5 = `0.01443…` (uniform: 0.025/√3).
5. **Totals.** In A7 type `gap_nominal`, in B7 type `=sum(H2:H5)`. With B7 selected, type `gap_nominal` in the **Alias** field and press Enter ([Set alias](https://wiki.freecad.org/Spreadsheet_SetAlias)). Repeat for rows 8–18 from the totals table.
   *You should see:* the B cells turn into named cells; `=gap_mean - wc_tol` evaluates without error once both aliases exist.
6. **Recompute.** Press Ctrl+R or Edit → **Recompute** ([Std Refresh](https://wiki.freecad.org/Std_Refresh)).
   *You should see (S1):* gap_nominal **0.5**, gap_mean **0.475**, wc_tol **0.255**, wc_min **0.22**, wc_max **0.73**, rss_tol **0.1397**, rss_min **0.3353**, mrss_tol **0.2096**, mrss_min **0.2654**, sigma_stat **0.0447**, z_lsl **10.62**. Contributions: 55.6 / 13.9 / 20.1 / 10.4 %.
7. **Repeat for S2, S3, S3-bonus.** New spreadsheet each, renamed `S2`, `S3`, `S3-bonus`. Ranges run to row 6 (5 data rows), totals from row 8. Set `lsl` = 3 on S2.
8. **Summary sheet.** New spreadsheet, rename `Summary`. Row 1: `stack`, `gap_nominal`, `gap_mean`, `wc_tol`, `wc_min`, … Row 2: `S1`, then `=<<S1>>.gap_nominal`, `=<<S1>>.gap_mean`, … (the `<<Label>>` form is needed for a label with a `-`, like `<<S3-bonus>>.wc_min`; see [Expressions](https://wiki.freecad.org/Expressions)).
   *You should see:* Summary C2 (gap_mean of S1) = 0.475, the same as the S1 sheet.
9. **Save** (Ctrl+S).
10. **Check against the script / or build it all automatically.** The answer key builds the same file and compares every total with `stackup.py`:
    ```python
    M3_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M3-tolerance-stack-up"
    exec(open(M3_DIR + r"\tools\make_handcalc.py").read())
    ```
    Headless: `freecadcmd tools/make_handcalc.py` from the M3 folder. It **overwrites** `stackup-handcalc.FCStd`, so save your own version under another name first (e.g. `stackup-handcalc-mine.FCStd`) if you want to keep it.
    *You should see:* one line per total, `sheet 0.2200   stackup.py 0.2200   OK`, `contributions match: True` per stack, then `ALL MATCH to 3 decimals`.

### Optional: link to the model
Reference the M2 parameters directly, e.g. `=<<Params>>.wedge_t`, by keeping the hand-calc sheet inside `gate-valve.FCStd`. Then the stack updates when the design changes.

### Checkpoints (verified, FreeCAD 1.1.4, `make_handcalc.py` → `ALL MATCH to 3 decimals`)
| Stack | gap_mean | wc_min | wc_max | rss_tol | mrss_min | sigma_stat | z_lsl |
|---|---|---|---|---|---|---|---|
| S1 (LSL 0) | 0.4750 | 0.2200 | 0.7300 | 0.1397 | 0.2654 | 0.0447 | 10.62 |
| S2 (LSL 3.0) | 3.9000 | **2.9500** | 4.8500 | 0.4555 | 3.2167 | 0.2535 | 3.55 |
| S3 (LSL 0) | 0.0925 | 0.0100 | 0.1750 | 0.0407 | 0.0315 | 0.0164 | 5.65 |
| S3-bonus (LSL 0) | 0.0925 | **−0.0150** | 0.2000 | 0.0615 | 0.0003 | 0.0225 | 4.12 |

S2 fails on worst case (2.95 < 3.0). S3-bonus goes negative on worst case. Both are decided on Day 5.

### Common errors and fixes
- **A negative value with a unit becomes text.** Typing `-0.03 mm` in a cell stores the text "-0.03 mm", not a number, and formulas that use it fail. Type `=-0.03 mm` (leading `=`). Plain `-1` (no unit) in the sign column is read as a number.
- **Small values show in µm or as 0.** Set Preferences → General → Units → *Metric small parts & CNC*, decimals 4, then reopen the sheet.
- **A sheet label with a dash.** Refer to it as `=<<S3-bonus>>.wc_min` (the `<<label>>` form, tested). Without the brackets the dash is not part of a name.
- **A new loop row is not counted.** The sum ranges are typed (`H2:H5`). After adding a row, edit every range in the totals block (tip, not a hit error).

### Outputs
- `stackup-handcalc.FCStd` (sheets `S1`, `S2`, `S3`, `S3-bonus`, `Summary`) in the M3 folder.
- README: the assumption notes above.

**Next:** [Day 3](day3-monte-carlo.md)
