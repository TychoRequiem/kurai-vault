# hd.ps1 <py> [-A "low paint cloth"] [-Small l4,h4] [-Look look4h.json] [-Out d4h.jpg] : build one HD outfit (python), half size maps, then the Blender picture while holding tools\blender-render.lock
param([string]$Py, [string]$A = '', [string[]]$Small = @(), [string]$Look = '', [string]$Out = '', [string]$V = 'look.py')
$W = "C:\Users\matvo\Documents\Claude Game\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'; $L = 'C:\Users\matvo\Documents\Claude Game\tools\blender-render.lock'
if ($Py) { $x = @($Py, 'glb', 'nopic') + ($A -split ' ' | ? { $_ }); & python @x | Select-Object -Last 10; if ($LASTEXITCODE) { exit 1 }; if ($Small.Count) { & python small.py @Small } }
if (-not $Look) { exit 0 }
for ($i = 0; (Test-Path $L) -and $i -lt 100; $i++) { Start-Sleep 4 }
if (Test-Path $L) { "LOCKED: $(Get-Content $L)"; exit 2 }
"helper N clothing $(Get-Date -f HH:mm)" | Out-File $L
try { & "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python $V -- "$W\checks\$Out" "$W\src\$Look" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } } finally { Remove-Item $L }

