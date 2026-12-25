# r.ps1 <skill> <mode> [args]: one Blender job; takes tools\blender-render.lock (shared with the other helper) and gives it back
param([string]$sk,[string]$mode,[Parameter(ValueFromRemainingArguments)][string[]]$rest)
$d=$PSScriptRoot; $log="$d\out\$sk-$mode.log"; Remove-Item $log,"$log.err" -ErrorAction SilentlyContinue
$T='C:\Users\matvo\Documents\Claude Game\tools'; $lock="$T\blender-render.lock"; $end=(Get-Date).AddMinutes(9); $mine=$false
while (-not $mine -and (Get-Date) -lt $end) {
  $bl=Get-Process blender -ErrorAction SilentlyContinue
  if (-not $bl) {
    $old=Get-Item $lock -ErrorAction SilentlyContinue
    if ($old -and $old.LastWriteTime.Year -gt 2000 -and ((Get-Date)-$old.LastWriteTime).TotalMinutes -gt 30) { Remove-Item $lock }
    try { New-Item -ItemType File $lock -Value "Helper H $(Get-Date -Format 'HH:mm:ss') $sk $mode" -ErrorAction Stop | Out-Null; $mine=$true } catch {}
  }
  if (-not $mine) { Start-Sleep 3 }
}
if (-not $mine) { "lock busy: $(Get-Content $lock -ErrorAction SilentlyContinue)"; exit 3 }
try { $o = powershell -NoProfile -ExecutionPolicy Bypass -File "$T\heavy.ps1" blender "$d\$sk.py" $log "mode=$mode" @rest } finally { Remove-Item $lock -ErrorAction SilentlyContinue }
"$sk $mode $o"
Get-Content $log,"$log.err" -ErrorAction SilentlyContinue | Select-String 'RENDERED|Error|line \d+' | Select-Object -Last 10 | ForEach-Object { $_.Line }
