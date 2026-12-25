param([string]$Out = "$env:TEMP\cloth-dry", [string]$Only = "all", [string]$Title = "Sand 7", [string]$Source = "ClothMotion.luau", [switch]$Film)
# Dry test without Studio: turns ClothMotion.luau into JavaScript and runs it. Needs python and node.
# -Only moves (Sand 7, all movements and frame rates), crowd (levels, time limit, cleaning up), garments (all garments with their real meshes), real (holes and angles in our own animations; -Title "Sand 7")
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
