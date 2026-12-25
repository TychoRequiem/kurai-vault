# go.ps1 tex <file.py> <skill> | view <skill> <sheets> | stills <skill> <frames> [cols] [name] | export <skill> | all <skill> <frames>: export, count and low stills (out\a.jpg)
param([string]$what,[string]$a,[string]$b,[string]$c="4",[string]$n="a")
$d='C:\Users\matvo\Documents\Claude Game\vfx-models\class-vfx\round2b-src'; Set-Location $d
if ($what -eq 'tex') { & 'C:\Users\matvo\Documents\Claude Game\tools\heavy.ps1' light "$d\$a" $b }
if ($what -eq 'view') { python "$d\texview.py" $a '1,1,1' $b }
if ($what -in 'export','all') { & "$d\r.ps1" $a export; python "$d\count.py" $a }
if ($what -in 'stills','all') { Remove-Item "$d\out\$a-$n" -Recurse -Confirm:$false -ErrorAction SilentlyContinue; & "$d\r.ps1" $a render "name=$n" pct=50 spp=10 "frames=$b"; python "$d\sheet.py" $a $n "out/$n.jpg" $c 480 }
