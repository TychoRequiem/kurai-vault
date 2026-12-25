# build_saw.ps1 [-Paint] [-NoBuild] [-Looks a7,b11,...] : waist accessories of Sand: acc_sandwaist.py, small maps, look files (look_saw.py), one Blender picture per look -> checks\saw_<name>.jpg
param([switch]$Paint, [switch]$NoBuild, [string[]]$Looks = @('a7', 'b11', 'c48', 'd51', 'e_plain', 'f_dress', 'g_tunic'))
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'; $T = 'C:\Users\matvo\Documents\Claude Game\tools'
if (-not $NoBuild) { if ($Paint) { & "$W\src\hd.ps1" -Py acc_sandwaist.py -A paint -Small sand_acc_waist } else { & "$W\src\hd.ps1" -Py acc_sandwaist.py -A 'x' } }
& python "$W\src\look_saw.py"; if ($LASTEXITCODE) { exit 1 }
$V = @{ a7 = 'look_sand.py'; e_plain = 'look_sand.py'; f_dress = 'look_sand.py'; b11 = 'look_s11.py'; c48 = 'look_s48.py'; g_tunic = 'look_s48.py'; d51 = 'look_s51.py' }
foreach ($l in $Looks) { & "$T\blender-slot.ps1" -b --python "$W\src\$($V[($l -replace '_big$','')])" '::' "$W\checks\saw_$l.jpg" "$W\checks\saw_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } }
