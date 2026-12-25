# Works through the render list, one job at a time, so no agent has to wait for a render.
# A job = one file tools\renders\<HHmm>-<agent>-<name>.json : {"kind":"blender|python","script":"full path","log":"full path","args":["..."],"makes":"full path of the result"}
# Result: the file moves to tools\renders\done with .ok or .failed behind the name; one line in done\log.txt. A file named stop in the folder ends the runner.
$dir = "$PSScriptRoot\renders"; $done = "$dir\done"
$one = New-Object Threading.Mutex($false, 'KuraiRenderList'); try { if (-not $one.WaitOne(0)) { 'Already running.'; exit } } catch [Threading.AbandonedMutexException] {}
while (-not (Test-Path "$dir\stop")) {
  $j = Get-ChildItem "$dir\*.json" -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -lt (Get-Date).AddSeconds(-3) } | Sort-Object LastWriteTime | Select-Object -First 1
  if (-not $j) { Start-Sleep 5; continue }
  $t = Get-Date; $r = 'failed'; $why = ''
  try {
    $q = [IO.File]::ReadAllText($j.FullName) | ConvertFrom-Json
    if ($q.kind -notin 'blender', 'python' -or -not (Test-Path $q.script)) { throw 'kind or script wrong' }
    $a = @($q.kind, $q.script); if ($q.kind -eq 'blender') { $a += $q.log }; $a += @($q.args | Where-Object { $_ -ne $null })
    $line = "-NoProfile -ExecutionPolicy Bypass -File `"$PSScriptRoot\heavy.ps1`" " + (($a | ForEach-Object { '"' + $_ + '"' }) -join ' ')
    $p = Start-Process powershell -ArgumentList $line -PassThru -WindowStyle Hidden -RedirectStandardOutput "$done\$($j.BaseName).out.txt" -RedirectStandardError "$done\$($j.BaseName).err.txt"; $null = $p.Handle
    if (-not $p.WaitForExit(1500000)) { & taskkill /PID $p.Id /T /F | Out-Null; throw 'longer than 25 minutes, stopped' }
    if ($p.ExitCode -ne 0) { throw "exit $($p.ExitCode)" }
    if ($q.makes -and -not (Test-Path $q.makes)) { throw 'result file missing' }
    $r = 'ok'
  } catch { $why = "$_" }
  Move-Item $j.FullName "$done\$($j.Name).$r" -Force
  "$($t.ToString('HH:mm')) $($j.BaseName) $r $([math]::Round(((Get-Date) - $t).TotalMinutes, 1)) min $why" | Out-File "$done\log.txt" -Append -Encoding utf8
}
