# Runs Blender when there is room: at most 3 at the same time and at least 1.2 GB of free memory. Waits its turn.
#   & tools\blender-slot.ps1 -b file.blend --python script.py '::' extra arguments
# Write '::' where Blender wants -- (PowerShell swallows a bare --).
# Use this instead of calling blender.exe yourself, so several helpers can model at once. No param block: all arguments go to Blender.
$exe = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
$line = ($args | ForEach-Object { $a = [string]$_; if ($a -eq '::') { '--' } elseif ($a -match '[\s"]') { '"' + ($a -replace '"', '\"') + '"' } else { $a } }) -join ' '
$gate = New-Object Threading.Mutex($false, 'KuraiBlenderSlot')
$end = (Get-Date).AddMinutes(25)
try { [void]$gate.WaitOne([TimeSpan]::FromMinutes(25)) } catch [Threading.AbandonedMutexException] { }
try {
	while ((Get-Date) -lt $end) {
		$free = (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB
		if (@(Get-Process blender -ErrorAction SilentlyContinue).Count -lt 3 -and $free -gt 1.2) { break }
		Start-Sleep 3
	}
	$p = Start-Process -FilePath $exe -ArgumentList $line -NoNewWindow -PassThru
	$null = $p.Handle
	try { $p.PriorityClass = 'BelowNormal' } catch { }
	Start-Sleep 4
} finally { $gate.ReleaseMutex() }
$p.WaitForExit()
exit $p.ExitCode
