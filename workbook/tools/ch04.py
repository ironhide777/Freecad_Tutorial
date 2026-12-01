# Chapter 4 screenshot scripts (FreeCAD 1.1.4). Run each block as its own file with DISP=104 run.sh; helpers h.py + anno.py follow.
# ===== h.py =====
from common import *
import Part, Sketcher, json
LOG="/tmp/l104.txt"
def log(*a): open(LOG,"a").write(" ".join(str(x) for x in a)+"\n")
V=App.Vector
def rect(sk,x,y,w,h,cons=True):
    pts=[V(x,y,0),V(x+w,y,0),V(x+w,y+h,0),V(x,y+h,0)]
    i0=sk.GeometryCount
    for k in range(4): sk.addGeometry(Part.LineSegment(pts[k],pts[(k+1)%4]),False)
    c=[]
    for k in range(4): c.append(Sketcher.Constraint('Coincident',i0+k,2,i0+(k+1)%4,1))
    c+= [Sketcher.Constraint('Horizontal',i0),Sketcher.Constraint('Horizontal',i0+2),Sketcher.Constraint('Vertical',i0+1),Sketcher.Constraint('Vertical',i0+3)]
    if cons:
        c+=[Sketcher.Constraint('DistanceX',i0,1,i0,2,w),Sketcher.Constraint('DistanceY',i0+1,1,i0+1,2,h)]
    sk.addConstraint(c); return i0
def circle(sk,x,y,r,cons=True):
    i=sk.addGeometry(Part.Circle(V(x,y,0),V(0,0,1),r),False)
    if cons: sk.addConstraint(Sketcher.Constraint('Diameter',i,2*r))
    return i
def fit(iso=True):
    v=Gui.ActiveDocument.ActiveView
    if iso: v.viewIsometric()
    Gui.SendMsgToActiveView("ViewFit"); pump(20)
def col(o,c):
    Gui.ActiveDocument.getObject(o.Name).ShapeColor=c
def topface(o,top=True):
    fs=o.Shape.Faces; best=None
    for i,f in enumerate(fs):
        try: n=f.normalAt(0,0)
        except: continue
        if abs(n.z)>0.99:
            z=f.CenterOfMass.z
            if best is None or (z>best[1] if top else z<best[1]): best=(i,z)
    return "Face%d"%(best[0]+1)
def btn(cmdname):
    """return global geometry of toolbar button for a command"""
    a=Gui.Command.get(cmdname).getAction()
    for tb in mw.findChildren(QtWidgets.QToolButton):
        if tb.isVisible() and tb.defaultAction() in a:
            p=tb.mapTo(mw,QtCore.QPoint(0,0)); return (p.x(),p.y(),tb.width(),tb.height())
    return None
def savepos(d,fn):
    json.dump(d,open("/workspace/work/fc/s104/"+fn+".json","w"))
def skcam(cx,cy,h,z=200):
    """top-down ortho camera on sketch region, shifted so it sits left of task panel"""
    s="#Inventor V2.1 ascii\nOrthographicCamera {\n viewportMapping ADJUST_CAMERA\n position %f %f %f\n orientation 0 0 1 0\n nearDistance 1\n farDistance 1000\n aspectRatio 1\n focalDistance 100\n height %f\n}\n"%(cx+0.29*h,cy,z,h)
    Gui.ActiveDocument.ActiveView.setCamera(s); pump(20)
def done():
    for d in list(App.listDocuments()): App.closeDocument(d)
    pump(10); finish()
def skcamXZ(cx,cz,h):
    s="#Inventor V2.1 ascii\nOrthographicCamera {\n viewportMapping ADJUST_CAMERA\n position %f -200 %f\n orientation 1 0 0 1.5707963\n nearDistance 1\n farDistance 1000\n aspectRatio 1\n focalDistance 200\n height %f\n}\n"%(cx+0.29*h,cz,h)
    Gui.ActiveDocument.ActiveView.setCamera(s); pump(20)
# ===== c4a.py =====
import sys; sys.path.insert(0,"/workspace/work/fc/s104")
from h import *
setup()
doc=App.newDocument("Pad")
Gui.activateWorkbench("PartDesignWorkbench"); pump(30)
pos={}
for c in ["PartDesign_Body","PartDesign_NewSketch","PartDesign_Pad","PartDesign_Pocket","Sketcher_LeaveSketch","Sketcher_CompCreateRectangles","Sketcher_CreateRectangle","Sketcher_CreateCircle","Sketcher_CompCreateCircle"]:
    try: pos[c]=btn(c)
    except Exception as e: pos[c]=str(e)
grab("ch04_pd_start")
Gui.runCommand("PartDesign_Body"); pump(30)
body=doc.getObject("Body")
grab("ch04_body")
Gui.runCommand("PartDesign_NewSketch"); pump(40)
grab("ch04_sketch_plane")
Gui.Control.closeDialog(); pump(20)
log("objs",[o.Name for o in doc.Objects])
for o in list(doc.Objects):
    if o.TypeId=="Sketcher::SketchObject": doc.removeObject(o.Name)
sk=body.newObject("Sketcher::SketchObject","Sketch")
sk.AttachmentSupport=(doc.getObject("XY_Plane"),[""]); sk.MapMode="FlatFace"
rect(sk,0,0,40,30)
sk.addConstraint(Sketcher.Constraint('Coincident',0,1,-1,1))
doc.recompute()
Gui.ActiveDocument.setEdit(sk.Name); pump(40)
for c in ["Sketcher_LeaveSketch","Sketcher_CompCreateRectangles","Sketcher_CreateRectangle","Sketcher_CompCreateCircle","Sketcher_CreateCircle","Sketcher_ConstrainDistanceX","Sketcher_CompDimensionTools","Sketcher_Dimension"]:
    try: pos[c+"_edit"]=btn(c)
    except Exception as e: pos[c+"_edit"]=str(e)
Gui.SendMsgToActiveView("ViewFit"); pump(20)
grab("ch04_sketch_rect")
Gui.ActiveDocument.resetEdit(); pump(20)
pad=body.newObject("PartDesign::Pad","Pad"); pad.Profile=sk; pad.Length=10
doc.recompute(); sk.Visibility=False
fit()
Gui.ActiveDocument.setEdit(pad.Name); pump(40)
grab("ch04_pad_dialog")
Gui.ActiveDocument.resetEdit(); pump(20)
col(pad,(0.95,0.6,0.2)); sk.Visibility=False; fit()
view3d("ch04_pad_result")
Gui.Selection.addSelection(doc.Name,body.Name,"Pad."); pump(20)
grab("ch04_pad_select")
pad.Length=20; doc.recompute(); fit(); Gui.Selection.clearSelection(); view3d("ch04_pad_taller")
pad.Length=10; doc.recompute(); fit()
savepos(pos,"pos4a")
doc.saveAs("/workspace/work/fc/s104/pad.FCStd")
finish()
# ===== c4b.py =====
import sys; sys.path.insert(0,"/workspace/work/fc/s104")
from h import *
setup()
doc=App.openDocument("/workspace/work/fc/s104/pad.FCStd")
Gui.activateWorkbench("PartDesignWorkbench"); pump(30)
body=doc.getObject("Body"); pad=doc.getObject("Pad"); sk=doc.getObject("Sketch")
v=Gui.ActiveDocument.ActiveView
Gui.ActiveDocument.setEdit(sk.Name); pump(40)
Gui.SendMsgToActiveView("ViewFit"); pump(20); v.zoomOut(); pump(20)
grab("ch04_sketch_rect")
Gui.ActiveDocument.resetEdit(); pump(20); fit()
# pocket
f=topface(pad)
Gui.Selection.addSelection(doc.Name,body.Name,"Pad."+f); pump(20)
view3d("ch04_pocket_face"); grab("ch04_pocket_face_full")
Gui.Selection.clearSelection()
sk2=body.newObject("Sketcher::SketchObject","Sketch001")
sk2.AttachmentSupport=(pad,[f]); sk2.MapMode="FlatFace"
c=circle(sk2,20,15,8)
sk2.addConstraint(Sketcher.Constraint('DistanceX',-1,1,c,3,20))
sk2.addConstraint(Sketcher.Constraint('DistanceY',-1,1,c,3,15))
doc.recompute()
Gui.ActiveDocument.setEdit(sk2.Name); pump(40)
Gui.SendMsgToActiveView("ViewFit"); pump(20); v.zoomOut(); pump(20)
grab("ch04_pocket_sketch")
Gui.ActiveDocument.resetEdit(); pump(20)
pk=body.newObject("PartDesign::Pocket","Pocket"); pk.Profile=sk2; pk.Length=5
doc.recompute(); sk2.Visibility=False
col(pk,(0.95,0.6,0.2)); fit()
Gui.ActiveDocument.setEdit(pk.Name); pump(40)
grab("ch04_pocket_dialog")
Gui.ActiveDocument.resetEdit(); pump(20); fit()
view3d("ch04_pocket_result")
pk.Type=1; doc.recompute(); fit(); view3d("ch04_pocket_through")
log("pocket types",pk.getEnumerationsOfProperty("Type"))
pk.Type=0; pk.Length=5; doc.recompute()
doc.save()
finish()
# ===== c4c.py =====
import sys; sys.path.insert(0,"/workspace/work/fc/s104")
from h import *
setup()
v=None
def editfit(skname):
    d=App.ActiveDocument
    Gui.ActiveDocument.setEdit(skname); pump(40)
    Gui.Selection.clearSelection()
    Gui.Selection.addSelection(d.Name,skname,"Edge1"); pump(10)
    Gui.SendMsgToActiveView("ViewSelection"); pump(20)
    Gui.Selection.clearSelection(); pump(10)
doc=App.openDocument("/workspace/work/fc/s104/pad.FCStd")
Gui.activateWorkbench("PartDesignWorkbench"); pump(30)
v=Gui.ActiveDocument.ActiveView
Gui.ActiveDocument.setEdit("Sketch"); pump(40); skcam(20,15,60); grab("ch04_sketch_rect")
Gui.ActiveDocument.resetEdit(); pump(20)
Gui.ActiveDocument.setEdit("Sketch001"); pump(40); skcam(20,15,60); grab("ch04_pocket_sketch")
Gui.ActiveDocument.resetEdit(); pump(20)
App.closeDocument(doc.Name)
# booleans
doc=App.newDocument("Combine")
Gui.activateWorkbench("PartWorkbench"); pump(30)
for c in ["Part_Fuse","Part_Cut","Part_Common","Part_CompJoinFeatures","Part_Boolean"]:
    try:
        a=Gui.Command.get(c).getAction(); log(c,[x.text() for x in a], btn(c))
    except Exception as e: log(c,e)
def make(suffix=""):
    b=doc.addObject("Part::Box","Box"+suffix); b.Length=30;b.Width=30;b.Height=20
    c=doc.addObject("Part::Cylinder","Cylinder"+suffix); c.Radius=12; c.Height=30; c.Placement.Base=V(30,15,-5)
    doc.recompute(); col(b,(0.3,0.55,0.9)); col(c,(0.95,0.75,0.2)); return b,c
b,c=make(); fit()
grab("ch04_bool_start"); view3d("ch04_bool_start3d")
Gui.Selection.addSelection(doc.Name,b.Name); Gui.Selection.addSelection(doc.Name,c.Name); pump(20)
grab("ch04_bool_select")
# menu
mb=mw.menuBar()
pm=[a for a in mb.actions() if a.text().replace("&","")=="Part"]
if pm:
    m=pm[0].menu(); m.popup(mb.mapToGlobal(mb.actionGeometry(pm[0]).bottomLeft())); pump(30)
    log("part menu",[a.text() for a in m.actions()])
    sub=[a for a in m.actions() if "Boolean" in a.text()]
    if sub:
        r=m.actionGeometry(sub[0]); m.setActiveAction(sub[0]); pump(10)
        sm=sub[0].menu(); sm.popup(m.mapToGlobal(r.topRight())); pump(30)
        log("bool menu",[a.text() for a in sm.actions()])
    rootshot("ch04_bool_menu")
    try: sm.hide()
    except: pass
    m.hide(); pump(10)
Gui.Selection.clearSelection()
f=doc.addObject("Part::MultiFuse","Fusion"); f.Shapes=[b,c]; doc.recompute(); b.Visibility=c.Visibility=False
col(f,(0.3,0.75,0.45)); fit(); view3d("ch04_union"); grab("ch04_union_full")
f.Visibility=False
b2,c2=make("001")
ct=doc.addObject("Part::Cut","Cut"); ct.Base=b2; ct.Tool=c2; doc.recompute(); b2.Visibility=c2.Visibility=False
col(ct,(0.3,0.55,0.9)); fit(); view3d("ch04_cut")
ct.Visibility=False
b3,c3=make("002")
cm=doc.addObject("Part::MultiCommon","Common"); cm.Shapes=[b3,c3]; doc.recompute(); b3.Visibility=c3.Visibility=False
col(cm,(0.95,0.75,0.2)); fit(); view3d("ch04_common")
ct.Visibility=True; cm.Visibility=False; fit(); grab("ch04_cut_full")
# cut other way
ct.Visibility=False
b4,c4=make("003")
ct2=doc.addObject("Part::Cut","Cut001"); ct2.Base=c4; ct2.Tool=b4; doc.recompute(); b4.Visibility=c4.Visibility=False
col(ct2,(0.95,0.75,0.2)); fit(); view3d("ch04_cut_reverse")
doc.saveAs("/workspace/work/fc/s104/combine.FCStd")
finish()
# ===== c4d.py =====
import sys; sys.path.insert(0,"/workspace/work/fc/s104")
from h import *
setup()
def editfit(skname,zo=1,sec=False):
    d=App.ActiveDocument
    Gui.ActiveDocument.setEdit(skname); pump(40)
    if sec: Gui.runCommand("Sketcher_ViewSection"); pump(20); log("vs2",Gui.Command.get("Sketcher_ViewSection").getShortcut(),[a.text() for a in Gui.Command.get("Sketcher_ViewSection").getAction()])
    Gui.SendMsgToActiveView("ViewFit"); pump(20)
    Gui.Selection.addSelection(d.Name,skname,"Edge1"); pump(10)
    Gui.SendMsgToActiveView("ViewSelection"); pump(20)
    Gui.Selection.clearSelection();
    for i in range(zo): Gui.ActiveDocument.ActiveView.zoomOut()
    pump(10)
doc=App.newDocument("ToyBrick")
Gui.activateWorkbench("PartDesignWorkbench"); pump(30)
body=doc.addObject("PartDesign::Body","Body"); Gui.ActiveDocument.ActiveView.setActiveObject("pdbody",body)
XY=[o for o in body.Origin.OriginFeatures if o.Role=="XY_Plane"][0]
sk=body.newObject("Sketcher::SketchObject","Sketch")
sk.AttachmentSupport=(XY,[""]); sk.MapMode="FlatFace"
rect(sk,0,0,31.8,15.8); sk.addConstraint(Sketcher.Constraint('Coincident',0,1,-1,1)); doc.recompute()
log("vs",Gui.Command.get("Sketcher_ViewSection").getShortcut(),[a.text() for a in Gui.Command.get("Sketcher_ViewSection").getAction()])
Gui.ActiveDocument.setEdit(sk.Name); pump(40); skcam(15.9,7.9,40); grab("ch05_x") if False else grab("ch04_brick_sketch1")
Gui.ActiveDocument.resetEdit(); pump(10)
pad=body.newObject("PartDesign::Pad","Pad"); pad.Profile=sk; pad.Length=9.6; doc.recompute()
fit(); Gui.ActiveDocument.setEdit(pad.Name); pump(40); grab("ch04_brick_pad_dialog"); Gui.ActiveDocument.resetEdit(); pump(10)
col(pad,(0.85,0.15,0.12)); fit(); view3d("ch04_brick_block")
# hollow
sk2=body.newObject("Sketcher::SketchObject","Sketch001")
sk2.AttachmentSupport=(XY,[""]); sk2.MapMode="FlatFace"
rect(sk2,1.2,1.2,29.4,13.4)
sk2.addConstraint(Sketcher.Constraint('DistanceX',-1,1,0,1,1.2)); sk2.addConstraint(Sketcher.Constraint('DistanceY',-1,1,0,1,1.2)); doc.recompute()
Gui.ActiveDocument.setEdit(sk2.Name); pump(40); Gui.runCommand("Sketcher_ViewSection"); skcam(15.9,7.9,40); grab("ch04_brick_sketch2"); Gui.ActiveDocument.resetEdit(); pump(10)
pk=body.newObject("PartDesign::Pocket","Pocket"); pk.Profile=sk2; pk.Length=8.4; pk.Reversed=True; doc.recompute()
log("pocket valid",pk.Shape.isValid(), pk.Shape.Volume, pad.Shape.Volume)
fit(); Gui.ActiveDocument.setEdit(pk.Name); pump(40); grab("ch04_brick_pocket_dialog"); Gui.ActiveDocument.resetEdit(); pump(10)
col(pk,(0.85,0.15,0.12)); v=Gui.ActiveDocument.ActiveView
v.viewIsometric(); v.viewRotateLeft() if False else None
def under():
    v.viewIsometric(); pump(5)
    q=v.getCameraOrientation()
    v.setCameraOrientation(App.Rotation(App.Vector(1,0,0),180).multiply(q).Q); pump(10)
under()
r=App.Rotation(App.Vector(1,0,0),-125).multiply(App.Rotation(App.Vector(0,0,1),35))
v.setCameraOrientation(App.Rotation(App.Vector(1,0,0),180).multiply(App.Rotation(App.Vector(0,0,1),0)).Q) if False else None
Gui.SendMsgToActiveView("ViewFit"); pump(10); view3d("ch04_brick_bottom_flat")
# stud
f=topface(pk)
Gui.Selection.addSelection(doc.Name,body.Name,"Pocket."+f); pump(10); fit(); view3d("ch04_brick_topface"); Gui.Selection.clearSelection()
sk3=body.newObject("Sketcher::SketchObject","Sketch002")
sk3.AttachmentSupport=(pk,[f]); sk3.MapMode="FlatFace"
c=circle(sk3,3.9,3.9,2.4)
sk3.addConstraint(Sketcher.Constraint('DistanceX',-1,1,c,3,3.9)); sk3.addConstraint(Sketcher.Constraint('DistanceY',-1,1,c,3,3.9)); doc.recompute()
log("sk3 placement",sk3.Placement)
Gui.ActiveDocument.setEdit(sk3.Name); pump(40); skcam(15.9,7.9,40); grab("ch04_brick_sketch3"); Gui.ActiveDocument.resetEdit(); pump(10)
st=body.newObject("PartDesign::Pad","Pad001"); st.Profile=sk3; st.Length=1.7; doc.recompute()
log("stud bb",st.Shape.BoundBox)
col(st,(0.85,0.15,0.12)); fit(); view3d("ch04_brick_onestud")
lp=body.newObject("PartDesign::LinearPattern","LinearPattern"); lp.Originals=[st]
lp.Direction=(sk3,["H_Axis"]); lp.Mode="Spacing"; lp.Offset=8; lp.Occurrences=4
lp.Direction2=(sk3,["V_Axis"]); lp.Mode2="Spacing"; lp.Offset2=8; lp.Occurrences2=2
doc.recompute(); log("lp",lp.Shape.isValid(),lp.Shape.BoundBox, len(lp.Shape.Faces))
fit(); Gui.ActiveDocument.setEdit(lp.Name); pump(50); grab("ch04_brick_pattern_dialog"); Gui.ActiveDocument.resetEdit(); pump(10)
col(lp,(0.85,0.15,0.12)); fit(); view3d("ch04_brick_done")
under(); Gui.SendMsgToActiveView("ViewFit"); pump(10); view3d("ch04_brick_under")
v.viewIsometric(); fit(); grab("ch04_brick_full")
doc.saveAs("/workspace/work/fc/s104/brick.FCStd")
finish()
# ===== c4fix.py =====
import sys; sys.path.insert(0,"/workspace/work/fc/s104")
from h import *
setup()
doc=App.newDocument("Pad"); Gui.activateWorkbench("PartDesignWorkbench"); pump(30)
body=doc.addObject("PartDesign::Body","Body"); Gui.ActiveDocument.ActiveView.setActiveObject("pdbody",body)
XY=[o for o in body.Origin.OriginFeatures if o.Role=="XY_Plane"][0]
sk=body.newObject("Sketcher::SketchObject","Sketch"); sk.AttachmentSupport=(XY,[""]); sk.MapMode="FlatFace"
rect(sk,0,0,40,30); sk.addConstraint(Sketcher.Constraint('Coincident',0,1,-1,1)); doc.recompute()
Gui.ActiveDocument.setEdit(sk.Name); pump(40); skcam(20,15,60); grab("ch04_sketch_rect"); Gui.ActiveDocument.resetEdit(); pump(10)
App.closeDocument(doc.Name); pump(10)
doc=App.openDocument("/workspace/work/fc/s104/combine.FCStd"); Gui.activateWorkbench("PartWorkbench"); pump(30)
for o in doc.Objects: o.Visibility = o.Name in ("Box","Cylinder")
fit()
Gui.Selection.addSelection(doc.Name,"Box"); Gui.Selection.addSelection(doc.Name,"Cylinder"); pump(20)
mb=mw.menuBar()
pm=[a for a in mb.actions() if a.text().replace("&","")=="Part"][0]
m=pm.menu()
def step1():
    m.popup(mb.mapToGlobal(mb.actionGeometry(pm).bottomLeft()))
def step2():
    sub=[a for a in m.actions() if "Boolean" in a.text()][0]
    m.setActiveAction(sub)
    sub.menu().popup(m.mapToGlobal(m.actionGeometry(sub).topRight()))
QtCore.QTimer.singleShot(100,step1); pump(30)
QtCore.QTimer.singleShot(100,step2); pump(40)
rootshot("ch04_bool_menu")
m.hide(); pump(10)
done()
# ===== anno.py =====
from PIL import Image, ImageDraw, ImageFont
import sys, json
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",20)
S="/workspace/work/fc/shots/"; O="/workspace/work/fc/s104/final/"
def anno(src,dst,marks=(),rects=(),crop=None):
    im=Image.open(S+src+".png").convert("RGB"); d=ImageDraw.Draw(im)
    for (x0,y0,x1,y1,lab) in rects:
        d.rectangle([x0,y0,x1,y1],outline=(220,0,0),width=4)
        if lab: badge(d,x0-4,y0-4,lab)
    for (x,y,lab) in marks:
        r=22; d.ellipse([x-r,y-r,x+r,y+r],outline=(220,0,0),width=4)
        if lab: badge(d,x+r+2,y-r-2,lab)
    if crop: im=im.crop(crop)
    im.save(O+dst+".png")
def badge(d,x,y,lab):
    r=14; d.ellipse([x-r,y-r,x+r,y+r],fill=(220,0,0))
    w=d.textlength(lab,font=F); d.text((x-w/2,y-12),lab,fill="white",font=F)
# ===== mk.py =====
import sys; sys.path.insert(0,"/workspace/work/fc/s104")
from anno import *
A=anno
A("ch04_pd_start","ch04_pd_start",marks=[(283,77,"1")],rects=[(1200,350,1300,375,"")])
A("ch04_body","ch04_new_sketch",marks=[(317,77,"1")])
A("ch04_sketch_plane","ch04_sketch_plane",rects=[(1205,395,1365,416,"1"),(1288,320,1395,347,"2")])
A("ch04_sketch_rect","ch04_sketch_rect",marks=[(338,116,"1"),(1397,333,"2")])
A("ch04_pad_dialog","ch04_pad_dialog",rects=[(1390,467,1576,496,"1"),(1288,320,1395,347,"2")])
A("ch04_pocket_face_full","ch04_pocket_face",marks=[(317,77,"1")])
A("ch04_pocket_sketch","ch04_pocket_sketch",marks=[(290,116,"1"),(1397,333,"2")])
A("ch04_pocket_dialog","ch04_pocket_dialog",marks=[(256,116,"1")],rects=[(1390,467,1576,496,"2"),(1288,320,1395,347,"3")])
A("ch04_bool_select","ch04_bool_select",marks=[(1031,116,"1"),(997,116,"2"),(1065,116,"3")])
A("ch04_bool_menu","ch04_bool_menu",rects=[(255,233,445,253,"1"),(445,236,605,330,"2")],crop=(0,0,900,880))
A("ch04_cut_full","ch04_cut_full",rects=[(42,187,116,209,"")])
A("ch04_brick_sketch1","ch04_brick_sketch1",marks=[(338,116,"1"),(1397,333,"2")])
A("ch04_brick_pad_dialog","ch04_brick_pad_dialog",rects=[(1390,467,1576,496,"1"),(1288,320,1395,347,"2")])
A("ch04_brick_sketch2","ch04_brick_sketch2",marks=[(338,116,"1"),(1397,333,"2")])
A("ch04_brick_pocket_dialog","ch04_brick_pocket_dialog",rects=[(1390,467,1576,496,"1"),(1200,536,1300,562,"2"),(1288,320,1395,347,"3")])
A("ch04_brick_sketch3","ch04_brick_sketch3",marks=[(290,116,"1"),(1397,333,"2")])
A("ch04_brick_pattern_dialog","ch04_brick_pattern_dialog",marks=[(749,116,"1")],rects=[(1290,626,1562,690,"2"),(1203,700,1305,725,"3"),(1290,800,1562,858,"4"),(1286,318,1393,347,"5")])
P=dict(rects=[(1250,384,1385,470,"1"),(1215,600,1575,728,"2"),(1228,803,1337,830,"3")])
A("ch05_car_placement","ch05_car_placement",**P)
A("ch05_rocket_placement","ch05_rocket_placement",**P)
A("ch05_car_body_full","ch05_car_body_full",marks=[(27,116,"1")])
A("ch05_rocket_body_full","ch05_rocket_body_full",marks=[(61,116,"1")])
A("ch05_rocket_nose_full","ch05_rocket_nose_full",marks=[(129,116,"1")])
A("ch05_cup_handle_full","ch05_cup_handle_full",marks=[(163,116,"1")])
A("ch05_cup_union_select","ch05_cup_union_select",marks=[(1031,116,"1")])
A("ch05_cup_cut_select","ch05_cup_cut_select",marks=[(997,116,"1")])
A("ch05_cup_rev_dialog","ch05_cup_rev_dialog",marks=[(61,116,"1")],rects=[(1395,457,1585,484,"2"),(1284,318,1393,345,"3")])
A("ch05_robot_body_full","ch05_robot_body_full",marks=[(27,116,"1")])
A("ch05_robot_arm_full","ch05_robot_arm_full",marks=[(61,116,"1")])
