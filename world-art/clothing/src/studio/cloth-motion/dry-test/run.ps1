param([string]$Out = "$env:TEMP\cloth-dry", [string]$Only = "all")
# Dry test without Studio: turns ClothMotion.luau into JavaScript and runs it. Needs python and node.
# -Only moves (Sand 7, all movements and frame rates), crowd (levels, time limit, cleaning up), garments (all garments with their real meshes)
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$models = Join-Path (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $here)))) "models"
$bones = Join-Path $models "sand07_bones.json"
New-Item -ItemType Directory -Force $Out | Out-Null
$env:CLOTH_LIB = "$here\roblox.js"
python "$here\luau2js.py" (Join-Path (Split-Path -Parent $here) "ClothMotion.luau") "$Out\cm.js"
if ($LASTEXITCODE -ne 0) { exit 1 }
if ($Only -in "all", "moves") { node "$here\run.js" "$Out\cm.js" $bones "$Out\out.json" }
if ($Only -in "all", "crowd") { node "$here\crowd.js" "$Out\cm.js" $bones }
if ($Only -in "all", "garments") { node "$here\garments.js" "$Out\cm.js" $bones $models "$Out\garments.json" }
