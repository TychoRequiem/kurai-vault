# build_mau.ps1 [-Paint] [-NoBuild] [-Looks a,b]: builds mist_acc_upper.py, small maps, one picture per look file (look_mau_<name>.json -> checks\mau_<name>.jpg)
param([switch]$Paint, [switch]$NoBuild, [string[]]$Looks = @())
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('mist_acc_upper.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 6; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py mist_acc_upper } }
foreach ($l in $Looks) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_mau.py '::' "$W\checks\mau_$l.jpg" "$W\src\look_mau_$l.json" | Select-String 'DONE|Error|line ' | % { "$_" } }

