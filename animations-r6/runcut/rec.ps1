# rec.ps1 OUT.mkv SECONDS   records the Studio window of the main place in the background (own ffmpeg process, ends by itself)
param([string]$out,[int]$sec)
$hw=(Get-Process RobloxStudioBeta | Where-Object { $_.MainWindowTitle -like "Kurai: The Return*" } | Select-Object -First 1).MainWindowHandle
$ff="$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
if(Test-Path $out){ Remove-Item $out -Confirm:$false }
$p=Start-Process $ff -WindowStyle Hidden -PassThru -ArgumentList "-loglevel error -f lavfi -i gfxcapture=hwnd=$($hw):capture_cursor=0:max_framerate=60,hwdownload,format=bgra -t $sec -c:v libx264 -preset ultrafast -crf 14 -pix_fmt yuv420p -threads 3 `"$out`""
"pid $($p.Id)"
