# Picture of a Studio window without bringing it to the front. Shows floating names, which the MCP screen_capture leaves out.
# winshot.ps1 -Title "Sand Village" -Out C:\...\shot.png [-Delay ms]
param([string]$Title, [string]$Out, [int]$Delay = 0)
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public class PW { [StructLayout(LayoutKind.Sequential)] public struct R { public int l,t,r,b; }
[DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out R r);
[DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint f);
[DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h); }
"@
$p = Get-Process RobloxStudioBeta | Where-Object { $_.MainWindowTitle -like "$Title*" } | Select-Object -First 1
if (-not $p -or [PW]::IsIconic($p.MainWindowHandle)) { "no window or minimised"; exit 1 }
Start-Sleep -Milliseconds $Delay
$r = New-Object PW+R; [void][PW]::GetWindowRect($p.MainWindowHandle, [ref]$r)
$b = New-Object Drawing.Bitmap ($r.r - $r.l), ($r.b - $r.t); $g = [Drawing.Graphics]::FromImage($b)
$dc = $g.GetHdc(); $ok = [PW]::PrintWindow($p.MainWindowHandle, $dc, 2); $g.ReleaseHdc($dc); $g.Dispose()
$b.Save($Out); "$ok $($b.Width)x$($b.Height)"; $b.Dispose()
