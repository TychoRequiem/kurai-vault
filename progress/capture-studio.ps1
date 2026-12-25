param(
    [Parameter(Mandatory = $true)][string]$OutFile,
    [string]$TitleMatch = "Kurai"
)
# Saves a PNG of the Roblox Studio window whose title contains $TitleMatch.
# Uses PrintWindow, so the window does not have to be in front.
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class StudioCap {
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
    [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
}
"@
$proc = Get-Process -Name "RobloxStudioBeta" -ErrorAction SilentlyContinue |
    Where-Object { $_.MainWindowTitle -like "*$TitleMatch*" } | Select-Object -First 1
if (-not $proc) { throw "No Roblox Studio window with '$TitleMatch' in its title" }
$h = $proc.MainWindowHandle
if ([StudioCap]::IsIconic($h)) { throw "Studio window is minimized" }
$r = New-Object StudioCap+RECT
[void][StudioCap]::GetWindowRect($h, [ref]$r)
$w = $r.Right - $r.Left; $hgt = $r.Bottom - $r.Top
$bmp = New-Object System.Drawing.Bitmap $w, $hgt
$g = [System.Drawing.Graphics]::FromImage($bmp)
$hdc = $g.GetHdc()
[void][StudioCap]::PrintWindow($h, $hdc, 2)   # 2 = PW_RENDERFULLCONTENT (needed for the 3D viewport)
$g.ReleaseHdc($hdc); $g.Dispose()
$dir = Split-Path -Parent $OutFile
if ($dir -and -not (Test-Path $dir)) { New-Item -ItemType Directory -Force $dir | Out-Null }
$bmp.Save($OutFile, [System.Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()
Write-Output "saved $OutFile ($w x $hgt)"
