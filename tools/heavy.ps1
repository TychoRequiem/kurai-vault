# Runs ONE heavy job at a time on this PC: waits for its turn and for enough free memory, then runs it at idle priority.
# powershell -NoProfile -ExecutionPolicy Bypass -File tools\heavy.ps1 python <script.py> [arguments]
# powershell -NoProfile -ExecutionPolicy Bypass -File tools\heavy.ps1 blender <script.py> <log file> [arguments]
# powershell -NoProfile -ExecutionPolicy Bypass -File tools\heavy.ps1 light <script.py> [arguments]   (own lane: cutting clips, contact sheets, crops; under 400 MB)
param([Parameter(Mandatory)][ValidateSet('python','blender','light')][string]$Kind, [Parameter(ValueFromRemainingArguments)][string[]]$Rest)
$m = New-Object Threading.Mutex($false, $(if ($Kind -eq 'light') { 'KuraiLightJob' } else { 'KuraiHeavyJob' })); $got = $false
try {
  try { $got = $m.WaitOne([TimeSpan]::FromMinutes(25)) } catch [Threading.AbandonedMutexException] { $got = $true }
  if (-not $got) { 'Queue still busy after 25 minutes; try again later.'; exit 3 }
  # total room (memory + page file) decides; low free memory alone only delays the start by 45 seconds at most
  $end = (Get-Date).AddMinutes(10); $soon = (Get-Date).AddSeconds(45)
  while ((Get-Date) -lt $end) {
    $o = Get-CimInstance Win32_OperatingSystem
    $room = $o.FreeVirtualMemory / 1MB -ge $(if ($Kind -eq 'light') { 1.5 } else { 3 })
    if ($room -and ($o.FreePhysicalMemory / 1MB -ge 0.3 -or (Get-Date) -ge $soon)) { break }
    Start-Sleep 5
  }
  [Diagnostics.Process]::GetCurrentProcess().PriorityClass = 'Idle'
  if ($Kind -ne 'blender') { $env:OMP_NUM_THREADS = '2'; $env:OPENBLAS_NUM_THREADS = '2'; & python @Rest }
  else { & powershell -NoProfile -ExecutionPolicy Bypass -File "$PSScriptRoot\gentle_blender.ps1" @Rest }
  $code = $LASTEXITCODE
} finally { if ($got) { $m.ReleaseMutex() } }
exit $code