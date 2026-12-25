"""Rebuild every screen, layout.json and overview.jpg."""
import menus2 as m
from menus1 import *
S = []
def hs(n, bg, fn): s = Screen(n, bg); fn(s); S.append(s.write())
fire, bolt, water = EL['fire'], EL['bolt'], EL['water']
hs('01-hud', 'day', hud)
hs('01b-hud-night', 'night', lambda s: hud(s, vil='Mist', hp=.22, ghost=.31, ch=.86, post=.88, combat=1, states=('sealed', 'knock'), slot=2))
hs('02-casting', 'day', lambda s: (hud(s, post=None, states=(), side=False), cast(s, [('1', fire), ('1', None), ('2', None)], 'go', first=fire)))
hs('02b-cast-success', 'night', lambda s: (hud(s, vil='Cloud', post=None, states=(), side=False, ch=.38), cast(s, [('3', bolt), ('5', None), ('1', None)], 'ok', first=bolt)))
hs('02c-cast-fail', 'day', lambda s: (hud(s, vil='Sand', post=None, states=(), side=False, ch=.06), cast(s, [('5', water), ('1', None), ('4', None)], 'bad', first=water), s.text('Not enough chakra', 660, 590, 600, 48, 40, 'ink', '#FFFFFF', 'c', sc=INK, sw=4)))
S += [f() for f in m.ALL]
S.sort(key=lambda s: s.name); shoot([s.name for s in S])
json.dump(dict(size=[W, H], note='absolute px at 1920x1080, painter order; TextSize = Roblox TextSize; a = opacity (1 - Transparency); cell = atlas index, row-major; k = SliceScale', screens={s.name: s.log for s in S}), open(os.path.join(ROOT, 'layout.json'), 'w', encoding='utf8'), separators=(',', ':'), ensure_ascii=False)
cols, w, h, g = 4, 720, 405, 10; rows = -(-len(S) // cols); o = Image.new('RGB', (cols * (w + g) + g, rows * (h + g) + g), (21, 16, 14))
for i, s in enumerate(S): o.paste(Image.open(os.path.join(ROOT, 'screens', s.name + '.png')).convert('RGB').resize((w, h), Image.LANCZOS), (g + (i % cols) * (w + g), g + (i // cols) * (h + g)))
o.save(os.path.join(ROOT, 'overview.jpg'), quality=88); print(len(S), 'screens')
