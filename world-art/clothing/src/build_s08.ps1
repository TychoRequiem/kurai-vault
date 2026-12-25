# build_s08.ps1 [-Paint] [-NoBuild] [-Fbx] [-Looks s08,s08z] : Sand 8: python build, small maps, one Blender picture per look file (look_<name>.json -> checks\<name>.jpg). Blender waits its turn (tools\blender-slot.ps1)
param([switch]$Paint, [string[]]$Looks = @(), [switch]$NoBuild, [switch]$Fbx)
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'; $B = 'C:\Users\matvo\Documents\Claude Game\tools\blender-slot.ps1'; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) {
	$x = @('sand_08hd.py', 'glb', 'nopic'); if ($Paint) { $x += 'paint' }
	& python @x | Select-Object -Last 10; if ($LASTEXITCODE) { exit 1 }
	if ($Paint) { & python small.py v08 }
}
foreach ($l in $Looks) { & $B -b --python "$W\src\look_s08.py" '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } }
if ($Fbx) { & $B -b --python "$W\src\skirt_08.py" | Select-String 'CHECK|DONE|Error|line ' | % { "$_" } }
