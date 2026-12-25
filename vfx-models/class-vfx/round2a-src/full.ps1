# full.ps1 <skill> <file name> <peak frame>: export, film at 960 x 540 with every second frame, one peak at full size, finish
param([string]$sk,[string]$base,[string]$peak,[string]$moments='')
$d=$PSScriptRoot; & "$d\r.ps1" $sk export; & "$d\r.ps1" $sk render name=full pct=75 spp=16 step=2; & "$d\r.ps1" $sk render name=peak pct=100 spp=24 "frames=$peak"
if ($moments) { python "$d\finish.py" $sk $base $peak $moments } else { python "$d\finish.py" $sk $base $peak }
