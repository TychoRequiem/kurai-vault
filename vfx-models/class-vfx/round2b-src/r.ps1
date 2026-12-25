# r.ps1 <skill> <mode> [args]: one Blender job; takes tools\blender-render.lock first, gives it back right after
param([string]$sk,[string]$mode,[Parameter(ValueFromRemainingArguments)][string[]]$rest)
$d=$PSScriptRoot; $log="$d\out\$sk-$mode.log"; Remove-Item $log,"$log.err" -ErrorAction SilentlyContinue
$T='C:\Users\matvo\Documents\Claude Game\tools'; $lock="$T\blender-render.lock"; $end=(Get-Date).AddMinutes(45); $o='no turn'
do {
  $mine=$false
  while (-not $mine -and (Get-Date) -lt $end) {
    if (Get-Process blender -ErrorAction SilentlyContinue) { Start-Sleep 2; continue }
    $l=Get-Item $lock -ErrorAction SilentlyContinue
    if ($l -and (((Get-Content $lock -ErrorAction SilentlyContinue) -match 'Helper M ') -or $l.LastWriteTime -lt (Get-Date).AddMinutes(-30))) { Remove-Item $lock -ErrorAction SilentlyContinue }
    try { $s=[IO.File]::Open($lock,'CreateNew'); $b=[Text.Encoding]::UTF8.GetBytes("Helper M $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $sk $mode"); $s.Write($b,0,$b.Length); $s.Close(); $mine=$true } catch { Start-Sleep 2 }
  }
  if ($mine) { try { $o = powershell -NoProfile -ExecutionPolicy Bypass -File "$T\heavy.ps1" blender "$d\$sk.py" $log "mode=$mode" @rest } finally { Remove-Item $lock -ErrorAction SilentlyContinue } }
} while (($o -match 'Another Blender') -and (Get-Date) -lt $end)
"$sk $mode $o"
Get-Content $log,"$log.err" -ErrorAction SilentlyContinue | Select-String 'RENDERED|Error|line \d+' | Select-Object -Last 10 | ForEach-Object { $_.Line }

