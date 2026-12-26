# build_stau.ps1 [-Paint] [-NoBuild] [-Looks a,b]: builds stone_acc_upper.py, small maps, one picture per look file (look_stau_<name>.json -> checks\stau_<name>.jpg)
param([switch]$Paint, [switch]$NoBuild, [string[]]$Looks = @())
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('stone_acc_upper.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 6; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py stone_acc_upper } }
foreach ($l in $Looks) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_stau.py '::' "$W\checks\stau_$l.jpg" "$W\src\look_stau_$l.json" | Select-String 'DONE|Error|line ' | % { "$_" } }

