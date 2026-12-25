# r.ps1 <skill> <mode> [args]: one Blender job through the shared queue; waits while another Blender runs; prints only the lines that matter
param([string]$sk,[string]$mode,[Parameter(ValueFromRemainingArguments)][string[]]$rest)
$d=$PSScriptRoot; $log="$d\out\$sk-$mode.log"; Remove-Item $log,"$log.err" -ErrorAction SilentlyContinue
$tools='C:\Users\matvo\Documents\Claude Game\tools\heavy.ps1'; $end=(Get-Date).AddMinutes(40)
do {
  while ((Get-Process blender -ErrorAction SilentlyContinue) -and (Get-Date) -lt $end) { Start-Sleep 3 }
  $o = powershell -NoProfile -ExecutionPolicy Bypass -File $tools blender "$d\$sk.py" $log "mode=$mode" @rest
} while (($o -match 'Another Blender') -and (Get-Date) -lt $end)
"$sk $mode $o"
Get-Content $log,"$log.err" -ErrorAction SilentlyContinue | Select-String 'RENDERED|Error|line \d+' | Select-Object -Last 10 | ForEach-Object { $_.Line }
