# Chapter 08 screenshot scripts (FreeCAD 1.1.4). Each PART below is a separate script: split at the markers and run each with run.sh (they need h678.py and common.py).

# ===== PART ch08a.py =====
from h678 import *
setup()
doc=App.newDocument("DreamHouse"); Gui.activateWorkbench("PartWorkbench"); pump(20)
CREAM=(0.96,0.89,0.70); ROOF=(0.72,0.22,0.15)
hb=box(doc,"HouseBox",80,60,40,(0,0,0),CREAM); fit(); sel(hb); grab("ch08_house_box"); propshot("ch08_house_box_props")
ib=box(doc,"Inside",74,54,40,(3,3,3),(0.3,0.5,0.9)); ib.ViewObject.Transparency=50; fit(); unsel(); view3d("ch08_house_inside_box")
w=doc.addObject("Part::Cut","Walls"); w.Base=hb; w.Tool=ib; doc.recompute(); hb.ViewObject.Visibility=False; ib.ViewObject.Visibility=False; col(w,CREAM)
fit(); view3d("ch08_house_walls")
BL=(0.3,0.5,0.9)
door=box(doc,"Door",16,9,26,(32,-3,3),BL)
w1=box(doc,"Window1",14,9,12,(9,-3,16),BL); w2=box(doc,"Window2",14,9,12,(57,-3,16),BL)
w3=box(doc,"Window3",9,14,12,(-3,23,16),BL); w4=box(doc,"Window4",9,14,12,(74,23,16),BL)
for o in (door,w1,w2,w3,w4): o.ViewObject.Transparency=40
fit(); view3d("ch08_house_openings")
op=doc.addObject("Part::MultiFuse","Openings"); op.Shapes=[door,w1,w2,w3,w4]; doc.recompute()
for o in (door,w1,w2,w3,w4): o.ViewObject.Visibility=False
col(op,BL); op.ViewObject.Transparency=40; fit(); sel(op); grab("ch08_house_openings_union")
c=doc.addObject("Part::Cut","House"); c.Base=w; c.Tool=op; doc.recompute(); w.ViewObject.Visibility=False; op.ViewObject.Visibility=False; col(c,CREAM)
fit(); sel(c); grab("ch08_house_cut"); unsel(); view3d("ch08_house_cut_view")
# primitives panel wedge
Gui.runCommand("Part_Primitives",0); pump(40)
for cb in mw.findChildren(QtWidgets.QComboBox):
    if cb.isVisible():
        idx=[i for i in range(cb.count()) if cb.itemText(i)=="Wedge"]
        if idx: cb.setCurrentIndex(idx[0]); pump(20); break
vals={"Xmin":-5,"Xmax":85,"Ymin":0,"Ymax":25,"Zmin":-65,"Zmax":5,"X2min":40,"X2max":40,"Z2min":-65,"Z2max":5}
grab("ch08_house_wedge_panel_full")
Gui.Control.closeDialog(); pump(10)
r=doc.addObject("Part::Wedge","Roof")
for k,v in vals.items(): setattr(r,k,v)
doc.recompute(); col(r,ROOF); fit(); sel(r); grab("ch08_house_roof_default")
r.Placement=P(0,0,40,(1,0,0),90); doc.recompute(); fit(); sel(r); grab("ch08_house_roof"); unsel(); view3d("ch08_house_roof_view")
ch=box(doc,"Chimney",8,8,22,(58,35,45),(0.6,0.3,0.2))
# details: door panel, glass, garden, path
box(doc,"DoorPanel",16,1,26,(32,0.5,3),(0.45,0.28,0.12))
for i,(pos,sz) in enumerate([((9,1,16),(14,1,12)),((57,1,16),(14,1,12)),((1,23,16),(1,14,12)),((78,23,16),(1,14,12))]):
    g=box(doc,"Glass%d"%(i+1),*sz,pos,(0.55,0.8,0.95)); g.ViewObject.Transparency=50
box(doc,"Garden",140,120,2,(-30,-40,-2),(0.35,0.68,0.3))
box(doc,"Path",16,40,0.5,(32,-40,0),(0.75,0.72,0.68))
for i,x in enumerate([-15,95]):
    cyl(doc,"Trunk%d"%i,2,12,P(x,-20,0),c=(0.45,0.3,0.15)); sph(doc,"Leaves%d"%i,9,(x,-20,18),c=(0.2,0.55,0.2))
fit(); view3d("ch08_house_finished")
v=Gui.ActiveDocument.ActiveView; v.viewFront(); Gui.SendMsgToActiveView("ViewFit"); pump(10); view3d("ch08_house_front")
doc.saveAs("/tmp/c678_house.FCStd")
finish()

# ===== PART ch08b.py =====
from h678 import *
setup()
doc=App.newDocument("ToyCity"); Gui.activateWorkbench("PartWorkbench"); pump(20)
GRN=(0.38,0.7,0.32); ROAD=(0.3,0.3,0.32)
box(doc,"Ground",300,200,2,(0,0,-2),GRN)
r1=box(doc,"RoadLong",300,30,1,(0,85,0),ROAD); r2=box(doc,"RoadCross",30,200,1,(135,0,0),ROAD)
for i in range(9):
    if i==4: continue
    box(doc,"Line",14,2,0.4,(8+33*i,99,1),(1.0,1.0,1.0))
fit(); sel(r1); grab("ch08_city_roads_win"); unsel(); view3d("ch08_city_roads")
# first house
hb=box(doc,"HouseBody",30,25,20,(20,30,0),(0.96,0.89,0.70))
w=doc.addObject("Part::Wedge","HouseRoof")
for k,v in dict(Xmin=-3,Xmax=33,Ymin=0,Ymax=12,Zmin=-28,Zmax=3,X2min=15,X2max=15,Z2min=-28,Z2max=3).items(): setattr(w,k,v)
w.Placement=P(20,30,20,(1,0,0),90); col(w,(0.75,0.2,0.15))
dr=box(doc,"HouseDoor",6,1,10,(32,29.5,0),(0.45,0.28,0.12))
doc.recompute()
h=doc.addObject("Part::MultiFuse","House"); h.Shapes=[hb,w,dr]; doc.recompute()
for o in (hb,w,dr): o.ViewObject.Visibility=False
fit(); sel(h); grab("ch08_city_house_union"); unsel()
Gui.SendMsgToActiveView("ViewFit"); view3d("ch08_city_first_house")
sel(h); menushot("Part","ch08_city_simplecopy_menu",sub="Copy")
cols=[(0.96,0.89,0.70),(0.75,0.85,0.95),(0.98,0.8,0.8),(0.85,0.95,0.75),(0.95,0.95,0.95)]
pos=[(70,30),(190,30),(240,30),(20,140),(70,140),(190,140),(240,140)]
copies=[]
for i,(x,y) in enumerate(pos):
    s=doc.addObject("Part::Feature","House%03d"%(i+1)); s.Shape=h.Shape.copy()
    s.ViewObject.ShapeAppearance=h.ViewObject.ShapeAppearance
    s.Placement=App.Placement(V(x-20,y-30,0),App.Rotation())
    copies.append(s)
doc.recompute()
fit(); sel(copies[0]); grab("ch08_city_houses_win"); unsel(); view3d("ch08_city_houses")
# trees
def tree(n,x,y,kind):
    t=cyl(doc,n+"Trunk",2,8,P(x,y,0),c=(0.45,0.3,0.15))
    if kind: top=cone(doc,n+"Top",8,0,18,P(x,y,8),c=(0.15,0.5,0.2))
    else: top=sph(doc,n+"Top",7,(x,y,13),c=(0.25,0.6,0.22))
    return t,top
tree("Pine",115,20,1); tree("Oak",115,55,0)
fit(); view3d("ch08_city_tree_pair")
tps=[(170,20,1),(170,60,0),(10,15,0),(285,15,1),(115,130,1),(170,125,0),(115,180,0),(170,185,1),(285,185,0),(10,185,1)]
for i,(x,y,k) in enumerate(tps): tree("Tree%d"%i,x,y,k)
fit(); view3d("ch08_city_trees")
# car
def car(n,x,y,c,rot=0,doc=doc):
    parts=[box(doc,n+"Body",24,12,6,(0,0,3),c),box(doc,n+"Cabin",12,10,5,(5,1,9),c)]
    for j,(wx,wy) in enumerate([(5,0),(19,0),(5,14),(19,14)]):
        parts.append(cyl(doc,n+"Wheel%d"%j,3,2,P(wx,wy,3,(1,0,0),90),c=(0.1,0.1,0.1)))
    doc.recompute()
    f=doc.addObject("Part::MultiFuse",n); f.Shapes=parts; doc.recompute()
    for p in parts: p.ViewObject.Visibility=False
    f.Placement=App.Placement(V(x,y,1),App.Rotation(V(0,0,1),rot)); doc.recompute()
    return f
c1=car("Car",40,90,(0.85,0.15,0.15))
car("Car2",200,104,(0.15,0.35,0.85)); car("Car3",146,150,(0.95,0.75,0.1),90)
fit(); view3d("ch08_city_finished")
v=Gui.ActiveDocument.ActiveView; v.viewTop(); Gui.SendMsgToActiveView("ViewFit"); pump(10); view3d("ch08_city_top")
doc.saveAs("/tmp/c678_city.FCStd")
d3=App.newDocument("CarOnly"); pump(10)
parts=[box(d3,"Body",24,12,6,(0,0,3),(0.85,0.15,0.15)),box(d3,"Cabin",12,10,5,(5,1,9),(0.85,0.15,0.15))]
for j,(wx,wy) in enumerate([(5,0),(19,0),(5,14),(19,14)]):
    parts.append(cyl(d3,"Wheel%d"%(j+1),3,2,P(wx,wy,3,(1,0,0),90),c=(0.1,0.1,0.1)))
fit(); sel(parts[2]); grab("ch08_city_car_win"); unsel(); view3d("ch08_city_car")
finish()

# ===== PART ch08w.py =====
from h678 import *
setup()
doc=App.openDocument("/tmp/c678_house.FCStd"); Gui.activateWorkbench("PartWorkbench"); pump(20)
for o in doc.Objects:
    if o.Name not in ("House",): o.ViewObject.Visibility=False
fit()
Gui.runCommand("Part_Primitives",0); pump(40)
for cb in mw.findChildren(QtWidgets.QComboBox):
    if cb.isVisible():
        idx=[i for i in range(cb.count()) if cb.itemText(i)=="Wedge"]
        if idx: cb.setCurrentIndex(idx[0]); cb.activated.emit(idx[0]); pump(30); break
L=[]
sp=[s for s in mw.findChildren(QtWidgets.QAbstractSpinBox) if s.isVisible()]
for s in sp:
    L.append(type(s).__name__+" "+s.objectName()+" "+s.text())
open("/tmp/dbg106.txt","w").write("\n".join(L))
vals={"xmin":-5,"xmax":85,"ymin":0,"ymax":25,"zmin":-65,"zmax":5,"x2min":40,"x2max":40,"z2min":-65,"z2max":5}
for s in sp:
    n=s.objectName().lower().replace("wedge","")
    if n in vals:
        s.lineEdit().setText("%g mm"%vals[n]); s.editingFinished.emit() if hasattr(s,'editingFinished') else None
pump(10)
for s in sp:
    n=s.objectName()
    if n=="ZPositionQSB": s.lineEdit().setText("40.00 mm")
    if n=="AngleQSB": s.lineEdit().setText("90.00 °")
    if n=="XDirectionEdit": s.setValue(1)
    if n=="ZDirectionEdit": s.setValue(0)
pump(20)
grab("ch08_house_wedge_panel_full")
Gui.Control.closeDialog(); pump(10)
finish()
