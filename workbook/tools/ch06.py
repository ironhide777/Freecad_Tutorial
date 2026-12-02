# Chapter 06 screenshot scripts (FreeCAD 1.1.4). Each PART below is a separate script: split at the markers and run each with run.sh (they need h678.py and common.py).

# ===== PART ch06a.py =====
from h678 import *
setup()
doc=App.newDocument("SpinningTop"); Gui.activateWorkbench("PartWorkbench"); pump(20)
RED=(0.86,0.2,0.2); YEL=(0.98,0.8,0.15); BLU=(0.2,0.45,0.85); GRN=(0.3,0.7,0.35)
c=cone(doc,"Body",1,25,25,c=RED); fit(); sel(c); grab("ch06_top_cone"); propshot("ch06_top_cone_props")
d=cyl(doc,"Disc",25,5,P(0,0,25),c=YEL); fit(); sel(d); grab("ch06_top_disc")
h=cyl(doc,"Handle",3,20,P(0,0,30),c=BLU); fit(); sel(h); grab("ch06_top_handle")
k=sph(doc,"Knob",5,(0,0,50),c=GRN); fit(); sel(k); grab("ch06_top_knob")
unsel(); fit(); view3d("ch06_top_finished")
Gui.ActiveDocument.ActiveView.viewFront(); Gui.SendMsgToActiveView("ViewFit"); pump(10); view3d("ch06_top_front")
f=doc.addObject("Part::MultiFuse","Fusion"); f.Shapes=[c,d,h,k]; doc.recompute()
for o in (c,d,h,k): o.ViewObject.Visibility=False
col(f,RED); fit(); sel(f); grab("ch06_top_union")
doc.saveAs("/tmp/c678_top.FCStd")
# own toy idea: stacking ring toy + yo-yo
d2=App.newDocument("Ideas"); pump(10)
cyl(d2,"Base",30,6,c=(0.55,0.35,0.2)); cyl(d2,"Pole",5,60,P(0,0,6),c=(0.8,0.6,0.35))
cols=[(0.86,0.2,0.2),(0.98,0.55,0.1),(0.98,0.85,0.15),(0.3,0.7,0.35),(0.2,0.45,0.85)]
for i,cc in enumerate(cols):
    t=d2.addObject("Part::Torus","Ring%d"%i); t.Radius1=24-3.5*i; t.Radius2=5-0.4*i
    t.Placement.Base=V(0,0,6+5+i*10); col(t,cc)
sph(d2,"Top",7,(0,0,68),c=(0.86,0.2,0.2))
# yo-yo
cyl(d2,"YoA",18,8,P(80,0,30,(1,0,0),-90),c=BLU); cyl(d2,"Axle",4,6,P(80,8,30,(1,0,0),-90),c=YEL)
cyl(d2,"YoB",18,8,P(80,14,30,(1,0,0),-90),c=BLU)
fit(); view3d("ch06_own_ideas")
finish()

# ===== PART ch06b.py =====
from h678 import *
setup()
doc=App.newDocument("Pig"); Gui.activateWorkbench("PartWorkbench"); pump(20)
PINK=(1.0,0.62,0.72); DPINK=(0.93,0.42,0.58); BLK=(0.08,0.08,0.08)
b=sph(doc,"Body",20,(0,0,22),c=PINK); fit(); sel(b); grab("ch06_pig_body")
h=sph(doc,"Head",13,(24,0,30),c=PINK); fit(); unsel(); view3d("ch06_pig_head")
s=cyl(doc,"Snout",6,6,P(34,0,28,(0,1,0),90),c=DPINK); fit(); sel(s)
Gui.runCommand("Std_Placement",0); pump(40); grab("ch06_pig_snout_placement")
Gui.Control.closeDialog(); pump(10); unsel()
legs=[]
for i,(x,y) in enumerate([(10,10),(10,-10),(-10,10),(-10,-10)]):
    legs.append(cyl(doc,"Leg%d"%(i+1),5,12,P(x,y,0),c=PINK))
fit(); view3d("ch06_pig_legs")
e1=cone(doc,"EarLeft",5,0,8,P(22,8,39,(1,0,0),-25),c=DPINK)
e2=cone(doc,"EarRight",5,0,8,P(22,-8,39,(1,0,0),25),c=DPINK)
fit(); view3d("ch06_pig_ears")
sph(doc,"EyeLeft",2,(34,5,35),c=BLK); sph(doc,"EyeRight",2,(34,-5,35),c=BLK)
t=doc.addObject("Part::Torus","Tail"); t.Radius1=3; t.Radius2=1; t.Placement=P(-21,0,28,(0,1,0),90); col(t,DPINK)
fit(); view3d("ch06_pig_finished")
v=Gui.ActiveDocument.ActiveView
v.viewFront(); Gui.SendMsgToActiveView("ViewFit"); pump(10); view3d("ch06_pig_front")
finish()

# ===== PART ch06c.py =====
from h678 import *
setup()
doc=App.newDocument("Castle"); Gui.activateWorkbench("PartWorkbench"); pump(20)
STONE=(0.72,0.70,0.64); TOW=(0.80,0.76,0.66); RED=(0.8,0.2,0.2)
fw=box(doc,"FrontWall",100,6,25,(0,0,0),STONE)
bw=box(doc,"BackWall",100,6,25,(0,94,0),STONE)
lw=box(doc,"LeftWall",6,100,25,(0,0,0),STONE)
rw=box(doc,"RightWall",6,100,25,(94,0,0),STONE)
fit(); sel(fw); grab("ch06_castle_walls_win"); propshot("ch06_castle_wall_props"); unsel(); view3d("ch06_castle_walls")
towers=[]
for i,(x,y) in enumerate([(3,3),(97,3),(3,97),(97,97)]):
    towers.append(cyl(doc,"Tower%d"%(i+1),10,40,P(x,y,0),c=TOW))
fit(); sel(towers[1]); grab("ch06_castle_towers_win"); unsel(); view3d("ch06_castle_towers")
roofs=[cone(doc,"Roof%d"%(i+1),12,0,18,P(x,y,40),c=RED) for i,(x,y) in enumerate([(3,3),(97,3),(3,97),(97,97)])]
fit(); sel(roofs[0]); propshot("ch06_castle_roof_props"); unsel(); view3d("ch06_castle_roofs")
g=box(doc,"Gate",20,12,16,(40,-3,0),(0.3,0.5,0.9)); g.ViewObject.Transparency=40
fit(); view3d("ch06_castle_gate_box")
sel(fw,g); grab("ch06_castle_gate_select")
c=doc.addObject("Part::Cut","FrontWallWithGate"); c.Base=fw; c.Tool=g; doc.recompute()
fw.ViewObject.Visibility=False; g.ViewObject.Visibility=False; col(c,STONE)
fit(); sel(c); grab("ch06_castle_gate_cut"); unsel(); view3d("ch06_castle_gate")
# battlement copy demo
b1=box(doc,"Block",6,6,6,(8,0,25),STONE); fit(); sel(b1); menushot("Edit","ch06_castle_duplicate_menu")
blocks=[b1]
xs=[8+14*i for i in range(7)]
for x in xs[1:]: blocks.append(box(doc,"Block",6,6,6,(x,0,25),STONE))
for x in xs: blocks.append(box(doc,"Block",6,6,6,(x,94,25),STONE))
for y in xs: blocks.append(box(doc,"Block",6,6,6,(0,y,25),STONE)); blocks.append(box(doc,"Block",6,6,6,(94,y,25),STONE))
fit(); sel(blocks[1]); grab("ch06_castle_battlements_win"); unsel(); view3d("ch06_castle_battlements")
doc.saveAs("/tmp/c678_castle.FCStd")
v=Gui.ActiveDocument.ActiveView; v.viewFront(); Gui.SendMsgToActiveView("ViewFit"); pump(10); view3d("ch06_castle_front")
finish()

# ===== PART ch06d.py =====
from h678 import *
setup()
doc=App.openDocument("/tmp/c678_castle.FCStd"); Gui.activateWorkbench("PartWorkbench"); pump(30)
t=doc.getObject("Tower1"); fit(); sel(t)
dlg("Std_SetAppearance","ch06_deco_appearance_dlg",crop=False); Gui.Control.closeDialog(); pump(20)
sel(t); dlg("Std_SetMaterial","ch06_deco_material_dlg"); Gui.Control.closeDialog(); pump(20)
# transparency via View tab
sel(t); proptab("View"); propshot("ch06_deco_view_tab"); proptab("Data")
r=doc.getObject("Roof1"); unsel()
# shiny gold roof & transparency demo
for n in ("Roof1","Roof2","Roof3","Roof4"):
    o=doc.getObject(n); o.ViewObject.ShapeAppearance=[App.Material(DiffuseColor=(0.85,0.65,0.13),SpecularColor=(1.0,0.9,0.5),Shininess=0.9)]
fit(); view3d("ch06_deco_gold_roofs")
doc.getObject("FrontWallWithGate").ViewObject.Transparency=60; fit(); view3d("ch06_deco_transparent")
doc.getObject("FrontWallWithGate").ViewObject.Transparency=0
# per face
c=doc.getObject("FrontWallWithGate"); sel(c)
Gui.runCommand("Part_ColorPerFace",0); pump(40); grab("ch06_deco_perface")
Gui.Control.closeDialog(); pump(10); unsel()
# final decorated
gr=box(doc,"Ground",160,160,2,(-30,-30,-2),(0.35,0.65,0.3))
for i,(x,y) in enumerate([(3,3),(97,3),(3,97),(97,97)]):
    cyl(doc,"Pole%d"%i,0.8,14,P(x,y,56),c=(0.3,0.2,0.1))
    box(doc,"Flag%d"%i,10,1,6,(x,y-0.5,63),[(0.2,0.4,0.9),(0.95,0.8,0.1)][i%2])
dr=box(doc,"Door",18,1,15,(41,-1.2,0),(0.45,0.28,0.12))
cols={"Roof1":(0.2,0.4,0.85),"Roof2":(0.8,0.2,0.2),"Roof3":(0.8,0.2,0.2),"Roof4":(0.2,0.4,0.85)}
for n,cc in cols.items(): col(doc.getObject(n),cc)
fit(); view3d("ch06_deco_finished")
doc.saveAs("/tmp/c678_castle2.FCStd")
finish()

# ===== PART ch06e.py =====
from h678 import *
setup()
doc=App.openDocument("/tmp/c678_castle.FCStd"); Gui.activateWorkbench("PartWorkbench"); pump(30)
t=doc.getObject("Tower1"); fit(); sel(t)
Gui.runCommand("Std_SetAppearance",0); pump(40)
cbs=[c for c in mw.findChildren(QtWidgets.QComboBox) if c.isVisible() and c.count()>5 and any("Gold" in c.itemText(i) for i in range(c.count()))]
App.Console.PrintMessage("combos %d\n"%len(cbs))
if cbs:
    cb=cbs[0]; App.Console.PrintMessage(str([cb.itemText(i) for i in range(cb.count())])+"\n")
    cb.showPopup(); pump(40); rootshot("ch06_deco_material_list"); cb.hidePopup(); pump(10)
else:
    for c in mw.findChildren(QtWidgets.QComboBox):
        if c.isVisible(): App.Console.PrintMessage("cb %d %s\n"%(c.count(),c.itemText(0)))
res={}
def cb():
    w=QtWidgets.QApplication.activeModalWidget(); pump(20); rootshot("ch06_deco_custom_app")
    if w:
        g=w.frameGeometry(); res['geo']=(g.x(),g.y(),g.width(),g.height()); w.reject()
QtCore.QTimer.singleShot(1500,cb)
bt=[b for b in mw.findChildren(QtWidgets.QPushButton) if b.isVisible() and b.text().replace("&","")=="Appearance"]
if bt: bt[0].click()
pump(20)
if 'geo' in res:
    x,y,ww,hh=res['geo']; subprocess.run(["convert",OUT+"ch06_deco_custom_app.png","-crop","%dx%d+%d+%d"%(ww+12,hh+12,max(0,x-6),max(0,y-6)),"+repage",OUT+"ch06_deco_custom_app.png"])
Gui.Control.closeDialog(); pump(10)
c=doc.getObject("FrontWallWithGate")
n=len(c.Shape.Faces); mats=[]
for f in c.Shape.Faces:
    nrm=f.normalAt(*f.Surface.parameter(f.CenterOfMass)) if hasattr(f.Surface,'parameter') else App.Vector(0,0,1)
    if nrm.y<-0.9 and f.CenterOfMass.y<0.5: mats.append(App.Material(DiffuseColor=(0.2,0.45,0.85)))
    else: mats.append(App.Material(DiffuseColor=(0.72,0.70,0.64)))
c.ViewObject.ShapeAppearance=mats
unsel(); fit(); view3d("ch06_deco_face_done")
finish()
