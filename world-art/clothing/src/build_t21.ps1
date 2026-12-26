# build_t21.ps1 [-Paint] [-Looks t21,t21z] [-NoBuild] [-Fbx]: builds Stone 21 (stone_21hd.py), small maps, poses of the panels, one picture per look file (look_<name>.json -> checks\<name>.jpg). Call with &
param([switch]$Paint, [string[]]$Looks = @('t21'), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('stone_21hd.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v21 }; & python sim_t21.py; & python looks21.py }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_t21.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx21.py | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
