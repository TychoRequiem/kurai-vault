param([string]$s,[string]$tag,[Parameter(ValueFromRemainingArguments)][string[]]$r)
for($i=0;$i -lt 60;$i++){ $o=powershell -File "C:\Users\matvo\Documents\Claude Game\tools\gentle_blender.ps1" "C:\Users\matvo\Documents\Claude Game\world-art\clothing\src\$s" "$env:TEMP\cl_$tag.log" @r; if("$o" -notmatch "Another"){break}; Start-Sleep 20 }
$o; Select-String "DONE|Error" "$env:TEMP\cl_$tag.log" | ForEach-Object Line; Get-Content "$env:TEMP\cl_$tag.log.err" -Tail 6
