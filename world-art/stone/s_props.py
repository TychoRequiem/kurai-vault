"""Stone Village: dry plants (every tree checked by check_tree), street props, market stands, quarry and training ground pieces.
heavy.ps1 blender s_props.py <log> prev|check|export <out> <names|all>"""
import random, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s_halls import *
import random, nature as NA, crown as CR, infra as IF, round2 as R2
CR.RAMP.update(pine=((34, 42, 24), (78, 88, 46), (140, 144, 84)), bush=((52, 50, 28), (112, 102, 58), (170, 156, 98)), umb=((40, 46, 26), (92, 98, 52), (152, 152, 92)))
def N(n): k = Kit(n); k.col = []; k.at = {}; return k
def blade(k, p, d, L, w, mat='vegg', c0=.6, c1=1.1, curl=.35, thick=.12):
    """one solid leaf blade: three sided, bends over, ends in a point"""
    p, d = V(p), V(d).normalized(); s = d.cross(UPZ).normalized() if abs(d.z) < .98 else V((1, 0, 0)); up = s.cross(d).normalized(); P = [p, p + d * L * .5 + up * 0, p + d * L * .82 - UPZ * L * curl * .30, p + d * L - UPZ * L * curl]; W = [w * .7, w, w * .55]
    G = [(q - s * x / 2 + up * w * thick, q + s * x / 2 + up * w * thick, q - up * w * thick * 1.6) for q, x in zip(P, W)]; C = [c0, (c0 + c1) / 2, c1]
    for i in range(2): a, b = G[i], G[i + 1]; [fq(k, mat, [a[u], a[v], b[v], b[u]], n, [C[i], C[i], C[i + 1], C[i + 1]]) for u, v, n in ((0, 1, up), (1, 2, s - up * .5), (2, 0, -s - up * .5))]
    a, e = G[2], P[3]; [fq(k, mat, [a[u], a[v], e], n, [C[2], C[2], c1]) for u, v, n in ((0, 1, up), (1, 2, s - up * .5), (2, 0, -s - up * .5))]
def agave(n='agave', s=1.0, sd=2):
    k = N(n); r = random.Random(sd); lump(k, 'vegg', (0, 0, 0), .7 * s, .8 * s, 7, sd, .3, .6)
    for ring, (m, el, L) in enumerate(((9, .25, 3.0), (8, .75, 2.9), (6, 1.5, 2.5), (3, 4.0, 2.2))):
        for i in range(m): a = 2 * pi * (i + ring * .5) / m + r.uniform(-.12, .12); blade(k, (.35 * s * math.cos(a), .35 * s * math.sin(a), .25 * s + .12 * ring), (math.cos(a), math.sin(a), el), L * s * r.uniform(.85, 1.1), .62 * s, 'vegg', .55, 1.05 + .1 * ring, .10)
    return k
def grass(n='grass', sd=3, m=34, h=2.7, mat='straw'):
    k = N(n); r = random.Random(sd)
    for i in range(m): a = i * 2.4; q = .85 * math.sqrt((i + .5) / m); blade(k, (q * math.cos(a), q * math.sin(a), -.25), (math.cos(a) * (q * .75 + r.uniform(0, .25)), math.sin(a) * (q * .75 + r.uniform(0, .25)), 1), h * r.uniform(.55, 1.15), .15, mat if i % 4 else 'vegg', .45, 1.0, .55)
    k.ground = .5; return k
def grass_b(): return grass('grass_b', 8, 24, 1.8)
def pine_t(): return NA.pine('pine_t', [(0, 0, -1), (.8, .2, 10), (3.4, .4, 21), (2.6, -.6, 31), (4.6, 0, 40), (5.0, 0, 44)], [(.34, 190, 9.5, 2.6, 5.8), (.44, 15, 9.5, 1.8, 5.6), (.54, 100, 9.0, 2.0, 5.4), (.62, 280, 9.0, 1.8, 5.4), (.72, 200, 7.6, 1.6, 5.0), (.82, 40, 6.4, 1.4, 4.4)], 1.5, 6.8, 21)
def stonelump(n, sd, parts):
    k = N(n)
    for i, (x, y, rx, ry, h) in enumerate(parts): q = NA.boulder('q', rx, ry, h, sd + i, 26); merge(k, q, (x, y, 0)); k.col += [[c[0], c[1] + x, c[2] + y, *c[3:]] for c in q.col]
    for m in ('moss', 'shoreb'): k.m.setdefault('rock', []).extend(k.m.pop(m, []))
    return k
def bould_a(): return stonelump('bould_a', 5, [(0, 0, 4.2, 3.4, 4.6), (4.0, -1.6, 1.9, 1.6, 1.8)])
def bould_b(): return stonelump('bould_b', 9, [(0, 0, 6.4, 4.8, 7.6), (-6.2, 1.4, 3.2, 2.8, 3.4), (4.4, -4.2, 2.2, 1.8, 2.0)])
def bould_c(): return stonelump('bould_c', 14, [(0, 0, 2.2, 1.8, 1.9), (2.3, .8, 1.2, 1.0, 1.0)])
def cap(k, x, y, z, R, rise, n=3, wall=None): return steproof(k, R, z, rise, n, (x, y), wall=wall or R - .9, seg=20, top=.4, solid=False)
def well():
    k = N('well'); k.ring('stone', [(3.6, -1), (3.4, .3), (3.0, .5), (2.9, 2.6), (3.2, 2.7), (3.2, 3.2), (2.2, 3.2), (2.15, .8), (0, .8)], 20, (0, 0), 2, [.6, .9, .95, 1, 1, 1, .9, .4, .35]); k.ring('pane', [(2.2, 1.5), (0, 1.51)], 16, (0, 0), 1, 1 and [1, 1.1]); [k.beam('timber', (s * 2.7, 0, 2.6), (s * 2.7, 0, 9.9), .55, .55, .06) for s in (-1, 1)]; k.beam('timber', (-3.75, 0, 9.7), (3.75, 0, 9.7), .5, .5, .05); k.tube('timber', [(-3.4, 0, 7.4), (3.4, 0, 7.4)], .28, 8, 1, True, 1); k.tube('rope', [(-.8, 0, 7.4), (.8, 0, 7.4)], .42, 8, 1, True, 2); k.tube('rope', [(.3, -.4, 7.4), (.3, -.4, 4.4)], .07, 5, 1, True, 1)
    k.ring('trim', [(0, 3.3), (.5, 3.3), (.62, 4.4), (.5, 4.4), (.42, 3.6), (0, 3.6)], 10, (.3, -.4), 1, [.6, .8, 1, .9, .5, .5]); k.tube('iron', [(-.25, -.4, 4.25), (.3, -.4, 4.9), (.85, -.4, 4.25)], .05, 5, 1, True, 1); z = cap(k, 0, 0, 9.9, 4.4, 3.0, 4); knob(k, 0, 0, z, .5); k.col += [['c', 0, 0, 3.2, 0, 3.2], ['c', 0, 0, 3.6, 9.8, 12]]; [B(k, s * 2.7, 0, 6.5, .5, .5, 7) for s in (-1, 1)]; return k
def notice():
    k = N('notice'); [k.beam('timber', (s * 3.0, 0, -.4), (s * 3.0, 0, 8.4), .55, .55, .06) for s in (-1, 1)]; [k.box('stone', (s * 3.0, 0, .3), (1.5, 1.5, 1.0), None, .14) for s in (-1, 1)]; k.box('board', (0, 0, 4.9), (5.6, .3, 3.8), None, .04, 1.1, (1, 0, 0)); [k.box('timber', (0, 0, z), (6.2, .42, .3), None, .03) for z in (3.0, 6.8)]; [k.box('sail', (x, -.19, z), (w, .05, h), (0, a, 0), 0) for x, z, w, h, a in ((-1.8, 5.3, 1.0, 1.5, 3), (-.4, 5.1, 1.1, 1.8, -2), (1.3, 5.5, 1.3, 1.1, 2), (1.5, 4.1, 1.0, 1.0, -4), (-1.6, 3.9, .9, .8, 1))]
    for i in range(3): k.box('tile', (0, 0, 8.4 + .42 * i), (8.0 - 1.1 * i, 2.8 - .8 * i, .5), None, .1, 1 - .05 * i)
    B(k, 0, 0, 4, 6, .6, 8); return k
def shrine():
    """small wayside shrine: a clay niche with a stepped cap"""
    k = N('shrine'); slab(k, 'stone', 7, 6.4, -1.2, .8, batter=.3); rwall(k, 'plaster', 2.6, 2.2, .7, 6.0, [(270, 2.4, 2.4, 5.0)], 24, .7, nz=2, cols=(.75, 1)); k.ring('coal', [(1.4, 2.3), (1.4, 5.2)], 16, (0, .2), 1); k.ring('stone', [(1.9, 2.4), (0, 2.42)], 16, (0, 0), 1); z = steproof(k, 3.6, 5.9, 3.4, 5, wall=2.2, seg=24, top=.4, solid=False); knob(k, 0, 0, z, .5); k.ring('stone', [(0, 2.4), (.5, 2.4), (.45, 3.1), (.55, 3.4), (.32, 3.9), (0, 4.1)], 10, (0, -.4), 1); [k.ring('paper', [(0, 2.44), (.14, 2.44), (.12, 2.9), (0, 3.0)], 6, (s * .8, -1.2), 1) for s in (-1, 1)]; [k.ring('bronze', [(0, .78), (.4, .78), (.55, 1.3), (0, 1.3)], 9, (s * 2.2, -2.5), 1) for s in (-1, 1)]; B(k, 0, 0, .3, 7, 6.4, 1.6); k.col.append(['c', 0, 0, 2.7, .8, 9]); k.at['light'] = [[0, -2.0, 3.6]]; return k
def lpost():
    k = N('lpost'); k.ring('stone', [(1.7, -.8), (1.5, .4), (1.0, .8), (.8, 1.6), (0, 1.6)], 12, (0, 0), 1, [.6, .9, 1, 1, 1]); k.beam('timber', (0, 0, .8), (0, 0, 13.4), .8, .8, .1); k.beam('timber', (0, .7, 12.6), (0, -3.0, 12.6), .45, .55, .05); k.beam('timber', (0, -.2, 10.4), (0, -2.2, 12.5), .35, .4, .04); lamp(k, 0, -2.5, 12.4, 1.6, True); z = steproof(k, 1.5, 13.3, 1.5, 3, wall=.4, seg=14, top=.2, solid=False); B(k, 0, 0, 6.5, 1.0, 1.0, 13); k.at['light'] = [[0, -2.5, 9.8]]; return k
def lstone():
    k = N('lstone'); k.ring('stone', [(0, -.6), (1.8, -.6), (1.7, .6), (1.1, 1.0), (.8, 1.6), (.7, 3.6), (1.3, 4.3), (1.4, 4.8), (0, 4.8)], 14, (0, 0), 1, [.6, .7, 1, 1, .8, .9, 1, 1, .9]); [k.box('plaster', (sx * .86, sy * .86, 5.7), (.42, .42, 2.0), None, .05) for sx in (-1, 1) for sy in (-1, 1)]; k.ring('paper', [(0, 4.75), (.66, 4.75), (.66, 6.6), (0, 6.6)], 10, (0, 0), 1); z = steproof(k, 2.1, 6.55, 1.9, 4, wall=.9, seg=18, top=.3, solid=False); knob(k, 0, 0, z, .3); k.col.append(['c', 0, 0, 1.4, 0, 8.4]); k.at['light'] = [[0, 0, 5.8]]; return k
def bunting():
    """two tall poles with ropes full of small flags, all of it far above head height"""
    k = N('bunting'); L = 34; r = random.Random(3)
    for s in (-1, 1): k.tube('timber', [(s * L / 2, 0, -1), (s * L / 2, 0, 21)], [.62, .38], 9, 1, True, 1); k.ring('stone', [(1.6, -.6), (1.5, .8), (.9, 1.2), (0, 1.2)], 12, (s * L / 2, 0), 1, [.6, 1, 1, 1]); k.beam('timber', (s * L / 2, -1.8, 19.4), (s * L / 2, 1.8, 19.4), .34, .34, .04); knob(k, s * L / 2, 0, 21.2, .45); [k.ring('rope', [(.48, q), (.62, q + .14), (.48, q + .28)], 9, (s * L / 2, 0), 3) for q in (15.4, 15.7, 16.0)]; B(k, s * L / 2, 0, 10, 1.1, 1.1, 21)
    for y, sag in ((-1.6, 3.2), (1.6, 2.4)):
        zz = lambda x: 19.4 - sag * (1 - (2 * x / L) ** 2); n = 20; P = [V((-L / 2 + L * i / n, y, zz(-L / 2 + L * i / n))) for i in range(n + 1)]; k.tube('rope', P, .08, 5, 1, True, 2)
        for i in range(1, n): p = P[i]; m = ('cloth', 'sail', 'gold', 'blue', 'rust')[(i + (y > 0) * 2) % 5]; w, h = .62, 1.7; b = r.uniform(-.25, .25); q = [p + V((-w, 0, .02)), p + V((w, 0, .02)), p + V((0, b, -h))]; fq(k, m, q, (0, -1, 0)); fq(k, m, [v + V((0, .06, 0)) for v in q], (0, 1, 0), .85)
    return k
def planter(): k = N('planter'); k.ring('stone', [(3.4, -.6), (3.3, .4), (3.0, .7), (2.9, 1.9), (3.3, 2.1), (3.3, 2.6), (2.6, 2.6), (2.55, 2.1)], 16, (0, 0), 2, [.6, .9, .9, 1, 1, 1, .9, .6]); k.ring('dust', [(2.6, 2.15), (0, 2.35)], 14, (0, 0), 1, [.7, .95]); q = agave('q', 1.0, 6); merge(k, q, (0, 0, 2.2)); k.col.append(['c', 0, 0, 3.2, -.3, 2.6]); return k
def cart():
    k = IF.cart(); return k
def crates(): k = N('crates'); crate(k, 0, 0, 0, 2.6, 6); crate(k, 2.9, .3, 0, 2.3, -9); crate(k, .2, .1, 2.09, 2.0, 24); crate(k, -1.0, -2.6, 0, 2.0, 40); B(k, 1.2, .1, 1.1, 5.4, 2.8, 2.2); B(k, .2, .1, 3, 2.1, 2.1, 1.7); B(k, -1, -2.6, .85, 2.1, 2.1, 1.7); return k
def stall_c(): k = R2.stall('stall_c', ('rust', 'gold'), 'ware'); return k
def stall_b(): return R2.stall('stall_b', ('cloth', 'sail'), 'veg')
def stall_d():
    """potter's stand"""
    k = N('stall_d'); w, d = 9.6, 5.6; stallframe(k, w, d, 9.3, 10.9, ('blue', 'sail')); [k.box('trim', (0, y, z), (w - .8, 1.7, .24), None, .04) for y, z in ((-1.9, 2.0), (-.3, 3.2), (1.3, 4.4))]; [k.box('board', (s * (w / 2 - .5), y, z / 2), (.24, 1.6, z), None, 0, .95, (0, 0, 1)) for s in (-1, 1) for y, z in ((-1.9, 2.0), (-.3, 3.2), (1.3, 4.4))]; r = random.Random(4)
    for y, z in ((-1.9, 2.1), (-.3, 3.3), (1.3, 4.5)): [pot(k, -3.4 + 1.35 * i, y, z, r.uniform(.42, .60), r.choice(('stone', 'verdi', 'clayb', 'band', 'plaster'))) for i in range(6)]
    B(k, 0, -.3, 2, w - .8, 4.8, 4); lamp(k, w / 2 - .9, -2.8, 9.25, .9, True); pot(k, 5.9, -1.6, 0, 1.1, 'band'); pot(k, 6.2, 1.0, 0, .85, 'clayb'); B(k, 6, -.4, 1.1, 2.2, 4.4, 2.2); return k
def steps2(k):
    """two-step display: four free places of 4 x 2 studs, front step top 2.6, rear step top 3.6"""
    k.box('board', (0, -1.6, 1.2), (8.6, 1.9, 2.4), None, .04, 1.05, (0, 0, 1)); k.box('trim', (0, -1.62, 2.49), (9.0, 2.1, .22), None, .04); k.box('board', (0, .45, 1.7), (8.6, 1.9, 3.4), None, .04, .95, (0, 0, 1)); k.box('trim', (0, .43, 3.49), (9.0, 2.1, .22), None, .04); B(k, 0, -1.6, 1.3, 9, 2.1, 2.6); B(k, 0, .45, 1.8, 9, 2.1, 3.6)
def display(): k = N('display'); steps2(k); [k.box('iron', (x, -2.58, 1.3), (.2, .12, 2.3), None, 0) for x in (-3.6, 3.6)]; return k
def stall_e(n='stall_e', mats=('blue', 'gold')):
    k = N(n); w, d = 10.4, 5.8; R2.stallframe(k, w, d, 9.6, 11.2, mats); steps2(k); [k.beam('timber', (x, 2.2, 0), (x, 2.2, 4.9), .3, .3, .03) for x in (-4.2, 4.2)]; k.beam('timber', (-4.5, 2.2, 4.9), (4.5, 2.2, 4.9), .3, .3, .03); B(k, 0, 2.2, 2.4, 9, .4, 5); return k
def stall_f(): return stall_e('stall_f', ('rust', 'sail'))
def lowwall(n='lowwall', sd=4, L=10.6):
    """dry-stacked yard wall, 2.7 high"""
    k = N(n); r = random.Random(sd)
    for i, (z, h, w) in enumerate(((.25, 1.1, 1.7), (1.15, .85, 1.45), (1.95, .8, 1.25))):
        x = -L / 2 + (.0 if i % 2 else .5) * r.uniform(.6, 1.2)
        while x < L / 2 - .7: l = min(r.uniform(1.5, 2.7), L / 2 - x); k.box('stone', (x + l / 2, r.uniform(-.09, .09), z), (l - .05, w + r.uniform(-.15, .15), h), (0, r.uniform(-2, 2), r.uniform(-4, 4)), .13, r.uniform(.78, 1.05)); x += l
    x = -L / 2 - .1
    while x < L / 2 - .4: l = min(r.uniform(2.2, 3.4), L / 2 + .1 - x); k.box('stone', (x + l / 2, 0, 2.5), (l - .06, 1.7, .42), (0, r.uniform(-1.5, 1.5), r.uniform(-3, 3)), .11, r.uniform(.9, 1.1)); x += l
    B(k, 0, 0, 1.2, L, 1.5, 3.0); return k
def lowwall_b(): return lowwall('lowwall_b', 11, 8.4)
def barber():
    """open barber stand: chair, mirror, shelf (free place for a small plate at x 1.9) under a round roof"""
    k = N('barber'); k.ring('stone', [(5.4, -.6), (5.2, .35), (4.9, .5), (0, .5)], 28, (0, 0), 2, [.6, .95, 1, 1]); k.beam('timber', (0, 3.4, 0), (0, 3.4, 10.6), .7, .7, .08); [k.beam('timber', (s * 3.6, -1.6, 0), (s * 3.6, -1.6, 10.6), .5, .5, .06) for s in (-1, 1)]; cap(k, 0, 0, 10.3, 5.8, 3.4, 4, wall=3.2); [k.beam('timber', (s * 3.6, -1.6, 10.2), (0, 3.4, 10.2), .4, .4, .04) for s in (-1, 1)]; k.beam('timber', (-3.6, -1.6, 10.2), (3.6, -1.6, 10.2), .4, .4, .04)
    k.box('board', (0, 2.9, 2.0), (5.4, 1.5, 3.1), None, .05, 1, (0, 0, 1)); k.box('trim', (0, 2.8, 3.62), (5.8, 1.9, .24), None, .05); k.disc('bronze', (0, 2.92, 6.2), (0, -1, 0), 1.7, .3, 28); k.disc('pane', (0, 2.74, 6.2), (0, -1, 0), 1.45, .06, 28); [pot(k, x, 2.9, 3.7, s, m) for x, s, m in ((-2.2, .34, 'verdi'), (-1.5, .26, 'bronze'))]; bowl(k, -.2, 2.6, 3.74, .4, 'plaster')
    k.box('timber', (0, -.9, 1.1), (.7, .7, 1.5), None, .06); k.box('trim', (0, -.9, 1.9), (2.3, 2.2, .4), None, .1); k.box('rust', (0, -.9, 2.2), (2.0, 1.9, .3), None, .1); k.box('timber', (0, -2.0, 3.4), (2.2, .3, 2.8), None, .1); B(k, 0, 2.9, 2.0, 5.6, 1.6, 4); B(k, 0, -.9, 1.3, 2.3, 2.4, 2.4); k.col += [['c', 0, 0, 5.2, -1, .5]]; [B(k, x, y, 5, .7, .7, 10) for x, y in ((0, 3.4), (3.6, -1.6), (-3.6, -1.6))]; return k
def kiln():
    """beehive kiln with a chimney, wood and fresh pots beside it"""
    k = N('kiln'); k.ring('stone', [(6.4, -1), (6.2, 1.2), (5.8, 1.5), (0, 1.5)], 28, (0, 0), 2, [.6, .95, 1, 1]); rwall(k, 'clayb', 5.4, 5.0, 1.4, 5.4, [(270, 3.0, 1.4, 4.6)], 28, 1.0, nz=1, cols=(.7, 1)); k.ring('clayb', [(5.0, 5.4), (4.5, 7.6), (3.3, 9.4), (1.6, 10.6), (0, 10.9)], 28, (0, 0), 2, [1, 1, .95, .9, .8]); k.ring('stone', [(1.5, 10.2), (1.2, 14.4), (1.5, 14.6), (1.5, 15.2), (1.0, 15.2), (.9, 14.0), (0, 14.0)], 14, (0, .6), 1, [.8, 1, 1, 1, .8, .3, .2]); k.ring('coal', [(3.8, 1.55), (3.8, 5.6)][::-1], 20, (0, 0), 1, [.6, .6]); f = rfr(5.3, 270, 1.4); [k.box('stone', f(s * 1.9, .1, 1.7), (1.0, 1.5, 3.4), f.R, .15) for s in (-1, 1)]; k.box('stone', f(0, .1, 3.8), (5.4, 1.6, 1.0), f.R, .15); [lump(k, 'ember' if i % 2 else 'coal', (-1.0 + .5 * i, -4.0 + .3 * (i % 3), 1.45), .5, .5, 6, i, .1) for i in range(5)]
    k.col.append(['c', 0, 0, 5.6, -1, 9]); k.at['fire'] = [[0, -3.9, 2.2]]; k.at['light'] = [[0, -6.4, 3.4]]; [k.tube('timber', [(6.8, -2.6 + .62 * i + .31 * j, .3 + .54 * j), (10.4, -2.6 + .62 * i + .31 * j, .3 + .54 * j)], .32, 7, U(.8, 1.1), True, 1) for j in range(3) for i in range(5 - j)]; B(k, 8.6, -1.4, .8, 3.8, 3.2, 1.8); [pot(k, x, y, 0, s, m) for x, y, s, m in ((-7.6, -1.4, 1.0, 'band'), (-8.4, .8, .8, 'clayb'), (-7.0, -3.4, .7, 'plaster'))]; B(k, -7.7, -1.2, 1, 3, 5, 2); return k
def railing():
    """timber rail, 12 long along X"""
    k = N('railing'); [k.beam('timber', (x, 0, -.7), (x, 0, 3.4), .5, .5, .05) for x in (-5.8, 0, 5.8)]; [k.beam('timber', (-6.1, 0, z), (6.1, 0, z), .3, .36, .03) for z in (3.0, 1.6)]; B(k, 0, 0, 1.7, 12, .5, 3.6); return k
def target():
    """straw round on a leaning frame"""
    k = N('target'); [k.beam('timber', (s * 1.7, .9, -.3), (s * .5, -.2, 6.6), .34, .34, .04) for s in (-1, 1)]; k.beam('timber', (0, 2.6, -.3), (0, -.1, 6.4), .34, .34, .04); k.beam('timber', (-1.4, .62, 1.6), (1.4, .62, 1.6), .28, .3, .03); f = Fr((0, .0, 4.2), (0, -1, .18)); k.disc('straw', f(0, .1, 0), f.n, 2.1, .7, 22); [k.disc(m, f(0, .1 + .36 + .02 * i, 0), f.n, r, .06, 22) for i, (m, r) in enumerate((('sail', 1.7), ('cloth', 1.2), ('sail', .75), ('cloth', .35)))]; B(k, 0, .4, 3.2, 4.2, 2.2, 6.4); return k
def crane():
    """quarry hoist: mast, arm, rope and a cut block on the ground"""
    k = N('crane'); k.box('stone', (0, 0, .5), (5, 5, 1.8), None, .2); k.beam('timber', (0, 0, 1), (0, 0, 20), 1.2, 1.2, .12); k.beam('timber', (0, .6, 9), (0, -11.5, 18.4), .9, 1.0, .1); k.beam('timber', (0, 0, 19.4), (0, -10.6, 17.9), .3, .3, 0) if False else None; rope(k, (0, 0, 19.6), (0, -11.2, 18.2), .3, .14); [k.beam('timber', (s * 4.2, 3.8, .1), (0, .1, 11), .6, .6, .06) for s in (-1, 1)]; [k.box('stone', (s * 4.2, 3.8, .2), (1.8, 1.8, 1.0), None, .15) for s in (-1, 1)]; k.disc('timber', (0, -10.8, 17.6), (1, 0, 0), .9, .5, 12); k.tube('rope', [(0, -10.8, 17.4), (0, -10.8, 7.0)], .13, 6, 1, True, 1); [k.tube('rope', [(0, -10.8, 7.0), (sx * 1.7, -10.8, 3.6), (sx * 1.8, -10.8, .2)], .11, 5, 1, True, 1) for sx in (-1, 1)]; k.box('stone', (0, -10.8, 1.7), (3.4, 3.0, 3.6), None, .12, 1.05); k.box('timber', (1.6, .9, 4.2), (1.2, 2.4, .6), None, .05); k.disc('rope', (.95, 0, 4.2), (1, 0, 0), .8, 1.0, 12); B(k, 0, 0, 10, 1.4, 1.4, 20); B(k, 0, 0, .5, 5, 5, 1.8); B(k, 0, -10.8, 1.7, 3.4, 3, 3.6); return k
def cutblocks():
    k = N('cutblocks'); r = random.Random(2)
    for x, y, z, sx, sy, sz, a in ((0, 0, 0, 4.2, 3.2, 2.8, 4), (4.6, .6, 0, 3.4, 3.0, 2.6, -7), (2.2, .4, 2.7, 4.4, 2.8, 2.4, 9), (-3.8, -1.8, 0, 2.6, 2.2, 2.0, 30)): k.box('stone', (x, y, z + sz / 2 - .05), (sx, sy, sz), (0, 0, a), .12, r.uniform(.9, 1.05)); B(k, x, y, z + sz / 2, sx, sy, sz, a)
    return k
def waterwheel(): pass
def oretub(): k = N('oretub'); k.box('board', (0, 0, 1.8), (4.6, 3.0, 2.0), None, .05, 1, (1, 0, 0)); [k.box('iron', (x, 0, 1.8), (.24, 3.2, 2.2), None, 0) for x in (-1.9, 0, 1.9)]; [lump(k, 'rock' if i % 3 else 'bronze', (-1.6 + .8 * (i % 5), -.8 + .8 * (i // 5), 2.7), .62, .8, 7, i, .2) for i in range(15)]; [k.disc('iron', (x, s * 1.6, .75), (0, 1, 0), .75, .3, 14) for x in (-1.4, 1.4) for s in (-1, 1)]; [k.beam('iron', (x, -1.6, .75), (x, 1.6, .75), .2, .2, 0) for x in (-1.4, 1.4)]; B(k, 0, 0, 1.5, 4.8, 3.4, 3.2); return k
def ladder():
    """timber ladder on a rock wall: foot under water or on the ground, top hooks over the rim (z 0 = rim)"""
    k = N('ladder'); H = 20; [k.beam('timber', (s * 1.3, -.8, -H), (s * 1.3, -.8, 3.0), .36, .36, .04) for s in (-1, 1)]; [k.beam('trim', (-1.4, -.8, -H + .8 + 1.15 * i), (1.4, -.8, -H + .8 + 1.15 * i), .26, .26, .02) for i in range(19)]; [k.beam('timber', (s * 1.3, -.9, z), (s * 1.3, 1.2, z), .3, .3, .03) for s in (-1, 1) for z in (.35,)]; k.at['truss'] = [[0, -.8, -8.6, 2.4, 1.4, 22]]; k.ground = -10; return k
def cliffwin():
    """window row cut into a rock wall: a clay frame block that sinks into the rock (front y 0)"""
    k = N('cliffwin'); w, h = 15, 8.4; k.box('plaster', (0, 3.0, h / 2), (w, 6.4, h), None, .3); k.box('band', (0, 2.9, h + .25), (w + .8, 6.6, .7), None, .1); k.box('stone', (0, 2.8, -.3), (w + 1, 7, .9), None, .15); k.box('stone', (0, 2.8, h + .9), (w + 1.8, 7.4, .9), None, .2)
    for i, x in enumerate((-5.2, -1.75, 1.75, 5.2)): f = Fr((x, -.2, 2.2), (0, -1, 0)); wframe(k, Fr((x, -.35, 2.2), (0, -1, 0)), 1.9, 4.2, i in (1, 2), dep=.12, bars=1, cross=1)
    B(k, 0, 3, h / 2, w, 6.4, h + 2); k.ground = 0; return k
def drybush():
    k = NA.shrub(); return k
def loops(): pass
PLANTS = dict(pine_a=NA.pine_a, pine_b=NA.pine_b, pine_c=NA.pine_c, pine_t=pine_t, shrub=NA.shrub)
PROPS_ = dict(barber=barber, lowwall=lowwall, lowwall_b=lowwall_b, display=display, stall_e=stall_e, stall_f=stall_f, agave=agave, grass=grass, grass_b=grass_b, bould_a=bould_a, bould_b=bould_b, bould_c=bould_c, well=well, notice=notice, shrine=shrine, lpost=lpost, lstone=lstone, bunting=bunting, planter=planter, cart=cart, crates=crates, stall_b=stall_b, stall_c=stall_c, stall_d=stall_d, kiln=kiln, railing=railing, target=target, crane=crane, cutblocks=cutblocks, oretub=oretub, ladder=ladder, cliffwin=cliffwin, laundry=IF.laundry, barrels=IF.barrels, bench_=IF.bench_, sign_=IF.sign_, sacks=R2.sacks, pots=R2.pots, tableout=R2.tableout, woodpile=R2.woodpile)
PK = {**{n: NA.guarded(n, f) for n, f in PLANTS.items()}, **PROPS_}
if __name__ == '__main__': run(PK)
