# run_wait.ps1 <log> <script.py> <args...> : waits (max 9 min) for a free Blender slot, then runs the script
param([string]$Log,[string]$Script,[Parameter(ValueFromRemainingArguments)][string[]]$Rest)
$d='C:\Users\matvo\Documents\Claude Game\world-art\leaf'; $end=(Get-Date).AddSeconds(540)
do { while((Get-Process blender -ErrorAction SilentlyContinue) -and (Get-Date) -lt $end){Start-Sleep -Milliseconds 700}
 & 'C:\Users\matvo\Documents\Claude Game\tools\gentle_blender.ps1' "$d\$Script" "$d\$Log" @Rest; $c=$LASTEXITCODE } while($c -eq 2 -and (Get-Date) -lt $end)
Select-String "$d\$Log","$d\$Log.err" -Pattern 'TRI|EXPORT|Error|line \d|picture' | ForEach-Object { $_.Line.Substring(0,[Math]::Min(230,$_.Line.Length)) }
