# M2 · Day 2 — Wedge, stem, handwheel, gland, gasket, fasteners

**Time:** ~3 h · **Output:** 5 more Bodies in `gate-valve.FCStd` plus studs/nuts. New params (`wedge_t`, `wedge_d`, `stem_head_*`, `stem_l`, `hw_d`, `gland_l`) are already in `valve-params.csv`; re-run `tools/make_params.py`.
Same rules as Day 1: SubShapeBinder from `Skeleton`, sketches on datums, every size `=Params.x`.

| Part | Build (feature order) | Study |
|---|---|---|
| **Wedge** | 1) YZ sketch: circle Ø`wedge_d` + neck rectangle up to the T-slot → Pad *Symmetric* `wedge_t + 10 mm`. 2) XZ sketch: two thin triangles at **±`wedge_ang`** about Z → Pocket *Through all, Symmetric*. This makes the tapered seat faces, so the faces are `wedge_t` apart at the bore centre. 3) YZ sketch: T-slot (`stem_head_d + 1`, `stem_head_t + 1`) → Pocket through all (open in Y). | [Pad](https://wiki.freecad.org/PartDesign_Pad) · [Pocket](https://wiki.freecad.org/PartDesign_Pocket) |
| **Stem** | Revolution of a half-profile on XZ about the Z axis: T-head (`stem_head_d` × `stem_head_t`), shank Ø`stem_d`, length `stem_l`, square end for the handwheel (Pad + Pocket). Leave the thread **plain**; it is shown cosmetically on the drawing (Day 5). Optional real Acme thread: Subtractive Helix (slow to recompute). | [Revolution](https://wiki.freecad.org/PartDesign_Revolution) · [Subtractive Helix](https://wiki.freecad.org/PartDesign_SubtractiveHelix) |
| **Handwheel** | Revolution of rim + hub, 3–5 spokes (one Pad + Polar Pattern), square bore that matches the stem end. | [Polar Pattern](https://wiki.freecad.org/PartDesign_PolarPattern) |
| **Gland follower** | Revolution: spigot Ø`sb_d − 0.5 mm` × `gland_l`, flange on top, bore Ø`stem_d + 0.5 mm`, 2 bolt holes (Pocket + Polar Pattern n=2). | — |
| **Gasket** | Pad of a ring on `LCS_BonnetFace`: ID = chamber cavity, OD inside the bonnet bolt circle, thickness `gasket_t`. | — |
| **Studs + nuts** | Install **Fasteners** (Tools → Addon Manager). Select a bolt-hole edge → insert stud/nut, which sizes itself to the hole. Use one stud + one nut, then pattern or link them. Fasteners auto-fill BOM-friendly names. | [Addon Manager](https://wiki.freecad.org/Std_AddonMgr) · [Fasteners WB](https://wiki.freecad.org/Fasteners_Workbench) |

**Seat check:** the wedge seat faces must match the body `SeatPockets` from Day 1 (same `wedge_ang`, same `wedge_t/2` offset). Look at it in a section (View → Clipping plane) with the wedge placed at z = 0.

## End-of-day checks
- [ ] Each part is one Body with one solid (no "multiple solids" error) and named features
- [ ] Flex test: `bore_d` 65 → wedge, seats, stem length and gasket all follow
- [ ] Commit + one LEARNING-LOG line

**Next:** [Day 3](day3-assembly.md)
