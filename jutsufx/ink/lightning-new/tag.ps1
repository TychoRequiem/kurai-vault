# tag.ps1 <n> : Studio remembers files by name, so every new version of the local pictures and meshes gets a new name; then builds and packs v<n>.rbxmx
param([string]$n)
$c=(Get-ChildItem "$env:LOCALAPPDATA\Roblox\Versions\*\content\n2r\ink").FullName
Get-ChildItem $c -File | Where-Object { $_.BaseName -match "_\d+$" -and $_.Extension -ne ".rbxmx" } | Remove-Item -Confirm:$false
Get-ChildItem $c -File | Where-Object { $_.Extension -in ".png",".mesh" } | ForEach-Object { Copy-Item $_.FullName (Join-Path $c ($_.BaseName+"_$n"+$_.Extension)) }
python "$PSScriptRoot\build.py" local "tag=_$n"; python "$PSScriptRoot\pack.py" "v$n" "bolt=$PSScriptRoot\InkLightning.local.luau" "film=$PSScriptRoot\film.luau"
