# build_m55.ps1 [-Paint] [-Looks m55,..] [-NoBuild] [-Fbx]: builds Mist 55 (mist_55hd.py), small maps, one picture per look file (look_<name>.json -> checks\<name>.jpg). Call it with &
param([switch]$Paint, [string[]]$Looks = @('m55'), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('mist_55hd.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 6; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v55 } }
& python looks55.py
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_m55.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx55.py | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
