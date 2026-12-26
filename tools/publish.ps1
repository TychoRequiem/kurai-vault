# Publishes the place that is open in the only Studio, without taking the mouse, the keyboard or the front window (messages go to Studio's own windows). Only on the owner's order.
# publish.ps1 -Title "Leaf" [-Look]     -Look only opens the menu, saves a picture of it and closes it. Proof: publishType=1 and "Add publish notes to vNN" in Studio's log.
param([Parameter(Mandatory)][string]$Title,[switch]$Look,[string]$Out="$env:TEMP\kurai-menu.png")
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices;
public class Pb { [StructLayout(LayoutKind.Sequential)] public struct R { public int l,t,r,b; } public delegate bool E(IntPtr h, IntPtr l);
[DllImport("user32.dll")] public static extern bool SetProcessDPIAware(); [DllImport("user32.dll")] public static extern bool EnumWindows(E e, IntPtr l); [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p); [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h); [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out R r); [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, uint m, IntPtr w, IntPtr l); [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint f); [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
public static List<IntPtr> Of(uint pid){ var o=new List<IntPtr>(); EnumWindows((h,l)=>{ uint p; GetWindowThreadProcessId(h,out p); if(p==pid && IsWindowVisible(h)) o.Add(h); return true; },IntPtr.Zero); return o; }
public static void Click(IntPtr h,int x,int y){ IntPtr l=(IntPtr)((y<<16)|(x&0xffff)); PostMessage(h,0x200,IntPtr.Zero,l); System.Threading.Thread.Sleep(120); PostMessage(h,0x201,(IntPtr)1,l); System.Threading.Thread.Sleep(60); PostMessage(h,0x202,IntPtr.Zero,l); } }
"@
[void][Pb]::SetProcessDPIAware()
$st = Get-Process RobloxStudioBeta; if (@($st).Count -ne 1 -or $st.MainWindowTitle -notlike "*$Title*") { "wrong window: $($st.MainWindowTitle)"; exit 1 }
$m = $st.MainWindowHandle; if ([Pb]::IsIconic($m)) { 'Studio is minimised'; exit 1 }
$before = [Pb]::Of([uint32]$st.Id); $new = $null
foreach ($try in 1..6) {
	[Pb]::Click($m, 57, 24)
	foreach ($n in 1..12) { Start-Sleep -Milliseconds 80; $new = [Pb]::Of([uint32]$st.Id) | Where-Object { $before -notcontains $_ }; if ($new) { break } }
	if ($new) { Start-Sleep -Milliseconds 900; if ([Pb]::Of([uint32]$st.Id) -contains @($new)[0]) { break } else { $new = $null } }
	Start-Sleep -Milliseconds 600
}
if (-not $new) { 'menu did not open'; exit 1 }
$h = @($new)[0]; $r = New-Object Pb+R; [void][Pb]::GetWindowRect($h,[ref]$r); "menu $($r.l),$($r.t) $($r.r-$r.l)x$($r.b-$r.t)"
$b = New-Object Drawing.Bitmap ($r.r-$r.l),($r.b-$r.t); $g=[Drawing.Graphics]::FromImage($b); $dc=$g.GetHdc(); [void][Pb]::PrintWindow($h,$dc,2); $g.ReleaseHdc($dc); $b.Save($Out)
if ($Look) { [void][Pb]::PostMessage($h,0x100,[IntPtr]0x1B,[IntPtr]0); 'looked, closed'; exit 0 }
$log = Get-ChildItem "$env:LOCALAPPDATA\Roblox\logs" -Filter *Studio* | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$was = @(Select-String -Path $log.FullName -Pattern 'publishType=1').Count
[Pb]::Click($h, 65-$r.l, 394-$r.t)
foreach ($n in 1..20) { Start-Sleep 1; if (@(Select-String -Path $log.FullName -Pattern 'publishType=1').Count -gt $was) { Start-Sleep 12; 'PUBLISHED'; break } }
if (@(Select-String -Path $log.FullName -Pattern 'publishType=1').Count -le $was) { 'NOT PUBLISHED: the click on Publish did not arrive; run again' }
$log = Get-ChildItem "$env:LOCALAPPDATA\Roblox\logs" -Filter *Studio* | Sort-Object LastWriteTime -Descending | Select-Object -First 1
Select-String -Path $log.FullName -Pattern 'publishType|Add publish notes|Publish (succeeded|failed)' | Select-Object -Last 4 | ForEach-Object { $_.Line.Substring(0,[Math]::Min(200,$_.Line.Length)) }
"now $((Get-Date).ToUniversalTime().ToString('HH:mm:ss'))"
