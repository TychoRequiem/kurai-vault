# build_c28.ps1 -Nr 28|29|30 [-Paint] [-Cloth] [-NoBuild] [-Fbx] [-Looks c28,c28z]: builds that Cloud outfit (cloud_<nr>hd.py), small maps, poses of the panels, one picture per look file (look_<name>.json -> checks\<name>.jpg). Call with &
param([int]$Nr = 28, [switch]$Paint, [switch]$Cloth, [string[]]$Looks = @("c$Nr"), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @("cloud_${Nr}hd.py", 'glb', 'nopic') + $(if ($Paint) { 'paint' }) + $(if ($Cloth) { 'cloth' }); & python @x | Select-Object -Last 6; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py "v$Nr" }; if ($Nr -gt 28) { & python @(if ($Nr -eq 30) { 'sim_c30.py' } else { 'sim_c28.py', "$Nr" }) }; & python "looks_c$Nr.py" }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python $(if ($Nr -eq 30) { 'look_c30.py' } else { 'look_c28.py' }) '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx_c28.py '::' $Nr | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }

