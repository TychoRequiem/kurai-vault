# Puts the .luau files of this folder and the cloth script in one file that Studio can read: game:GetObjects("rbxasset://n2r/cloth/import.rbxmx") -> ModuleScripts with the names of the files
$here = $PSScriptRoot
$cloth = Join-Path (Split-Path $here -Parent) 'cloth-motion\ClothMotion.luau'
$x = '<roblox version="4">'
@(Get-ChildItem $here -Filter *.luau) + @(Get-Item $cloth) | ForEach-Object {
	$s = [IO.File]::ReadAllText($_.FullName).Replace(']]>', ']] >')
	$x += '<Item class="ModuleScript"><Properties><string name="Name">' + $_.BaseName + '</string><ProtectedString name="Source"><![CDATA[' + $s + ']]></ProtectedString></Properties></Item>'
}
$x += '</roblox>'
$d = 'C:\Users\matvo\AppData\Local\Roblox\Versions\version-f5b76192db064e09\content\n2r\cloth'
New-Item -ItemType Directory -Force $d | Out-Null
[IO.File]::WriteAllText("$d\import.rbxmx", $x, (New-Object Text.UTF8Encoding($false)))
"import.rbxmx $($x.Length)"
