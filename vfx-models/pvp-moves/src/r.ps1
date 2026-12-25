# r.ps1 <script without .py> [args]: one Blender job; waits for tools\blender-render.lock, takes it, gives it back right after
param([string]$sk,[Parameter(ValueFromRemainingArguments)][string[]]$rest)
$d=$PSScriptRoot; $log="$d\out\$sk.log"; Remove-Item $log,"$log.err" -ErrorAction SilentlyContinue
$T='C:\Users\matvo\Documents\Claude Game\tools'; $lock="$T\blender-render.lock"; $end=(Get-Date).AddMinutes(9); $o='no turn'; $mine=$false
while (-not $mine -and (Get-Date) -lt $end) {
  $l=Get-Item $lock -ErrorAction SilentlyContinue; $b=Get-Process blender -ErrorAction SilentlyContinue
  if ($l -and -not $b -and $l.LastWriteTime -lt (Get-Date).AddMinutes(-30)) { Remove-Item $lock }
  if ($b) { Start-Sleep 2; continue }
  try { $s=[IO.File]::Open($lock,'CreateNew'); $q=[Text.Encoding]::UTF8.GetBytes("Helper P $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $sk"); $s.Write($q,0,$q.Length); $s.Close(); $mine=$true } catch { Start-Sleep 2 }
}
if ($mine) { try { $o = powershell -NoProfile -ExecutionPolicy Bypass -File "$T\heavy.ps1" blender "$d\$sk.py" $log @rest } finally { Remove-Item $lock -ErrorAction SilentlyContinue } }
"$sk $o"; Get-Content $log,"$log.err" -ErrorAction SilentlyContinue | Select-String 'DONE|Error|line \d+' | Select-Object -Last 10 | ForEach-Object { $_.Line }
