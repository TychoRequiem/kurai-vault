"""sheet + ledger + kit file sync of round 1"""
import json, csv, os, collections
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
S = r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-'
P = ['1798049330775-nhl6j0', '1798049622357-ob3xg9', '1798049331693-n8t83p', '1798049332731-v9tuo9', '1798049333761-0rei39', '1798049363420-pmuczl', '1798049208863-wvkry7', '1798049401888-vavnbj', '1798049542413-97jjoi', '1798049315518-uyklcg']
w, h = 1140, 611; sh = Image.new('RGB', (w * 2 + 12, (h + 12) * 5 - 12), (18, 20, 26))
for i, n in enumerate(P): sh.paste(Image.open(S + n + '.jpg').convert('RGB').resize((w, h), Image.LANCZOS), ((i % 2) * (w + 12), (i // 2) * (h + 12)))
sh.save(D + '/cloud-round1-2026-12-23.jpg', quality=88)
b = json.load(open(D + '/exp/build.json')); G = dict(B='building', C='cliff', F='far rock', T='tree', U='undergrowth', P='prop'); rows = []
FIX = dict(academy=('upper storey did not touch the lower one; grass through the floor', 'link slab; ground painted under it'), clinic=('same storey gap; grass through the floor', 'link slab; ground painted'), shop=('same storey gap; wood pile before the door; grass through the floor', 'link slab; door path kept free; ground painted'),
    dojo=('same storey gap; grass through the floor', 'link slab; ground painted'), tea=('grass through the floor', 'ground painted'), lordtower=('loose finials and windows; post before the office banner', 'joined; post removed'), pavil=('barber pavilion stood on the street; mission board hidden by a tree', 'moved; sight line kept free'),
    fence=('fences crossed each other at the kitchen', 'one arc behind it'), planter=('no bushes', 'bushes added'), craftb=('benches closed in the middle of the pavilion', 'moved apart'), cedar_a=('top clump barely held', 'moved to the trunk; one clump still under the rule (1.5 of 2.0)'), cedar_b=('top clump barely held', 'moved to the trunk'),
    lampc=('one stood at the furnace; foot ring loose', 'moved; joined'), banner=('foot ring loose', 'joined'), bould_b=('a notch a player could get stuck in', 'closed collision'))
for g, n in G.items():
    for m, c in sorted(collections.Counter(q[0] for q in b[g]).items()): f = FIX.get(m, ('none found', '')); rows.append([n, m, c, f[0], f[1], 'yes' if m in FIX else 'only in area pictures', ''])
A = [('area', 'plaza and gate street', '', 'none left', '', 'yes', 'good'), ('area', 'market street', '', 'none left', '', 'yes', 'good'), ('area', 'north square, grand stair, leader tower', '', 'trash can on the square', 'cans moved behind houses', 'yes', 'good'), ('area', 'pass outside the gate', '', 'bare grey slopes', '8 rock faces, earth cut back', 'yes', 'good; a little bare earth at the gate'),
     ('area', 'four small tops (isle, pine, moon, crane)', 4, 'see-through gap between lawn and stone ring', 'paved apron under the lawn', 'moon, crane and isle yes', 'good'), ('area', 'behind terraces', '', 'drop behind the parapet with no way out', 'edge wall moved onto the parapet', 'walk check', 'closed'), ('area', 'outer face of the rim', '', 'plain earth wall, only seen from outside', '', 'yes', 'weak'),
     ('check', 'parts / triangles / lights', '4454 / ~1.62M / 39', '', '', 'measured', ''), ('check', 'floating pieces', 0, 'spout hangs on the cliff on purpose', '', 'measured', ''), ('check', 'goals reached on foot', '115 of 115', '', '', 'measured, 2.5 stud grid', ''), ('check', 'stuck places', 0, '', '', 'measured', ''), ('check', 'edge', 'closed', '', '', 'measured', '')]
O = 'Shops Leaf/Whirlpool/Akatsuki/Cloud/Sand/Mist/Stone/Rogue 170 parts; MissionBoard 654; TrainingBoard 180; MineStuff; Missions 365; Train 246; Map 576; KuraiOldFunctional 3309; Areas 79; ClanSpawn 63; QoL 143; 7 KageChair; 35 headbands'
rows += [list(a) for a in A] + [['found at start', 'old regions: none; no terrain', '', '', '', '', O]]
with open(D + '/ledger-2026-12-23.csv', 'w', newline='', encoding='utf8') as f: c = csv.writer(f); c.writerow('type,name_or_xz,items,fault,fixed,looked_at_again,pictures_or_verdict'.split(',')); c.writerows(rows)
print(len(rows), sh.size)
