param([Parameter(ValueFromRemainingArguments)][string[]]$a)
$l="$env:TEMP\acc_$($a[0]).log"; for($i=0;$i -lt 30;$i++){ $o=powershell -NoProfile -ExecutionPolicy Bypass -File "C:\Users\matvo\Documents\Claude Game\tools\heavy.ps1" blender "C:\Users\matvo\Documents\Claude Game\world-art\accessories\src\fine.py" $l @a; if("$o" -notmatch 'Another'){break}; Start-Sleep 15 }
$o; Select-String 'DRY|SET|seconds|PREVIEW|Error|color|line \d' $l | % Line | select -Last 90; Get-Content "$l.err" -Tail 12 -ea 0


