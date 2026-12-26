# build_m14.ps1 [-Paint] [-NoBuild] [-Fbx] [-Looks m14,m14b,m14s,m14z] : builds Mist 14 (mist_14hd.py), small maps, one picture per look file (look_<name>.json -> checks\<name>.jpg). Blender through blender-slot.ps1
# look_mk14.py runs first every time: it hides shared parts that were added in the meantime. After every build also -Fbx
param([switch]$Paint, [string[]]$Looks = @('m14'), [switch]$NoBuild, [switch]$Fbx)
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'; $B = 'C:\Users\matvo\Documents\Claude Game\tools\blender-slot.ps1'; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
& python look_mk14.py
if (-not $NoBuild) { $x = @('mist_14hd.py', 'glb', 'nopic'); if ($Paint) { $x += 'paint' }; & python @x | Select-Object -Last 10; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py v14 } }
if ($Fbx) { & $B -b --python "$W\src\skirt_fbx14.py" | Select-String '^CHECK|^DONE|Error' -CaseSensitive | % { "$_" } }
foreach ($l in $Looks) { & $B -b --python "$W\src\look_mist14.py" '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String '^TRIS|^DONE|Error' -CaseSensitive | % { "$_" } }
