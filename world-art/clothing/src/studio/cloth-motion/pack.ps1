# Puts the sources of this folder in one file that Studio can read: game:GetObjects("rbxasset://n2r/cloth/cloth.rbxmx") -> ModuleScripts with the names of the files.
$here = $PSScriptRoot
$x = '<roblox version="4">'
Get-ChildItem $here -Filter *.luau | Where-Object Name -notmatch '_main_' | ForEach-Object {
	$s = [IO.File]::ReadAllText($_.FullName).Replace(']]>', ']] >')
	$n = $_.Name -replace '(\.client)?\.luau$', ''
	$x += '<Item class="ModuleScript"><Properties><string name="Name">' + $n + '</string><ProtectedString name="Source"><![CDATA[' + $s + ']]></ProtectedString></Properties></Item>'
}
$x += '</roblox>'
Get-ChildItem "$env:LOCALAPPDATA\Roblox\Versions" -Directory | ForEach-Object { Join-Path $_.FullName 'content\n2r' } | Where-Object { Test-Path $_ } | ForEach-Object {
	New-Item -ItemType Directory -Force "$_\cloth" | Out-Null
	[IO.File]::WriteAllText("$_\cloth\cloth.rbxmx", $x, (New-Object Text.UTF8Encoding($false)))
	"$_\cloth\cloth.rbxmx $($x.Length)"
}
