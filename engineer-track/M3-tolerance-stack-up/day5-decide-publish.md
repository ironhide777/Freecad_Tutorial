# M3 · Day 5 — Decide, close the loop, publish

**Time:** ~2–3 h · **Output:** a results table in the M3 README, revised tolerances on the M2 drawings, and a LinkedIn-ready summary.

## 1. Decide per stack
| Stack | Requirement | WC | RSS | MC ppm | Verdict | Change |
|---|---|---|---|---|---|---|
| S1 | gap ≥ 0 | | | | pass/fail | e.g. tighten top contributor X from ±0.10 to ±0.05 |

Rules of thumb to argue with:
- Tighten the **largest contributor** first (contribution chart). Loosen dims that contribute < 5 %, since they cost money for nothing.
- Safety- or pressure-related (S1 shut-off): design to WC, or show a statistical result with a stated Cpk and ppm target.
- S3 with the MMC bonus: show how much the bonus buys, which justifies the Ⓜ modifier on the drawing.

## 2. Close the loop
- Re-run `run_stacks.py` with the revised CSVs → before/after plots side by side.
- Update the M2 detail drawings (Day 5/6 sheets) to the new tolerances → re-export PDFs. Drawing and analysis must agree.

## 3. Publish
- M3 README: method, assumptions, results table, plots, one paragraph per decision.
- Short guide section: *How to do a stack-up with FreeCAD + Python* (link to the day files rather than repeating them).
- Tick the exit criteria; LEARNING-LOG entry; status → Done in engineer-track README.
- LinkedIn post: problem → 3 methods → what changed → plot.

**Hand-off:** S3 clearance → M4 (FEA contact/gap) · `stackup.py` → M8 workbench core.
