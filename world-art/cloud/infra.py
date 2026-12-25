"""Mist infrastructure and street props. Pieces that touch water have z 0 = water surface (streets at 6, decks at 18);
street pieces have z 0 = street. Front = -Y. Colliders: ['b',cx,cy,cz,sx,sy,sz,rz,ry,rx] (R = Rz Ry Rx) and ['c',cx,cy,r,z0,z1]."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from halls_m import *

def B2(k, c, s, a=0, ry=0, rx=0): k.col.append(['b', *c, *s, a, ry, rx])
def new(n): k = Kit(n); k.col = []; k.at = {}; return k
def plan(k, mat, pts, col=1.0):
    """flat face seen from above with a straight ground projection"""
    T = TILE[mat]; p = [V(q) for q in pts]; p = p if (p[1] - p[0]).cross(p[2] - p[0]).z > 0 else p[::-1]; k.poly(mat, p, [(q.x / T, q.y / T) for q in p], col)
def parapet(k, a, b, h=3.0, t=1.2, posts=True, mat='stone'):
    """low wall with coping from a to b (may slope), with collider"""
    a, b = V(a), V(b); d = b - a; L = math.hypot(d.x, d.y); ang = math.degrees(math.atan2(d.y, d.x)); sl = -math.degrees(math.atan2(d.z, L)); R = rz(ang) @ Matrix.Rotation(math.radians(sl), 3, 'Y'); m = (a + b) / 2; T = d.length
    k.box(mat, m + UPZ * (h / 2 - .3), (T, t, h + .2), R, 0, .92, (0, 0, 1)); k.box(mat, m + UPZ * (h + .02), (T + .02, t + .6, .56), R, .12); B2(k, m + UPZ * (h / 2), (T, t + .4, h + .6), ang, sl)
def posts4(k, p, s=2.0, h=4.6): k.box('stone', V(p) + UPZ * (h / 2 - .5), (s, s, h + 1), None, .14); k.box('stone', V(p) + UPZ * (h + .25), (s + .7, s + .7, .6), None, .16); B2(k, V(p) + UPZ * (h / 2), (s + .3, s + .3, h + 1))

def octbase():
    """many-sided stone base of the great hall, top 18 above the water, four openings for the causeways"""
    k = new('octbase'); A, s = 84.0, 84 * 2 * math.tan(pi / 8); zt = 18
    for i in range(8):
        th = 45 * i; f = rfr(A, th, 0); ax = i % 2 == 0; a = th + 90; p = f(-s / 2, 0, 0); p = p if (f(s / 2, 0, 0) - p).dot(V((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))) > 0 else f(s / 2, 0, 0)
        H = [] if ax else [(s / 2 + u - 5, s / 2 + u + 5, 1.5, 11) for u in (-21, 0, 21)]; k.wall('stone', p, a, s, -16, zt + 16, H, 2.2, False, 1, 1)
        for lo, hi, o in ((-16, 1.2, 2.2), (14.6, 16.2, .9)):   # plinth and string course
            w = s + 2 * o * math.tan(pi / 8); q = [f(-w / 2, o, hi), f(w / 2, o, hi), f(w / 2, o, lo), f(-w / 2, o, lo)]; fq(k, 'stone', q, f.n, .9); w2 = s; fq(k, 'stone', [f(-w / 2, o, hi), f(w / 2, o, hi), f(w2 / 2, 0, hi + .5), f(-w2 / 2, 0, hi + .5)], f.n + UPZ * 2, 1); fq(k, 'stone', [f(-w / 2, o, lo), f(w / 2, o, lo), f(w2 / 2, 0, lo - .01), f(-w2 / 2, 0, lo - .01)], -UPZ, .5)
        if not ax:
            for u in (-21, 0, 21):
                fq(k, 'basalt', [f(u - 5.1, -2.15, 1.4), f(u + 5.1, -2.15, 1.4), f(u + 5.1, -2.15, 11.1), f(u - 5.1, -2.15, 11.1)], f.n, .5); [k.beam('iron', f(u + q, -.9, 1.2), f(u + q, -.9, 11.2), .5, .5, 0) for q in (-3.6, -1.8, 0, 1.8, 3.6)]; [k.beam('iron', f(u - 5.1, -.9, z), f(u + 5.1, -.9, z), .5, .42, 0) for z in (4, 8.6)]; k.box('stone', f(u, .1, 11.9), (13, 1.6, 2.0), f.R, .2); [k.box('stone', f(u + q * 6.0, .1, 6.2), (2.2, 1.4, 9.6), f.R, .2) for q in (-1, 1)]
        g0 = 12.0 if ax else None; Y = -.9
        if ax: [parapet(k, f(q * 12.6, Y, zt), f(q * (s / 2 - .4), Y, zt)) for q in (-1, 1)]; [posts4(k, f(q * 13.6, Y, zt), 2.4, 5) for q in (-1, 1)]
        else: parapet(k, f(-s / 2 + .4, Y, zt), f(s / 2 - .4, Y, zt))
        c = rfr(A / math.cos(pi / 8), th + 22.5, 0); k.box('stone', c(0, -1.2, 1.5), (6.4, 6.0, 35.4), c.R, .3); k.box('stone', c(0, -1.2, 19.6), (7.2, 6.8, 1.4), c.R, .25); k.box('stone', c(0, -1.2, 22.0), (3.4, 3.4, 4), c.R, .2); k.col.append(['b', *c(0, -1.2, 11), 6.4, 6.0, 24, th + 22.5 - 90 + 90])
        V1, V2 = [V((A / math.cos(pi / 8) * math.cos(math.radians(th + q)), A / math.cos(pi / 8) * math.sin(math.radians(th + q)), zt)) for q in (-22.5, 22.5)]
        for t0, t1, cc in ((1, .82, .92), (.82, .58, 1)): plan(k, 'flag', [V1 * t0 + UPZ * zt * (1 - t0), V2 * t0 + UPZ * zt * (1 - t0), V2 * t1 + UPZ * zt * (1 - t1), V1 * t1 + UPZ * zt * (1 - t1)], cc)
    for a in (0, 45, 90, 135): B2(k, (0, 0, 1), (168, s, 34), a)
    k.at['lamps'] = [[round(x, 2) for x in rfr(A / math.cos(pi / 8), 45 * i + 22.5, 0)(0, -1.2, 24)] for i in range(8)]; return k

def causeway(L=40, W=24, zt=18):
    """straight raised causeway with an arch a boat fits under; runs along Y"""
    k = new('causeway'); sp = 13.0; n = 14; arch = lambda y: 1.5 + 11.5 * math.sqrt(max(0, 1 - (y / sp) ** 2)); ys = [-sp + 2 * sp * i / n for i in range(n + 1)]; T = TILE['stone']; X = W / 2
    for sx in (-1, 1):
        x = sx * X; F = lambda q, c=1.0: k.poly('stone', q if sx < 0 else q[::-1], [(p.y / T, p.z / T) for p in (q if sx < 0 else q[::-1])], c)
        for y0, y1 in ((-L / 2, -sp), (sp, L / 2)): F([V((x, y1, -16)), V((x, y0, -16)), V((x, y0, 1.5)), V((x, y1, 1.5))], [.6, .6, .85, .85]); F([V((x, y1, 1.5)), V((x, y0, 1.5)), V((x, y0, zt)), V((x, y1, zt))], [.9, .9, 1, 1])
        for a, b in zip(ys, ys[1:]): F([V((x, b, arch(b))), V((x, a, arch(a))), V((x, a, zt)), V((x, b, zt))])
        for i in range(n): a = V((x, ys[i], arch(ys[i]))); b = V((x, ys[i + 1], arch(ys[i + 1]))); d = (b - a).normalized(); nn = V((0, -d.z, d.y)); k.box('stone', (a + b) / 2 + nn * .7, (.9, (b - a).length + .06, 1.9), Matrix((V((1, 0, 0)), d, nn)).transposed(), .08, .85 + .15 * (i % 2))
        k.box('stone', (sx * (X + .25), 0, zt - 1.2), (1.1, L, .9), None, 0, .95, (0, 0, 1)); parapet(k, (sx * (X - .7), -L / 2, zt), (sx * (X - .7), L / 2, zt)); [k.box('stone', (sx * (X + .5), y, 5), (2.2, 4.6, 26), None, .25, .95) for y in (-L / 2 + 3.6, L / 2 - 3.6)]
        [posts4(k, (sx * (X - .7), y, zt), 2.2, 4.4) for y in (0,)]
    for a, b in zip(ys, ys[1:]): k.quad('stone', [(-X, a, arch(a)), (X, a, arch(a)), (X, b, arch(b)), (-X, b, arch(b))][::-1], .6)
    for s in (-1, 1): fq(k, 'stone', [(-X, s * sp, -16), (X, s * sp, -16), (X, s * sp, 1.5), (-X, s * sp, 1.5)], (0, -s, 0), .7); fq(k, 'stone', [(-X, s * L / 2, -16), (X, s * L / 2, -16), (X, s * L / 2, zt), (-X, s * L / 2, zt)], (0, s, 0), .8); B2(k, (0, s * (L / 2 + sp) / 2, 0), (W, L / 2 - sp, 32)); B2(k, (0, s * (sp - 1.6), 9), (W, 3.4, 11))
    for x0, x1, c in ((-X, -4, .9), (-4, 4, 1), (4, X, .9)): plan(k, 'flag', [(x0, -L / 2, zt), (x1, -L / 2, zt), (x1, L / 2, zt), (x0, L / 2, zt)], c)
    B2(k, (0, 0, zt - 1.6), (W, L, 3.2)); k.at['lamps'] = [[s * (X - .7), 0, zt + 5] for s in (-1, 1)]; return k

def ramp(L=40, W=24, z1=18, z0=6):
    """broad stair ramp from the causeway (y +20, 18) down to the streets (y -20, 6)"""
    k = new('ramp'); X = W / 2; n = 20; T = TILE['stone']; st = (z1 - z0) / n; tr = L / n
    for i in range(n): y0 = -L / 2 + tr * i; z = z0 + st * (i + 1); plan(k, 'flag', [(-X + 1.2, y0, z), (X - 1.2, y0, z), (X - 1.2, y0 + tr, z), (-X + 1.2, y0 + tr, z)], .95 + .05 * (i % 2)); k.box('stone', (0, y0 + .28, z - st / 2 + .02), (W - 2, .56, st + .06), None, .06, .9)
    for sx in (-1, 1):
        q = [V((sx * X, L / 2, -16)), V((sx * X, -L / 2, -16)), V((sx * X, -L / 2, z0)), V((sx * X, L / 2, z1))]; q = q if sx < 0 else q[::-1]; k.poly('stone', q, [(p.y / T, p.z / T) for p in q], [.6, .6, 1, 1] if sx < 0 else [1, 1, .6, .6]); parapet(k, (sx * (X - .7), -L / 2 + 1, z0 + .3), (sx * (X - .7), L / 2, z1)); posts4(k, (sx * (X - .7), -L / 2 + 1, z0 - .2), 2.6, 5.4); posts4(k, (sx * (X - .7), L / 2 - .01, z1), 2.2, 4.4); [k.box('stone', (sx * (X + .5), y, -16 + (z0 + (z1 - z0) * (y + L / 2) / L + 14) / 2), (2.2, 4, z0 + (z1 - z0) * (y + L / 2) / L + 14), None, .25, .95) for y in (-10, 4, 17)]
    fq(k, 'stone', [(-X, L / 2, -16), (X, L / 2, -16), (X, L / 2, z1), (-X, L / 2, z1)], (0, 1, 0), .8); fq(k, 'stone', [(-X, -L / 2, -16), (X, -L / 2, -16), (X, -L / 2, z0), (-X, -L / 2, z0)], (0, -1, 0), .8); a = math.degrees(math.atan2(z1 - z0, L)); c = math.cos(math.radians(a)); B2(k, (0, .3, 12 + st / 2 - 2 / c), (W, L / c, 4), 0, 0, a); B2(k, (0, 3, -6), (W, L - 6, 26 - 6)); k.at['lamps'] = [[s * (X - .7), -L / 2 + 1, z0 + 5.8] for s in (-1, 1)]; return k

def kerb(L=20):
    """quay edge: heavy coping stones, lies along X, wall face at y 0 (front), z 0 = street"""
    k = new('kerb'); r = random.Random(4); x = -L / 2; i = 0
    while x < L / 2 - .1: w = min(r.uniform(3.2, 4.6), L / 2 - x); w = w if L / 2 - x - w > 1.6 else L / 2 - x; k.box('stone', (x + w / 2, .75, -.12), (w - .06, 2.5, 1.2), None, .14, r.uniform(.86, 1.02)); x += w
    k.ground = 9; return k
def qsteps():
    """stone stair from the street (z 6) down into the water, built against the quay wall"""
    k = new('qsteps'); W = 10; n = 13; st, tr = .72, 1.15
    for i in range(n): z = 6 - st * (i + .12); k.box('stone', (0, -tr * (i + .5), (z - 9) / 2), (W, tr + .02, z + 9), None, .07, .86 + .12 * (i % 2), (0, 0, 1))
    [k.box('stone', (s * (W / 2 + .7), -4.2, -.2), (1.6, 8.6, 15.6), None, .2, .95, (0, 0, 1)) for s in (-1, 1)]; [k.box('stone', (s * (W / 2 + .7), -8.0, 8.4), (2.0, 2.0, 2.2), None, .2) for s in (-1, 1)]; [B2(k, (s * (W / 2 + .7), -4.2, -.2), (1.6, 8.6, 15.6)) for s in (-1, 1)]; a = math.degrees(math.atan2(st, tr)); L = n * tr / math.cos(math.radians(a)); B2(k, (0, -n * tr / 2 + .4 * math.sin(math.radians(a)), 6 - st * n / 2 - 1.0 / math.cos(math.radians(a)) + .1), (W, L, 2), 0, 0, a); return k
def ladder():
    """iron rungs on a quay wall (wall face y 0): from under water to just over the edge (z 6)"""
    k = new('ladder')
    for s in (-1, 1): k.tube('iron', [(s * 1.0, -.7, -5), (s * 1.0, -.7, 7.0), (s * 1.0, -.45, 7.9), (s * 1.0, .3, 8.2), (s * 1.0, 1.0, 7.8), (s * 1.0, 1.15, 5.9)], .13, 6, 1, True, 1); [k.beam('iron', (s * 1.0, .1, z), (s * 1.0, -.7, z), .2, .2, 0) for z in (-3, 1, 4.6)]
    [k.tube('iron', [(-1.0, -.7, -4.4 + i), (1.0, -.7, -4.4 + i)], .09, 6, 1, True, 1) for i in range(12)]; k.at['truss'] = [[0, -.7, .9, 2, 2, 11.8]]; return k

def br_stone(L=34, W=12, rise=3.4):
    """stone humpback bridge over a 20 wide canal; z 0 = water, ends at street height 6"""
    k = new('br_stone'); n = 16; X = W / 2; T = TILE['stone']; top = lambda y: 6 + rise * (1 + math.cos(2 * pi * y / L)) / 2; sp = 9.6; ar = lambda y: -.6 + 7.6 * math.sqrt(max(0, 1 - (y / sp) ** 2)); ys = sorted({-L / 2 + L * i / n for i in range(n + 1)} | {-sp, sp} | {sp * q / 6 for q in range(-6, 7)})
    for a, b in zip(ys, ys[1:]):
        if b - a < 1e-4: continue
        m = (a + b) / 2; plan(k, 'flag', [(-X, a, top(a)), (X, a, top(a)), (X, b, top(b)), (-X, b, top(b))], .98); la, lb = (ar(a), ar(b)) if abs(m) < sp else (-14, -14)
        for sx in (-1, 1): q = [V((sx * X, b, lb)), V((sx * X, a, la)), V((sx * X, a, top(a))), V((sx * X, b, top(b)))]; q = q if sx < 0 else q[::-1]; k.poly('stone', q, [(p.y / T, p.z / T) for p in q], .95)
        if abs(m) < sp: k.quad('stone', [(-X, a, la), (X, a, la), (X, b, lb), (-X, b, lb)][::-1], .6); [k.box('stone', V((sx * X, m, (la + lb) / 2)) + (nn := V((0, -(lb - la), b - a)).normalized()) * .5, (.8, math.hypot(b - a, lb - la) + .05, 1.4), Matrix((V((1, 0, 0)), V((0, b - a, lb - la)).normalized(), nn)).transposed(), .07, U(.85, 1.02)) for sx in (-1, 1)]
    for s in (-1, 1): fq(k, 'stone', [(-X, s * sp, -14), (X, s * sp, -14), (X, s * sp, -.6), (-X, s * sp, -.6)], (0, -s, 0), .7); B2(k, (0, s * (L / 2 + sp) / 2, -4.3), (W, L / 2 - sp, 20))
    [fq(k, 'stone', [(-X, s * L / 2, -14), (X, s * L / 2, -14), (X, s * L / 2, 6), (-X, s * L / 2, 6)], (0, s, 0), .85) for s in (-1, 1)]
    m = 10; Y = [-L / 2 + L * i / m for i in range(m + 1)]
    for a, b in zip(Y, Y[1:]): an = math.degrees(math.atan2(top(b) - top(a), b - a)); B2(k, (0, (a + b) / 2, (top(a) + top(b)) / 2 - .75), (W, math.hypot(b - a, top(b) - top(a)) + .1, 1.5), 0, 0, an); [parapet(k, (sx * (X - .5), a, top(a)), (sx * (X - .5), b, top(b)), 2.6, .9) for sx in (-1, 1)]
    [posts4(k, (sx * (X - .5), sy * (L / 2 - .4), 5.8), 1.9, 4.0) for sx in (-1, 1) for sy in (-1, 1)]; k.at['lamps'] = [[-X + .5, -L / 2 + .4, 10.4], [X - .5, L / 2 - .4, 10.4]]; return k
def rail(k, P, h=3.0, every=1, r=.32):
    """timber handrail along points P (deck height)"""
    P = [V(p) for p in P]
    for a, b in zip(P, P[1:]): [k.beam('timber', a + UPZ * q, b + UPZ * q, r * (1.25 if q == h else .8), r * (.9 if q == h else .8), .04) for q in (h, h * .52)]
    for p in P: k.beam('timber', p - UPZ * .7, p + UPZ * (h + .12), r * 1.3, r * 1.3, .05)
def br_wood(L=28, W=9, rise=1.6):
    """light plank bridge on piles, slightly arched"""
    k = new('br_wood'); X = W / 2; top = lambda y: 6.1 + rise * (1 - (2 * y / L) ** 2); n = 26
    for i in range(n): a, b = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n; an = math.degrees(math.atan2(top(b) - top(a), b - a)); k.box('trim', (U(-.08, .08), (a + b) / 2, (top(a) + top(b)) / 2 - .16), (W + U(-.1, .35), L / n - .07, .34), (an, 0, U(-.4, .4)), .04, U(.8, 1.05), (1, 0, 0))
    Y = [-L / 2 + L * i / 8 for i in range(9)]
    for sx in (-1, 0, 1): [k.beam('timber', (sx * (X - .9), a, top(a) - .72), (sx * (X - .9), b, top(b) - .72), .7, .85, 0) for a, b in zip(Y, Y[1:])]
    for y in (-6.4, 6.4): [k.tube('timber', [(sx * (X - .3), y, -14), (sx * (X - .3), y, top(y) - .1)], .5, 8, [.55, 1], True, 2) for sx in (-1, 1)]; k.beam('timber', (-X - .5, y, top(y) - 1.35), (X + .5, y, top(y) - 1.35), .7, .8, .06); k.beam('timber', (-X + .3, y, -2), (X - .3, y, top(y) - 1.6), .4, .5, .04)
    for sx in (-1, 1): rail(k, [(sx * (X - .15), y, top(y)) for y in Y]); [B2(k, (sx * (X - .15), (a + b) / 2, (top(a) + top(b)) / 2 + 1.5), (.5, b - a, 3.2), 0, 0, 0) for a, b in zip(Y, Y[1:])]
    for a, b in zip(Y, Y[1:]): B2(k, (0, (a + b) / 2, (top(a) + top(b)) / 2 - .5), (W, math.hypot(b - a, top(b) - top(a)) + .08, 1), 0, 0, math.degrees(math.atan2(top(b) - top(a), b - a)))
    k.ground = 6.2; return k
def br_roof(L=30, W=12):
    """covered bridge: plank deck on stone piers with a shingle roof and lamps"""
    k = new('br_roof'); X = W / 2; z = 6.1; n = 26; [k.box('trim', (0, -L / 2 + L * (i + .5) / n, z - .17), (W, L / n - .06, .34), None, .04, U(.8, 1.05), (1, 0, 0)) for i in range(n)]; [k.beam('timber', (x, -L / 2, z - .85), (x, L / 2, z - .85), .9, 1.05, 0) for x in (-X + .8, 0, X - .8)]; B2(k, (0, 0, z - .6), (W, L, 1.2))
    for y in (-5.6, 5.6): k.box('stone', (0, y, -5.0), (W + 1.2, 3, 18.6), None, .3); B2(k, (0, y, -5), (W + 1.2, 3, 18.6))
    Y = [-L / 2 + 1, -5.6, 5.6, L / 2 - 1]; ht = z + 11
    for sx in (-1, 1): [k.beam('timber', (sx * (X - .5), y, z - .4), (sx * (X - .5), y, ht), .85, .85, .09) for y in Y]; k.beam('timber', (sx * (X - .5), -L / 2, ht - .3), (sx * (X - .5), L / 2, ht - .3), .7, .9, .06); [B2(k, (sx * (X - .5), y, z + 5.5), (.9, .9, 11)) for y in Y]; rail(k, [(sx * (X - .5), -L / 2 + 1 + (L - 2) * i / 8, z) for i in range(9)]); B2(k, (sx * (X - .5), 0, z + 1.6), (.6, L - 2, 3.2)); [k.beam('timber', (sx * (X - .5), y, ht - 3), (sx * (X - .5), y + s * 2.4, ht - .5), .4, .45, .04) for y in Y for s in (-1, 1) if abs(y + s * 2.4) < L / 2]
    for y in Y: k.beam('timber', (-X + .2, y, ht - .4), (X - .2, y, ht - .4), .7, .9, .06); k.beam('timber', (0, y, ht - .2), (0, y, ht + 4.4), .5, .5, .05)
    q = new('r'); H = Hull(L + .6, W, ht, 5.6, prow=2.2, lift=1.6, eave=2.4); H.roof(q, 'tileb', 7, 4); merge(k, q, (0, 0, 0), 90); [k.col.append(['b', s * 3.9, 0, ht + 2.6, 9.6, L + 5, .6, 0, s * 37, 0]) for s in (-1, 1)]; [lamp(k, 0, y, ht - .8, 1.2, True) for y in (-5.6, 5.6)]; k.at['light'] = [[0, -5.6, ht - 3.2], [0, 5.6, ht - 3.2]]; k.ground = 6.2; return k

def gate():
    """village gate: two squat round stone towers, a roofed bridge between them, open leaves"""
    k = new('gate'); R = 9; gx = 18.6
    for s in (-1, 1):
        c = (s * gx, 0); k.ring('stone', [(R + 1.6, -4), (R + .8, 0), (R + .3, 3), (R, 3.6), (R - .5, 25)], 32, c, 3, [.6, .85, 1, .95, 1]);
        for a in (270, 90, 180 if s < 0 else 0): f = rfr(R - .25, a, 14, c); k.box('timber', f(0, .1, 1.6), (1.7, .7, 4.2), f.R, .06); k.box('pane', f(0, .42, 1.6), (.9, .2, 3.2), f.R, 0)
        k.ring('timber', [(R - 1, 24.6), (R + 1.0, 24.6), (R + 1.0, 25.6), (R - 1, 25.6)], 32, c, 6, [.6, .8, 1, .9]); [k.beam('timber', rfr(R - .6, 360 * i / 14, 24.3, c)(0, -.3, 0), rfr(R - .6, 360 * i / 14, 24.3, c)(0, 1.9, 0), .5, .6, .04) for i in range(14)]
        hs = [((270 + 360 * i / 8) % 360, 2.4, 28, 32) for i in range(8)]; rwall(k, 'plaster', R + .4, R + .2, 25.6, 35, hs, 32, .7, c, cols=(.75, 1)) if False else None
        q = new('t'); rwall(q, 'plaster', R + .4, R + .2, 25.6, 35, hs, 32, .7, cols=(.75, 1)); [wframe(q, rfr(R + .3, a, z0), w, z1 - z0, i % 3 == 0) for i, (a, w, z0, z1) in enumerate(hs)]; ribroof(q, [(R + 4.6, 34.0), (R + 2.4, 35.2), (R - 2.4, 38.4), (3.6, 43), (.5, 48)], 32, ribs=9, tails=18); finial(q, 0, 0, 47.6, 1.0); merge(k, q, (*c, 0)); k.col += [['c', *c, R + .6, -4, 25], ['c', *c, R + .6, 25, 36], ['c', *c, 6, 36, 41]]
    w = 2 * (gx - R); zb = 17.5; k.box('stone', (0, 0, zb + .6), (w + 3, 8.4, 2.6), None, .25); k.box('board', (0, 0, zb + 5.6), (w + 2.6, 7.2, 7.6), None, .05, 1.05, (0, 0, 1)); [k.beam('timber', (-w / 2 - 1, y, zb + q), (w / 2 + 1, y, zb + q), .6, .7, .06) for y in (-3.7, 3.7) for q in (2.2, 9.0)]; [k.beam('timber', (x, y * 3.7, zb + 2), (x, y * 3.7, zb + 9), .5, .5, 0) for x in (-8, 8) for y in (-1, 1)]; H = Hull(w + 4, 8.6, zb + 9.3, 6.4, prow=.4, lift=.5, eave=2.4, over=.2); H.roof(k, 'tile', 5, 4, tail=False); B2(k, (0, 0, zb + 5), (w + 3, 8, 11.4)); B2(k, (0, 0, zb + 12), (w + 3, 5, 4))
    k.box('stone', (0, 0, .1), (w + 1, 9, .5), None, .1); B2(k, (0, 0, 0), (w + 1, 9, .5))
    for s in (-1, 1):       # leaves, folded back against the towers on the inside (+Y)
        k.box('stone', (s * (w / 2 - .2), 0, 8.6), (3, 8.4, 17.6), None, .3); B2(k, (s * (w / 2 - .2), 0, 8.6), (3, 8.4, 17.6)); q = new('l'); [q.box('board', (1.0 + 1.55 * i, 0, 8.2), (1.5, .5, 15.4), None, .04, .9 + .12 * (i % 2), (0, 0, 1)) for i in range(5)]; [q.box('timber', (4.1, .02, z), (7.9, .9, .9), None, .06) for z in (2.2, 8.2, 14.2)]; [q.ring('iron', [(0, z - .3), (.35, z - .3), (.35, z + .3), (0, z + .3)], 8, (.1, 0), 1) for z in (2.2, 14.2)]; a = 90 - s * 0; merge(k, q, (s * (w / 2 - 1.9), 4.0, 0), 90); B2(k, (s * (w / 2 - 1.9), 8.2, 8.2), (1, 7.8, 15.6))
    k.box('trim', (0, -3.86, zb + 5.6), (6.4, .4, 6.4), None, .1, .9); k.box('trim', (0, 3.86, zb + 5.6), (6.4, .4, 6.4), None, .1, .9); k.at['mark'] = [[0, -4.1, zb + 5.6, 5.6, 0], [0, 4.1, zb + 5.6, 5.6, 180]]
    for x in (-6.6, 6.6): lamp(k, x, -4.6, zb - 1.0 + 1.3, 1.4, True); k.beam('timber', (x, -3.2, zb + .5), (x, -5.0, zb + .5), .4, .5, .04)
    k.at['light'] = [[-6.6, -4.6, zb - 2.4], [6.6, -4.6, zb - 2.4]]; return k

def pier(L=20, W=10):
    """pier piece along Y, deck 5.6 over the water, on tarred piles"""
    k = new('pier'); z = 5.6; n = 18; [k.box('trim', (U(-.1, .1), -L / 2 + L * (i + .5) / n, z - .17), (W + U(-.05, .35), L / n - .08, .34), (0, 0, U(-.4, .4)), .04, U(.78, 1.05), (1, 0, 0)) for i in range(n)]; [k.beam('timber', (x, -L / 2, z - .82), (x, L / 2, z - .82), .7, .95, 0) for x in (-W / 2 + .8, 0, W / 2 - .8)]
    for y in (-L / 4, L / 4):
        for s in (-1, 1): k.tube('timber', [(s * (W / 2 + .1), y, -15), (s * (W / 2 + .1), y, z + 2.6)], .58, 9, [.5, 1.05], True, 2); k.ring('iron', [(.5, z + 1.9), (.66, z + 1.9), (.66, z + 2.3), (.5, z + 2.3)], 9, (s * (W / 2 + .1), y), 1); k.col.append(['c', s * (W / 2 + .1), y, .6, -8, z + 2.6])
        k.beam('timber', (-W / 2 - .5, y, z - 1.6), (W / 2 + .5, y, z - 1.6), .7, .8, .06); k.beam('timber', (-W / 2, y, -1.5), (W / 2, y, z - 1.9), .4, .5, .04)
    B2(k, (0, 0, z - .5), (W, L, 1)); k.ground = 9; return k

def boat(k, L, W, D, at=(0, 0, 0), mat='board', sheer=1.2, inner='trim'):
    """closed little hull: outer skin, inner skin, gunwale, floor boards. at = middle, keel at z at"""
    n, m = 14, 6; hw = lambda t: W / 2 * max(0, 1 - abs(t) ** 2.6) ** .75; ks = lambda t: D * .42 * abs(t) ** 4; tp = lambda t: D + sheer * abs(t) ** 2.2; c = V(at)
    P = lambda t, j, o: c + V(((t * L / 2) * (1 - .012 * o * 6 * abs(t)), (hw(t) - o * .22 if hw(t) > .4 else hw(t) * (1 - o * .5)) * math.sin(j / m * pi / 2) ** .7, ks(t) + (tp(t) - ks(t)) * (1 - math.cos(j / m * pi / 2)) ** .8 + (o * .22 if j < m else 0)))
    ts = [-1 + 2 * i / n for i in range(n + 1)]
    for s in (-1, 1):
        Q = lambda t, j, o: V((P(t, j, o).x, c.y + s * (P(t, j, o).y - 0) if False else c.y + s * (P(t, j, o).y - c.y), P(t, j, o).z))
        for a, b in zip(ts, ts[1:]):
            for j in range(m):
                for o, mt, sg, cc in ((0, mat, 1, 1.0), (1, inner, -1, .7)):
                    q = [Q(a, j, o), Q(b, j, o), Q(b, j + 1, o), Q(a, j + 1, o)]; q = [p for i, p in enumerate(q) if all((p - r).length > 1e-3 for r in q[:i])]
                    if len(q) > 2: fq(k, mt, q, V((0, s * sg, -.5 * sg)), cc * (.75 + .25 * j / m), (1, 0, 0))
            u, v = Q(a, m, 0), Q(b, m, 0); k.beam('timber', u, v, .34, .42, 0)
    for e in (-1, 1): k.beam('timber', c + V((e * L / 2 * .97, 0, ks(1) * .8)), c + V((e * (L / 2 + .3), 0, tp(1) + .7)), .42, .55, .05)
    zf = D * .34; w = hw(0) * .62; k.box('trim', c + V((0, 0, zf)), (L * .62, 2 * w, .16), None, 0, .8, (1, 0, 0)); return hw, tp
def rowboat():
    k = new('rowboat'); boat(k, 14, 5.0, 2.3, (0, 0, -.55)); [k.box('trim', (x, 0, 1.17), (1.1, 4.75 - .13 * abs(x), .22), None, .04) for x in (-3.4, 0, 3.4)]; [k.tube('trim', [(-3.6, s * .9, 1.38), (3.8, s * 1.1, 1.40)], .11, 6, 1, True, 1) for s in (-1, 1)]; [k.box('trim', (4.4, s * 1.12, 1.41), (1.9, .5, .1), None, .02) for s in (-1, 1)]; B2(k, (0, 0, .2), (11.5, 4.4, 1.4)); k.ground = 0; return k
def fishboat():
    """small sailing boat with a furled sail, stern lamp, net and baskets"""
    k = new('fishboat'); boat(k, 27, 8.4, 4.2, (0, 0, -1.9), 'board', 2.0); k.box('trim', (0, 0, .9), (19, 5.8, .24), None, .04, .9, (1, 0, 0)); k.tube('timber', [(2.0, 0, -1.2), (2.0, 0, 21)], [.42, .2], 9, 1, True, 1); k.tube('timber', [(1.6, 0, 6.2), (-10.6, 0, 7.4)], [.24, .16], 8, 1, True, 1)
    for i in range(9): x0 = 1.0 - 1.22 * i; k.tube('sail', [(x0, 0, 6.9 + .1 * i), (x0 - .66, 0, 7.04 + .1 * i), (x0 - 1.26, 0, 7.02 + .1 * i)], [.55 - .03 * i, .78 - .04 * i, .52 - .03 * i], 8, .95 + .05 * (i % 2), True, 1)
    [k.tube('rope', [(1.0 - 1.22 * i - .02, 0, 6.9 + .1 * i)] * 1 + [(1.02 - 1.22 * i + .12, 0, 6.9 + .1 * i)], .70 - .034 * i, 9, 1, True, 1) for i in range(1, 9)]; [rope(k, (2.0, 0, 19.6), p, .0) for p in ((13.0, 0, 4.4), (-1.5, 3.9, 2.7), (-1.5, -3.9, 2.7), (-10.3, 0, 7.7))]
    k.beam('timber', (-11.2, 0, 1.6), (-11.2, 0, 7.0), .4, .4, .04); k.beam('timber', (-11.3, 0, 6.8), (-9.4, 0, 6.8), .3, .3, .04) if False else None; k.beam('timber', (-11.2, 0, 6.8), (-13.2, 0, 6.8), .3, .34, .04); lamp(k, -12.8, 0, 6.7, 1.0, True); barrel(k, -7.8, 1.6, 1.0, .8); crate(k, -7.4, -1.4, 1.0, 1.9, 12, 'fish'); [lump(k, 'rope', (6.0 + U(-1.2, 1.2), U(-1, 1), 1.0), U(1.0, 1.4), U(.6, 1.1), 9, i, .1) for i in range(4)]; B2(k, (0, 0, .2), (23, 7.0, 1.6)); k.col.append(['c', 2, 0, .45, 1, 20]); [B2(k, (0, s * 3.8, 1.6), (18, .5, 1.7)) for s in (-1, 1)]; k.at['light'] = [[-12.8, 0, 4.8]]; k.ground = 0; return k

# ---------- street props (z 0 = ground)
def lpost():
    k = new('lpost'); k.box('stone', (0, 0, .5), (2.2, 2.2, 1.6), None, .2); k.beam('timber', (0, 0, .8), (0, 0, 13.6), .8, .8, .1); k.beam('timber', (0, .7, 12.6), (0, -3.0, 12.6), .45, .55, .05); k.beam('timber', (0, -.2, 10.4), (0, -2.2, 12.5), .35, .4, .04); lamp(k, 0, -2.5, 12.4, 1.5, True); k.box('tileb', (0, 0, 13.9), (1.6, 1.6, .5), None, .1); B2(k, (0, 0, 6.5), (1.0, 1.0, 13)); B2(k, (0, 0, .6), (2.2, 2.2, 1.4)); k.at['light'] = [[0, -2.5, 9.8]]; return k
def lstone():
    k = new('lstone'); k.ring('stone', [(0, -.6), (1.7, -.6), (1.6, .5), (1.1, .8), (.62, 1.3), (.55, 3.8), (1.2, 4.4), (1.3, 4.9), (0, 4.9)], 12, (0, 0), 1, [.6, .7, 1, 1, .8, .9, 1, 1, .9]); [k.box('stone', (sx * .72, sy * .72, 5.75), (.36, .36, 1.9), None, .04) for sx in (-1, 1) for sy in (-1, 1)]; k.ring('paper', [(0, 4.85), (.62, 4.85), (.62, 6.6), (0, 6.6)], 10, (0, 0), 1); k.ring('stone', [(0, 6.5), (1.9, 6.4), (2.0, 6.8), (1.2, 7.5), (.4, 8.0), (.3, 8.6), (0, 8.8)], 12, (0, 0), 1, [.6, .7, 1, 1, .9, 1, 1]); lump(k, 'moss', (.4, .3, 7.35), .7, .4, 8, 3, .3); k.col.append(['c', 0, 0, 1.3, 0, 8]); k.at['light'] = [[0, 0, 5.8]]; return k
def laundry():
    """washing line between two poles; everything hangs over 9 studs"""
    k = new('laundry'); L = 18; [k.beam('timber', (s * L / 2, 0, -.6), (s * L / 2, 0, 14.2), .6, .6, .07) for s in (-1, 1)]; [k.beam('timber', (s * L / 2, -1.6, 13.5), (s * L / 2, 1.6, 13.5), .4, .4, .05) for s in (-1, 1)]; [k.box('stone', (s * L / 2, 0, .2), (1.7, 1.7, .9), None, .15) for s in (-1, 1)]
    for y in (-1.3, 1.3):
        sag = .45; zz = lambda x: 13.5 - sag * (1 - (2 * x / L) ** 2); rope(k, (-L / 2, y, 13.5), (L / 2, y, 13.5), sag, .07, 14); x = -L / 2 + 1.2
        while x < L / 2 - 2.6:
            w = U(1.7, 2.9); h = U(2.4, 3.6); m = random.choice(('sail', 'cloth', 'sail', 'rust', 'cloth')); Q = [(x, zz(x)), (x + w / 2, zz(x + w / 2)), (x + w, zz(x + w))]; b = U(-.25, .25)
            for (x0, z0), (x1, z1) in zip(Q, Q[1:]):
                for t0, t1 in ((0, .5), (.5, 1)):
                    f = lambda t: b * math.sin(t * pi * .8); q = [(x0, y + f(t1), z0 - h * t1), (x1, y + f(t1), z1 - h * t1), (x1, y + f(t0), z1 - h * t0 + .05), (x0, y + f(t0), z0 - h * t0 + .05)]; fq(k, m, q, (0, -1, 0), 1); fq(k, m, [(a, c + .07, d) for a, c, d in q], (0, 1, 0), .85)
            x += w + U(.3, .9)
    [k.col.append(['b', s * L / 2, 0, 7, .7, .7, 14, 0]) for s in (-1, 1)]; return k
def net(k, P, Q, nu=10, nv=6, sag=1.0, r=.045, mat='rope'):
    """knotted net between two edges (lists of points) with sag"""
    g = lambda u, v: P[0].lerp(P[1], u).lerp(Q[0].lerp(Q[1], u), v) - UPZ * sag * 4 * v * (1 - v) * (.7 + .3 * math.sin(u * 9)); G = [[g(i / nu, j / nv) for i in range(nu + 1)] for j in range(nv + 1)]
    for row in G: k.tube(mat, row, r, 4, .9, True, 1)
    for i in range(nu + 1): k.tube(mat, [G[j][i] for j in range(nv + 1)], r, 4, .9, True, 1)
def netrack():
    k = new('netrack'); L = 14
    for s in (-1, 1): [k.beam('timber', (s * L / 2, y, -.4), (s * L / 2, 0, 10.4), .45, .45, .05) for y in (-2.6, 2.6)]; k.beam('timber', (s * L / 2, -1.3, 5), (s * L / 2, 1.3, 5), .35, .35, .04)
    k.beam('timber', (-L / 2 - .8, 0, 10.2), (L / 2 + .8, 0, 10.2), .5, .5, .05); [k.beam('timber', (-L / 2 - .4, s * 1.35, 5.1), (L / 2 + .4, s * 1.35, 5.1), .36, .36, .04) for s in (-1, 1)]
    for s in (-1, 1): net(k, [V((-L / 2 + .8, s * .1, 10.3)), V((L / 2 - .8, s * .1, 10.3))], [V((-L / 2 + 1.0, s * 1.5, 5.2)), V((L / 2 - 1.0, s * 1.5, 5.2))], 14, 7, -.5)
    [k.ring('trim', [(0, 9.62), (.3, 9.7), (.36, 9.95), (.3, 10.2), (0, 10.28)], 8, (x, -.35), 1) for x in (-5, -2.4, 0.4, 3.1, 5.4)]; B2(k, (0, 0, 5), (L + 1, 3.2, 10)); return k
def fishrack():
    k = new('fishrack'); L = 9
    for s in (-1, 1): k.beam('timber', (s * L / 2, 0, -.4), (s * L / 2, 0, 7.4), .5, .5, .06); k.box('stone', (s * L / 2, 0, .2), (1.4, 1.4, .8), None, .12)
    for z in (4.4, 7.0):
        k.beam('timber', (-L / 2 - .5, 0, z), (L / 2 + .5, 0, z), .34, .34, .04)
        for i in range(8): x = -L / 2 + 1 + (L - 2) * i / 7; k.tube('fish', [(x, 0, z + .1), (x, -.02, z - .35), (x, 0, z - 1.0), (x, 0, z - 1.55), (x, 0, z - 1.75)], [.05, .17, .22, .09, .04], 6, 1, True, 1); k.tube('fish', [(x, 0, z - 1.65), (x, 0, z - 2.1)], [.05, lambda b: .3 if abs(math.cos(b)) > .8 else .05], 6, .9, True, 1)
    B2(k, (0, 0, 3.6), (L + 1, .8, 7.2)); return k
def crates(): k = new('crates'); crate(k, 0, 0, 0, 2.6, 6); crate(k, 2.9, .3, 0, 2.3, -9, 'fish'); crate(k, .2, .1, 2.11, 2.0, 24); crate(k, -1.0, -2.6, 0, 2.0, 40); B(k, 1.2, .1, 1.1, 5.4, 2.8, 2.2); B(k, .2, .1, 3, 2.1, 2.1, 1.7); B(k, -1, -2.6, .85, 2.1, 2.1, 1.7); return k
def barrels(): k = new('barrels'); barrel(k, 0, 0, 0, 1.05); barrel(k, 2.5, .5, 0, .95); barrel(k, 1.1, -2.2, 0, .85); [k.col.append(['c', x, y, 1.15 * s, 0, 2.9 * s]) for x, y, s in ((0, 0, 1.05), (2.5, .5, .95), (1.1, -2.2, .85))]; return k
def baskets():
    k = new('baskets')
    for x, y, r, h, f in ((0, 0, 1.2, 1.7, 1), (2.6, .4, 1.0, 1.4, 0), (1.3, -1.9, .9, 1.2, 1)):
        k.ring('straw', [(0, -.05), (r * .8, -.05), (r, h * .6), (r * .96, h), (r * .84, h), (r * .86, h * .7), (0, h * .66)], 12, (x, y), 1, [.5, .6, 1, 1, .9, .6, .5]); k.ring('straw', [(r * .92, h - .1), (r * 1.06, h - .08), (r * 1.06, h + .12), (r * .92, h + .14)], 12, (x, y), 1); [fishy(k, (x + U(-.2, .2), y + U(-.35, .35), h * .74 + .1 * i), U(0, 360), r * .62) for i in range(4)] if f else None
    B(k, 1.2, -.5, .8, 4, 3, 1.6); return k
def coil():
    k = new('coil'); [k.ring('rope', [(r - .17, .0 + z), (r, -.15 + z), (r + .17, .0 + z), (r, .17 + z), (r - .17, .0 + z)][::1], 16, (0, 0), 8) for r, z in ((1.35, .15), (1.0, .15), (1.25, .42), (.95, .44), (1.15, .68))]; k.tube('rope', [(1.3, 0, .16), (2.2, -.5, .12), (2.9, -.2, .12), (3.4, -.6, .12)], .15, 6, 1, True, 1); return k
def bollard(): k = new('bollard'); k.ring('stone', [(1.0, -.8), (.95, .3), (.7, .5), (.62, 1.9), (.95, 2.2), (.9, 2.6), (.5, 2.9), (0, 3.0)], 12, (0, 0), 1, [.6, .9, .9, 1, 1, 1, 1, 1]); [k.ring('rope', [(.62, z), (.8, z + .13), (.62, z + .26)], 12, (0, 0), 4) for z in (.8, 1.04, 1.28)]; k.col.append(['c', 0, 0, .9, -.5, 2.9]); return k
def well():
    k = new('well'); k.ring('stone', [(3.0, -1), (2.9, 2.4), (3.1, 2.5), (3.1, 3.0), (2.2, 3.0), (2.15, 1.0), (0, 1.0)], 20, (0, 0), 1 + 1, [.6, 1, 1, 1, .9, .4, .35]); k.ring('pane', [(2.2, 1.6), (0, 1.61)], 16, (0, 0), 1, 1 and [1, 1.1]); [k.beam('timber', (s * 2.7, 0, 2.6), (s * 2.7, 0, 11.2), .5, .5, .06) for s in (-1, 1)]; k.tube('timber', [(-3.4, 0, 7.4), (3.4, 0, 7.4)], .28, 8, 1, True, 1); k.tube('rope', [(-.8, 0, 7.4), (.8, 0, 7.4)], .42, 8, 1, True, 2); k.tube('rope', [(.3, -.4, 7.4), (.3, -.4, 4.4)], .07, 5, 1, True, 1); k.ring('trim', [(0, 3.2), (.5, 3.2), (.62, 4.4), (.5, 4.4), (.42, 3.5), (0, 3.5)], 10, (.3, -.4), 1, [.6, .8, 1, .9, .5, .5]); k.tube('iron', [(-.25, -.4, 4.25), (.3, -.4, 4.9), (.85, -.4, 4.25)], .05, 5, 1, True, 1)
    H = Hull(7.2, 4, 9.6, 2.6, prow=.8, lift=.6, eave=1.0, over=.7, lifte=.2); H.roof(k, 'tileb', 4, 4, tail=False); k.beam('timber', (-3, 0, 9.8), (3, 0, 9.8), .4, .5, .04); k.col += [['c', 0, 0, 3.0, 0, 3]]; [B(k, s * 2.7, 0, 6.5, .5, .5, 7) for s in (-1, 1)]; return k
def shrine():
    """small wayside shrine on a stone step, no emblem"""
    k = new('shrine'); slab(k, 'stone', 7, 6.4, -1.2, .8, batter=.3); slab(k, 'stone', 5, 4.4, .6, 1.8, (0, .4), .15); [k.beam('timber', (sx * 1.8, .4 + sy * 1.5, 1.7), (sx * 1.8, .4 + sy * 1.5, 7), .42, .42, .05) for sx in (-1, 1) for sy in (-1, 1)]; k.box('board', (0, 1.95, 4.3), (3.6, .24, 5.2), None, 0, .9, (0, 0, 1)); [k.box('board', (s * 1.8, .4, 4.3), (.24, 3, 5.2), None, 0, .85, (0, 0, 1)) for s in (-1, 1)]; k.box('trim', (0, .7, 3.0), (3.4, 2, .3), None, .04); [k.beam('timber', (-2.1, .4 + s * 1.5, 6.9), (2.1, .4 + s * 1.5, 6.9), .4, .5, .04) for s in (-1, 1)]; H = Hull(5.2, 4.0, 7.1, 2.8, prow=1.0, lift=.8, eave=1.3, over=.8, lifte=.3, c=(0, .4)); H.roof(k, 'tile', 4, 4, tail=False); [H.gable(k, s * 2.0, s, 'board', n=4) for s in (-1, 1)]
    k.ring('stone', [(0, 3.1), (.55, 3.1), (.5, 4.0), (.62, 4.3), (.36, 4.9), (0, 5.2)], 10, (0, 1.0), 1); [k.ring('bronze', [(0, 3.12), (.2, 3.12), (.28, 3.5), (0, 3.5)], 8, (s * 1.0, .4), 1) for s in (-1, 1)]; [k.ring('paper', [(0, 3.48), (.12, 3.48), (.1, 4.0), (0, 4.1)], 6, (s * 1.0, .4), 1) for s in (-1, 1)]; rope(k, (-1.8, -1.12, 6.5), (1.8, -1.12, 6.5), .35, .16, 10); [k.box('sail', (x, -1.14, 5.72), (.42, .06, .9), None, 0) for x in (-.9, 0, .9)]; B(k, 0, 0, .3, 7, 6.4, 1.6); B(k, 0, .4, 4.5, 4.4, 3.8, 6); k.at['light'] = [[0, -.6, 4.6]]; return k
def bench_(): k = new('bench_'); k.box('trim', (0, 0, 1.75), (7, 1.9, .4), None, .08, .95); [k.box('stone', (s * 2.6, 0, .7), (1.0, 1.7, 1.8), None, .12) for s in (-1, 1)]; B(k, 0, 0, 1, 7, 1.9, 1.95); return k
def cart():
    k = new('cart'); k.box('trim', (0, 0, 2.6), (7.4, 4.0, .3), None, .04, .9, (1, 0, 0)); [k.box('board', (0, s * 1.95, 3.4), (7.4, .22, 1.4), None, .03, 1) for s in (-1, 1)]; k.box('board', (-3.6, 0, 3.4), (.22, 3.8, 1.4), None, .03); [k.beam('timber', (-3.6, s * 1.5, 2.35), (8.2, s * 1.2, 2.9), .34, .4, .04) for s in (-1, 1)]; k.beam('timber', (7.9, -1.5, 2.9), (7.9, 1.5, 2.9), .3, .3, .03); k.beam('timber', (0, -2.8, 2.14), (0, 2.8, 2.14), .4, .74, .04); k.beam('timber', (4.6, 0, -.1), (4.6, 0, 2.6), .36, .36, .04)
    for s in (-1, 1):
        w = [V((2.0 * math.cos(2 * pi * i / 16), s * 2.55, 2.0 + 1.85 * math.sin(2 * pi * i / 16))) for i in range(17)]; [k.beam('timber', a, b, .34, .42, 0) for a, b in zip(w, w[1:])]; [k.beam('timber', (0, s * 2.55, 2), w[i], .2, .22, 0) for i in range(0, 16, 2)]; k.disc('timber', (0, s * 2.55, 2), (0, 1, 0), .5, .6, 10)
    barrel(k, -2.0, -.5, 2.7, .8); crate(k, .6, .4, 2.75, 2.0, 8); lump(k, 'rope', (2.6, -.3, 2.75), 1.0, .8, 9, 2, .1); B(k, 0, 0, 2.2, 7.6, 5.4, 4); return k
def planter():
    """stone tub for a small tree; the tree is a separate model"""
    k = new('planter'); k.ring('stone', [(3.8, -.6), (3.7, .4), (3.4, .7), (3.3, 2.2), (3.7, 2.5), (3.7, 3.0), (3.0, 3.0), (2.95, 2.4)], 10, (0, 0), 2, [.6, .9, .9, 1, 1, 1, .9, .6]); k.ring('moss', [(3.0, 2.5), (1.4, 2.85), (0, 2.95)], 12, (0, 0), 1, [.7, .9, .95]); k.col.append(['c', 0, 0, 3.6, -.3, 2.9]); return k
def sign_(): k = new('sign_'); k.beam('timber', (0, 0, -.6), (0, 0, 8), .6, .6, .07); k.box('stone', (0, 0, .15), (1.8, 1.8, .9), None, .16); [k.box('trim', (s * 1.5, 0 - .36, z), (4, .24, 1.2), (0, 0, 0), .05, .95) for s, z in ((1, 7), (-1, 5.5))]; k.box('tileb', (0, 0, 8.1), (1.3, 1.3, .4), None, .08); B(k, 0, 0, 4, .7, .7, 8); return k
def hut():
    """fisher's hut on short piles; closed"""
    k = new('hut'); w, d = 13, 11; k.box('trim', (0, -1.2, 1.5), (w + 2, d + 4.4, .5), None, .06, .85, (1, 0, 0)); [k.tube('timber', [(sx * (w / 2 + .3), y, -6), (sx * (w / 2 + .3), y, 1.6)], .45, 8, 1, True, 2) for sx in (-1, 1) for y in (-7, -1.4, 4.0)]; storey(k, w, d, 1.7, 9, 'board', {0: [(-2.6, 4.4, 0, 7.6, 'o'), (3.4, 2.6, 3, 3.2, 'l')], 1: [(0, 2.6, 3, 3.2, 'p')], 3: [(0, 2.6, 3, 3.2, 'p')]}, base=1); f = Fr((-2.6, -d / 2, 1.72), (0, -1, 0)); k.box('board', f(0, -.42, 3.8), (4.4, .24, 7.6), f.R, 0, 1.2, (0, 0, 1)); [k.box('timber', f(0, -.27, 7.6 * q), (4.3, .14, .5), f.R, 0) for q in (.16, .5, .88)]; [k.box('timber', f(s * 2.5, .06, 3.8), (.62, .95, 7.6), f.R, .06) for s in (-1, 1)]; k.box('timber', f(0, .1, 7.9), (6.4, 1, .66), f.R, .07); H = Hull(w, d, 10.7, 7, prow=1.6, lift=1.3, eave=2.2); H.roof(k, 'tileb', 5); [H.gable(k, s * w / 2, s, 'board') for s in (-1, 1)]; cowl(k, 3.4, 2.4, 14.6, 4, .75, 60); mossy(k, H, 5, sd=51); attic(k, H); B(k, 0, 0, 6, w - .3, d - .3, 9.4); B(k, 0, -1.2, .8, w + 2, d + 4.4, 1.9); k.box('stone', (-2.6, -9.6, .45), (5, 1.8, 1.2), None, .12); B(k, -2.6, -9.6, .45, 5, 1.8, 1.2); lamp(k, .6, -d / 2 - .9, 9.4, .9, True); k.beam('timber', (.6, -d / 2 + .1, 9.5), (.6, -d / 2 - 1.3, 9.5), .3, .36, .03); k.at['light'] = [[.6, -d / 2 - .9, 7.6]]; return k
def landing():
    """ferry shelter: open roof with a bench and a bell"""
    k = new('landing'); w, d = 18, 11; [k.beam('timber', (sx * (w / 2 - .6), sy * (d / 2 - .6), -.1), (sx * (w / 2 - .6), sy * (d / 2 - .6), 11), .8, .8, .09) for sx in (-1, 1) for sy in (-1, 1)]; k.wall('board', (w / 2 - .6, d / 2 - .4), 180, w - 1.2, 0, 7.4, [], .4, True, 1, 0); fq(k, 'board', [(-w / 2 + .6, d / 2 - .4, 7.4), (w / 2 - .6, d / 2 - .4, 7.4), (w / 2 - .6, d / 2 - .8, 7.4), (-w / 2 + .6, d / 2 - .8, 7.4)], UPZ, .9); k.beam('timber', (-w / 2 + .4, d / 2 - .6, 7.6), (w / 2 - .4, d / 2 - .6, 7.6), .7, .5, .05); [k.beam('timber', (-w / 2, sy * (d / 2 - .6), 10.9), (w / 2, sy * (d / 2 - .6), 10.9), .7, .8, .06) for sy in (-1, 1)]; [k.beam('timber', (sx * (w / 2 - .6), -d / 2, 10.7), (sx * (w / 2 - .6), d / 2, 10.7), .6, .8, .05) for sx in (-1, 1)]; H = Hull(w, d, 11.1, 6, prow=2.0, lift=1.6, eave=2.4); H.roof(k, 'tile', 6); [H.gable(k, s * (w / 2 - .5), s, 'board', n=8) for s in (-1, 1)]; [k.quad('board', [(s * (w / 2 - .7), -d / 2, 11.1), (s * (w / 2 - .7), 0, 11.1), (s * (w / 2 - .7), 0, 16.0)][::s] + [], .6) if False else None for s in (-1, 1)]; bench(k, 0, d / 2 - 1.9, 0, 12); [B(k, sx * (w / 2 - .6), sy * (d / 2 - .6), 5.5, .8, .8, 11) for sx in (-1, 1) for sy in (-1, 1)]; B(k, 0, d / 2 - .6, 3.8, w - 1.2, .5, 7.6); [k.col.append(['b', 0, s * 3.6, 13.6, w + 4, 9, .6, 0, 0, s * -40]) for s in (-1, 1)]; lamp(k, 0, -d / 2 + .6, 10.5, 1.2, True); k.at['light'] = [[0, -d / 2 + .6, 8]]; k.ground = 1; return k
def ltower():
    """harbour light: tapered stone tower with a glowing lamp room"""
    k = new('ltower'); k.ring('stone', [(9.4, -8), (8.6, 0), (7.6, 1.6), (6.9, 2.0), (5.2, 34), (6.8, 35.6), (6.8, 36.6), (0, 36.6)], 28, (0, 0), 3, [.6, .85, 1, .95, 1, .9, 1, .95]); Rz = lambda z: 6.9 - 1.7 * (z - 2) / 32
    for a, z in ((270, 12), (30, 18), (150, 24), (270, 28)): f = rfr(Rz(z + 1.5), a, z); k.box('timber', f(0, .05, 1.5), (2.0, .8, 3.8), f.R, .06); k.box('paper' if a == 270 else 'pane', f(0, .4, 1.5), (1.2, .2, 2.8), f.R, 0)
    f = rfr(Rz(5), 270, 2.0); k.box('board', f(0, .3, 3.9), (4, .6, 7.8), f.R, .04, 1.2, (0, 0, 1)); [k.box('timber', f(s * 2.3, .4, 3.9), (.7, 1.4, 7.8), f.R, .06) for s in (-1, 1)]; k.box('timber', f(0, .4, 8.1), (6.4, 1.5, .8), f.R, .07); k.box('stone', (0, -8.2, .3), (7, 3.4, 2.6), None, .15); k.box('stone', (0, -10.4, -.2), (7.6, 2.2, 2.2), None, .15); n = 8
    for i in range(n):
        f, g = rfr(6.2, 45 * i, 36.5), rfr(6.2, 45 * (i + 1), 36.5); k.beam('iron', f(0, 0, 0), f(0, 0, 3.2), .26, .26, 0); [k.beam('iron', f(0, 0, h), g(0, 0, h), .2, .2, 0) for h in (1.6, 3.1)]; p = rfr(4.0, 45 * i, 36.5); k.beam('timber', p(0, 0, 0), p(0, 0, 7.6), .6, .6, .06)
    k.ring('paper', [(3.7, 37.2), (3.7, 43.6)], 16, (0, 0), 1); k.ring('stone', [(4.4, 36.4), (4.4, 37.5), (3.5, 37.5)], 24, (0, 0), 1); k.ring('timber', [(3.4, 43.4), (4.6, 43.4), (4.6, 44.4), (3.4, 44.4)], 24, (0, 0), 3); ribroof(k, [(7.0, 43.9), (5.6, 44.8), (3, 47.4), (.5, 51)], 24, ribs=8, tails=8); finial(k, 0, 0, 50.6, 1.0); k.col = [['c', 0, 0, 8.4, -8, 1.6], ['c', 0, 0, 6.6, 1.6, 14], ['c', 0, 0, 6.0, 14, 36.5], ['c', 0, 0, 4.2, 36.5, 48], ['b', 0, -9.2, .2, 7.4, 5, 2.4, 0]]; k.at['light'] = [[0, 0, 40.5]]; return k

INFRA = dict(octbase=octbase, causeway=causeway, ramp=ramp, kerb=kerb, qsteps=qsteps, ladder=ladder, br_stone=br_stone, br_wood=br_wood, br_roof=br_roof, gate=gate, pier=pier, rowboat=rowboat, fishboat=fishboat, ltower=ltower, hut=hut, landing=landing)
PROPS = dict(lpost=lpost, lstone=lstone, laundry=laundry, netrack=netrack, fishrack=fishrack, crates=crates, barrels=barrels, baskets=baskets, coil=coil, bollard=bollard, well=well, shrine=shrine, bench_=bench_, cart=cart, planter=planter, sign_=sign_)
if __name__ == '__main__': run({**INFRA, **PROPS})
