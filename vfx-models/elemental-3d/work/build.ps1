$w='C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d'
python "$w\models\make_rocks.py"
$sc='C:\Users\matvo\tools\sculta\bin\sculta.exe'
foreach($n in 'earth_rocks','earth_fragments','earth_preview'){ & $sc eval --scene --out "$w\work\$n.glb" --render "$w\work\$n.png" --view iso --size 1100 "$w\models\$n.sculta" | Out-File "$w\work\$n.log"; Get-Content "$w\work\$n.log" -TotalCount 1; (Select-String -Path "$w\work\$n.log" -Pattern 'WT=(?!ok)|NM=[1-9]|error|warn').Count }
