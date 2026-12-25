# shot_4344.ps1 m43a,m43b : one picture per look file (look_<name>.json -> checks\<name>.jpg), waits its turn for Blender
param([string[]]$Looks)
$W = 'C:\Users\matvo\Documents\Claude Game\world-art\clothing'
foreach ($l in $Looks) { & 'C:\Users\matvo\Documents\Claude Game\tools\blender-slot.ps1' -b --python "$W\src\look_4344.py" '::' "$W\checks\$l.jpg" "$W\src\look_$l.json" | Select-String 'TRIS|DONE|Error|line ' | % { "$_" } }