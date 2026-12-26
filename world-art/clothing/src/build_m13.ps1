# build_m13.ps1 [-Paint] [-NoBuild] [-Looks m13,..] : builds Mist 13 (mist_13hd.py), small maps, one Blender picture per look file (look_<name>.json -> checks\<name>.jpg). Blender through tools\blender-slot.ps1
param([switch]$Paint, [string[]]$Looks = @('m13'), [switch]$NoBuild)
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { if ($Paint) { & python mist_13hd.py glb nopic paint | Select-Object -Last 10; if ($LASTEXITCODE) { exit 1 }; & python small.py v13 } else { & python mist_13hd.py glb nopic | Select-Object -Last 10; if ($LASTEXITCODE) { exit 1 } } }
foreach ($l in $Looks) { & 'C:\Users\matvo\Documents\Claude Game\tools\blender-slot.ps1' -b --python look_m13.py '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } }
