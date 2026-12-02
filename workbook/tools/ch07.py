# Chapter 07 screenshot scripts (FreeCAD 1.1.4). Each PART below is a separate script: split at the markers and run each with run.sh (they need h678.py and common.py).

# ===== PART ch07a.py =====
from h678 import *
import shutil, os
M=os.path.expanduser('~/Documents/My Models')
os.makedirs(M,exist_ok=True)
for f in ("c678_castle2.FCStd","c678_top.FCStd"): pass
shutil.copy("/tmp/c678_castle2.FCStd",M+"/castle.FCStd")
shutil.copy("/tmp/c678_top.FCStd",M+"/spinning-top.FCStd")
p=App.ParamGet("User parameter:BaseApp/Preferences/RecentFiles")
p.SetInt("RecentFiles",4)
for i,f in enumerate([M+"/castle.FCStd",M+"/spinning-top.FCStd"]): p.SetString("MRU%d"%i,f)
pg=App.ParamGet("User parameter:BaseApp/Preferences/General"); pg.SetString("FileOpenSavePath",M)
setup()
os.chdir(M); doc=App.openDocument(M+"/castle.FCStd"); pump(20); Gui.activateWorkbench("PartWorkbench"); pump(30); fit()
menushot("File","ch07_file_menu")
menushot("File","ch07_recent_menu",sub="Open Recent")
def prep(w):
    for le in w.findChildren(QtWidgets.QLineEdit):
        if le.isVisible(): le.setText("my-castle"); break
dlg("Std_SaveAs","ch07_saveas_dlg",prep=prep)
dlg("Std_Open","ch07_open_dlg",prep=lambda w:(w.setDirectory(M),pump(10),w.selectFile("castle.FCStd")))
f=doc.getObject("Tower1"); unsel()
sel(doc.getObject("FrontWallWithGate"))
def prepx(w):
    for cb in w.findChildren(QtWidgets.QComboBox):
        if cb.isVisible():
            for i in range(cb.count()):
                if "STL" in cb.itemText(i): cb.setCurrentIndex(i); cb.activated.emit(i); break
    for le in w.findChildren(QtWidgets.QLineEdit):
        if le.isVisible(): le.setText("castle-wall.stl"); break
dlg("Std_Export","ch07_export_dlg",prep=prepx)
menushot("File","ch07_export_menu")
Gui.runCommand("Start_Start",0); pump(60); grab("ch07_start_recent")
finish()

# ===== PART ch07b.py =====
from h678 import *
import os, Mesh
M=os.path.expanduser('~/Documents/My Models')
setup()
doc=App.openDocument(M+"/castle.FCStd"); pump(20); Gui.activateWorkbench("PartWorkbench"); pump(20); fit()
# export STL of the whole castle (all visible solids)
objs=[o for o in doc.Objects if o.ViewObject.Visibility and hasattr(o,"Shape")]
import Mesh as Me
Me.export(objs, M+"/castle.stl")
# save image dialog
def prepimg(w):
    for b in w.findChildren(QtWidgets.QAbstractButton):
        if b.isVisible() and "Image properties" in b.text(): b.click()
    for gb in w.findChildren(QtWidgets.QGroupBox):
        if gb.isCheckable(): gb.setChecked(True)
    pump(10)
    for le in w.findChildren(QtWidgets.QLineEdit):
        if le.isVisible(): le.setText("castle-picture.png"); break
    for cb in w.findChildren(QtWidgets.QComboBox):
        if cb.isVisible():
            for i in range(cb.count()):
                if "PNG" in cb.itemText(i).upper(): cb.setCurrentIndex(i); break
r=dlg("Std_ViewScreenShot","ch07_saveimage_dlg",prep=prepimg)
# pictures with backgrounds
v=Gui.ActiveDocument.ActiveView
for bg in ("Current","White","Transparent"):
    v.saveImage(OUT+"ch07_pic_%s.png"%bg.lower(),1200,800,bg)
v.saveImage(M+"/castle-picture.png",1200,800,"White")
# print preview & PDF
r=dlg("Std_PrintPreview","ch07_print_preview",delay=2500)
# import STL in new doc to show mesh
d2=App.newDocument("castle_stl"); pump(10)
Me.insert(M+"/castle.stl",d2.Name); pump(10)
m=d2.Objects[0]; m.ViewObject.DisplayMode="Flat Lines"; col(m,(0.75,0.75,0.8))
fit(); grab("ch07_stl_imported"); view3d("ch07_stl_view")
Gui.activateWorkbench("MeshWorkbench"); pump(30); sel(m)
r=dlg("Mesh_Evaluation","ch07_mesh_eval",crop=True)
App.Console.PrintMessage(str(r)+"\n")
grab("ch07_mesh_eval_win")
finish()

# ===== PART ch07c.py =====
from h678 import *
import os
M=os.path.expanduser('~/Documents/My Models')
setup()
doc=App.openDocument(M+"/castle.FCStd"); pump(20); Gui.activateWorkbench("PartWorkbench"); pump(20); fit()
def prepimg(w):
    w.setDirectory(M); pump(5)
    for b in w.findChildren(QtWidgets.QAbstractButton):
        if b.isVisible() and "Extended" in b.text(): b.click()
    pump(20)
    for le in w.findChildren(QtWidgets.QLineEdit):
        if le.isVisible(): le.setText("castle-picture.png"); break
    for cb in w.findChildren(QtWidgets.QComboBox):
        if cb.isVisible():
            for i in range(cb.count()):
                if cb.itemText(i).startswith("PNG"): cb.setCurrentIndex(i); break
    for cb in w.findChildren(QtWidgets.QComboBox):
        if cb.isVisible():
            for i in range(cb.count()):
                if cb.itemText(i)=="White": cb.setCurrentIndex(i)
    pump(10); w.adjustSize(); pump(10)
dlg("Std_ViewScreenShot","ch07_saveimage_dlg",prep=prepimg)
finish()

# ===== PART ch07d.py =====
from h678 import *
import os, Mesh as Me
M=os.path.expanduser('~/Documents/My Models')
setup()
d2=App.newDocument("castle_stl"); pump(10)
Me.insert(M+"/castle.stl",d2.Name); pump(10)
m=d2.Objects[0]; col(m,(0.75,0.75,0.8)); fit()
Gui.activateWorkbench("MeshWorkbench"); pump(30); sel(m)
Gui.runCommand("Mesh_Evaluation",0); pump(40)
for d in mw.findChildren(QtWidgets.QDockWidget):
    if d.isVisible() and "valuate" in d.windowTitle():
        d.setFloating(True); d.resize(380,700); d.move(600,100); pump(30)
        for b in d.findChildren(QtWidgets.QPushButton):
            if b.isVisible() and b.text().replace("&","")=="Analyze": b.click(); pump(10)
        pump(30); d.grab().save(OUT+"ch07_mesh_eval_panel.png"); d.close()
finish()

# ===== PART ch07e.py =====
from h678 import *
import os, Mesh as Me
M=os.path.expanduser('~/Documents/My Models')
setup()
doc=App.openDocument(M+"/spinning-top.FCStd"); pump(20); Gui.activateWorkbench("PartWorkbench"); pump(20)
f=doc.getObject("Fusion"); fit(); sel(f)
menushot("File","ch07_export_menu")
def prepx(w):
    w.setDirectory(M); pump(5)
    for cb in w.findChildren(QtWidgets.QComboBox):
        if cb.isVisible():
            for i in range(cb.count()):
                if "STL" in cb.itemText(i): cb.setCurrentIndex(i); cb.activated.emit(i); break
    for le in w.findChildren(QtWidgets.QLineEdit):
        if le.isVisible(): le.setText("spinning-top.stl"); break
dlg("Std_Export","ch07_export_dlg",prep=prepx)
Me.export([f], M+"/spinning-top.stl")
d2=App.newDocument("spinning_top_stl"); pump(10)
Me.insert(M+"/spinning-top.stl",d2.Name); pump(10)
m=d2.Objects[0]; col(m,(0.85,0.3,0.3)); m.ViewObject.DisplayMode="Flat Lines"; fit(); unsel(); grab("ch07_stl_imported")
Gui.activateWorkbench("MeshWorkbench"); pump(30); sel(m)
Gui.runCommand("Mesh_Evaluation",0); pump(40)
for d in mw.findChildren(QtWidgets.QDockWidget):
    if d.isVisible() and "valuate" in d.windowTitle():
        d.setFloating(True); d.resize(380,700); d.move(600,100); pump(30)
        for b in d.findChildren(QtWidgets.QPushButton):
            if b.isVisible() and b.text().replace("&","")=="Analyze": b.click(); pump(10)
        pump(30); d.grab().save(OUT+"ch07_mesh_eval_panel.png"); d.close()
finish()

# ===== PART ch07f.py =====
from h678 import *
import os, Mesh as Me
M=os.path.expanduser('~/Documents/My Models'); os.makedirs(M,exist_ok=True)
setup()
doc=App.newDocument("SpinningTop"); Gui.activateWorkbench("PartWorkbench"); pump(20)
RED=(0.86,0.2,0.2); YEL=(0.98,0.8,0.15); BLU=(0.2,0.45,0.85); GRN=(0.3,0.7,0.35)
c=cone(doc,"Body",1,25,25,c=RED); d=cyl(doc,"Disc",25,5,P(0,0,25),c=YEL)
h=cyl(doc,"Handle",3,20,P(0,0,30),c=BLU); k=sph(doc,"Knob",5,(0,0,50),c=GRN)
f=doc.addObject("Part::MultiFuse","Fusion"); f.Shapes=[c,d,h,k]; doc.recompute()
for o in (c,d,h,k): o.ViewObject.Visibility=False
Me.export([f], M+"/spinning-top.stl")
d2=App.newDocument("spinning_top_stl"); pump(10)
Me.insert(M+"/spinning-top.stl",d2.Name); pump(10)
m=d2.Objects[0]; col(m,(0.85,0.3,0.3)); m.ViewObject.DisplayMode="Flat Lines"; unsel(); fit(); view3d("ch07_stl_view")
Gui.activateWorkbench("MeshWorkbench"); pump(30); sel(m)
Gui.runCommand("Mesh_Evaluation",0); pump(60); grab("ch07_mesh_eval_win")
finish()
