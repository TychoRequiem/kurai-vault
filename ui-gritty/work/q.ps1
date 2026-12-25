$l=$args[0]; $rest=$args[1..99] -join ' '
cmd /c "python `"C:\Users\matvo\Documents\Claude Game\vfx-models\render-queue\gpu_run.py`" ui `"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`" -b --python `"$l`" -- $rest 2>&1" | Select-String "DONE|Error|Traceback|line \d+, in|memory" | select -First 25
