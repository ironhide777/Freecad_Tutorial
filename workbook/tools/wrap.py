# runs target script given by env FCSCRIPT with traceback logging
import os, sys, traceback
sys.path.insert(0,"/workspace/work/fc/scripts")
try:
    exec(open(os.environ["FCSCRIPT"]).read(), {"__name__":"__main__"})
except Exception:
    open("/tmp/fc_err.txt","w").write(traceback.format_exc())
    import FreeCADGui; FreeCADGui.getMainWindow().close()
