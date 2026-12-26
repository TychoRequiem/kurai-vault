# build_t23.ps1 [-Paint] [-Looks t23,t23z,t23n] [-NoBuild] [-Fbx]: builds Stone 23 (stone_23hd.py), small maps, poses of the panels, one picture per look file (look_<name>.json -> checks\<name>.jpg). Call with &
param([switch]$Paint, [string[]]$Looks = @('t23'), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('stone_23hd.py', 'glb', 'nopic', 'cloth') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v23 }; & python sim_t23.py; & python looks23.py }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_t23.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx23.py | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
