# M3 · Day 4 — Check the stack against the CAD model

**Time:** ~2–3 h · **Output:** `results/model-check.txt` and two Measure screenshots, with the WC gap measured in FreeCAD matching the Day 2 numbers.
**Study:** [Topological data scripting](https://wiki.freecad.org/Topological_data_scripting) (shapes, faces, `distToShape`) · [Std Measure](https://wiki.freecad.org/Std_Measure) · [Expressions](https://wiki.freecad.org/Expressions)

**Idea:** the model is driven by `Params`. Push every loop dimension to the limit that **shrinks** the gap → recompute → measure. Then push them to the limits that **grow** it. If the model's gap ≠ your WC result, your loop is missing (or double-counting) a dimension. That discovery is the lesson; log it.

> **Creo/Inventor map:** this is Creo *Family Table / relations + Measure* (or Inventor *Parameters + iLogic + Measure*): drive the model to its limit instances and measure.

## Two models
- **`m3-proxy.FCStd`** (in this folder, made by [tools/make_proxy.py](tools/make_proxy.py)): a small bonnet + stuffing box + guide bore + packing + gland + stem, driven by a `Params` sheet. It reads `../M2-assembly-techdraw-gdt/valve-params.csv` and adds the M3 aliases below. Learn and verify the method on it first.
- **Your `gate-valve.FCStd`** (M2): the real check. Do it after the proxy works (steps 9–11).

---

## Procedure

### Required information
| Quantity | Proxy value | Units | Where it comes from |
|---|---|---|---|
| `sb_depth` (stuffing box depth) | 40 | mm | M2 `valve-params.csv` |
| `gland_l` (gland spigot length) | 20 | mm | M2 `valve-params.csv` |
| `sb_d`, `stem_d`, `bonnet_h` | 36, 20, 140 | mm | M2 `valve-params.csv` |
| `pack_ring_h` (packing ring installed height) | 8 | mm | **new M3 alias**, PLACEHOLDER (supplier) |
| `pack_n` (number of rings) | 3 | – | **new M3 alias**, design choice |
| `guide_bore_d` (bonnet stem guide bore) | 20.14 | mm | **new M3 alias**, PLACEHOLDER (bonnet drawing) |
| `pos_e`, `reg_float`, `runout_e` (S3 test offsets of the stem axis) | 0 | mm | proxy only: nominal = 0 |
| WC limit of every loop row | from `stacks/S2.csv`, `S3.csv` | mm | Day 1 |
| Expected WC numbers | S2 2.9500 / 4.8500, S3 min 0.0100 | mm | Day 2 sheet |

**WC-min values to type** (the limit that shrinks the gap: `+` rows at their low limit, `−` rows at their high limit):

| Stack | Alias | Nominal | WC min | WC max |
|---|---|---|---|---|
| S2 | `pack_ring_h` (all 3 rings) | 8 mm | 7.75 mm | 8.25 mm |
| S2 | `gland_l` | 20 mm | 19.9 mm | 20.1 mm |
| S2 | `sb_depth` | 40 mm | 40.2 mm | 40 mm |
| S3 | `guide_bore_d` (radius row × 2) | 20.14 mm | 20.14 mm | – |
| S3 | `stem_d` | 20 mm | 20 mm | – |
| S3 | `pos_e` / `reg_float` / `runout_e` | 0 | 0.03 / 0.02 / 0.01 mm | – |

### Before you start
- Edit → Preferences → General → Units: **Metric small parts & CNC**, decimals **4**. Otherwise the Measure result reads `10 µm`.
- `m3-proxy.FCStd` is in the M3 folder. If it is missing or you changed `valve-params.csv`, rebuild it: `freecadcmd tools/make_proxy.py` (or `exec` it in the console with `M3_DIR` set).
- Close the **Start** page tab, or click once in the 3D view, before your first Measure. In 1.1.4 the first Measure call can go to the Start page instead of the model.

### Steps — by hand on the proxy
1. **Open** `m3-proxy.FCStd` (File → Open). Switch to the Part workbench.
   *You should see:* tree `Params`, `Bonnet`, `Packing`, `Gland`, `Stem`.
2. **Show only the S2 parts.** Select `Packing` and `Stem` in the tree, press **Space** ([Toggle visibility](https://wiki.freecad.org/Std_ToggleVisibility)). View → Standard views → **Front** (key 1, [View front](https://wiki.freecad.org/Std_ViewFront)).
   *You should see:* the bonnet with the gland sitting on top, a small gap between the gland flange underside and the bonnet top.
3. **Measure the nominal gap.** Tools → **Measure**. Click the gland flange underside (flat face), then the bonnet top face.
   *You should see* in the Measurement task panel: Mode **Distance**, Result **4.0000 mm**. For two parallel planar faces the status bar also shows "Nominal distance". Press **Close**.
4. **Drive S2 to WC min.** Double-click `Params`. Change the value cells (column B) of the aliases: `pack_ring_h` → `7.75 mm`, `gland_l` → `19.9 mm`, `sb_depth` → `40.2 mm`. Press Enter after each. Ctrl+R (Edit → Recompute).
   *You should see:* the gland drops slightly; no red error marks in the tree.
5. **Measure WC min.** Tools → Measure, same two faces.
   *You should see:* Result **2.9500 mm**, with a `Δz: 2.95` label. Press **Save** to keep it as a tree item `Distance: 2.9500 mm`. Tools → [Save Image…](https://wiki.freecad.org/Std_ViewScreenShot) → `results/day4-measure-S2-wcmin.png`.
6. **Drive S2 to WC max:** `pack_ring_h` 8.25 mm, `gland_l` 20.1 mm, `sb_depth` 40 mm, Ctrl+R, measure.
   *You should see:* **4.8500 mm**.
7. **S3 by hand (WC min only).** Set `Params` back to nominal (Edit → [Undo](https://wiki.freecad.org/Std_Undo) or retype). Hide `Gland`, show `Stem`. Set `pos_e` = `0.03 mm`, `reg_float` = `0.02 mm`, `runout_e` = `0.01 mm`, `guide_bore_d` = `20.14 mm`, `stem_d` = `20 mm`. Ctrl+R. View → Standard views → **Top** (key 2, [View top](https://wiki.freecad.org/Std_ViewTop)). Tools → Measure: click the stem's cylindrical face, then the guide bore's cylindrical face.
   *You should see:* Result **0.0100 mm** (nominal, with offsets 0: **0.0700 mm**). Save the image as `results/day4-measure-S3-wcmin.png`.
8. **Close without saving** (File → Close → *Discard*), so the proxy keeps its nominal values.

### Steps — scripted (same check, all cases)
9. **Run** [model_check.py](model_check.py) in the console:
   ```python
   M3_DIR = r"C:\path\to\Freecad_Tutorial\engineer-track\M3-tolerance-stack-up"
   exec(open(M3_DIR + r"\model_check.py").read())
   ```
   or headless: `freecadcmd model_check.py`. It reads each CSV, sets every alias to its WC limit (writing `=<value> mm`), recomputes twice, measures with `face_a.distToShape(face_b)[0]`, restores the original cells and closes the document **without saving**.
   *You should see* (and in `results/model-check.txt`):
   ```
   S2 WC min: model 2.9500 mm | stackup.py 2.9500 mm | MATCH
   S2 WC max: model 4.8500 mm | stackup.py 4.8500 mm | MATCH
   S2 nominal (model restored): 4.0000 mm
   S3 WC min: model 0.0100 mm | stackup.py 0.0100 mm | MATCH
   S3 nominal (model restored): 0.0700 mm
   ```
   Faces are picked by geometry rules (largest −Z face of `Gland`, largest +Z face of `Bonnet`, smallest cylinder of `Bonnet`), not by `Face12` numbers, which can change after a recompute.

### Apply it to your real `gate-valve.FCStd`
10. **Add the missing aliases to M2.** The M2 `valve-params.csv` has `sb_depth`, `gland_l`, `stem_d` but no packing height or guide bore. Add `pack_ring_h` (8 mm), `pack_n` (3) and `guide_bore_d` (20.14 mm) to `valve-params.csv`, re-run M2 `tools/make_params.py`, and make the packing, gland position and guide bore features use them (Expressions, `=Params.pack_ring_h`). Every loop row must map to an alias; a hard-coded dimension cannot be driven.
11. **Point the script at your model.** Before `exec`, set:
    ```python
    DOC_PATH = r"C:\path\to\Freecad_Tutorial\engineer-track\M2-assembly-techdraw-gdt\gate-valve.FCStd"
    CHECKS = [
      {"stack": "S2", "lsl": 3.0,
       "alias": {"packing_ring_1_h": ("pack_ring_h", 1), "packing_ring_2_h": ("pack_ring_h", 1),
                 "packing_ring_3_h": ("pack_ring_h", 1), "gland_spigot_l": ("gland_l", 1),
                 "stuffing_box_depth": ("sb_depth", 1)},
       "face_a": ("planar", "Gland", (0, 0, -1)),    # use YOUR object names (tree Name, not Label)
       "face_b": ("planar", "Bonnet", (0, 0, 1))},
      {"stack": "S3", "lsl": 0.0, "cases": ("min",),  # radial: CSV radii -> Params diameters (scale 2)
       "alias": {"bonnet_bore_r": ("guide_bore_d", 2), "stem_r": ("stem_d", 2),
                 "bore_position": ("pos_e", 1), "register_float": ("reg_float", 1),
                 "stem_runout": ("runout_e", 1)},
       "face_a": ("cyl", "Stem"), "face_b": ("cyl", "Bonnet", "smallest")},
    ]
    exec(open(M3_DIR + r"\model_check.py").read())
    ```
    Faces are tuples: `("planar", object, outward normal)` takes the largest flat face with that normal; `("cyl", object)` the largest cylinder, `("cyl", object, "smallest")` the smallest-radius one. To name a face exactly, click it and read the status bar (`Face7`), then use `("planar", "Gland", (0, 0, -1), "Face7")`. This override was tested on the proxy (same 5 MATCH lines). For S3 on the real model you need a way to offset the stem axis (e.g. aliases on the bonnet or stem Placement); without it, check S3 with the hand calc and a section measurement.
12. **S1 on the real model.** Map each S1 row to the M2 aliases that set it (e.g. `body_seat_to_bonnet_face` → `ch_h`; the others need new aliases on the stem collar, bonnet nut seat and wedge T-slot). Measure between the wedge seat face and the body seat face with the stem at its bottom stop. **Not verified:** there is no S1 model check in this repo yet, because M2 `valve-params.csv` has no aliases yet for the stem collar/stop, the bonnet nut seat or the wedge T-slot position.
13. **If an assembly is involved:** joints must re-solve after parameter changes. The script recomputes twice; if a part flips, run Assembly → **Solve Assembly** and measure again.

### Checkpoints (verified, FreeCAD 1.1.4)
| Check | Model (proxy) | stackup.py | Method |
|---|---|---|---|
| S2 WC min | 2.9500 mm | 2.9500 mm | `model_check.py` (headless) and Tools → Measure (GUI) |
| S2 WC max | 4.8500 mm | 4.8500 mm | `model_check.py` |
| S2 nominal | 4.0000 mm | 4.0000 mm (nominal gap) | both |
| S3 WC min | 0.0100 mm | 0.0100 mm | `model_check.py` and Tools → Measure between the two cylinders |
| S3 nominal | 0.0700 mm | 0.0700 mm | both |

Not verified: S1 on any model; S2/S3 on your own `gate-valve.FCStd`.

### Common errors and fixes
- **A negative value typed as `-0.03 mm` is stored as text** and the model stops updating. Type `=-0.03 mm`. `model_check.py` always writes `=<value> mm` for this reason.
- **Measure shows `10 µm`** instead of `0.0100 mm`: Preferences → General → Units → *Metric small parts & CNC*, decimals 4.
- **The first Tools → Measure does nothing:** the Start page had focus. Click in the 3D view (or close the Start tab) and run Measure again.
- **S3 WC max cannot be measured in 3D.** A 3D distance between the stem and the bore gives the *smallest* clearance, on the side the stem is pushed toward. The largest clearance is on the opposite side and a shape distance never reports it. Check S3 max with the hand calc only (that is why `model_check.py` runs S3 with `cases = ("min",)`).
- **`numpy` missing** when running `stackup.py` from the system Python: run through `freecadcmd` or the FreeCAD console.

### Outputs
- `results/model-check.txt` (written by `model_check.py`)
- `results/day4-measure-S2-wcmin.png`, `results/day4-measure-S3-wcmin.png` (GUI screenshots)
- LEARNING-LOG note: any mismatch and which dimension was missing.

**Next:** [Day 5](day5-decide-publish.md)
