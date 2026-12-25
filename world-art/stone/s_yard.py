"""Stone Village round 2: training ground and quarry pieces (z 0 = ground, front -Y).
heavy.ps1 blender s_yard.py <log> prev|check|export <out> <names|all>"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s_goods
from s_goods import *
V3 = lambda x, y, z: V((x, y, z))
def spear(k, a, b, m='steel'): a, b = V(a), V(b); d = (b - a).normalized(); k.tube('timber', [a, b], .11, 7, .95, True, 1); k.tube('cloth', [b - d * .5, b - d * .1], .16, 7, 1, True, 1); s = V((1, 0, 0)); u = d.cross(s); q = [b - d * .05, b + d * .45 + s * .26, b + d * 1.5, b + d * .45 - s * .26]; [fq(k, m, [q[i], q[(i + 1) % 4], b + d * .5 + u * .07 * t], u * t) for i in range(4) for t in (-1, 1)]
def bokken(k, a, b, m='timber'): a, b = V(a), V(b); d = b - a; k.tube(m, [a, a + d * .5 + V((.06, 0, 0)), b + V((.20, 0, 0))], .13, 7, .9, True, 1); k.tube('cloth', [a - d.normalized() * .01, a + d * .27], .155, 7, .9, True, 1); k.disc('iron', a + d * .28, d.normalized(), .26, .07, 10)
def shield(k, c, n, r=1.15, m='rust'): f = Fr(c, n); k.disc('timber', f(0, 0, 0), f.n, r, .2, 20); k.disc(m, f(0, .11, 0), f.n, r * .86, .07, 20); k.disc('iron', f(0, .2, 0), f.n, r * .28, .22, 12); [k.disc('iron', f(r * .92 * math.cos(q), .1, r * .92 * math.sin(q)), f.n, .09, .12, 6) for q in [i * pi / 4 for i in range(8)]]
def wrack():
    """weapon rack: spears and wooden swords in a notched frame under a small tiled ridge, shields on the ends"""
    k = N('wrack'); [k.box('stone', (s * 4.3, 0, .15), (1.5, 2.4, .9), (0, 0, 3 * s), .16) for s in (-1, 1)]; [k.beam('timber', (s * 4.3, 0, .3), (s * 4.3, 0, 7.4), .55, .55, .07) for s in (-1, 1)]; [k.beam('timber', (s * 4.3, y, .5), (s * 4.3, 0, 2.6), .3, .32, .04) for s in (-1, 1) for y in (-1.0, 1.0)]
    k.beam('timber', (-4.9, 0, 7.3), (4.9, 0, 7.3), .5, .5, .06); k.beam('trim', (-4.4, -.35, 4.7), (4.4, -.35, 4.7), .3, .34, .04); k.beam('trim', (-4.4, -.55, 2.2), (4.4, -.55, 2.2), .3, .3, .04); k.box('trim', (0, -.6, .62), (8.2, 1.3, .26), None, .06)
    for s in (-1, 1): f = V((0, s * .8, 7.55)); k.box('tile', f, (10.4, 1.9, .24), Matrix.Rotation(math.radians(-24 * s), 3, 'X'), .06); [k.beam('timber', (x, s * .06, 8.06), (x, s * 1.62, 7.36), .22, .16, .02) for x in [-4.8 + 1.2 * i for i in range(9)]]
    k.beam('timber', (-5.4, 0, 8.05), (5.4, 0, 8.05), .34, .34, .06); [spear(k, (x, -.85, .8), (x + .1, -.52, 6.1 + .25 * (i % 2))) for i, x in enumerate((-3.5, -2.8, -2.1, -1.4))]; [bokken(k, (x, -.62, 4.9 + .1 * (i % 2)), (x, -.95, 1.1)) for i, x in enumerate((-.5, .1, .7, 1.3))]; [shield(k, (x, -.62, 3.5), (0, -1, .12), 1.0, m) for x, m in ((2.75, 'rust'),)]; shield(k, (4.68, 0, 4.9), (1, 0, 0), 1.05, 'verdi'); B(k, 0, -.1, 3.6, 9.6, 1.9, 7.4); return k
def strawpost():
    """striking post: straw bound with rope round a leaning trunk, with two arms and wedge stones"""
    k = N('strawpost'); k.tube('timber', [(0, .1, -1), (0, 0, 3), (.05, -.06, 7.1)], [.46, .42, .38] if False else .42, 10, .9, True, 1); rr = random.Random(6); [k.tube('straw', [(.60 * math.cos(q), .60 * math.sin(q), 2.55 + rr.uniform(-.2, .15)), (.70 * math.cos(q + .05), .70 * math.sin(q + .05), 4.2), (.60 * math.cos(q + .1), .60 * math.sin(q + .1), 5.85 + rr.uniform(-.1, .3))], .20, 6, rr.uniform(.62, 1.05), True, 1) for q in [i * 2 * pi / 17 for i in range(17)]]; [k.tube('rope', [(.88 * math.cos(q), .88 * math.sin(q), z + .03 * math.sin(3 * q)) for q in [i * 2 * pi / 14 for i in range(15)]], .10, 5, .9, False, 1) for z in (2.95, 3.12, 4.2, 4.37, 5.35, 5.52)]
    k.beam('timber', (-1.75, -.1, 4.75), (1.75, -.1, 4.95), .3, .3, .05); [k.ring('straw', [(.0, 0), (.0, 0)], 3, (0, 0), 1) for _ in range(0)]; [k.tube('straw', [(s * 1.0, -.1, 4.84 + s * .06), (s * 1.72, -.1, 4.85 + s * .1)], .27, 9, 1, True, 1) for s in (-1, 1)]
    r = random.Random(4)
    for i in range(7): q = i * 2 * pi / 7; lump(k, 'stone', (.95 * math.cos(q), .95 * math.sin(q), 0), r.uniform(.38, .6), r.uniform(.4, .7), 7, i, .25)
    B(k, 0, 0, 3.4, 1.7, 1.7, 7.2); return k
def farc():
    """low rope fence on short posts along an arc (radius 62, 34 degrees); origin = middle of the circle, arc on the front side"""
    k = N('farc'); n = 6; A = [270 - 17 + 34 * i / n for i in range(n + 1)]; R_ = 62; r = random.Random(9); P = lambda a, z, d=0: V((math.cos(math.radians(a)) * (R_ + d), math.sin(math.radians(a)) * (R_ + d), z))
    for i, a in enumerate(A): h = 2.9 + r.uniform(-.15, .2); k.beam('timber', P(a, -.7), P(a + r.uniform(-.1, .1), h), .62, .62, .1); k.ring('rope', [(.44, 0), (.52, .1), (.44, .2)], 8, (P(a, 0).x, P(a, 0).y), 1) if False else None; lump(k, 'stone', P(a + .7, 0, r.uniform(-.4, .4)), .55, .6, 7, i, .3); lump(k, 'stone', P(a - .6, 0, r.uniform(-.4, .4)), .42, .45, 7, i + 9, .3)
    for i in range(n):
        a, b = A[i], A[i + 1]; k.beam('timber', P(a, 1.15 + r.uniform(-.1, .1)), P(b, 1.2 + r.uniform(-.1, .1)), .26, .3, .04); rope(k, P(a, 2.55), P(b, 2.55), .28, .11, 6); m = P((a + b) / 2, 1.5); B(k, m.x, m.y, 1.5, 6.3, .7, 3.4, (a + b) / 2 + 90)
    k.ground = .6; return k
def shade():
    """shade roof: four timber posts on stones, cloth lengths over the beams, a bench, water jars, towels and a chest below"""
    k = N('shade'); W, D_y = 8.2, 4.6; H = (10.2, 8.8)
    for sx in (-1, 0, 1):
        for sy, h in ((1, H[0]), (-1, H[1])):
            x, y = sx * W, sy * D_y; k.box('stone', (x, y, .2), (1.7, 1.7, 1.0), (0, 0, 7 * sx + 4 * sy), .18); k.beam('timber', (x, y, .4), (x, y, h), .6, .6, .08); B(k, x, y, h / 2, .9, .9, h)
        k.beam('timber', (sx * W, D_y + 1.2, H[0] + .16), (sx * W, -D_y - 1.6, H[1] - .16), .42, .5, .05)
    for sy, h in ((1, H[0]), (-1, H[1])):
        k.beam('timber', (-W - 1, sy * D_y, h + .05), (W + 1, sy * D_y, h + .05), .5, .55, .06); [k.beam('timber', (sx * W, sy * D_y, h - 2), (sx * W + d * 1.7, sy * D_y, h - .1), .3, .32, .03) for sx in (-1, 0, 1) for d in (-1, 1) if abs(sx + d) < 2]
    n = 7; cols = ['cloth', 'sail', 'rust' if False else 'cloth', 'sail', 'cloth', 'sail', 'cloth']; w = (2 * W + 1.4) / n
    for i in range(n):                                   # seven lengths of cloth, each hangs a little between the beams
        x0 = -W - .7 + w * i + .05; m = 9; Y = [(D_y + 1.0) - (2 * D_y + 2.4) * j / m for j in range(m + 1)]; Z = lambda y, x: H[1] + .62 + (H[0] - H[1]) * (y + D_y) / (2 * D_y) + .2 - .26 * math.sin(pi * min(1, max(0, (y + D_y) / (2 * D_y)))) - .10 * math.sin(x * 9 + i)
        pts = [[V((x, y, Z(y, x))) for y in Y] + [V((x, -D_y - 1.75, Z(Y[-1], x) - .95 - .25 * (i % 2)))] for x in (x0, x0 + w / 2, x0 + w - .1)]
        for a in range(2):
            for j in range(m + 1): q = [pts[a][j], pts[a + 1][j], pts[a + 1][j + 1], pts[a][j + 1]]; up = V((0, -.6, .8)); fq(k, cols[i], q, up, [1, 1, .95, .95]); fq(k, cols[i], [v - up * .07 for v in q], -up, .7)
    [k.beam('timber', (-W - .9, y, z), (W + .9, y, z), .26, .26, .04) for y, z in ((D_y + .9, H[0] + .98), (-D_y - 1.35, H[1] + .5))]
    k.box('trim', (-1.6, 2.2, 1.75), (9.6, 1.9, .4), None, .08); [k.box('stone', (x, 2.2, .7), (1.0, 1.7, 1.8), None, .12) for x in (-5.6, 2.4)]; B(k, -1.6, 2.2, 1, 9.6, 1.9, 1.95); [k.box('sail', (x, 2.2, 2.02 + .1 * j), (1.3, .9, .12), (0, 0, 5 * j), .04, .95) for x in (-4.2,) for j in range(3)]; bokken(k, (1.6, 1.8, 2.12), (-1.6, 2.5, 2.12))
    pot(k, 5.6, 2.6, 0, 1.15, 'clayb'); pot(k, 6.9, 1.0, 0, .9, 'band'); B(k, 6.1, 1.9, 1.3, 2.6, 3.4, 2.7); crate(k, -6.4, -1.6, 0, 2.2, 14); k.disc('timber', (-6.3, -1.5, 2.34), (0, 0, 1), .95, .2, 20); k.disc('rust', (-6.3, -1.5, 2.46), (0, 0, 1), .82, .07, 20); k.disc('iron', (-6.3, -1.5, 2.55), (0, 0, 1), .27, .2, 12); B(k, -6.4, -1.6, 1.2, 2.4, 2.4, 2.4); rope(k, (-W, -D_y, 7.9), (0, -D_y, 7.9), .7, .08); return k
def cutface():
    """worked quarry wall: three benches of sawn blocks with seams, notches and wedge holes, raw rock on both ends"""
    k = N('cutface'); r = random.Random(21); L = 40.0; LV = [(0, 7.0, 0.0), (7.0, 6.4, 4.6), (13.4, 6.0, 9.4)]
    for lv, (z0, h, y0) in enumerate(LV):
        x = -L / 2 + lv * 2.2; e = L / 2 - lv * 3.0; i = 0
        while x < e - 2.5:
            w = min(r.uniform(4.2, 8.4), e - x); w = w if e - x - w > 2.5 else e - x; out = r.uniform(-.25, .35); cut = lv < 2 and i in ((2, 4) if lv == 0 else (1,)); back = 3.2 if cut else 0; y = y0 + out + back; d = 16 - y; c = r.uniform(.90, 1.06)
            hs = [h] if r.random() < .45 else [h * .5, h * .5] if r.random() < .5 else [h * .62, h * .38]; z = z0
            for q in hs: j = r.uniform(-.12, .12); k.box('clayg', (x + w / 2, y + d / 2 + j, z + q / 2 - (.5 if z == 0 else 0)), (w - .12, d, q - .10 + (1.0 if z == 0 else 0)), None, .16, c * r.uniform(.96, 1.04)); z += q
            if cut: k.box('clayg', (x + w / 2, y0 + 1.6 + out, z0 + .45), (w - .5, 3.1, .9), (0, 0, r.uniform(-3, 3)), .14, .95); [lump(k, 'rock', (x + r.uniform(.6, w - .6), y0 + r.uniform(.2, 2.4), z0 + .8), r.uniform(.25, .5), r.uniform(.3, .6), 7, q, .2) for q in range(4)]
            elif i % 2 == 0: [k.disc('coal', (x + .8 + .75 * q, y - .06, z0 + h - .55), (0, -1, 0), .13, .16, 8) for q in range(int((w - 1.2) / .75))]; [k.box('iron', (x + .8 + .75 * q, y + .15, z0 + h + .1), (.16, .34, .7), (0, 0, 0), .02) for q in range(0, int((w - 1.2) / .75), 2)] if lv < 2 else None
            else: [k.box('clayg', (x + .5 + .55 * q, y - .02, z0 + h * .5), (.10, .16, h * .8), (0, r.uniform(-4, 4), 0), 0, .72) for q in range(int((w - .8) / .55))]
            x += w; i += 1
        B(k, 0 if lv == 0 else -.4, y0 + (16 - y0) / 2, z0 + h / 2, L - 5.2 * lv, 16 - y0, h)
    for x, y, rx, ry, h, s in ((-22.5, 6.5, 5.8, 7.0, 17.0, 3), (22.0, 6.8, 5.6, 7.2, 14.0, 8), (-19.0, 13, 7, 6, 23, 5), (15.5, 14, 8, 6, 22, 12), (-2, 16, 10, 5, 23.5, 17)): q = NA.boulder('q', rx, ry, h, s, 26); [q.m.setdefault('rock', []).extend(q.m.pop(m, [])) for m in ('moss', 'shoreb', 'stone')]; merge(k, q, (x, y, -.4))
    B(k, -22.5, 7, 7, 9, 11, 15); B(k, 22, 7, 6, 9, 11, 12.4)
    k.box('clayg', (-8.5, -3.6, 1.6), (4.4, 3.2, 3.2), (0, 0, 9), .14, 1.05); [k.tube('timber', [(-10.8 + .5 * q, -5.6 + 0 * q, .0), (-6.4 + .5 * q, -5.0, .0)], .2, 7, .9, True, 1) for q in range(0)]; B(k, -8.5, -3.6, 1.6, 4.4, 3.2, 3.2, 9); [k.box('iron', (-10.2 + .8 * q, -3.6, 3.3), (.16, .3, .7), (0, 0, 9), .02) for q in range(5)]
    for i in range(14): x, y = r.uniform(-17, 17), r.uniform(-4.2, -.9); s = r.uniform(.3, .8); lump(k, 'rock', (x, y, 0), s, s * r.uniform(.8, 1.2), 7, i, .25)
    k.beam('timber', (9.4, -2.6, -.1), (9.4, .6, 9.0), .28, .4, .04); k.beam('timber', (11.6, -2.6, -.1), (11.6, .6, 9.0), .28, .4, .04); [k.beam('timber', (9.3, -2.3 + .36 * q, .9 + 1.02 * q), (11.7, -2.3 + .36 * q, .9 + 1.02 * q), .22, .22, .03) for q in range(8)]; k.ground = .8; return k
def slabs():
    """sawn slabs on bearers, three more leaning on a frame"""
    k = N('slabs'); r = random.Random(3); [k.box('timber', (x, 0, .25), (.7, 5.2, .7), None, .06) for x in (-2.8, 0, 2.8)]; z = .6
    for i in range(6): h = r.uniform(.55, .8); w = r.uniform(7.0, 8.2); k.box('clayg', (r.uniform(-.25, .25), r.uniform(-.2, .2), z + h / 2), (w, r.uniform(4.2, 4.8), h), (0, 0, r.uniform(-3, 3)), .08, r.uniform(.88, 1.08)); z += h + .02; ([k.box('timber', (x, 0, z + .08), (.35, 4.6, .2), None, 0) for x in (-2.4, 2.4)], z := z + .18) if i == 2 else None
    rope(k, (-1.4, -2.45, .6), (-1.4, -2.45, z), 0, .08) if False else None; B(k, 0, 0, z / 2, 8.0, 4.8, z)
    [k.beam('timber', (x, 1.2, 0), (x, 1.9, 5.4), .35, .35, .05) for x in (6.2, 9.6)]; k.beam('timber', (5.8, 1.85, 5.0), (10, 1.85, 5.0), .35, .35, .05); [k.beam('timber', (x, 4.0, 0), (x, 1.9, 4.9), .3, .3, .04) for x in (6.2, 9.6)]; [k.box('clayg', (7.9 + .3 * i, .15 - .62 * i, 2.35 - .1 * i), (4.0 - .5 * i, .5, 4.8 - .3 * i), (-14, 0, 0), .08, .95 + .06 * i) for i in range(3)]; B(k, 7.9, .9, 2.5, 4.4, 4.0, 5); return k
def wheel(k, x, y, z, r=.85, s=1): k.disc('iron', (x, y, z), (0, s, 0), r, .24, 18); k.disc('iron', (x, y + s * .16, z), (0, s, 0), r * 1.16, .10, 18) if False else None; k.disc('timber', (x, y + s * .14, z), (0, s, 0), r * .72, .06, 18); k.disc('iron', (x, y + s * .2, z), (0, s, 0), r * .26, .2, 10)
def track():
    """short quarry line, 38 long along X, a slight bend at one end, buffers with a sand bag"""
    k = N('track'); r = random.Random(5); P = lambda t: (-19 + 38 * t, 2.2 * max(0, t - .55) ** 2 * 5); n = 19
    for i in range(n): t = (i + .5) / n; x, y = P(t); a = math.degrees(math.atan2(P(min(1, t + .02))[1] - P(max(0, t - .02))[1], P(min(1, t + .02))[0] - P(max(0, t - .02))[0])); k.box('timber', (x, y, .10), (.75, 5.0 + r.uniform(-.4, .4), .4), (0, r.uniform(-1, 1), a + r.uniform(-3, 3)), .06, r.uniform(.8, 1.1))
    for s in (-1, 1): Q = [(P(i / 14)[0], P(i / 14)[1] + s * 1.6, .42) for i in range(15)]; [k.beam('iron', a, b, .22, .34, 0) for a, b in zip(Q, Q[1:])]
    for s in (-1, 1): x, y = P(0 if s < 0 else 1); [k.beam('timber', (x + s * .3, y + d * 1.5, -.2), (x + s * .3, y + d * 1.5, 2.3), .5, .5, .06) for d in (-1, 1)]; k.beam('timber', (x + s * .1, y - 2.3, 1.7), (x + s * .1, y + 2.3, 1.7), .5, .6, .07); [k.beam('timber', (x + s * 2.0, y + d * 1.5, -.1), (x + s * .4, y + d * 1.5, 1.8), .3, .34, .04) for d in (-1, 1)]; B(k, x + s * .5, y, 1.2, 1.4, 4.6, 2.4)
    k.ground = .5; return k
def mcart(n='mcart', load=1):
    """quarry cart on the line (z 0 = ground, rails at .6): tub or flat bed with a block"""
    k = N(n); [wheel(k, x, s * 1.6, 1.15, .62, s) for x in (-1.5, 1.5) for s in (-1, 1)]; [k.beam('iron', (x, -1.6, 1.15), (x, 1.6, 1.15), .2, .2, 0) for x in (-1.5, 1.5)]; [k.beam('timber', (-2.9, s * 1.05, 1.75), (2.9, s * 1.05, 1.75), .4, .5, .05) for s in (-1, 1)]; [k.box('iron', (s * 3.0, 0, 1.75), (.24, 1.2, .5), None, .06) for s in (-1, 1)]
    if load:
        for z, w, d in ((2.3, 4.6, 3.0), (3.0, 4.9, 3.3), (3.7, 5.2, 3.6)): [k.box('board', (0, s * d / 2, z), (w, .24, .68), (s * -12, 0, 0), .04, 1, (1, 0, 0)) for s in (-1, 1)]; [k.box('board', (s * w / 2, 0, z), (.24, d, .68), (0, s * 12, 0), .04, .95, (0, 1, 0)) for s in (-1, 1)]
        k.box('board', (0, 0, 2.05), (4.6, 3.0, .2), None, 0, .8); [k.box('iron', (x, s * 1.72, 3.0), (.26, .12, 2.2), (s * -12, 0, 0), 0) for x in (-1.6, 1.6) for s in (-1, 1)]; r = random.Random(7)
        for i in range(16): lump(k, 'stone' if i % 4 else 'rock', (-1.8 + .9 * (i % 5) + r.uniform(-.2, .2), -1.05 + .7 * (i // 5) + r.uniform(-.15, .15), 3.4), r.uniform(.5, .75), r.uniform(.7, 1.15), 7, i, .3)
    else:
        k.box('board', (0, 0, 2.1), (6.0, 3.7, .24), None, .04, 1, (1, 0, 0)); k.box('stone', (.2, 0, 3.55), (4.4, 2.9, 2.6), (0, 0, 2), .12, 1.05); [k.tube('rope', [(x, -1.86, 2.0), (x, -1.5, 4.88), (x, 1.5, 4.88), (x, 1.86, 2.0)], .10, 6, 1, True, 1) for x in (-1.1, 1.3)]; [k.beam('timber', (s * 2.75, -1.6, 2.35), (s * 2.75, 1.6, 2.35), .35, .4, .05) for s in (-1, 1)]
    B(k, 0, 0, 2.6, 6.0, 3.8, 4.6); return k
def pick(k, a, b): a, b = V(a), V(b); d = (b - a).normalized(); k.tube('timber', [a, b], .10, 7, 1, True, 1); s = V((1, 0, 0)); k.beam('iron', b - s * .0, b + s * 1.0 - d * .28, .17, .22, 0); k.beam('iron', b, b - s * 1.0 - d * .28, .17, .22, 0)
def hammer(k, a, b): a, b = V(a), V(b); k.tube('timber', [a, b], .11, 7, 1, True, 1); s = V((1, 0, 0)); k.box('iron', b, (1.15, .55, .55), None, .07)
def toolshed():
    """open lean-to of the stone cutters: tool wall, bench with vice and mallets, rope coils, wedges, chests, water jar"""
    k = N('toolshed'); W, D_ = 7.6, 3.6; [k.box('stone', (x, y, .15), (1.5, 1.5, .9), (0, 0, 5 * x), .15) for x in (-W, 0, W) for y in (-D_, D_)]; [k.beam('timber', (x, D_, .3), (x, D_, 9.6), .55, .55, .07) for x in (-W, 0, W)]; [k.beam('timber', (x, -D_, .3), (x, -D_, 7.6), .55, .55, .07) for x in (-W, W)]; [B(k, x, -D_, 4, .8, .8, 8) for x in (-W, W)]
    [k.box('board', (-W + (i + .5) * 2 * W / 11, D_ + .3, 4.6), (2 * W / 11 - .04, .22, 8.6), None, .03, .85 + .06 * (i % 4), (0, 0, 1)) for i in range(11)]; B(k, 0, D_ + .3, 4.6, 2 * W + .6, .6, 9.2); [k.beam('timber', (-W - .7, y, z), (W + .7, y, z), .5, .5, .06) for y, z in ((D_, 9.5), (-D_, 7.6))]; [k.beam('timber', (x, D_ + 1.1, 10.15), (x, -D_ - 1.5, 7.5), .32, .4, .04) for x in (-W, -W / 2, 0, W / 2, W)]
    sl = math.degrees(math.atan2(2.65, 2 * D_ + 2.6)); R0 = Matrix.Rotation(math.radians(sl), 3, 'X'); L = (2 * D_ + 3.0) / math.cos(math.radians(sl)); nr = 6
    for j in range(nr):
        t = (j + .5) / nr; y = -D_ - 1.7 + (2 * D_ + 3.0) * t; z = 7.75 + 2.65 * t; [k.box('tile', (-W - .8 + (i + .5 * (j % 2) + .25) * 1.42, y, z + .06 * (i % 2)), (1.36, L / nr + .34, .17), R0 @ Matrix.Rotation(math.radians(3), 3, 'X'), .04, .86 + .05 * ((i * 7 + j * 3) % 5)) for i in range(12)]
    f = D_ + .12; [k.beam('trim', (-W + .5, f - .12, z), (W - .5, f - .12, z), .22, .22, .02) for z in (6.4, 4.2)]; [pick(k, (x, f - .45, 2.9), (x, f - .42, 6.5)) for x in (-6.2, -3.9)]; [hammer(k, (x, f - .45, 3.4), (x, f - .45, 6.5)) for x in (-2.0, -.6)]; k.disc('rope', (1.6, f - .35, 5.4), (0, -1, 0), .95, .36, 18); k.disc('coal', (1.6, f - .54, 5.4), (0, -1, 0), .42, .03, 14); [k.box('steel', (3.6 + .5 * i, f - .3, 5.3), (.14, .10, 2.0 - .2 * i), None, .02) for i in range(5)]; k.box('steel', (6.5, f - .3, 5.2), (.9, .06, 2.6), (0, 6, 0), 0); k.box('timber', (6.4, f - .3, 6.7), (.3, .24, .9), (0, 6, 0), .05)
    k.box('trim', (3.2, 1.7, 3.0), (7.2, 2.4, .36), None, .06); [k.beam('timber', (x, y, 0), (x, y, 2.9), .4, .4, .05) for x in (.1, 6.3) for y in (.9, 2.6)]; k.box('trim', (3.2, 1.8, .9), (6.2, 1.8, .2), None, .03); B(k, 3.2, 1.7, 1.6, 7.2, 2.4, 3.3); k.box('stone', (2.0, 1.5, 3.65), (2.2, 1.5, .95), (0, 0, 8), .08, 1.08); hammer(k, (3.6, 1.0, 3.42), (5.1, 1.5, 3.46)); [k.box('iron', (4.2 + .32 * i, 2.2, 3.28), (.18, .9, .2), (0, 0, 9 * i), .02) for i in range(6)]; [sack(k, x, y, 1.0, .62) for x, y in ((1.4, 1.8), (3.0, 1.9))]
    crate(k, -5.6, 1.6, 0, 2.3, 7); [k.box('iron', (-5.9 + .35 * i, 1.4 + .3 * (i % 2), 2.42), (.2, .9, .22), (0, 0, 30 * i), .02) for i in range(4)]; B(k, -5.6, 1.6, 1.2, 2.5, 2.5, 2.4); [k.ring('rope', [(.55, z), (.95, z), (1.0, z + .16), (.95, z + .3), (.55, z + .3)], 18, (-2.6, 1.7), 1, [.5, .8, 1, 1, .7]) for z in (.0, .3, .6)]; pot(k, -6.6, -1.6, 0, 1.0, 'clayb'); B(k, -6.6, -1.6, 1.1, 1.9, 1.9, 2.3); [k.box('stone', (x, y, z), (2.0, 1.2, .5), (0, 0, a), .06) for x, y, z, a in ((-1.2, -2.2, .2, 12), (-1.0, -2.1, .72, -6), (-1.3, -2.3, 1.24, 20))]; B(k, -1.1, -2.2, .75, 2.2, 1.6, 1.5); return k
def fern(n='fern', sd=3, m=9, L=3.0):
    """mountain fern: arching fronds with leaflets, on a cushion of moss"""
    k = N(n); r = random.Random(sd); lump(k, 'moss', (0, 0, 0), 1.0, .55, 9, sd, .3, .8)
    for i in range(m):
        a = i * 2.4 + r.uniform(-.2, .2); el = r.uniform(.55, 1.15) if i < m * .7 else r.uniform(1.3, 1.9); l = L * r.uniform(.75, 1.1); d = V((math.cos(a), math.sin(a), 0)); s = V((-math.sin(a), math.cos(a), 0)); P = []; p = V((0, 0, .3)) + d * .25; th = math.atan(el); q = 7
        for j in range(q + 1): P.append(p.copy()); p = p + (d * math.cos(th) + UPZ * math.sin(th)) * (l / q); th -= .20 + .03 * j
        for j in range(1, q + 1):
            w = l * .30 * math.sin(pi * min(1, (j + .6) / (q + 1.1))) + .05; b = P[j - 1]; e = P[j]; t = (e - b); up = s.cross(t).normalized(); up = up if up.z > 0 else -up; c = .62 + .05 * j
            for sg in (-1, 1): tip = b + t * .95 + s * sg * w - UPZ * w * .22; o = b + t * .74; [fq(k, 'vegg', [b + nn * .008, o + nn * .008, tip + nn * .008], nn, [c * .8, c, c * 1.15]) for nn in (up, -up)]
    k.ground = .5; return k
def tough(n='tough', sd=5, m=15, h=2.2):
    """stiff mountain grass, one body of colour, bent by the wind"""
    k = N(n); r = random.Random(sd)
    for i in range(m): a = i * 2.4; q = .95 * math.sqrt((i + .5) / m); blade(k, (q * math.cos(a), q * math.sin(a), -.25), (math.cos(a) * (q * .6 + r.uniform(0, .3)) + .35, math.sin(a) * (q * .6 + r.uniform(0, .3)) + .1, 1), h * r.uniform(.55, 1.2), .25, 'vegg', .40, 1.05, .45)
    k.ground = .5; return k
YK = dict(fern=fern, tough=tough, wrack=wrack, strawpost=strawpost, farc=farc, shade=shade, cutface=cutface, slabs=slabs, track=track, mcart=lambda: mcart('mcart', 1), mcart_b=lambda: mcart('mcart_b', 0), toolshed=toolshed)
if __name__ == '__main__': run(YK)
