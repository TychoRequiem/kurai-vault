# build_cac.ps1 [-Paint] [-NoBuild] [-Looks 25,69]: accessories of Cloud: cloud_acc.py, small maps, look files (look_cac_make.py), one Blender picture per look -> checks\cac_<nr>.jpg. Call with &
param([switch]$Paint, [switch]$NoBuild, [string[]]$Looks = @())
$G = 'C:\Users\matvo\Documents\Claude Game'; $W = "$G\world-art\clothing"; Push-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $NoBuild) { $x = @('cloud_acc.py', 'glb', 'nopic') + $(if ($Paint) { 'paint' }); & python @x | Select-Object -Last 5; if ($LASTEXITCODE) { Pop-Location; exit 1 }; if ($Paint) { & python small.py cloud_acc } }
& python look_cac_make.py; if ($LASTEXITCODE) { Pop-Location; exit 1 }
foreach ($l in $Looks) { & powershell -NoProfile -File "$G\tools\blender-slot.ps1" -b --python look_stau.py '::' "$W\checks\cac_$l.jpg" "$W\checks\cac_$l.json" | Select-String 'DONE|Error|line ' | % { "$_".Substring(0, [Math]::Min(300, "$_".Length)) } }
Pop-Location
