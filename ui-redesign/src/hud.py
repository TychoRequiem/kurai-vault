from ui import *

def hud(s, vil='Leaf', hp=.68, ghost=.80, ch=.52, post=.42, combat=.72, states=('starve',), slot=1, name='Tycho', age='12', ryo='1,240', cds=True, side=True, maxhp=420, maxch=600):
    vc = VIL[vil]
    # ---- headband: cloth carries name / ryo, steel plate carries the bars
    s.group(0, 0, id='band')
    s.img('cloth_tail', 372, 868, 266, 62, vc, rot=5, fx=1); s.img('cloth_tail', 392, 850, 242, 64, vc, rot=-1.5, fx=1)
    s.img('cloth_tail', 1284, 868, 280, 62, vc, rot=-5); s.img('cloth_tail', 1286, 850, 262, 64, vc, rot=1.5)
    s.box(560, 850, 60, 66, g=(0, [(0, '#000000', 0), (1, '#000000', .45)])); s.box(1300, 850, 60, 66, g=(0, [(0, '#000000', .45), (1, '#000000', 0)]))
    s.text(name, 410, 852, 128, 60, 34, 'head', PAPER, 'r', sc=INK, sw=2.5); s.text(age, 544, 854, 38, 60, 26, 'num', PAPER, 'l', sc=INK, sw=2.5)
    s.ic('icons_main', 13, 1354, 865, 32, GOLD); s.text(ryo, 1392, 852, 130, 60, 30, 'num', '#FFE1A0', 'l', sc=INK, sw=2.5)
    s.box(594, 846, 732, 116, '#000000', .45, r=14)
    s.nine('steel_plate', 588, 836, 744, 118, '#DCE3EA', k=.60)
    s.ic('icons_villages', VI[vil], 636, 857, 78, '#FFFFFF', .55); s.ic('icons_villages', VI[vil], 635, 855, 78, '#1B1E22', .92)
    s.box(726, 850, 556, 90, '#0D0A09', 1, r=6, sc='#5B6168', sw=2)
    s.bar(732, 856, 544, 44, hp, '#E5301C', ghost, 'hp'); s.bar(732, 906, 544, 28, ch, '#2C8DEB', 0, 'ch')
    s.text(str(round(maxhp * hp)), 746, 856, 84, 44, 40, 'num', '#FFFFFF', sc=INK, sw=2.5, id='hpn'); s.text(f'/ {maxhp}', 1180, 856, 86, 44, 24, 'lab', '#FFFFFF', 'r', sc=INK, sw=2)
    s.text(str(round(maxch * ch)), 746, 906, 84, 28, 27, 'num', '#FFFFFF', sc=INK, sw=2.2, id='chn'); s.text(f'/ {maxch}', 1180, 906, 86, 28, 20, 'lab', '#FFFFFF', 'r', sc=INK, sw=2)
    s.end()
    # ---- posture: grows out from the centre, only drawn when > 0
    if post is not None:
        s.box(690, 821, 540, 12, '#120D0B', .85, r=6, sc='#000000', sw=2); w = 536 * post
        s.box(960 - w / 2, 823, w, 8, '#FFB01F' if post < .8 else '#FF4B1F', r=4, g=(0, [(0, '#FF6A1B', 1), (.5, '#FFE9A8', 1), (1, '#FF6A1B', 1)]), id='pst'); s.box(957, 817, 6, 20, PAPER, r=2, sc=INK, sw=2)
    # ---- status line
    n = len(states); x = 960 - (212 * (combat is not None) + 172 * n) / 2
    if combat is not None:
        s.group(x, 768, 206, 44, id='cmb'); s.img('brush_swath', -4, -2, 214, 48, INK, .88)
        s.clip(0, 0, 206 * combat, 44, id='cmbf'); s.img('brush_swath', -4, -2, 214, 48, '#E0301C'); s.end()
        s.ic('icons_ui', UI['combat'], 12, 5, 34, PAPER); s.text('IN COMBAT', 50, 0, 146, 44, 32, 'head', PAPER, 'l', sc=INK, sw=2); s.end(); x += 214
    lab = dict(starve=('STARVING', '#F2A43A'), sealed=('SEALED', '#B58CFF'), knock=('KNOCKED', '#FF6A52'))
    for k in states: s.img('brush_swath', x, 768, 166, 44, INK, .88); s.ic('icons_ui', UI[k], x + 10, 773, 34, lab[k][1]); s.text(lab[k][0], x + 48, 768, 112, 44, 28, 'head', lab[k][1]); x += 172
    # ---- hotbar: one long wash of ink, slots cut by thin paper lines
    items = [('katana', 'Katana', None), ('kunai', 'Kunai', .55), ('tag', 'Seal Tag', .8), ('rice', 'Rice', .35), ('bandage', 'Bandage', 1), None, None, ('scroll', 'Scroll', None), None, None]
    s.img('brush_swath', 508, 962, 990, 114, INK, .90)
    for i, it in enumerate(items):
        x = 536 + i * 85; on = i == slot - 1
        if i and not on and i != slot: s.box(x - 1, 986, 2, 66, PAPER, .22)
        if on: s.nine('paper_sheet', x - 3, 952, 90, 112, ORANGE, k=.24); s.nine('paper_sheet', x + 1, 956, 82, 104, PAPER, k=.22)
        fc = INK if on else PAPER; y = 966 if on else 976
        s.text(str((i + 1) % 10), x + 8, y - 1, 24, 24, 23, 'num', VERM if on else GOLD)
        if it:
            s.ic('icons_items', IT[it[0]], x + 19, y + 3, 50, fc); s.text(it[1], x + 2, y + 52, 80, 24, 21, 'lab', fc, 'c')
            if it[2] is not None: s.box(x + 12, y + 77, 60, 5, '#000000', .6, r=2); s.box(x + 12, y + 77, 60 * it[2], 5, GOLD, r=2)
    if cds: cooldowns(s)
    if side: topbar(s); board(s, small=True)

def cooldowns(s, y=940, moves=(('G', 'Launch', .62, '7'), ('V', 'Strike', 0, None), ('C', 'Charge', .25, '3')), jut=(('fire', 'Fire Ball Large', .7, '9'), ('wind', 'Wind Stream', .3, '4'))):
    for i, (k, nm, v, t) in enumerate(moves):
        x = 40 + i * 122; s.img('ink_blot', x, y, 116, 116, INK, .92)
        if v: s.clip(x, y + 116 * (1 - v), 116, 116 * v); s.img('ink_blot', 0, -116 * (1 - v), 116, 116, ORANGE); s.end(); s.text(t, x, y + 14, 116, 88, 72, 'num', PAPER, 'c', sc=INK, sw=3.5)
        else: s.ic('icons_main', 6, x + 24, y + 20, 68, PAPER)
        s.key(k, x + 4, y + 2, 34)
    for i, (e, nm, v, t) in enumerate(jut):
        yy = y - 58 - i * 50; s.img('brush_swath', 36, yy, 320, 44, INK, .9); s.clip(36, yy, 290 * v, 44); s.img('brush_swath', 0, 0, 320, 44, EL[e], .62); s.end()
        s.ic('icons_main', ELI[e], 46, yy + 4, 36, EL[e] if v < .1 else PAPER); s.text(nm, 90, yy, 170, 44, 25, 'lab', '#FFFFFF', sc=INK, sw=2); s.text(t, 262, yy, 44, 44, 30, 'num', '#FFFFFF', 'c', sc=INK, sw=2)

def topbar(s):
    for i, k in enumerate(('person', 'gear')): s.img('ink_blot', 128 + i * 66, 18, 62, 62, INK, .9); s.ic('icons_ui', UI[k], 144 + i * 66, 33, 31, PAPER)

ROWS = [('Tycho Akafura', 'Leaf', 'Genin', 1), ('Sana Miyajima', 'Stone', 'Chunin', 1), ('???', 'Mist', 'Genin', 0), ('Ren Houki', 'Sand', 'Jonin', 1), ('???', 'Cloud', 'Academy', 0), ('???', 'Rogue', '???', 0)]
def board(s, small=False, rows=ROWS, x=1560, y=26):
    for i, (n, v, r, kn) in enumerate(rows[:4] if small else rows):
        yy = y + i * 50; s.img('brush_swath', x, yy, 344, 46, INK, .84); s.clip(x, yy, 78, 46); s.img('brush_swath', 0, 0, 344, 46, VIL[v]); s.end()
        s.ic('icons_villages', VI[v], x + 16, yy + 5, 36, PAPER); s.text(n, x + 88, yy, 160, 46, 25, 'lab' if kn else 'num', PAPER if kn else '#B9AA92'); s.text(r, x + 206, yy, 94, 46, 22, 'lab', '#E2C48C', 'r')

def cast(s, seq, state='go', y=640, tile=112, first=None):
    """seq: list of (sign no, element/None). state go | ok | bad"""
    n = len(seq); gap = 118; x0 = 960 - (n * gap + (gap if state == 'go' else 0)) / 2; col = first or PAPER
    s.group(0, 0, id='cast')
    w = n * gap + (gap if state == 'go' else 0) + 170
    if state == 'ok': s.img('brush_slash', 960 - 520, y - 74, 1040, 250, col, .95)
    if state == 'bad': s.img('ink_splat', 960 - 180 + (n - 1) * gap / 2, y - 125, 360, 360, VERM, .95)
    s.img('brush_line', 960 - w / 2, y + 48, w, 22, col if state != 'bad' else VERM, .95)
    for i, (k, c) in enumerate(seq):
        x = x0 + i * gap; bad = state == 'bad' and i == n - 1; r = (-4, 3, -2, 5)[i % 4]
        s.group(x, y, tile, tile, id=f'sg{i}', rot=r)
        s.img('ink_blot', -5, -5, tile + 10, tile + 10, VERM if bad else (c or col) if state != 'bad' else ASH); s.img('ink_blot', 2, 2, tile - 4, tile - 4, INK)
        s.ic('icons_signs', int(k[-1]) - 1, 14, 8, 84, '#FF8A75' if bad else PAPER)
        s.key(k, 4, tile - 24, 34, c=VERM if bad else c or col, tc=PAPER if bad else INK); s.end()
    if state == 'go': x = x0 + n * gap; s.img('ink_blot', x + 24, y + 26, 62, 62, INK, .55, id='nxt'); s.img('brush_ring', x + 24, y + 26, 62, 62, PAPER, .8, id='nxr')
    if state == 'bad': s.img('brush_line', x0 - 50, y + 32, n * gap + 90, 46, INK, 1, rot=-3); s.img('brush_line', x0 - 46, y + 36, n * gap + 82, 36, '#FF5A3C', 1, rot=-3)
    s.end()

if __name__ == '__main__':
    import sys
    a = Screen('01-hud', 'day'); hud(a); a.write()
    b = Screen('01b-hud-night', 'night'); hud(b, vil='Mist', hp=.22, ghost=.31, ch=.86, post=.88, combat=1, states=('sealed',), slot=2); b.write()
    c = Screen('02-casting', 'day'); hud(c, post=None, states=(), side=False); cast(c, [('1', EL['fire']), ('1', None), ('2', None)], 'go', first=EL['fire']); c.write()
    shoot([a.name, b.name, c.name])
