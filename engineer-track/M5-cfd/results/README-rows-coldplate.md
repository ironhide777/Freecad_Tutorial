# Cold plate rows for the M5 README "verified numbers" table (from W2, 2026-12-07)

Table columns as in the README: | Case | Quantity | CFD | Reference | Error |

| Cold plate, 1 of 4 channels, half model, laminar Re 518.6, 36 000 cells, buoyantSimpleFoam ρ const g = 0, 223 it (Day 7) | outlet bulk ΔT | 5.759 K | Q/(ṁcp) 5.759 K | −0.00 % |
| | heat picked up / mass flow | 50.00 W / 2.0771e-3 kg/s | 50 W / 2.0771e-3 | 0.00 % |
| | developed dp/dx (x 150–240 mm) | 198.0 Pa/m | 200.2 Pa/m | −1.09 % |
| | Darcy f·Re, aspect 0.5 | 61.51 | Shah & London 62.19 (exact series 62.192) | −1.09 % |
| | inlet–outlet Δp per channel | 57.3 Pa | 50.0 Pa developed only (+ entrance) | – |
| | max floor T (fluid only, no CHT) | 81.38 °C at outlet floor/side-wall corner | – (Richardson 81.96 °C) | – |
| Cold-plate mesh study, half cross-section 6×6 / 12×12 / 18×18 | f·Re | 58.59 / 61.51 / 62.10 | 62.19 | −5.79 / −1.09 / −0.15 % |
| | max floor T | 79.77 / 81.38 / 81.70 °C | Richardson 81.96 °C | – |
| make_coldplate.py (FreeCAD 1.1.4 headless) | plate / one-channel fluid volume | 72.000 / 4.5000 cm³ | 90 − 18 / 4.5 cm³ | 0 % |

Not verified: CfdOF GUI solve of the cold plate (needs OpenFOAM v2206+ / Foundation 9–13; sandbox has v1912), cfMesh cell count at 0.5 mm, ParaView post steps, single-constant overrides in the CfdOF Water polynomial fields.

Files list line for the README "Files" block:
```
  cold-plate-params.csv        Day 7 placeholder channel, flow, heat, water properties, mesh
  cold-plate.FCStd             Day 7 plate + channels + fluid bodies (tools/make_coldplate.py)
  geometry/coldplate-channel.step  one-channel fluid body for CfdOF
  tools/foam_coldplate.py      Day 7 answer key: blockMesh + buoyantSimpleFoam + Python post (--study, --post)
  tools/make_coldplate.py      Day 7 FreeCAD geometry
  results/coldplate.csv        Day 7 checkpoints + mesh study
```
