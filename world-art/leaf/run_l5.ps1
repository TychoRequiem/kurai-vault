# waits (max ~8 min) until no other Blender runs, then starts leaves5.py. Usage: run_l4.ps1 <prev|export> [names]
$d='C:\Users\matvo\Documents\Claude Game\world-art\leaf'
$end=(Get-Date).AddSeconds(480)
do {
  while ((Get-Process blender -ErrorAction SilentlyContinue) -and (Get-Date) -lt $end) { Start-Sleep -Seconds 4 }
  & 'C:\Users\matvo\Documents\Claude Game\tools\gentle_blender.ps1' "$d\leaves5.py" "$d\l5.log" @args
  $c=$LASTEXITCODE
} while ($c -eq 2 -and (Get-Date) -lt $end)
if ($c -ne 2) { Select-String "$d\l5.log","$d\l5.log.err" -Pattern 'TRI|CLEAR|Error|line|KB' | ForEach-Object { $_.Line } }
