# b.ps1 <script.py> <mode> <out> <names>: one Blender job through the shared queue, short report
param([string]$S, [string]$Mode, [string]$Out, [string]$Names)
$d = $PSScriptRoot; $log = "$d\chk\log_$Out.txt"
powershell -NoProfile -ExecutionPolicy Bypass -File "$d\..\..\tools\heavy.ps1" blender "$d\$S" $log $Mode $Out $Names
Get-Content $log | Select-String 'TRI|CHECK|FLOAT|DOUBLE|TREE|EXPORT|KIT' | Select-Object -First 90 | ForEach-Object { $_.Line.Substring(0, [Math]::Min(170, $_.Line.Length)) }
Get-Content "$log.err" -ErrorAction SilentlyContinue | Where-Object { $_ -notmatch 'Warning|^\s*$' } | Select-Object -Last 8
