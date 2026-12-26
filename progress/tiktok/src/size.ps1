# size.ps1 -W 1595 -H 2210 | -Restore : sets the size of the Leaf Studio window (also larger than the screen), or maximises it again
param([int]$W,[int]$H,[int]$X=0,[int]$Y=0,[switch]$Restore)
Add-Type @"
using System; using System.Runtime.InteropServices;
public class WS { [StructLayout(LayoutKind.Sequential)] public struct R { public int l,t,r,b; }
[DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out R r);
[DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
[DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr a, int x,int y,int w,int hh,uint f); }
"@
$p=@(Get-Process RobloxStudioBeta | Where-Object { $_.MainWindowTitle -like 'Leaf Village*' })
if($p.Count -ne 1){ "need exactly one Leaf window"; exit 1 }
$h1=$p[0].MainWindowHandle
if($Restore){ [void][WS]::ShowWindow($h1,3) } else { [void][WS]::ShowWindow($h1,4); Start-Sleep -Milliseconds 400; [void][WS]::SetWindowPos($h1,[IntPtr]::Zero,$X,$Y,$W,$H,0x0400 -bor 0x0010 -bor 0x0004) }
Start-Sleep 2; $q=New-Object WS+R; [void][WS]::GetWindowRect($h1,[ref]$q); "hwnd $h1  $($q.l),$($q.t) $($q.r-$q.l)x$($q.b-$q.t)"
