import FreeCAD as App, FreeCADGui as Gui
from PySide import QtCore, QtGui
OUT="/workspace/work/fc/shots/"
mw=Gui.getMainWindow()
def pump(n=20):
    for _ in range(n):
        QtGui.QApplication.processEvents(); QtCore.QThread.msleep(30)
def grab(name, widget=None):
    pump()
    (widget or mw).grab().save(OUT+name+".png")
    App.Console.PrintMessage("saved "+name+"\n")
def view3d(name):
    pump(); Gui.ActiveDocument.ActiveView.saveImage(OUT+name+".png",1200,800,"Current")
