# film.ps1 <out folder> <seconds>: frames of main's Studio window (see tools/film.ps1), started in the background
param([string]$Dir,[int]$Seconds)
$g='C:\Users\matvo\Documents\Claude Game'
if(Test-Path $Dir){Remove-Item "$Dir\*.jpg" -Confirm:$false}
Start-Process powershell -WindowStyle Hidden -ArgumentList '-NoProfile','-ExecutionPolicy','Bypass','-File',"`"$g\tools\film.ps1`"",'-Title','"Kurai: The Return"','-Dir',"`"$Dir`"",'-Seconds',$Seconds
"filming $Seconds s"
