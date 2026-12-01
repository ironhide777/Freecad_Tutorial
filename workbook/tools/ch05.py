# Chapter 5 screenshot scripts (FreeCAD 1.1.4). Uses h.py/anno.py/mk.py from tools/ch04.py.
# ===== c5a.py =====
import sys; sys.path.insert(0,"/workspace/work/fc/s104")
from h import *
setup()
def sel(o):
    Gui.Selection.clearSelection(); Gui.Selection.addSelection(App.ActiveDocument.Name,o.Name); pump(15)
def placedlg(o,name):
    sel(o); Gui.runCommand("Std_Placement"); pump(40); grab(name); Gui.Control.closeDialog(); pump(20); Gui.Selection.clearSelection()
R=App.Rotation; P=App.Placement
# ---------- CAR
doc=App.newDocument("ToyCar"); Gui.activateWorkbench("PartWorkbench"); pump(30)
b=doc.addObject("Part::Box","Body"); b.Length=60;b.Width=30;b.Height=15; b.Placement.Base=V(0,0,8)
doc.recompute(); col(b,(0.85,0.2,0.2)); fit(); sel(b); grab("ch05_car_body_full"); Gui.Selection.clearSelection(); view3d("ch05_car_s1")
c=doc.addObject("Part::Box","Cabin"); c.Length=30;c.Width=26;c.Height=12; c.Placement.Base=V(15,2,23)
doc.recompute(); col(c,(0.6,0.85,0.95)); fit(); view3d("ch05_car_s2")
w=doc.addObject("Part::Cylinder","Wheel"); w.Radius=8; w.Height=5; w.Placement=P(V(12,-5,8),R(V(1,0,0),-90))
doc.recompute(); col(w,(0.2,0.2,0.2)); fit(); view3d("ch05_car_s3")
placedlg(w,"ch05_car_placement")
ws=[w]
for i,p in enumerate([V(48,-5,8),V(12,30,8),V(48,30,8)]):
    n=doc.addObject("Part::Cylinder","Wheel%03d"%(i+1)); n.Radius=8;n.Height=5; n.Placement=P(p,R(V(1,0,0),-90)); ws.append(n)
doc.recompute()
for n in ws: col(n,(0.2,0.2,0.2))
fit(); view3d("ch05_car_s4"); grab("ch05_car_s4_full")
# hubcaps + lights for fun
caps=[]
for i,p in enumerate([V(12,-6,8),V(48,-6,8)]):
    h=doc.addObject("Part::Cylinder","Hubcap%03d"%i); h.Radius=4;h.Height=1.5; h.Placement=P(p,R(V(1,0,0),-90)); caps.append(h)
for i,p in enumerate([V(12,35,8),V(48,35,8)]):
    h=doc.addObject("Part::Cylinder","Hubcap%03d"%(i+2)); h.Radius=4;h.Height=1.5; h.Placement=P(p,R(V(1,0,0),-90)); caps.append(h)
for i,y in enumerate([6,24]):
    l=doc.addObject("Part::Sphere","Light%03d"%i); l.Radius=3; l.Placement.Base=V(60,y,17); caps.append(l)
doc.recompute()
for h in caps: col(h,(0.95,0.85,0.2))
col(b,(0.2,0.45,0.9)); fit(); view3d("ch05_car_s5"); view3d("ch05_car_done")
Gui.ActiveDocument.ActiveView.viewFront() if False else None
doc.saveAs("/workspace/work/fc/s104/car.FCStd")
# ---------- ROCKET
doc=App.newDocument("Rocket"); pump(10)
bd=doc.addObject("Part::Cylinder","RocketBody"); bd.Radius=10; bd.Height=60
doc.recompute(); col(bd,(0.92,0.92,0.95)); fit(); sel(bd); grab("ch05_rocket_body_full"); Gui.Selection.clearSelection(); view3d("ch05_rocket_s1")
no=doc.addObject("Part::Cone","Nose"); no.Radius1=10; no.Radius2=0; no.Height=25; no.Placement.Base=V(0,0,60)
doc.recompute(); col(no,(0.9,0.2,0.2)); fit(); sel(no); grab("ch05_rocket_nose_full"); Gui.Selection.clearSelection(); view3d("ch05_rocket_s2")
fins=[]
f=doc.addObject("Part::Box","Fin"); f.Length=22; f.Width=2; f.Height=20; f.Placement.Base=V(0,-1,0)
doc.recompute(); col(f,(0.9,0.2,0.2)); fit(); view3d("ch05_rocket_s3"); fins.append(f)
for i,a in enumerate([120,240]):
    g=doc.addObject("Part::Box","Fin%03d"%(i+1)); g.Length=22; g.Width=2; g.Height=20
    rot=R(V(0,0,1),a); g.Placement=P(rot.multVec(V(0,-1,0)),rot); fins.append(g)
doc.recompute()
for g in fins: col(g,(0.9,0.2,0.2))
fit(); view3d("ch05_rocket_s4")
placedlg(fins[1],"ch05_rocket_placement")
nz=doc.addObject("Part::Cone","Nozzle"); nz.Radius1=8; nz.Radius2=6; nz.Height=6; nz.Placement.Base=V(0,0,-6)
wd=doc.addObject("Part::Cylinder","Window"); wd.Radius=4; wd.Height=2; wd.Placement=P(V(0,-9.5,42),R(V(1,0,0),90))
doc.recompute(); col(nz,(0.35,0.35,0.4)); col(wd,(0.3,0.7,0.95)); fit(); view3d("ch05_rocket_s5")
log("rocket window", wd.Shape.BoundBox)
col(bd,(0.95,0.95,0.97)); fit(); view3d("ch05_rocket_done")
doc.saveAs("/workspace/work/fc/s104/rocket.FCStd")
finish()
# ===== c5b.py =====
import sys; sys.path.insert(0,"/workspace/work/fc/s104")
from h import *
setup()
def sel(*os):
    Gui.Selection.clearSelection()
    for o in os: Gui.Selection.addSelection(App.ActiveDocument.Name,o.Name)
    pump(15)
R=App.Rotation; P=App.Placement
doc=App.newDocument("Cup"); Gui.activateWorkbench("PartWorkbench"); pump(30)
oc=doc.addObject("Part::Cylinder","Outside"); oc.Radius=30; oc.Height=80
doc.recompute(); col(oc,(0.95,0.55,0.25)); fit(); view3d("ch05_cup_s1")
t=doc.addObject("Part::Torus","Handle"); t.Radius1=18; t.Radius2=4; t.Placement=P(V(30,0,40),R(V(1,0,0),90))
doc.recompute(); col(t,(0.3,0.6,0.9)); fit(); view3d("ch05_cup_s2"); sel(t); grab("ch05_cup_handle_full"); Gui.Selection.clearSelection()
sel(oc,t); grab("ch05_cup_union_select"); Gui.Selection.clearSelection()
u=doc.addObject("Part::MultiFuse","Fusion"); u.Shapes=[oc,t]; doc.recompute(); oc.Visibility=t.Visibility=False
col(u,(0.95,0.55,0.25)); fit(); view3d("ch05_cup_s3")
ic=doc.addObject("Part::Cylinder","Inside"); ic.Radius=26; ic.Height=80; ic.Placement.Base=V(0,0,5)
doc.recompute(); col(ic,(0.3,0.6,0.9)); fit(); view3d("ch05_cup_s4")
sel(u,ic); grab("ch05_cup_cut_select"); Gui.Selection.clearSelection()
ct=doc.addObject("Part::Cut","Cut"); ct.Base=u; ct.Tool=ic; doc.recompute(); u.Visibility=ic.Visibility=False
log("cup valid",ct.Shape.isValid(),ct.Shape.Volume)
col(ct,(0.95,0.55,0.25)); fit(); view3d("ch05_cup_s5"); grab("ch05_cup_s5_full")
col(ct,(0.2,0.65,0.55)); fit(); view3d("ch05_cup_done")
doc.saveAs("/workspace/work/fc/s104/cup.FCStd")
# revolution way
d2=App.newDocument("CupSpin"); Gui.activateWorkbench("PartDesignWorkbench"); pump(30)
body=d2.addObject("PartDesign::Body","Body"); Gui.ActiveDocument.ActiveView.setActiveObject("pdbody",body)
XZ=[o for o in body.Origin.OriginFeatures if o.Role=="XZ_Plane"][0]
sk=body.newObject("Sketcher::SketchObject","Sketch"); sk.AttachmentSupport=(XZ,[""]); sk.MapMode="FlatFace"
import Sketcher, Part
pts=[V(0,0,0),V(30,0,0),V(30,80,0),V(26,80,0),V(26,5,0),V(0,5,0)]
for k in range(6): sk.addGeometry(Part.LineSegment(pts[k],pts[(k+1)%6]),False)
cs=[Sketcher.Constraint('Coincident',k,2,(k+1)%6,1) for k in range(6)]
cs+=[Sketcher.Constraint('Coincident',0,1,-1,1),Sketcher.Constraint('Horizontal',0),Sketcher.Constraint('Vertical',1),Sketcher.Constraint('Horizontal',2),Sketcher.Constraint('Vertical',3),Sketcher.Constraint('Horizontal',4),Sketcher.Constraint('Vertical',5),
     Sketcher.Constraint('DistanceX',0,1,0,2,30),Sketcher.Constraint('DistanceY',1,1,1,2,80),Sketcher.Constraint('DistanceX',2,2,2,1,4),Sketcher.Constraint('DistanceY',0,1,4,2,5)]
sk.addConstraint(cs); d2.recompute()
log("sk dof", sk.solve(), sk.Placement)
Gui.ActiveDocument.setEdit(sk.Name); pump(40); skcam(15,40,110); grab("ch05_cup_rev_sketch"); Gui.ActiveDocument.resetEdit(); pump(10)
rv=body.newObject("PartDesign::Revolution","Revolution"); rv.Profile=sk; rv.ReferenceAxis=(sk,["V_Axis"]); rv.Angle=360
d2.recompute(); log("rev",rv.Shape.isValid(),rv.Shape.Volume)
fit(); Gui.ActiveDocument.setEdit(rv.Name); pump(40); grab("ch05_cup_rev_dialog"); Gui.ActiveDocument.resetEdit(); pump(10)
col(rv,(0.95,0.55,0.25)); fit(); view3d("ch05_cup_rev_result")
d2.saveAs("/workspace/work/fc/s104/cupspin.FCStd")
done()
# ===== c5c.py =====
import sys; sys.path.insert(0,"/workspace/work/fc/s104")
from h import *
setup()
def sel(*os):
    Gui.Selection.clearSelection()
    for o in os: Gui.Selection.addSelection(App.ActiveDocument.Name,o.Name)
    pump(15)
R=App.Rotation; P=App.Placement
d2=App.openDocument("/workspace/work/fc/s104/cupspin.FCStd"); Gui.activateWorkbench("PartDesignWorkbench"); pump(30)
Gui.ActiveDocument.setEdit("Sketch"); pump(40); skcamXZ(15,40,110); grab("ch05_cup_rev_sketch"); Gui.ActiveDocument.resetEdit(); pump(10)
App.closeDocument(d2.Name)
doc=App.newDocument("Robot"); Gui.activateWorkbench("PartWorkbench"); pump(30)
def box(n,l,w,h,p,c):
    o=doc.addObject("Part::Box",n); o.Length=l;o.Width=w;o.Height=h;o.Placement.Base=p; doc.recompute(); col(o,c); return o
def cyl(n,r,h,p,c):
    o=doc.addObject("Part::Cylinder",n); o.Radius=r;o.Height=h;o.Placement.Base=p; doc.recompute(); col(o,c); return o
def sph(n,r,p,c):
    o=doc.addObject("Part::Sphere",n); o.Radius=r;o.Placement.Base=p; doc.recompute(); col(o,c); return o
G=(0.6,0.65,0.72); B=(0.25,0.5,0.9); Y=(0.98,0.8,0.2); RD=(0.9,0.25,0.2)
b=box("RobotBody",30,20,40,V(0,0,30),G); fit(); sel(b); grab("ch05_robot_body_full"); Gui.Selection.clearSelection(); view3d("ch05_robot_s1")
hd=box("Head",20,18,18,V(5,1,72),G); fit(); view3d("ch05_robot_s2")
e1=sph("Eye",3,V(10,1,82),Y); e2=sph("Eye001",3,V(20,1,82),Y); fit(); view3d("ch05_robot_s3")
a1=cyl("Arm",4,32,V(-5,10,36),B); fit(); sel(a1); grab("ch05_robot_arm_full"); Gui.Selection.clearSelection()
a2=cyl("Arm001",4,32,V(35,10,36),B); fit(); view3d("ch05_robot_s4")
l1=cyl("Leg",5,30,V(8,10,0),B); l2=cyl("Leg001",5,30,V(22,10,0),B); fit(); view3d("ch05_robot_s5")
an=cyl("Antenna",1,8,V(15,10,90),G); bl=sph("AntennaBall",2.5,V(15,10,99),RD); fit(); view3d("ch05_robot_s6")
mo=box("Mouth",10,1,2,V(10,0.5,76),RD)
btn1=sph("Button",2,V(10,0,55),RD); btn2=sph("Button001",2,V(20,0,55),Y)
col(b,(0.75,0.78,0.82)); col(hd,(0.75,0.78,0.82)); fit(); view3d("ch05_robot_s7"); view3d("ch05_robot_done"); grab("ch05_robot_done_full")
doc.saveAs("/workspace/work/fc/s104/robot.FCStd")
done()
