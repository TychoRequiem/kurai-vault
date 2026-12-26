# build_m15.ps1 [-Paint] [-Looks m15,..] [-NoBuild] [-Fbx]: builds Mist 15 (mist_15hd.py), small maps, one picture per look file (look_<name>.json -> checks\<name>.jpg)
param([switch]$Paint, [string[]]$Looks = @('m15'), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
& python looks15.py
if (-not $NoBuild) { $x = @('mist_15hd.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v15 } }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_s52.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx15.py | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }

