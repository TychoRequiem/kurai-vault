# build_s07.ps1 [-Paint] [-Looks s07,s07z,...] : builds Sand 7 (sand_07hd.py), small maps, one Blender picture per look file (look_<name>.json -> checks\<name>.jpg)
param([switch]$Paint, [string[]]$Looks = @('s07'), [switch]$NoBuild)
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'; Set-Location "$W\src"
if (-not $NoBuild) { if ($Paint) { & "$W\src\hd.ps1" -Py sand_07hd.py -A paint -Small v07 } else { & "$W\src\hd.ps1" -Py sand_07hd.py -A 'x' } }
foreach ($l in $Looks) { & "$W\src\hd.ps1" -Look "look_$l.json" -Out "$l.jpg" -V look_sand.py }
