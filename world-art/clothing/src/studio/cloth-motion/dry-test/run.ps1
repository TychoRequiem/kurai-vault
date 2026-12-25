param([string]$Out = "$env:TEMP\cloth-dry")
# Dry test without Studio: turns ClothMotion.luau into JavaScript, runs all movements, prints the numbers. Needs python and node.
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
New-Item -ItemType Directory -Force $Out | Out-Null
$env:CLOTH_LIB = "$here\roblox.js"
python "$here\luau2js.py" "$here\..\ClothMotion.luau" "$Out\cm.js"
if ($?) { node "$here\run.js" "$Out\cm.js" "$here\..\..\..\..\models\sand07_bones.json" "$Out\out.json" }
if ($LASTEXITCODE -eq 0) { node "$here\crowd.js" "$Out\cm.js" "$here\..\..\..\..\models\sand07_bones.json" }
