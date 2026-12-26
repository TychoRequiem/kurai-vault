param([string]$Out = "$env:TEMP\cloth-dry", [string]$Only = "all", [string]$Title = "Sand 7", [string]$Source = "ClothMotion.luau", [switch]$Film)
# Dry test without Studio: turns ClothMotion.luau into JavaScript and runs it. Needs python and node.
# -Only moves (Sand 7, all movements and frame rates), crowd (levels, time limit, cleaning up), garments (all garments with their real meshes), real (holes and angles in our own animations; -Title "Sand 7")
# lift: how high the hem goes, front and back apart, all garments but the trouser legs, four runs at the same time (half a minute). Set $env:FLOOR = "1.2" first for a floor that comes near (slope, step), $env:MOVES for some movements only
# -Film: also writes garments.json of the garments in -Title ("Sand 7,Sand 49"), for picture_garments.py and picture_compare.py
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$models = Join-Path (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $here)))) "models"
$bones = Join-Path $models "sand07_bones.json"
New-Item -ItemType Directory -Force $Out | Out-Null
$env:CLOTH_LIB = "$here\roblox.js"
python "$here\luau2js.py" (Join-Path (Split-Path -Parent $here) $Source) "$Out\cm.js"
if ($LASTEXITCODE -ne 0) { exit 1 }
$root = $here; 1..6 | ForEach-Object { $root = Split-Path -Parent $root }
$env:PYTHONDONTWRITEBYTECODE = '1'; $env:CLOTH_CLIPS = "$Out\clips.json"; python "$here\clips.py" "$root\animations-r6" $env:CLOTH_CLIPS | Out-Null
if ($Only -in "all", "moves") { node "$here\run.js" "$Out\cm.js" $bones "$Out\out.json" }
if ($Only -in "all", "crowd") { node "$here\crowd.js" "$Out\cm.js" $bones }
if ($Only -in "all", "garments") { node "$here\garments.js" "$Out\cm.js" $bones $models $(if ($Film) { "$Out\garments.json"; $Title }) }
if ($Only -in "all", "real") { node "$here\real.js" "$Out\cm.js" $bones $models $Title }
if ($Only -eq "lift") {
	$sets = "Sand 7,Sand 8,Sand 9,Sand 10,Mist 57,Mist 59", "Sand 11,Sand 12,Sand 48,Sand 53,Mist 56", "Leaf 43,Leaf 44,Sand 52,Mist 14,Mist 15", "Sand 50,Mist 16,Mist 18,Mist 54,Mist 55,Mist 58"
	$jobs = 0..3 | ForEach-Object { Start-Process node -ArgumentList "`"$here\lift.js`" `"$Out\cm.js`" `"$bones`" `"$models`" `"$($sets[$_])`"" -PassThru -WindowStyle Hidden -RedirectStandardOutput "$Out\lift$_.txt" -RedirectStandardError "$Out\lifterr$_.txt" }
	$jobs | Wait-Process; 0..3 | ForEach-Object { Get-Content "$Out\lift$_.txt", "$Out\lifterr$_.txt" }
}
