# build_m57.ps1 [-Paint] [-Looks m57,..] [-NoBuild] [-Fbx]: builds Mist 57 (mist_57hd.py), small maps, one picture per look file (look_<name>.json -> checks\<name>.jpg)
param([switch]$Paint, [string[]]$Looks = @('m57'), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('mist_57hd.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v57 } }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_m57.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx57.py | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }

