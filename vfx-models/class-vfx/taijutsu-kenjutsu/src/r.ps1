param($scene,$extra,$post)
$d="C:\Users\matvo\Documents\Claude Game\vfx-models\class-vfx\taijutsu-kenjutsu"
$bl="C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
$o = & python "C:\Users\matvo\Documents\Claude Game\vfx-models\render-queue\gpu_run.py" tai-ken $bl -b --python "$d\src\$scene.py" -- @($extra -split ' ')
$o | Select-String "Error|error|File |RENDERED|line " | Select-Object -Last 14
