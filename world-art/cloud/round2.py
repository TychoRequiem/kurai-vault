"""Mist round two: furnishing layers for the walk-in rooms (same origin as the building), a repaired clinic, street, water and forest props.
blender -b --python round2.py -- prev|check|export <out> <names|all>"""
import os, sys, inspect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import halls_m as HM
from nature import *
from halls_m import *
MAT.update(warm=('lime', (.93, .80, .62), 20), sage=('lime', (.74, .82, .70), 20), clay=('lime', (.80, .52, .40), 20), wshop=('lime', (.93, .80, .62), 20), wtea=('lime', (.80, .52, .40), 20), wclin=('lime', (.74, .82, .70), 20), wdojo=('lime', (.93, .80, .62), 20), whall=('lime', (.58, .74, .90), 20), wsmith=('block', (.80, .74, .68), 14), golds=('linen', (.86, .62, .22), 4), green=('linen', (.30, .44, .28), 4), branch=('drift', (.62, .46, .36), 10), logb=('drift', (.62, .46, .36), 10), soil=('lime', (.34, .23, .16), 6), greenl=('linen', (.46, .66, .28), 3))
PLAIN.update(lily=((.10, .22, .10), .55, 0), bloom=((.75, .55, .62), .6, 0), fishd=((.13, .19, .23), .35, .2), coal=((.03, .03, .035), .9, 0), ink=((.05, .07, .09), .9, 0), veg=((.42, .20, .06), .7, 0), vegg=((.12, .26, .08), .8, 0))
TILE.update({m: v[2] for m, v in MAT.items()}); TILE.update({m: 8 for m in PLAIN})
def N(n): k = Kit(n); k.col = []; k.at = {}; return k
def IN(x, y, z, nx, ny): return Fr((x, y, z), (nx, ny, 0))
# ---------------------------------------------------------------- shared pieces
def lining(k, w, d, z, h, mat, holes, t=.745):
    """thin inner skin in the room's own colour, same openings as the wall"""
    for i, (x, y, a, L) in enumerate(box4(w, d)):
        q = Kit('q'); H = holes.get(i, []); p, dd, n = q.wall(mat, (x, y), a, L, z, h, [(L / 2 + u - ww / 2, L / 2 + u + ww / 2, z + b, z + b + hh) for u, ww, b, hh in H], t, True, 1, 1)
        k.m.setdefault(mat, []).extend([e for e in q.m[mat] if all(abs((v - p).dot(n) + t) < 1e-3 for v in e[0])])
def wainscot(k, w, d, z, h, holes, mat='board', cap='timber', t=.7):
    for i, (x, y, a, L) in enumerate(box4(w, d)):
        cuts = sorted((L / 2 + u - ww / 2 - .55, L / 2 + u + ww / 2 + .55) for u, ww, b, hh in holes.get(i, []) if b == 0); u0 = t; R = rz(a); q = V((x, y, 0)); dd = V((math.cos(math.radians(a)), math.sin(math.radians(a)), 0)); n = V((dd.y, -dd.x, 0))
        for s0, s1 in cuts + [(L - t, L)]:
            if s0 - u0 > .3: m = q + dd * ((u0 + s0) / 2) - n * (t + .09); k.box(mat, m + UPZ * (z + h / 2), (s0 - u0, .2, h), R, 0, .95, (0, 0, 1)); k.box(cap, m - n * .06 + UPZ * (z + h), (s0 - u0, .36, .3), R, .04); k.box(cap, m - n * .03 + UPZ * (z + .22), (s0 - u0, .28, .44), R, 0, .8)
            u0 = s1
def pot(k, x, y, z, s=.5, mat='stone', wide=1.0): k.ring(mat, [(0, z), (s * .62, z), (s * wide, z + s * .9), (s * .85 * wide, z + s * 1.6), (s * .48, z + s * 1.95), (s * .58, z + s * 2.15), (s * .40, z + s * 2.15), (0, z + s * 1.8)], 10, (x, y), 1, [.5, .7, 1, 1, .85, 1, .6, .4])
def bowl(k, x, y, z, s=.35, mat='stone'): k.ring(mat, [(0, z), (s * .5, z), (s, z + s * .75), (s * .88, z + s * .75), (0, z + s * .3)], 9, (x, y), 1, [.6, .75, 1, .8, .6])
def sack(k, x, y, z, s=1.0, mat='rope', a=0):
    k.ring(mat, [(0, z - .05), (.85 * s, z - .05), (1.08 * s, z + .5 * s), (1.0 * s, z + 1.3 * s), (.55 * s, z + 1.85 * s), (.26 * s, z + 2.0 * s), (.5 * s, z + 2.35 * s), (0, z + 2.25 * s)], 10, (x, y), 2, [.5, .65, .95, 1, .9, .7, 1, .7]); k.ring('rope', [(.24 * s, z + 1.93 * s), (.36 * s, z + 2.0 * s), (.24 * s, z + 2.08 * s)], 8, (x, y), 1)
def rolls(k, x, y, z, n=4, L=2.6, r=.32, a=0, mats=('cloth', 'rust', 'sail', 'gold', 'green')):
    R = rz(a); i = 0
    for row in range(3):
        for j in range(n - row): c = V((x, y, z)) + R @ V((0, (j - (n - row - 1) / 2) * r * 2.02, r + row * r * 1.72)); k.disc(mats[i % len(mats)], c, R @ V((1, 0, 0)), r, L, 9, .95); k.disc('timber', c, R @ V((1, 0, 0)), r * .3, L + .24, 6); i += 1
def hscroll(k, f, w=2.4, h=5.6, z=0, tone='sail', pic=0):
    """hanging wall scroll with an ink picture; f on the wall, z = lower rod"""
    k.box(tone, f(0, .10, z + h / 2), (w, .08, h), f.R, 0); k.box('sail', f(0, .15, z + h * .52), (w * .74, .06, h * .66), f.R, 0, 1.1) if tone != 'sail' else None; [k.beam('timber', f(-w / 2 - .2, .16, z + q), f(w / 2 + .2, .16, z + q), .24, .24, .03) for q in (0, h)]; k.tube('rope', [f(-w * .32, .12, z + h), f(0, .10, z + h + .7), f(w * .32, .12, z + h)], .04, 4, 1, True, 1)
    P = lambda L, zz=.19: [fq(k, 'ink', [f(u * w * .37, zz, z + h * (.20 + .62 * v)) for u, v in q], f.n) for q in L]
    if pic == 0: P([[(-.9, .05), (-.2, .05), (-.45, .62), (-.55, .62)], [(-.3, .05), (.95, .05), (.42, .88), (.22, .84)]]); P([[(-.95, -.02), (.95, -.02), (.95, .015), (-.95, .015)]])
    elif pic == 1: P([[(-.10, .0), (.06, .0), (.02, .95), (-.04, .95)]]); P([[(.0, .15 + .2 * i), (.75 * (-1) ** i, .28 + .2 * i), (.55 * (-1) ** i, .20 + .2 * i)] for i in range(4)])
    else: P([[(-.8 + .1 * i, .15 + .25 * i), (.7, .22 + .25 * i), (.7, .30 + .25 * i), (-.8 + .1 * i, .25 + .25 * i)] for i in range(3)])
def noren(k, f, w, top, drop=2.9, mat='cloth', n=3, mark=True):
    """split door curtain on a rod just inside the frame"""
    k.beam('timber', f(-w / 2 - .1, -.55, top), f(w / 2 + .1, -.55, top), .2, .2, .02); g = w / n
    for i in range(n):
        x0, x1 = -w / 2 + g * i + .06, -w / 2 + g * (i + 1) - .06; d_ = drop * (1 - .05 * (i % 2)); b = .10 * (-1) ** i
        for z0, z1, o0, o1 in ((top, top - d_ * .5, 0, b), (top - d_ * .5, top - d_, b, b * .4)):
            q = [(x0, o1, z1), (x1, o1, z1), (x1, o0, z0), (x0, o0, z0)]; fq(k, mat, [f(x, -.52 + o, z) for x, o, z in q], f.n, [.85, .85, 1, 1]); fq(k, mat, [f(x, -.58 + o, z) for x, o, z in q], -f.n, [.75, .75, .9, .9])
        if mark: m = (x0 + x1) / 2; [fq(k, 'sail', [f(m - .42 + t, -.49 + s_ * .10 + b * .8, top - d_ * (.40 + .14 * j)), f(m + .42 - t, -.49 + s_ * .10 + b * .8, top - d_ * (.40 + .14 * j)), f(m + .42 - t, -.49 + s_ * .10 + b * .8, top - d_ * (.35 + .14 * j)), f(m - .42 + t, -.49 + s_ * .10 + b * .8, top - d_ * (.35 + .14 * j))], f.n) for j, t in ((0, .1), (1, 0), (2, .14)) for s_ in (0,)]
ICON = dict(cup=[[(-.8, .2), (.8, .2), (.55, -.7), (-.55, -.7)], [(.8, .1), (1.15, .1), (1.0, -.35), (.68, -.35)], [(-.35, .4), (-.15, .4), (-.3, .95), (-.45, .9)], [(.15, .4), (.35, .4), (.2, .95), (.05, .9)]], sword=[[(-.10, -.2), (.10, -.2), (.13, .8), (.0, 1.05), (-.10, .85)], [(-.45, -.36), (.45, -.36), (.45, -.2), (-.45, -.2)], [(-.09, -.95), (.09, -.95), (.09, -.36), (-.09, -.36)]],
    leaf=[[(0, -.95), (.45, -.3), (.5, .25), (0, 1.0), (-.5, .25), (-.45, -.3)]], bag=[[(-.65, -.8), (.65, -.8), (.8, -.2), (.3, .35), (-.3, .35), (-.8, -.2)], [(-.42, .45), (.42, .45), (.55, .9), (-.55, .9)]], fish=[[(-1.0, 0), (-.5, .38), (.2, .38), (.6, .05), (.6, -.05), (.2, -.38), (-.5, -.38)], [(.6, .04), (1.05, .42), (.92, 0), (1.05, -.42), (.6, -.04)]])
def bladesign(k, p, icon, a=0, s=1.45, L=4.4, mat='board'):
    """board hung on an iron bracket, picture on both sides; p = end at the wall or post, the arm runs along a (degrees)"""
    R = rz(a); P = lambda u, v, z: V(p) + R @ V((u, v, z)); k.beam('timber', P(-.2, 0, 0), P(L, 0, 0), .38, .42, .05); k.beam('iron', P(0, 0, -1.5), P(1.6, 0, -.1), .14, .14, 0); [k.tube('iron', [P(x, 0, -.1), P(x, 0, -.75)], .06, 5, 1, True, 1) for x in (L * .56 - 1.0, L * .56 + 1.0)]
    k.box('timber', P(L * .56, 0, -.7 - s * 1.2), (s * 2.3, .34, s * 2.4), R, .06); [k.box(mat, P(L * .56, sg * .16, -.7 - s * 1.2), (s * 2.0, .1, s * 2.1), R, 0, 1.15) for sg in (-1, 1)]
    for sg in (-1, 1):
        for q in ICON[icon]: fq(k, 'gold', [P(L * .56 + u * s * .86, sg * .235, -.7 - s * 1.2 + v * s * .86) for u, v in q[:4]], R @ V((0, sg, 0))); [fq(k, 'gold', [P(L * .56 + u * s * .86, sg * .235, -.7 - s * 1.2 + v * s * .86) for u, v in (q[0], q[i], q[i + 1])], R @ V((0, sg, 0))) for i in range(3, len(q) - 1)]
def plant(k, x, y, z, s=1.0, mat='stone', sd=1):
    k.ring(mat, [(0, z), (.7 * s, z), (.95 * s, z + 1.1 * s), (1.05 * s, z + 1.15 * s), (1.05 * s, z + 1.35 * s), (.82 * s, z + 1.35 * s), (.8 * s, z + 1.1 * s), (0, z + 1.1 * s)], 10, (x, y), 1, [.6, .7, 1, 1, 1, .8, .5, .5]); r = random.Random(sd); random.seed(sd)
    for i in range(6): a = i * 1.05 + r.uniform(-.2, .2); tuft(k, 'fern', (x + .15 * math.cos(a), y + .15 * math.sin(a), z + 1.0 * s), (math.cos(a) * .7, math.sin(a) * .7, 1), 2.0 * s * r.uniform(.8, 1.1), 1, (math.cos(a + 1.57), math.sin(a + 1.57), 0))
def drawers(k, f, w, h, d=1.6, n=5, m=4, z=0, knobs='bronze'):
    """cabinet of small drawers"""
    k.box('timber', f(0, d / 2, z + h / 2), (w, d, h), f.R, .06); gw, gh = (w - .4) / n, (h - .5) / m
    for i in range(n):
        for j in range(m): c = (-w / 2 + .2 + gw * (i + .5), z + .3 + gh * (j + .5)); k.box('trim', f(c[0], d + .02, c[1]), (gw - .14, .16, gh - .14), f.R, .02, .85 + .12 * ((i * 3 + j) % 3) / 2); k.box(knobs, f(c[0], d + .15, c[1]), (.16, .14, .16), f.R, 0)
    k.box('timber', f(0, d / 2 + .05, z + h + .1), (w + .4, d + .4, .24), f.R, .05); c = f(0, d / 2, z + h / 2); B(k, *c, w, d + .3, h + .3, math.degrees(math.atan2(f.d.y, f.d.x)))
def teapot(k, x, y, z, s=.42, mat='iron', a=0):
    """round pot with lid, spout and arched handle"""
    q = lambda u, h: (x + u * math.cos(math.radians(a)), y + u * math.sin(math.radians(a)), z + h)
    k.ring(mat, [(0, z), (.62 * s, z), (.98 * s, z + .38 * s), (1.0 * s, z + .72 * s), (.74 * s, z + 1.12 * s), (.40 * s, z + 1.24 * s)], 14, (x, y), 1, [.6, .7, .9, 1, 1, .9]); k.ring('bronze', [(.46 * s, z + 1.22 * s), (.30 * s, z + 1.38 * s), (.08 * s, z + 1.42 * s), (.14 * s, z + 1.56 * s), (0, z + 1.64 * s)], 12, (x, y), 1, [.7, 1, .8, 1, 1])
    k.tube(mat, [q(.80 * s, .55 * s), q(1.30 * s, .80 * s), q(1.52 * s, 1.22 * s)], [.22 * s, .15 * s, .10 * s], 7, 1, True, 1); k.tube(mat, [q(-.62 * s, 1.10 * s), q(-.58 * s, 1.72 * s), q(0, 2.02 * s), q(.58 * s, 1.72 * s), q(.62 * s, 1.10 * s)], .07 * s, 5, 1, True, 1)
def candle(k, x, y, z, s=1.0): k.ring('bronze', [(0, z), (.42 * s, z), (.4 * s, z + .12), (.1 * s, z + .16), (0, z + .16)], 8, (x, y), 1); k.ring('sail', [(.14 * s, z + .1), (.13 * s, z + .75 * s), (0, z + .78 * s)], 6, (x, y), 1); k.ring('paper', [(0, z + .74 * s), (.09 * s, z + .86 * s), (0, z + 1.12 * s)], 5, (x, y), 1)
def roundlamp(k, x, y, z, s=1.0, drop=1.2, n=7):
    """round paper lantern; z = where it hangs from"""
    k.tube('iron', [(x, y, z), (x, y, z - drop)], .05, 5, 1, True, 1); zz = z - drop; k.ring('timber', [(0, zz + .02), (.42 * s, zz + .02), (.42 * s, zz - .2), (0, zz - .2)][::-1], 14, (x, y), 1); pr = []
    for i in range(n): t = math.pi * (.13 + .74 * i / (n - 1)); pr.append((math.sin(t) * s * (1.0 if i % 2 else .955), zz - 1.2 * s - math.cos(t) * 1.12 * s))
    k.ring('paper', pr, 16, (x, y), 1, [1.0 if i % 2 else .74 for i in range(n)]); k.ring('timber', [(0, zz - 2.42 * s), (.42 * s, zz - 2.42 * s), (.42 * s, zz - 2.2 * s), (0, zz - 2.2 * s)], 14, (x, y), 1)
def stool(k, x, y, z, h=1.6): k.disc('trim', (x, y, z + h), (0, 0, 1), .8, .26, 9); [k.beam('timber', (x + .55 * math.cos(q), y + .55 * math.sin(q), z - .02), (x + .36 * math.cos(q), y + .36 * math.sin(q), z + h - .08), .18, .18, 0) for q in (.5, 2.6, 4.7)]
def basket(k, x, y, z, s=1.0, fill='veg', sd=0):
    k.ring('rope', [(0, z), (.7 * s, z), (.95 * s, z + .75 * s), (.84 * s, z + .75 * s), (.7 * s, z + .4 * s), (0, z + .4 * s)], 10, (x, y), 1, [.5, .65, 1, .8, .6, .5]); r = random.Random(sd)
    for i in range(9 if fill else 0): a = i * 2.4; q = .56 * s * math.sqrt(i / 9); k.ring(fill if i % 4 else 'vegg', [(0, z + .42 * s), (.24 * s, z + .58 * s), (.18 * s, z + .82 * s), (0, z + .9 * s)], 6, (x + q * math.cos(a), y + q * math.sin(a)), 1, [.6, .9, 1, 1])
def fishb(k, p, a=0, s=1.0, tilt=0, mat='fishd'):
    """round fish with back fin and forked tail, thick from every side"""
    p = V(p); R = rz(a) @ Matrix.Rotation(math.radians(tilt), 3, 'Y'); X = (-1.15, -.95, -.5, .1, .65, 1.0); k.tube(mat, [p + R @ V((x * s, 0, 0)) for x in X], [.06 * s, .2 * s, .34 * s, .33 * s, .18 * s, .08 * s], 8, [1, 1, 1, .95, .85, .8], True, 1); [k.tube(mat, [p + R @ V((.95 * s, 0, 0)), p + R @ V((1.45 * s, 0, q * .36 * s))], [.09 * s, .03 * s], 5, .8, True, 1) for q in (-1, 1)]; k.tube(mat, [p + R @ V((-.25 * s, 0, .28 * s)), p + R @ V((.25 * s, 0, .46 * s))], [.08 * s, .02 * s], 4, .7, True, 1)
def hangfish(k, x, y, z, s=.95): k.tube('rope', [(x, y, z + .05), (x, y, z - .32)], .035, 4, 1, True, 1); fishb(k, (x, y, z - .25 - 1.15 * s), 0, s, 90)
# ---------------------------------------------------------------- rooms: furnishing layers
def shop_f():
    k = N('shop_f'); w, d, g, h = 30, 26, 1.2, 12; HO = {0: [(-7.5, 6.4, 0, 9.6), (5.5, 13, 2.8, 5.4)], 1: [(-5, 3, 4, 4), (5, 3, 4, 4)], 2: [(8, 3, 4, 4)], 3: [(0, 3, 4, 4)]}; lining(k, w, d, g, h - .5, 'wshop', HO); wainscot(k, w, d, g, 2.4, HO)
    noren(k, Fr((-7.5, -d / 2, g), (0, -1, 0)), 6.2, 9.4, 2.9, 'rust', 3); bladesign(k, (-14.2, -d / 2 - 5.0, 9.7), 'bag', -90); f = Fr((0, -d / 2 - 5.35, 11.4), (0, -1, 0))
    for x in (-10.8, -6.4, 0, 4.8, 9.4):        # wares hung from the ceiling beams
        zz = g + h - .5; i = int(x * 3) % 3
        if x in (0,): [k.tube('iron', [(x + q, 1.2, zz), (x + q, 1.2, zz - 1.2 - .3 * j)], .05, 4, 1, True, 1) for j, q in enumerate((-1, 0, 1))]; [k.ring('bronze' if j != 1 else 'iron', [(.0, zz - 2.3 - .3 * j), (.5, zz - 2.2 - .3 * j), (.62, zz - 1.6 - .3 * j), (.5, zz - 1.6 - .3 * j), (0, zz - 1.9 - .3 * j)], 9, (x + q, 1.2), 1) for j, q in enumerate((-1, 0, 1))]
        elif i == 0: k.beam('timber', (x - 1.8, -8.6, zz - 1.0), (x + 1.8, -8.6, zz - 1.0), .2, .2, .02); [k.tube('iron', [(x + q, -8.6, zz), (x + q, -8.6, zz - 1)], .05, 4, 1, True, 1) for q in (-1.6, 1.6)]; [k.ring('rope', [(r - .12, zz - 2.0), (r, zz - 2.12), (r + .12, zz - 2.0), (r, zz - 1.88), (r - .12, zz - 2.0)], 10, (x + q, -8.6), 4) for q in (0,) for r in (.5, .72)]; [k.tube('rope', [(x + q, -8.6, zz - .95), (x + q * .5, -8.6, zz - 1.95)], .05, 4, 1, True, 1) for q in (-1, 1)]
        else: [(k.tube('rope', [(x + q, 9.0, zz), (x + q, 9.0, zz - 1.0)], .04, 4, 1, True, 1), pot(k, x + q, 9.0, zz - 1.9, .45, ('verdi', 'stone', 'bronze')[j])) for j, q in enumerate((-1.2, 0, 1.2))]
    rolls(k, 12.6, -5.2, g, 5, 2.6, .36, 90); B(k, 12.6, -5.2, g + 1, 3.8, 2.8, 2); [sack(k, x, y, g, s) for x, y, s in ((-12.3, -10.6, 1.05), (-10.2, -11.2, .9), (-12.6, -8.4, .95))]; B(k, -11.8, -10, g + 1, 4, 4, 2.1); basket(k, -1.6, -11.2, g, 1.0, 'veg', 1); basket(k, .6, -11.4, g, .95, 'vegg', 2)
    k.ring('trim', [(0, g), (.8, g), (1.0, g + 2.2), (.85, g + 2.2), (.8, g + 1.0), (0, g + 1.0)], 10, (-1.6, 10.6), 1, [.6, .7, 1, .8, .5, .4]); [k.tube(('rust', 'cloth', 'sail', 'gold')[i], [(-1.6 + .2 * math.cos(i * 1.6), 10.6 + .2 * math.sin(i * 1.6), g + 1.0), (-1.6 + .55 * math.cos(i * 1.6), 10.6 + .55 * math.sin(i * 1.6), g + 4.4), (-1.6 + .6 * math.cos(i * 1.6), 10.6 + .6 * math.sin(i * 1.6), g + 5.0)], [.12, .26, .05], 7, 1, True, 1) for i in range(4)]
    f = IN(w / 2 - .74, -9.6, g + 4.4, -1, 0); hscroll(k, IN(w / 2 - .74, 6.6, g + 3.4, -1, 0), 2.2, 5.4, 0, 'rust', 1); hscroll(k, IN(-w / 2 + .74, -4.2, g + 3.6, 1, 0), 2.4, 5.2, 0, 'gold', 0); zt = g + 3.53      # scales, coin tray, ink on the counter
    k.ring('bronze', [(0, zt), (.5, zt), (.45, zt + .15), (.09, zt + .25), (.08, zt + 1.7), (0, zt + 1.75)], 8, (3.6, 3.6), 1); k.beam('bronze', (2.7, 3.6, zt + 1.6), (4.5, 3.6, zt + 1.6), .09, .09, 0); [(k.tube('iron', [(3.6 + q * .85, 3.6, zt + 1.58), (3.6 + q * .85, 3.6, zt + .75)], .025, 4, 1, True, 1), bowl(k, 3.6 + q * .85, 3.6, zt + .55, .36, 'bronze')) for q in (-1, 1)]; candle(k, 11.4, 3.4, zt); pot(k, .0, 3.4, zt, .42, 'verdi'); k.box('timber', (8.6, 2.9, zt + .1), (1.4, .9, .2), None, .03); [k.ring('gold', [(0, zt + .2), (.16, zt + .2), (.16, zt + .3), (0, zt + .3)], 7, (8.2 + .36 * i, 2.9 + .12 * (-1) ** i), 1) for i in range(3)]
    rug(k, 6.2, -1.0, g, 9, 4.4, 'rust', 'gold'); [plant(k, x, -d / 2 - 2.2, 0, 1.1, 'stone', 3 + i) for i, x in enumerate((-13.0, -2.6))]; [barrel(k, x, -d / 2 - 2.4, 0, .95) for x in (13.2, 10.6)]; basket(k, 6.6, -d / 2 - 2.2, 0, 1.15, 'veg', 5); basket(k, 4.0, -d / 2 - 2.2, 0, 1.1, 'vegg', 6); B(k, 11.9, -d / 2 - 2.4, 1.3, 5, 2.4, 2.8); B(k, 5.3, -d / 2 - 2.2, .6, 5, 2.2, 1.2); k.at['light'] = [[5, 0, g + 7.5], [-6, 5, g + 7]]; return k
def tea_f():
    k = N('tea_f'); w, d, g, h = 42, 30, 1.2, 12.5; HO = {0: [(0, 7.4, 0, 9.8), (-13, 10, 2.8, 5.8), (13, 10, 2.8, 5.8)], 1: [(-6, 4, 3.4, 5), (6, 4, 3.4, 5)], 2: [(x, 6.4, 2.6, 6.2) for x in (-13.5, -4.5, 4.5, 13.5)], 3: [(-6, 4, 3.4, 5)]}; lining(k, w, d, g, h - .5, 'wtea', HO); wainscot(k, w, d, g, 2.3, HO)
    noren(k, Fr((0, -d / 2, g), (0, -1, 0)), 7.2, 9.6, 3.0, 'cloth', 4); bladesign(k, (7.6, -d / 2 - 5.4, 9.8), 'cup', -90); [roundlamp(k, x, y, g + h - .5, 1.15, z) for x, y, z in ((5, 8.4, 1.7), (14.4, -1.6, 1.7), (9.7, 3.4, 1.0), (-10, -8, 1.4), (-10, 7.5, 1.4))]
    f = lambda y: IN(w / 2 - .74, y, g + 3.1, -1, 0); hscroll(k, f(0), 3.0, 6.2, 0, 'gold', 0); hscroll(k, f(11.8), 2.2, 5.6, .3, 'green', 1); hscroll(k, f(-11.8), 2.2, 5.6, .3, 'green', 2); [hscroll(k, Fr((x, d / 2 - .74, g + 3.0), (0, -1, 0)), 1.7, 5.6, 0, 'sail', i) for i, x in enumerate((-9, 0, 9))]
    k.box('timber', (19.2, 0, g + 1.35), (2.4, 5.4, 1.2), None, .1); B(k, 19.2, 0, g + 1.3, 2.4, 5.4, 1.3); pot(k, 19.2, 1.3, g + 1.95, .6, 'verdi'); random.seed(4); [tuft(k, 'fern', (19.2, 1.3, g + 2.9), (math.cos(q) * .5, math.sin(q) * .5, 1), 2.1, 1, (math.sin(q), -math.cos(q), 0)) for q in (0, 1.3, 2.6, 3.9, 5.2)]; candle(k, 19.2, -1.4, g + 1.95, 1.2)
    for x, y in ((5, -1.6), (14.4, -1.6), (5, 8.4), (14.4, 8.4)):       # mats, trays, small cakes
        k.box('rope', (x, y, g + .82), (6.8, 8.6, .1), None, 0, .85); k.box('green', (x, y, g + .80), (7.3, 9.1, .08), None, 0, .8); k.box('timber', (x + .2, y + .9, g + 2.52), (1.5, 1.0, .12), None, .03); [k.ring('gold' if i % 2 else 'rust', [(0, g + 2.56), (.2, g + 2.56), (.2, g + 2.8), (0, g + 2.86)], 7, (x - .15 + .36 * i, y + .9), 1) for i in range(3)]; candle(k, x - 1.6, y + .5, g + 2.48, .8)
    [barrel(k, x, y, g, 1.0) for x, y in ((-19, -12.6), (-16.6, -13.0), (-19.2, -10.2))]; barrel(k, -18.2, -11.8, g + 2.85, .8); B(k, -18, -12, g + 2, 5, 4.6, 4.6); [pot(k, -13.3, y, g + 3.95, .5, m) for y, m in ((-6.4, 'verdi'), (-3.4, 'stone'), (8, 'bronze'))]; [bowl(k, -13.6, y, g + 3.95, .34, 'stone') for y in (-1.6, -.8, 0, 3.6, 4.4)]; candle(k, -13.4, 6.2, g + 3.95); k.box('trim', (-13.4, 2.0, g + 4.02), (1.8, 1.3, .12), None, .03); [k.ring('rope', [(0, g + 4.06), (.55, g + 4.06), (.55, g + 4.4 + .32 * j), (0, g + 4.5 + .32 * j)], 9, (-13.3, 5.0), 1) for j in range(1)]
    rug(k, 0, -9.8, g, 6.4, 8, 'rust', 'gold'); [plant(k, x, -d / 2 - 2.4, 0, 1.2, 'stone', 8 + i) for i, x in enumerate((-6.2, 6.2))]
    for x in (-14, 14): bench(k, x, -d / 2 - 3.2, 0, 7); k.box('rust', (x, -d / 2 - 3.2, 1.74), (4.0, 1.5, .12), None, 0)
    k.at['light'] = [[9.7, 3.4, g + 8], [-10, -5, g + 7.5], [-10, 7.5, g + 7.5]]; return k
_src = inspect.getsource(HM.clinic)
for a_, b_ in (("dormer(k, x, -9.0, g + h + 2.2,", "dormer(k, x, -9.0, g + h + 3.4,"), ("for i in range(3): y0 = 4.4 + 2.4 * i; a = 14 if i % 2 else -14; k.box('timber', (x, y0, g + 3.06), (.2, 2.4, 6.2), (0, 0, a), 0, .9); k.box('sail', (x, y0, g + 3.4), (.26, 2.0, 5.2), (0, 0, a), 0);", "pass"), ("B(k, x, 6.8, g + 3.2, .9, 7.2, 6.4)", "screen(k, x, 8.2, g)"), ("def clinic", "def clinic2"), ("Kit('clinic')", "Kit('clinic2')")): assert _src.count(a_) == 1, a_; _src = _src.replace(a_, b_)
def screen(k, x, y, g):
    """low folding screen between two beds: dark lattice below, painted linen above"""
    for i in range(2):
        a = 9 if i else -9; y0 = y - 1.35 + 2.7 * i; R = rz(a); P = lambda v, z: V((x, y0, g + z)) + R @ V((0, v, 0)); [k.box('timber', P(s * 1.28, 2.35), (.24, .2, 4.8), R, .03) for s in (-1, 1)]; [k.box('timber', P(0, z), (.2, 2.5, .22), R, 0) for z in (.35, 1.75, 4.62)]; k.box('board', P(0, 1.05), (.12, 2.4, 1.25), R, 0, .9); k.box('green', P(0, 3.2), (.1, 2.4, 2.7), R, 0)
        for s in (-1, 1): [k.box('sail', P(-.75 + .5 * j, 2.75 + .22 * (j % 3)), (.14, .07, 1.5 + .3 * (j % 2)), R, 0) for j in range(4)] if s > 0 else None
    B(k, x, y, g + 2.4, .8, 5.4, 4.8)
exec(_src)
def clinic2_():
    k = clinic2(); w, d, g, h = 34, 26, 1.2, 12; HO = {0: [(0, 7, 0, 9.6), (-11, 5, 3, 5), (11, 5, 3, 5)], 1: [(-5, 4, 3.4, 4.6), (5, 4, 3.4, 4.6)], 2: [(-10, 4, 3.4, 4.6), (0, 4, 3.4, 4.6), (10, 4, 3.4, 4.6)], 3: [(5, 4, 3.4, 4.6)]}; lining(k, w, d, g, h - .5, 'wclin', HO); wainscot(k, w, d, g, 2.7, HO, 'trim')
    noren(k, Fr((0, -d / 2, g), (0, -1, 0)), 6.8, 9.4, 2.8, 'green', 3); bladesign(k, (-6.2, -d / 2 - 4.7, 9.2), 'leaf', -90)
    drawers(k, IN(w / 2 - .8, .9, g, -1, 0), 5.2, 6.6, 1.7, 6, 7); [pot(k, w / 2 - 1.7, .9 + q, g + 6.81, .42, m) for q, m in ((-1.6, 'verdi'), (-.4, 'stone'), (.9, 'bronze'))]; hscroll(k, IN(-w / 2 + .74, -11.2, g + 3.2, 1, 0), 2.0, 5.4, 0, 'green', 1); hscroll(k, IN(-w / 2 + .74, 1.4, g + 3.2, 1, 0), 2.2, 5.4, 0, 'green', 2); hscroll(k, Fr((-5, d / 2 - .74, g + 3.3), (0, -1, 0)), 1.9, 5.2, 0, 'gold', 1); hscroll(k, Fr((5, d / 2 - .74, g + 3.3), (0, -1, 0)), 1.9, 5.2, 0, 'gold', 0)
    for x in (-14.8, -7.0, .4 + 5.4): stool(k, x, 6.2, g); bowl(k, x, 6.2, g + 1.75, .42, 'verdi')
    [candle(k, x, 3.0 + 7.9, g + 3.2, .9) for x in (-12, -4.5, 3)]; [k.box('sail' if i % 2 else 'green', (13.8, 8.6 + 1.5 * (i // 4), g + .3 + .39 * (i % 4)), (2.4, 1.3, .4), (0, 0, 3 * (-1) ** i), .08) for i in range(8)]; k.box('trim', (13.8, 9.3, g + .05), (3, 3.4, .16), None, 0); B(k, 13.8, 9.3, g + .9, 2.6, 3, 1.8)
    leaf(k, 11.4, 1.6, g + 2.92, 9, n=2); k.ring('stone', [(0, g + 2.92), (.5, g + 2.92), (.7, g + 3.5), (.55, g + 3.5), (0, g + 3.2)], 10, (13.2, 1.2), 1); k.tube('trim', [(13.2, 1.2, g + 3.2), (13.7, 1.3, g + 4.2)], .12, 6, 1, True, 1); candle(k, 8.0, 2.3, g + 2.92)
    k.tube('timber', [(5.2, -8.6, g + 10.0), (13.4, -8.6, g + 10.0)], .14, 6, 1, True, 1); [k.tube('iron', [(x, -8.6, g + 10.0), (x, -8.6, g + h - .25)], .06, 5, 1, True, 1) for x in (5.8, 12.8)]; [k.tube(('leafy', 'rope', 'vegg')[i % 3], [(6 + 1.2 * i, -8.6, g + 10.1), (6 + 1.2 * i, -8.6, g + 9.5), (6 + 1.2 * i, -8.6, g + 8.9)], [.10, .18, .45], 7, 1, True, 1) for i in range(6)]
    [plant(k, x, -d / 2 - 2.0, 0, 1.15, 'stone', 12 + i) for i, x in enumerate((-8.6, 8.6))]; plant(k, 15.2, -11.2, g, 1.1, 'verdi', 21); bench(k, -12.5, -d / 2 - 2.0, 0, 6); k.at['light'] = [[-4, -2, g + 7.5], [9, -2, g + 7.5], [-4, 8, g + 7]]; return k
def dummy(k, x, y, z, a=0):
    k.beam('timber', (x, y, z - .1), (x, y, z + 5.2), .5, .5, .05); k.box('timber', (x, y, z + .15), (2.4, 2.4, .3), (0, 0, a), .05); k.tube('rope', [(x, y, z + 2.0), (x, y, z + 2.9), (x, y, z + 4.2)], [.72, .9, .74], 10, [.7, 1, .95], True, 2); [k.ring('rope', [(.74, z + q), (.93, z + q + .1), (.74, z + q + .2)], 10, (x, y), 3) for q in (2.4, 3.6)]; k.ring('rope', [(0, z + 4.5), (.5, z + 4.6), (.62, z + 5.2), (.4, z + 5.8), (0, z + 5.95)], 9, (x, y), 1); R = rz(a); k.tube('trim', [V((x, y, z + 3.9)) + R @ V((-2.1, 0, 0)), V((x, y, z + 3.9)) + R @ V((2.1, 0, 0))], .16, 6, 1, True, 1); [k.tube('rope', [V((x, y, z + 3.9)) + R @ V((s * 1.0, 0, 0)), V((x, y, z + 3.9)) + R @ V((s * 1.9, 0, 0))], .34, 8, 1, True, 1) for s in (-1, 1)]; B(k, x, y, z + 2.9, 1.8, 1.8, 5.8, a)
def dojo_f():
    k = N('dojo_f'); w, d, g, h = 58, 40, 2.4, 16; win = [(x, 5, 4, 6.4) for x in (-21.5, -12.5, 12.5, 21.5)]; sd = [(x, 5, 4, 6.4) for x in (-11, 0, 11)]; HO = {0: [(0, 11, 0, 11.4)] + win, 2: [(0, 8, 0, 10.4)] + win, 1: sd, 3: sd}; lining(k, w, d, g, h - .4, 'wdojo', HO); wainscot(k, w, d, g, 3.5, HO)
    for s in (-1, 1):
        for i, y in enumerate((-16.4, -5.5, 5.5, 16.4)): hscroll(k, IN(s * (w / 2 - .74), y, g + 4.2, -s, 0), 2.4, 7.6, 0, ('rust', 'cloth')[(i + (s > 0)) % 2], (2, 0, 1)[i % 3])
        for y in (0,): pass
        f = Fr((s * 7.6, -d / 2 + .74, g + 4.2), (0, 1, 0)); k.box('timber', f(0, .1, 2.6), (3.5, .24, 5.6), f.R, .05); [k.box('trim', f(-1.25 + .5 * i, .27, 4.5 - 1.35 * j), (.38, .12, 1.15), f.R, .02, .9 + .1 * ((i + j) % 2)) for i in range(6) for j in range(4) if (i * 5 + j * 3) % 7]
        for i in range(3): dummy(k, s * (25.4 - 4.4 * i), -9.4 - 1.2 * (i % 2), g, 12 * s * (-1) ** i) if i < 2 else None
        [k.box(('green', 'rope')[i % 2], (s * 25.6, 12.4, g + .2 + .4 * i), (4.6, 3.6, .4), (0, 0, 2.5 * (-1) ** i), .08) for i in range(4)]; B(k, s * 25.6, 12.4, g + .8, 4.6, 3.6, 1.6)
    c = V((8.4, 16.6, g + 3.4)); k.tube('rust', [c + V((0, y, 0)) for y in (-1.7, -1.1, 0, 1.1, 1.7)], [1.75, 2.0, 2.15, 2.0, 1.75], 14, [.8, 1, 1, 1, .8], False, 2); [k.disc('sail', c + V((0, s * 1.72, 0)), (0, s, 0), 1.72, .12, 14) for s in (-1, 1)]; [k.tube('iron', [c + V((1.78 * math.cos(q), y, 1.78 * math.sin(q))) for q in [2 * pi * i / 14 for i in range(15)]], .08, 4, 1, False, 1) for y in (-1.6, 1.6)]
    for s in (-1, 1): k.beam('timber', (c.x + s * 1.9, c.y - 1.6, g - .02), (c.x + s * 1.2, c.y - .9, g + 2.2), .34, .34, .03); k.beam('timber', (c.x + s * 1.9, c.y + 1.6, g - .02), (c.x + s * 1.2, c.y + .9, g + 2.2), .34, .34, .03); k.beam('timber', (c.x + s * 1.75, c.y - 1.7, g + .5), (c.x + s * 1.75, c.y + 1.7, g + .5), .3, .3, .02)
    [k.beam('timber', (c.x - 1.7, c.y + q, g + 1.5), (c.x + 1.7, c.y + q, g + 1.5), .34, .34, .02) for q in (-1.05, 1.05)]; B(k, c.x, c.y, g + 2.8, 4.2, 3.8, 5.6)
    f = Fr((-8.2, d / 2 - .74, g), (0, -1, 0)); k.box('timber', f(0, 1.0, 1.5), (5.6, 2, 3.0), f.R, .08); k.box('trim', f(0, 1.05, 3.1), (6, 2.3, .26), f.R, .06); hscroll(k, Fr((-8.2, d / 2 - .74, g + 4.6), (0, -1, 0)), 3.4, 6.6, 0, 'gold', 0); B(k, -8.2, 18.2, g + 1.6, 6, 2.3, 3.2); [candle(k, -8.2 + q, 18.0, g + 3.22, 1.2) for q in (-2.4, 2.4)]; bowl(k, -8.2, 17.9, g + 3.22, .5, 'bronze'); [k.beam('timber', (-9.4 + 2.4 * i, 18.3, g + 3.2), (-9.4 + 2.4 * i, 18.3, g + 3.75), .2, .2, 0) for i in (0, 1)]; k.beam('iron', (-10.2, 18.3, g + 3.8), (-6.2, 18.3, g + 3.86), .16, .14, 0)
    [cushion(k, x, -13.4, g, 0, 'rust' if i % 2 else 'gold') for i, x in enumerate((-9, -6, 6, 9))]; bladesign(k, (9.0, -d / 2 - 8.8, 11.6), 'sword', -90); return k
def smithy_f():
    k = N('smithy_f'); w, d, g, h = 30, 22, .5, 12; q = Kit('q'); T = .95
    for p, a, L, H in (((w / 2, d / 2), 180, w, [(4, 7, g + 5, g + 8.6), (w - 7, w - 4, g + 5, g + 8.6)]), ((-w / 2, d / 2), 270, d * .62, []), ((w / 2, d / 2 - d * .62), 90, d * .62, [])):
        q = Kit('q'); p0, dd, n = q.wall('wsmith', p, a, L, g, h - .3, H, T, True, 1, 1); k.m.setdefault('wsmith', []).extend([e for e in q.m['wsmith'] if all(abs((v - p0).dot(n) + T) < 1e-3 for v in e[0])])
    bladesign(k, (-5, -d / 2 + .2, 10.4), 'sword', -90); f = IN(-w / 2 + .95, 4.4 - 4.2, g + 5.2, 1, 0); k.beam('timber', f(-3.2, .2, 2.2), f(3.2, .2, 2.2), .36, .3, .03)
    for i in range(6): u = -2.7 + 1.08 * i; k.tube('iron', [f(u, .42, 2.2), f(u, .42, .4 - .3 * (i % 3))], .08, 5, 1, True, 1); k.box('iron' if i % 2 else 'timber', f(u, .42, .3 - .3 * (i % 3)), (.6, .34, .5), f.R, .04)
    k.box('timber', (-13.0, -5.0 + 11.4, g + 1.3), (1.8, 5.0, 2.6), None, .06); [k.tube('rust', [(-13.0, 6.4 + s * 1.2, g + 2.6), (-13.0, 6.4 + s * 1.2, g + 3.5), (-13.0, 6.4 + s * 1.2, g + 4.3)], [.9, .72, .86], 9, [.6, .8, 1], True, 1) for s in (-1, 1)]; k.beam('timber', (-13.0, 4.2, g + 4.5), (-13.0, 8.8, g + 4.5), .4, .3, .04); B(k, -13, 6.4, g + 2.2, 1.8, 5, 4.6)
    k.box('timber', (-1.7, 9.0, g + .8), (3.2, 2.0, 1.6), None, .05, .8) if False else None; [lump(k, 'coal', (-10.6 + .8 * (i % 5), 1.6 + .7 * (i // 5), g), .62, .55 + .3 * (i % 2), 6, i, .1) for i in range(10)]; B(k, -9, 2, g + .4, 4.4, 1.8, .8)
    x, y = 9.6, -6.4; k.disc('stone', (x, y, g + 2.6), (0, 1, 0), 1.7, .7, 16); k.beam('timber', (x, y - 1.2, g + 2.6), (x, y + 1.2, g + 2.6), .3, .3, 0); [(k.beam('timber', (x - 1.3, y + s, g - .05), (x, y + s, g + 2.7), .34, .34, .03), k.beam('timber', (x + 1.3, y + s, g - .05), (x, y + s, g + 2.7), .34, .34, .03)) for s in (-.85, .85)]; k.box('trim', (x, y, g + .4), (2.6, 1.5, .7), None, .05, .8); B(k, x, y, g + 2, 3, 2.2, 4)
    x, y = -8.6, -7.4; barrel(k, x, y, g, .95, False); [k.tube('iron', [(x + .35 * math.cos(i), y + .35 * math.sin(i), g + 2.6), (x + .62 * math.cos(i), y + .62 * math.sin(i), g + 5.2)], .07, 5, 1.2, True, 1) for i in range(7)]; [k.tube('timber', [(x + .62 * math.cos(i), y + .62 * math.sin(i), g + 5.2), (x + .74 * math.cos(i), y + .74 * math.sin(i), g + 6.2)], .11, 6, 1, True, 1) for i in range(7)]; B(k, x, y, g + 1.4, 2.2, 2.2, 2.8)
    f = Fr((3.6, d / 2 - .95, g + 6.2), (0, -1, 0)); [k.box('timber', f(0, .7, z), (6.4, 1.4, .24), f.R, .04) for z in (0, 2.2)]; [k.beam('timber', f(s * 2.8, .05, z - 1.0), f(s * 2.8, 1.2, z - .1), .26, .26, 0) for s in (-1, 1) for z in (0, 2.2)]; [k.box('iron' if i % 3 else 'bronze', f(-2.6 + .62 * i, .7, .28 + .30 * (i % 2)), (.5, 1.1, .32), f.R, .04, 1.4) for i in range(9)]; [pot(k, *f(-2.2 + 1.5 * i, .7, 2.3), .42, ('stone', 'verdi', 'bronze', 'stone')[i]) for i in range(4)]
    [k.tube('iron', [(-1.0, -3.0, g + h - .1), (-1.0, -3.0, g + 8.4)], .10, 5, 1, True, 1), k.tube('iron', [(-1.0, -3.0, g + 8.5), (-1.0, -3.5, g + 8.0), (-1.0, -3.1, g + 7.6), (-1.0, -2.7, g + 7.9)], .11, 5, 1, True, 1)]; [k.box('iron', (10.6 + .5 * i, 5.4, g + 3.0), (.3, 1.6, .2), (0, 0, 15 * i), .03, 1.6) for i in range(3)]; candle(k, 12.2, 6.2, g + 2.9); k.at['light'] = [[4, -2, g + 9], [9, 5, g + 7]]; return k
def hall_f():
    k = N('hall_f'); R, g, h = 50, 1.6, 15; D = [270, 0, 90, 180]; dw = 12; Ri = R - 1.6 - .06; holes = [(a, dw, g, g + 12) for a in D]; W = [((270 + 90 * q + 15 * (j + 1)) % 360, 5.2, g + 4.2, g + 10.8) for q in range(4) for j in range(5)]
    q = Kit('in'); rwall(q, 'whall', Ri, Ri, g, g + h - .4, holes + W, 72, 0, nz=2, cols=(.85, 1)); k.m['whall'] = [(p[0][::-1], p[1][::-1], p[2][::-1]) for p in q.m['whall'] if abs((p[0][1] - p[0][0]).cross(p[0][2] - p[0][0]).normalized().dot(V((p[0][0].x, p[0][0].y, 0)).normalized())) > .9]
    inn = lambda r, a, z: Fr((r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z), (-math.cos(math.radians(a)), -math.sin(math.radians(a)), 0))
    for a0 in D:                                   # dark panelling and a rail round the wall
        for i in range(9): a = a0 + 8.6 + (90 - 17.2) * (i + .5) / 9; f = inn(Ri, a, g); L = 2 * Ri * math.tan(math.radians((90 - 17.2) / 18)) + .1; k.box('board', f(0, .14, 1.75), (L, .24, 3.5), f.R, 0, .9, (0, 0, 1)); k.box('timber', f(0, .22, 3.6), (L, .5, .34), f.R, 0)
    for i, a in enumerate((285, 345, 15, 60, 120, 165, 195, 255)):       # low cabinets under the windows
        f = inn(Ri - .3, a, g); drawers(k, f, 6.4, 3.6, 1.9, 4, 3); [pot(k, *f(u, 1.0, 3.85), .5, m) for u, m in ((-2.2, 'verdi'), (2.3, 'bronze'))] if i % 2 else (leaf(k, f(-1.2, 1.0, 3.84).x, f(-1.2, 1.0, 3.84).y, f(-1.2, 1.0, 3.84).z, a, n=2), candle(k, *f(1.8, 1.0, 3.82), 1.3), [k.disc('sail', f(.2 + .4 * j, 1.0, 4.0), f.n, .2, 1.5, 7) for j in range(3)])
    for i in range(8):                             # long banners under the ring beam, plain wave mark
        a = 45 * i; f = inn(32.2, a, 0); zt = 29.7; w, L = 4.6, 11.5; m = ('cloth', 'sail')[i % 2]; mk = ('sail', 'cloth')[i % 2]; k.beam('timber', f(-w / 2 - .5, .1, zt), f(w / 2 + .5, .1, zt), .34, .34, .04)
        [k.tube('rope', [f(s * w * .42, .1, zt), f(s * w * .42, .1, zt + 1.3)], .07, 4, 1, True, 1) for s in (-1, 1)]
        for z0, z1, o0, o1 in ((zt, zt - L * .5, 0, .16), (zt - L * .5, zt - L, .16, 0)): fq(k, m, [f(-w / 2, .16 + o1, z1), f(w / 2, .16 + o1, z1), f(w / 2, .16 + o0, z0), f(-w / 2, .16 + o0, z0)], f.n); fq(k, m, [f(-w / 2, .04 + o1, z1), f(w / 2, .04 + o1, z1), f(w / 2, .04 + o0, z0), f(-w / 2, .04 + o0, z0)], -f.n, .8)
        for side, off in ((1, .22), (-1, -.03)):
            for j in range(3):
                zz = zt - L * .40 - 1.5 * j; X = [-1.7 + 3.4 * t / 8 for t in range(9)]; S = lambda x: .38 * math.sin(x * 2.4 + j); oo = .14 if j else .10
                for x0, x1 in zip(X, X[1:]): fq(k, mk, [f(x0, off + oo, zz + S(x0) - .22), f(x1, off + oo, zz + S(x1) - .22), f(x1, off + oo, zz + S(x1) + .22), f(x0, off + oo, zz + S(x0) + .22)], f.n * side)
        k.beam('timber', f(-w / 2 - .1, .1, zt - L), f(w / 2 + .1, .1, zt - L), .28, .28, .03)
    rug(k, 0, -30, g + .02, 8, 32, 'cloth', 'gold'); rug(k, 0, 21.4, g + .02, 8, 15, 'cloth', 'gold'); [rug(k, s * 20.5, 0, g + .02, 9.5, 11, 'rust', 'gold') for s in (-1, 1)]
    for s in (-1, 1):                              # council tables with papers, cushions both sides
        x = s * 20.5; table(k, x, 0, g + .1, 3.4, 7.4, 1.9); [cushion(k, x + u, v, g + .12, 0, ('cloth', 'gold')[(v > 0)]) for u in (-3.1, 3.1) for v in (-1.9, 1.9)]; leaf(k, x, -1.4, g + 2.0, 8, n=2); k.disc('sail', (x + .5, 1.2, g + 2.2), (.3, 1, 0), .18, 2.2, 7); candle(k, x - .8, 2.4, g + 2.0, 1.2); bowl(k, x + .9, -2.9, g + 2.0, .3, 'verdi')
        stand(k, s * 22.4, 39.2, g, 'spear', 6, s * -28); y = 34.0; x = s * 11.2; k.ring('stone', [(0, g + 1.5), (.9, g + 1.5), (.7, g + 2.1), (.25, g + 2.4), (.22, g + 6.0), (0, g + 6.1)], 10, (x, y), 1); k.ring('timber', [(0, g + 5.9), (.9, g + 5.9), (.9, g + 6.15), (0, g + 6.15)], 8, (x, y), 1); k.ring('paper', [(0, g + 6.1), (.72, g + 6.1), (.8, g + 7.4), (.72, g + 8.6), (0, g + 8.6)], 10, (x, y), 1); k.ring('timber', [(0, g + 8.5), (1.1, g + 8.5), (.5, g + 9.2), (0, g + 9.4)], 8, (x, y), 1); k.at.setdefault('light', []).append([x, y - 1.5, g + 8])
        plant(k, s * 13.4, 41.4, g + 1.4, 1.7, 'verdi', 30 + s)
    k.at['light'] += [[-20.5, 0, g + 9], [20.5, 0, g + 9]]; return k
# ---------------------------------------------------------------- street
def stallframe(k, w, d, zf, zb, mats, sag=.16):
    """four posts, rails and rafters; the cloth lies on the rails and is tied at every corner"""
    X, Y = w / 2, d / 2
    for sx in (-1, 1): k.beam('timber', (sx * X, -Y, -.3), (sx * X, -Y, zf + .05), .44, .44, .05); k.beam('timber', (sx * X, Y, -.3), (sx * X, Y, zb + .05), .44, .44, .05); k.beam('timber', (sx * X, -Y - .7, zf - (zb - zf) * .7 / d), (sx * X, Y + .3, zb + (zb - zf) * .3 / d), .3, .34, .03); k.beam('timber', (sx * X, -Y, 2.2), (sx * X, Y, 2.2), .24, .3, .02); B(k, sx * X, -Y, zf / 2, .5, .5, zf); B(k, sx * X, Y, zb / 2, .5, .5, zb)
    for y, z in ((-Y, zf), (Y, zb)): k.beam('timber', (-X - .5, y, z), (X + .5, y, z), .3, .34, .03)
    y0, y1, sl = -Y - .7, Y + .3, (zb - zf) / d; n = 8; Z = lambda u, v: zf + sl * (y0 + (y1 - y0) * v + Y) + .22 - sag * math.sin(pi * u) * math.sin(pi * v) * .9; P = lambda u, v, o: V((-X - .22 + (w + .44) * u, y0 + (y1 - y0) * v, Z(u, v) + o))
    for i in range(n):
        m = mats[i % len(mats)]
        for j in range(3): u0, u1, v0, v1 = i / n, (i + 1) / n, j / 3, (j + 1) / 3; fq(k, m, [P(u0, v0, 0), P(u1, v0, 0), P(u1, v1, 0), P(u0, v1, 0)], UPZ); fq(k, m, [P(u0, v0, -.06), P(u1, v0, -.06), P(u1, v1, -.06), P(u0, v1, -.06)], -UPZ, .6)
        a, b = P(i / n, 0, 0), P((i + 1) / n, 0, 0); c = (a + b) / 2; q = [a - UPZ * .8, c - UPZ * 1.05, b - UPZ * .8, b, a]; [(fq(k, m, [p + V((0, -.01, 0)) for p in t], (0, -1, 0), .95), fq(k, m, [p + V((0, .05, 0)) for p in t], (0, 1, 0), .7)) for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3], q[4]))]
def stall(n, mats, goods):
    k = N(n); w, d = 9.6, 5.6; stallframe(k, w, d, 9.3, 10.9, mats); k.box('trim', (0, -.9, 2.95), (w - .8, 3.2, .26), None, .05); k.box('board', (0, -2.35, 1.55), (w - .9, .2, 2.7), None, 0, 1, (0, 0, 1)); [k.box('board', (s * (w / 2 - .5), -.9, 1.55), (.2, 2.9, 2.7), None, 0, .95, (0, 0, 1)) for s in (-1, 1)]; B(k, 0, -.9, 1.55, w - .8, 3.2, 3.1); z = 3.1
    if goods == 'fish':
        for i, x in enumerate((-3.1, 0, 3.1)):
            k.box('trim', (x, -.9, z + .2), (2.8, 2.7, .4), None, .03, .85); k.box('pale', (x, -.9, z + .36), (2.5, 2.4, .12), None, 0); [fishb(k, (x - .1 + .2 * (j % 2), -1.75 + .56 * j, z + .62), 8 * (-1) ** j, .82 - .1 * i) for j in range(4)]
        [hangfish(k, -3.6 + 1.2 * i, 2.8, 10.75, .8) for i in range(7)]
    elif goods == 'veg': [basket(k, x, y, z, .95, f, i) for i, (x, y, f) in enumerate(((-3.4, -1.6, 'veg'), (-1.2, -1.6, 'vegg'), (1.0, -1.6, 'veg'), (3.2, -1.6, 'vegg'), (-2.3, .1, 'vegg'), (0, .1, 'rust'), (2.3, .1, 'veg')))]; [sack(k, x, 1.9, 0, .95) for x in (-3.2, -1.1)]; [k.tube('vegg', [(-3.4 + 1.1 * i, 2.8, 10.8), (-3.4 + 1.1 * i, 2.8, 9.9), (-3.4 + 1.1 * i, 2.8, 9.1)], [.05, .3, .1], 6, 1, True, 1) for i in range(7)]
    else:
        rolls(k, -2.6, -.9, z, 4, 2.6, .34, 90); [pot(k, .4 + 1.3 * i, -1.6, z, .5 + .1 * (i % 2), ('verdi', 'stone', 'bronze')[i % 3]) for i in range(3)]; [bowl(k, .2 + .9 * i, -.1, z, .38, ('stone', 'verdi')[i % 2]) for i in range(5)]; [(fq(k, m, [(x - .9, 2.74, 6.2), (x + .9, 2.74, 6.2), (x + .9, 2.70, 10.85), (x - .9, 2.70, 10.85)], (0, -1, 0)), fq(k, m, [(x - .9, 2.80, 6.2), (x + .9, 2.80, 6.2), (x + .9, 2.88, 10.85), (x - .9, 2.88, 10.85)], (0, 1, 0), .8)) for x, m in ((-3.2, 'rust'), (-1.1, 'gold'), (1.1, 'cloth'), (3.2, 'green'))]
    lamp(k, w / 2 - .9, -2.8, 9.25, .9, True); crate(k, 3.4, 1.8, 0, 2.0, 7); return k
def stall_a(): return stall('stall_a', ('cloth', 'sail'), 'fish')
def stall_b(): return stall('stall_b', ('green', 'sail'), 'veg')
def stall_c(): return stall('stall_c', ('rust', 'gold'), 'ware')
def rack2():
    k = N('rack2'); L = 9
    for s in (-1, 1): [k.beam('timber', (s * L / 2, y, -.4), (s * L / 2, y * .1, 8.0), .4, .4, .05) for y in (-1.7, 1.7)]; k.beam('timber', (s * L / 2, -1.0, 3.4), (s * L / 2, 1.0, 3.4), .3, .3, .03)
    for y, z in ((0, 7.7), (-.98, 4.6), (.98, 4.6)): k.beam('timber', (-L / 2 - .6, y, z), (L / 2 + .6, y, z), .3, .3, .03); [hangfish(k, -L / 2 + .9 + (L - 1.8) * i / 6 + (.25 if y else 0), y, z, .92 - .08 * (i % 3)) for i in range(7)]
    B2(k, (0, 0, 4), (L + 1, 3, 8)); return k
def sacks(): k = N('sacks'); [sack(k, x, y, z, s) for x, y, z, s in ((0, 0, 0, 1.15), (2.2, .3, 0, 1.05), (1.1, -1.8, 0, 1.0))]; basket(k, -1.9, -1.4, 0, 1.0, 'veg', 3); pot(k, 3.4, -1.7, 0, .75, 'stone'); B(k, .9, -.6, 1, 5, 3.8, 2.1); return k
def pots(): k = N('pots'); [pot(k, x, y, 0, s, m) for x, y, s, m in ((0, 0, 1.1, 'stone'), (2.2, .4, .85, 'verdi'), (1.0, -1.7, .7, 'bronze'), (-1.6, -1.1, .6, 'stone'))]; B(k, .5, -.4, 1, 4.6, 3.2, 2); return k
def lampline():
    """two posts with a rope of paper lanterns, all of it above head height"""
    k = N('lampline'); L = 26; z = lambda x: 13.6 - 1.5 * (1 - (2 * x / L) ** 2); [(k.beam('timber', (s * L / 2, 0, -.5), (s * L / 2, 0, 14.4), .6, .6, .07), k.box('stone', (s * L / 2, 0, .3), (1.9, 1.9, 1.1), None, .15), k.box('tileb', (s * L / 2, 0, 14.6), (1.3, 1.3, .4), None, .08), B(k, s * L / 2, 0, 7, .7, .7, 14)) for s in (-1, 1)]; k.tube('rope', [(-L / 2 + L * i / 16, 0, z(-L / 2 + L * i / 16)) for i in range(17)], .08, 5, 1, True, 2)
    [roundlamp(k, x, 0, z(x) + .05, .85, .35) for x in (-10, -6, -2, 2, 6, 10)]; k.at['light'] = [[-6, 0, 10.4], [6, 0, 10.4]]; return k
def tableout():
    k = N('tableout'); table(k, 0, 0, 0, 5, 3.2, 2.8); [stool(k, x, y, 0, 1.6) for x, y in ((-1.5, -2.6), (1.5, -2.7), (0, 2.7))]; teapot(k, .2, .3, 2.79, .46, 'iron', 30); [bowl(k, x, y, 2.78, .3, 'verdi') for x, y in ((-1.4, -.6), (1.5, -.5), (.1, 1.0))]; candle(k, -1.0, .6, 2.78); return k
def notice(): k = N('notice'); [k.beam('timber', (s * 2.6, 0, -.4), (s * 2.6, 0, 9.3), .5, .5, .06) for s in (-1, 1)]; k.box('board', (0, 0, 4.9), (5.0, .3, 3.8), None, .04, 1.1, (1, 0, 0)); [k.box('timber', (0, 0, z), (5.4, .42, .3), None, .03) for z in (3.0, 6.8)]; [k.box('sail', (x, -.19, z), (w, .05, h), (0, a, 0), 0) for x, z, w, h, a in ((-1.6, 5.3, 1.0, 1.5, 3), (-.3, 5.1, 1.1, 1.8, -2), (1.2, 5.5, 1.3, 1.1, 2), (1.3, 4.1, 1.0, 1.0, -4), (-1.5, 3.9, .9, .8, 1))]; H = Hull(6.2, 1.6, 7.5, 1.3, prow=.5, lift=.4, eave=.7, over=.5, lifte=.15); H.roof(k, 'tileb', 3, 3, tail=False); B(k, 0, 0, 4, 5.6, .6, 8); return k
def woodpile(): k = N('woodpile'); [k.tube('logb', [(-2.4, (j - (5 - i) / 2) * .78, .36 + .60 * i), (2.4, (j - (5 - i) / 2) * .78, .36 + .60 * i)], .37, 7, .8 + .04 * ((i * 3 + j) % 6), True, 1) for i in range(5) for j in range(6 - i)]; [k.beam('timber', (x, s * 2.5, -.3), (x, s * 2.5, 2.6), .3, .3, .03) for x in (-1.6, 1.6) for s in (-1, 1)]; B(k, 0, 0, 1.6, 4.8, 4.6, 3.2); return k
# ---------------------------------------------------------------- water
def lily():
    k = N('lily'); r = random.Random(5); P = []
    for i in range(60):
        a, q, s = r.uniform(0, 6.28), 6.5 * math.sqrt(r.random()), r.uniform(.75, 1.5); x, y = q * math.cos(a), q * math.sin(a) * .7
        if all(math.hypot(x - u, y - v) > (s + t) * .92 for u, v, t in P): P.append((x, y, s))
    for i, (x, y, s) in enumerate(P):
        a0 = r.uniform(0, 6.28); n = 11; c = V((x, y, .10)); R_ = [V((x + s * math.cos(a0 + .25 + 5.78 * j / n), y + s * math.sin(a0 + .25 + 5.78 * j / n), .13 + .04 * (j % 2))) for j in range(n + 1)]; t = r.uniform(.7, 1.05); [(fq(k, 'lily', [c, p, q], UPZ, [t * .75, t, t]), fq(k, 'lily', [c - UPZ * .05, p - UPZ * .05, q - UPZ * .05], -UPZ, .4)) for p, q in zip(R_, R_[1:])]
        if i % 4 == 0: [fq(k, 'bloom', [V((x, y, .16)), V((x + .28 * math.cos(b - .35), y + .28 * math.sin(b - .35), .42)), V((x + .48 * math.cos(b), y + .48 * math.sin(b), .72)), V((x + .28 * math.cos(b + .35), y + .28 * math.sin(b + .35), .42))], (math.cos(b + pi) * .6, math.sin(b + pi) * .6, 1)) for b in [1.05 * j for j in range(6)]]
    k.ground = 99; return k
def piles():
    k = N('piles'); r = random.Random(3); T = [(0, 0, 3.4), (2.6, .8, 2.6), (5.4, -.2, 3.8), (-2.4, 1.6, 2.2), (7.6, 1.4, 1.8)]
    for x, y, z in T: k.tube('timber', [(x + r.uniform(-.2, .2), y, -9), (x, y, z)], [.55, .48], 9, [.5, 1], True, 1); k.ring('rope', [(.47, z - 1.0), (.62, z - .85), (.47, z - .7)], 9, (x, y), 3); k.col.append(['c', x, y, .55, -9, z])
    rope(k, (0, 0, 2.6), (2.6, .8, 1.8), .5, .10, 8); rope(k, (2.6, .8, 1.8), (5.4, -.2, 3.0), .6, .10, 8); net(k, [V((0, 0, 2.5)), V((-2.4, 1.6, 1.4))], [V((-.2, .1, -.4)), V((-2.2, 1.5, -.5))], 6, 5, .1); return k
def dock():
    """small plank landing on piles, with a lantern and a tied net"""
    k = N('dock'); L, W = 18, 6.4; [k.box('trim', (x + (.05 if i % 2 else 0), 0, 1.75 + .02 * (i % 3)), (1.12, W + (.3 if i % 3 else -.2), .3), None, .04, .82 + .06 * (i % 4), (0, 1, 0)) for i, x in enumerate([-L / 2 + .6 + 1.2 * j for j in range(15)])]; [k.beam('timber', (-L / 2, s * 2.4, 1.36), (L / 2, s * 2.4, 1.36), .5, .6, .04) for s in (-1, 1)]
    for x in (-7.6, 0, 7.6):
        for s in (-1, 1): e = 3.6 if x == 7.6 else 2.4; k.tube('timber', [(x, s * 3.1, -10), (x, s * 3.1, e)], .42, 8, [.5, 1], True, 2); k.col.append(['c', x, s * 3.1, .45, -10, e])
        k.beam('timber', (x, -3.2, .95), (x, 3.2, .95), .4, .5, .03)
    B(k, 0, 0, 1.6, L, W, .6); k.beam('timber', (7.6, -3.1, 3.0), (7.6, -3.1, 9.4), .4, .4, .04); k.beam('timber', (7.6, -3.3, 9.2), (7.6, -1.2, 9.2), .3, .3, .03); lamp(k, 7.6, -1.5, 9.1, 1.0, True); k.at['light'] = [[7.6, -1.5, 7]]; k.ring('rope', [(.5, 2.0), (.8, 1.95), (1.1, 2.0), (.8, 2.25), (.5, 2.0)], 12, (2.4, 1.6), 6); basket(k, -4.4, -1.7, 1.92, .9, None); [fishb(k, (-4.5 + .2 * i, -1.9 + .25 * i, 2.6), 40 * i, .55) for i in range(3)]; k.ground = 99; return k
def weir():
    """fish trap: a bent row of stakes with a net between them"""
    k = N('weir'); T = [V((-9 + 2.0 * i, 2.6 * math.sin(i * .42) + (1.4 if i > 6 else 0), 0)) for i in range(10)]
    for i, p in enumerate(T): k.tube('cane', [p - UPZ * 8, p + UPZ * (2.2 + .5 * (i % 3))], [.2, .16], 6, [.6, 1], True, 1)
    [k.tube('cane', [a + UPZ * z, b + UPZ * z], .1, 5, .9, True, 1) for a, b in zip(T, T[1:]) for z in (.5, 1.7)]; [net(k, [a + UPZ * 1.7, b + UPZ * 1.7], [a - UPZ * .9, b - UPZ * .9], 4, 5, .05, .035) for a, b in zip(T, T[1:])]; k.ground = 99; return k
# ---------------------------------------------------------------- forest
def under(n, sd, ferns, bushes, stones):
    """one patch of undergrowth, about 16 studs across: ferns, low bushes, mossy stones, dead wood"""
    k = tree(n); r = random.Random(sd); random.seed(sd); P = [(r.uniform(1.5, 8) * math.cos(i * 2.4 + sd), r.uniform(1.5, 8) * math.sin(i * 2.4 + sd)) for i in range(ferns + bushes + stones)]
    for i, (x, y) in enumerate(P[:ferns]): [tuft(k, 'fern', (x + .25 * math.cos(q), y + .25 * math.sin(q), -.45), (math.cos(q) * .75, math.sin(q) * .75, 1), 3.5 * r.uniform(.75, 1.15), r.uniform(.8, 1.05), (math.sin(q), -math.cos(q), 0)) for q in [j * 1.05 + i for j in range(6)]]
    for i, (x, y) in enumerate(P[ferns:ferns + bushes]): s = r.uniform(1.7, 2.7); clump(k, (x, y, s * .42), s, s * .62, 'bush', 16, sd * 9 + i)
    for i, (x, y) in enumerate(P[ferns + bushes:]): s = r.uniform(.8, 1.7); lump(k, 'basalt', (x, y, -.1), s, s * .85, 8, sd + i, .3); lump(k, 'moss', (x + .1, y, s * .42), s * .78, s * .46, 8, sd + i + 5, .3)
    k.ground = 2.0; return k
def under_a(): return under('under_a', 3, 8, 2, 3)
def under_b(): return under('under_b', 8, 10, 1, 2)
def under_c(): return under('under_c', 14, 5, 4, 2)
def deadlog():
    k = N('deadlog'); random.seed(9); P = curve([(-9, 0, 1.0), (-3, .3, 1.25), (4, -.2, 1.15), (9.5, .4, .9)], 4); k.tube('logb', P, [1.55 - .5 * i / (len(P) - 1) + (.12 if i % 3 == 0 else 0) for i in range(len(P))], 11, [.7 + .3 * (i % 2) for i in range(len(P))], True, 2); [k.tube('logb', [(x, 0, 1.6), (x + .6, s * 2.0, 2.6), (x + 1.0, s * 2.8, 3.8)], [.42, .26, .1], 6, .9, True, 1) for x, s in ((2, 1), (-4, -1))]; [lump(k, 'moss', (x, y, z), a, .5, 8, i, .35) for i, (x, y, z, a) in enumerate(((-6.4, .2, 2.1, 1.5), (-1.5, .1, 2.35, 1.7), (3.4, .1, 2.1, 1.3), (7.2, .3, 1.75, 1.0)))]
    for x, y in ((-7.5, 1.9), (0, -1.9), (5.6, 1.7)): [tuft(k, 'fern', (x, y, -.4), (math.cos(q) * .7, math.sin(q) * .7, 1), 3.0, 1, (math.sin(q), -math.cos(q), 0)) for q in (0, 1.2, 2.4, 3.6, 4.8)]
    B(k, 0, 0, 1.0, 18.4, 2.5, 2.4); k.ground = 1.0; return k
def cedar(n, H, r0, sd, tiers):
    """tall old cedar with bare level boughs to jump on; every bough ends in a leaf pad, crown on top"""
    k = tree(n); random.seed(sd); C = curve([(0, 0, -1.5), (.5, .2, H * .3), (-.3, .3, H * .62), (.12, 0, H * .995)], 7); limb(k, C, r0, r0 * .14, 12); roots(k, r0, 6, 3.6)
    for ti, (z, L, a0) in enumerate(tiers):
        for i in range(3):
            a = math.radians(a0 + 120 * i + U(-12, 12)); dd = V((math.cos(a), math.sin(a), 0)); zz = z + 1.3 * i; p = min(C, key=lambda q: abs(q.z - zz)); rr = r0 * .36 * (1 - .12 * ti); Q = curve([p - dd * .2, p + dd * L * .45 + UPZ * .5, p + dd * L * .8 + UPZ * .9, p + dd * L + UPZ * 1.9], 4); m = len(Q) - 1; k.tube('branch', Q, [rr * (1 - .66 * j / m) for j in range(m + 1)], 6, 1, True, None); k.limbs.append((Q, rr, rr * .34)); clump(k, Q[-1] - UPZ * .3 - dd * 1.6, 4.1, 1.35, 'pine', 20, sd + ti * 5 + i)
    for i in range(5): t = i / 4; r = H * .175 * (1 - t) ** .8 + 1.6; clump(k, (U(-.1, .1) * r, U(-.1, .1) * r, H * (.70 + .27 * t)), r + .25, H * .09, 'cone', int(34 - 14 * t), sd + 40 + i)
    k.col = [['c', 0, 0, r0 * 1.05, -1, H * .7]]; return k
def cedar_a(): return cedar('cedar_a', 62, 2.3, 51, ((13, 13, 10), (24, 12, 70), (35, 10.5, 25)))
def cedar_b(): return cedar('cedar_b', 48, 1.8, 57, ((12, 11.5, 40), (22.5, 10.5, 95)))
KIT = {f.__name__.rstrip('_') if f.__name__ == 'clinic2_' else f.__name__: f for f in (shop_f, tea_f, clinic2_, dojo_f, smithy_f, hall_f, stall_a, stall_b, stall_c, rack2, sacks, pots, lampline, tableout, notice, woodpile, lily, piles, dock, weir, under_a, under_b, under_c, deadlog, cedar_a, cedar_b)}
if __name__ == '__main__': run(KIT)
