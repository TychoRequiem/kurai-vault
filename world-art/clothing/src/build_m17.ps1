# build_m17.ps1 [-Paint] [-NoBuild] [-Looks m17,m17z,...] : builds Mist 17 (mist_17hd.py), small maps, pictures (look_<name>.json -> checks\<name>.jpg) through tools\blender-slot.ps1
param([switch]$Paint, [string[]]$Looks = @('m17'), [switch]$NoBuild)
$R = 'C:\Users\matvo\Documents\Claude Game'; $W = "$R\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('mist_17hd.py', 'glb', 'nopic'); if ($Paint) { $x += 'paint' }; & python @x | Select-Object -Last 10; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v17 } }
foreach ($l in $Looks) { & powershell -NoProfile -Command "& '$R\tools\blender-slot.ps1' -b --python '$W\src\look_sand.py' '::' '$W\checks\$l.jpg' '$W\src\look_$l.json'" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } }
