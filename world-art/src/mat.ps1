$n=$args[0]; $w="C:\Users\matvo\Documents\Claude Game\world-art\src"
python "C:\Users\matvo\Documents\Claude Game\vfx-models\render-queue\gpu_run.py" world "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python "$w\bake.py" -- $n | Select-String 'BAKED|FAIL|rror|osl:'
python "$w\finish.py" @($n -split ',')
