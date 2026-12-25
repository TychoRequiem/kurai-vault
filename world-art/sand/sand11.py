"""Sand kit, eleventh file (2026-12-24, polish): street that ends against the round square and wears away at the gate end, closed sundial ring, earth step round the shops, spice heaps, rock pass that fades to dark without bands.
gentle_blender.ps1 sand11.py <log> export s11a street_a,street_c,daisring,skirt,heap,passdark"""
import sys, os, inspect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sand, sand9, sand10
from sand10 import *
detail = sand10.detail; T_S = TILE['strata']

def slabz(k, P, zf, col=1.0, gap=.10, cham=.10, deep=.7, mat='strata'):
    """one flat stone whose top follows zf(x, y): tilted or sunk"""
    c = sum((V((x, y, 0)) for x, y in P), V((0, 0, 0))) / len(P); T = TILE[mat] * .6; n = len(P); ou, ov = U(0, 1), U(0, 1)
    def ins(q, d): v = V((q[0], q[1], 0)) - c; return c + v * max(.2, 1 - d / max(.5, v.length))
    a = [ins(q, gap) for q in P]; b = [ins(q, gap + cham) for q in P]
    top = [V((q.x, q.y, zf(q.x, q.y))) for q in b]; mid = [V((q.x, q.y, zf(q.x, q.y) - cham * .8)) for q in a]; low = [V((q.x, q.y, -deep)) for q in a]
    ar = sum(b[i].x * b[(i + 1) % n].y - b[(i + 1) % n].x * b[i].y for i in range(n)); o = top if ar > 0 else top[::-1]
    k.poly(mat, o, [(v.x / T + ou, v.y / T + ov) for v in o], col)
    for i in range(n):
        j = (i + 1) % n; m = (mid[i] + mid[j]) / 2 - V((c.x, c.y, 0)); m.z = 0
        fq(k, mat, [mid[i], mid[j], top[j], top[i]], m.normalized() + UPZ, col * .9); fq(k, mat, [low[i], low[j], mid[j], mid[i]], m, col * .6)

SHOPS = ((2728, -1), (2818, -1), (2903, -1), (2818, 1), (2885, 1)); DX, DR = 2684, 20.0; WEAR = 2937.0
def street(n):
    """same rows, stones and aprons as before; west end follows the round square, east end breaks up into the sand"""
    x0, x1 = [(2694, 2786), (2786, 2876), (2876, 2971)][n]; k = Kit('street_' + 'abc'[n]); W = lambda x, z: (-(x - SX), z - 24000)
    def wear(x): return min(1, max(0, (x - WEAR) / 30))
    def eage(x, s):      # how worn the long side is here: 0 at the round square and at the shop aprons
        q = min(1, max(0, (x - 2699) / 9))
        for ax, sd in SHOPS:
            if sd == s: q *= min(1, max(0, (abs(x - ax) - 7.2) / 5))
        return q * (1 - .6 * wear(x))
    def sink(x, z):      # sand lies over the outer stones; the border wanders in and out along the street
        s = -1 if z < 24000 else 1; b = 6.5 + 1.5 * math.sin(x * .173 + s * 1.7) + 1.1 * math.sin(x * .41 + s * 4.1) + .5 * math.sin(x * .97 + s); return eage(x, s) * .125 * max(0, abs(z - 24000) - max(3.6, b))
    def sl(P, h, c=1.0, gap=.10, r=None, side=False):
        cx = sum(p[0] for p in P) / len(P); cz = sum(p[1] for p in P) / len(P); t = wear(cx)
        if side and t <= 0:
            r = random.Random(int(cx * 53 + cz * 29)); q = eage(cx, 1 if cz > 24000 else -1); a = math.radians(r.uniform(-7, 7) * q); ca, sa = math.cos(a), math.sin(a)
            Q = [(cx + (p[0] - cx) * ca - (p[1] - cz) * sa, cz + (p[0] - cx) * sa + (p[1] - cz) * ca) for p in P]; gx, gz = r.uniform(-.03, .03) * q, r.uniform(-.03, .03) * q; h -= .07 * q * r.random()
            if r.random() < .35 * q: i = max(range(len(Q)), key=lambda i: abs(Q[i][1] - 24000)); p, u, o = Q[i], Q[i - 1], Q[(i + 1) % len(Q)]; f = r.uniform(.22, .45); m = lambda u, v: (u[0] + (v[0] - u[0]) * f, u[1] + (v[1] - u[1]) * f); Q = Q[:i] + [m(p, u), m(p, o)] + Q[i + 1:]
            return slabz(k, [W(*w) for w in Q], lambda x, y: h + (SX - x - cx) * gx + (y + 24000 - cz) * gz - sink(SX - x, y + 24000), c, gap)
        if t <= 0: return detail.slab(k, [W(*q) for q in P], h, 'strata', c, gap, .10, .7)
        r = r or random.Random(int(cx * 31 + cz * 17)); side = abs(cz - 24000) / 7.5; lost = t ** 1.25 * .80 + .22 * t * side
        if r.random() < lost: return
        a = math.radians(r.uniform(-11, 11) * t); s = 1 - .16 * t * r.random(); dx, dz = r.uniform(-.55, .55) * t, r.uniform(-.55, .55) * t; ca, sa = math.cos(a), math.sin(a)
        Q = [(cx + dx + s * ((p[0] - cx) * ca - (p[1] - cz) * sa), cz + dz + s * ((p[0] - cx) * sa + (p[1] - cz) * ca)) for p in P]
        if t > .3 and r.random() < .45: i = r.randrange(len(Q)); p, q, o = Q[i], Q[i - 1], Q[(i + 1) % len(Q)]; f = r.uniform(.25, .5); m = lambda u, v: (u[0] + (v[0] - u[0]) * f, u[1] + (v[1] - u[1]) * f); Q = Q[:i] + [m(p, q), m(p, o)] + Q[i + 1:]      # broken corner
        gx, gz = r.uniform(-.045, .045) * t, r.uniform(-.045, .045) * t; h = h - .21 * t - .05 * t * r.random(); bx, bz = W(cx, cz)
        slabz(k, [W(*q) for q in Q], lambda x, y: h + (x - bx) * gx + (y - bz) * gz - (sink(SX - x, y + 24000) if side else 0), c * (1 - .05 * t), gap)
    def edge(i): r = random.Random(i * 7 + 3); return (r.uniform(-.5, .5), r.uniform(-.35, .35))
    arc = lambda z: DX + math.sqrt(DR * DR - z * z)
    a, b = round((x0 - 2694) / 4.5), round((x1 - 2694) / 4.5)
    for i in range(max(2, a), b):
        r = random.Random(100 + i); X0, X1 = 2694 + 4.5 * i, 2694 + 4.5 * (i + 1); e0, e1 = edge(i), edge(i + 1); Lx = lambda e, X, z: X + e[0] + e[1] * z / 7; z = -7.2; cuts = [z]
        while z < 7.2: w = r.uniform(3.0, 5.6); z = 7.2 if 7.2 - z - w < 2.4 else z + w; cuts.append(z)
        r2 = random.Random(900 + i); xm = (X0 + X1) / 2; ew = {s: eage(xm, s) for s in (-1, 1)}; out = {s: ew[s] * r2.uniform(-1.3, 1.7) for s in (-1, 1)}; gone = {s: r2.random() < .10 * ew[s] for s in (-1, 1)}
        cuts[0] -= out[-1]; cuts[-1] += out[1]
        for za, zb in zip(cuts, cuts[1:]):
            sd_ = za == cuts[0] or zb == cuts[-1] or ew[-1 if za + zb < 0 else 1] > 0 and abs(za + zb) / 2 > 2.4
            h = r.uniform(.26, .36); c = r.uniform(.80, 1.02); split_ = r.random() < .22
            if gone[-1] and za == cuts[0] or gone[1] and zb == cuts[-1]: continue
            if i == 2:      # first row: its back edge follows the round square
                P = [(Lx(e1, X1, za), 24000 + za), (Lx(e1, X1, zb), 24000 + zb)] + [(arc(zb + (za - zb) * j / 3), 24000 + zb + (za - zb) * j / 3) for j in range(4)]; sl(P, h, c=c); continue
            P = [(Lx(e0, X0, za), 24000 + za), (Lx(e1, X1, za), 24000 + za), (Lx(e1, X1, zb), 24000 + zb), (Lx(e0, X0, zb), 24000 + zb)]
            if split_: t = r.uniform(.35, .65); m0 = tuple(p + (q - p) * t for p, q in zip(P[0], P[1])); m1 = tuple(p + (q - p) * (t + r.uniform(-.15, .15)) for p, q in zip(P[3], P[2])); sl([P[0], m0, m1, P[3]], h, c=c, side=sd_); sl([m0, P[1], P[2], m1], h - .05, c=c * .95, side=sd_)
            else: sl(P, h, c=c, side=sd_)
        for s in (-1, 1):
            zc = 24000 + s * 7.75
            if any(abs((X0 + X1) / 2 - ax) < 7.4 and s == sd for ax, sd in SHOPS): continue
            m = (X0 + X1) / 2; q = ew[s]
            for p, u in ((X0, m), (m, X1)):
                hh = .44 + r.uniform(-.04, .05); cc = r.uniform(.78, .95)
                if r2.random() < .72 * q: continue      # most kerb stones are gone, the rest leans and sinks
                o = max(0, out[s]) * s + s * q * r2.uniform(-.1, .5); sl([(p, zc + o - .5), (u, zc + o - .5), (u, zc + o + .5), (p, zc + o + .5)], hh - .10 * q * r2.random(), c=cc, gap=.06, side=q > 0)
    for ax, sd in SHOPS:
        if not x0 <= ax < x1: continue
        r = random.Random(ax + sd); zs = [7.3, 10.6, 14.1, 17.4, 20.6]
        for j in range(4):
            x = ax - 7; hi = ax + 7
            while x < hi - .1: w = r.uniform(2.8, 4.8); nx = hi if hi - x - w < 2.2 else x + w; sl([(x, 24000 + sd * zs[j]), (nx, 24000 + sd * zs[j]), (nx + r.uniform(-.2, .2) * (nx < hi), 24000 + sd * zs[j + 1]), (x, 24000 + sd * zs[j + 1])], r.uniform(.22, .32), c=r.uniform(.80, 1.02)); x = nx
    k.cyl = []; k.bx = []; return k

def daisring():
    """slab rings of the sundial square; the outer ring is closed on the street side"""
    random.seed(5); k = Kit('daisring')
    for r0, r1, n in ((7.2, 11.2, 18), (11.4, 15.6, 24), (15.8, 19.6, 30)):
        for i in range(n):
            if r0 > 15 and U(0, 1) < .20 and -math.cos(2 * pi * (i + .5) / n) < .62: continue      # street = studio +x = blender -x
            a, b = 2 * pi * i / n + U(-.01, .01), 2 * pi * (i + 1) / n; m = (a + b) / 2; q = lambda r, t: (r * math.cos(t), r * math.sin(t))
            slab(k, [q(r0, a), q(r1, a), (r1 * math.cos(m) * 1.01, r1 * math.sin(m) * 1.01), q(r1, b), q(r0, b)], U(.18, .3), 'strata', U(.8, 1.02))
    for i in range(12): a = 2 * pi * i / 12; big = i % 3 == 0; k.box('strata', V((math.cos(a) * 9.2, math.sin(a) * 9.2, .7 if big else .4)), (1.5 if big else 1.1, .9, 1.9 if big else 1.2), Matrix.Rotation(a, 3, 'Z'), .16, .95)
    k.cyl = []; k.bx = []; return k

def skirt():
    """worn earth step round a shop floor (radius 16.4), runs out into the sand"""
    k = Kit('skirt'); PR = [(15.9, .15), (16.35, .235), (16.9, .225), (17.35, .13), (17.75, -.06), (18.1, -.5)]; N = 56; T = TILE['adobe']
    def P(i, j): a = 2 * pi * (i % N) / N; r, z = PR[j]; w = 0 if j < 2 else (j - 1) / 4; return V(((r + w * (.55 * n3(math.cos(a) * 3, math.sin(a) * 3, 2) + .28 * n3(math.cos(a) * 9, math.sin(a) * 9, 7))) * math.cos(a), (r + w * (.55 * n3(math.cos(a) * 3, math.sin(a) * 3, 2) + .28 * n3(math.cos(a) * 9, math.sin(a) * 9, 7))) * math.sin(a), z + (.03 * n3(math.cos(a) * 7, math.sin(a) * 7, 4) if 1 < j < 5 else 0)))
    G = [[P(i, j) for j in range(len(PR))] for i in range(N + 1)]; cc = [.92, .96, 1, .98, .9, .75]
    sand9.grid(k, 'adobe', G, lambda i, j: cc[j], lambda i, j: (G[i][j].x / T, G[i][j].y / T), True); k.cyl = []; k.bx = []; return k

def heap():
    """loose heap of ground spice, radius 1, height 1"""
    k = Kit('heap'); PR = [(1.0, 0), (.93, .13), (.76, .36), (.55, .61), (.33, .83), (.15, .955), (0, 1.0)]; N = 22
    def P(i, j): a = 2 * pi * (i % N) / N; r, z = PR[j]; w = 1 + .07 * n3(math.cos(a) * 1.6, math.sin(a) * 1.6, z * 2) * (0 < j < 6) + .025 * math.sin(a * 5 + j) * (0 < j < 5); return V((r * w * math.cos(a) + .06 * z, r * w * math.sin(a) - .04 * z, z + .03 * n3(math.cos(a) * 3, math.sin(a) * 3, z * 5) * (0 < j < 6)))
    G = [[P(i, j) for j in range(len(PR))] for i in range(N + 1)]; cc = [.62, .85, .95, 1, 1, 1.03, 1.05]
    sand9.grid(k, 'ochre', G, lambda i, j: cc[j], lambda i, j: (G[i][j].x * .3, G[i][j].y * .3), False); k.cyl = []; k.bx = []; return k

HX = [3346, 3350, 3354, 3358, 3362, 3366, 3370]
HZ = """300.41 300.23 300.12 300.12 300.12 300.22 300.38
300.45 300.24 300.12 300.12 300.12 300.23 300.44
300.52 300.26 300.12 300.12 300.12 300.26 300.50
300.60 300.29 300.12 300.12 300.12 300.25 300.50
300.65 300.30 300.12 300.12 300.12 300.25 300.51
300.63 300.29 300.12 300.12 300.12 300.26 300.61
300.58 300.28 300.12 300.12 300.12 300.38 300.95
300.89 300.34 300.12 300.12 300.12 300.53 301.47
301.48 300.65 300.12 300.12 300.12 300.68 303.53"""
def passdark():
    """thin dark lining of the rock pass: walls and sand, v runs into the dark (gradient texture with alpha)"""
    s = inspect.getsource(sand9.rockpass); assert '    ln = [0]\n' in s; s = s.replace('    ln = [0]\n', '    k.G = G; ln = [0]\n', 1); d = dict(sand9.__dict__); exec(s, d); g = d['rockpass']().G; k = Kit('passdark')
    vv = lambda y: .01 + .98 * min(1, max(0, (y - 3) / 27))
    G = [[p + (V((0, p.y, 6)) - p).normalized() * .3 for p in reversed(row[:6])] for row in g]; sand9.grid(k, 'strata', G, lambda i, j: 1, lambda i, j: (.5, vv(G[i][j].y)), False)
    for q in k.m['strata']:
        c = sum(q[0], V((0, 0, 0))) / len(q[0])
        if (q[0][1] - q[0][0]).cross(q[0][2] - q[0][0]).dot(V((0, c.y, 6)) - c) < 0: q[0].reverse(); q[1].reverse(); q[2].reverse()
    n = len(k.m['strata']); H = [[float(q) for q in l.split()] for l in HZ.split('\n')]; F = [[V((-(x - 3358), 3 + 3 * j, H[j][i] - 300.1 + .15 + .9 * min(1, max(0, (3 * j - 5) / 9)))) for j in range(9)] for i, x in enumerate(HX)]
    sand9.grid(k, 'strata', F, lambda i, j: 1, lambda i, j: (.5, vv(F[i][j].y)), False)
    for q in k.m['strata'][n:]:
        if (q[0][1] - q[0][0]).cross(q[0][2] - q[0][0]).z < 0: q[0].reverse(); q[1].reverse(); q[2].reverse()
    k.cyl = []; k.bx = []; return k
def storewood():
    """back frame of the water jars: two posts, one beam, braces; the sail rafters rest on it"""
    k = Kit('storewood'); [k.beam('timber', (x, 1.6, -.5), (x, 1.6, 8.1), .4, .4, .05) for x in (-6.6, 6.6)]; k.beam('timber', (-7.4, 1.6, 8.05), (7.4, 1.6, 8.05), .36, .36, .05)
    [k.beam('timber', (s * 6.6, 1.6, 6.3), (s * 5.0, 1.6, 7.95), .24, .24, .04) for s in (-1, 1)]; k.cyl = []; k.bx = []; return k
def winframe():
    """window cross with a slim frame, 1.8 x 3, centre 0, in the plane x-z"""
    k = Kit('winframe'); [k.beam('timber', (s * .80, 0, -1.5), (s * .80, 0, 1.5), .2, .2, .04) for s in (-1, 1)]; [k.beam('timber', (-.9, 0, z), (.9, 0, z), .2, .2, .04) for z in (-1.42, 1.42)]
    k.beam('timber', (0, .01, -1.4), (0, .01, 1.4), .15, .15, .03); k.beam('timber', (-.75, -.01, .1), (.75, -.01, .1), .14, .14, .03); k.cyl = []; k.bx = []; return k
def lamphook():
    """iron strap round the lamp beam with a bent hook that holds the lantern"""
    k = Kit('lamphook'); x, z = 2.6, 10.8; h = .20
    for c, d in (((x, 0, z + h), (.26, .47, .07)), ((x, 0, z - h), (.26, .47, .07)), ((x, h, z), (.26, .07, .40)), ((x, -h, z), (.26, .07, .40))): k.box('iron', c, d, None, .015)
    k.tube('iron', [V((x, -.22, z - .02)), V((x, -.30, z - .06)), V((x, -.33, z - .18)), V((x, -.30, z - .36)), V((x, -.30, 9.78))], .055, 7, .9, True, 1); k.cyl = []; k.bx = []; return k
def roofstair(h, m, L=None):
    """clay stair along a house wall (wall at y = 0) up to a roof edge at height h; landing at x = 0, going down towards x = m * u"""
    random.seed(int(h * 10)); k = Kit('roofstair'); n = round(h / .8); L = L or 1.45 * h; W = 5.0; B = 2.4
    for j in range(n): z = h * (n - j) / (n + 1); k.box('adobe', V((m * (B + L * (j + .5) / n), (W - .8) / 2, z / 2 - .5)), (L / n + .03, W + .8, z + 1), None, 0, U(.86, 1))
    k.box('adobe', V((0, (W - 2.4) / 2, h / 2 - .5)), (2 * B, W + 2.4, h + 1), None, .12, .96)
    P = [V((-m * (B + .1), W + .1, h + .55)), V((m * B, W + .1, h + .55)), V((m * (B + L + .5), W + .1, .55))]
    k.beam('adobe', P[0], P[1], .9, 1.7, .22); k.beam('adobe', P[1], P[2], .9, 1.7, .22); k.beam('adobe', V((-m * (B + .1), .1, h + .55)), P[0], .9, 1.7, .22)
    k.cyl = []; k.bx = []; return k
STAIRS = dict(rs_clay=(21.1, -1), rs_twin=(22.9, 1), rs_court=(7.8, -1), rs_fort=(14.8, 1), rs_terr=(18.5, -1), rs_yard=(13.4, 1), rs_wind=(14.8, -1))
S11 = dict(street_b=lambda: street(1), **{n: (lambda a=a: roofstair(*a)) for n, a in STAIRS.items()}, street_a=lambda: street(0), street_c=lambda: street(2), daisring=daisring, skirt=skirt, heap=heap, passdark=passdark, storewood=storewood, winframe=winframe, lamphook=lamphook)
sand.SAND.clear(); sand.SAND.update({n: named(n, f) for n, f in S11.items()}); sand10.NOSEAT.update(S11)
if __name__ == '__main__': sand.run()
