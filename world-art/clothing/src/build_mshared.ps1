# build_mshared.ps1 [-Paint] [-NoBuild] [-Looks ms1,ms2] : shared Mist pieces (mist_shared.py), small maps, one picture per look_<name>.json -> checks\<name>.jpg. Blender only through tools\blender-slot.ps1
param([switch]$Paint, [string[]]$Looks = @(), [switch]$NoBuild)
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('mist_shared.py', 'glb', 'nopic'); if ($Paint) { $x += 'paint' }; & python @x | Select-Object -Last 12; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py mistshared } }
foreach ($l in $Looks) { & 'C:\Users\matvo\Documents\Claude Game\tools\blender-slot.ps1' -b --python "$W\src\look_mshared.py" '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } }

