# Runs ONE Blender in the background without slowing the computer: idle priority, 10 of the 16 processor threads, never two at once.
# powershell -File gentle_blender.ps1 <script.py> <log file> [script arguments]
param([Parameter(Mandatory)][string]$Script, [Parameter(Mandatory)][string]$Log, [Parameter(ValueFromRemainingArguments)][string[]]$Rest)
if (Get-Process blender -ErrorAction SilentlyContinue) { "Another Blender is running; not starting a second one."; exit 2 }
$env:GENTLE = '1'; $env:OMP_NUM_THREADS = '2'; $env:OPENBLAS_NUM_THREADS = '2'
$a = "-b -t 10 --python-exit-code 1 --python `"$Script`" -- " + ($Rest -join ' ')
$p = Start-Process "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -ArgumentList $a -PassThru -WindowStyle Hidden -RedirectStandardOutput $Log -RedirectStandardError "$Log.err" -WorkingDirectory (Split-Path $Script)
$null = $p.Handle
$p.PriorityClass = 'Idle'; $p.ProcessorAffinity = 0xFFF0
$p.WaitForExit(); "exit $($p.ExitCode)"; exit $p.ExitCode
