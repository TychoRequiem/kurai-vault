# build_t63.ps1 -Nr 63|64|65 [-Paint] [-Looks t63,t63z,t63c] [-NoBuild] [-Fbx]: builds stone_<nr>hd.py, small maps, poses of the panels, one picture per look file (look_<name>.json -> checks\<name>.jpg). Call with &
param([string]$Nr = '63', [switch]$Paint, [string[]]$Looks = @(), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @("stone_${Nr}hd.py", 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py "v$Nr" }; & python sim_t63.py $Nr; & python looks63.py $Nr }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_t63.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx63.py '::' $Nr | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
