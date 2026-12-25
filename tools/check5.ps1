# Agent check, every 5 minutes (Claude). Short output on purpose.
$env:PYTHONIOENCODING='utf-8'; Set-Location (Split-Path $PSScriptRoot)
python tools\agent_check.py | ForEach-Object { $_.Substring(0,[Math]::Min(125,$_.Length)) }
$n=Get-Date; $w=@('2026-12-23 02:00','2026-12-23 07:00','2026-12-23 12:00','2026-12-23 17:00','2026-12-23 22:00') | ForEach-Object {[datetime]$_}
$s=$w | Where-Object { $_ -le $n } | Select-Object -Last 1
if($s){ "usage line now: $([math]::Round([Math]::Min(94,8+0.287*($n-$s).TotalMinutes),1)) (window since $($s.ToString('HH:mm')))" }
$o=Get-CimInstance Win32_OperatingSystem
"$($n.ToString('HH:mm')) free $([math]::Round($o.FreePhysicalMemory/1MB,2)) GB, room $([math]::Round($o.FreeVirtualMemory/1MB,1)) GB, renders waiting $(@(Get-ChildItem tools\renders\*.json -ErrorAction SilentlyContinue).Count), playtest lock: $(Get-Content tools\playtest.lock -ErrorAction SilentlyContinue)"
Get-Content tools\renders\done\log.txt -Tail 25 | Where-Object { $_ -notmatch ' ok ' } | Select-Object -Last 3 | ForEach-Object { 'render not ok: '+$_ }
# Studio does not draw its 3D view in a minimised window (Mist was black for half an hour): restore it without focus
Add-Type -Name Win -Namespace Chk -MemberDefinition '[DllImport("user32.dll")] public static extern bool IsIconic(System.IntPtr h); [DllImport("user32.dll")] public static extern bool ShowWindow(System.IntPtr h,int c);'
Get-Process RobloxStudioBeta -ErrorAction SilentlyContinue | Where-Object { [Chk.Win]::IsIconic($_.MainWindowHandle) } | ForEach-Object { [void][Chk.Win]::ShowWindow($_.MainWindowHandle,4); "was minimised, restored: $($_.MainWindowTitle)" }
