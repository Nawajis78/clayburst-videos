#!/bin/bash
# fresh machine: bash engine/setup.sh ; then  export PYTHONPATH=<repo>/engine
set -e
pip install --break-system-packages -q bpy==5.3.1 opencv-python-headless scipy pillow numpy 2>&1 | tail -1
python3 -c "import bpy,cv2,scipy;print('ready',bpy.app.version_string)"
