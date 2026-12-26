# build_ma11.ps1 [-Paint] [-NoBuild] [-Looks '54','55','56']: builds mist_acc11.py, small maps, look files, one picture per look (look_ma11_<name>.json, script look_mau.py -> checks\ma11_<name>.jpg)
param([switch]$Paint, [switch]$NoBuild, [string[]]$Looks = @())
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('mist_acc11.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 1; if ($LASTEXITCODE) { exit 1 }; if ($Paint) { & python small.py mist_acc11 } }
& python look_ma11_make.py
foreach ($l in $Looks) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_mau.py '::' "$W\checks\ma11_$l.jpg" "$W\src\look_ma11_$l.json" | Select-String 'DONE|Error|line ' | % { "$_" } }
