# build_c70.ps1 [-Paint] [-NoBuild] [-Fbx] [-Looks c70,c70z,c69]: Cloud 70 (cloud_70hd.py), small maps, poses of the panels, one picture per look file (look_<name>.json -> checks\<name>.jpg). Copy of build_c66.ps1. Call with &
param([switch]$Paint, [string[]]$Looks = @("c70"), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('cloud_70hd.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 6; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v70 }; & python sim_c66.py 70; & python looks_c70.py }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_c25.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx_c66.py $("::", 70) | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
