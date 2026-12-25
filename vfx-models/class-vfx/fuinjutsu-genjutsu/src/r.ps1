param($script,$out,$rest)
$d="C:\Users\matvo\Documents\Claude Game\vfx-models\class-vfx\fuinjutsu-genjutsu"
python "C:\Users\matvo\Documents\Claude Game\vfx-models\render-queue\gpu_run.py" fuin-gen "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python "$d\src\$script.py" -- "out=$d\src\out\$out" @($rest -split ' ') 2>&1 | Select-String "RENDERED|Error|error|line \d+|Traceback" | select -last 12
