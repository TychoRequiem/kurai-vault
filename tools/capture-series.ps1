param(
    [Parameter(Mandatory = $true)][string]$OutDir,
    [Parameter(Mandatory = $true)][string]$Names,      # view names separated by ";" in the order Studio shows them
    [Parameter(Mandatory = $true)][long]$StartMs,      # unix ms when Studio shows view 1 (same clock as Luau DateTime.now())
    [double]$IntervalSec = 3,
    [int]$Width = 640,
    [int]$Quality = 45,
    [string]$Crop = "0,155,1428,800",                   # viewport area of the Studio window: x,y,w,h
    [string]$TitleMatch = "Kurai",
    [int]$SheetTile = 480                               # width of one tile in the 2x2 contact sheets
)
# Captures one low-res JPEG per view while a Luau loop in Studio moves the camera on the same schedule,
# then builds 2x2 contact sheets (labelled) for a reviewer agent. No model looks at anything here.
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class StudioCap2 {
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
}
"@
$proc = Get-Process -Name "RobloxStudioBeta" -ErrorAction SilentlyContinue |
    Where-Object { $_.MainWindowTitle -like "*$TitleMatch*" } | Select-Object -First 1
if (-not $proc) { throw "No Roblox Studio window with '$TitleMatch' in its title" }
$h = $proc.MainWindowHandle
New-Item -ItemType Directory -Force $OutDir | Out-Null

$jpeg = [Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq "image/jpeg"
$ep = New-Object Drawing.Imaging.EncoderParameters 1
$ep.Param[0] = New-Object Drawing.Imaging.EncoderParameter([Drawing.Imaging.Encoder]::Quality, [long]$Quality)
$c = $Crop.Split(",") | ForEach-Object { [int]$_ }
$viewNames = $Names.Split(";")  # different name: PowerShell variables ignore case
$files = @()

for ($i = 0; $i -lt $viewNames.Count; $i++) {
    # capture 65% into each view's slot, so the camera has moved and the frame has rendered
    $due = $StartMs + [long](($i + 0.65) * $IntervalSec * 1000)
    $wait = $due - [DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()
    if ($wait -gt 0) { Start-Sleep -Milliseconds $wait }
    $r = New-Object StudioCap2+RECT
    [void][StudioCap2]::GetWindowRect($h, [ref]$r)
    $full = New-Object Drawing.Bitmap ($r.Right - $r.Left), ($r.Bottom - $r.Top)
    $g = [Drawing.Graphics]::FromImage($full); $hdc = $g.GetHdc()
    [void][StudioCap2]::PrintWindow($h, $hdc, 2); $g.ReleaseHdc($hdc); $g.Dispose()
    $hgt = [int]($Width * $c[3] / $c[2])
    $small = New-Object Drawing.Bitmap $Width, $hgt
    $g = [Drawing.Graphics]::FromImage($small)
    $g.DrawImage($full, (New-Object Drawing.Rectangle 0, 0, $Width, $hgt), (New-Object Drawing.Rectangle $c[0], $c[1], $c[2], $c[3]), [Drawing.GraphicsUnit]::Pixel)
    $g.Dispose(); $full.Dispose()
    $f = Join-Path $OutDir ("{0:D2}-{1}.jpg" -f ($i + 1), $viewNames[$i])
    $small.Save($f, $jpeg, $ep); $small.Dispose()
    $files += $f
}

# 2x2 contact sheets with the view name on each tile
$tw = $SheetTile; $th = [int]($tw * $c[3] / $c[2])
$font = New-Object Drawing.Font "Arial", 11, ([Drawing.FontStyle]::Bold)
$sheetN = 0
for ($s = 0; $s -lt $files.Count; $s += 4) {
    $sheetN++
    $sheet = New-Object Drawing.Bitmap ($tw * 2), ($th * 2)
    $g = [Drawing.Graphics]::FromImage($sheet); $g.Clear([Drawing.Color]::Black)
    for ($k = 0; $k -lt 4 -and ($s + $k) -lt $files.Count; $k++) {
        $img = [Drawing.Image]::FromFile($files[$s + $k])
        $x = ($k % 2) * $tw; $y = [math]::Floor($k / 2) * $th
        $g.DrawImage($img, $x, $y, $tw, $th); $img.Dispose()
        $label = [IO.Path]::GetFileNameWithoutExtension($files[$s + $k])
        $g.FillRectangle([Drawing.Brushes]::Black, $x, $y, 8 * $label.Length + 8, 18)
        $g.DrawString($label, $font, [Drawing.Brushes]::Yellow, $x + 3, $y + 1)
    }
    $g.Dispose()
    $sheet.Save((Join-Path $OutDir ("sheet-{0:D2}.jpg" -f $sheetN)), $jpeg, $ep); $sheet.Dispose()
}
Write-Output "captured $($files.Count) views, $sheetN sheets in $OutDir"
