"""build_sand.luau -> build_sand.rbxmx (a ModuleScript in a model file, for upload to Studio)"""
import os
d = os.path.dirname(os.path.abspath(__file__)); s = open(d + '/build_sand.luau', encoding='utf-8').read(); assert ']]>' not in s
open(d + '/build_sand.rbxmx', 'w', encoding='utf-8').write('<roblox version="4"><Item class="ModuleScript" referent="R0"><Properties><string name="Name">BuildSand</string><ProtectedString name="Source"><![CDATA[' + s + ']]></ProtectedString></Properties></Item></roblox>')
print(len(s))
