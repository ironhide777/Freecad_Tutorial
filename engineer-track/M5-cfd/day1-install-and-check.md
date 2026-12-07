# M5 · Day 1 — Install CfdOF + OpenFOAM and check the chain

**Time:** ~2 h (most of it downloads) · **Output:** a clean CfdOF dependency check (screenshot), `results/pipe-laminar.csv` reproduced on your machine.
**Study:** [CfdOF Workbench](https://wiki.freecad.org/CfdOF_Workbench) · [CfdOF README on GitHub](https://github.com/jaheyns/CfdOF) · [Addon Manager](https://wiki.freecad.org/Std_AddonMgr) · [Preferences](https://wiki.freecad.org/Std_DlgPreferences)

## The idea in one paragraph
FreeCAD does not solve CFD itself. CfdOF is a FreeCAD add-on that builds the case (geometry, boundaries, mesh settings) and writes an OpenFOAM case folder. OpenFOAM meshes and solves it; ParaView shows the results. In Creo terms: CfdOF is the pre-processor UI, OpenFOAM is the solver, ParaView is the results window. Today you install the three pieces, prove they talk to each other, and run one tiny case whose answer you already know.

---

## Procedure

### 1. Required information

| Quantity | Value | Units | Where it comes from |
|---|---|---|---|
| FreeCAD | 1.1.4 | – | [freecad.org/downloads](https://www.freecad.org/downloads.php) (installed in M1) |
| CfdOF | 1.37.x (1.37.4 tested) | – | Addon Manager |
| OpenFOAM supported by CfdOF 1.37 | OpenCFD (ESI) v2206–v2512, or Foundation 9–13 | – | CfdOF source `CfdDependencyData.py` (the README text says 2006, the code enforces 2206) |
| OpenFOAM on Windows | blueCFD-Core 2024-1 (= OpenFOAM 12) | – | CfdOF dependency installer → [blueCFD-Core releases](https://github.com/blueCFD/Core/releases) |
| blueCFD install folder | a path **without spaces**, e.g. `C:\blueCFD-Core\2024` | – | blueCFD release note ([issue #257](https://github.com/blueCFD/Core/issues/257)) |
| ParaView | 6.1.0 (what the CfdOF installer downloads) | – | CfdOF installer or [paraview.org/download](https://www.paraview.org/download/) |
| Gmsh | ≥ 4.15 (FreeCAD 1.1.4 bundles 4.15.0) | – | bundled; [gmsh.info](https://gmsh.info/) |
| Disk space | ≈ 3–4 GB for blueCFD + ParaView | GB | estimate |
| Repo folder | your clone, e.g. `C:\path\to\Freecad_Tutorial\engineer-track\M5-cfd` | – | your PC |

### 2. Before you start
- Close other FreeCAD windows. You need admin rights to install blueCFD-Core and ParaView.
- Check the FreeCAD version: `Help → About FreeCAD`. *You should see:* **1.1.4**. Or in the [Python console](https://wiki.freecad.org/Python_console) (`View → Panels → Python console`): `App.Version()[:3]` → `['1', '1', '4']`.
- Pick the blueCFD folder now: no spaces in the path. `C:\Program Files\…` will cause failures later.

### 3. Steps (Windows)

1. **Install CfdOF.** `Tools → Addon manager` ([Std AddonMgr](https://wiki.freecad.org/Std_AddonMgr)). Search `CfdOF` → select it → *Install*. Restart FreeCAD when asked.
   - *You should see:* a new workbench **CfdOF** in the workbench selector. Switch to it: a **CfdOF** menu and toolbar appear.
2. **Open the CfdOF preferences.** `CfdOF → Open preferences` (same as `Edit → Preferences… → CfdOF`). The page has the sections *General* (*OpenFOAM install directory*, *ParaView executable*, *gmsh executable*), *Output* (*Default output directory*) and *Software dependencies*.
3. **Install OpenFOAM.** In *Software dependencies*, press **Install OpenFOAM**. CfdOF downloads `blueCFD-Core-2024-1-win64-setup.exe` and starts it. In the installer, set the folder to `C:\blueCFD-Core\2024` (no spaces). Accept the bundled MS-MPI if offered (needed for parallel runs).
   - *You should see:* the installer finish, and a blueCFD-Core terminal entry in the Start menu.
4. **Install ParaView.** Press **Install ParaView** (downloads the ParaView 6.1.0 MSI). Default folder is fine.
5. **cfMesh and HiSA (optional).** *Install cfMesh* adds the cfMesh mesher (used by some CfdOF demos). HiSA is a compressible solver; you don't need it in M5. Skip both if the download fails; this milestone uses Gmsh and snappyHexMesh.
6. **Set the paths.** Back in CfdOF preferences:
   - *OpenFOAM install directory*: the OpenFOAM folder inside your blueCFD install, e.g. `C:\blueCFD-Core\2024\OpenFOAM-12` (CfdOF also accepts the blueCFD root). CfdOF only auto-detects `C:\blueCFD-Core-*` and `C:\Program Files\blueCFD-Core-*\OpenFOAM-*`, so with the recommended folder you must type it.
   - *ParaView executable*: e.g. `C:\Program Files\ParaView 6.1.0\bin\paraview.exe` (auto-detected if left blank).
   - *gmsh executable*: leave blank to use the one on the system path, or point it at the `gmsh.exe` in your FreeCAD `bin` folder.
   - *Default output directory*: e.g. `C:\path\to\Freecad_Tutorial\engineer-track\M5-cfd\cases\cfdof` (git-ignored). Press *Apply*.
7. **Run the dependency checker.** Press **Run dependency checker**.
   - *You should see* lines like: `FreeCAD version: 1.1`, `OpenFOAM version: 12`, `Paraview executable: …paraview.exe`, `Paraview version: 6.1…`, then *Completed CFD dependency check*. "cfMesh (CfdOF version) not found" / "HiSA not found" are fine if you skipped them.
   - Take a screenshot (`Tools → Save picture…` is for the 3D view only; use Windows `Win+Shift+S` for the dialog). Save as `results/day1-dependency-check.png`.
8. **Check the OpenFOAM terminal.** Open the blueCFD-Core terminal (Start menu). Type:
   ```bash
   echo $WM_PROJECT_VERSION     # -> 12
   blockMesh -help | head -5    # prints a usage message
   foamRun -help | head -5      # OpenFOAM 12 runs solvers through foamRun
   gmsh --version               # -> 4.15.0 if FreeCAD's bin folder is on PATH (optional)
   ```
9. **Smoke test: the laminar pipe by script.** Still in the blueCFD terminal, go to the repo and run the Day 2 reference case with FreeCAD's own Python (any Python 3 works; the script uses only the standard library):
   ```bash
   cd /c/path/to/Freecad_Tutorial/engineer-track/M5-cfd
   "/c/Program Files/FreeCAD 1.1/bin/python.exe" tools/foam_pipe.py laminar   # adjust to your FreeCAD folder
   ```
   The script writes `cases/pipe-laminar/`, runs `blockMesh`, `checkMesh`, then `simpleFoam` (ESI versions) or `foamRun -solver incompressibleFluid` (Foundation 11+, i.e. blueCFD 2024), reads the fields in Python and writes `results/pipe-laminar.csv`.
   - *You should see* (sandbox, 2 s):
     ```
     wrote …/results/pipe-laminar.csv
        ['cells', 3000, '', '', 'iterations 73, converged True']
        ['dp/dx developed [Pa/m] (rho*kinematic)', 3.19904, 3.19424, 0.15, ...]
        ['centreline u / U', 1.9944, 2.0, -0.28, 'at x = 0.9L']
     ```
     Your numbers should agree to about 3 significant figures. A different OpenFOAM version can change the iteration count by a few.
10. **Open the result in ParaView (optional today).** In the terminal: `touch cases/pipe-laminar/pipe.foam`, then open `pipe.foam` in ParaView → *Apply* → colour by `U`. *You should see:* a thin 5° wedge, velocity rising from 0.01 m/s at the inlet to ~0.02 m/s on the axis downstream.

### 3b. Steps (Linux alternative)
1. OpenFOAM Foundation 12 on Ubuntu 20.04/22.04/24.04 ([openfoam.org download page](https://openfoam.org/download/12-ubuntu/)):
   ```bash
   sudo sh -c "wget -O - https://dl.openfoam.org/gpg.key > /etc/apt/trusted.gpg.d/openfoam.asc"
   sudo add-apt-repository http://dl.openfoam.org/ubuntu
   sudo apt update && sudo apt -y install openfoam12        # also installs paraview
   echo '. /opt/openfoam12/etc/bashrc' >> ~/.bashrc          # open a new terminal after this
   foamRun -help | head -3
   ```
   OpenFOAM 13 also works with CfdOF 1.37. **OpenFOAM 14 (July 2026) is newer than CfdOF 1.37 has been tested with** (maximum Foundation 13); the checker will warn. ESI builds v2206–v2512 (`/usr/lib/openfoam/openfoam2412` etc.) also work.
2. FreeCAD 1.1.4 AppImage, Addon Manager → CfdOF, as on Windows. CfdOF finds `/opt/openfoam*` and `/usr/lib/openfoam/openfoam*` automatically; otherwise set *OpenFOAM install directory* to the folder that contains `etc/bashrc`.
3. Smoke test: `cd …/M5-cfd && python3 tools/foam_pipe.py laminar`.

### 4. Checkpoints

| Check | Expected | Verified? |
|---|---|---|
| FreeCAD version | 1.1.4 | yes (sandbox build 1.1.4) |
| CfdOF version | 1.37.4 | yes (sandbox clone) |
| Gmsh bundled with FreeCAD | 4.15.0 | yes (`gmsh --version` in the sandbox AppImage) |
| `foam_pipe.py laminar` | 3000 cells, 73 iterations, dp/dx 3.199 Pa/m (+0.15 % vs 3.194), u_c/U 1.994 | yes, OpenFOAM v1912, re-run 2026-12-07 |
| Dependency checker text on Windows with blueCFD 2024-1 | `OpenFOAM version: 12`, no errors | **not verified** (no Windows in the sandbox; messages taken from the CfdOF source) |
| `foamRun` branch of `foam_pipe.py` (Foundation 11+) | same numbers within ~0.1 % | **not verified** (sandbox has v1912 only) |

### 5. Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| `OpenFOAM installation path not set and not detected` (Python console, when writing a mesh or case) | *OpenFOAM install directory* empty and your folder is not one CfdOF auto-detects | Set it in `CfdOF → Open preferences`. Scripts: set `FOAM_DIR = r"C:\blueCFD-Core\2024\OpenFOAM-12"` before running `make_pipe_cfdof.py`. Hit in the sandbox; fixed this way. |
| `OpenFOAM version … is outdated: Minimum version 2206 or 9 required` | an older OpenFOAM (the sandbox has v1912) | install blueCFD-Core 2024-1, OpenFOAM 12/13, or ESI v2206+ |
| blueCFD tools fail with odd path errors | installed under a folder with spaces | reinstall to `C:\blueCFD-Core\2024` |
| `NameError: FreeCADGui` when running a CfdOF script with `freecadcmd` | CfdOF needs the GUI | run CfdOF scripts from the FreeCAD GUI Python console (`foam_pipe.py` does not need FreeCAD at all) |
| `neither simpleFoam nor foamRun on PATH` from `foam_pipe.py` | script started outside an OpenFOAM terminal | open the blueCFD-Core terminal (Windows) or source `etc/bashrc` (Linux) first |
| `error in IOstream "sha1"` from `postProcess -func …` | bug in the Debian OpenFOAM v1912 package (sandbox only) | the scripts compute wall shear and y+ in Python instead; not expected on v2206+/OpenFOAM 12 |
| "MPI was not found. Parallel execution will not be possible." | MS-MPI not installed | install MS-MPI (offered by the blueCFD installer), or run on 1 core |

### 6. Outputs
- `results/day1-dependency-check.png` — screenshot of the clean checker output.
- `results/pipe-laminar.csv` — re-generated on your machine (compare with the committed one before you overwrite it; `git diff` shows any change).
- `cases/pipe-laminar/` — run folder (git-ignored).
- One line in `LEARNING-LOG.md`: versions installed and the smoke-test numbers.
