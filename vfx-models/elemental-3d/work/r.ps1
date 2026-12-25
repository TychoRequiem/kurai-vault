param($times,$scale=50,$samp=16,$cols=2,$wd=960)
$w='C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d'; $b='C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
Remove-Item "$w\work\t\*" -ErrorAction SilentlyContinue
& $b -b --python "$w\earth.py" -- render "$w\work\t" $scale $samp $times | Select-String 'RENDERED|Error|Traceback|, line ' | select -last 8
python "$w\work\sheet.py" "$w\work\s.jpg" $cols $wd (Get-ChildItem "$w\work\t\*.png").FullName
