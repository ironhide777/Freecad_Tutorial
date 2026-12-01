# Screenshot scripts for ch02. Several separate scripts joined in one file; each '# =====' part was run on its own with:
#   DISP=102 /workspace/work/fc/scripts/run.sh <part>.py   (base*.py are exec'd by the others). annot.py crops/annotates into shots/final102/.
# ===== base2.py
from common import *
from PySide import QtWidgets, QtGui, QtCore
setup()
doc=App.newDocument("Blocks"); pump(20)
Gui.activateWorkbench("PartWorkbench"); pump(30)
v=Gui.ActiveDocument.ActiveView
def fit():
    v.viewIsometric(); Gui.SendMsgToActiveView("ViewFit"); pump(20)
def sel(o):
    Gui.Selection.clearSelection(); Gui.Selection.addSelection(doc.Name,o.Name); pump()
def popup_shot(name, trigger, crop_widget=False):
    """schedule screenshot+close of a modal popup/dialog triggered by trigger()"""
    def shoot():
        pump(5); rootshot(name)
        w=QtWidgets.QApplication.activePopupWidget() or QtWidgets.QApplication.activeModalWidget()
        if w: w.close()
    QtCore.QTimer.singleShot(1200, shoot); trigger(); pump(10)
def tree():
    for t in mw.findChildren(QtWidgets.QTreeWidget):
        if t.isVisible() and t.topLevelItemCount()>0: return t
def tree_item(label):
    t=tree(); it=t.findItems(label, QtCore.Qt.MatchRecursive|QtCore.Qt.MatchExactly,0)
    return t, it[0] if it else None
def tree_context(name,label):
    t,it=tree_item(label); r=t.visualItemRect(it); p=r.center()
    ev=QtGui.QContextMenuEvent(QtGui.QContextMenuEvent.Mouse,p,t.viewport().mapToGlobal(p))
    popup_shot(name, lambda: QtWidgets.QApplication.sendEvent(t.viewport(),ev))
def menu_shot(name,title):
    for a in mw.menuBar().actions():
        if a.text().replace("&","")==title:
            m=a.menu(); g=mw.menuBar().mapToGlobal(mw.menuBar().actionGeometry(a).bottomLeft())
            popup_shot(name, lambda: m.exec(g)); return
# ===== ch02a.py
from common import *
setup()
doc=App.newDocument("Blocks"); pump(20)
Gui.activateWorkbench("PartWorkbench"); pump(30)
v=Gui.ActiveDocument.ActiveView
def fit():
    v.viewIsometric(); Gui.SendMsgToActiveView("ViewFit"); pump(20)
grab("ch02_part_wb")
Gui.runCommand("Part_Box"); doc.recompute(); pump()
c=doc.ActiveObject; fit()
Gui.Selection.addSelection(doc.Name,c.Name); grab("ch02_cube"); Gui.Selection.clearSelection()
c.Placement.Base=App.Vector(-40,0,0)
Gui.runCommand("Part_Sphere"); doc.recompute(); s=doc.ActiveObject; fit()
Gui.Selection.addSelection(doc.Name,s.Name); grab("ch02_sphere"); Gui.Selection.clearSelection()
s.Placement.Base=App.Vector(0,40,0)
Gui.runCommand("Part_Cylinder"); doc.recompute(); cy=doc.ActiveObject; fit()
Gui.Selection.addSelection(doc.Name,cy.Name); grab("ch02_cylinder"); Gui.Selection.clearSelection()
cy.Placement.Base=App.Vector(40,0,0)
Gui.runCommand("Part_Cone"); doc.recompute(); co=doc.ActiveObject; fit()
Gui.Selection.addSelection(doc.Name,co.Name); grab("ch02_cone"); Gui.Selection.clearSelection()
co.Placement.Base=App.Vector(80,0,0); doc.recompute(); fit(); view3d("ch02_four_shapes")
# change size
c.Length=40; c.Height=10; doc.recompute(); fit()
Gui.Selection.addSelection(doc.Name,c.Name); grab("ch02_size")
doc.saveAs("/tmp/w102_a.FCStd")
finish()
# ===== ch02b.py
exec(open("/workspace/work/fc/scripts/w102/base2.py").read())
c=doc.addObject("Part::Box","Cube"); c.Length=c.Width=c.Height=20
s=doc.addObject("Part::Sphere","Sphere"); s.Radius=10; s.Placement.Base=App.Vector(45,10,10)
doc.recompute(); fit()
# expand placement in property editor
sel(c)
pe=[t for t in mw.findChildren(QtWidgets.QTreeView) if t.isVisible() and t.__class__.__name__!="QTreeWidget" and t.model() and t.model().rowCount()>2]
App.Console.PrintMessage("PE %d\n"%len(pe))
for t in pe:
    m=t.model()
    def walk(idx,depth=0):
        for r in range(m.rowCount(idx)):
            i=m.index(r,0,idx); txt=str(m.data(i))
            if txt in ("Placement","Position","Base") : t.expand(i)
            if depth<3: walk(i,depth+1)
    walk(QtCore.QModelIndex())
pump(); grab("ch02_placement_prop")
c.Placement.Base=App.Vector(0,0,20); doc.recompute(); pump(); fit(); sel(c); grab("ch02_moved_up")
c.Placement.Base=App.Vector(0,0,0); doc.recompute()
# Edit > Placement
sel(c); Gui.runCommand("Std_Placement"); pump(40); grab("ch02_placement_dialog")
Gui.Control.closeDialog(); pump()
c.Placement=App.Placement(App.Vector(0,0,0),App.Rotation(App.Vector(0,0,1),45)); doc.recompute(); fit(); sel(c); grab("ch02_rotated")
c.Placement=App.Placement(); doc.recompute(); fit()
# transform dragger
sel(c); Gui.runCommand("Std_TransformManip"); pump(40); grab("ch02_transform")
Gui.Control.closeDialog(); pump(); Gui.ActiveDocument.resetEdit(); pump()
menu_shot("ch02_edit_menu","Edit")
sel(c); tree_context("ch02_tree_menu","Cube")
doc.saveAs("/tmp/w102_b.FCStd")
finish()
# ===== ch02c.py
exec(open("/workspace/work/fc/scripts/w102/base2.py").read())
c=doc.addObject("Part::Box","Cube"); c.Length=c.Width=c.Height=20
s=doc.addObject("Part::Sphere","Sphere"); s.Radius=10; s.Placement.Base=App.Vector(45,10,10)
doc.recompute(); fit()
c.Placement=App.Placement(App.Vector(0,0,0),App.Rotation(App.Vector(0,0,1),30)); doc.recompute(); fit(); sel(c); grab("ch02_rotated")
c.Placement=App.Placement(); doc.recompute(); fit()
menu_shot("ch02_edit_menu","Edit")
sel(c); tree_context("ch02_tree_menu","Cube")
# duplicate
sel(c); Gui.runCommand("Std_DuplicateSelection"); doc.recompute(); pump()
c2=doc.Objects[-1]; c2.Placement.Base=App.Vector(0,35,0); doc.recompute(); fit(); sel(c2); grab("ch02_copy")
# delete
sel(c2); grab("ch02_delete_before")
doc.removeObject(c2.Name); doc.recompute(); pump(); Gui.Selection.clearSelection(); fit(); grab("ch02_delete_after")
# appearance
sel(c)
def dlg():
    pump(20); rootshot("ch02_appearance_dlg")
    for w in QtWidgets.QApplication.topLevelWidgets():
        if isinstance(w,QtWidgets.QDialog) and w.isVisible(): App.Console.PrintMessage("DLG "+w.windowTitle()+"\n"); w.close()
QtCore.QTimer.singleShot(1500,dlg)
Gui.runCommand("Std_SetAppearance"); pump(60)
Gui.Control.closeDialog(); pump()
Gui.ActiveDocument.getObject("Cube").ShapeAppearance=[App.Material(DiffuseColor=(0.9,0.2,0.2))]
Gui.ActiveDocument.getObject("Sphere").ShapeAppearance=[App.Material(DiffuseColor=(0.2,0.5,0.9))]
Gui.Selection.clearSelection(); pump(); view3d("ch02_coloured")
# view tab
sel(c)
for tb in mw.findChildren(QtWidgets.QTabBar):
    for i in range(tb.count()):
        if tb.tabText(i)=="View" and tb.isVisible(): tb.setCurrentIndex(i)
pump(); grab("ch02_view_tab")
Gui.ActiveDocument.getObject("Cube").Transparency=60; Gui.Selection.clearSelection(); pump(); view3d("ch02_transparent")
Gui.ActiveDocument.getObject("Cube").Transparency=0
Gui.ActiveDocument.getObject("Sphere").Visibility=False; pump(); grab("ch02_hidden")
Gui.ActiveDocument.getObject("Sphere").Visibility=True
for tb in mw.findChildren(QtWidgets.QTabBar):
    for i in range(tb.count()):
        if tb.tabText(i)=="Data" and tb.isVisible(): tb.setCurrentIndex(i)
finish()
# ===== ch02d.py
exec(open("/workspace/work/fc/scripts/w102/base2.py").read())
c=doc.addObject("Part::Box","Cube"); c.Length=c.Width=c.Height=20
doc.recompute(); fit(); sel(c)
Gui.runCommand("Std_SetAppearance"); pump(40)
btn=[b for b in mw.findChildren(QtWidgets.QPushButton) if b.isVisible() and b.text().replace("&","")=="Appearance"]
App.Console.PrintMessage("BTN %d\n"%len(btn))
def lvl2():
    pump(10); rootshot("ch02_color_picker")
    w=QtWidgets.QApplication.activeModalWidget(); App.Console.PrintMessage("L2 %s\n"%(w.windowTitle() if w else None))
    if w: w.close()
def lvl1():
    pump(20); rootshot("ch02_appearance_editor")
    w=QtWidgets.QApplication.activeModalWidget(); App.Console.PrintMessage("L1 %s %s\n"%(w.windowTitle() if w else None, w.__class__.__name__ if w else ""))
    if w:
        for b in w.findChildren(QtWidgets.QAbstractButton): App.Console.PrintMessage("  b:%s\n"%b.text())
        for l in w.findChildren(QtWidgets.QLabel): App.Console.PrintMessage("  l:%s\n"%l.text())
        bs=[b for b in w.findChildren(QtWidgets.QPushButton) if b.isVisible() and b.text()=="" ]
        bs.sort(key=lambda b:b.mapToGlobal(QtCore.QPoint(0,0)).y())
        if len(bs)>1:
            QtCore.QTimer.singleShot(1500,lvl2); bs[1].click(); pump(5)
        cbs=[b for b in w.findChildren(QtWidgets.QAbstractButton) if b.__class__.__name__ not in("QPushButton",)]
        App.Console.PrintMessage("  classes:%s\n"%[b.__class__.__name__ for b in w.findChildren(QtWidgets.QWidget)][:60])
        w.close()
QtCore.QTimer.singleShot(1500,lvl1)
if btn: btn[0].click()
pump(20)
Gui.Control.closeDialog(); pump()
finish()
# ===== ch02e.py
exec(open("/workspace/work/fc/scripts/w102/base2.py").read())
def col(o,rgb): Gui.ActiveDocument.getObject(o.Name).ShapeAppearance=[App.Material(DiffuseColor=rgb)]
def box(x,y,z,L,W,H,rgb):
    b=doc.addObject("Part::Box","Cube"); b.Length=L;b.Width=W;b.Height=H; b.Placement.Base=App.Vector(x,y,z); col(b,rgb); return b
RED=(0.86,0.2,0.18); GRN=(0.2,0.7,0.3); BLU=(0.2,0.45,0.9); YEL=(0.98,0.8,0.15); ORG=(0.98,0.55,0.1); PUR=(0.6,0.3,0.8)
box(0,0,0,20,20,20,RED); box(20,0,0,20,20,20,GRN); box(40,0,0,20,20,20,BLU)
doc.recompute(); fit(); view3d("ch02_p1_base")
for x in (10,50):
    c=doc.addObject("Part::Cylinder","Cylinder"); c.Radius=8; c.Height=25; c.Placement.Base=App.Vector(x,10,20); col(c,YEL)
doc.recompute(); fit(); view3d("ch02_p2_pillars")
sel(c); grab("ch02_p2_window"); Gui.Selection.clearSelection(); pump()
box(0,0,45,60,20,10,ORG); doc.recompute(); fit(); view3d("ch02_p3_plank")
box(20,0,55,20,20,20,PUR); doc.recompute(); fit(); view3d("ch02_p4_top")
k=doc.addObject("Part::Cone","Cone"); k.Radius1=14; k.Radius2=0; k.Height=20; k.Placement.Base=App.Vector(30,10,75); col(k,RED)
doc.recompute(); fit(); sel(k); grab("ch02_p5_window"); Gui.Selection.clearSelection(); view3d("ch02_p5_roof")
v.viewTrimetric(); Gui.SendMsgToActiveView("ViewFit"); pump(); view3d("ch02_p_final")
fit(); grab("ch02_p6_window")
doc.saveAs("/tmp/w102_toyblocks.FCStd")
finish()
# ===== ch02f.py
exec(open("/workspace/work/fc/scripts/w102/base2.py").read())
c=doc.addObject("Part::Box","Cube"); c.Length=c.Width=c.Height=20
s=doc.addObject("Part::Sphere","Sphere"); s.Radius=10; s.Placement.Base=App.Vector(45,10,10)
doc.recompute(); fit(); pump(40)
sel(c); pump(20)
log=open("/tmp/w102dbg.txt","w")
t,it=tree_item("Cube"); log.write("tree %s item %s\n"%(t,it))
r=t.visualItemRect(it); p=r.center(); log.write("rect %s\n"%r)
def shoot():
    pump(30); w=QtWidgets.QApplication.activePopupWidget(); log.write("popup %s %s %s\n"%(w,w.geometry() if w else None, w.isVisible() if w else None)); log.flush()
    rootshot("ch02_tree_menu")
    if w: w.grab().save(OUT+"ch02_tree_menu_w.png")
    if w: w.close()
QtCore.QTimer.singleShot(2000, shoot)
ev=QtGui.QContextMenuEvent(QtGui.QContextMenuEvent.Mouse,p,t.viewport().mapToGlobal(p))
res=QtWidgets.QApplication.sendEvent(t.viewport(),ev); log.write("res %s\n"%res); pump(80)
log.close()
finish()
# ===== annot.py (shared with ch03)
from PIL import Image, ImageDraw, ImageFont
S="/workspace/work/fc/shots/"; O=S+"final102/"
F=lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",n)
RED=(220,30,30)
def im(n): return Image.open(S+n+".png").convert("RGB")
def circ(d,x,y,r=20,num=None,w=4):
    d.ellipse([x-r,y-r,x+r,y+r],outline=RED,width=w)
    if num is not None:
        bx,by=x+r-2,y-r-26; d.ellipse([bx,by,bx+28,by+28],fill=RED); d.text((bx+14,by+14),str(num),fill="white",font=F(18),anchor="mm")
def box(d,x0,y0,x1,y1,w=4): d.rectangle([x0,y0,x1,y1],outline=RED,width=w)
def save(img,n): img.save(O+n+".png")
def label(d,x,y,t,size=22): 
    tw=d.textlength(t,font=F(size)); d.rectangle([x-4,y-2,x+tw+4,y+size+6],fill=(255,255,220),outline=RED,width=2); d.text((x,y),t,fill=RED,font=F(size))
# ---- ch02
img=im("ch02_part_wb").crop((0,98,300,136)).resize((900,114),Image.LANCZOS)
c=Image.new("RGB",(900,200),"white"); c.paste(img,(0,0)); d=ImageDraw.Draw(c)
for k,(x,t) in enumerate([(27,"Cube"),(60,"Cylinder"),(95,"Sphere"),(128,"Cone")]):
    X=x*3; circ(d,X,57,30); d.line([X,88,X,130+k%2*30],fill=RED,width=3); d.text((X,145+k%2*30),t,fill=RED,font=F(26),anchor="mm")
save(c,"ch02_part_toolbar")
for n,x in [("ch02_cube",27),("ch02_sphere",95),("ch02_cylinder",60),("ch02_cone",128)]:
    i=im(n); d=ImageDraw.Draw(i); circ(d,x,116,19); save(i,n)
i=im("ch02_size"); d=ImageDraw.Draw(i); box(d,3,644,263,706); save(i,"ch02_size")
save(i.crop((0,480,270,720)),"ch02_size_props")
i=im("ch02_placement_prop"); d=ImageDraw.Draw(i); box(d,3,664,263,724); box(d,3,606,263,648,3); save(i.crop((0,480,270,840)),"ch02_placement_props")
save(im("ch02_moved_up"),"ch02_moved_up")
i=im("ch02_placement_dialog"); save(i.crop((1185,318,1600,848)),"ch02_placement_panel")
for n in ["ch02_rotated","ch02_transform","ch02_copy","ch02_delete_after","ch02_hidden","ch02_appearance_dlg","ch02_p2_window","ch02_p5_window","ch02_p6_window"]:
    save(im(n),n)
i=im("ch02_edit_menu"); d=ImageDraw.Draw(i)
for y in (107,155,276,325,349): box(d,54,y-11,336,y+11,3)
save(i.crop((0,0,342,488)),"ch02_edit_menu")
i=im("ch02_tree_menu"); i=i.crop((800,209,1122,900)); d=ImageDraw.Draw(i)
for y in (154,299,347,444): box(d,10,y-11,320,y+11,3)
save(i,"ch02_tree_menu")
save(im("ch02_appearance_editor").crop((640,258,940,560)),"ch02_appearance_editor")
save(im("ch02_color_picker").crop((500,152,1060,588)),"ch02_color_picker")
i=im("ch02_view_tab"); d=ImageDraw.Draw(i); box(d,3,798,263,850,3); save(i.crop((0,480,270,860)),"ch02_view_tab")
for n in ["ch02_four_shapes","ch02_coloured","ch02_transparent","ch02_p1_base","ch02_p2_pillars","ch02_p3_plank","ch02_p4_top","ch02_p5_roof","ch02_p_final"]:
    save(im(n),n)
# ---- ch03
i=im("ch03_line").crop((0,98,640,136)).resize((1280,76),Image.LANCZOS)
c=Image.new("RGB",(1280,190),"white"); c.paste(i,(0,0)); d=ImageDraw.Draw(c)
for k,(x,t) in enumerate([(27,"Close (Leave sketch)"),(142,"Point"),(176,"Polyline"),(210,"Line"),(290,"Circle"),(342,"Rectangle"),(390,"Polygon"),(590,"Dimension")]):
    X=x*2; circ(d,X,38,22,w=3); yy=70+(k%2)*55; d.line([X,60,X,yy+10],fill=RED,width=2)
    tw=d.textlength(t,font=F(20)); tx=max(4,min(1276-tw,X-tw/2)); d.text((tx,yy+12),t,fill=RED,font=F(20))
save(c,"ch03_toolbar")
i=im("ch03_sketcher_wb"); save(i,"ch03_sketcher_wb")
save(im("ch03_orientation_w"),"ch03_orientation")
i=im("ch03_empty_sketch"); d=ImageDraw.Draw(i); box(d,1340,322,1455,352); save(i,"ch03_empty_sketch")
i=im("ch03_rect_tool"); d=ImageDraw.Draw(i); circ(d,342,116,19); save(i,"ch03_rect_tool")
for n in ["ch03_points","ch03_line","ch03_circle","ch03_after_close","ch03_rect","ch03_rect_50","ch03_triangle","ch03_circle_r","ch03_hexagon","ch03_point_moved","ch03_line_deleted",
          "ch03_house1_walls","ch03_house2_roof_lines","ch03_house2_roof","ch03_house3_door","ch03_house4_door_done","ch03_house5_windows","ch03_house6_dims","ch03_house_final","ch03_house7_closed","ch03_point_selected","ch03_line_selected","ch03_house4_door_select"]:
    save(im(n),n)
save(im("ch03_polygon_menu").crop((358,98,560,312)),"ch03_polygon_menu")
save(im("ch03_edit_dim_w"),"ch03_edit_dim")
i=im("ch03_point_selected"); d=ImageDraw.Draw(i); circ(d,717,304,24); save(i,"ch03_point_selected")
i=im("ch03_line_selected"); d=ImageDraw.Draw(i); box(d,944,298,980,676); save(i,"ch03_line_selected")
i=im("ch03_house4_door_select"); d=ImageDraw.Draw(i); box(d,725,669,816,702); save(i,"ch03_house4_door_select")
i=im("ch02_appearance_dlg").crop((1180,300,1600,820)); d=ImageDraw.Draw(i); box(d,206,248,378,278); box(d,34,458,380,502,3); box(d,160,16,270,46,3); save(i,"ch02_display_panel")
