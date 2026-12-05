# M4 · Day 7 — Pin-fin heatsink (steady-state thermal)

**Time:** ~3 h · **Output:** `heatsink.FCStd`, base temperature vs fin count/height, fin efficiency vs the fin equation.
**Study:** [Fin (extended surface)](https://en.wikipedia.org/wiki/Fin_(extended_surface)) · [Temperature](https://wiki.freecad.org/FEM_ConstraintTemperature) · [Heat flux / convection](https://wiki.freecad.org/FEM_ConstraintHeatflux) · [Initial temperature](https://wiki.freecad.org/FEM_ConstraintInitialTemperature)

## 1. Verify first
`fem_verify.py` case `fin`: steel pin fin Ø10 × 100, k = 50 W/mK, h = 25 W/m²K, base 100 °C, air 20 °C, adiabatic tip.
Tip temperature θ_tip = θ_b / cosh(mL) → 329.9 K both ways.
Solver settings that matter: analysis type **thermomech**, *ThermoMech type* = **pure heat transfer**, *steady state* ticked. Material needs thermal conductivity, specific heat and expansion.

## 2. The heatsink (placeholders, choose your own)
- Aluminium base 60 × 60 × 5 mm, 6 × 6 pin fins Ø4 × 25 mm.
- Heat source: 20 W into a 20 × 20 mm patch at the base centre (a Heat flux constraint of type DFlux = 20 W / 400 mm² = 0.05 W/mm²).
- Convection on all air-side faces: h = 10 W/m²K (natural) or 40 (light fan), ambient 25 °C.
- Model a quarter with symmetry. In pure heat transfer, a symmetry plane is simply a face with **no** constraint (adiabatic).

## 3. Checks and study
- Energy balance: total convected heat = input power (sum it, or check that the reaction heat flux makes sense).
- Fin efficiency η = tanh(mL)/(mL) for one fin: compare it with FEA (fin heat / heat if the whole fin were at base temperature).
- Study: fin height 15 / 25 / 35 mm, or fin count. Plot base temperature. Where do you stop gaining?

## 4. Decide
Pick the design that meets your target base temperature with the least mass. State the h you assumed. **M5 (CFD)** will check that h.

> **Tip:** h is the biggest uncertainty here, not the mesh. Run h ± 30 % and show the band in the report.

## Check
- [ ] Fin case within 1 %, energy balance closes
- [ ] Design study plotted, choice made with its h assumption stated

**Next:** [Day 8](day8-report-publish.md)
