# M4 · Day 6 — Valve stem buckling (M2 valve)

**Time:** ~2–3 h · **Output:** buckling factor table, Euler vs Johnson vs FEA comparison, stem safety factor.
**Study:** [Euler's critical load](https://en.wikipedia.org/wiki/Euler%27s_critical_load) · [CalculiX solver (buckling analysis)](https://wiki.freecad.org/FEM_SolverCalculiX)

## 1. Verify first
`fem_verify.py` case `buckling` (10 × 10 × 400 fixed-free column): FEA 2701 N vs Euler π²EI/4L² = 2699 N. A linear buckling run gives a **factor**: critical load = factor × applied load.

## 2. The stem
From `M2-assembly-techdraw-gdt/valve-params.csv`: `stem_d` = 20 mm, length from the stem nut to the wedge ≈ `ch_h` + `gasket_t` + `bonnet_h` (≈ 263 mm with the placeholders, at full close).
- Closing thrust (hand calc, your numbers): pressure on the seat area + packing friction + a seating load. Write each term in the report.
- End conditions: stem nut end ≈ fixed, wedge end ≈ pinned (guided in the body). Effective length factor K ≈ 0.7. Model it as a cylinder: Fixed at the top face, Displacement x/y fixed at the bottom face, compressive Force on the bottom face.
- Use the **root diameter** of the thread for the threaded length. The minor diameter is what buckles.

## 3. Compare three answers
| Method | Pcr |
|---|---|
| Euler, K = 0.7 | π²EI / (KL)² |
| Johnson (intermediate columns) | σy·A·[1 − σy(KL/r)² / (4π²E)] |
| FEA buckling factor × thrust | |

- Slenderness KL/r ≈ 0.7 × 263 / 5 ≈ 37. Compare it with the transition √(2π²E/σy) for your material. Below the transition, **Johnson governs** and linear FEA buckling (like Euler) **over-predicts** the load. Say this in the report. It's the main lesson of the day.

## 4. Decide
Safety factor = min(Pcr) / closing thrust. If it's low, compare: bigger stem, shorter unsupported length (bonnet bushing), or lower packing friction.

> **Tip:** The first buckling mode from a round bar comes in pairs (same factor in X and Y). That's correct, not a mistake.

## Check
- [ ] Table with all three methods and which one governs
- [ ] Safety factor stated with its assumptions (K, thrust terms)

**Next:** [Day 7](day7-heatsink-thermal.md)
