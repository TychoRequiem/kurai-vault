# packs check\frames.luau as a ModuleScript into Studio's content folder; in Studio: require(game:GetObjects("rbxasset://kurai/frames.rbxmx")[1])
$s=[IO.File]::ReadAllText("$PSScriptRoot\frames.luau").Replace("]]>","]] >")
$x='<roblox version="4"><Item class="ModuleScript" referent="R0"><Properties><string name="Name">KuraiFrames</string><ProtectedString name="Source"><![CDATA['+$s+']]></ProtectedString></Properties></Item></roblox>'
[IO.File]::WriteAllText("$env:LOCALAPPDATA\Roblox\Versions\version-f4c79f07a7ec40d0\content\kurai\frames.rbxmx",$x)