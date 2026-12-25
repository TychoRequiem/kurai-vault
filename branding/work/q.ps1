$rest=$args -join ' '
$out=cmd /c "python `"C:\Users\matvo\Documents\Claude Game\vfx-models\render-queue\gpu_run.py`" ui `"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`" -b --python `"$PSScriptRoot\brand3d.py`" -- $rest 2>&1"
$out | Select-String "DONE|Error|Traceback|line \d+, in|memory" | select -First 25
