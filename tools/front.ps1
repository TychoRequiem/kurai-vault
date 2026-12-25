param([string]$Title)
Add-Type @"
using System; using System.Runtime.InteropServices;
public class Fg { [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow(); [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p); [DllImport("user32.dll")] public static extern bool ShowWindowAsync(IntPtr h, int n); [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h); }
"@
$p = Get-Process RobloxStudioBeta | Where-Object { $_.MainWindowTitle -like "$Title*" } | Select-Object -First 1
[void][Fg]::ShowWindowAsync($p.MainWindowHandle, 3); Start-Sleep -Milliseconds 900
[void](New-Object -ComObject WScript.Shell).AppActivate($p.Id); Start-Sleep -Milliseconds 900
$id = [uint32]0; [void][Fg]::GetWindowThreadProcessId([Fg]::GetForegroundWindow(), [ref]$id)
"want $($p.Id) $($p.MainWindowTitle) | front $id | ok $($id -eq $p.Id -and -not [Fg]::IsIconic($p.MainWindowHandle))"