"""M5 Day 7 answer key: battery cold-plate solid + coolant channels in FreeCAD (CfdOF route geometry).

Reads cold-plate-params.csv and builds, as parametric Part features:
  Plate        Part Box  ch_L x (n_channels * pitch) x plate_t  minus the channels (the aluminium plate)
  ChannelN     Part Box  ch_L x ch_w x ch_h, floor 1.5 mm above the plate bottom (the coolant)
  Fluid_1ch    Part Box  one full channel = the CfdOF fluid body (faces listed below)
  Fluid_half   Part Box  half channel (y from side wall to centre) = what tools/foam_coldplate.py meshes
Face names of a Part Box (same for Fluid_1ch and Fluid_half):
  Face1 x = 0 inlet | Face2 x = L outlet | Face3 y = min side wall | Face4 y = max side wall (Fluid_half: symmetry)
  Face5 z = min channel floor (heated) | Face6 z = max lid (adiabatic)
Outputs (in M5_DIR): cold-plate.FCStd, geometry/coldplate-channel.step (Fluid_1ch)
Run in the FreeCAD Python console:
    M5_DIR = r"C:\\path\\to\\Freecad_Tutorial\\engineer-track\\M5-cfd"; exec(open(M5_DIR + r"\\tools\\make_coldplate.py").read())
or headless:  freecadcmd tools/make_coldplate.py
The plate is for the picture and for a later CHT study; the verified Day 7 case is fluid only.
"""
import csv, os
import FreeCAD as App
import Part

if "M5_DIR" in globals():
    M5 = M5_DIR
elif "__file__" in globals():
    M5 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
else:
    M5 = os.getcwd()

P = {}
for r in csv.DictReader(open(os.path.join(M5, "cold-plate-params.csv"), newline="")):
    try:
        P[r["alias"]] = float(r["value"])
    except ValueError:
        P[r["alias"]] = r["value"]

n = int(P["n_channels"]); L = P["ch_L"]; cw = P["ch_w"]; ch = P["ch_h"]
pitch = P["pitch"]; t = P["plate_t"]; W = n * pitch; z0 = (t - ch) / 2   # channel floor height

name = "ColdPlate"
if name in App.listDocuments():
    App.closeDocument(name)
doc = App.newDocument(name)

def box(label, l, w, h, x=0.0, y=0.0, z=0.0):
    b = doc.addObject("Part::Box", label)
    b.Length, b.Width, b.Height = l, w, h
    b.Placement.Base = App.Vector(x, y, z)
    return b

blank = box("PlateBlank", L, W, t)
chans = [box(f"Channel{i + 1}", L, cw, ch, 0, pitch / 2 + i * pitch - cw / 2, z0) for i in range(n)]
fuse = doc.addObject("Part::MultiFuse", "Channels"); fuse.Shapes = chans
plate = doc.addObject("Part::Cut", "Plate"); plate.Base = blank; plate.Tool = fuse
f1 = box("Fluid_1ch", L, cw, ch, 0, pitch / 2 - cw / 2, z0)
fh = box("Fluid_half", L, cw / 2, ch, 0, pitch / 2 - cw / 2, z0)
doc.recompute()
for o in (blank, fuse, *chans):
    if App.GuiUp:
        o.ViewObject.Visibility = False

print(f"plate {L:.0f} x {W:.0f} x {t:.0f} mm, {n} channels {cw:.0f} x {ch:.0f} mm, floor z = {z0:.2f} mm")
print(f"Plate volume {plate.Shape.Volume / 1e3:.3f} cm3 (blank {blank.Shape.Volume / 1e3:.3f}, "
      f"channels {fuse.Shape.Volume / 1e3:.3f}); Plate solids {len(plate.Shape.Solids)} valid {plate.Shape.isValid()}")
for o in (f1, fh):
    print(f"{o.Name}: volume {o.Shape.Volume / 1e3:.4f} cm3")
    for i, f in enumerate(o.Shape.Faces, 1):
        c = f.CenterOfMass
        print(f"   Face{i}: area {f.Area:8.2f} mm2  centre ({c.x:.2f}, {c.y:.2f}, {c.z:.2f})")

os.makedirs(os.path.join(M5, "geometry"), exist_ok=True)
f1.Shape.exportStep(os.path.join(M5, "geometry", "coldplate-channel.step"))
doc.saveAs(os.path.join(M5, "cold-plate.FCStd"))
print("saved cold-plate.FCStd and geometry/coldplate-channel.step")
