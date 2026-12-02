from common import *
from PySide import QtWidgets
def V(x,y,z): return App.Vector(x,y,z)
def col(o,c,tr=0):
    vo=o.ViewObject; vo.ShapeColor=c
    if tr: vo.Transparency=tr
def P(x,y,z,axis=(0,0,1),ang=0): return App.Placement(V(x,y,z),App.Rotation(V(*axis),ang))
def box(doc,n,l,w,h,pos=(0,0,0),c=None):
    o=doc.addObject("Part::Box",n); o.Length=l;o.Width=w;o.Height=h; o.Placement.Base=V(*pos)
    if c: col(o,c)
    return o
def cyl(doc,n,r,h,pl=None,c=None):
    o=doc.addObject("Part::Cylinder",n); o.Radius=r;o.Height=h
    if pl: o.Placement=pl
    if c: col(o,c)
    return o
def cone(doc,n,r1,r2,h,pl=None,c=None):
    o=doc.addObject("Part::Cone",n); o.Radius1=r1;o.Radius2=r2;o.Height=h
    if pl: o.Placement=pl
    if c: col(o,c)
    return o
def sph(doc,n,r,pos=(0,0,0),c=None):
    o=doc.addObject("Part::Sphere",n); o.Radius=r; o.Placement.Base=V(*pos)
    if c: col(o,c)
    return o
def fit(iso=True):
    App.ActiveDocument.recompute()
    v=Gui.ActiveDocument.ActiveView
    if iso: v.viewIsometric()
    Gui.SendMsgToActiveView("ViewFit"); pump(15)
def sel(*objs):
    Gui.Selection.clearSelection()
    for o in objs: Gui.Selection.addSelection(App.ActiveDocument.Name,o.Name)
    pump(15)
def unsel(): Gui.Selection.clearSelection(); pump(5)
def modal(cmd,name,delay=1800,prep=None,crop=True):
    """run a command that opens a modal dialog, screenshot, close"""
    res={}
    def cb():
        w=QtWidgets.QApplication.activeModalWidget()
        res['w']=w
        if w and prep: prep(w)
        pump(20); rootshot(name)
        if w:
            g=w.frameGeometry(); res['geo']=(g.x(),g.y(),g.width(),g.height())
            w.reject()
    QtCore.QTimer.singleShot(delay,cb)
    Gui.runCommand(cmd,0); pump(10)
    if crop and 'geo' in res:
        x,y,ww,hh=res['geo']; x=max(0,x-6);y=max(0,y-6)
        subprocess.run(["convert",OUT+name+".png","-crop","%dx%d+%d+%d"%(ww+12,hh+12,x,y),"+repage",OUT+name+".png"])
    return res
def menushot(menu_title,name,sub=None):
    """open a top menu (and optional submenu) and rootshot"""
    for a in mw.menuBar().actions():
        if a.text().replace("&","")==menu_title:
            m=a.menu(); break
    mb=mw.menuBar(); r=mb.actionGeometry(a)
    m.popup(mb.mapToGlobal(r.bottomLeft())); pump(30)
    if sub:
        for sa in m.actions():
            if sa.text().replace("&","")==sub:
                m.setActiveAction(sa); sa.menu().popup(m.mapToGlobal(m.actionGeometry(sa).topRight())); pump(30)
    rootshot(name)
    if sub: 
        for sa in m.actions():
            if sa.menu(): sa.menu().hide()
    m.hide(); pump(10)
def propshot(name):
    """grab the combo view dock (model tree + property view)"""
    pump()
    for d in mw.findChildren(QtWidgets.QDockWidget):
        if d.isVisible() and d.objectName() in ("Combo View","ComboView","Model"):
            d.grab().save(OUT+name+".png"); return
    for d in mw.findChildren(QtWidgets.QDockWidget):
        if d.isVisible(): App.Console.PrintMessage("dock:"+d.objectName()+"\n")
def dlg(cmd,name,delay=1800,prep=None,crop=True,close=True):
    """run a command that opens a (modal or modeless) dialog; screenshot it; close it"""
    res={}
    before=set(id(w) for w in QtWidgets.QApplication.topLevelWidgets() if w.isVisible())
    def cb():
        if res.get('done'): return
        res['done']=1
        ws=[w for w in QtWidgets.QApplication.topLevelWidgets() if w.isVisible() and id(w) not in before and w is not mw and isinstance(w,QtWidgets.QDialog)]
        w=QtWidgets.QApplication.activeModalWidget() or (ws[0] if ws else None)
        if w and prep: prep(w)
        pump(25); rootshot(name)
        if w:
            g=w.frameGeometry(); res['geo']=(g.x(),g.y(),g.width(),g.height())
            if close: w.reject()
        res['w']=w
    QtCore.QTimer.singleShot(delay,cb)
    Gui.runCommand(cmd,0)
    for _ in range(int(delay/30)+40):
        if res.get('done'): break
        pump(1)
    if crop and 'geo' in res:
        x,y,ww,hh=res['geo']; x=max(0,x-6);y=max(0,y-6)
        subprocess.run(["convert",OUT+name+".png","-crop","%dx%d+%d+%d"%(ww+12,hh+12,x,y),"+repage",OUT+name+".png"])
    return res
def proptab(t="View"):
    for tb in mw.findChildren(QtWidgets.QTabBar):
        if tb.isVisible():
            for i in range(tb.count()):
                if tb.tabText(i).replace("&","")==t: tb.setCurrentIndex(i); pump(10); return True
    return False
