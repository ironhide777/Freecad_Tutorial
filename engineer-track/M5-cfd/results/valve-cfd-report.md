# CFD report — NPS 2 gate valve, flow coefficient (M5 answer key)

**Author:** _your name_ · **Date:** 2026-12-07 · **Tools:** FreeCAD 1.1.4, OpenFOAM v1912 (simpleFoam, snappyHexMesh), Python · **Files:** `engineer-track/M5-cfd/` (`tools/make_valve_fluid.py`, `tools/foam_valve.py`, `results/valve-cv.csv`)

## 1. Purpose
Find the loss coefficient K and the flow coefficients Kv and Cv of the M2 gate valve at full open and at 50 % stem travel, so that a line pressure-drop calculation can use them.

## 2. Model
- **Geometry:** water volume of the M2 valve (bore 50 mm, obround cavity 54 × 94 mm, wedge disc Ø66 × 22, stem Ø20), from `valve-params.csv` (**placeholder** dimensions). Flat-disc wedge, no seat pockets, no fillets. Half model, symmetry plane y = 0.
- **Test section:** taps 2D upstream (x = −200 mm) and 6D downstream (x = +400 mm) of the end faces; inlet 4D before the upstream tap.
- **Fluid / flow:** water 20 °C (ρ 998.2 kg/m³, ν 1.004e-6 m²/s), inlet 2 m/s (**placeholder**), Re ≈ 99 000, I 5 %, l 3.5 mm, outlet 0 Pa.
- **Physics:** steady, incompressible, k-ω SST with wall functions.
- **Mesh:** snappyHexMesh, 5 mm background, 2.5 mm at walls: 24 120 (pipe) / 33 161 (100 %) / 33 295 (50 %) cells, all *Mesh OK* (max non-orthogonality 48°).
- ![Velocity on the symmetry plane](valve-velocity.png)

## 3. Verification
| Check | CFD | Reference | Error |
|---|---|---|---|
| Straight-pipe Δp between taps (calibration run, same mesh) | 439.5 Pa | Haaland, smooth: 424.4 Pa | +3.6 % |
| Fluid volume, full open | 2265.51 cm³ | hand 2265.46 cm³ | 0.002 % |
| Mass balance (in − out) / in | −5.8e-5 (worst) | 0 | – |
| Cv / Kv | 1.1561 | 1.156 | unit check ✓ |
| K → Cv cross-check (Cv ≈ 29.9 d²/√K) | 370.0 / 71.16 | 370.7 / 71.30 | +0.2 % |
| Convergence of the reported value (300 extra iterations) | K 50 %: 2.631–2.646 | – | ±0.29 % |

Residuals: the pipe run converged (p 1e-7). The valve runs reached the 1500-iteration cap: residuals flat at 100 %, stalled at ~2e-3 at 50 % (unsteady wake). The reported Δp was judged by its history instead. **No mesh study on the valve** (the pipe study on Day 4 shows the method).

## 4. Results
| Opening | Δp valve (at 2 m/s) | K | Kv [m³/h·bar^-½] | Cv [US gpm·psi^-½] |
|---|---|---|---|---|
| 100 % (lift 55 mm, 98.1 % area) | 193.5 Pa | 0.098 | 320 | 370 |
| 50 % travel (lift 27.5 mm, 44.8 % area) | 5231 Pa | 2.64 | 61.5 | 71.2 |

![K and Cv](valve-cv.png) ![Convergence](valve-convergence.png)

Typical published gate-valve values: K ≈ 0.15 full open, ≈ 2.1 half closed. This model is 35 % lower at full open (no seat pockets) and 26 % higher at 50 % travel (only 44.8 % of the area is open; flat square-edged disc; coarse mesh in the gap).

## 5. Decision
1. **Design change:** the wedge stays 3.0 mm inside the bore at full open. Raise the stroke from 55 to ≥ 58 mm (60 recommended) in `valve-params.csv` and re-check the stem length and handwheel turns.
2. **For line sizing:** use K ≈ 0.1–0.15 full open (the CFD value is optimistic because of the simplified body).
3. **For throttling:** don't. At 50 % travel the valve passes 19 % of its full-open Cv; flow control needs a globe or control valve.

## 6. Limitations
Placeholder geometry and velocity · flat-disc wedge, no seats or pockets · steady RANS (50 % case is unsteady) · wall functions at separation · 5 cells across the 19.5 mm gap at 50 %, no valve mesh study · single Reynolds number · water only (no cavitation check: at 5.2 kPa drop it is far from flashing, but check it for your real line conditions) · Cv for a real valve comes from a test to your licensed standard (IEC 60534 / ISA-75 test procedures).
