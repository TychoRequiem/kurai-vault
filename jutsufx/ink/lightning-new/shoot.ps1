# shoot.ps1 <dir> <seconds> : starts step.ps1 (one picture per 480 ms) in the background
param([string]$F,[int]$s) ; Start-Process powershell -WindowStyle Hidden -ArgumentList "-NoProfile","-File","`"$PSScriptRoot\..\lightning-v2\step.ps1`"","-Title","`"Kurai: The Return`"","-Dir","`"$F`"","-Seconds","$s","-Period","480"
