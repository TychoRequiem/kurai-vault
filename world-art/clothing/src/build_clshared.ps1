# build_clshared.ps1 [-Paint] [-NoBuild] [-Looks cl1,cl2] [-Fbx]: shared Cloud pieces (cloud_shared.py), small maps, one picture per look (looks_cl.py) -> checks\<name>.jpg. Blender only through tools\blender-slot.ps1
param([switch]$Paint, [string[]]$Looks = @(), [switch]$NoBuild, [switch]$Fbx)
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('cloud_shared.py', 'glb', 'nopic'); if ($Paint) { $x += 'paint' }; & python @x | Select-Object -Last 4; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py cloudshared } }
foreach ($l in $Looks) { & python looks_cl.py $l; & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python "$W\src\look_clshared.py" '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'DONE|Error|line ' | % { "$_" } }
if ($Fbx) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python "$W\src\skirt_fbxcl.py" | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
