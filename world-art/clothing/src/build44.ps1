# build44.ps1 [-Paint "paint cloth"] [-Z] : builds Leaf 44 (leaf_44hd.py), small maps, one Blender picture (d44.jpg, or d44z.jpg = close by)
param([string]$Paint = '', [switch]$Z)
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'; Set-Location "$W\src"
if ($Paint) { & .\hd.ps1 -Py leaf_44hd.py -A $Paint -Small v44, s44 } else { & .\hd.ps1 -Py leaf_44hd.py -A 'x' }
if ($Z) { & .\hd.ps1 -Look look44z.json -Out d44z.jpg -V look44.py } else { & .\hd.ps1 -Look look44.json -Out d44.jpg -V look44.py }
