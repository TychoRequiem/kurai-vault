# build_s50.ps1 [-Paint] [-NoBuild] [-Looks s50,s50d,s50z] [-Fbx]: builds Sand 50 (sand_50hd.py), works out the poses (skirt_50.py), one picture per look file (checks\<name>.jpg)
param([switch]$Paint, [string[]]$Looks = @('s50'), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('sand_50hd.py', 'glb', 'nopic', 'cloth') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v50 }; & python skirt_50.py; & python look_s50_make.py }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_s50.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx50.py | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
