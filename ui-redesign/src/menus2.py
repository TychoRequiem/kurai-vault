from menus1 import *
MUT = '#6A5543'
def back(s): s.img('speed_lines', -60, -40, 2040, 1160, INK, .5)
def row(s, x, y, w, h, on=False, c=INK):
    if on: s.img('brush_swath', x - 8, y, w + 30, h, c)
    else: s.line(x, y + h - 8, w, a=.4, h=11)
def tick(s, x, y, on, z=48):
    if on: s.seal(x, y, z, z, VERM, rot=-5, k=.28); s.ic('icons_main', 15, x + 8, y + 7, z - 16, PAPER, rot=-5)
    else: s.nine('seal_frame', x, y, z, z, MUT, .8, k=.28)
def slip(s, x, y, w, h, c='#FFF3D6', rot=0, k=.34): s.box(x + 5, y + 9, w - 8, h - 6, '#000000', .34, rot=rot); s.nine('paper_sheet', x, y, w, h, c, k=k, rot=rot)

def create():
    s = Screen('04-character-creation'); s.tile('paper_tile', 0, 0, W, H, 700, '#F3E3C0')
    s.img('halftone', 1180, -20, 760, 520, '#E8651E', .3, fx=1); s.img('sun_disc', 1010, 20, 860, 860, '#E63A17'); s.img('ink_mist', -200, 760, 2300, 420, '#7A3A1E', .5)
    s.img('title_roofs', 700, 560, 1400, 766, INK); s.box(0, 960, W, 120, INK); s.img('brush_swath', -60, 900, 2100, 130, INK)
    s.head('WHO ARE YOU?', 90, 60, 860, z=112)
    s.text('Write your name', 150, 268, 500, 50, 42, 'ink', MUT); s.img('brush_slab', 110, 300, 1010, 236, '#FFF6DF', .9); s.text('TYCHO', 160, 318, 640, 170, 164, 'head', INK); s.box(500, 344, 7, 112, VERM, id='caret'); s.line(140, 470, 860, a=1, h=26)
    s.text('5 / 10', 770, 420, 110, 40, 32, 'num', MUT, 'r')
    for i, (n, ic, on) in enumerate([('MALE', 'posture', 1), ('FEMALE', 'gate', 0)]):
        x = 150 + i * 330; r = -2 if i == 0 else 2; slip(s, x, 548, 290, 300, '#FFF6DF' if on else '#D8C39A', r)
        if on: s.nine('seal_frame', x + 18, 566, 254, 264, VERM, k=.5, rot=r)
        s.ic('icons_ui', UI[ic], x + 60, 578, 170, INK if on else '#8A745A', rot=r); s.text(n, x, 756, 290, 64, 54, 'head', VERM if on else '#8A745A', 'c', rot=r)
    s.img('cloth_tail', 1640, 300, 300, 124, '#8E1F1A', rot=5); s.img('cloth_tail', 960, 306, 260, 120, '#8E1F1A', rot=-4, fx=1); s.box(1156, 290, 568, 176, '#000000', .35, r=20); s.nine('steel_plate', 1150, 270, 580, 180, '#DCE3EA', k=.86); s.ic('icons_villages', 2, 1376, 300, 122, '#FFFFFF', .6); s.ic('icons_villages', 2, 1374, 297, 122, '#1B1E22', .92)
    s.text('BORN IN THE LEAF', 1140, 478, 600, 90, 84, 'head', PAPER, 'c'); s.text('of the Akafura', 1140, 560, 600, 56, 48, 'ink', PAPER, 'c')
    s.btn('SET OUT', 1380, 910, 440, 116, VERM, PAPER, 92, rot=-2)
    return s.write()

ACT = ['Strike', 'Kick', 'Charge', 'Launch', 'Sweep', 'Grab', 'Counter', 'Air Strike', 'Quake', 'Blink', 'Anchor']
MOD = ['Heavy', 'Quick', 'Rising', 'Diving', 'Spin', 'Flurry', 'Chakra Burst', 'Wall-splat', 'Crush', 'Afterimage', 'Absorb']
def train():
    s = Screen('06-training', 'day', .55); back(s); s.scroll(120, 138, 1680, 838, '#2E5F8A', KJ['body'], 620)
    for i, (k, a, m) in enumerate([('G', 'LAUNCH', 'No modifier'), ('V', 'STRIKE', 'Heavy'), ('C', '', '')]):
        y = 236 + i * 228; on = i == 1; x = 176 if not on else 196
        slip(s, x, y, 380, 206, '#FFF6DF' if on else '#E0CBA0', (-1.5, 1, -1)[i])
        if on: s.nine('seal_frame', x + 12, y + 12, 356, 182, VERM, k=.44, rot=1)
        s.img('ink_blot', x + 18, y + 42, 116, 116, VERM if on else INK); s.text(k, x + 18, y + 50, 116, 96, 84, 'head', PAPER, 'c')
        if a: s.text(a, x + 146, y + 40, 210, 74, 66, 'head', INK); s.text(m, x + 148, y + 104, 200, 40, 32, 'ink', VERM if on else MUT)
        else: s.text('Empty', x + 148, y + 64, 210, 60, 44, 'ink', MUT)
    s.box(606, 226, 3, 700, INK, .28)
    s.text('ACTION', 640, 222, 300, 60, 56, 'head', INK); s.text('MODIFIERS', 1062, 222, 260, 60, 56, 'head', INK); s.text('1 of 1', 1320, 230, 90, 50, 32, 'ink', VERM, 'r')
    for i, n in enumerate(ACT):
        y = 292 + i * 57; on = n == 'Strike'; row(s, 640, y, 340, 54, on, INK); s.text(n, 664, y - 1, 300, 54, 34, 'num' if on else 'lab', PAPER if on else INK)
    for i, n in enumerate(MOD):
        y = 292 + i * 57; on = n == 'Heavy'; off = n in ('Quick', 'Flurry'); tick(s, 1062, y + 2, on, 46); s.text(n, 1124, y - 1, 290, 54, 34, 'num' if on else 'lab', VERM if on else '#84705A' if off else INK)
        if off: s.line(1118, y + 18, 40 + len(n) * 14, c=MUT, a=.75, h=9); s.text('Does not fit', 1250, y, 160, 54, 26, 'ink', '#8A745A', 'r')
    slip(s, 1448, 232, 292, 420, '#FFF6DF', 1.5); s.text('STRIKE', 1448, 256, 292, 80, 74, 'head', INK, 'c', rot=1.5); s.text('Heavy', 1448, 326, 292, 44, 38, 'ink', VERM, 'c', rot=1.5); s.line(1476, 376, 236, a=.7)
    for i, (ic, v, u, c) in enumerate([('chakra', '35', 'chakra', '#1F74C4'), ('handsign', '7', 'seconds', VERM)]):
        y = 404 + i * 112; s.img('ink_blot', 1476, y, 88, 88, c); s.ic('icons_ui', UI[ic], 1494, y + 18, 52, PAPER); s.text(v, 1578, y - 4, 130, 66, 60, 'num', INK); s.text(u, 1580, y + 52, 140, 36, 28, 'lab', MUT)
    s.btn('PRACTISE', 1436, 690, 300, 100, VERM, PAPER, 70, rot=-2); s.text('Set aside', 1436, 806, 300, 50, 38, 'ink', INK, 'c'); s.line(1510, 846, 150, a=.7)
    s.head('TRAINING', 100, 92, 640, c='#2F8FE0'); close(s, 1700, 92, 'K'); return s.write()

INV = [('katana', 'Katana', '', 1), ('kunai', 'Kunai', '24', 2), ('shuriken', 'Shuriken', '40', 0), ('tag', 'Seal Tag', '6', 3), ('bomb', 'Smoke Bomb', '3', 0), ('rice', 'Rice', '5', 4), ('gourd', 'Water', '2', 0), ('bandage', 'Bandage', '8', 5), ('pill', 'Pills', '4', 0), ('cpaper', 'Chakra Paper', '1', 0), ('scroll', 'Scroll', '', 8), ('herb', 'Herb', '12', 0), ('vial', 'Antidote', '2', 0), ('map', 'Map', '', 0), ('wood', 'Firewood', '9', 0)]
def pack():
    s = Screen('07-inventory', 'day', .25); hud(s, combat=None, states=(), post=None, cds=False, side=False); topbar(s)
    s.scroll(470, 118, 980, 668, '#6B4A2C', None, tone=False)
    s.line(526, 274, 400, a=.9, h=16); s.text('Search', 534, 236, 300, 50, 32, 'ink', '#8A745A')
    for i, (ic, on) in enumerate([('icons_items:scroll', 1), ('icons_items:katana', 0), ('icons_items:bomb', 0), ('icons_items:rice', 0)]):
        x = 1110 + i * 78; n, c = ic.split(':')
        s.img('ink_blot', x, 226, 72, 72, VERM if on else INK, 1 if on else .8); s.ic(n, IT[c], x + 14, 240, 44, PAPER)
    for i in range(18):
        x, y = 524 + (i % 6) * 147, 308 + (i // 6) * 148; it = INV[i] if i < len(INV) else None; on = i == 1
        if it: slip(s, x, y, 136, 138, '#FFF6DF' if not on else '#FFFDF2', k=.2)
        else: s.nine('seal_frame', x + 4, y + 4, 128, 130, MUT, .35, k=.24)
        if on: s.nine('seal_frame', x - 4, y - 4, 144, 146, VERM, k=.32)
        if it:
            s.ic('icons_items', IT[it[0]], x + 34, y + 18, 70, VERM if on else INK); s.text(it[1], x + 4, y + 94, 128, 34, 25, 'lab', INK, 'c')
            if it[2]: s.text(it[2], x + 80, y + 8, 46, 34, 27, 'num', INK, 'r')
            if it[3]: s.key(str(it[3]), x + 8, y + 9, 28, c=INK, tc=GOLD)
    s.head('PACK', 450, 74, 460); close(s, 1380, 74, '`'); return s.write()

SQ = [('Tycho', .68, .52, 1, 'Leaf'), ('Sana', .92, .30, 0, 'Leaf'), ('Daigo', .24, .74, 0, 'Leaf')]
def squad():
    s = Screen('08-squad', 'day'); hud(s, combat=None, states=(), post=None); x, y = 34, 236
    s.img('brush_slab', x - 20, y - 74, 330, 100, ORANGE, rot=-2); s.img('brush_slab', x - 12, y - 68, 316, 88, INK, rot=-2); s.text('SQUAD', x + 24, y - 66, 200, 72, 60, 'head', PAPER, rot=-2)
    for i, (n, h, c, l, v) in enumerate(SQ):
        yy = y + 24 + i * 96; s.img('brush_swath', x - 6, yy, 400, 88, INK, .86); col = (ORANGE, '#58C79A', '#B58CFF')[i]; s.box(x + 8, yy + 12, 8, 62, col, r=3)
        s.text(n, x + 28, yy + 4, 200, 40, 32, 'num', PAPER);
        if l: s.ic('icons_ui', UI['flag'], x + 116, yy + 10, 28, GOLD)
        s.bar(x + 28, yy + 44, 300, 17, h, '#E5301C'); s.bar(x + 28, yy + 66, 300, 9, c, '#2C8DEB')
    s.btn('INVITE', x + 4, y + 330, 176, 56, VERM, PAPER, 40); s.btn('LEAVE', x + 206, y + 330, 150, 56, INK, PAPER, 40)
    # typing a name to call someone
    s.img('brush_swath', x - 6, y + 402, 400, 58, INK, .9); s.text('Sana M', x + 22, y + 402, 110, 58, 36, 'ink', PAPER); s.text('iyajima', x + 95, y + 402, 200, 58, 36, 'ink', '#8F8069')
    # incoming invite: a messenger scroll unrolls at the right
    X, Y = 1330, 420; s.scroll(X, Y, 520, 250, VIL['Leaf'], None, tone=False); s.ic('icons_ui', UI['bow'], X + 40, Y + 58, 104, INK)
    s.text('Sana Miyajima', X + 164, Y + 50, 330, 54, 48, 'head', VERM); s.text('asks you to join their squad', X + 164, Y + 98, 330, 42, 31, 'ink', INK)
    s.btn('JOIN', X + 170, Y + 152, 140, 52, VERM, PAPER, 42); s.text('Turn away', X + 338, Y + 152, 150, 52, 34, 'ink', INK, 'c'); return s.write()

BR = [('Tycho Akafura', 'Leaf', 'Genin', 1), ('Sana Miyajima', 'Leaf', 'Chunin', 1), ('???', 'Leaf', 'Genin', 0), ('Ren Houki', 'Sand', 'Jonin', 1), ('???', 'Sand', 'Kage', 0), ('???', 'Mist', 'Genin', 0), ('Ibuki Rai', 'Cloud', 'Chunin', 1), ('???', 'Stone', 'Academy', 0), ('???', 'Whirlpool', 'Genin', 0), ('???', 'Snow', 'Jonin', 0), ('???', 'Rogue', '???', 0)]
def leaders():
    s = Screen('09-leaderboard', 'day'); hud(s, combat=None, states=(), post=None, side=False); topbar(s); x, y = 1250, 40
    s.img('brush_slab', x - 40, y - 8, 520, 112, ORANGE, rot=-2); s.img('brush_slab', x - 28, y, 500, 98, INK, rot=-2); s.text('SHINOBI', x + 16, y + 4, 300, 84, 72, 'head', PAPER, rot=-2); s.text('11 here', x + 470, y + 26, 160, 50, 34, 'ink', '#FFFFFF', 'r', sc=INK, sw=3)
    for i, (n, v, r, kn) in enumerate(BR):
        yy = y + 118 + i * 62; me = i == 0; s.img('brush_swath', x - 10, yy, 660, 57, INK, .97); s.clip(x - 10, yy, 330, 57); s.img('brush_swath', 0, 0, 660, 57, VIL[v]); s.box(70, 5, 260, 47, g=(0, [(0, INK, 0), (1, INK, 1)])); s.end()
        s.ic('icons_villages', VI[v], x + 10, yy + 7, 43, PAPER); s.text(n, x + 78, yy, 290, 57, 33, 'num' if me or not kn else 'lab', '#FFFFFF' if kn else '#E3D3B4', sc=INK, sw=2); s.text(v if v != 'Rogue' else '???', x + 330, yy, 130, 57, 28, 'lab', '#CDB994'); s.text(r, x + 424, yy, 140, 57, 30, 'lab', '#FFD98A', 'r')
        if me: s.ic('icons_ui', UI['arrow'], x - 44, yy + 12, 32, ORANGE)
    return s.write()

def settings():
    s = Screen('10-settings', 'day', .55); back(s); s.scroll(250, 138, 1420, 838, '#3E4A57', None)
    for i, (n, on) in enumerate([('Low graphics', 0), ('No shadows', 0), ('No combo meter', 1), ('Outlines', 1), ('Tips', 0)]):
        y = 250 + i * 76; tick(s, 316, y, on, 56); s.text(n, 394, y, 330, 56, 40, 'num' if on else 'lab', INK); s.line(316, y + 56, 420, a=.4, h=11)
    for i, (n, v) in enumerate([('Music', .45), ('Sound', .8)]):
        y = 652 + i * 92; s.ic('icons_ui', UI['music'], 318, y + 4, 44, INK); s.text(n, 378, y, 130, 52, 38, 'lab', INK); s.img('brush_line', 506, y + 14, 240, 26, INK, .8); s.clip(506, y + 10, 240 * v, 34); s.img('brush_line', 0, 0, 240, 34, VERM); s.end(); s.img('ink_blot', 506 + 240 * v - 23, y + 3, 46, 46, VERM)
    s.box(794, 236, 3, 690, INK, .28); s.text('KEYS', 834, 222, 300, 66, 60, 'head', INK)
    K = [('Light strike', 'M1'), ('Heavy strike', 'M2'), ('Push', 'E'), ('Block', 'F'), ('Dash', 'Q'), ('Handsigns', 'Z'), ('First move', 'G'), ('Second move', 'V'), ('Third move', 'C'), ('Break free', 'X'), ('Training', 'K'), ('Record', 'M'), ('Introduce', 'H'), ('Squad mark', 'Y'), ('Slot 8', '8'), ('Slot 9', '9'), ('Slot 0', '0')]
    for i, (n, k) in enumerate(K):
        x, y = 834 + (i // 9) * 404, 296 + (i % 9) * 62; on = n == 'Squad mark'
        if on: s.img('brush_swath', x - 14, y - 2, 450, 58, VERM)
        s.text(n, x, y, 230, 54, 34, 'lab', PAPER if on else INK); w = max(44, 14 + 15 * len(k))
        if on: s.text('press a key', x + 190, y, 160, 54, 30, 'ink', PAPER, 'r')
        else: s.key(k, x + 350 - w, y + 5, 44, c=INK, tc=PAPER)
        s.line(x, y + 50, 352, a=.35, h=10)
    s.btn('RESET KEYS', 1240, 856, 320, 66, INK, PAPER, 46); s.head('SETTINGS', 230, 92, 640, c=ASH); close(s, 1570, 92, 'Esc'); return s.write()

def say(s, who, line, y=790):
    s.img('brush_swath', 300, y, 1380, 176, INK, .94); s.img('brush_slab', 330, y - 48, 380, 84, VERM, rot=-2); s.text(who, 366, y - 44, 300, 70, 52, 'head', PAPER, rot=-2); s.text(line, 372, y + 40, 1130, 110, 44, 'ink', PAPER, wrap=True)
def shop():
    s = Screen('11-shop', 'day', .18); s.scroll(1010, 100, 780, 640, VIL['Leaf'], None, tone=False)
    G = [('cpaper', 'Chakra Paper', '500', '3 left'), ('kunai', 'Kunai', '40', '20 left'), ('tag', 'Seal Tag', '120', '11 left'), ('rice', 'Rice', '15', '20 left'), ('bandage', 'Bandage', '30', '18 left'), ('pill', 'Pills', '85', 'none left')]
    for i, (ic, n, p, q) in enumerate(G):
        y = 204 + i * 70; on = i == 0; no = i == 5; row(s, 1066, y, 660, 68, on, INK); c = PAPER if on else '#A08C70' if no else INK
        s.ic('icons_items', IT[ic], 1080, y + 9, 52, c); s.text(n, 1152, y, 250, 68, 38, 'num' if on else 'lab', c); s.text(q, 1390, y, 130, 68, 29, 'ink', '#D9C39A' if on else '#8A745A', 'r'); s.ic('icons_main', 13, 1558, y + 17, 34, GOLD if on else c); s.text(p, 1600, y, 90, 68, 40, 'num', c, 'l')
    s.btn('BUY', 1530, 630, 190, 68, VERM, PAPER, 60, rot=-2); s.ic('icons_main', 13, 1084, 642, 42, '#A8741A'); s.text('1,240', 1138, 634, 200, 58, 46, 'num', INK)
    s.head('VILLAGE SHOP', 990, 56, 640, z=78); close(s, 1700, 56, 'Esc'); say(s, 'SHOPKEEPER', '"Hold it in your hand and it will tell you what you are made of. One each, mind."'); return s.write()
def talk():
    s = Screen('11b-dialogue', 'night', .10); say(s, '???', '"You walk like someone who has not slept. Sit, if you are staying."', 800)
    for i, (t, on) in enumerate([('Sit by the fire', 1), ('Ask about the forest', 0), ('Walk on', 0)]):
        y = 560 + i * 68; s.img('brush_swath', 1130 + i * 14, y, 560, 60, ORANGE if on else INK, .96); s.key(str(i + 1), 1150 + i * 14, y + 11, 38, c=INK if on else PAPER, tc=PAPER if on else INK); s.text(t, 1208 + i * 14, y, 420, 60, 40, 'ink', INK if on else PAPER)
    return s.write()

def board_m():
    s = Screen('12-mission-board', 'day', .5); s.box(130, 120, 1660, 860, '#000000', .45, r=8)
    for i in range(7): s.img('bar_fill', 120, 106 + i * 122, 1660, 119, ('#7A4B2A', '#6C4124', '#80502E')[i % 3])
    for x in (104, 1752): s.img('bar_fill', x - 412, 498, 870, 46, '#4A2C1A', rot=90)
    s.img('bar_fill', 84, 74, 1732, 46, '#4A2C1A'); s.tile('silk_tile', 700, 90, 520, 76, 80, VIL['Leaf']); s.ic('icons_villages', 2, 926, 94, 68, PAPER)
    M = [('F', 'Clear the refuse', '60', 176, 210, -3), ('F', 'Carry water', '60', 470, 196, 2), ('F', 'Sweep the streets', '80', 764, 214, -1), ('E', 'Mend the antenna', '180', 190, 566, 2), ('E', 'Forest patrol', '220', 482, 582, -2), ('D', 'The dojo', '400', 770, 560, 3)]; RC = dict(F=MUT, E='#3F7A52', D='#2A67A8', C=VERM)
    for r, n, p, x, y, a in M:
        slip(s, x, y, 262, 318, '#FFF3D6', a); s.box(x + 122, y + 8, 18, 18, VERM, r=9, sc=INK, sw=2); s.seal(x + 71, y + 40, 120, 120, RC[r], rot=a - 4, k=.62); s.text(r, x + 71, y + 46, 120, 108, 104, 'head', PAPER, 'c', rot=a - 4)
        s.text(n, x + 14, y + 174, 234, 50, 32, 'num', INK, 'c', rot=a); s.ic('icons_main', 13, x + 78, y + 238, 36, '#A8741A', rot=a); s.text(p, x + 122, y + 232, 100, 48, 38, 'num', INK, rot=a)
    x, y = 1100, 200; slip(s, x, y, 600, 720, '#FFF9E8', 1, k=.5); s.box(x + 290, y + 12, 22, 22, VERM, r=11, sc=INK, sw=2); s.ic('kanji', KJ['duty'], x + 230, y + 330, 340, VERM, .10, rot=1)
    s.seal(x + 44, y + 54, 150, 150, VERM, rot=-5, k=.7); s.text('C', x + 44, y + 62, 150, 134, 130, 'head', PAPER, 'c', rot=-5); s.text('SUBDUE', x + 222, y + 62, 340, 96, 92, 'head', INK, rot=1); s.text('Two squads. One mark.', x + 226, y + 148, 340, 44, 36, 'ink', VERM, rot=1); s.line(x + 44, y + 220, 510, a=.8, h=18)
    s.text('A rogue is hiding outside the walls.\nBring them back breathing. Another village\nhas sent its own people.', x + 52, y + 246, 510, 140, 38, 'ink', INK, 'l', 't', wrap=True)
    for i, (ic, a, b) in enumerate([('person', 'Squad', '3 of 3'), ('flag', 'Village', 'Leaf only')]): yy = y + 410 + i * 58; s.ic('icons_ui', UI[ic], x + 56, yy + 6, 38, INK); s.text(a, x + 108, yy, 180, 50, 34, 'lab', MUT); s.text(b, x + 290, yy, 250, 50, 36, 'num', INK, 'r')
    s.ic('icons_main', 13, x + 56, y + 532, 42, '#A8741A'); s.text('Reward', x + 108, y + 528, 180, 50, 34, 'lab', MUT); s.text('900', x + 290, y + 526, 250, 54, 48, 'num', INK, 'r')
    s.btn('TAKE IT', x + 130, y + 604, 330, 92, VERM, PAPER, 72, rot=-2); s.head('MISSIONS', 96, 40, 600); close(s, 1700, 50, 'Esc'); return s.write()

def exam():
    s = Screen('12b-exam-score', 'night', .55); back(s); s.scroll(260, 130, 1400, 850, VIL['Stone'], None); s.text('Hosted by the Stone. Year 41.', 1000, 196, 600, 50, 38, 'ink', MUT, 'r')
    for j, (n, ic, tot, L) in enumerate([('SCROLL STAGE', ('icons_items', 2), '43', [('Scrolls held', '2 of 2', '25'), ('Reached the tower', 'Day 3', '12'), ('Squad standing', '2 of 3', '6')]), ('DUEL STAGE', ('icons_ui', 6), '35', [('Won', '1 of 2', '20'), ('Wounds dealt', '640', '9'), ('Technique', '', '6')])]):
        x = 320 + j * 440; s.img('ink_blot', x, 266, 96, 96, INK); s.ic(*ic, x + 20, 286, 56, PAPER); s.text(n, x + 108, 266, 300, 92, 58, 'head', INK)
        for i, (a, b, c) in enumerate(L): y = 390 + i * 82; s.text(a, x + 6, y, 240, 44, 34, 'lab', INK); s.text(b, x + 6, y + 36, 200, 32, 26, 'lab', MUT); s.text(c, x + 290, y, 100, 60, 46, 'num', INK, 'r'); s.line(x, y + 66, 396, a=.45, h=11)
        s.text(tot, x + 180, 640, 210, 120, 112, 'num', VERM, 'r'); s.text('of 50', x + 6, 668, 170, 70, 40, 'ink', MUT)
    s.box(738, 280, 3, 480, INK, .25); s.box(1190, 236, 3, 690, INK, .28)
    s.text('TOTAL', 1216, 262, 400, 80, 66, 'head', INK, 'c'); s.text('78', 1216, 318, 400, 250, 236, 'num', INK, 'c'); s.text('60 to pass', 1216, 546, 400, 50, 38, 'ink', MUT, 'c')
    s.seal(1290, 610, 260, 260, VERM, rot=-8, k=1.1); s.ic('kanji', KJ['match'], 1332, 630, 176, PAPER, rot=-8); s.text('PASSED', 1290, 790, 260, 60, 58, 'head', PAPER, 'c', rot=-8)
    s.box(326, 812, 800, 40, '#3A2D25', r=3, sc=INK, sw=3); s.clip(326, 812, 624, 40); s.img('bar_fill', 0, 0, 800, 40, ORANGE); s.end(); s.img('bar_edge', 949, 812, 20, 40, ORANGE); s.box(326 + 480 - 2, 800, 5, 64, VERM, r=2); s.text('60', 776, 862, 60, 40, 32, 'num', VERM, 'c'); s.text('0', 326, 862, 60, 40, 28, 'lab', MUT); s.text('100', 1066, 862, 60, 40, 28, 'lab', MUT, 'r')
    s.head('CHUNIN EXAM', 240, 84, 720); return s.write()

def learned():
    s = Screen('13-learned', 'night'); hud(s, combat=None, states=(), post=None, side=False, cds=False); topbar(s)
    s.img('brush_swath', 420, 600, 1120, 132, INK, .92); s.img('ink_splat', 440, 520, 300, 300, EL['fire'], 1); s.img('ink_blot', 498, 578, 176, 176, INK); s.ic('kanji', KJ['fire'], 524, 604, 124, EL['fire'])
    s.text('FIRE BALL', 700, 600, 600, 74, 68, 'head', PAPER); s.text('The fire keeps its shape now. You felt it settle.', 702, 666, 700, 50, 38, 'ink', '#E8CFA0'); return s.write()

def intro():
    s = Screen('13b-introduce', 'day'); hud(s, combat=None, states=(), post=None, side=False, cds=False); topbar(s)
    # over a stranger: no name, only the hold prompt (BillboardGui)
    x, y = 1090, 396; s.img('brush_swath', x, y, 450, 72, INK, .92); s.img('brush_ring', x - 34, y - 14, 100, 100, ORANGE, rot=0); s.img('ink_blot', x - 22, y - 2, 76, 76, INK); s.key('H', x - 5, y + 15, 42); s.text('Introduce yourself', x + 78, y, 290, 72, 38, 'ink', PAPER)
    # someone you already met: name written in ink above them
    s.img('brush_swath', 706, 396, 236, 48, INK, .85); s.text('Sana Miyajima', 716, 396, 216, 48, 32, 'ink', PAPER, 'c')
    # incoming offer, bottom centre: a stranger bows
    s.scroll(640, 640, 640, 150, VIL['Leaf'], None, tone=False); s.ic('icons_ui', UI['bow'], 690, 674, 82, INK); s.text('A stranger bows to you.', 786, 674, 340, 82, 38, 'ink', INK); s.key('H', 1130, 692, 44, c=VERM, tc=PAPER); s.text('Bow', 1184, 690, 80, 50, 40, 'head', VERM); return s.write()

def death():
    s = Screen('13c-death', 'night', .35); s.img('ink_blot', -900, -1350, 3000, 2000, INK, .97, rot=8); s.img('ink_blot', -300, 560, 3000, 1700, INK, .97, rot=-12); s.img('ink_splat', 1250, 380, 1300, 1300, INK, .96); s.img('ink_splat', -520, 300, 1300, 1300, INK, .96); s.box(0, 0, W, H, INK, .45)
    s.img('sun_disc', 630, 130, 660, 660, VERM); s.img('ink_mist', 330, 560, 1260, 260, INK, .9); s.ic('kanji', KJ['death'], 720, 190, 480, INK)
    s.text('The ink runs dry.', 460, 770, 1000, 84, 70, 'ink', PAPER, 'c'); s.img('brush_line', 660, 872, 600, 26, '#5A3A30', 1); s.clip(660, 872, 340, 26); s.img('brush_line', 0, 0, 600, 26, ORANGE); s.end(); s.text('You will wake in the village', 560, 900, 800, 50, 38, 'ink', '#B9A88C', 'c'); s.text('12', 1270, 856, 90, 60, 48, 'num', PAPER); return s.write()

def admin():
    s = Screen('14-admin', 'day', .30); x, y, w, h = 330, 130, 1260, 820; s.box(x, y, w, h, '#1A1512', .97, r=6, sc='#000000', sw=4); s.tile('silk_tile', x, y, w, 12, 64, VERM)
    s.text('ADMIN', x + 32, y + 24, 260, 66, 58, 'head', PAPER); s.key('F2', x + w - 150, y + 34, 40); s.ic('icons_ui', UI['close'], x + w - 72, y + 34, 38, PAPER)
    for i, t in enumerate(['Player', 'Stats', 'Weapons', 'Jutsu', 'Server']):
        yy = y + 120 + i * 66; on = i == 1
        if on: s.img('brush_swath', x + 14, yy, 230, 58, VERM)
        s.text(t, x + 36, yy, 180, 58, 34, 'num' if on else 'lab', PAPER if on else '#BDAE95')
    s.box(x + 256, y + 104, 2, h - 130, PAPER, .18)
    X = x + 290; s.text('Player', X, y + 112, 110, 50, 30, 'lab', '#BDAE95'); s.box(X + 116, y + 112, 420, 50, '#0C0908', r=4, sc='#6A5543', sw=2); s.text('tycho', X + 134, y + 112, 300, 50, 30, 'lab', PAPER); s.text('Tycho Akafura, Leaf', X + 560, y + 112, 360, 50, 28, 'lab', '#8A7B69')
    for i, (ic, n, v, cap, m) in enumerate(STATS):
        yy = y + 196 + i * 66; s.ic('icons_ui', UI[ic], X, yy + 8, 40, PAPER); s.text(n, X + 58, yy, 220, 56, 31, 'lab', PAPER); s.box(X + 290, yy + 18, 340, 20, '#0C0908', r=3, sc='#4A3B30', sw=2); s.box(X + 290, yy + 18, 340 * v / 100, 20, ORANGE, r=3)
        s.box(X + 660, yy + 6, 90, 44, '#0C0908', r=4, sc='#6A5543', sw=2); s.text(str(v), X + 660, yy + 6, 90, 44, 30, 'num', PAPER, 'c')
        for j, t in enumerate(('-', '+')): s.box(X + 772 + j * 58, yy + 6, 48, 44, '#33271F', r=4, sc='#6A5543', sw=2); s.text(t, X + 772 + j * 58, yy + 4, 48, 44, 36, 'num', PAPER, 'c')
    for i, (t, c) in enumerate([('Apply', VERM), ('Max all', '#33271F'), ('Reset', '#33271F')]): s.box(X + i * 220, y + 626, 200, 58, c, r=4, sc='#000000', sw=3); s.text(t, X + i * 220, y + 626, 200, 58, 34, 'num', PAPER, 'c')
    s.box(X, y + 712, 910, 2, PAPER, .18); s.text('Stats saved for Tycho Akafura', X, y + 730, 800, 50, 28, 'lab', '#8FCF9A'); return s.write()

ALL = [load, create, player, train, pack, squad, leaders, settings, shop, talk, board_m, exam, learned, intro, death, admin]
if __name__ == '__main__':
    pick = [f for f in ALL if not sys.argv[1:] or f.__name__ in sys.argv[1:]] if (sys := __import__('sys')) else []
    shoot([f().name for f in pick])
