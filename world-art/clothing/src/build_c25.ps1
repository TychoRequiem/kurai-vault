# build_c25.ps1 -Nr 25|26|27 [-Paint] [-NoBuild] [-Fbx] [-Looks c25,c25z]: builds that Cloud outfit (cloud_<nr>hd.py), small maps, poses of the panels, one picture per look file (look_<name>.json -> checks\<name>.jpg). Call with &
param([int]$Nr = 25, [switch]$Paint, [string[]]$Looks = @("c$Nr"), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @("cloud_${Nr}hd.py", 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py "v$Nr" }; if ($Nr -gt 25) { & python sim_c26.py $Nr }; & python "looks_c$Nr.py" }
foreach ($l in $Looks) { if ($l) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python $(if ($Nr -eq 26) { 'look_c26.py' } else { 'look_c25.py' }) '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python skirt_fbx_c26.py $("::", $Nr) | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
