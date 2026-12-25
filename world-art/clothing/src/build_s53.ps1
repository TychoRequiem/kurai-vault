# build_s53.ps1 [-Paint] [-Looks s53,s53t] [-NoBuild] [-Fbx]: builds Sand 53 (sand_53hd.py), small maps, poses of the apron, one picture per look file (look_<name>.json -> checks\<name>.jpg)
param([switch]$Paint, [string[]]$Looks = @('s53'), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('sand_53hd.py', 'glb', 'nopic', 'cloth') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v53 }; & python sim_s53.py; & python make_look53.py }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_s53.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx53.py | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
