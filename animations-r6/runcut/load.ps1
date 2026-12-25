# puts the Luau files of this folder (or the named ones) into Studio's content folder (run check\frames.ps1 once first): require(game:GetObjects("rbxasset://kurai/slash.rbxmx")[1])
param([string[]]$n=@('slash','film'))
foreach($f in $n){
$p="$PSScriptRoot\$f.luau"; if(-not (Test-Path $p)){ $p=Join-Path (Split-Path $PSScriptRoot) "check\$f.luau" }
$s=[IO.File]::ReadAllText($p)
$x='<roblox version="4"><Item class="ModuleScript" referent="R0"><Properties><string name="Name">KuraiSlash</string><ProtectedString name="Source"><![CDATA['+$s+']]></ProtectedString></Properties></Item></roblox>'
[IO.File]::WriteAllText("$env:LOCALAPPDATA\Roblox\Versions\version-f4c79f07a7ec40d0\content\kurai\$f.rbxmx",$x)
}
