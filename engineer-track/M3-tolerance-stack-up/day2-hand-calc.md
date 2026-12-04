# M3 · Day 2 — Worst case, RSS and MRSS by hand (FreeCAD Spreadsheet)

**Time:** ~2 h · **Output:** `stackup-handcalc.FCStd` with one sheet per stack, matching `stackup.py` to 3 decimals.

## Sheet layout (one row per dimension)
| A name | B sign | C nominal | D tol+ | E tol− | F mean = C + (D−E)/2 | G tol = (D+E)/2 | H sign·mean | I tol² |
|---|---|---|---|---|---|---|---|---|

Totals (with [aliases](https://wiki.freecad.org/Spreadsheet_SetAlias)):
- `gap_mean` = `=sum(H2:H10)`
- `wc_tol` = `=sum(G2:G10)` → WC range = gap_mean ± wc_tol
- `rss_tol` = `=sqrt(sum(I2:I10))`
- `mrss_tol` = `=1.5 * rss_tol`

`sum()` over ranges and `sqrt()` work in FreeCAD 1.1.4 (tested). See [Expressions](https://wiki.freecad.org/Expressions) for the full function list.

## Write down the assumptions (README)
- RSS assumes each tolerance = ±3σ, independent, centred, roughly normal.
- MRSS factor 1.5 (Bender) is a pragmatic allowance for shifted means; say when you'd trust it.
- WC is the right answer when the count is small (< 4–5 dims) or when a failure is safety-critical. That is a fair call for an offshore pressure-retaining valve.

## Optional: link to the model
Reference the M2 parameters directly, e.g. `=<<Params>>.wedge_t`, by keeping the hand-calc sheet inside `gate-valve.FCStd`. Then the stack updates when the design changes.

## Check
- [ ] Sheet totals = `stackup.py` output (WC, RSS, MRSS) for S1–S3

**Next:** [Day 3](day3-monte-carlo.md)
