# shot.ps1 <n> [-paint] [-cloth] [-look x.json] [-out x.jpg] : make.ps1 while holding tools\blender-render.lock (waits for another helper's render)
param([int]$n, [switch]$paint, [switch]$cloth, [string]$look = "look$n.json", [string]$out = "d$n.jpg", [switch]$only)
$L = 'C:\Users\matvo\Documents\Claude Game\tools\blender-render.lock'
for ($i = 0; (Test-Path $L) -and $i -lt 100; $i++) { Start-Sleep 5 }
if (Test-Path $L) { "LOCKED: $(Get-Content $L)"; exit 2 }
"helper N clothing $(Get-Date -f HH:mm)" | Out-File $L
try { & "$PSScriptRoot\make.ps1" -n $n -paint:$paint -cloth:$cloth -look $look -out $out -only:$only } finally { Remove-Item $L }

