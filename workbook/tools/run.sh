#!/bin/bash
# usage: run.sh script.py  (runs inside FreeCAD GUI on Xvfb :99, script must quit FreeCAD when done)
export DISPLAY=:99
pgrep -x Xvfb >/dev/null || (Xvfb :99 -screen 0 1600x900x24 >/tmp/xvfb.log 2>&1 &) ; sleep 1
rm -f /tmp/fc_err.txt; FCSCRIPT="$1" timeout 100 /workspace/work/fc/squashfs-root/AppRun /workspace/work/fc/scripts/wrap.py >/tmp/fc.log 2>&1
tail -5 /tmp/fc.log
