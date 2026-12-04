# M2 · Day 1 — Parameters, skeleton, Body and Bonnet

**Time:** ~3–4 h · **Output:** `gate-valve.FCStd` containing `Params`, `Skeleton`, `ValveBody`, `Bonnet`, all fully driven and rebuilding cleanly.

## 0. Decisions for today (and why)

| Decision | Choice | Why |
|---|---|---|
| File layout | **One document** (`gate-valve.FCStd`) holding the parameters, skeleton, every part Body and the Assembly | Cross-document links in 1.1.4 work but are fragile when files move or are renamed. One file keeps M2 about assembly and drawings. Multi-file comes in M7. |
| Axes | Flow along **X**, stem along **Z**, origin at the bore axis ∩ stem axis | Symmetric about YZ and XZ, so Mirrored works and the datums are simple |
| Top-down | A **Skeleton** body of datums; parts reference it through **SubShapeBinder** | Same idea as a Creo skeleton model / Inventor derived part. Joints in Day 3 snap to the same LCS. |
| Topological naming | Attach sketches to **datum planes / LCS / origin planes only**, never to model faces | 1.x reduces TNP breakage, but datum attachment is still the safe habit |

## 1. Parameters (15 min)

1. Open `valve-params.csv` and replace every `PLACEHOLDER` value with your NPS 2 Class 150 data: end flange values from your M1 table row; face-to-face and wall from your licensed B16.10 / B16.34. Leave the design-choice rows as they are, or tune them.
2. New document → save as `gate-valve.FCStd` in this folder.
3. In the Python console (View → Panels → Python console), run:
   ```python
   CSV_PATH = r"<repo>/engineer-track/M2-assembly-techdraw-gdt/valve-params.csv"
   exec(open(r"<repo>/engineer-track/M2-assembly-techdraw-gdt/tools/make_params.py").read())
   ```
   This creates the `Params` spreadsheet with an alias on every value cell (`bore_d`, `ftf`, `fl_od`…), with units.
4. Check: double-click `Params`, click B2, and the alias box shows `bore_d`. In any length field, type `=Params.bore_d` and it should evaluate to 50 mm.

> Manual route (to learn the UI): Spreadsheet WB → Import (CSV) → select a value cell → type the alias in the **Alias** field on the toolbar. The script just saves the clicking.

## 2. Skeleton (30 min)

Create a Body named **`Skeleton`** (PartDesign → Create body, rename). Nothing solid goes in it, only datums. Inside it, create these with **PartDesign → Create a local coordinate system** (Attachment: Origin's XY_Plane, mode *Translate origin* or *Object's XY*, then set the offsets by expression):

| LCS | Position (Attachment Offset) | Rotation | Used for |
|---|---|---|---|
| `LCS_Inlet` | x = `-Params.ftf / 2` | Z axis pointing −X (rotate −90° about Y) | Inlet flange face, joint for piping/datum **A** |
| `LCS_Outlet` | x = `+Params.ftf / 2` | Z axis pointing +X | Outlet flange face |
| `LCS_BonnetFace` | z = `Params.ch_h` | none (Z up) | Body/bonnet joint, gasket, datum **C** |
| `LCS_StemAxis` | origin | none (Z = stem axis) | Stem, wedge, handwheel joints |

Also add a **Datum Line** `Axis_Bore` on the X axis (datum **B**).

Change `Params.ftf` to 300, recompute, and both LCS should move. Set it back. **Commit point.**

> Creo/Inventor map: Skeleton body ≈ Creo skeleton part; LCS ≈ Creo coordinate system / Inventor UCS; SubShapeBinder ≈ Creo Copy Geometry / Inventor Derive.

## 3. ValveBody, about 90 min

Create Body `ValveBody`. First feature: **PartDesign → SubShapeBinder** of the four LCS + `Axis_Bore` from `Skeleton` (select them in the tree, then click the binder). Sketches can now attach to the binder's LCS.

Feature order (rename each feature as you go):

1. **`EndFlange` (Pad):** sketch on `LCS_Inlet`: circle Ø`=Params.fl_od`. Pad `=Params.fl_t` *reversed* (into the body).
2. **`RaisedFace` (Pad):** same LCS, circle Ø`=Params.rf_d`, pad `=Params.rf_h` outward.
   *These two are your M1 flange profile minus the weld-neck hub. If your M1 sketch is clean, carbon-copy it instead.*
3. **`Hub` (Pad):** sketch on `LCS_Inlet` again: circle Ø`=Params.hub_od`, pad reversed by `=Params.ftf / 2` so it reaches the centre.
4. **`FlangeHoles` (Pocket through all + Polar Pattern):** one hole Ø`=Params.bh_d` on the bolt circle `=Params.bc_d / 2`. Bolt holes straddle the centreline, so place the first one at `180°/bh_n` from the vertical. Then a Polar Pattern with `Occurrences = Params.bh_n`.
5. **`Mirror_Inlet` (Mirrored):** mirror features 1–4 about the **YZ plane** to make the outlet end.
6. **`Chamber` (Pad, Type = Two dimensions):** sketch on XY plane: slot / rounded rectangle `ch_w × ch_l`. Length up `=Params.ch_h` (to `LCS_BonnetFace`), length 2 down `=Params.bore_d / 2 + Params.wall_t + 10 mm` so the chamber wraps under the bore.
7. **`BonnetFlange` (Pad):** sketch on `LCS_BonnetFace`: circle Ø`=Params.bf_od`, pad `=Params.bf_t` reversed (down).
8. **`Bore` (Pocket):** sketch on `LCS_Inlet`: circle Ø`=Params.bore_d`, *Through all*.
9. **`Cavity` (Pocket):** sketch on `LCS_BonnetFace`: offset of the chamber by `-Params.wall_t`, pocket down to just below the bore (`=Params.ch_h + Params.bore_d / 2 + 10 mm`).
10. **`SeatPockets` (Pocket ×2 or Pocket + Mirrored):** datum planes rotated `±Params.wedge_ang` about Y through the stem axis, offset by half the wedge thickness. Pocket a shallow seat-ring recess Ø`bore_d + 10 mm`. *Keep it simple today; refine on Day 2 when the wedge exists.*
11. **`BonnetHoles` (Hole or Pocket + Polar Pattern):** Ø`=Params.bbh_d`, `n = Params.bbh_n`, on `=Params.bbc_d / 2`. Make them blind tapped holes (Hole feature → threaded, cosmetic) if you want studs.
12. **Fillets last** (`Fillet_Castings`): hub-to-chamber and flange-to-hub blends, R5–R8. Fillets on the end of the tree keep upstream references stable.

**Check:** set `Params.bore_d` to 65 and `ftf` to 230, recompute, then fix anything red. Put the values back.

## 4. Bonnet (45 min)

Body `Bonnet`, with a SubShapeBinder of `LCS_BonnetFace` and `LCS_StemAxis`.

1. **`BonnetFlange` (Pad):** on `LCS_BonnetFace` (offset z = `Params.gasket_t`): circle Ø`=Params.bf_od`, pad up `=Params.bf_t`.
2. **`Neck` (Revolution):** half-profile sketch on the XZ plane (attached to the binder), revolved about the stem axis. Outer neck Ø ≈ `sb_d + 2·wall_t`, height `=Params.bonnet_h`.
3. **`StuffingBox` (Pocket):** from the top: Ø`=Params.sb_d`, depth `=Params.sb_depth`.
4. **`StemBore` (Pocket through all):** Ø`=Params.stem_d + 1 mm` for clearance now. The real fit tolerance goes on the drawing on Day 5.
5. **`BonnetHoles`:** the same pattern as in the body, using the same parameters, so they always line up.
6. Optional: gland stud bosses at the top (two lugs + tapped holes).

## 5. End-of-day checks

- [ ] Every sketch shows **Fully constrained** (green), and no sketch is attached to a model face
- [ ] No hard numbers in sketches or features: every size is `=Params.xxx` (spot-check with *Show dependencies* / the Expression icon)
- [ ] Changing `bore_d`, `ftf`, `fl_od` and `bh_n` rebuilds both parts with no errors
- [ ] Body and Bonnet bolt holes line up (Part → Check Geometry on each, then a quick Boolean Common of Bonnet with Body should be empty except at the gasket gap)
- [ ] Save, then commit `gate-valve.FCStd` + `valve-params.csv` (with **placeholder** values only if you're publishing; keep the licensed numbers in a local, uncommitted copy such as `valve-params.local.csv`)
- [ ] LEARNING-LOG.md: one line on anything that broke (TNP, binder, expression syntax)

## Gotchas you'll probably hit

- **Expression syntax:** `Params.bore_d` works; `<<Params>>.bore_d` is the safe form if you rename the sheet label. Units come along (a `mm` cell into an angle field fails).
- **SubShapeBinder vs ShapeBinder:** use **SubShapeBinder** (it can bind LCS and sub-elements, and follows placement). Set `BindMode` to *Synchronized* (the default).
- **Mirrored needs the whole feature set:** select Pad + Pad + Pocket + Pattern together, not only the Pocket.
- **Polar Pattern on a straddled bolt pattern:** keep the first hole at the half-pitch angle by expression (`=180 deg / Params.bh_n`), or the pattern rotates when the count changes.
- **Stale model after editing `Params`:** if the tree shows blue recompute marks, press Ctrl+R (Refresh).

**Next:** [Day 2](README.md#day-2--remaining-parts): wedge, stem, handwheel, gland, gasket, Fasteners.
