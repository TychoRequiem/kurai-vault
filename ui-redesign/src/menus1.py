from hud import *

def load():
    s = Screen('03-load-menu'); s.tile('paper_tile', 0, 0, W, H, 700, '#F3E3C0')
    s.box(0, 0, W, H, g=(90, [(0, '#F7B55A', .0), (.55, '#F2A24A', .25), (1, '#E8651E', .55)]))
    s.img('speed_lines', -200, -260, 2700, 1520, '#E8651E', .16)
    s.img('halftone', 1120, -30, 840, 470, '#E8651E', .32, fx=1); s.img('halftone', 1120, 430, 840, 470, '#E8651E', .32, fx=1)
    s.img('sun_disc', 936, 26, 900, 900, '#E63A17', id='sun'); s.img('brush_ring', 866, -44, 1040, 1040, '#E63A17', .9, rot=150)
    s.img('ink_mist', -200, 560, 1500, 300, '#7A3A1E', .55); s.img('ink_mist', 900, 600, 1300, 260, '#7A1F10', .6)
    s.img('title_roofs', -700, 470, 1560, 853, '#7C4A30', fx=1); s.img('ink_mist', -260, 800, 1700, 330, '#F3D9A8', .55)
    s.img('title_roofs', 400, 158, 1945, 1064, INK, id='roof'); s.img('title_roofs', -1400, 262, 1945, 1064, INK, fx=1); s.img('title_figure', 1130, 168, 512, 640, INK, id='fig')
    s.box(0, 860, W, 220, g=(90, [(0, INK, 0), (1, INK, .95)]))
    s.img('brush_slab', 40, 176, 960, 330, '#F3E3C0', .75, rot=-4)
    s.img('wordmark_kurai', 96, 138, 940, 367, ORANGE, rot=-3); s.img('wordmark_kurai', 82, 126, 940, 367, INK, rot=-3)
    s.img('brush_slab', 330, 462, 640, 104, INK, rot=-3); s.text('THE RETURN', 360, 470, 420, 84, 68, 'head', PAPER, 'c', rot=-3)
    s.seal(938, 96, 118, 118, VERM, rot=6, k=.6); s.ic('kanji', KJ['dark'], 950, 108, 94, PAPER, rot=6)
    s.btn('PLAY', 110, 700, 470, 128, VERM, PAPER, 100, rot=-2)
    s.text('SETTINGS', 196, 842, 300, 60, 52, 'head', PAPER, 'c', rot=-2)
    return s.write()

STATS = [('heart', 'Health', 18, 24, 0), ('chakra', 'Chakra', 31, 40, 1), ('strength', 'Strength', 9, 24, 0), ('dex', 'Dexterity', 14, 24, 0), ('ninjutsu', 'Ninjutsu', 40, 40, 1), ('handsign', 'Handsign Speed', 26, 40, 1)]
def charm(s, x, y, el, w=150, h=214, rot=0, name=None):
    """element charm: paper tag; unrevealed = blank with ???"""
    c = EL.get(el, ASH); s.box(x + 5, y + 8, w - 6, h - 6, '#000000', .30, rot=rot); s.nine('paper_sheet', x, y, w, h, '#FFF6DF' if el in EL else '#CDB994', k=.3, rot=rot)
    s.nine('seal_frame', x + 14, y + 14, w - 28, h - 28, c, k=.42, rot=rot)
    if el in EL: s.ic('kanji', KJ[el], x + w / 2 - 55, y + 26, 110, c, rot=rot); s.ic('icons_main', ELI[el], x + 24, y + h - 72, 44, c, rot=rot); s.text((name or el).upper(), x + 68, y + h - 72, w - 88, 44, 30, 'head', c, 'l', rot=rot)
    else: s.ic('icons_main', 5, x + w / 2 - 45, y + 34, 90, ASH, .8, rot=rot); s.text('???', x, y + h - 70, w, 44, 34, 'head', '#6E604F', 'c', rot=rot)

def player():
    s = Screen('05-player-menu', 'day', .55); s.img('speed_lines', -60, -40, 2040, 1160, INK, .55)
    s.scroll(170, 138, 1580, 838, VIL['Leaf'], KJ['nin'], 760, tone=True)
    # left: who you are
    x = 214; s.img('cloth_tail', x + 200, 266, 262, 66, VIL['Leaf'], rot=3); s.nine('steel_plate', x + 6, 250, 306, 96, '#DCE3EA', k=.46); s.ic('icons_villages', 2, x + 125, 265, 68, '#FFFFFF', .6); s.ic('icons_villages', 2, x + 124, 263, 68, '#1B1E22', .92)
    s.text('TYCHO', x + 8, 366, 430, 118, 112, 'head', INK); s.text('Genin of the Leaf', x + 10, 472, 430, 40, 36, 'ink', VERM)
    for i, (k, v) in enumerate([('Clan', 'Akafura'), ('Age', '12'), ('Rank', 'Genin  2'), ('Ryo', '1,240')]):
        y = 530 + i * 46; s.text(k, x + 12, y, 150, 40, 28, 'lab', '#6A5543'); s.text(v, x + 150, y, 280, 40, 31, 'num', INK, 'r'); s.line(x + 6, y + 34, 430, a=.5, h=11)
    charm(s, x + 16, 728, 'fire', 186, 196, -3); charm(s, x + 228, 732, 'unk', 186, 196, 2)
    s.box(676, 236, 3, 690, INK, .28)
    # right: your path
    s.img('ink_blot', 706, 196, 212, 212, ORANGE, rot=30); s.img('ink_blot', 716, 206, 192, 192, INK); s.ic('icons_main', CLS['Ninjutsu'], 752, 240, 122, PAPER)
    s.text('NINJUTSU', 930, 204, 600, 112, 112, 'head', INK); s.text('No specialisation yet', 934, 304, 500, 38, 32, 'ink', '#6A5543')
    s.seal(934, 350, 236, 50, VERM, k=.34); s.text('CHAKRA CONTROL', 942, 350, 220, 50, 31, 'head', PAPER, 'c')
    s.text('Jutsu cost 15% less chakra and take two modifiers.\nThe first sign of every jutsu has no delay.', 1186, 340, 540, 72, 28, 'lab', INK, wrap=True)
    s.line(706, 424, 1010, a=.8, h=18)
    for i, (ic, n, v, cap, m) in enumerate(STATS):
        y = 452 + i * 78; c = VERM if m else INK
        s.img('ink_blot', 706, y - 4, 70, 70, c); s.ic('icons_ui', UI[ic], 720, y + 10, 42, PAPER); s.text(n, 792, y, 250, 60, 38, 'num' if m else 'lab', c)
        s.box(1040, y + 14, 480, 34, '#3A2D25', 1, r=3, sc=INK, sw=3); s.clip(1040, y + 14, 480 * v / cap, 34); s.img('bar_fill', 0, 0, 480, 34, ORANGE if m else '#EFC987'); s.end()
        if v < cap: s.img('bar_edge', 1040 + 480 * v / cap - 1, y + 14, 16, 34, ORANGE if m else '#EFC987')
        for q in (1, 2, 3): s.box(1040 + 120 * q, y + 14, 2, 34, INK, .35)
        s.text(str(v), 1534, y, 70, 60, 46, 'num', c, 'r'); s.text(f'/ {cap}', 1612, y + 4, 80, 60, 30, 'lab', '#6A5543')
        if v == cap: s.seal(1664, y + 8, 58, 46, VERM, rot=-8, k=.26); s.text('MAX', 1664, y + 8, 58, 46, 25, 'head', PAPER, 'c', rot=-8)
    s.head('SHINOBI RECORD', 150, 92, 760); close(s, 1650, 92, 'M')
    return s.write()

def close(s, x, y, k='Esc'):
    s.img('ink_blot', x, y, 92, 92, INK); s.ic('icons_ui', UI['close'], x + 25, y + 24, 44, PAPER); s.key(k, x + 68, y + 60, 34)

if __name__ == '__main__':
    n = [load().name, player().name]
    a = Screen('02b-cast-success', 'night'); hud(a, vil='Cloud', post=None, states=(), side=False, ch=.38); cast(a, [('3', EL['bolt']), ('5', None), ('1', None)], 'ok', first=EL['bolt']); n.append(a.write().name)
    a = Screen('02c-cast-fail', 'day'); hud(a, vil='Sand', post=None, states=(), side=False, ch=.06); cast(a, [('5', EL['water']), ('1', None), ('4', None)], 'bad', first=EL['water']); a.text('Not enough chakra', 660, 590, 600, 48, 40, 'ink', '#FFFFFF', 'c', sc=INK, sw=4); n.append(a.write().name)
    shoot(n)
