param([Parameter(ValueFromRemainingArguments=$true)][string[]]$n)
python build.py export @n; python pack.py grip @n
Copy-Item pack\grip.rbxmx "C:\Users\matvo\AppData\Local\Roblox\Versions\version-f4c79f07a7ec40d0\content\kurai\grip.rbxmx" -Force