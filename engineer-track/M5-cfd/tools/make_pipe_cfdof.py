"""M5 Day 1-2 answer key: the laminar pipe (D 10 mm, L 150 mm, water, Re 100) set up in CfdOF.

Run from the FreeCAD 1.1.4 Python console with the CfdOF workbench installed (GUI needed: CfdOF
imports FreeCADGui):
    M5_DIR = r"C:\\...\\engineer-track\\M5-cfd"
    FOAM_DIR = r""     # optional: OpenFOAM folder if CfdOF preferences are not set yet
    RUN_MESH = False   # True: also run the mesher and the solver (needs OpenFOAM set in CfdOF preferences)
    exec(open(M5_DIR + r"\\tools\\make_pipe_cfdof.py").read())

It builds the same objects as the Day 2 GUI steps (Analysis container, Select models, Add fluid
properties, Initialise, 3 x Fluid boundary, CFD mesh, Solver job control), saves pipe-laminar-cfdof.FCStd,
writes the mesh case and the OpenFOAM case into <M5_DIR>/cases/cfdof/ and prints what it wrote.
"""
import os
import FreeCAD as App
import FreeCADGui as Gui
import Part

try:
    BASE = M5_DIR  # noqa: F821
except NameError:
    BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    RUN_MESH  # noqa: F821
except NameError:
    RUN_MESH = False
try:
    FOAM_DIR  # noqa: F821  optional: OpenFOAM folder, same as CfdOF preferences -> OpenFOAM install directory
except NameError:
    FOAM_DIR = ""

D, L = 10.0, 150.0            # mm  (pipe-params.csv: D = 0.01 m, L_lam = 0.15 m)
RHO, MU = 998.2, 0.0009982    # water, nu = 1e-6 m2/s
U_IN = 0.01                   # m/s -> Re = U D / nu = 100

if FOAM_DIR:  # e.g. r"C:\Program Files\blueCFD-Core-2024\OpenFOAM-11" or "/usr/lib/openfoam/openfoam2412"
    App.ParamGet("User parameter:BaseApp/Preferences/Mod/CfdOF").SetString("InstallationPath", FOAM_DIR)
Gui.activateWorkbench("CfdOFWorkbench")
from CfdOF import CfdAnalysis, CfdTools
from CfdOF.Solve import (CfdSolverFoam, CfdPhysicsSelection, CfdInitialiseFlowField,
                         CfdFluidMaterial, CfdFluidBoundary, CfdCaseWriterFoam)
from CfdOF.Mesh import CfdMesh, CfdMeshTools

doc = App.newDocument("pipe_laminar_cfdof")
pipe = doc.addObject("Part::Cylinder", "Pipe")
pipe.Radius, pipe.Height = D / 2, L
pipe.Placement = App.Placement(App.Vector(0, 0, 0), App.Rotation(App.Vector(0, 1, 0), 90))  # axis along +X
doc.recompute()
# Face1 = curved wall, Face2 = end at x = 0 (inlet), Face3 = end at x = 150 (outlet) -- checked in 1.1.4; sorted by x below anyway
faces = {f"Face{i+1}": f for i, f in enumerate(pipe.Shape.Faces)}
ends = sorted([n for n, f in faces.items() if f.Surface.__class__.__name__ == "Plane"],
              key=lambda n: faces[n].CenterOfMass.x)
inlet_face, outlet_face = ends[0], ends[1]
wall_face = [n for n in faces if n not in ends][0]
print("faces: inlet", inlet_face, "outlet", outlet_face, "wall", wall_face)

analysis = CfdAnalysis.makeCfdAnalysis("CfdAnalysis")
CfdTools.setActiveAnalysis(analysis)
analysis.OutputPath = os.path.join(BASE, "cases", "cfdof")

solver = CfdSolverFoam.makeCfdSolverFoam()
analysis.addObject(solver)
solver.InputCaseName = "pipe_laminar"
solver.MaxIterations = 2000
solver.ConvergenceTol = 1e-5

phys = CfdPhysicsSelection.makeCfdPhysicsSelection()
analysis.addObject(phys)
phys.Time, phys.Flow, phys.Phase, phys.Turbulence = "Steady", "Isothermal", "Single", "Laminar"

mat = CfdFluidMaterial.makeCfdFluidMaterial("FluidProperties")
analysis.addObject(mat)
m = mat.Material
m["Name"] = "Water (20 C, M5)"
m["Density"] = f"{RHO} kg/m^3"
m["DynamicViscosity"] = f"{MU} kg/m/s"
mat.Material = m

init = CfdInitialiseFlowField.makeCfdInitialFlowField()
analysis.addObject(init)
init.PotentialFlow = False
init.UseInletUValues = False
init.Ux, init.Uy, init.Uz = f"{U_IN} m/s", "0 m/s", "0 m/s"
init.UseOutletPValue = True

def bc(name, btype, sub, face):
    b = CfdFluidBoundary.makeCfdFluidBoundary(name)
    analysis.addObject(b)
    b.BoundaryType, b.BoundarySubType = btype, sub
    b.ShapeRefs = [(pipe, (face,))]
    return b

b_in = bc("inlet", "inlet", "uniformVelocityInlet", inlet_face)
b_in.VelocityIsCartesian = True
b_in.Ux, b_in.Uy, b_in.Uz = f"{U_IN} m/s", "0 m/s", "0 m/s"
b_out = bc("outlet", "outlet", "staticPressureOutlet", outlet_face)
b_out.Pressure = "0 Pa"
b_wall = bc("wall", "wall", "fixedWall", wall_face)
init.BoundaryP = b_out   # Initialise -> "Use value from boundary" needs the outlet chosen, else writeCase fails

mesh = CfdMesh.makeCfdMesh("Pipe_Mesh")
analysis.addObject(mesh)
mesh.Part = pipe
mesh.MeshUtility = "gmsh"
mesh.CharacteristicLengthMax = "1 mm"
doc.recompute()

doc.saveAs(os.path.join(BASE, "pipe-laminar-cfdof.FCStd"))

mt = CfdMeshTools.CfdMeshTools(mesh)
mt.writeMesh()
print("mesh case written:", mt.mesh_case_dir)
writer = CfdCaseWriterFoam.CfdCaseWriterFoam(analysis)
writer.writeCase()
print("OpenFOAM case written:", writer.case_folder)
print("tree:", [o.Label for o in analysis.Group])
if RUN_MESH:
    print("Now open the CFD mesh task panel (double-click Pipe_Mesh) -> Run mesher, then "
          "Solver job control -> Write -> Run. (Scripted runs of the mesher are not part of this key.)")
