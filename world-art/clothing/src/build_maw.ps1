# build_maw.ps1 [-Paint] [-NoBuild] [-Looks 13,14_big,...] (-Looks none = no pictures) : waist accessories of Mist: acc_mist_acc_waist.py, small maps, look files (look_maw.py), one Blender picture per look -> checks\maw_<name>.jpg
param([switch]$Paint, [switch]$NoBuild, [string[]]$Looks = @('13', '14', '15', '16', '17', '18'))
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'; $T = 'C:\Users\matvo\Documents\Claude Game\tools'
if (-not $NoBuild) { if ($Paint) { & "$W\src\hd.ps1" -Py acc_mist_acc_waist.py -A paint -Small mist_acc_waist } else { & "$W\src\hd.ps1" -Py acc_mist_acc_waist.py -A 'x' } }
& python "$W\src\look_maw.py"; if ($LASTEXITCODE) { exit 1 }
$V = @{ '13' = 'look_m13.py'; '14' = 'look_mist14.py'; '15' = 'look_s52.py'; '16' = 'look_m16.py'; '17' = 'look_sand.py'; '18' = 'look_s52.py' }
foreach ($l in $Looks) { if ($l -eq 'none') { continue }; & "$T\blender-slot.ps1" -b --python "$W\src\$($V[($l -replace '_big$','')])" '::' "$W\checks\maw_$l.jpg" "$W\checks\maw_$l.json" | Select-String '^TRIS|^DONE|Error|, line ' -CaseSensitive | % { "$_".Substring(0, [Math]::Min(300, "$_".Length)) } }
