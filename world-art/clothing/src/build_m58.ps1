# build_m58.ps1 [-Paint] [-Looks m58,..] [-NoBuild] [-Fbx]: builds Mist 58 (mist_58hd.py), small maps, one picture per look file (look_<name>.json -> checks\<name>.jpg)
param([switch]$Paint, [string[]]$Looks = @('m58'), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('mist_58hd.py', 'glb', 'nopic', 'cloth') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v58 } }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_s52.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx58.py | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }


