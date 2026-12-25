# Packs .luau files into one .rbxmx of ModuleScripts in Studio's content folder, so Studio can load them without pasting: game:GetObjects("rbxasset://n2r/code/<name>.rbxmx")
param([string]$Name,[string[]]$Files)
$c=(Split-Path ((Get-Process RobloxStudioBeta | Select-Object -First 1).Path))+'\content\n2r\code'
New-Item -ItemType Directory -Force $c | Out-Null
$x='<roblox version="4"><Item class="Folder" referent="R0"><Properties><string name="Name">'+$Name+'</string></Properties>'
$i=1
foreach($f in $Files){ $s=[IO.File]::ReadAllText($f).Replace(']]>',']]]]><![CDATA[>'); $n=[IO.Path]::GetFileNameWithoutExtension($f)
$x+='<Item class="ModuleScript" referent="R'+$i+'"><Properties><string name="Name">'+$n+'</string><ProtectedString name="Source"><![CDATA['+$s+']]></ProtectedString></Properties></Item>'; $i++ }
[IO.File]::WriteAllText("$c\$Name.rbxmx",$x+'</Item></roblox>',(New-Object Text.UTF8Encoding $false)); "$c\$Name.rbxmx"