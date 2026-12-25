# build_s49.ps1 [-Paint] [-Looks s49,s49b,s49z] [-NoBuild] [-Fbx]: builds Sand 49 (sand_49hd.py), small maps, one picture per look file (look_mk49.py writes them; look_<name>.json -> checks\<name>.jpg)
param([switch]$Paint, [string[]]$Looks = @('s49'), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('sand_49hd.py', 'glb', 'nopic', 'cloth') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v49 } }
& python look_mk49.py
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_s49.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx49.py | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
