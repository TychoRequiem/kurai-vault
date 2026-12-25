# pack.ps1: harness + moves to Studio's content folder, about.json of all moves into About.luau
$g='C:\Users\matvo\Documents\Claude Game'; $d="$g\vfx-models\pvp-moves"
$a="return game:GetService('HttpService'):JSONDecode([[{" + ((Get-ChildItem "$d\roblox" -Directory | Where-Object { Test-Path "$($_.FullName)\mesh\about.json" } | ForEach-Object { '"'+$_.Name+'":'+[IO.File]::ReadAllText("$($_.FullName)\mesh\about.json") }) -join ',') + "}]])"
[IO.File]::WriteAllText("$d\studio\About.luau",$a)
$c=(Split-Path ((Get-Process RobloxStudioBeta | Select-Object -First 1).Path))+'\content\n2r\pvp'
Get-ChildItem "$d\roblox" -Directory | ForEach-Object { New-Item -ItemType Directory -Force "$c\$($_.Name)" | Out-Null; Get-ChildItem "$($_.FullName)\mesh\*.mesh","$($_.FullName)\*.png" -ErrorAction SilentlyContinue | Copy-Item -Destination "$c\$($_.Name)" }
& "$g\tools\pack_code.ps1" -Name kurai_pvp -Files (Get-ChildItem "$d\studio\*.luau" | ForEach-Object FullName)
