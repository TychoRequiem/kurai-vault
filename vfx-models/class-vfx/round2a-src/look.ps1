# look.ps1 <skill> <frames 1,2,3> [cols] [tile width] [pct] [no-export]: export, a few quick stills, one contact sheet out\x.jpg
param([string]$sk,[string]$frames,[int]$cols=3,[int]$w=640,[int]$pct=60,[switch]$noexport,[string]$extra='far=0')
$d=$PSScriptRoot; if (-not $noexport) { & "$d\r.ps1" $sk export }
$n=if ($extra -eq 'far=1') {'far'} else {'a'}
& "$d\r.ps1" $sk render "name=$n" "pct=$pct" spp=8 $extra "frames=$frames"
powershell -NoProfile -ExecutionPolicy Bypass -File 'C:\Users\matvo\Documents\Claude Game\tools\heavy.ps1' light "$d\sheet.py" $sk $n "$d\out\x_$sk.jpg" $cols $w $frames
