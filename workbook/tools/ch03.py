# Screenshot scripts for ch03. Several separate scripts joined in one file; each '# =====' part was run on its own with:
#   DISP=102 /workspace/work/fc/scripts/run.sh <part>.py   (base*.py are exec'd by the others). annot.py crops/annotates into shots/final102/.
# ===== base3.py
exec(open("/workspace/work/fc/scripts/w102/base2.py").read().replace('Gui.activateWorkbench("PartWorkbench")','Gui.activateWorkbench("SketcherWorkbench")'))
import Part, Sketcher
V=App.Vector
def new_sketch(shot=None):
    def acc():
        pump(20)
        if shot: rootshot(shot)
        w=QtWidgets.QApplication.activeModalWidget()
        if w:
            if shot: w.grab().save(OUT+shot+"_w.png")
            w.accept()
    QtCore.QTimer.singleShot(1500,acc)
    Gui.runCommand("Sketcher_NewSketch"); pump(40)
    return Gui.ActiveDocument.getInEdit().Object
def L(sk,a,b): return sk.addGeometry(Part.LineSegment(V(*a,0),V(*b,0)),False)
def rect(sk,x,y,w,h):
    i=[L(sk,(x,y),(x+w,y)),L(sk,(x+w,y),(x+w,y+h)),L(sk,(x+w,y+h),(x,y+h)),L(sk,(x,y+h),(x,y))]
    C=Sketcher.Constraint
    for k in range(4): sk.addConstraint(C('Coincident',i[k],2,i[(k+1)%4],1))
    sk.addConstraint(C('Horizontal',i[0])); sk.addConstraint(C('Horizontal',i[2]))
    sk.addConstraint(C('Vertical',i[1])); sk.addConstraint(C('Vertical',i[3]))
    return i
def show():
    App.ActiveDocument.recompute(); pump(); Gui.SendMsgToActiveView("ViewFit"); pump(20)
import re
def shift(frac=0.22, zoom=1.0):
    s=v.getCamera()
    m=re.search(r"position ([-\d.e]+) ([-\d.e]+) ([-\d.e]+)",s); h=re.search(r"height ([-\d.e]+)",s)
    if not m: return
    x,y,z=map(float,m.groups()); H=float(h.group(1)) if h else 100
    s=s.replace(m.group(0),"position %f %f %f"%(x+frac*H*1.6,y,z))
    if h: s=s.replace(h.group(0),"height %f"%(H*zoom))
    v.setCamera(s); pump(10)
def showk(frac=0.22,zoom=1.15):
    show(); shift(frac,zoom)
C=Sketcher.Constraint
# ===== ch03a.py
exec(open("/workspace/work/fc/scripts/w102/base3.py").read())
grab("ch03_sketcher_wb")
sk=new_sketch("ch03_orientation")
vp=sk.ViewObject
try: vp.ShowGrid=True
except Exception as e: App.Console.PrintError(str(e))
pump(); grab("ch03_empty_sketch")
# rectangle tool active
Gui.runCommand("Sketcher_CreateRectangle"); pump(30); grab("ch03_rect_tool")
Gui.runCommand("Sketcher_StopOperation"); pump()
# points and line
p=[sk.addGeometry(Part.Point(V(x,y,0))) for x,y in [(10,10),(30,10),(20,25)]]
showk(0.2,1.8); grab("ch03_points")
sk.delGeometries(p)
l=L(sk,(0,0),(40,20)); showk(0.2,1.3); grab("ch03_line")
c=sk.addGeometry(Part.Circle(V(60,10,0),V(0,0,1),10)); showk(0.2,1.2); grab("ch03_circle")
Gui.ActiveDocument.resetEdit(); pump(); App.ActiveDocument.recompute()
v.viewIsometric(); Gui.SendMsgToActiveView("ViewFit"); pump(); grab("ch03_after_close")
App.ActiveDocument.saveAs("/tmp/w102_s1.FCStd")
finish()
# ===== ch03b1.py
exec(open("/workspace/work/fc/scripts/w102/base3.py").read())
sk=new_sketch(); doc=App.ActiveDocument
sk.ViewObject.ShowGrid=True
# rectangle
i=rect(sk,0,0,40,30); sk.addConstraint(C('Coincident',i[0],1,-1,1))
sk.addConstraint(C('DistanceX',i[0],1,i[0],2,40)); sk.addConstraint(C('DistanceY',i[1],1,i[1],2,30))
showk(); grab("ch03_rect")
# open constraint edit dialog from list
lw=[w for w in mw.findChildren(QtWidgets.QListWidget) if w.isVisible() and w.count()>=10]
App.Console.PrintMessage("LW %s\n"%[w.count() for w in lw])
if lw:
    w=lw[0]; it=None
    for k in range(w.count()):
        if "40" in w.item(k).text(): it=w.item(k)
    if it:
        w.setCurrentItem(it)
        def cap():
            pump(10); rootshot("ch03_edit_dim")
            d=QtWidgets.QApplication.activeModalWidget()
            if d: d.grab().save(OUT+"ch03_edit_dim_w.png"); d.reject()
        QtCore.QTimer.singleShot(1500,cap); w.itemActivated.emit(it); pump(10)

finish()
# ===== ch03b2.py
exec(open("/workspace/work/fc/scripts/w102/base3.py").read())
sk=new_sketch(); doc=App.ActiveDocument
sk.ViewObject.ShowGrid=True
i=rect(sk,0,0,50,30); sk.addConstraint(C('Coincident',i[0],1,-1,1))
sk.addConstraint(C('DistanceX',i[0],1,i[0],2,50)); sk.addConstraint(C('DistanceY',i[1],1,i[1],2,30))
showk(); grab("ch03_rect_50")
# polygon dropdown
for tb in mw.findChildren(QtWidgets.QToolButton):
    a=tb.defaultAction()
    if tb.isVisible() and a and tb.menu() and ("olygon" in a.toolTip() or "riangle" in a.toolTip() or "exagon" in a.toolTip()):
        def capm():
            pump(10); rootshot("ch03_polygon_menu"); m=QtWidgets.QApplication.activePopupWidget(); 
            if m: m.close()
        QtCore.QTimer.singleShot(1200,capm); tb.showMenu(); pump(5); break
sk.deleteAllGeometry(); pump()
# triangle
a=L(sk,(0,0),(40,0)); b=L(sk,(40,0),(20,30)); c=L(sk,(20,30),(0,0))
sk.addConstraint(C('Coincident',a,2,b,1)); sk.addConstraint(C('Coincident',b,2,c,1)); sk.addConstraint(C('Coincident',c,2,a,1))
sk.addConstraint(C('Coincident',a,1,-1,1)); sk.addConstraint(C('Horizontal',a))
sk.addConstraint(C('DistanceX',a,1,a,2,40)); sk.addConstraint(C('DistanceY',a,1,b,2,30))
showk(); grab("ch03_triangle")
sk.deleteAllGeometry()
ci=sk.addGeometry(Part.Circle(V(0,0,0),V(0,0,1),15)); sk.addConstraint(C('Coincident',ci,3,-1,1)); sk.addConstraint(C('Radius',ci,15))
showk(); grab("ch03_circle_r")
sk.deleteAllGeometry()
try:
    import ProfileLib.RegularPolygon as RP
    RP.makeRegularPolygon(sk,6,V(0,0,0),V(20,0,0),False)
except Exception as e:
    App.Console.PrintError("RP "+str(e)+"\n")
showk(); grab("ch03_hexagon")
doc.saveAs("/tmp/w102_s2.FCStd")
finish()
# ===== ch03c.py
exec(open("/workspace/work/fc/scripts/w102/base3.py").read())
sk=new_sketch(); doc=App.ActiveDocument
sk.ViewObject.ShowGrid=True
a=L(sk,(0,0),(40,0)); b=L(sk,(40,0),(20,30)); c=L(sk,(20,30),(0,0))
sk.addConstraint(C('Coincident',a,2,b,1)); sk.addConstraint(C('Coincident',b,2,c,1)); sk.addConstraint(C('Coincident',c,2,a,1))
showk()
Gui.Selection.addSelection(doc.Name,sk.Name,"Vertex4"); pump(); grab("ch03_point_selected")
Gui.Selection.clearSelection()
sk.moveGeometry(b,2,V(8,36,0)); doc.recompute(); pump(); grab("ch03_point_moved")
sk.deleteAllGeometry()
i=rect(sk,0,0,40,30); sk.addConstraint(C('Coincident',i[0],1,-1,1))
showk()
Gui.Selection.addSelection(doc.Name,sk.Name,"Edge2"); pump(); grab("ch03_line_selected")
Gui.Selection.clearSelection(); pump()
sk.delGeometry(i[1]); doc.recompute(); pump(); grab("ch03_line_deleted")
finish()
# ===== ch03d.py
exec(open("/workspace/work/fc/scripts/w102/base3.py").read())
sk=new_sketch(); doc=App.ActiveDocument
sk.ViewObject.ShowGrid=True
def sv(n,frac=0.2,zoom=0.95): showk(frac,zoom); grab(n)
w=rect(sk,0,0,100,60); sk.addConstraint(C('Coincident',w[0],1,-1,1))
sk.addConstraint(C('DistanceX',w[0],1,w[0],2,100)); sk.addConstraint(C('DistanceY',w[1],1,w[1],2,60))
sv("ch03_house1_walls")
r1=L(sk,(0,60),(50,100)); r2=L(sk,(50,100),(100,60))
sk.addConstraint(C('Coincident',r1,1,w[2],2)); sk.addConstraint(C('Coincident',r1,2,r2,1)); sk.addConstraint(C('Coincident',r2,2,w[2],1))
sv("ch03_house2_roof_lines")
sk.addConstraint(C('Equal',r1,r2)); sk.addConstraint(C('DistanceY',r1,1,r1,2,40))
sv("ch03_house2_roof")
d=rect(sk,40,0,20,35)
sv("ch03_house3_door")
Gui.Selection.addSelection(doc.Name,sk.Name,"Edge%d"%(d[0]+1)); pump(); grab("ch03_house4_door_select"); Gui.Selection.clearSelection()
# delete door bottom: remove constraints referencing then geometry
sk.delGeometry(d[0]); doc.recompute()
g=sk.GeometryCount
# after deletion door lines are indices g-3..g-1 : right, top, left
dr,dt,dl=g-3,g-2,g-1
sk.addConstraint(C('PointOnObject',dr,1,w[0])); sk.addConstraint(C('PointOnObject',dl,2,w[0]))
sk.addConstraint(C('DistanceX',dt,2,dt,1,20)); sk.addConstraint(C('DistanceY',dr,1,dr,2,35))
sk.addConstraint(C('DistanceX',-1,1,dl,2,40))
sv("ch03_house4_door_done")
win1=rect(sk,12,30,16,16); win2=rect(sk,72,30,16,16)
sv("ch03_house5_windows")
for wn in (win1,win2):
    sk.addConstraint(C('DistanceX',wn[0],1,wn[0],2,16)); sk.addConstraint(C('DistanceY',wn[1],1,wn[1],2,16))
sv("ch03_house6_dims")
Gui.ActiveDocument.resetEdit(); pump(); doc.recompute()
vo=sk.ViewObject; vo.LineWidth=4; vo.LineColor=(0.15,0.3,0.7); vo.PointSize=1
v.viewTop(); Gui.SendMsgToActiveView("ViewFit"); pump(); view3d("ch03_house_final")
v.viewIsometric(); Gui.SendMsgToActiveView("ViewFit"); pump(); grab("ch03_house7_closed")
doc.saveAs("/tmp/w102_house.FCStd")
finish()
