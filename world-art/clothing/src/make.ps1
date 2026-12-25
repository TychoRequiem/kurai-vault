# make.ps1 <outfit n> [paint] [cloth]   : build models + maps, half-size maps, Blender picture checks\d<n>.jpg
param([int]$n, [switch]$paint, [switch]$cloth, [string]$look = "look$n.json", [string]$out = "d$n.jpg", [switch]$only)
$W = "C:\Users\matvo\Documents\Claude Game\world-art\clothing"; Set-Location "$W\src"; $env:OMP_NUM_THREADS = '4'
if (-not $only) {
  $a = @("leaf_$n.py", 'glb', 'nopic'); if ($paint) { $a += 'paint' }; if ($cloth) { $a += 'cloth' }
  & python @a | Select-Object -Last 8; if ($LASTEXITCODE) { exit 1 }
  if ($paint) { & python small.py "d$n" }
}
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python look.py -- "$W\checks\$out" "$W\src\$look" | Select-String 'TRIS|DONE|Error|line ' | ForEach-Object { "$_" }
