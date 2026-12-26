# build_stw.ps1 [-Paint] [-NoBuild] [-Looks 19,23_big,...] (-Looks none = no pictures): waist, back and leg accessories of Stone: acc_stone_acc_waist.py, small maps, look files (look_stw_make.py), one Blender picture per look -> checks\stw_<name>.jpg. Call with &
param([switch]$Paint, [switch]$NoBuild, [string[]]$Looks = @('19', '20', '21', '22', '23', '24', '60', '61', '62', '63', '64', '65'))
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Push-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('acc_stone_acc_waist.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 6; if ($LASTEXITCODE) { Pop-Location; exit 1 }; if ($Paint) { & python small.py stone_acc_waist } }
& python look_stw_make.py; if ($LASTEXITCODE) { Pop-Location; exit 1 }
foreach ($l in $Looks) { if ($l -eq 'none') { continue }; & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_stw.py '::' "$W\checks\stw_$l.jpg" "$W\checks\stw_$l.json" | Select-String 'DONE|Error|line ' | % { "$_".Substring(0, [Math]::Min(300, "$_".Length)) } }
Pop-Location