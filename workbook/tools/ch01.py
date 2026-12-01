from common import *
import subprocess
from PySide import QtWidgets
def rootshot(name):
    pump(); subprocess.run(["import","-window","root",OUT+name+".png"])
mw.showMaximized(); pump(60)
rootshot("ch01_welcome")
for b in mw.findChildren(QtWidgets.QPushButton):
    if b.isVisible() and b.text().replace("&","")=="Done": b.click()
pump(40); rootshot("ch01_start_page")
doc=App.newDocument("Shapes"); pump(20); rootshot("ch01_empty_doc")
Gui.activateWorkbench("PartWorkbench"); pump(30)
b=doc.addObject("Part::Box","Cube"); b.Length=b.Width=b.Height=20
c=doc.addObject("Part::Cylinder","Cylinder"); c.Radius=8; c.Height=25; c.Placement.Base=App.Vector(45,10,0)
s=doc.addObject("Part::Sphere","Sphere"); s.Radius=10; s.Placement.Base=App.Vector(10,55,10)
doc.recompute()
for n,col in [("Cube",(0.85,0.35,0.25)),("Cylinder",(0.25,0.55,0.85)),("Sphere",(0.35,0.75,0.35))]:
    Gui.ActiveDocument.getObject(n).ShapeColor=col
v=Gui.ActiveDocument.ActiveView
v.viewIsometric(); Gui.SendMsgToActiveView("ViewFit"); pump(30)
rootshot("ch01_screen_full")
Gui.Selection.addSelection(doc.Name,"Cube"); pump(20); rootshot("ch01_selected")
Gui.Selection.clearSelection(); pump(10)
combos=[w for w in mw.findChildren(QtWidgets.QComboBox) if w.isVisible() and w.count()>10]
if combos:
    cb=combos[0]; cb.showPopup(); pump(40)
    cb.view().window().grab().save(OUT+"ch01_workbench_list.png"); cb.hidePopup(); pump(10)
for nm,fn in [("iso",v.viewIsometric),("front",v.viewFront),("top",v.viewTop),("right",v.viewRight),("trimetric",v.viewTrimetric)]:
    fn(); Gui.SendMsgToActiveView("ViewFit"); pump(20); view3d("ch01_view_"+nm)
v.viewIsometric(); Gui.SendMsgToActiveView("ViewFit"); pump(10)
v.zoomIn(); v.zoomIn(); v.zoomIn(); pump(10); view3d("ch01_zoom_in")
Gui.SendMsgToActiveView("ViewFit"); v.zoomOut(); v.zoomOut(); pump(10); view3d("ch01_zoom_out")
Gui.SendMsgToActiveView("ViewFit")
# pan: shift camera
cam=v.getCameraNode(); p=cam.position.getValue(); 
from pivy import coin
cam.position.setValue(coin.SbVec3f(p[0]+25,p[1]-25,p[2])); pump(10); view3d("ch01_pan")
Gui.SendMsgToActiveView("ViewFit"); pump(10)
# navigation cube close-up and status bar crop via full grab
grab("ch01_window")
doc.saveAs("/workspace/work/fc/Shapes.FCStd")
QtCore.QTimer.singleShot(300, mw.close)
