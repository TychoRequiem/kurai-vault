"""python pack.py OUT NAME...  -> pack/OUT.rbxmx : one Folder holding the named KeyframeSequences (for a single group Model upload)"""
import sys, os, re
H = os.path.dirname(os.path.abspath(__file__)); out, names = sys.argv[1], sys.argv[2:]; b = []; n = 0
for x in names:
    s = open(os.path.join(H, 'export', x + '.rbxmx'), encoding='utf-8').read(); s = s[s.index('<Item '):s.rindex('</roblox>')]
    b.append(re.sub(r'referent="RBX', f'referent="K{n}x', s)); n += 1
p = os.path.join(H, 'pack', out + '.rbxmx')
open(p, 'w', encoding='utf-8').write('<roblox version="4"><Item class="Folder" referent="ROOT"><Properties><string name="Name">KuraiAnimPack</string></Properties>' + '\n'.join(b) + '</Item></roblox>')
print(p, len(names), os.path.getsize(p))
