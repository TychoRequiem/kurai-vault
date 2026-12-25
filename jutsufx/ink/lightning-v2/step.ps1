# step.ps1 -Dir <folder> -Seconds <n> : films a Studio window in turns with film.luau: a picture is taken only in the first 150 ms of every period (ms) (the test stands still then), so filming never slows the particles down.
param([string]$Title="Kurai",[string]$Dir,[int]$Seconds=60,[int]$Period=500)
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public class PW { [StructLayout(LayoutKind.Sequential)] public struct R { public int l,t,r,b; }
[DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out R r);
[DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint f); }
"@
New-Item -ItemType Directory -Force $Dir | Out-Null
$h=(Get-Process RobloxStudioBeta | Where-Object { $_.MainWindowTitle -like "$Title*" } | Select-Object -First 1).MainWindowHandle
$q=New-Object PW+R; [void][PW]::GetWindowRect($h,[ref]$q); $b=New-Object Drawing.Bitmap ($q.r-$q.l),($q.b-$q.t)
$end=(Get-Date).AddSeconds($Seconds)
while((Get-Date) -lt $end){
	$t=[DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds(); $w=$Period-($t % $Period)+45; [Threading.Thread]::Sleep([int]$w)
	$t=[DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds(); $g=[Drawing.Graphics]::FromImage($b); $dc=$g.GetHdc(); [void][PW]::PrintWindow($h,$dc,2); $g.ReleaseHdc($dc); $g.Dispose(); $b.Save("$Dir\$t.jpg",[Drawing.Imaging.ImageFormat]::Jpeg)
}
