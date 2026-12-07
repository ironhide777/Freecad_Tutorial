# Valve rows for the M5 README "Verified numbers" table (W3, 2026-12-07)

Paste-ready rows (same columns as the README table: Case | Quantity | CFD | Reference | Error). All from OpenFOAM v1912 on 2 cores, `tools/foam_valve.py`; Δp history from a 300-iteration continuation of the solved cases (`tools/valve_dp_history.py`).

| Case | Quantity | CFD | Reference | Error |
|---|---|---|---|---|
| Valve fluid volume, M2 params (Day 5, `make_valve_fluid.py`, FreeCAD 1.1.4 headless, 3.4 s) | full-open / 50 % volume | 2265.51 / 2256.87 cm³ | hand (pipe + cavity − overlap − wedge − stem) 2265.46 / 2256.82 cm³ | +0.002 % |
| | open bore area at lift 55 / 27.5 mm | 98.1 % / 44.8 % | – | wedge still 3.0 mm in the bore at full open: stroke must be ≥ 58 mm |
| Valve meshes, snappyHexMesh 5 mm + 1 wall level (Day 5) | cells pipe / open100 / open50; max non-ortho | 24 120 / 33 161 / 33 295; 31° / 44° / 48° | checkMesh | Mesh OK (all three) |
| Valve calibration: straight Ø50 pipe, water 2 m/s, Re 99 219, 376 it (Day 6) | Δp between taps (−200 → +400 mm) | 439.5 Pa | Haaland smooth 424.4 Pa | +3.6 % |
| | Darcy f | 0.0185 | Haaland 0.0179 | +3.6 % |
| Gate valve 100 % open (lift 55 mm), 33 161 cells, 1500 it (cap; p residual flat at 9e-6, Uy/Uz just above 1e-5) (Day 6) | Δp valve (taps − pipe) | 193.5 Pa | – | – |
| | K; Kv; Cv | 0.098; 320.0; 370.0 | typical gate valve K ≈ 0.15 full open | 35 % lower: no seat pockets in the model |
| | K history, it 1500–1800 | constant (Δp ±0.1 Pa) | – | settled |
| Gate valve 50 % travel (lift 27.5 mm, 44.8 % area), 33 295 cells, 1500 it (cap; p residual stalled at ~2e-3, unsteady wake) (Day 6) | Δp valve | 5231 Pa | – | – |
| | K; Kv; Cv | 2.64; 61.55; 71.16 | typical K ≈ 2.1 half closed | 26 % higher: 44.8 % area, flat disc, 5 cells across the gap |
| | K history, it 1500–1800 (16 saves) | 2.631–2.646, mean 2.638 | – | ±0.29 % |
| Both valve cases | Cv/Kv; Cv from K (29.9 d²/√K) | 1.1561; 370.7 / 71.30 | 1.156; 370.0 / 71.16 | unit check ✓; +0.2 % |

Note for the README's convergence note: the p residuals quoted there (2.7e-6 / 3.6e-4) are the **second** (non-orthogonal corrector) p solve of the last iteration. The first-corrector initial residuals, which the residual plots show, are 9.3e-6 (100 %) and 2.3e-3 (50 %). The Δp history files now exist: `results/valve-open100-dp-history.csv`, `results/valve-open50-dp-history.csv`.

Typical K values are cited as text (Engineering ToolBox minor-loss table / Crane TP-410 style "8 f_T"); those sites block automated link checks, so no link.

## Files (valve, Days 5, 6, 8)
- `day5-valve-geometry-and-mesh.md`, `day6-valve-cv.md`, `day8-report-and-publish.md`
- `tools/make_valve_fluid.py`, `tools/foam_valve.py`, `tools/foamio.py` (existing), `tools/valve_dp_history.py` (new), `tools/plot_m5_results.py` (new)
- `results/valve-fluid.csv`, `results/valve-cv.csv` (existing), `results/valve-open50-dp-history.csv`, `results/valve-open100-dp-history.csv`, `results/valve-residuals.csv`, `results/valve-cv.png`, `results/valve-convergence.png`, `results/valve-velocity.png`, `results/pipe-convergence.png`, `results/valve-cfd-report.md` (new)

## Suggested README tree lines
```
  tools/valve_dp_history.py    Day 6: K / Δp at every saved iteration (is the answer settled?)
  tools/plot_m5_results.py     Day 8: charts from the CSVs (runs in FreeCAD's Python: matplotlib bundled)
  results/valve-cfd-report.md  Day 8: one-page report, valve answer key
```
