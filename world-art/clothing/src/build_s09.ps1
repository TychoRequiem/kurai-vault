# build_s09.ps1 [-Paint] [-NoBuild] [-Fbx] [-Looks s09,s09z,...] : builds Sand 9 (sand_09hd.py), small maps, one picture per look file (look_<name>.json -> checks\<name>.jpg). Blender through blender-slot.ps1
param([switch]$Paint, [string[]]$Looks = @('s09'), [switch]$NoBuild, [switch]$Fbx)
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'; $B = 'C:\Users\matvo\Documents\Claude Game\tools\blender-slot.ps1'; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('sand_09hd.py', 'glb', 'nopic'); if ($Paint) { $x += 'paint' }; & python @x | Select-Object -Last 10; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v09 } }
if ($Fbx) { & $B -b --python "$W\src\skirt_fbx09.py" | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
foreach ($l in $Looks) { & $B -b --python "$W\src\look_sand09.py" '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } }