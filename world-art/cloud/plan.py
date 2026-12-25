"""Cloud Village plan. x east, z south, y up from the LAKE surface; origin = world (11550, 360, 24000).
rot 0 looks north (-z), 90 west, 180 south, 270 east (CFrame.Angles(0, rad(r), 0)).
Walking comes first: every level hangs on MESAS (flat tops), WAYS (stairs, spirals, bridges) and STREETS. Writes plan.json + chk/_plan.jpg."""
import json, math, os, random
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); R = random.Random(11); L0 = 5.0; CLOUD = -44.0
pi = math.pi
def segd(p, a, b):
    dx, dz = b[0] - a[0], b[1] - a[1]; L = dx * dx + dz * dz or 1e-9; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dz) / L)); return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dz), t
def inside(p, P):
    c = False
    for i in range(len(P)):
        a, b = P[i - 1], P[i]
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]: c = not c
    return c
def sd(p, P): q = min(segd(p, P[i - 1], P[i])[0] for i in range(len(P))); return q if inside(p, P) else -q
def smooth(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def spline(P, step=5.0, closed=False):
    n = len(P); o = []
    for i in range(n if closed else n - 1):
        g = (lambda k: P[k % n]) if closed else (lambda k: P[max(0, min(n - 1, k))]); a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); m = max(1, int(math.dist(b[:2], c[:2]) / step))
        for j in range(m): t = j / m; o.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in range(len(b))))
    return o if closed else o + [tuple(P[-1])]
def dline(P, x, z): return min(segd((x, z), a, b)[0] for a, b in zip(P, P[1:]))
_g = np.random.default_rng(5).random((64, 64))
def noise1(x, z, f):
    u, v = x * f + 11.3, z * f + 7.7; i, j = math.floor(u), math.floor(v); a, b = u - i, v - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); g = lambda p, q: _g[p % 64, q % 64]; return (g(i, j) * (1 - a) + g(i + 1, j) * a) * (1 - b) + (g(i, j + 1) * (1 - a) + g(i + 1, j + 1) * a) * b
def noise(x, z, f): return float(noise1(x * .80 - z * .60, x * .60 + z * .80, f) * .62 + noise1(x * .34 + z * .94 + 91, z * .34 - x * .94 + 37, f * 1.9) * .38)

# ---------------------------------------------------------------- levels: convex flat tops
def sup(cx, cz, rx, rz, p=2.6, n=30, sd_=0, amp=.035, rot=0):
    r = random.Random(sd_ + 77); P = []
    for i in range(n):
        a = 2 * pi * (i + r.uniform(-.2, .2)) / n; c, s = math.cos(a), math.sin(a); q = (abs(c) ** p + abs(s) ** p) ** (-1 / p) * (1 - amp * r.random()); x, z = c * q * rx, s * q * rz; t = math.radians(rot); P.append((cx + x * math.cos(t) - z * math.sin(t), cz + x * math.sin(t) + z * math.cos(t)))
    from scipy.spatial import ConvexHull
    h = ConvexHull(np.array(P)); return [P[i] for i in h.vertices]
# name: polygon, top, foot, rim width, kind
T0 = (15, -285); GAL = 96.0
MESA = dict(
    east=dict(P=sup(290, 0, 92, 152, 3.4, 40, 1), y=36, rim=5), lord=dict(P=sup(15, -285, 110, 66, 3.0, 36, 2), y=44, rim=5), lordb=dict(P=sup(82, -352, 64, 60, 2.6, 26, 3), y=44, rim=5),
    west=dict(P=sup(-320, -95, 64, 80, 3.2, 32, 4), y=28, rim=5), isle=dict(P=sup(-60, 30, 23, 23, 2.2, 18, 5), y=36, rim=3.5),
    crane=dict(P=sup(305, -90, 28.4, 28.4, 2.0, 24, 6, .02), y=84, rim=3.5, core=28.4, foot=36), pine=dict(P=sup(140, -215, 21, 21, 2.2, 18, 7), y=90, rim=3.5), moon=dict(P=sup(-165, -280, 25.4, 25.4, 2.0, 22, 8, .02), y=86, rim=3.5, core=25.4))
PEAK = dict(c=(82, -352), r=30.0, top=236)                      # the highest pillar, the leader's tower leans on it
LAKE = [(-92, -62), (-20, -72), (40, -60), (72, -18), (80, 40), (62, 98), (14, 128), (-52, 134), (-118, 118), (-158, 82), (-176, 44), (-172, 2), (-146, -36)]; LAKE = spline(LAKE, 9, True)
RIVER = spline([(-160, 40), (-212, 36), (-270, 44), (-330, 54), (-402, 62), (-440, 66)], 8); BROOK = spline([(-108, -258), (-108, -225), (-97, -165), (-92, -106), (-82, -50)], 8); POOLS = [(-110, -262, 15), (292, -300, 24)]
def water(x, z):
    """> 0 inside water, studs to the waterline"""
    e = sd((x, z), LAKE); e = max(e, 11.0 - dline(RIVER, x, z), 5.5 - dline(BROOK, x, z)); return max([e] + [r - math.hypot(x - a, z - b) for a, b, r in POOLS])
RB = [(0, 372), (20, 388), (45, 378), (70, 352), (90, 344), (110, 356), (135, 392), (158, 404), (180, 402), (200, 402), (218, 404), (240, 420), (262, 424), (285, 424), (305, 432), (322, 428), (342, 388), (360, 372)]
def rb(a):
    a %= 360
    for (p, u), (q, v) in zip(RB, RB[1:]):
        if a <= q: return u + (v - u) * smooth((a - p) / (q - p))
def ang(x, z): return math.degrees(math.atan2(z, x)) % 360
def edge(x, z): return (rb(ang(x, z)) - math.hypot(x, z)) * .95
def gapw(a): return smooth((a - 154) / 9) * smooth((214 - a) / 9)      # 1 = open view west over the clouds

# ---------------------------------------------------------------- streets on the valley floor and on the tops
PLAZA = (-10, 235, 33); NSQ = (12, -112, 30); SCHOOL = (-296, -92, 26); COURT = (*T0, 50); OUT = (-352, 118, 22); TRAIN = (-272, 186, 42); ORE = (232, -268, 34); FIRE = (232, 262, 24)
STREET = dict(
    market=dict(P=[(-10, 235), (62, 222), (122, 180), (150, 110), (154, 30), (141, -50), (98, -98), (12, -112)], w=17), north=dict(P=[(12, -112), (-50, -108), (-92, -106), (-150, -96), (-198, -50), (-212, 0), (-212, 36), (-208, 84), (-188, 138), (-126, 196), (-62, 226), (-10, 235)], w=13),
    gate=dict(P=[(-10, 235), (-14, 290), (-20, 345), (-20, 400), (-44, 450), (-60, 500), (-60, 540)], w=16), ne=dict(P=[(98, -98), (160, -148), (214, -200), (232, -262)], w=10), nw=dict(P=[(-150, -96), (-162, -160), (-140, -215), (-136, -250)], w=10),
    sw=dict(P=[(-126, 196), (-196, 206), (-262, 190), (-326, 150), (-350, 118), (-290, 98), (-208, 84)], w=10), se=dict(P=[(122, 180), (186, 206), (244, 238), (232, 280), (160, 292), (80, 272), (-10, 235)], w=10), school=dict(P=[(-212, -30), (-222, -58)], w=12, y=L0),
    lms=dict(P=[(138, 152), (158, 151), (178, 147)], w=10), lmn=dict(P=[(152, -138), (166, -140), (178, -132)], w=10),
    top=dict(P=[(208, 76), (226, 60), (226, 0), (232, -48), (282, -38), (336, -26), (346, 50), (322, 116), (256, 122), (226, 92), (208, 76)], w=11, y=36), topn=dict(P=[(206, -62), (232, -48)], w=10, y=36), topc=dict(P=[(282, -38), (274, -58)], w=9, y=36), scho=dict(P=[(-258, -58), (-276, -72), (-296, -92)], w=11, y=28))
for s in STREET.values(): s['S'] = spline(s['P'], 5); s.setdefault('y', L0)
DISC = [(PLAZA, L0), (NSQ, L0), (SCHOOL, 28), (COURT, 44), (OUT, L0)]
# ---------------------------------------------------------------- ways between levels: 3D paths, w = width
def arc(c, r, a0, a1, y0, y1, step=5.0, flat=9.0):
    """walk round a pillar; the first and last studs are level"""
    n = max(4, int(abs(a1 - a0) * pi / 180 * r / step)); L = abs(a1 - a0) * pi / 180 * r; o = []
    for i in range(n + 1): s = L * i / n; t = max(0, min(1, (s - flat) / (L - 2 * flat))); a = math.radians(a0 + (a1 - a0) * i / n); o.append((c[0] + r * math.cos(a), y0 + (y1 - y0) * t, c[1] + r * math.sin(a)))
    return o
pol = lambda c, r, a: (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))
def flat(P, *ys): return [(p[0], y, p[1]) for p, y in zip(P, ys)]
def bridge(p, yp, q, yq, over=2.5):
    """from rim to rim, 2.5 studs onto both tops"""
    d = math.dist(p, q); u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d); return [(p[0] - u[0] * over, yp, p[1] - u[1] * over), (q[0] + u[0] * over, yq, q[1] + u[1] * over)]
def rimpt(m, to):
    """where the line from the middle of a mesa to a point crosses its rim"""
    P = MESA[m]['P']; c = np.mean(P, 0); lo, hi = 0, 1
    for _ in range(40):
        t = (lo + hi) / 2; q = (c[0] + (to[0] - c[0]) * t, c[1] + (to[1] - c[1]) * t); lo, hi = (t, hi) if inside(q, P) else (lo, t)
    return (c[0] + (to[0] - c[0]) * lo, c[1] + (to[1] - c[1]) * lo)
def link(a, b): ca, cb = np.mean(MESA[a]['P'], 0), np.mean(MESA[b]['P'], 0); return bridge(rimpt(a, cb), MESA[a]['y'], rimpt(b, ca), MESA[b]['y'])
def gal(to, r=52.0): d = math.dist(T0, to); return (T0[0] + (to[0] - T0[0]) / d * r, T0[1] + (to[1] - T0[1]) / d * r)
cen = lambda m: tuple(np.mean(MESA[m]['P'], 0))
bE = rimpt('east', (-60, 24)); ZE = 18.0
WAYS = dict(
    grand=dict(P=flat([(12, -134), (12, -140), (12, -172), (12, -180), (12, -212), (12, -226)], L0, L0, 23, 23, 44, 44), w=22, k='stair'),
    mark_s=dict(P=flat([(178, 144), (178, 138), (178, 108), (178, 102), (178, 78), (178, 68)], L0, L0, 22, 22, 36, 36), w=12, k='stair', land=(178, 70, 214, 12)), mark_n=dict(P=flat([(178, -130), (178, -124), (178, -96), (178, -90), (178, -68), (178, -58)], L0, L0, 22, 22, 36, 36), w=12, k='stair', land=(178, -62, 214, 12)),
    school=dict(P=flat([(-222, -58), (-226, -58), (-250, -58), (-262, -58)], L0, L0, 28 - 5.6, 28), w=14, k='stair'),
    crane=dict(P=arc((305, -90), 33.6, 150, 424, 36, 84), w=9, k='spiral', c=(305, -90), core=28.4), peak=dict(P=arc(PEAK['c'], 35.4, 60, -224, 44, GAL), w=9, k='spiral', c=PEAK['c'], core=30), moon=dict(P=arc((-165, -280), 30.6, 45, 520, L0, 86), w=9, k='spiral', c=(-165, -280), core=25.4),
    lake_e=dict(P=bridge((202, 18), 36, rimpt('isle', (202, 18)), 36), w=11, k='red', legs=[.20, .60]), lake_w=dict(P=link('isle', 'west'), w=11, k='red', legs=[.36, .74]), high_e=dict(P=link('crane', 'pine'), w=10, k='red', legs=[.5]), high_t=dict(P=bridge(rimpt('pine', T0), 90, gal(cen('pine')), GAL), w=10, k='red', legs=[]),
    high_w=dict(P=bridge(rimpt('moon', T0), 86, gal(cen('moon')), GAL), w=10, k='red', legs=[.5]),
    brook=dict(P=flat([(-72, -107), (-82, -106.4), (-92, -106), (-102, -105.4), (-112, -104.5)], L0, L0 + 2.6, L0 + 3.4, L0 + 2.6, L0), w=13, k='arch'), river=dict(P=flat([(-212, 8), (-212, 20), (-212, 36), (-211.5, 52), (-210, 64)], L0, L0 + 3.4, L0 + 4.8, L0 + 3.4, L0), w=13, k='arch'))
SW = lambda P, i: (P[min(i + 1, len(P) - 1)][0] - P[max(i - 1, 0)][0], P[min(i + 1, len(P) - 1)][2] - P[max(i - 1, 0)][2])

# ---------------------------------------------------------------- ground (numpy: whole fields at once)
def mesa_at(x, z, m=0):
    b = None
    for n, q in MESA.items():
        if (b is None or q['y'] > b[1]) and (sd((x, z), q['P']) > m): b = (n, q['y'])
    return b
def sm(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def dl(P, X, Z, closed=False):
    P = np.array(P, float); A, B = (P, np.roll(P, -1, 0)) if closed else (P[:-1], P[1:]); m = np.full(X.shape, 1e9)
    for (ax, az), (bx, bz) in zip(A, B): dx, dz = bx - ax, bz - az; t = np.clip(((X - ax) * dx + (Z - az) * dz) / (dx * dx + dz * dz + 1e-9), 0, 1); m = np.minimum(m, (X - ax - t * dx) ** 2 + (Z - az - t * dz) ** 2)
    return np.sqrt(m)
def insv(P, X, Z):
    c = np.zeros(X.shape, bool)
    for i in range(len(P)):
        a, b = P[i - 1], P[i]
        if a[1] != b[1]: c ^= ((a[1] > Z) != (b[1] > Z)) & (X < (b[0] - a[0]) * (Z - a[1]) / (b[1] - a[1]) + a[0])
    return c
def sdv(P, X, Z): d = dl(P, X, Z, True); return np.where(insv(P, X, Z), d, -d)
def nz1(X, Z, f):
    u, v = X * f + 11.3, Z * f + 7.7; i, j = np.floor(u).astype(int), np.floor(v).astype(int); a, b = u - i, v - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); g = lambda p, q: _g[p % 64, q % 64]; return (g(i, j) * (1 - a) + g(i + 1, j) * a) * (1 - b) + (g(i, j + 1) * (1 - a) + g(i + 1, j + 1) * a) * b
def nz(X, Z, f): return nz1(X * .80 - Z * .60, X * .60 + Z * .80, f) * .62 + nz1(X * .34 + Z * .94 + 91, Z * .34 - X * .94 + 37, f * 1.9) * .38
_ra = np.array([rb(a / 2) for a in range(721)])
def angv(X, Z): return np.degrees(np.arctan2(Z, X)) % 360
def edgev(X, Z): return (np.interp(angv(X, Z), np.arange(721) / 2, _ra) - np.hypot(X, Z)) * .95
def gapv(A): return sm((A - 154) / 9) * sm((214 - A) / 9)
def waterv(X, Z):
    e = np.maximum(sdv(LAKE, X, Z), np.maximum(11.0 - dl(RIVER, X, Z), 5.5 - dl(BROOK, X, Z)))
    for a, b, r in POOLS: e = np.maximum(e, r - np.hypot(X - a, Z - b))
    return e
def field(X, Z):
    """height of the ground for whole arrays of points, plus the helper fields the material map needs"""
    e, A, w = edgev(X, Z), angv(X, Z), waterv(X, Z); g = gapv(A); st = np.full(X.shape, 1e9)
    for s in STREET.values():
        if s['y'] == L0: st = np.minimum(st, dl(s['S'], X, Z) - s['w'] / 2)
    nr = st.copy()
    for (x, z, r), y in DISC:
        if y == L0: nr = np.minimum(nr, np.hypot(X - x, Z - z) - r)
    for x, z, r in (TRAIN, ORE, FIRE): nr = np.minimum(nr, np.hypot(X - x, Z - z) - r)
    gate = ((A > 60) & (A < 122) & (np.abs(X + 20) < 44)); h = L0 + 5.0 * sm((44 - e) / 44) * (1 - g) * sm(st / 22) * ~gate + (nz(X, Z, .03) - .5) * 2.6 * sm((nr - 34) / 30)
    bank = np.where(w < 0, np.minimum(h, L0 - .62 * (w + 13)), -3.06 - 9 * sm(w / 26)); h = np.where(w > -13, bank, h)
    top = 30 + 26 * nz(X, Z, .008) + 14 * nz(X, Z, .025); wall = h + (top - h) * sm((-e - 26) / 26); wall = wall + (-60 - wall) * sm((-e - 62) / 44); drop = h + (-66 - h) * sm((-e - 1) / 22); out = wall * (1 - g) + drop * g; q = dl(STREET['gate']['S'], X, Z) + (nz(X, Z, .06) - .5) * 5
    out = np.where(Z > 330, out + (L0 - out) * sm((34 - q) / 16), out); h = np.where(e < 0, out, h); top_ = np.zeros(X.shape)
    for m in MESA.values(): s_ = sdv(m['P'], X, Z); t_ = 5.2 if m['rim'] >= 5 else 4.4; h = np.where(s_ > t_, np.maximum(h, m['y']), h); top_ = np.where(s_ > t_, np.maximum(top_, m['y']), top_)
    return dict(h=h, e=e, w=w, street=st, near=nr, gap=g, pas=q, top=top_)
def ground(x, z): return float(field(np.array([[float(x)]]), np.array([[float(z)]]))['h'][0, 0])
# ---------------------------------------------------------------- things
FOOT = dict(rnd_a=(27, 27), rnd_b=(24, 24), rnd_c=(36, 36), rnd_d=(16, 16), twin=(38, 26), box_a=(28, 22), box_b=(38, 26), box_c=(20, 20), lordtower=(52, 52), academy=(76, 40), clinic=(46, 34), tea=(42, 42), shop=(36, 28), smithy=(38, 28), dojo=(58, 40), gate=(60, 14), stall_a=(11, 8), stall_b=(11, 8), stall_c=(11, 8), well=(8, 8), pavil=(20, 20))
ROUND = ('rnd_a', 'rnd_b', 'rnd_c', 'rnd_d', 'lordtower', 'tea', 'well', 'pavil'); HOUSE = ('rnd_a', 'rnd_b', 'rnd_c', 'rnd_d', 'twin', 'box_a', 'box_b', 'box_c'); BIG = ('academy', 'clinic', 'tea', 'shop', 'smithy', 'dojo', 'lordtower', 'gate')
I = []
def put(m, x, z, rot=0, y=None, s=1.0, a='', **kw): I.append(dict(m=m, x=round(x, 2), y=round(ground(x, z) if y is None else y, 2), z=round(z, 2), r=round(rot % 360, 1), s=round(s, 3), a=a, **kw)); return I[-1]
def face(x, z, tx, tz): return math.degrees(math.atan2(-(tx - x), -(tz - z)))
def corners(i, g=0.0):
    w, d = FOOT[i['m']]; w, d = w / 2 * i['s'] + g, d / 2 * i['s'] + g; t = math.radians(i['r']); u, v = (math.cos(t), -math.sin(t)), (math.sin(t), math.cos(t))
    if i['m'] in ROUND: return [(i['x'] + w * math.cos(k * pi / 6), i['z'] + w * math.sin(k * pi / 6)) for k in range(12)]
    return [(i['x'] + u[0] * a * w + v[0] * b * d, i['z'] + u[1] * a * w + v[1] * b * d) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
def hit(A, B):
    for P in (A, B):
        for k in range(len(P)):
            a, b = P[k - 1], P[k]; n = (b[1] - a[1], a[0] - b[0]); p = [n[0] * q[0] + n[1] * q[1] for q in A]; q = [n[0] * r[0] + n[1] * r[1] for r in B]
            if max(p) <= min(q) or max(q) <= min(p): return False
    return True
def strips():
    """everything a building may not stand on: (polygon, low y, high y)"""
    o = []
    def st(a, b, w, lo, hi): dx, dz = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dz) or 1; u, v = -dz / l * w, dx / l * w; o.append(([(a[0] + u, a[1] + v), (b[0] + u, b[1] + v), (b[0] - u, b[1] - v), (a[0] - u, a[1] - v)], lo, hi))
    for s in STREET.values():
        for a, b in zip(s['S'], s['S'][1:]): st(a, b, s['w'] / 2, s['y'], s['y'] + 9)
    for (x, z, r), y in DISC: o.append(([(x + r * math.cos(k * pi / 8), z + r * math.sin(k * pi / 8)) for k in range(16)], y, y + 9))
    for x, z, r in (TRAIN, ORE, FIRE): o.append(([(x + r * math.cos(k * pi / 8), z + r * math.sin(k * pi / 8)) for k in range(16)], L0, L0 + 9))
    for n, w in WAYS.items():
        for a, b in zip(w['P'], w['P'][1:]): low = min(a[1], b[1]); base = -20 if w['k'] in ('stair',) else low - 12; st((a[0], a[2]), (b[0], b[2]), w['w'] / 2 + 1.5, base, max(a[1], b[1]) + 14)
        for t in w.get('legs', []): a, b = w['P'][0], w['P'][-1]; x, z = a[0] + (b[0] - a[0]) * t, a[2] + (b[2] - a[2]) * t; o.append(([(x + 9 * math.cos(k * pi / 4), z + 9 * math.sin(k * pi / 4)) for k in range(8)], -20, max(a[1], b[1])))
        if 'land' in w: x0, z, x1, q = w['land']; o.append(([(x0 - 6, z - q / 2 - 2), (x1 + 4, z - q / 2 - 2), (x1 + 4, z + q / 2 + 2), (x0 - 6, z + q / 2 + 2)], -20, 48))
    return o
KEEP = strips(); HT = dict(rnd_a=34, rnd_b=58, rnd_c=36, rnd_d=74, twin=40, box_a=27, box_b=38, box_c=42, tea=34, academy=44, clinic=34, shop=30, smithy=32, dojo=38, gate=44, lordtower=190)
def ok(t, gap=2.0):
    C = corners(t, .8); y = t['y']; top = y + HT.get(t['m'], 12) * t['s']
    if any(hit(C, k[0]) and k[1] < top and k[2] > y - 3 for k in KEEP): return False
    G = corners(t, gap)
    if any(j['m'] in FOOT and abs(j['y'] - y) < 60 and hit(G, corners(j)) for j in I): return False
    pts = C + [(t['x'], t['z'])]; M = [mesa_at(*p, 4.0) for p in pts]; N_ = [mesa_at(*p, -7) for p in pts]
    if y > 20: return all(m and abs(m[1] - y) < .1 for m in M) and all(abs(n[1] - y) < .1 for n in N_)
    return not any(N_) and all(water(*p) < -11 and edge(*p) > 9 for p in pts)
def near(m, x, z, rot=0, a='', reach=30, step=2, tx=None, **kw):
    for r in range(0, reach + 1, step):
        for k in range(1 if r == 0 else max(8, int(2 * pi * r / 5))):
            q = 2 * pi * k / max(8, int(2 * pi * r / 5)) if r else 0; u, v = x + r * math.cos(q), z + r * math.sin(q); y = kw.get('y', L0); t = dict(m=m, x=u, z=v, r=face(u, v, *tx) if tx else rot, s=1.0, y=y)
            if ok(t): return put(m, u, v, t['r'], y, 1.0, a)
    print('NO PLACE', m, x, z); return None
def place():
  LT = put('lordtower', *T0, 180, 44, a='lord'); put('gate', -20, 336, 180, L0, a='gate')
  put('academy', -345, -95, 270, 28, a='west'); near('clinic', 66, -152, 0, 'north', tx=(20, -112)); near('tea', 62, 168, 0, 'market', tx=(70, 220)); near('shop', 176, 190, 0, 'market', tx=(122, 176)); near('smithy', 116, -152, 0, 'north', tx=(110, -104)); near('dojo', -214, 246, 0, 'south', tx=(-200, 208)); rows()
def row(sname, side, seq, a, t0=0, t1=1, tight=3.0, y=None):
    S = STREET[sname]; P = S['S']; Q = [0]
    for p, q in zip(P, P[1:]): Q.append(Q[-1] + math.dist(p, q))
    s, end, k = Q[-1] * t0, Q[-1] * t1, 0
    while s < end:
        done = False
        for t in range(len(seq)):
            m = seq[(k + t) % len(seq)]; w, d = FOOT[m]; m_ = s + w / 2; i = next((i for i in range(len(P) - 1) if Q[i + 1] >= m_), None)
            if i is None: break
            f = (m_ - Q[i]) / (Q[i + 1] - Q[i]); p = (P[i][0] + (P[i + 1][0] - P[i][0]) * f, P[i][1] + (P[i + 1][1] - P[i][1]) * f); dx, dz = P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]; l = math.hypot(dx, dz); n = (-dz / l * side, dx / l * side)
            if any(j['m'] == m and math.dist((j['x'], j['z']), p) < 74 for j in I): continue
            for o in (tight, tight + 2.5, tight + 5):
                q = (p[0] + n[0] * (S['w'] / 2 + o + d / 2), p[1] + n[1] * (S['w'] / 2 + o + d / 2)); v = dict(m=m, x=q[0], z=q[1], r=face(*q, *p), s=1.0, y=S['y'] if y is None else y)
                if ok(v): put(m, *q, v['r'], v['y'], 1.0, a, v=R.randrange(4)); done = True; break
            if done: s += w + R.uniform(8, 17); k += t + 1; break
        if not done: s += 4
def rows():
  row('market', 1, ['box_b', 'rnd_a', 'box_c', 'twin', 'box_a', 'rnd_c'], 'market', .10, .97); row('market', -1, ['rnd_a', 'box_a', 'rnd_b', 'box_b', 'rnd_d', 'twin', 'box_c'], 'market', .10, .96)
  row('top', -1, ['rnd_b', 'box_b', 'rnd_a', 'box_a', 'twin'], 'east', 0, 1); row('top', 1, ['rnd_c', 'box_a', 'twin', 'rnd_a', 'box_c', 'box_b'], 'east', 0, 1)
  row('north', -1, ['box_b', 'rnd_a', 'box_c', 'twin', 'rnd_d', 'rnd_c'], 'lakeside', .08, .95); row('north', 1, ['rnd_c', 'box_a', 'rnd_b', 'twin', 'box_c'], 'lakeside', .08, .95)
  L = [i for i in I if i['m'] in HOUSE]; D4 = [i for i in L if i['m'] == 'rnd_d']
  for i in D4[4:] + [i for i in L if i['a'] == 'lakeside' and i['m'] != 'rnd_d'][1::3]: I.remove(i)
  row('se', 1, ['twin', 'rnd_a', 'box_a'], 'south', .15, .9, 5); row('nw', -1, ['box_a', 'rnd_b'], 'north', .2, .95); row('gate', 1, ['box_a'], 'south', 0, .3); row('gate', -1, ['rnd_c'], 'south', 0, .3)
if __name__ == '__main__':
    place(); HOUSES = [i for i in I if i['m'] in HOUSE]
    from collections import Counter
    print('houses', len(HOUSES), Counter(i['m'] for i in HOUSES)); print({a: sum(i['a'] == a for i in HOUSES) for a in {i['a'] for i in HOUSES}})
    for n, w in WAYS.items():
        s = max(abs(b[1] - a[1]) / max(.01, math.dist((a[0], a[2]), (b[0], b[2]))) for a, b in zip(w['P'], w['P'][1:])); L = sum(math.dist(a, b) for a, b in zip(w['P'], w['P'][1:])); print(f'WAY {n}: length {L:.0f}, steepest {math.degrees(math.atan(s)):.0f} deg')
    json.dump(dict(items=I), open(D + '/plan.json', 'w'))
    from PIL import Image, ImageDraw
    s = 1.55; X0, Z0 = -520, -500; NX, NZ = 1040, 1060; gx, gz = np.meshgrid(X0 + np.arange(int(NX * s / 2)) * 2 / s, Z0 + np.arange(int(NZ * s / 2)) * 2 / s); F_ = field(gx, gz); h = F_['h']; c = np.where((F_['e'] > 0)[..., None], (150, 170, 110), (150, 140, 128)) * (.55 + .006 * np.maximum(0, h))[..., None]; c = np.where((h < -30)[..., None], (225, 230, 236), c); c = np.where(((F_['w'] > 0) & (F_['top'] < 1) & (h > -30))[..., None], (70, 130, 170), c); im = Image.fromarray(np.clip(c, 0, 255).astype('uint8'))
    im = im.resize((int(NX * s), int(NZ * s))); d = ImageDraw.Draw(im); q = lambda p: ((p[0] - X0) * s, (p[1] - Z0) * s)
    for S in sorted(STREET.values(), key=lambda v: v['y']): d.line([q(p) for p in S['S']], fill=(214, 200, 170), width=int(S['w'] * s))
    for (x, z, r), y in DISC: d.ellipse([*q((x - r, z - r)), *q((x + r, z + r))], fill=(214, 200, 170))
    for x, z, r in (TRAIN, ORE, FIRE): d.ellipse([*q((x - r, z - r)), *q((x + r, z + r))], outline=(200, 160, 90), width=3)
    for m in MESA.values(): d.polygon([q(p) for p in m['P']], outline=(60, 50, 45))
    for i in I: d.polygon([q(p) for p in corners(i)], fill={'rnd': (240, 240, 240), 'box': (226, 214, 196), 'twi': (200, 214, 232)}.get(i['m'][:3], (225, 150, 90)), outline=(30, 30, 40)); f = math.radians(i['r']); d.line([q((i['x'], i['z'])), q((i['x'] - math.sin(f) * 10, i['z'] - math.cos(f) * 10))], fill=(200, 40, 40), width=2)
    for n, w in WAYS.items(): d.line([q((p[0], p[2])) for p in w['P']], fill=dict(stair=(120, 110, 100), spiral=(140, 90, 60), red=(196, 40, 40), arch=(196, 40, 40))[w['k']], width=int(w['w'] * s * .8)); d.text(q((w['P'][0][0], w['P'][0][2])), n, fill=(0, 0, 0))
    for n, m in MESA.items(): d.text(q(cen(n)), f"{n} {m['y']}", fill=(20, 20, 120))
    for i in I: d.text((q((i['x'], i['z']))[0] - 14, q((i['x'], i['z']))[1] - 5), i['m'], fill=(40, 20, 20))
    im.save(D + '/chk/_plan.jpg', quality=88)
