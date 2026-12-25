param($times,$out,$scale=40,$samp=8,$cols=4,$wd=560,$script='earth_v2.py')
$w='C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d'
python 'C:\Users\matvo\Documents\Claude Game\vfx-models\render-queue\gpu_run.py' earth 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe' -b --python "$w\$script" -- render "$w\work\$out" $scale $samp $times | Select-String 'RENDERED|Error|Traceback|, line '
python "$w\post_v2.py" "$w\work\$out" "$w\work\${out}p" 0 1
python "$w\work\sheet.py" "$w\work\$out.jpg" $cols $wd (Get-ChildItem "$w\work\${out}p" -Filter *.png).FullName
