param(
    [Parameter(Mandatory = $true)][ValidateSet("Leaf", "Sand", "Mist")][string]$Village,
    [Parameter(Mandatory = $true)][long]$StartMs,
    [Parameter(Mandatory = $true)][int]$First,
    [Parameter(Mandatory = $true)][int]$Count,
    [double]$IntervalSec = 1.1,
    [int]$Width = 640,
    [string]$Out = "world-art\inspect-2026-12-23"
)
# Photo round: takes one picture per view while tools/shoot.luau moves the camera on the same clock. No model looks along.
# Then makes sheets of 3 x 4 pictures: <Out>\<Village>\sheets\<first>-<last>.jpg. The label is in the picture itself.
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class KuraiCap {
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
    [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
}
"@
[void][KuraiCap]::SetProcessDPIAware()
$proc = Get-Process RobloxStudioBeta -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -like "$Village Village*" } | Select-Object -First 1
if (-not $proc) { throw "no Studio window for $Village" }
$h = $proc.MainWindowHandle
$dir = Join-Path $Out $Village; $sheets = Join-Path $dir "sheets"
New-Item -ItemType Directory -Force $sheets | Out-Null
$jpeg = [Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq "image/jpeg"
$ep = New-Object Drawing.Imaging.EncoderParameters 1
$ep.Param[0] = New-Object Drawing.Imaging.EncoderParameter([Drawing.Imaging.Encoder]::Quality, [long]78)
$files = @(); $late = 0
for ($i = 0; $i -lt $Count; $i++) {
    $due = $StartMs + [long](($i + 0.75) * $IntervalSec * 1000)
    $wait = $due - [DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()
    if ($wait -gt 0) { Start-Sleep -Milliseconds $wait } elseif ($wait -lt -300) { $late++; continue }
    $r = New-Object KuraiCap+RECT; [void][KuraiCap]::GetWindowRect($h, [ref]$r)
    $full = New-Object Drawing.Bitmap ($r.Right - $r.Left), ($r.Bottom - $r.Top)
    $g = [Drawing.Graphics]::FromImage($full); $hdc = $g.GetHdc()
    [void][KuraiCap]::PrintWindow($h, $hdc, 2); $g.ReleaseHdc($hdc); $g.Dispose()
    $f = Join-Path $dir ("{0:D4}.jpg" -f ($First + $i))
    # only the view itself: without ribbon and command bar
    $cut = New-Object Drawing.Rectangle 0, ([int]($full.Height * 0.163)), $full.Width, ([int]($full.Height * 0.755))
    $hgt = [int]($Width * $cut.Height / $cut.Width)
    $small = New-Object Drawing.Bitmap $Width, $hgt; $g = [Drawing.Graphics]::FromImage($small); $g.InterpolationMode = 'HighQualityBicubic'
    $g.DrawImage($full, (New-Object Drawing.Rectangle 0, 0, $Width, $hgt), $cut, [Drawing.GraphicsUnit]::Pixel); $g.Dispose(); $full.Dispose()
    $small.Save($f, $jpeg, $ep); $small.Dispose(); $files += $f
}
for ($s = 0; $s -lt $files.Count; $s += 12) {
    $set = $files[$s..([Math]::Min($s + 11, $files.Count - 1))]
    $one = [Drawing.Image]::FromFile((Resolve-Path $set[0])); $w = 500; $t = [int]($w * $one.Height / $one.Width); $one.Dispose()
    $sheet = New-Object Drawing.Bitmap ($w * 3), ($t * 4); $g = [Drawing.Graphics]::FromImage($sheet); $g.InterpolationMode = 'HighQualityBicubic'
    for ($k = 0; $k -lt $set.Count; $k++) { $img = [Drawing.Image]::FromFile((Resolve-Path $set[$k])); $g.DrawImage($img, ($k % 3) * $w, [Math]::Floor($k / 3) * $t, $w, $t); $img.Dispose() }
    $g.Dispose()
    $name = "{0}-{1}.jpg" -f [IO.Path]::GetFileNameWithoutExtension($set[0]), [IO.Path]::GetFileNameWithoutExtension($set[-1])
    $sheet.Save((Join-Path $sheets $name), $jpeg, $ep); $sheet.Dispose()
}
"$Village $First-$($First + $Count - 1): $($files.Count) pictures, $late too late"
