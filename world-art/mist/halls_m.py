"""Mist walk-in buildings: main hall, wares shop, tea house, clinic, training hall, smithy, fish market, boat shed.
Colliders for walk-in rooms are in k.col (walls, floors, ceilings, furniture); 'at' holds light and seat spots."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from homes import *

# ---------- furniture and goods
def B(k, *a): k.col.append(['b', *a] if len(a) == 7 else ['b', *a, 0])
def table(k, x, y, z, w=5, d=3, h=2.9, a=0, solid=True, mat='trim'):
    R = rz(a); P = lambda u, v, t: V((x, y, z + t)) + R @ V((u, v, 0)); k.box(mat, P(0, 0, h - .16), (w, d, .32), R, .06); [k.box('timber', P(u * (w / 2 - .3), v * (d / 2 - .3), (h - .3) / 2 - .02), (.36, .36, h - .26), R, 0) for u in (-1, 1) for v in (-1, 1)]; [k.box('timber', P(0, v * (d / 2 - .3), h - .62), (w - .6, .18, .46), R, 0) for v in (-1, 1)]
    if solid: B(k, x, y, z + h / 2, w, d, h, a)
def bench(k, x, y, z, w=5, a=0): R = rz(a); P = lambda u, v, t: V((x, y, z + t)) + R @ V((u, v, 0)); k.box('trim', P(0, 0, 1.55), (w, 1.3, .3), R, .05, .92); [k.box('timber', P(u * (w / 2 - .5), 0, .69), (.34, 1.1, 1.5), R, 0) for u in (-1, 1)]; B(k, x, y, z + .85, w, 1.3, 1.7, a)
def cushion(k, x, y, z, a=0, mat='cloth'): k.box(mat, (x, y, z + .2), (2.0, 2.0, .44), (0, 0, a), .16)
def shelf(k, f, w=8, h=8, d=1.5, n=4, goods='jar', seed=1):
    """open wall shelf filled with goods; f on the wall, floor height"""
    r = random.Random(seed); [k.box('timber', f(s * w / 2, d / 2, h / 2 - .02), (.3, d, h + .04), f.R, 0) for s in (-1, 1)]; k.box('timber', f(0, .08, h / 2), (w - .3, .14, h - .1), f.R, 0, .7)
    for i in range(n):
        z = .5 + (h - .9) * i / (n - 1); k.box('trim', f(0, d / 2 + .04, z), (w - .26, d - .14, .2), f.R, 0, .9)
        if i == n - 1 and goods != 'scroll': continue
        x = -w / 2 + .75
        while x < w / 2 - .6:
            g = goods if goods != 'mix' else r.choice(('jar', 'scroll', 'box', 'jar')); p = f(x, d / 2, z + .1)
            if g == 'jar': s = r.uniform(.34, .52); k.ring(r.choice(('stone', 'trim', 'bronze', 'verdi')), [(0, p.z - .02), (s * .7, p.z - .02), (s, p.z + s * .9), (s * .8, p.z + s * 1.7), (s * .45, p.z + s * 2.1), (s * .55, p.z + s * 2.3), (0, p.z + s * 2.3)], 8, (p.x, p.y), 1, [.5, .7, 1, 1, .8, 1, .9]); x += s * 2 + .22
            elif g == 'scroll':
                for m in range(3): q = f(x + (m % 2) * .38 + (.19 if m == 2 else 0), d / 2, z + .30 + (.34 if m == 2 else 0)); k.disc('sail', q, f.n, .2, d * .8, 7, r.uniform(.8, 1.05)); k.disc('rust' if r.random() < .3 else 'timber', q, f.n, .09, d * .98, 6)
                x += 1.05
            else: s = r.uniform(.7, 1.2); hh = r.uniform(.5, .95); k.box(r.choice(('board', 'trim', 'timber')), p + UPZ * (hh / 2 - .01), (s, d * .72, hh), f.R, .04); x += s + .2
    c = f(0, d / 2, h / 2); B(k, *c, w + .3, d, h, math.degrees(math.atan2(f.d.y, f.d.x)))
def rug(k, x, y, z, w, d, mat='cloth', edge='sail'): k.box(edge, (x, y, z + .05), (w, d, .12), None, 0, .85); k.box(mat, (x, y, z + .08), (w - .8, d - .8, .12), None, 0)
def floor_(k, w, d, z, c=(0, 0), mat='trim', col=.78, n=3):
    for i in range(n): x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; k.quad(mat, [(c[0] + x0, c[1] - d / 2, z), (c[0] + x1, c[1] - d / 2, z), (c[0] + x1, c[1] + d / 2, z), (c[0] + x0, c[1] + d / 2, z)], col, (0, 1, 0))
def ceiling(k, w, d, z, c=(0, 0), n=5, col=.5):
    k.quad('timber', [(c[0] - w / 2, c[1] + d / 2, z), (c[0] + w / 2, c[1] + d / 2, z), (c[0] + w / 2, c[1] - d / 2, z), (c[0] - w / 2, c[1] - d / 2, z)], col, (1, 0, 0)); [k.beam('timber', (c[0] - w / 2 - .1, c[1] - d / 2 + d * (i + .5) / n, z - .32), (c[0] + w / 2 + .1, c[1] - d / 2 + d * (i + .5) / n, z - .32), .55, .7, 0, .9) for i in range(n)]
def opening(k, f, w, h, step=True, hood=False):
    """dressed open doorway you can walk through"""
    for sx in (-1, 1): k.box('timber', f(sx * (w / 2 + .23), -.35, h / 2), (.62, 1.5, h), f.R, .06)
    k.box('timber', f(0, -.35, h + .29), (w + 2.2, 1.56, .74), f.R, .07); k.box('timber', f(0, -.35, .04), (w, 1.4, .14), f.R, 0, .8)
    if step:
        g = f.p.z; n = max(1, round(g / 1.0)); a = math.degrees(math.atan2(f.d.y, f.d.x))
        for i in range(n): t = g * (n - i) / (n + 1) if n > 1 or g > 1.2 else g * .5; p = f(0, 1.0 + 1.5 * i + .2, 0); k.box('stone', (p.x, p.y, t / 2 - .5), (w + 2.4 + .3 * i, 1.7, t + 1.0), f.R, .1, .85 + .1 * (i % 2)); B(k, p.x, p.y, t / 2 - .5, w + 2.4 + .3 * i, 1.7, t + 1.0, a)
def sign(k, f, w, h, mark=None):
    k.box('timber', f(0, .1, 0), (w + .5, .3, h + .5), f.R, .06); k.box('board', f(0, .22, 0), (w, .2, h), f.R, .03, 1.2, (1, 0, 0) if False else None)
def fishicon(k, f, s=1.0, mat='sail'):
    q = [(-1.5, 0), (-.9, .42), (0, .58), (.8, .32), (1.2, .1), (1.75, .5), (1.6, 0), (1.75, -.5), (1.2, -.1), (.8, -.32), (0, -.58), (-.9, -.42)]
    for i in range(len(q)): a, b = q[i], q[(i + 1) % len(q)]; fq(k, mat, [f(.1 * s, .34, 0), f(a[0] * s, .34, a[1] * s), f(b[0] * s, .34, b[1] * s), f(.1 * s, .34, 0)][:3], f.n)
def fishy(k, p, a=0, s=1.0, tilt=0):
    """one lying fish: closed spindle with a tail"""
    p = V(p); R = rz(a) @ Matrix.Rotation(math.radians(tilt), 3, 'Y'); P = [R @ V((x * s, 0, 0)) + p for x in (-1.1, -.8, -.2, .5, .95)]; k.tube('fish', P, [.05 * s, .2 * s, .3 * s, .2 * s, .07 * s], 6, [1, 1, 1, .9, .8], True, 1); t = R @ V((1.25 * s, 0, 0)) + p; k.tube('fish', [P[-1] - R @ V((.05, 0, 0)), t], [.05 * s, lambda b: (.34 if abs(math.cos(b)) > .8 else .05) * s], 6, .8, True, 1)
def crate(k, x, y, z, s=2.2, a=0, fill=None):
    R = rz(a); c = V((x, y, z)); P = lambda u, v, t: c + R @ V((u, v, t)); k.box('trim', P(0, 0, s * .4), (s - .16, s - .16, s * .8 - .04), R, 0, .8)
    for sx in (-1, 1):
        for sy in (-1, 1): k.box('timber', P(sx * (s / 2 - .1), sy * (s / 2 - .1), s * .42), (.24, .24, s * .84), R, 0)
        for t in (.12, .72): k.box('timber', P(sx * (s / 2 - .04), 0, s * t), (.14, s - .1, .3), R, 0); k.box('timber', P(0, sx * (s / 2 - .04), s * t), (s - .1, .14, .3), R, 0)
    if fill == 'fish': [fishy(k, P(-.1 + .1 * (i % 2), -s / 2 + .4 + (s - .8) * i / 4, s * .8 + .12), a + (8 if i % 2 else -6), s * .36) for i in range(5)]
def barrel(k, x, y, z, s=1.0, lid=True):
    k.ring('trim', [(0, z - .05), (.95 * s, z - .05), (1.22 * s, z + 1.4 * s), (.98 * s, z + 2.9 * s), (.80 * s, z + 2.9 * s), (.80 * s, z + 2.72 * s), (0, z + 2.72 * s)], 12, (x, y), 3, [.6, .75, 1, 1, .9, .7, .8]); [k.ring('iron', [((r - .02) * s, z + q * s), ((r + .07) * s, z + (q + .02) * s), ((r + .07) * s, z + (q + .2) * s), ((r - .02) * s, z + (q + .22) * s)], 12, (x, y), 1) for q, r in ((.45, 1.05), (2.2, 1.09))]
def stand(k, x, y, z, kind='spear', n=5, a=0):
    """weapon rack with practice staffs"""
    R = rz(a); P = lambda u, v, t: V((x, y, z)) + R @ V((u, v, t)); [k.beam('timber', P(s * 3, 0, .06), P(s * 3, 0, 5.4), .4, .4, .04) for s in (-1, 1)]; [k.box('timber', P(s * 3, 0, .15), (.5, 2.2, .3), R, .05) for s in (-1, 1)]; [k.beam('timber', P(-3.3, 0, t), P(3.3, 0, t), .34, .42, .04) for t in (1.2, 4.6)]
    for i in range(n): u = -2.3 + 4.6 * i / (n - 1); k.tube('trim', [P(u, -.75, .02), P(u, -.12, 8 if kind == 'spear' else 6.2)], .11, 6, .9 + .1 * (i % 2), True, 1)
    B(k, x, y, z + 2.7, 6.6, 1.6, 5.4, a)
def lampceil(k, x, y, z, L=2.0, s=1.3): k.tube('iron', [(x, y, z + .1), (x, y, z - L)], .06, 5, 1, True, 1); lamp(k, x, y, z - L + .1, s, True); k.at.setdefault('light', []).append([round(x, 1), round(y, 1), round(z - L - 1.8 * s, 1)])
def upper(k, w, d, z, h, mat, holes, tile, rise, every=7, **kw):
    """closed floor above a room plus its roof, solid inside"""
    belt(k, w, d, z - .1); storey(k, w, d, z, h, mat, holes, every=every, top=1); B(k, 0, 0, z + h / 2 + .25, w - .3, d - .3, h - .4); belt(k, w, d, z + h - .3); H = Hull(w, d, z + h, rise, **kw); H.roof(k, tile, 8 if w > 34 else 6); [H.gable(k, s * w / 2, s) for s in (-1, 1)]; attic(k, H); return H

def shop():
    """wares shop you can enter: counter, shelves, scroll rack, back stores"""
    k = Kit('shop'); k.col = []; k.at = {}; w, d, g, h = 30, 26, 1.2, 12; slab(k, 'stone', w + 1.4, d + 1.4, -8, g - .1, batter=.3); B(k, 0, 0, g / 2 - 4 - .02, w + 1.2, d + 1.2, g + 8); floor_(k, w - 1.2, d - 1.2, g)
    storey(k, w, d, g, h, 'board', {0: [(-7.5, 6.4, 0, 9.6, 'o'), (5.5, 13, 2.8, 5.4, 'lg')], 1: [(-5, 3, 4, 4, 'p'), (5, 3, 4, 4, 'l')], 2: [(8, 3, 4, 4, 'p')], 3: [(0, 3, 4, 4, 'p')]}, every=9, base=1, room=True); opening(k, Fr((-7.5, -d / 2, g), (0, -1, 0)), 6.4, 9.6); ceiling(k, w - 1.3, d - 1.3, g + h - .3, n=5); B(k, 0, 0, g + h - .05, w - 1.3, d - 1.3, .5)
    awning(k, Fr((0, -d / 2, 0), (0, -1, 0)), w + 1.2, 6, 13.0, 2.2, 'tile'); H = upper(k, w, d, g + h + .2, 8.4, 'plaster', {0: [(-8, 3, 2.6, 3.8, 'p'), (0, 6, 2.6, 3.8, 'lg'), (8, 3, 2.6, 3.8, 'ps')], 1: [(0, 3, 2.6, 3.8, 'l')], 2: [(-8, 3, 2.6, 3.8, 'p'), (6, 3, 2.6, 3.8, 'p')], 3: [(4, 3, 2.6, 3.8, 'p')]}, 'tile', 10.6, prow=2.4, lift=1.8); mossy(k, H, 5, sd=31); cowl(k, 9, 5, g + h + 16, 5, 1, 45); [porthole(k, Fr((s * w / 2, 0, g + h + 11.8), (s, 0, 0)), 1.35, s > 0) for s in (-1, 1)]
    # counter in an L, shelves behind it
    k.box('board', (5, 3.6, g + 1.6), (14, 1.8, 3.2), None, .05, 1.1, (0, 0, 1)); k.box('trim', (5, 3.5, g + 3.36), (14.8, 2.6, .34), None, .07); B(k, 5, 3.5, g + 1.75, 14.8, 2.6, 3.5); shelf(k, Fr((6.5, d / 2 - .75, g), (0, -1, 0)), 13, 9, 1.7, 5, 'mix', 3); shelf(k, Fr((-6.5, d / 2 - .75, g), (0, -1, 0)), 8, 9, 1.7, 5, 'scroll', 5); shelf(k, Fr((-w / 2 + .75, 5.6, g), (1, 0, 0)), 7.5, 8, 1.6, 4, 'box', 6); shelf(k, Fr((w / 2 - .75, -.4, g), (-1, 0, 0)), 4.6, 8, 1.4, 4, 'jar', 7)
    for x, m in ((1.6, 'jar'), (9.6, 'box')): k.box('trim', (x, 3.5, g + 3.75), (1.6, 1.0, .5), None, .05)
    k.box('sail', (5.4, 3.3, g + 3.58), (1.7, 1.2, .1), (0, 0, 8), 0); k.ring('bronze', [(0, g + 3.5), (.35, g + 3.5), (.42, g + 3.9), (.2, g + 4.2), (0, g + 4.2)], 8, (7.4, 3.4), 1); table(k, 6.2, -6.2, g, 8, 3.2, 2.6); [k.box('cloth' if i % 2 else 'rust', (3.6 + 1.7 * i, -6.2, g + 2.78), (1.3, 2.0, .4), (0, 0, 4 * (-1) ** i), .08) for i in range(4)]; crate(k, -11.6, -3.5, g, 2.4, 8); crate(k, -11.9, -.6, g, 2.0, -5); B(k, -11.7, -2.2, g + 1, 2.6, 5.4, 2); barrel(k, 12.6, -10.2, g); barrel(k, 10.2, -10.8, g, .9); B(k, 11.4, -10.5, g + 1.3, 4.6, 2.4, 2.7); rug(k, -4.6, -4.4, g, 7, 5); lampceil(k, -4, -3, g + h - .25, 1.0); lampceil(k, 6, -2, g + h - .25, 1.0); [lamp(k, x, -d / 2 - 5, 10.0, 1, True) for x in (-13, 0, 13)]; return k

def tea():
    """tea house with rooms above: long bar, low tables on a raised floor, windows to the water at the back"""
    k = Kit('tea'); k.col = []; k.at = {}; w, d, g, h = 42, 30, 1.2, 12.5; slab(k, 'stone', w + 1.4, d + 1.4, -8, g - .1, batter=.3); B(k, 0, 0, g / 2 - 4 - .02, w + 1.2, d + 1.2, g + 8); floor_(k, w - 1.2, d - 1.2, g, n=4)
    storey(k, w, d, g, h, 'board', {0: [(0, 7.4, 0, 9.8, 'o'), (-13, 10, 2.8, 5.8, 'lg'), (13, 10, 2.8, 5.8, 'lg')], 1: [(-6, 4, 3.4, 5, 'l'), (6, 4, 3.4, 5, 'p')], 2: [(x, 6.4, 2.6, 6.2, 'p') for x in (-13.5, -4.5, 4.5, 13.5)], 3: [(-6, 4, 3.4, 5, 'p')]}, every=99, base=1, room=True); opening(k, Fr((0, -d / 2, g), (0, -1, 0)), 7.4, 9.8); ceiling(k, w - 1.3, d - 1.3, g + h - .3, n=6); B(k, 0, 0, g + h - .05, w - 1.3, d - 1.3, .5)
    awning(k, Fr((0, -d / 2, 0), (0, -1, 0)), 16, 6.4, 13.4, 2.2, 'tileb'); H = upper(k, w, d, g + h + .2, 9, 'plaster', {0: [(-15, 3.2, 2.6, 4.2, 'p'), (-7, 5.4, 2.6, 4.2, 'lg'), (7, 5.4, 2.6, 4.2, 'pg'), (15, 3.2, 2.6, 4.2, 'l')], 1: [(-6, 3.2, 2.6, 4.2, 'p'), (6, 3.2, 2.6, 4.2, 'ps')], 2: [(x, 3.2, 2.6, 4.2, 'l' if x == 7 else 'p') for x in (-15, -7, 7, 15)], 3: [(-6, 3.2, 2.6, 4.2, 'l'), (6, 3.2, 2.6, 4.2, 'p')]}, 'tileb', 12.5, prow=3, lift=2.4); mossy(k, H, 7, sd=33); [porthole(k, Fr((s * w / 2, 0, g + h + 13), (s, 0, 0)), 1.6, s < 0) for s in (-1, 1)]; cowl(k, -12, 5, g + h + 18, 6, 1.2, 200); [dormer(k, x, -9.4, g + h + 11.6, 5, 7, 0, x > 0, 'tileb') for x in (-9, 9)]
    # raised tatami-like floor right, bar left
    k.box('trim', (10.6, 4.0, g + .38), (19.2, 20.4, .8), None, .06, .95, (0, 1, 0)); B(k, 10.6, 4.0, g + .39, 19.2, 20.4, .78)
    for x, y in ((5, -1.6), (14.4, -1.6), (5, 8.4), (14.4, 8.4)):
        table(k, x, y, g + .78, 5, 3.4, 1.7); [cushion(k, x + u, y + v, g + .78, 5 * u) for u, v in ((-1.3, -2.9), (1.3, -2.9), (-1.3, 2.9), (1.3, 2.9))]; [k.ring('verdi' if i else 'stone', [(0, g + 2.44), (.22, g + 2.44), (.36, g + 2.9), (.28, g + 2.9), (0, g + 2.7)], 8, (x + q, y + .3 * q), 1) for i, q in enumerate((-1.2, 1.1))]; k.ring('iron', [(0, g + 2.44), (.4, g + 2.44), (.55, g + 2.85), (.4, g + 3.2), (.12, g + 3.3), (.12, g + 3.45), (0, g + 3.5)], 10, (x, y), 1)
    k.box('board', (-13.4, 1.0, g + 1.8), (2.0, 17, 3.6), None, .05, 1.05, (0, 0, 1)); k.box('trim', (-13.2, 1.0, g + 3.76), (3.0, 17.8, .36), None, .08); B(k, -13.2, 1.0, g + 1.95, 3.0, 17.8, 3.9); [(k.disc('trim', (-10.0, y, g + 2.2), (0, 0, 1), .95, .34, 12), k.disc('timber', (-10.0, y, g + 1.03), (0, 0, 1), .28, 2.05, 8), k.disc('timber', (-10.0, y, g + .12), (0, 0, 1), .75, .24, 10), B(k, -10.0, y, g + 1.2, 1.7, 1.7, 2.4)) for y in (-5.5, -1.7, 2.1, 5.9)]
    shelf(k, Fr((-w / 2 + .75, 1.0, g), (1, 0, 0)), 14.4, 8.6, 1.5, 5, 'jar', 9); [barrel(k, -19.2, y, g, 1.05) for y in (11.4, 13.0 - 4)] if False else None; k.box('stone', (-18.6, 11.8, g + 1.5), (3.4, 3.4, 3.2), None, .15); k.ring('iron', [(0, g + 3.0), (1.1, g + 3.0), (1.4, g + 3.8), (1.0, g + 4.5), (.3, g + 4.7), (.3, g + 5.0), (0, g + 5.05)], 12, (-18.6, 11.8), 1); k.box('ember', (-16.86, 11.8, g + 1.0), (.12, 1.4, 1.0), None, 0); k.box('iron', (-16.84, 11.8, g + 1.68), (.2, 2.0, .3), None, 0); B(k, -18.6, 11.8, g + 2.2, 3.4, 3.4, 4.6)
    # screens and posts
    for y in (-9.6, 0, 9.6): k.beam('timber', (-.2, y, g), (-.2, y, g + h - .5), .8, .8, .1); B(k, -.2, y, g + 6, .8, .8, 12)
    for y0, y1 in ((3.0, 8.0),): k.box('timber', (-.2, 5.5, g + 6.6), (.3, 5.4, .3), None, 0); k.box('timber', (-.2, 5.5, g + .95), (.3, 5.4, .34), None, 0); k.quad('paper', [(-.27, 2.9, g + 1.1), (-.27, 8.1, g + 1.1), (-.27, 8.1, g + 6.5), (-.27, 2.9, g + 6.5)][::-1], .75); k.quad('paper', [(-.13, 2.9, g + 1.1), (-.13, 8.1, g + 1.1), (-.13, 8.1, g + 6.5), (-.13, 2.9, g + 6.5)], .75); [k.box('timber', (-.2, 2.8 + 5.4 * i / 6, g + 3.8), (.32, .2, 5.7), None, 0) for i in range(7)]; [k.box('timber', (-.2, 5.5, g + 1 + q), (.30, 5.4, .12), None, 0) for q in (1.8, 3.6)]; [k.beam('timber', (-.2, yy, g - .04), (-.2, yy, g + 6.9), .4, .4, .04) for yy in (2.75, 8.25)]; [k.box('timber', (-.2, yy, g + .14), (1.6, .5, .3), None, .05) for yy in (2.75, 8.25)]; B(k, -.2, 5.5, g + 3.5, .4, 5.6, 6.6)
    [lampceil(k, x, y, g + h - .25, 1.2) for x, y in ((5, -1.6), (14.4, 8.4), (-10, 0))]; [lamp(k, x, -d / 2 - 5.4, 10.4, 1, True) for x in (-6.6, 6.6)]; return k

def clinic():
    """healer's house: three beds behind screens, herb wall, wash stand"""
    k = Kit('clinic'); k.col = []; k.at = {}; w, d, g, h = 34, 26, 1.2, 12; slab(k, 'stone', w + 1.4, d + 1.4, -8, g - .1, batter=.3); B(k, 0, 0, g / 2 - 4 - .02, w + 1.2, d + 1.2, g + 8); floor_(k, w - 1.2, d - 1.2, g, col=.9)
    storey(k, w, d, g, h, 'plaster', {0: [(0, 7, 0, 9.6, 'o'), (-11, 5, 3, 5, 'l'), (11, 5, 3, 5, 'l')], 1: [(-5, 4, 3.4, 4.6, 'p'), (5, 4, 3.4, 4.6, 'l')], 2: [(-10, 4, 3.4, 4.6, 'p'), (0, 4, 3.4, 4.6, 'p'), (10, 4, 3.4, 4.6, 'p')], 3: [(5, 4, 3.4, 4.6, 'p')]}, every=99, base=1, room=True); opening(k, Fr((0, -d / 2, g), (0, -1, 0)), 7, 9.6); ceiling(k, w - 1.3, d - 1.3, g + h - .3, n=5); B(k, 0, 0, g + h - .05, w - 1.3, d - 1.3, .5)
    H = Hull(w, d, g + h, 13, prow=2.6, lift=2.0, eave=3.0); belt(k, w, d, g + h - .3); H.roof(k, 'tile'); [H.gable(k, s * w / 2, s) for s in (-1, 1)]; attic(k, H, 0, 5); mossy(k, H, 6, sd=35); [porthole(k, Fr((s * w / 2, 0, g + h + 3.6), (s, 0, 0)), 1.6, True) for s in (-1, 1)]; [dormer(k, x, -9.0, g + h + 2.2, 5, 7, 0, x < 0) for x in (-9, 9)]; cowl(k, 11, 4, g + h + 9, 5, 1, 70)
    # porch
    awning(k, Fr((0, -d / 2, 0), (0, -1, 0)), 14, 5.6, 12.4, 2.0, 'tile'); f = Fr((0, -d / 2 - 5.0, 11.2), (0, -1, 0))
    for i, x in enumerate((-12, -4.5, 3)):
        y = 7.6; k.box('timber', (x, y, g + .75), (3.8, 7.4, .5), None, .06); [k.box('timber', (x + u * 1.76, y + v * 3.4, g + .6), (.4, .4, 1.24), None, 0) for u in (-1, 1) for v in (-1, 1)]; k.box('sail', (x, y, g + 1.28), (3.4, 7.0, .64), None, .16); k.box('cloth', (x, y - 1.3, g + 1.45), (3.7, 4.2, .5), None, .14); k.box('sail', (x, y + 2.6, g + 1.76), (2.4, 1.3, .5), None, .18); k.box('timber', (x, y + 3.7, g + 1.6), (3.8, .3, 3.2), None, .06); B(k, x, y, g + .85, 3.8, 7.6, 1.7)
    for x in (-8.3, -.8):
        for i in range(3): y0 = 4.4 + 2.4 * i; a = 14 if i % 2 else -14; k.box('timber', (x, y0, g + 3.06), (.2, 2.4, 6.2), (0, 0, a), 0, .9); k.box('sail', (x, y0, g + 3.4), (.26, 2.0, 5.2), (0, 0, a), 0); 
        B(k, x, 6.8, g + 3.2, .9, 7.2, 6.4)
    shelf(k, Fr((w / 2 - .75, 6.2, g), (-1, 0, 0)), 5.4, 8.4, 1.5, 5, 'jar', 12) if False else None; shelf(k, Fr((11.6, d / 2 - .75, g), (0, -1, 0)), 7.4, 2.9, 1.5, 3, 'jar', 12); shelf(k, Fr((-w / 2 + .75, -4.6, g), (1, 0, 0)), 9, 8.6, 1.6, 5, 'jar', 13); table(k, 11, 1.5, g, 7, 3.2); [k.ring(('stone', 'verdi', 'bronze')[i], [(0, g + 2.86), (.4, g + 2.86), (.6, g + 3.4), (.45, g + 3.4), (0, g + 3.1)], 10, (9 + 1.6 * i, 1.5), 1) for i in range(3)]; bench(k, 11, -10.3, g, 8); bench(k, -11, -10.3, g, 8)
    bx = (w / 2 - 2.2, -5.0); k.box('timber', (*bx, g + 1.4), (2.6, 3.6, 2.8), None, .08); k.ring('stone', [(0, g + 2.7), (.8, g + 2.7), (1.2, g + 3.4), (1.0, g + 3.4), (.7, g + 3.0), (0, g + 2.95)], 14, bx, 1, [.6, .7, 1, 1, .7, .7]); B(k, *bx, g + 1.6, 2.6, 3.6, 3.3)
    k.tube('timber', [(-15.6, -7.8, g + 10.0), (-7.4, -7.8, g + 10.0)], .14, 6, 1, True, 1); [k.tube('iron', [(x, -7.8, g + 10.0), (x, -7.8, g + h - .25)], .06, 5, 1, True, 1) for x in (-15, -8)]
    for i in range(6): x = -14.4 + 1.2 * i; k.tube('leafy' if i % 2 else 'straw', [(x, -7.8, g + 10.1), (x, -7.8, g + 9.6), (x, -7.8, g + 9.05)], [.10, .16, .42], 7, 1, True, 1)
    rug(k, 0, -4.4, g, 6, 8); [lampceil(k, x, y, g + h - .25, 1.0) for x, y in ((-4, -2), (9, -2))]; return k

def dojo():
    """training hall: one high room with an open roof frame, polished floor, racks and target posts"""
    k = Kit('dojo'); k.col = []; k.at = {}; w, d, g, h = 58, 40, 2.4, 16; slab(k, 'stone', w + 8, d + 8, -8, 1.2, batter=.5); slab(k, 'stone', w + 1.4, d + 1.4, -2, g - .1, batter=.1); B(k, 0, 0, -3.4, w + 7.8, d + 7.8, 9.2); B(k, 0, 0, g / 2 - .52, w + 1.2, d + 1.2, g + 1); floor_(k, w - 1.2, d - 1.2, g, n=5, col=1.0)
    win = lambda xs, kd: [(x, 5, 4, 6.4, kd) for x in xs]; storey(k, w, d, g, h, 'plaster', {0: [(0, 11, 0, 11.4, 'o')] + win((-21.5, -12.5, 12.5, 21.5), 'pg'), 2: [(0, 8, 0, 10.4, 'o')] + win((-21.5, -12.5, 12.5, 21.5), 'pg'), 1: win((-11, 0, 11), 'lg'), 3: win((-11, 0, 11), 'pg')}, every=6, base=1, top=1, room=True)
    opening(k, Fr((0, -d / 2, g), (0, -1, 0)), 11, 11.4, False); opening(k, Fr((0, d / 2, g), (0, 1, 0)), 8, 10.4, False)
    for sy in (-1, 1): k.box('stone', (0, sy * (d / 2 + 1.9), 1.2), (14, 2.4, 1.3), None, .1); B(k, 0, sy * (d / 2 + 1.9), 1.2, 14, 2.4, 1.3); k.box('stone', (0, sy * (d / 2 + 5.0), 0), (14, 2.6, 1.3), None, .1); B(k, 0, sy * (d / 2 + 5.0), 0, 14, 2.6, 1.3)
    belt(k, w, d, g + h - .3); H = Hull(w, d, g + h, 17, prow=4, lift=3.2, eave=4.2, over=3.4); H.roof(k, 'tileb', 10, 5); [H.gable(k, s * w / 2, s, n=14) for s in (-1, 1)]; q = Kit('g'); H.gable(q, 0, -1, n=14); [merge(k, q, (s * (w / 2 - .7), 0, 0)) if s > 0 else None for s in (-1, 1)]; q2 = Kit('g2'); H.gable(q2, 0, 1, n=14); merge(k, q2, (-(w / 2 - .7), 0, 0)); [porthole(k, Fr((s * w / 2, 0, g + h + 6.5), (s, 0, 0)), 2.4, True) for s in (-1, 1)]
    zr = H.z + H.rise; vent = Kit('v'); vent.col = []; storey(vent, 20, 6, zr - 3.2, 5.8, 'board', {0: [(x, 3.6, 3.6, 1.7, 'lg') for x in (-6, 0, 6)], 2: [(x, 3.6, 3.6, 1.7, 'pg') for x in (-6, 0, 6)]}, top=1); Hv = Hull(20, 6, zr + 2.6, 3.8, prow=1.8, lift=1.4, eave=1.8); Hv.roof(vent, 'tileb', 4, 3); [Hv.gable(vent, s * 10, s, 'board', n=6) for s in (-1, 1)]; merge(k, vent, (0, 0, 0), 0); B(k, 0, 0, zr + 1.4, 20, 6, 6)
    for rot in (0, 180):                        # gabled porch over both doors
        pw, pd, pz = 17, 12, g + 13.0; p = Kit('p'); hp = Hull(pd, pw, pz, 6.6, prow=1.6, lift=1.2, eave=2.2); hp.c = (-pd / 2, 0); hp.roof(p, 'tileb', 4, 4, tail=False); q = Kit('q'); merge(q, p, (0, 0, 0), -90)
        for x in (-7.6, 7.6): q.beam('timber', (x, .8, -.3), (x, .8, pz + .2), 1.0, 1.0, .1); q.box('stone', (x, .8, .3), (2.0, 2.0, 1.4), None, .14); q.beam('timber', (x, -.8, pz - .1), (x, pd - 1.8, pz - .1), .7, .8, .06)
        q.beam('timber', (-8.8, .8, pz - .2), (8.8, .8, pz - .2), .8, 1.0, .08); q.beam('timber', (0, .8, pz), (0, .8, pz + 5.8), .6, .6, .05); q.box('board', (0, .55, pz + 1.7), (5.4, .4, 2.0), None, .06, 1.2, (1, 0, 0)); s = 1 if rot == 0 else -1; merge(k, q, (0, -s * (d / 2 + 9.6), 0), rot); [B(k, x, -s * (d / 2 + 8.8), pz / 2, 1.1, 1.1, pz) for x in (-7.6, 7.6)]; [lamp(k, x, -s * (d / 2 + 8.8), pz - .6, 1.2, True) for x in (-4.4, 4.4)]
    for x in (-19, -6.4, 6.4, 19):          # posts and roof frame
        for y in (-11.5, 11.5): k.beam('timber', (x, y, g - .1), (x, y, H.under(x, y) + .1), 1.3, 1.3, .14); k.box('stone', (x, y, g + .3), (2.2, 2.2, .7), None, .12); B(k, x, y, g + 9, 1.4, 1.4, 18); B(k, x, y, g + .35, 2.2, 2.2, .7)
        k.beam('timber', (x, -d / 2 + .2, g + h - 1.0), (x, d / 2 - .2, g + h - 1.0), 1.1, 1.4, .1); k.beam('timber', (x, 0, g + h - .6), (x, 0, H.under(x, 0) + .2), .9, .9, .08); [k.beam('timber', (x, s * 11.5, g + h - .5), (x, 0, H.under(x, 0) - .6), .7, .8, .06) for s in (-1, 1)]
    [k.beam('timber', (-w / 2 + .4, y, g + h + .1), (w / 2 - .4, y, g + h + .1), .8, .9, .06) for y in (-11.5, 11.5)]
    k.box('cloth', (0, 0, g + .08), (24, 17, .2), None, 0, .9); k.box('sail', (0, 0, g + .03), (25.2, 18.2, .16), None, 0, .8); n = 28; [k.quad('sail', [V((r_ * math.cos(a), r_ * math.sin(a), g + .175)) for r_, a in ((6.0, 2 * pi * i / n), (6.6, 2 * pi * i / n), (6.6, 2 * pi * (i + 1) / n), (6.0, 2 * pi * (i + 1) / n))], .9) for i in range(n)]
    stand(k, -24, 17.6, g, 'spear', 7); stand(k, -15.5, 17.6, g, 'staff', 6); stand(k, 24, 17.6, g, 'spear', 6); stand(k, 15.5, 17.6, g, 'staff', 7); [bench(k, x, -17.6, g, 9) for x in (-22, -12, 12, 22)]
    for x, y in ((-24, 0), (-24, 7), (24, 0), (24, 7)):   # target posts wound with rope
        k.beam('timber', (x, y, g - .1), (x, y, g + 6.4), .9, .9, .1); [k.ring('rope', [(.55, g + 3.2 + .28 * i), (.72, g + 3.34 + .28 * i), (.55, g + 3.48 + .28 * i)], 8, (x, y), 2) for i in range(8)]; [k.beam('timber', (x - 1.4 * s, y, g + q), (x + 1.4 * s, y, g + q + .5), .28, None, .03) for s, q in ((1, 5.6), (-1, 2.4))]; k.box('timber', (x, y, g + .2), (2.6, 2.6, .5), None, .1); B(k, x, y, g + 3.2, 1.2, 1.2, 6.4)
    f = Fr((w / 2 - .7, -15.4, g), (-1, 0, 0)); k.at['light'] = []; [lampceil(k, x, y, g + h - 1.6, 1.6, 1.6) for x, y in ((-19, 0), (-6.4, 0), (6.4, 0), (19, 0))]; return k

def hall():
    """the great round hall: low stone and plaster drum, two broad copper roofs with a band of windows between them, one open room inside"""
    k = Kit('hall'); k.col = []; k.at = {'light': []}; R, g, h = 50, 1.6, 15; D = [270, 0, 90, 180]; dw = 12
    k.ring('stone', [(R + 7, -3), (R + 6.6, .6), (R + 6.2, .8), (R + 3.4, .8), (R + 3.3, 1.4), (R + 3.0, g), (R - 2, g)], 64, (0, 0), 16, [.6, .9, 1, .95, .8, 1, .95]); k.col += [['c', 0, 0, R + 6.4, -3, .8], ['c', 0, 0, R + 3.1, -3, g]]
    holes = [(a, dw, g, g + 12) for a in D]; W = []
    for q in range(4):
        for j in range(5): W.append(((270 + 90 * q + 90 * (j + 1) / 6 + (0)) % 360, 5.2, g + 4.2, g + 10.8))
    rwall(k, 'plaster', R, R, g, g + h, holes + W, 72, 1.6, nz=3, cols=(.72, 1)); Ri = R - 1.6
    # stone skirt, inner wall, posts, windows
    G = [(math.radians(D[(i) % 4]) + math.asin((dw / 2 + .0) / R), math.radians(D[(i + 1) % 4]) - math.asin((dw / 2 + .0) / R)) for i in range(4)]
    for a0, a1 in G:
        a1 += 2 * pi if a1 < a0 else 0; sg = 16; k.ring('stone', [(R - .1, g - .1), (R + .7, g - .1), (R + .55, g + 3.2), (R - .1, g + 3.5)], sg, (0, 0), 5, [.6, .75, 1, 1], a0 + .012, a1 - .012)
        for i in range(10): t = a0 + (a1 - a0) * (i + .5) / 10; rm = R - .8; k.col.append(['b', rm * math.cos(t), rm * math.sin(t), g + h / 2, 1.8, 2 * R * math.tan((a1 - a0) / 20) + .3, h, math.degrees(t)])
    inner = [(math.degrees(math.radians(a)), w, b, e) for a, w, b, e in holes + W]; q = Kit('in'); rwall(q, 'plaster', Ri, Ri, g, g + h, inner, 72, 0, nz=2, cols=(.6, .75))
    for m, L in q.m.items(): k.m.setdefault(m, []).extend([(p[0][::-1], p[1][::-1], p[2][::-1]) for p in L if abs((p[0][1] - p[0][0]).cross(p[0][2] - p[0][0]).normalized().dot(V((p[0][0].x, p[0][0].y, 0)).normalized())) > .9])
    for i, (a, w, z0, z1) in enumerate(W): f = rfr(R, a, z0); wframe(k, f, w, z1 - z0, i % 2 == 0, dep=.8, bars=8, cross=1); g_ = rfr(Ri, a, z0); k.quad('paper' if i % 2 == 0 else 'dusk', [g_(-w / 2 - .1, .5, 0), g_(-w / 2 - .1, .5, z1 - z0), g_(w / 2 + .1, .5, z1 - z0), g_(w / 2 + .1, .5, 0)], [.8, .55, .55, .8]); [k.box('timber', g_(-w / 2 + w * j / 6, .35, (z1 - z0) / 2), (.2, .24, z1 - z0), g_.R, 0) for j in range(1, 6)]; [k.box('timber', g_(0, -.05, zz), (w + .8, .5, .4), g_.R, .04) for zz in (-.1, z1 - z0 + .1)]
    for i in range(24):
        a = 277.5 + 15 * i
        if i % 6 in (0, 5): continue
        f = rfr(R, a, g); k.beam('timber', f(0, .15, 3.0), f(0, .15, h + .3), .9, .8, .08) if i % 3 != 1 and i % 3 != 2 or True else None
    for a in D:                                    # doorways with a stone frame and a small copper canopy
        f = rfr(R, a, g)
        for s in (-1, 1): k.box('stone', f(s * (dw / 2 + 1.0), -.4, 6.4), (2.4, 4.0, 13.2), f.R, .2); c = f(s * (dw / 2 + 1.0), -.4, 6.4); k.col.append(['b', *c, 2.4, 4.0, 13.2, math.degrees(math.atan2(f.d.y, f.d.x))])
        k.box('stone', f(0, -.4, 13.5), (dw + 5.6, 4.4, 1.8), f.R, .22); k.box('timber', f(0, 1.9, 13.4), (dw + 3.4, .5, 1.0), f.R, .06); [lamp(k, *f(s * (dw / 2 + 2.9), 1.8, 10.2), 1.5, True) for s in (-1, 1)]; [k.beam('timber', f(s * (dw / 2 + 2.9), -.2, 10.3), f(s * (dw / 2 + 2.9), 2.3, 10.3), .4, .5, .04) for s in (-1, 1)]
    # lower roof
    z = g + h; k.ring('timber', [(Ri - .2, z - .6), (R + 1.0, z - .6), (R + 1.0, z + .4), (Ri - .2, z + .4), (Ri - .2, z - .6)], 72, (0, 0), 16, [.5, .8, 1, .9, .5]); ri, zi = 33.5, z + 15; P1 = [(R + 9, z - 2.2), (R + 6.6, z - .9), (R + .4, z + 3.4), (R - 7, z + 9.4), (ri, zi)]; ribroof(k, P1, 72, ribs=24, tails=48, wall=R - .3); k.ring('bronze', [(R + 8.7, z - 2.5), (R + 9.25, z - 2.4), (R + 9.25, z - 1.9), (R + 8.8, z - 1.8)], 72, (0, 0), 1)
    k.ring('timber', [(ri - .2, zi - .8), (R - 7, z + 8.5), (R + .2, z + 2.4), (R + .4, z + .2)][::1], 72, (0, 0), 20, [.4, .5, .5, .45]) ; k.m['timber'] = k.m['timber']   # inner skin, turned below
    cut = 72 * 3; k.m['timber'][-cut:] = [(p[0][::-1], p[1][::-1], p[2][::-1]) if (p[0][1] - p[0][0]).cross(p[0][2] - p[0][0]).z > 0 else p for p in k.m['timber'][-cut:]]
    # ring of columns carries the window band
    n = 16; zb = zi - 1.0; pr = lambda r, a, zz: V((r * math.cos(a), r * math.sin(a), zz)); rc = ri - .4
    for i in range(n):
        a = 2 * pi * (i + .5) / n; p = pr(rc, a, 0); k.ring('timber', [(1.15, g - .1), (1.05, g + 4), (.95, zb + .2)], 12, (p.x, p.y), 1, [.75, 1, .85]); k.ring('stone', [(0, g - .05), (2.0, g - .05), (1.9, g + 1.1), (1.5, g + 1.6), (0, g + 1.6)], 12, (p.x, p.y), 1, [.6, .7, 1, 1, .9]); k.col += [['c', p.x, p.y, 1.2, g, zb], ['c', p.x, p.y, 1.9, g, g + 1.5]]; b = pr(rc, 2 * pi * (i + 1.5) / n, zb); a_ = pr(rc, a, zb); k.beam('timber', a_, b, 1.3, 1.6, .1); [k.beam('timber', a_ - UPZ * 5, a_.lerp(b if s > 0 else pr(rc, 2 * pi * (i - .5) / n, zb), .24) - UPZ * .5, .6, .7, .05) for s in (-1, 1)]; k.beam('timber', a_ - UPZ * .6 + V((0, 0, 0)), pr(R - 2, a, z - .1), .8, .9, .06)
    zc = zi - .3; hc = 7.4; m = 32; C = [(360 * (i + .5) / m, 4.6, zc + 1.4, zc + 6.2) for i in range(m)]; rwall(k, 'plaster', ri + .5, ri + .5, zc, zc + hc, C, 64, .8, nz=1, cols=(.75, 1)); q = Kit('c'); rwall(q, 'plaster', ri - .5, ri - .5, zc, zc + hc, C, 64, 0, nz=1, cols=(.6, .7))
    for mm, L in q.m.items(): k.m.setdefault(mm, []).extend([(p[0][::-1], p[1][::-1], p[2][::-1]) for p in L if abs((p[0][1] - p[0][0]).cross(p[0][2] - p[0][0]).normalized().dot(V((p[0][0].x, p[0][0].y, 0)).normalized())) > .9])
    for i, (a, w, z0, z1) in enumerate(C): f = rfr(ri + .5, a, z0); wframe(k, f, w, z1 - z0, i % 5 in (0, 3), dep=.5, bars=2, cross=1, fw=.3); g_ = rfr(ri - .5, a, z0); k.quad('dusk' if i % 5 not in (0, 3) else 'paper', [g_(-w / 2, .35, 0), g_(-w / 2, .35, z1 - z0), g_(w / 2, .35, z1 - z0), g_(w / 2, .35, 0)], .8); f = rfr(ri + .5, a + 180 / m, zc); k.beam('timber', f(0, .1, 0), f(0, .1, hc), .7, .6, .05)
    k.ring('timber', [(ri - .8, zc - .5), (ri + 1.2, zc - .5), (ri + 1.2, zc + .3), (ri - .8, zc + .3), (ri - .8, zc - .5)], 64, (0, 0), 12, [.5, .8, 1, .8, .5]); [k.col.append(['b', ri * math.cos(2 * pi * (i + .5) / 24), ri * math.sin(2 * pi * (i + .5) / 24), zc + hc / 2, 1.4, 2 * ri * math.tan(pi / 24) + .3, hc, 360 * (i + .5) / 24]) for i in range(24)]
    # upper roof
    zu = zc + hc; P2 = [(ri + 9.5, zu - 1.9), (ri + 7.2, zu - .5), (ri, zu + 3.6), (22, zu + 8.6), (9.4, zu + 12.4)]; ribroof(k, P2, 72, ribs=24, tails=48, wall=ri + .2); k.ring('bronze', [(ri + 9.2, zu - 2.2), (ri + 9.75, zu - 2.1), (ri + 9.75, zu - 1.6), (ri + 9.3, zu - 1.5)], 72, (0, 0), 1); c0 = len(k.m['timber']); k.ring('timber', [(9.2, zu + 11.6), (22, zu + 7.7), (ri - .4, zu + 2.6), (ri + .3, zu - .2)], 72, (0, 0), 16, [.35, .45, .5, .45]); k.m['timber'][c0:] = [(p[0][::-1], p[1][::-1], p[2][::-1]) if (p[0][1] - p[0][0]).cross(p[0][2] - p[0][0]).z > 0 else p for p in k.m['timber'][c0:]]
    for i in range(n): a = 2 * pi * (i + .5) / n; k.beam('timber', pr(ri - .2, a, zu + 1.6), pr(9, a, zu + 11.0), .9, 1.1, .08)
    # lantern room on top with a pointed cap
    zl = zu + 11.8; L_ = [(360 * i / 10, 3.2, zl + 1.6, zl + 6.0) for i in range(10)]; k.ring('stone', [(10.4, zl - .4), (10.4, zl + .8), (8.7, zl + 1.0)], 40, (0, 0), 3); rwall(k, 'plaster', 9.0, 9.0, zl + .4, zl + 7.4, L_, 40, .6, nz=1); [wframe(k, rfr(9.0, a, z0), w, z1 - z0, True, dep=.5, bars=2, cross=1) for a, w, z0, z1 in L_]; ribroof(k, [(14.4, zl + 6.4), (12.6, zl + 7.2), (8, zl + 10.4), (3.4, zl + 15), (.6, zl + 20)], 40, ribs=10, tails=20); finial(k, 0, 0, zl + 19.6, 1.7); k.ring('timber', [(9.3, zl - .6), (9.3, zl + .4)], 40, (0, 0), 1) ; k.quad('timber', [(-7, 7, zl - .3), (7, 7, zl - .3), (7, -7, zl - .3), (-7, -7, zl - .3)], .4); k.box('timber', (0, 0, zl - .1), (19, 19, .3), None, 0, .5) if False else None; k.ring('timber', [(0, zl - .32), (9.6, zl - .3)][::1], 40, (0, 0), 2, [.4, .4]); k.m['timber'][-40:] = [(p[0][::-1], p[1][::-1], p[2][::-1]) if (p[0][1] - p[0][0]).cross(p[0][2] - p[0][0]).z > 0 else p for p in k.m['timber'][-40:]]
    # solid roof parts for the colliders (player on the roof), hollow room below
    for r0, r1, z0, z1, m2 in ((46, 58, z - 2.0, z + 3.2, 24), (34, 47, z + 3.4, z + 12.4, 20), (24, 41, zu - .4, zu + 6.6, 20), (10, 25, zu + 7.0, zu + 11.6, 14)):
        for i in range(m2): t = 2 * pi * (i + .5) / m2; rm = (r0 + r1) / 2; k.col.append(['b', rm * math.cos(t), rm * math.sin(t), (z0 + z1) / 2, math.hypot(r1 - r0, z1 - z0), 2 * r1 * math.tan(pi / m2) + .1, 1.4, math.degrees(t), -math.degrees(math.atan2(z1 - z0, r1 - r0))])
    k.col.append(['c', 0, 0, 9.4, zl - .4, zl + 9])
    # floor: stone ring aisle, dark inlay, inner boards, centre stone
    k.ring('flag', [(R, g + .03), (ri + 2.4, g + .03)][::1], 72, (0, 0), 14, [.8, .9]); k.ring('basalt', [(ri + 2.4, g + .03), (ri + .8, g + .03)], 72, (0, 0), 6, [.9, .9]); k.ring('trim', [(ri + .8, g + .03), (13, g + .03)], 64, (0, 0), 20, [.7, .8]); k.ring('basalt', [(13, g + .03), (12, g + .03)], 48, (0, 0), 4, .9 and [.9, .9]); k.ring('flag', [(12, g + .03), (0, g + .03)], 48, (0, 0), 4, [.9, .95]); k.col.append(['c', 0, 0, R - 1, g - 3, g + .03])
    # council basin in the middle: a round table map with water
    k.ring('stone', [(0, g), (6.6, g), (6.4, g + .8), (5.4, g + 1.0), (5.2, g + 2.7), (5.9, g + 3.0), (5.9, g + 3.5), (4.9, g + 3.5), (4.8, g + 3.0), (0, g + 2.9)], 32, (0, 0), 3, [.6, .7, .9, .8, .9, 1, 1, .95, .6, .55]); k.ring('pane', [(4.9, g + 3.16), (0, g + 3.17)], 32, (0, 0), 1, [1.1, 1.2]); [lump(k, 'basalt', (3.0 * math.cos(q) * s, 3.0 * math.sin(q) * s, g + 3.0), r_, h_, 7, i, .2) for i, (q, s, r_, h_) in enumerate(((.3, .6, .8, .9), (1.9, .9, .5, .7), (3.2, .5, .6, 1.2), (4.6, 1.0, .7, .6), (5.5, .8, .4, 1.0)))]; k.col += [['c', 0, 0, 6.5, g, g + .9], ['c', 0, 0, 5.8, g, g + 3.4]]
    # dais to the north (+Y) with the leader's desk and the great round screen
    for i, (r1, zz) in enumerate(((15, .7), (13, 1.4))): A0, A1 = math.radians(66 - 2 * i), math.radians(114 + 2 * i)
    yd = 36.5
    for i, (w_, d_) in enumerate(((30, 13), (26, 10))): k.box('stone', (0, yd + .8 * i, g + .35 + .7 * i), (w_, d_, .9), None, .12); B(k, 0, yd + .8 * i, g + .35 + .7 * i, w_, d_, .9)
    zt = g + 1.5; k.box('timber', (0, yd - .6, zt + 1.7), (11, 3.0, 3.4), None, .12); k.box('trim', (0, yd - .6, zt + 3.5), (12.4, 3.8, .4), None, .1); [k.box('board', (x, yd - 2.12, zt + 1.7), (3.0, .16, 2.6), None, .04, 1.2, (0, 0, 1)) for x in (-3.5, 0, 3.5)]; B(k, 0, yd - .6, zt + 1.85, 12.4, 3.8, 3.7); [k.box('sail', (x, yd - .8, zt + 3.76), (1.5, 1.1, .16 + .1 * i), (0, 0, 12 * i - 8), 0) for i, x in enumerate((-3.6, -1.0, 2.0))]; k.ring('stone', [(0, zt + 3.68), (.4, zt + 3.68), (.45, zt + 4.1), (.25, zt + 4.1), (0, zt + 3.9)], 8, (4.2, yd - .8), 1)
    k.box('timber', (0, yd + 3.2, zt + 1.5), (3.2, 2.8, .5), None, .1); [k.box('timber', (x, yd + 3.2, zt + 1.4), (.5, 2.8, 2.8), None, .08) for x in (-1.7, 1.7)]; k.box('timber', (0, yd + 4.5, zt + 3.6), (3.6, .5, 6.4), None, .12); k.box('cloth', (0, yd + 3.0, zt + 1.86), (2.6, 2.4, .4), None, .12); k.box('cloth', (0, yd + 4.2, zt + 4.0), (2.4, .2, 3.6), None, .05); B(k, 0, yd + 3.8, zt + 2.6, 3.8, 3.0, 5.2)
    # round screen: a bronze moon door shape on two posts, holds the village mark
    ys = 43.0; r_ = 6.2; zz = zt + 7.4; f = Fr((0, ys, zz), (0, -1, 0)); m = 40; A = [2 * pi * i / m for i in range(m + 1)]; P = lambda q, o, b: f(q * math.cos(b), o, q * math.sin(b))
    for a, b in zip(A, A[1:]): k.poly('board', [f(0, .15, 0), P(r_, .15, a), P(r_, .15, b)], [(0, 0), (r_ / 8 * math.cos(a), r_ / 8 * math.sin(a)), (r_ / 8 * math.cos(b), r_ / 8 * math.sin(b))], .9); k.poly('board', [f(0, -.15, 0), P(r_, -.15, b), P(r_, -.15, a)], [(0, 0), (0, 1), (1, 1)], .6); k.beam('bronze', P(r_, 0, a), P(r_, 0, b), .8, .9, 0)
    for s in (-1, 1): k.beam('timber', (s * 7.2, ys, zt - 1.2), (s * 7.2, ys, zz + 7.6), .9, .9, .1); k.beam('timber', (s * 7.2, ys, zz), (s * (r_ - .2), ys, zz), .5, .6, .05); k.box('stone', (s * 7.2, ys, zt - .6), (2.2, 2.2, 1.6), None, .15)
    k.beam('timber', (-8.6, ys, zz + 7.2), (8.6, ys, zz + 7.2), .8, 1.1, .1); B(k, 0, ys, zt + 7, 15.6, 1.0, 17); k.at['mark'] = [[0, ys - .22, zz, 9.4, 0]]
    # guests' benches and braziers round the room, lamps from the beams
    for i in range(8):
        a = 360 * (i + .5) / 8
        if abs((a - 90 + 180) % 360 - 180) < 30: continue
        p = rfr(24, a, g); q = p(0, 0, 0); bench(k, q.x, q.y, g, 9, a + 90)
    for a in (45, 135, 225, 315): p = rfr(17, a, 0)(0, 0, 0); k.ring('iron', [(0, g), (1.5, g), (1.3, g + .3), (.3, g + .6), (.3, g + 2.2), (1.7, g + 3.0), (1.6, g + 3.6), (1.2, g + 3.5), (0, g + 3.2)], 14, (p.x, p.y), 1); [k.box('timber', (p.x, p.y, g + 3.46 + q / 1000), (1.9, .34, .34), (0, 0, q), .04, .4) for q in (0, 60, 120)]; k.ring('ember', [(1.1, g + 3.3), (0, g + 3.42)], 10, (p.x, p.y), 1); k.col.append(['c', p.x, p.y, 1.6, g, g + 3.6]); k.at.setdefault('fire', []).append([round(p.x, 1), round(p.y, 1), g + 3.9])
    for i in range(n):
        if i % 2: continue
        a = 2 * pi * (i + 1.0) / n; p = pr(rc, a, zb - .7); lamp(k, p.x, p.y, p.z, 1.8, True); 
        if i % 4 == 0: k.at['light'].append([round(p.x * .97, 1), round(p.y * .97, 1), round(p.z - 3, 1)])
    k.at['mark'].append([0, -R - 2.35 + .0, g + h - .2 + 1.0, 0, 0]); k.at['mark'].pop(); return k

def smithy():
    """open-fronted sword smithy: forge with a hood, anvils, quench trough, blades on the wall"""
    k = Kit('smithy'); k.col = []; k.at = {}; w, d, g, h = 30, 22, .5, 12; slab(k, 'stone', w + 1.2, d + 1.2, -8, g, batter=.3); B(k, 0, 0, g / 2 - 4, w + 1.2, d + 1.2, g + 8)
    k.wall('stone', (w / 2, d / 2), 180, w, g, h, [(4, 7, g + 5, g + 8.6), (w - 7, w - 4, g + 5, g + 8.6)], .9, True, 1, 1); [wframe(k, Fr((s * (w / 2 - 5.5), d / 2, g + 5), (0, 1, 0)), 3, 3.6, False, dbl=True) for s in (-1, 1)]; k.wall('stone', (-w / 2, d / 2), 270, d * .62, g, h, [], .9, True, 1, 1); k.wall('stone', (w / 2, d / 2 - d * .62), 90, d * .62, g, h, [], .9, True, 1, 1); B(k, 0, d / 2 - .45, g + h / 2, w, .9, h); [B(k, s * (w / 2 - .45), d / 2 - d * .31, g + h / 2, .9, d * .62, h) for s in (-1, 1)]
    for s in (-1, 1): fq(k, 'stone', [(s * w / 2, d * .5 - d * .62, g), (s * (w / 2 - .9), d * .5 - d * .62, g), (s * (w / 2 - .9), d * .5 - d * .62, g + h), (s * w / 2, d * .5 - d * .62, g + h)], (0, -1, 0), .9)
    for x in (-w / 2 + .6, -5, 5, w / 2 - .6): k.beam('timber', (x, -d / 2 + .6, g - .1), (x, -d / 2 + .6, g + h), .9, .9, .1); k.box('stone', (x, -d / 2 + .6, g + .3), (1.7, 1.7, .8), None, .12); B(k, x, -d / 2 + .6, g + 6, .95, .95, 12)
    belt(k, w, d, g + h - .35); H = Hull(w, d, g + h, 9.5, prow=2.6, lift=2.0, eave=3.0); H.roof(k, 'tileb'); [H.gable(k, s * w / 2, s, 'board') for s in (-1, 1)]; ceiling(k, w - .4, d - .4, g + h + .06, n=5, col=.45); attic(k, H); mossy(k, H, 4, sd=41)
    # forge against the back wall with a hood that goes through the roof
    c = (-8, 6.4); k.box('stone', (*c, g + 1.5), (8, 5.6, 3.1), None, .2); B(k, *c, g + 1.5, 8, 5.6, 3.1); k.box('iron', (c[0], c[1] - .4, g + 3.06), (5.6, 3.6, .3), None, 0, .7); [lump(k, 'iron' if i % 3 else 'ember', (c[0] + U(-2.2, 2.2), c[1] - .4 + U(-1.3, 1.3), g + 3.12 + .013 * i), U(.35, .7), U(.3, .5), 6, i, .15) for i in range(16)]; q = [(4.2, 3.0), (3.2, 2.4), (1.7, 1.5), (1.4, 1.3)]; Z = [g + 6.6, g + 7.8, g + 10.6, g + 22.5]
    for (a, b), (a2, b2), z0, z1 in zip(q, q[1:], Z, Z[1:]):
        for (sx, sy), (ex, ey) in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))): fq(k, 'stone', [(c[0] + sx * a, c[1] + .4 + sy * b, z0), (c[0] + ex * a, c[1] + .4 + ey * b, z0), (c[0] + ex * a2, c[1] + .4 + ey * b2, z1), (c[0] + sx * a2, c[1] + .4 + sy * b2, z1)], ((sx + ex), (sy + ey), .2), .9)
    fq(k, 'iron', [(c[0] - 4.2, c[1] - 2.6, Z[0]), (c[0] + 4.2, c[1] - 2.6, Z[0]), (c[0] + 4.2, c[1] + 3.4, Z[0]), (c[0] - 4.2, c[1] + 3.4, Z[0])], (0, 0, -1), .4); fq(k, 'iron', [(c[0] - 1.4, c[1] - .9, Z[3]), (c[0] + 1.4, c[1] - .9, Z[3]), (c[0] + 1.4, c[1] + 1.7, Z[3]), (c[0] - 1.4, c[1] + 1.7, Z[3])], UPZ, .3); [k.beam('timber', (c[0] + s * 3.8, c[1] - 2.2, g + 3.0), (c[0] + s * 3.8, c[1] - 2.2, g + 6.8), .5, .5, .05) for s in (-1, 1)]; k.at['fire'] = [[c[0], c[1] - .4, g + 3.6]]; k.at['light'] = [[c[0], c[1] - 3, g + 5]]
    for x, y, a in ((-3, -1.2, 20), (5.5, .5, -12)):
        k.ring('timber', [(0, g), (1.5, g), (1.4, g + 1.9), (0, g + 1.9)], 12, (x, y), 1, [.7, .8, 1, .9]); R = rz(a); T = lambda u, v, t: V((x, y, g + t)) + R @ V((u, v, 0)); k.box('iron', T(0, 0, 2.05), (1.5, 1.0, .4), R, .08); k.box('iron', T(0, 0, 2.4), (.8, .7, .5), R, 0); k.box('iron', T(0, 0, 2.86), (2.2, 1.0, .5), R, .08); k.tube('iron', [T(1.0, 0, 2.9), T(2.1, 0, 3.0)], [.34, .05], 8, 1, True, 1); B(k, x, y, g + 1.5, 2.2, 2.2, 3.1)
    k.box('trim', (2.6, 7.6, g + 1.2), (7, 2.4, 2.4), None, .1, .85); k.quad('pane', [(-.6, 6.7, g + 2.415), (5.8, 6.7, g + 2.415), (5.8, 8.5, g + 2.415), (-.6, 8.5, g + 2.415)], 1.2); B(k, 2.6, 7.6, g + 1.2, 7, 2.4, 2.4); table(k, 11.2, 2.5, g, 3.4, 9); f = Fr((w / 2 - .92, 4.8, g + 6.4), (-1, 0, 0)); [k.beam('timber', f(-4.6, .15, q), f(4.6, .15, q), .40, .40, .03) for q in (0, 2.0)]
    for i in range(6): u = -3.8 + 1.5 * i; k.box('iron', f(u, .37, 1.7), (.42, .12, 5.2), f.R, .02, 2.4); k.box('timber', f(u, .37, -1.6), (.34, .3, 1.5), f.R, .04); k.box('bronze', f(u, .37, -.84), (.95, .34, .16), f.R, 0)
    for i in range(3): k.box('iron', (10.6 + .4 * i, .2 + 1.7 * i, g + 2.95), (.36, 4.6, .14), (0, 0, 80 + 6 * i), .02, 2.0)
    barrel(k, 13.0, -5.6, g); B(k, 13, -5.6, g + 1.4, 2.4, 2.4, 2.9); [k.tube('timber', [(-13.4, -3.4 + .62 * i, g + .28 + .52 * j), (-9.2, -3.4 + .62 * i, g + .28 + .52 * j)], .32, 7, U(.8, 1.1), True, 1) for j in range(3) for i in range(6 - j)]; B(k, -11.3, -1.9, g + .8, 4.4, 3.8, 1.7); lampceil(k, 5, -5, g + h, 1.0); return k

def market():
    """fish market: long open roof on posts, ice tables and tubs"""
    k = Kit('market'); k.col = []; k.at = {}; w, d, g, h = 48, 22, .5, 12.5; slab(k, 'stone', w, d, -8, g, batter=.3); B(k, 0, 0, g / 2 - 4, w, d, g + 8)
    for x in (-22, -11, 0, 11, 22):
        for y in (-9, 9): k.beam('timber', (x, y, g - .1), (x, y, g + h), 1, 1, .1); k.box('stone', (x, y, g + .35), (1.9, 1.9, .9), None, .14); B(k, x, y, g + 6.2, 1, 1, 12.5); [k.beam('timber', (x, y, g + h - 3.4), (x + s * 2.6, y, g + h - .5), .4, .5, .04) for s in (-1, 1) if abs(x + s * 2.6) < 23]
        k.beam('timber', (x, -9.4, g + h - .4), (x, 9.4, g + h - .4), .8, 1.0, .08); k.beam('timber', (x, 0, g + h), (x, 0, g + h + 7.2), .6, .6, .05)
    [k.beam('timber', (-23.6, y, g + h - .2), (23.6, y, g + h - .2), .7, .9, .08) for y in (-9, 9)]; H = Hull(46, 19, g + h, 8.4, prow=3.4, lift=2.6, eave=3.4); H.roof(k, 'tile', 10, 4); k.beam('timber', (-23, 0, g + h + 7.0), (23, 0, g + h + 7.0), .8, .9, .06); mossy(k, H, 7, sd=43)
    [k.col.append(['b', 0, s * 5.6, g + h + 4.6, 48, 15.4, .7, 0, 0, s * -37]) for s in (-1, 1)]
    r = random.Random(3)
    for x in (-16.5, -5.5, 5.5, 16.5):
        for y in (-4.4, 4.4):
            k.box('trim', (x, y, g + 2.6), (8, 3.6, .3), None, .05); [k.box('timber', (x + u * 3.6, y + v * 1.4, g + 1.24), (.4, .4, 2.5), None, 0) for u in (-1, 1) for v in (-1, 1)]; [k.box('timber', (x, y + v * 1.7, g + 2.95), (8.2, .2, .6), None, 0) for v in (-1, 1)]; [k.box('timber', (x + u * 4.0, y, g + 2.95), (.2, 3.5, .58), None, 0) for u in (-1, 1)]; k.box('pale', (x, y, g + 2.86), (7.7, 3.2, .26), None, 0); B(k, x, y, g + 1.6, 8.2, 3.7, 3.2)
            kind = r.choice((1.0, 1.0, .75)); nn = int(6 / kind); [fishy(k, (x - 3.2 + 6.6 * i / (nn - 1), y + (.7 if j else -.7), g + 3.1), 82 + r.uniform(-10, 10), .92 * kind) for i in range(nn) for j in (0, 1)]
    for x, y in ((-11, 0), (11, 0)): k.ring('trim', [(0, g - .05), (2.2, g - .05), (2.5, g + 1.8), (2.25, g + 1.8), (2.1, g + 1.3), (0, g + 1.3)], 18, (x, y), 5, [.6, .7, 1, 1, .6, .5]); k.ring('iron', [(2.26, g + .5), (2.42, g + .52), (2.45, g + .74), (2.28, g + .76)], 18, (x, y), 1); k.ring('pane', [(2.12, g + 1.42), (0, g + 1.43)], 18, (x, y), 1, [1, 1.2]); k.col.append(['c', x, y, 2.4, g, g + 1.8])
    [lamp(k, x, y, g + h - .9, 1.2, True) for x, y in ((-11, -4.4), (0, 0), (11, 4.4))]; k.at['light'] = [[0, 0, g + h - 3.4], [-11, -4.4, g + h - 3.4]]; [crate(k, x, y, g, 2.3, a, 'fish' if i % 2 else None) for i, (x, y, a) in enumerate(((-21.2, 2.4, 5), (-21.0, 5.2, -8), (21.2, -4.6, 4), (21.0, -1.8, 90)))]; [B(k, x, y, g + 1, 2.4, 5, 2) for x, y in ((-21.1, 3.8), (21.1, -3.2))]; return k

def boatshed():
    """builder's shed over a slip: open at both gables, a hull on the blocks inside"""
    k = Kit('boatshed'); k.col = []; k.at = {}; w, d, g, h = 44, 26, .4, 14.5; slab(k, 'stone', w, d, -8, g, batter=.3); B(k, 0, 0, g / 2 - 4, w, d, g + 8)
    for x in (-20.8, -10.4, 0, 10.4, 20.8):
        for y in (-12, 12): k.beam('timber', (x, y, g - .1), (x, y, g + h), 1.1, 1.1, .1); B(k, x, y, g + 7, 1.1, 1.1, 14)
        k.beam('timber', (x, -12.4, g + h - .5), (x, 12.4, g + h - .5), .9, 1.2, .08); k.beam('timber', (x, 0, g + h), (x, 0, g + h + 9.4), .7, .7, .05)
    for s in (-1, 1): k.wall('board', (-21 if s < 0 else 21, s * 12), 0 if s < 0 else 180, 42, g + 1.0, 8, [], .5, True, 1, 0); B(k, 0, s * 11.75, g + 5, 42, .5, 8); [k.beam('timber', (-21.4, s * 12.1, q), (21.4, s * 12.1, q), .5, .6, .04) for q in (g + 1.0, g + 9.1)]; fq(k, 'board', [(-21, s * 12, g + 9), (21, s * 12, g + 9), (21, s * 11.5, g + 9), (-21, s * 11.5, g + 9)], UPZ, .8)
    H = Hull(43, 25, g + h, 11, prow=4, lift=3, eave=3.2); H.roof(k, 'tileb', 9, 4); k.beam('timber', (-21.4, 0, g + h + 9.2), (21.4, 0, g + h + 9.2), .9, 1, .06); [k.beam('timber', (-21.6, y, g + h - .2), (21.6, y, g + h - .2), .7, .9, .08) for y in (-12, 12)]; mossy(k, H, 7, sd=47); [k.col.append(['b', 0, s * 7.2, g + h + 5.8, 46, 19.6, .7, 0, 0, s * -37]) for s in (-1, 1)]
    ribs(k, (0, 0, g + 1.6), 28, 8.0, 5.4); [k.box('timber', (x, 0, g + .8), (1.4, 5.4, 1.7), None, .08) for x in (-9, 0, 9)]; [k.beam('timber', (x, s * 5.4, g - .05), (x, s * 3.0, g + 4.6), .4, .4, .04) for x in (-8, 0, 8) for s in (-1, 1)]; B(k, 0, 0, g + 3.4, 26, 7.0, 6.6); table(k, -14.4, -9.2, g, 9, 3); [k.box('trim', (15, 9.6 - .1 * i, g + .15 + .3 * i), (11, 1.7 - .1 * i, .3), (0, 0, 1.5 * (-1) ** i), 0, .85 + .04 * i) for i in range(6)]; B(k, 15, 9.4, g + 1, 11, 1.8, 2); barrel(k, 18.6, -9.4, g); barrel(k, 16.0, -9.8, g, .9); B(k, 17.3, -9.6, g + 1.4, 5, 2.4, 2.8); lampceil(k, -10.4, 0, g + h - 1.0, 1.4); lampceil(k, 10.4, 0, g + h - 1.0, 1.4); return k
def ribs(k, at, L, W, H_, plank=.55, mat='trim'):
    """boat hull being built: keel, ribs, planked lower half (double sided)"""
    x0, y0, z0 = at; n = 14; sec = lambda t: (max(.03, (1 - abs(t) ** 2.4)) * W / 2, .9 * abs(t) ** 3 * 2.2); P = lambda t, a, sd: V((x0 + t * L / 2, y0 + sd * sec(t)[0] * math.sin(a) ** .8, z0 + sec(t)[1] + H_ * (1 - math.cos(a)) * .92)); m = 7; top = math.radians(86); K = [V((x0 + t * L / 2, y0, z0 + sec(t)[1] - .1)) for t in [-1 + 2 * i / 12 for i in range(13)]]; [k.beam('timber', a, b, .5, .8, 0) for a, b in zip(K, K[1:])]; [k.beam('timber', K[i], K[i] + V((s * 1.3, 0, H_ * .98)), .5, .7, .05) for i, s in ((0, -1), (-1, 1))]
    for i in range(1, n):
        t = -1 + 2 * i / n
        for sd in (-1, 1): q = [P(t, top * j / m, sd) for j in range(m + 1)]; [k.beam('timber', a, b, .3, .42, 0, .95) for a, b in zip(q, q[1:])]
    for sd in (-1, 1):
        for j in range(int(m * plank) + 1):
            for i in range(n):
                t0, t1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; q = [P(t0, top * j / m, sd), P(t1, top * j / m, sd), P(t1, top * (j + 1) / m, sd), P(t0, top * (j + 1) / m, sd)]; nn = V((0, sd, -.6)); o = V((0, sd * .24, -.08)); fq(k, mat, [p + o for p in q], nn, .9, (1, 0, 0)); fq(k, mat, [p + o * .5 for p in q], -nn, .6, (1, 0, 0))

HALLKIT = dict(hall=hall, shop=shop, tea=tea, clinic=clinic, dojo=dojo, smithy=smithy, market=market, boatshed=boatshed)
def _v(k, inn): k.views = inn; return k
if __name__ == '__main__':
    IN = dict(shop=[((-7.5, -10.5, 7), (4, 8, 4)), ((12, 9, 9), (-6, -8, 3))], tea=[((0, -13, 7), (8, 8, 3)), ((-17, -10, 8), (4, 9, 3))], clinic=[((0, -11, 7), (-4, 10, 3)), ((15, 10, 9), (-8, -6, 3))], dojo=[((0, -17, 8), (0, 14, 7)), ((-26, 15, 9), (10, -6, 5))], hall=[((0, -45, 7), (0, 30, 10)), ((-30, 10, 8), (10, 20, 12))], smithy=[((8, -16, 6), (-6, 6, 5)), ((-12, -9, 8), (10, 6, 4))], market=[((-20, -15, 6), (2, 0, 4)), ((24, 3, 7), (-10, 0, 4))], boatshed=[((-27, -3, 7), (6, 0, 5)), ((19, 8, 8), (-6, -4, 4))])
    OUT = dict(shop=[((-22, -48, 14), (0, 0, 12)), ((40, 38, 30), (0, 0, 12))], tea=[((-30, -58, 16), (0, 0, 13)), ((46, 46, 30), (0, 0, 13))], clinic=[((-24, -48, 14), (0, 0, 11)), ((40, 40, 28), (0, 0, 11))], dojo=[((-44, -72, 22), (0, 0, 14)), ((60, 60, 44), (0, 0, 14))], hall=[((-78, -128, 40), (0, 0, 28)), ((-30, -96, 7), (4, -30, 18))], smithy=[((-26, -44, 14), (0, 0, 10)), ((38, 34, 28), (0, 0, 10))], market=[((-40, -50, 16), (0, 0, 9)), ((46, 40, 30), (0, 0, 9))], boatshed=[((-50, -46, 16), (0, 0, 11)), ((50, 40, 30), (0, 0, 11))])
    run({n: (lambda n=n, f=f: _v(f(), OUT[n] + IN[n])) for n, f in HALLKIT.items()})
