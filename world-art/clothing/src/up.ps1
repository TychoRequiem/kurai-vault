# up.ps1 <tag> <set> [...] : copies the four 1k maps of each set (and templates given as t:<name>) into Studio's content folder as <tag>_<set>_<c|n|r|m>.png; upload with CreateEditableImageAsync + CreateAssetAsync. A new tag each time: Studio caches names
param([string]$Tag, [Parameter(ValueFromRemainingArguments)][string[]]$Sets)
$W = "C:\Users\matvo\Documents\Claude Game\world-art\clothing"; $c = (Split-Path ((Get-Process RobloxStudioBeta | Select-Object -First 1).Path)) + '\content\n2r\tex'; New-Item -ItemType Directory -Force $c | Out-Null
foreach ($s in $Sets) { if ($s -like 't:*') { $n = $s.Substring(2); Copy-Item "$W\templates\game\$n.png" "$c\${Tag}_$n.png" } else { foreach ($k in 'color_game', 'normal', 'rough', 'metal') { Copy-Item "$W\models\hq_${s}_${k}_1k.png" "$c\${Tag}_${s}_$($k[0]).png" } } }
Get-ChildItem "$c\${Tag}_*" | Select-Object -ExpandProperty Name
