# film.ps1 <skill> <peak frame> <20 frames>: film (960x540, 15 fps), stills at full size, then finish.py
param([string]$sk,[string]$peak,[string]$frames)
$d=$PSScriptRoot; Remove-Item "$d\out\$sk-full","$d\out\$sk-still" -Recurse -Confirm:$false -ErrorAction SilentlyContinue
& "$d\r.ps1" $sk render name=full pct=75 spp=16 step=2; & "$d\r.ps1" $sk render name=still pct=100 spp=24 "frames=$frames"; python "$d\finish.py" $sk $peak
