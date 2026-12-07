# FreeCAD Engineer Track (Part 2: Intermediate to Advanced)

This is the second half of the learning path in this repo.

- **Part 1 — Beginner:** `Workbook.odt` (repo root). Start there if you have never used CAD.
- **Part 2 — Engineer Track (this folder):** real engineering work in FreeCAD, from parametric modelling to GD&T, stack-ups, FEA, CFD, motion, Python API and building your own workbench.

It is written while learning, so each milestone records what worked, what broke and why. If you already know another CAD tool (Creo, Inventor, SolidWorks, NX), you can start here directly; the cheat sheet maps what you know to FreeCAD.

**Prerequisites:** Part 1 finished, or experience with any parametric CAD.

Target version: **FreeCAD 1.1.4** (current stable). Notes will be updated for 26.3 once it is stable.

Every milestone ends with a publishable project: model files (`.FCStd` + `.step`), a README, renders/GIFs and a short write-up.

| # | Milestone | Weeks | Project | Skill shown | Status |
|---|-----------|-------|---------|-------------|--------|
| M1 | Setup + Sketcher + Part Design + parameters | 1–2 | [ASME B16.5 weld-neck flange family driven by a table](M1-setup-and-parametric-modelling/README.md) | Parametric design intent | In progress |
| M2 | Assembly + TechDraw + GD&T | 3 | [Gate valve assembly, drawing pack, BOM](M2-assembly-techdraw-gdt/README.md) | Documentation, ASME Y14.5 | Guides ready |
| M3 | Tolerance stack-up | 4 | [Valve stack-ups: worst case, RSS, Monte Carlo in Python](M3-tolerance-stack-up/README.md) | Stack-up analysis | Procedures + verified numbers |
| M4 | FEA (FEM workbench, CalculiX) | 5–6 | [Shell nozzle, SCARA link, valve stem buckling, heatsink](M4-fea/README.md) | FEA with verification | Procedures + verified numbers |
| M5 | CFD (CfdOF + OpenFOAM) | 7–8 | [Pipe verification, valve Cv study, EV battery cold plate](M5-cfd/README.md) | CFD for design decisions | Procedures + verified numbers |
| M6 | Multibody motion | 9 | SCARA arm reach and torque study | Mechanisms, robotics | — |
| M7 | Python API and automation | 10–11 | Flange configurator: parts, drawings, BOM, STEP from a table | Design automation | — |
| M8 | Custom workbench | 12–14 | Tolerance Stack-up workbench for the Addon Manager | Custom tool development | — |
| — | Capstone | 15+ | Offshore ROV manipulator / skid | Everything together | — |

Cheat sheets:
- [Creo / Inventor → FreeCAD](cheatsheets/creo-inventor-to-freecad.md)

Learning log: [LEARNING-LOG.md](LEARNING-LOG.md)
