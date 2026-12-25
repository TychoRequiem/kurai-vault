from PIL import Image, ImageDraw, ImageFont
D = r'C:\Users\matvo\.claude\projects\C--Users-matvo-Documents-Claude-Game\a806e015-41f1-4a9f-998d-a5ddab0b4b18\tool-results\mcp-Roblox_Studio-blob-'
R = [('Mission board', '1798080513511-4bfs0b', '1798080626584-pu5xxn'), ('Training board', '1798080514412-cdm9nr', '1798080627512-qcfzga'),
     ('Ore rocks', '1798080496234-s7l94w', '1798080628539-m3dc3g'), ('Furnace coal bed', '1798080498041-t2x2hh', '1798080695951-ydq5y5'),
     ('Training rocks', '1798080499057-374j8j', '1798080629440-90bzke'), ('Cliffs, lighter rock', '1798080480944-qocuyo', '1798080559873-ptgsjm'),
     ('Iron and coal, close (after)', '1798080710513-6qwi5f', '1798080711415-f0hjew')]
W, H = 700, 375; S = Image.new('RGB', (2 * W + 6, len(R) * (H + 6))); d = ImageDraw.Draw(S); f = ImageFont.truetype('arialbd.ttf', 22)
for i, (n, a, b) in enumerate(R):
    for j, k in enumerate((a, b)):
        x, y = j * (W + 6), i * (H + 6); S.paste(Image.open(D + k + '.jpg').convert('RGB').resize((W, H), Image.LANCZOS), (x, y))
        t = n if '(after)' in n else n + (': before' if j == 0 else ': after'); d.rectangle((x, y, x + d.textlength(t, f) + 16, y + 32), fill=(0, 0, 0)); d.text((x + 8, y + 4), t, font=f, fill=(255, 255, 255))
S.save(r'C:\Users\matvo\Documents\Claude Game\progress\villages\stone-models-2026-12-24.jpg', quality=86)
import re
p = r'C:\Users\matvo\Documents\Claude Game\MODEL-BACKLOG.md'; raw = open(p, 'rb').read().decode('utf-8'); n = 0; out = []
for l in raw.split('\n'):
    if re.match(r'\| 3[567] \| .*\| Stone \|', l) and 'open, `world-art/stone/stone-round1-2026-12-23.jpg`' in l:
        l = l.replace('open, `world-art/stone/stone-round1-2026-12-23.jpg`', 'in, Stone v47, 2026-12-24, `progress/villages/stone-models-2026-12-24.jpg`'); n += 1
    out.append(l)
open(p, 'wb').write('\n'.join(out).encode('utf-8')); print('rows', n)
p = r'C:\Users\matvo\Documents\Claude Game\vault-inbox\_inbox-index.md'; raw = open(p, 'rb').read().decode('utf-8')
o = 'waste tubs really modelled; saved v55, not published'; assert raw.count(o) == 1
open(p, 'wb').write(raw.replace(o, 'waste tubs really modelled (v55, ore lumps v58); Stone boards, ores, coal bed, training rocks (v47); not published').encode('utf-8'))
p = r'C:\Users\matvo\Documents\Claude Game\vault-inbox\2026-12-24-agent-cloud-models.md'; raw = open(p, 'rb').read().decode('utf-8')
open(p, 'wb').write((raw.rstrip() + '''

## Cloud v58: ore and coal lumps
Half balls on both `Props.oretools` tables replaced by the game's own Coal and RawIron item meshes (16 lumps). Room for them: rock of 9 far mountains at 50 % (`Cliff_masters`). Now about 1,891,000 triangles. Originals: `oretools` in the Cloud backup folder.

## Stone: backlog 35-37
![[progress/villages/stone-models-2026-12-24.jpg]]

Place 73611000959865, saved **v47**, not published, no script, light or terrain changed. Undo: v45, or `ServerStorage["KuraiStoneOldModels_2026-12-24"]` (attribute `Path`).

- **Reused, no new models:** both boards with scrolls and name tags (grey-brown wood, slate roof, colour map 113901536473291), 6 ore rocks, 4 training rocks, coal bed and embers in the kiln mouth (`NeonPart`, same name).
- **Kept (script comparison):** names, guis, values, every `Click` and `Input` at the same place and size. Eye-height ray hits all 8 `Click` parts. 25 of 25 texture packs present.
- **Moved in the furnace:** `NeonPart` and `FireParticle` from inside the clay to the kiln mouth. The kit's round `kiln__ember` balls are in the backup folder.
- **Room:** rock of 28 cliff walls lighter (`cloud/dec_stone.py`, model 135607830072676), 156,140 to 91,880 triangles; two views before/after look the same. Originals: `Rock_walls`. Now about 1,891,000 triangles by file count, 6,325 region parts.
- **Open:** the furnace counter (`Display`) sits inside the kiln wall, so players can't see it; that was already so and is unchanged. Not played: missions, training, mining, smelting.
- `Workspace.KuraiOldFunctional` not touched.
''').encode('utf-8'))
