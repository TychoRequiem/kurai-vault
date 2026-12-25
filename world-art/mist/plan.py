"""Mist plan, version 2 (22 Dec 2026, after the coordinator's remarks on _plan.jpg): crescent quays, bent causeways, three levels, irregular coast.
x east, z south, y up from the water, village centre 0,0 (world 6000, 300, 24000). rot 0 looks north (-z), 90 west, 180 south, 270 east.
Writes plan.json and chk/_plan2.jpg, and checks overlap, blocked ways and the way out of the water."""
import json, math, os, random, sys
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); R = random.Random(11); ST = 6.0; TER = 22.0; DECK = 18.0
pol = lambda a, r: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
# ---------------------------------------------------------------- small geometry
def fillet(P, cut):
    """round every corner a little; short sides get less"""
    o = []; n = len(P)
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]; k = (b[2] if len(b) > 2 else cut) * (.62 if i % 3 else 1); la, lc = math.dist(a[:2], b[:2]), math.dist(c[:2], b[:2]); q = min(k, la * .42, lc * .42)
        if q < 1: o.append(b[:2]); continue
        s = [b[j] + (a[j] - b[j]) * q / la for j in (0, 1)]; e = [b[j] + (c[j] - b[j]) * q / lc for j in (0, 1)]; m = 1 if i % 3 else max(1, int(q // 5)) + 1          # two of three corners are cut straight, one is rounded
        for t in [j / m for j in range(m + 1)]: o.append(tuple((1 - t) ** 2 * s[j] + 2 * t * (1 - t) * b[j] + t * t * e[j] for j in (0, 1)))
    return o
def area(P): return sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P))) / 2
def segd(p, a, b): dx, dz = b[0] - a[0], b[1] - a[1]; L = dx * dx + dz * dz or 1e-9; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dz) / L)); return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dz), t
def inside(p, P):
    c = False
    for i in range(len(P)):
        (x0, z0), (x1, z1) = P[i - 1], P[i]
        if (z0 > p[1]) != (z1 > p[1]) and p[0] < (x1 - x0) * (p[1] - z0) / (z1 - z0) + x0: c = not c
    return c
def sd(p, P): q = min(segd(p, P[i - 1], P[i])[0] for i in range(len(P))); return q if inside(p, P) else -q      # > 0 inside
def smooth(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def spline(P, step=4.0):
    """smooth path through points of any dimension, about `step` apart"""
    Q = [tuple(2 * a - b for a, b in zip(P[0], P[1]))] + [tuple(p) for p in P] + [tuple(2 * a - b for a, b in zip(P[-1], P[-2]))]; o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]; n = max(2, round(math.dist(b[:2], c[:2]) / step))
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * B + (C - A) * t + (2 * A - 5 * B + 4 * C - D_) * t * t + (3 * B - A - 3 * C + D_) * t ** 3) for A, B, C, D_ in zip(a, b, c, d)))
    return o + [tuple(P[-1])]
face = lambda dx, dz: math.degrees(math.atan2(-dx, -dz)) % 360                 # rot that looks along (dx, dz)
look = lambda r: (-math.sin(math.radians(r)), -math.cos(math.radians(r)))
# ---------------------------------------------------------------- the quays
E1, E2 = (-96, -110), (-152, -182)         # shared edge between the old quarter (6) and the upper terrace (22)
RAW = dict(
    old=(ST, [pol(166, 127), pol(180, 126), pol(195, 128), pol(210, 129), (-93, -90, 6), (*E1, 0), (*E2, 0), (-178, -160, 14), pol(216, 226), pol(203, 222), pol(190, 227), pol(178, 221), pol(168, 215), (-196, 70, 18), (-160, 77, 12), (-134, 58, 16)]),
    high=(TER, [(*E1, 0), (-62, -134, 10), (-36, -170, 16), (-27, -222, 14), (-46, -270, 20), (-94, -297, 12), (-148, -284, 24), (-173, -238, 14), (-170, -200, 8), (*E2, 0)]),
    isle=(ST, [(30, -196, 12), (47, -160, 16), (92, -149, 10), (129, -168, 18), (147, -206, 14), (136, -251, 20), (98, -277, 12), (54, -271, 18), (27, -238, 14)]),
    harbour=(ST, [(118, -8), (124, -62, 20), (150, -112, 18), (196, -143, 12), (252, -151, 16), (297, -133, 14), (307, -104, 12), (281, -86, 8), (250, -74, 14), (227, -44, 16), (220, -4), (232, 34, 16), (259, 53, 10), (271, 75, 12), (240, 93, 14), (188, 92, 10), (146, 81, 18), (123, 46, 14)]),
    yard=(ST, [(142, 125, 12), (200, 121, 10), (262, 104, 18), (312, 118, 14), (338, 162, 22), (322, 214, 16), (272, 244, 24), (206, 251, 12), (150, 232, 20), (125, 184, 16)]),
    plaza=(ST, [(-52, 142, 16), (-8, 135), (40, 138, 10), (83, 160, 18), (95, 204, 12), (83, 250, 16), (46, 282, 14), (-2, 291, 10), (-48, 279, 16), (-77, 240, 14), (-81, 186, 18)]),
    terrace=(ST, [(-126, 128, 14), (-176, 106, 12), (-228, 112, 18), (-265, 148, 16), (-262, 206, 20), (-226, 248, 14), (-170, 257, 16), (-124, 232, 18), (-107, 180, 14)]),
    west=(ST, [(-212, -148, 14), (-238, -100), (-253, -46), (-254, 6), (-243, 54, 12), (-233, 85, 12), (-262, 106, 14), (-306, 92, 18), (-334, 40, 16), (-343, -20, 12), (-330, -84, 18), (-302, -140, 14), (-258, -173, 20)]),
    fork=(DECK, [(-4 + 15 * math.cos(math.radians(22.5 + 45 * i)), -118 + 15 * math.sin(math.radians(22.5 + 45 * i)), 0) for i in range(8)]))
QUAY = {n: (y, fillet(P if area([p[:2] for p in P]) > 0 else P[::-1], 9)) for n, (y, P) in RAW.items()}
def quay_at(p, m=0): return next((n for n, (y, P) in QUAY.items() if (inside(p, P) if m <= 0 else sd(p, P) > m)), None)
# ---------------------------------------------------------------- causeways, bridges, stairs, jetties
WAYS = dict(
    south=dict(W=22, s='stone', p=[(0, 82, 18), (-2, 101, 18), (8, 123, 14.4), (17, 149, 8.8), (19, 171, 6.05)]),
    west=dict(W=20, s='stone', p=[(-82, 0, 18), (-98, -1, 18), (-121, -11, 12.9), (-143, -19, 8.2), (-156, -22, 6.05)]),
    north=dict(W=20, s='stone', p=[(0, -82, 18), (-2, -94, 18), (-4, -106, 18)]),
    east=dict(W=22, s='stone', p=[(82, 0, 18), (100, 3, 18), (124, 14, 12.6), (146, 27, 8), (158, 33, 6.05)]),
    up=dict(W=16, s='stone', p=[(-14, -126, 18), (-30, -138, 19.6), (-49, -153, 21.7), (-59, -163, 22.05)]),
    isle=dict(W=14, s='stone', p=[(8, -124, 18), (24, -136, 15.4), (42, -153, 10.8), (57, -174, 6.6), (62, -183, 6.05)]),
    training=dict(W=12, s='stone', p=[(-171, 66, 6.05), (-175, 79, 7.6), (-179, 92, 8.6), (-183, 106, 7.6), (-187, 120, 6.05)]),
    field=dict(W=11, s='stone', p=[(-119, 199, 6.05), (-106, 198, 7.5), (-94, 200, 8.2), (-82, 205, 7.5), (-68, 210, 6.05)]),
    smith=dict(W=12, s='stone', p=[(82, 200, 6.05), (96, 197, 7.6), (110, 193, 8.4), (124, 191, 7.6), (138, 191, 6.05)]),
    gate=dict(W=18, s='stone', p=[(0, 283, 6.05), (3, 297, 7.4), (6, 312, 8.2), (6, 328, 7.4), (4, 345, 6.2)]),
    shore=dict(W=12, s='stone', p=[(-332, -20, 6.05), (-348, -25, 7.5), (-364, -29, 8.3), (-380, -30, 7.5), (-398, -27, 6.3)]),
    ferry=dict(W=11, s='stone', p=[(116, -182, 6.05), (127, -167, 7.8), (138, -148, 9.2), (150, -130, 7.8), (160, -116, 6.05)]),
    sky=dict(W=8, s='high', p=[(-38.5, -205, 40), (-18, -203, 40.9), (0, -205, 41.2), (18, -209, 40.9), (37, -215, 40)]))
I = []
def put(m, x, z, rot=0, y=ST, s=1.0, a='', **kw): I.append(dict(m=m, x=round(x, 2), y=round(y, 2), z=round(z, 2), r=round(rot % 360, 1), s=round(s, 3), a=a, **kw)); return I[-1]
put('octbase', 0, 0, 0, 0, a='hall'); put('hall', 0, 0, 180, DECK, a='hall')
BR = [('br_stone', pol(184, 238), 184), ('br_wood', pol(204.5, 238), 204), ('br_roof', pol(169, 235), 166), ('br_roof', (214, 106.5), 94)]      # kit, middle, direction in degrees (0 = east, 90 = south)
BL = dict(br_stone=46, br_wood=42, br_roof=42); BW = dict(br_stone=13, br_wood=10, br_roof=13)
for m, (x, z), a in BR: put(m, x, z, -a + 90, 0, a='bridge')
nx, nz = -(E2[1] - E1[1]), (E2[0] - E1[0]); l = math.hypot(nx, nz); nx, nz = nx / l, nz / l; mx, mz = (E1[0] * .42 + E2[0] * .58, E1[1] * .42 + E2[1] * .58)
if inside((mx + nx * 6, mz + nz * 6), QUAY['high'][1]): nx, nz = -nx, -nz
STAIR = put('bigstair', mx, mz, face(nx, nz), 6, a='old')                          # front = foot of the stair, back edge on the terrace wall
put('tower_c', -51.5, -206, 270, TER, a='high'); put('tower_d', 50.5, -217, 90, ST, a='isle')
for i, (x, z, r) in enumerate(((317, -113, 263), (336.8, -110.4, 262), (356.6, -107, 260), (376.2, -103, 257))): put('pier', x, z, r, 0, a='pier')
for x, z in ((394, -108.6), (396.4, -98.8)): put('pier', x, z, 256, 0, a='pier')
put('landing', 397.0, -109.5, 194, 5.6, a='pier', why='ferry shelter at the end of the harbour pier: travellers from the sea arrive here')
# footprints: half width, depth to the front, depth to the back (steps and awnings included)
FOOT = dict(house_a=(10.2, 17, 15.6), house_b=(9.4, 13, 11.5), house_c=(12.8, 17.4, 11.2), house_d=(13.8, 15.4, 13.8), house_e=(15.8, 13, 10.8), house_f=(15.8, 12.4, 10.2), ware=(19.8, 11.8, 11.8), tower_a=(13, 15, 13), tower_b=(10, 16, 10), tower_c=(13.6, 13.6, 13.6), tower_d=(13.6, 13.6, 13.6), shop=(15.8, 19.6, 13.8), tea=(21.8, 22, 15.8), clinic=(17.8, 19.4, 13.8), dojo=(33.2, 31, 31), smithy=(15.8, 12, 11.8), market=(24.4, 11.4, 11.4), boatshed=(22.4, 13.4, 13.4), hut=(7.8, 11, 6), landing=(9.2, 5.8, 5.8), gate=(29, 11, 13), bigstair=(9.6, 28, 1), planter=(3.8, 3.8, 3.8), treering=(6.6, 6.6, 6.6), well=(3.8, 3.4, 3.4), shrine=(3.8, 3.5, 3.5), lpost=(1.2, 1.2, 1.2), lstone=(1.8, 1.8, 1.8), laundry=(9.9, 2, 2), netrack=(8, 3, 3), fishrack=(5.4, 1, 1), crates=(3.4, 4, 2), barrels=(3, 3.4, 1.8), baskets=(3, 3, 1.8), cart=(5, 3.2, 3.2), bench_=(3.6, 1.1, 1.1), sign_=(3.6, 1, 1), coil=(2.6, 1.6, 1.6), bollard=(1.1, 1.1, 1.1), bamboo=(5.6, 5.6, 5.6), ltower=(10, 12, 10), pil_a=(27, 24, 24), pil_b=(37, 36, 32), pil_c=(20, 18, 18), qsteps=(6.6, 0, 6), jetty=(6, 0, 7))
SOLID = {'house_a', 'house_b', 'house_c', 'house_d', 'house_e', 'house_f', 'ware', 'tower_a', 'tower_b', 'tower_c', 'tower_d', 'shop', 'tea', 'clinic', 'dojo', 'smithy', 'market', 'boatshed', 'hut', 'landing', 'gate', 'ltower', 'bigstair'}
def corners(i, g=0.0):
    f = FOOT[i['m']]; a = math.radians(i['r']); c, s = math.cos(a), math.sin(a); q = i['s']; w, fr, bk = f[0] * q + g, f[1] * q + g, f[2] * q + g; return [(i['x'] + u * c + v * s, i['z'] - u * s + v * c) for u, v in ((-w, -fr), (w, -fr), (w, bk), (-w, bk))]
def hit(A, B):
    for P, Q in ((A, B), (B, A)):
        for k in range(len(P)):
            (x0, z0), (x1, z1) = P[k - 1], P[k]; n = (z1 - z0, x0 - x1); a = [n[0] * x + n[1] * z for x, z in P]; b = [n[0] * x + n[1] * z for x, z in Q]
            if max(a) <= min(b) + 1e-6 or max(b) <= min(a) + 1e-6: return False
    return True
box = lambda x, z, h: [(x - h, z - h), (x + h, z - h), (x + h, z + h), (x - h, z + h)]
def strip(a, b, w): dx, dz = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dz) or 1; u, v = -dz / l * w, dx / l * w; return [(a[0] + u, a[1] + v), (b[0] + u, b[1] + v), (b[0] - u, b[1] - v), (a[0] - u, a[1] - v)]
# places that stay clear: ways with a landing of 9 studs at each end, bridge heads, the foot of the stair
KEEP = []; OPEN = []       # OPEN: (x, z, half width) gaps in kerbs and parapets
WP = {n: spline(w['p'], 4) for n, w in WAYS.items()}
for n, w in WAYS.items():
    P = WP[n]
    if w['s'] == 'high': continue
    KEEP += [strip(a, b, w['W'] / 2 + .8) for a, b in zip(P, P[1:])]
    for a, b in ((P[1], P[0]), (P[-2], P[-1])):
        dx, dz = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dz)
        if math.hypot(*b[:2]) > 95: KEEP.append(strip(b, (b[0] + dx / l * 9, b[1] + dz / l * 9), w['W'] / 2 - 1))
    for q, (y, Q) in QUAY.items():
        for i in range(len(Q)):
            for a, b in zip(P, P[1:]):
                x1, z1, x2, z2 = *Q[i - 1], *Q[i]; dd = (b[0] - a[0]) * (z2 - z1) - (b[1] - a[1]) * (x2 - x1)
                if abs(dd) < 1e-9: continue
                t = ((x1 - a[0]) * (z2 - z1) - (z1 - a[1]) * (x2 - x1)) / dd; u = ((x1 - a[0]) * (b[1] - a[1]) - (z1 - a[1]) * (b[0] - a[0])) / dd
                if 0 <= t <= 1 and 0 <= u <= 1: OPEN.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]), w['W'] / 2 + .4, q))
for m, (x, z), a in BR:
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); L = BL[m] / 2; KEEP.append(strip((x - c * (L + 7), z - s * (L + 7)), (x + c * (L + 7), z + s * (L + 7)), BW[m] / 2 + .6))
    for sg in (-1, 1):
        for o in [q * .5 for q in range(int(L * 2) + 1)]:
            p = (x + c * sg * o, z + s * sg * o); q = quay_at(p)
            if q: OPEN.append((*p, BW[m] / 2 + .8, q)); break
        assert q, ('bridge does not reach a quay', m, x, z)
KEEP.append(strip((mx + nx * 28, mz + nz * 28), (mx + nx * 37, mz + nz * 37), 8)); KEEP.append(strip((mx, mz), (mx - nx * 9, mz - nz * 9), 8)); OPEN.append((mx, mz, 8.6, 'high')); OPEN.append((mx, mz, 9.4, 'old'))
OPEN.append((306, -112, 6.2, 'harbour'))
def ok(t, margin=.6, gap=.9, ways=True):
    c = corners(t, 0); q = quay_at((t['x'], t['z']))
    if not q or any(sd(p, QUAY[q][1]) < margin for p in c) or any(sd(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), QUAY[q][1]) < margin for a, b in zip(c, c[1:] + c[:1])): return False
    if ways and any(hit(corners(t, .4), k) for k in KEEP): return False
    g = corners(t, gap); return not any(j['m'] in FOOT and math.hypot(j['x'] - t['x'], j['z'] - t['z']) < 85 and hit(g, corners(j)) for j in I)
LOST = []
def near(m, x, z, rot=0, a='', reach=26, step=2, **kw):
    """nearest free spot around a wish"""
    q0 = quay_at((x, z))
    for ox, oz in sorted(((i * step, j * step) for i in range(-reach // step, reach // step + 1) for j in range(-reach // step, reach // step + 1)), key=lambda p: math.hypot(*p)):
        for dr in (0, 8, -8) if m in SOLID else (0,):
            t = dict(m=m, x=x + ox, z=z + oz, r=rot + dr, s=1.0)
            if quay_at((t['x'], t['z'])) == q0 and ok(t, **{k: v for k, v in kw.items() if k in ('margin', 'gap')}): return put(m, t['x'], t['z'], t['r'], QUAY[q0][0] if q0 else ST, a=a or q0, **{k: v for k, v in kw.items() if k not in ('margin', 'gap')})
    LOST.append((m, round(x), round(z)))
def row(path, side, seq, a, tight=2.0):
    """houses with their fronts on a bent street line; side +1 = house stands right of the walking direction"""
    P = spline(path, 2); S = [0]
    for p, q in zip(P, P[1:]): S.append(S[-1] + math.dist(p[:2], q[:2]))
    def at(s):
        i = min(len(S) - 2, max(0, next((j for j, v in enumerate(S) if v > s), len(S)) - 1)); t = (s - S[i]) / max(1e-6, S[i + 1] - S[i]); return tuple(P[i][j] + (P[i + 1][j] - P[i][j]) * t for j in (0, 1))
    s = 0.0; k = 0; seq = list(seq); n = 0
    while seq and s < S[-1]:
        done = False
        for j, m in enumerate(seq[:3]):              # the next one, or one of the two after it when it does not fit
            w = FOOT[m][0]
            if s + 2 * w > S[-1] + 1: continue
            p, q = at(s), at(s + 2 * w); dx, dz = q[0] - p[0], q[1] - p[1]; l = math.hypot(dx, dz); ux, uz = -dz / l * side, dx / l * side; off = FOOT[m][1] + R.choice((0, .6, 1.4, 2.2)); cx, cz = (p[0] + q[0]) / 2 + ux * off, (p[1] + q[1]) / 2 + uz * off; t = dict(m=m, x=cx, z=cz, r=face(-ux, -uz) + R.uniform(-1.5, 1.5), s=1.0)
            if ok(t, .4, .7): put(m, cx, cz, t['r'], QUAY[quay_at((cx, cz))][0], a=a, t=R.randrange(4)); s += 2 * w + tight + R.choice((0, .8, 2.6)); seq.pop(j); done = True; n += 1; break
        if not done: s += 2
    [LOST.append((m, a, 'row')) for m in seq]; return n
arc = lambda r, a, b, n=8: [pol(a + (b - a) * i / n, r) for i in range(n + 1)]
# ---------------------------------------------------------------- big rocks first: they rise between and against the houses
PIL = [('pil_b', -186, -306, 40, 1.05), ('pil_c', -98, 148, 200, .95), ('pil_a', 352, 236, 120, 1.0), ('pil_c', 170, -190, 300, 1.1), ('pil_a', -300, 146, 20, .95), ('pil_c', 118, 118, 90, .8), ('pil_a', 34, -326, 260, 1.15), ('pil_b', 330, -230, 330, .9), ('pil_c', -262, -224, 150, 1.25), ('pil_a', 442, 118, 60, .8), ('pil_c', 392, 20, 10, .7)]
for m, x, z, r, s in PIL: put(m, x, z, r, 0, s, a='pillar')
# ---------------------------------------------------------------- upper terrace
near('tower_a', -132, -262, 250); near('shrine', -108, -270, 330); near('house_e', -72, -258, 330, t=1); near('house_f', -146, -218, 262, t=2); near('house_b', -92, -156, 145, t=0); near('treering', -92, -210, 0, tree='umb_a'); near('well', -120, -196, 20)
# ---------------------------------------------------------------- old quarter: one bent street, houses with their backs to both canals
near('tower_b', -178, 46, 60)
row(arc(162, 170, 226), 1, ['house_c', 'house_b', 'house_f', 'house_e', 'house_b', 'house_f', 'house_e'], 'old'); row(arc(182, 166, 221), -1, ['house_e', 'house_b', 'house_a', 'house_c', 'house_b', 'house_f', 'house_a', 'house_e'], 'old')
near('well', -168, -60, 0)
# ---------------------------------------------------------------- west quarter
near('tower_a', -270, -138, 215); row(arc(285, 163, 209), 1, ['house_f', 'house_b', 'house_e', 'house_b', 'house_f', 'house_e', 'house_b'], 'west'); row(arc(304, 160, 211), -1, ['house_b', 'house_a', 'house_e', 'house_c', 'house_b', 'house_a', 'house_f', 'house_b'], 'west')
# ---------------------------------------------------------------- house island
near('house_e', 104, -164, 200, t=1); near('house_a', 122, -210, 100, t=0); near('house_c', 108, -246, 40, t=3); near('house_d', 76, -252, 10, t=2); near('treering', 84, -204, 0, tree='umb_b'); near('well', 70, -222, 0)
# ---------------------------------------------------------------- harbour round the basin
near('clinic', 150, -62, 246); near('shop', 196, -112, 196); near('tea', 168, 62, 330); near('market', 204, -14, 86); near('house_a', 250, -122, 178, t=2); near('house_c', 280, -114, 190, t=1); near('house_b', 164, -20, 268, t=3); near('house_e', 234, 74, 8, t=2); near('tower_b', 252, -92, 200); near('treering', 178, 14, 0, tree='pine_a')
# ---------------------------------------------------------------- craft yard
near('boatshed', 288, 140, 98); near('smithy', 158, 150, 214); near('ware', 252, 216, 338, t=0); near('ware', 316, 178, 72, t=2); near('house_d', 152, 214, 300, t=1); near('house_f', 206, 136, 184, t=3); near('house_b', 196, 236, 350, t=0); near('tower_a', 214, 180, 200)
# ---------------------------------------------------------------- plaza inside the gate
near('gate', 0, 268, 184); near('house_e', -56, 236, 292, t=1); near('house_a', -58, 196, 268, t=0); near('house_b', -36, 160, 212, t=2); near('house_c', 66, 236, 60, t=3); near('house_f', 60, 168, 128, t=1); near('treering', -18, 210, 0, tree='umb_a'); near('well', 34, 216, 0)
# ---------------------------------------------------------------- training ground
near('dojo', -190, 186, 158); near('shrine', -232, 226, 300); near('treering', -238, 150, 0, tree='pine_b'); near('house_b', -140, 146, 150, t=2)
# ---------------------------------------------------------------- outside
put('ltower', 408, 54, 205, 5, a='outside', why='harbour light on its own rock at the mouth of the basin'); put('hut', -436, -74, 250, 5.2, a='outside', why="fisher's hut with net racks on the west shore, end of the bridge path"); put('shrine', 44, 452, 80, 7, a='outside', why='small shrine beside the forest road')
# ---------------------------------------------------------------- boundary and natural ground
RB = [(0, 470), (22, 455), (42, 470), (62, 545), (80, 610), (100, 622), (124, 612), (146, 600), (165, 566), (182, 560), (200, 530), (218, 480), (236, 436), (255, 418), (272, 392), (288, 398), (304, 420), (320, 432), (338, 446), (360, 470)]
_g = np.random.default_rng(5).random((64, 64))
def noise(x, z, f): return noise1(x * .80 - z * .60, x * .60 + z * .80, f) * .62 + noise1(x * .34 + z * .94 + 91, z * .34 - x * .94 + 37, f * 1.9) * .38
def noise1(x, z, f): u, v = x * f + 11.3, z * f + 7.7; i, j = math.floor(u), math.floor(v); a, b = u - i, v - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); g = lambda p, q: _g[p % 64, q % 64]; return (g(i, j) * (1 - a) + g(i + 1, j) * a) * (1 - b) + (g(i, j + 1) * (1 - a) + g(i + 1, j + 1) * a) * b
def rb(a):
    a %= 360; i = next(i for i in range(len(RB) - 1) if RB[i][0] <= a <= RB[i + 1][0]); (a0, r0), (a1, r1) = RB[i], RB[i + 1]; w = math.radians(a); return r0 + (r1 - r0) * smooth((a - a0) / (a1 - a0)) + 13 * math.sin(w * 7 + 1) + 9 * math.sin(w * 13 + 2.2) + 6 * math.sin(w * 23)
def edge(x, z): return (rb(math.degrees(math.atan2(z, x))) - math.hypot(x, z)) * .94
def dline(P, x, z): return min(segd((x, z), a, b)[0] for a, b in zip(P, P[1:]))
ROAD = spline([(4, 336), (-6, 376), (-26, 420), (2, 470), (24, 520), (2, 596)], 12); WROAD = spline([(-388, -28), (-416, -32), (-440, -52), (-434, -84)], 12); SWROAD = spline([(-436, -48), (-470, 40), (-452, 150), (-396, 262), (-318, 350), (-190, 420), (-26, 420)], 14)
CLEAR = [(-108, 486, 46), (136, 452, 44), (-312, 440, 40), (-498, 96, 38), (-470, -140, 30)]
ISLETS = [(408, 54, 24, 5), (262, -272, 26, 5), (-30, -352, 30, 6), (418, -190, 30, 7), (396, 300, 34, 6), (-342, -250, 24, 5), (296, 330, 26, 3)]
MARSH = (-396, 210, 70); BEACH = (150, 356, 90); HEAD = (262, 420, 60)
def land(x, z):
    n = (noise(x, z, .0085) - .5) * 150 + (noise(x, z, .03) - .5) * 52 + (noise(x, z, .08) - .5) * 14; s = z - 336 + n - max(0, x - 210) * .75 - max(0, -x - 150) * .10; w = -396 - x + n * .8 - max(0, -120 - z) * .35; return max(s, w)
def ground(x, z):
    e = edge(x, z); h = -15 + 3 * noise(x, z, .03); l = land(x, z)
    for P in (ROAD, WROAD, SWROAD):
        q = dline(P, x, z)
        if q < 24: l = max(l, 26 - q)
    top = 6 + 7 * smooth((l - 30) / 100) * noise(x, z, .018) + 2.4 * (noise(x, z, .05) - .5) * smooth((l - 20) / 40); w = 40 + 34 * smooth((90 - math.hypot(x - BEACH[0], z - BEACH[1])) / 60); h = max(h, -15 + (top + 15) * smooth((l + w * .6) / w))
    q = math.hypot(x - MARSH[0], z - MARSH[1])
    if q < MARSH[2] + 20: t = smooth((MARSH[2] + 20 - q) / 34); h = h + ((-1.2 + 3.4 * noise(x, z, .09)) - h) * t
    q = math.hypot((x - HEAD[0]) * .8, z - HEAD[1]) + (noise(x, z, .05) - .5) * 26; h = max(h, -15 + 32 * smooth((HEAD[2] + 14 - q) / 44)) if q < HEAD[2] + 14 else h
    for ix, iz, r, t in ISLETS: q = math.hypot(x - ix, z - iz) + (noise(x, z, .06) - .5) * 18; h = max(h, -15 + (t + 15) * smooth((r + 14 - q) / 30))
    sh = noise(x, z, .011) * 1.5 - .42; wd = 8 + 62 * max(0, sh)            # rock shelves and coves of very different width along the cliffs
    if sh > .06: h = max(h, -15 + (17.4 + 3 * noise(x, z, .07)) * smooth((wd + 16 - e) / 22))
    d = min(dline(ROAD, x, z), dline(WROAD, x, z), dline(SWROAD, x, z))
    if d < 20: h = h + (6.0 - h) * smooth((20 - d) / 12)
    for cx, c_, r in CLEAR:
        q = math.hypot(x - cx, z - c_)
        if q < r + 14: h = h + (6.4 - h) * smooth((r + 14 - q) / 14)
    for y, P in QUAY.values():
        if max(abs(x - P[0][0]), abs(z - P[0][1])) < 260 and inside((x, z), P): h = min(h, -5)
    return h
# ---------------------------------------------------------------- way out of the water: stairs and low jetties on every quay
def rim(q, step=1.0):
    P = QUAY[q][1]; o = []
    for i in range(len(P)):
        a, b = P[i - 1], P[i]; L = math.dist(a, b); m = max(1, int(L / step)); tx, tz = (b[0] - a[0]) / L, (b[1] - a[1]) / L; o += [(a[0] + tx * L * (j + .5) / m, a[1] + tz * L * (j + .5) / m, tz, -tx, L) for j in range(m)]
    return o          # x, z, outward normal (polygons run counter-clockwise in x,z with z south: checked below)
for q in QUAY:
    for x, z, ux, uz, L in rim(q, 9)[:4]: assert not inside((x + ux * .5, z + uz * .5), QUAY[q][1]), ('normal', q)
def is_open(x, z, q, m=0): return any(o[3] == q and math.hypot(o[0] - x, o[1] - z) < o[2] + m for o in OPEN)
EXIT = []
for q in ('old', 'west', 'isle', 'harbour', 'yard', 'plaza', 'terrace'):
    last = None; P = rim(q, 3); st = R.randrange(len(P))
    for x, z, ux, uz, L in P[st:] + P[:st]:
        if L < 13 or is_open(x, z, q, 8) or any(math.hypot(x - a, z - b) < 58 for a, b in EXIT): continue
        m = 'jetty' if len(EXIT) % 2 else 'qsteps'; t = dict(m=m, x=x, z=z, r=face(ux, uz), s=1.0); c = corners(t, 1.0); out = (x + ux * 13, z + uz * 13)
        if any(j['m'] in FOOT and math.hypot(j['x'] - x, j['z'] - z) < 60 and hit(c, corners(j)) for j in I) or any(hit(c, k) for k in KEEP) or quay_at(out) or quay_at((out[0] + ux * 6, out[1] + uz * 6)) or any(hit(strip((x, z), out, 7), k) for k in KEEP): continue
        put(m, x, z, face(ux, uz), 0, a=q); EXIT.append((x, z)); OPEN.append((x, z, 5.6, q))
# ladders where a stretch is still long
for q in ('old', 'west', 'isle', 'harbour', 'yard', 'plaza', 'terrace', 'high'):
    for x, z, ux, uz, L in rim(q, 4):
        if q == 'high' or L < 5 or is_open(x, z, q, 3) or any(math.hypot(x - a, z - b) < 36 for a, b in EXIT) or quay_at((x + ux * 3, z + uz * 3)): continue
        if any(j['m'] in SOLID and hit(box(x - ux * 2.4, z - uz * 2.4, 1.4), corners(j)) for j in I): continue
        put('ladder', x, z, face(ux, uz), 0, a=q); EXIT.append((x, z)); OPEN.append((x, z, 1.8, q))
# slipway of the boat shed runs into the basin
for i in [i for i in I if i['m'] == 'boatshed']: pass
# ---------------------------------------------------------------- quay furniture and street life
for q in ('old', 'west', 'isle', 'harbour', 'yard', 'plaza', 'terrace', 'high'):
    k = 0; lp = []
    for x, z, ux, uz, L in rim(q, 6):
        bx, bz = x - ux * 4.2, z - uz * 4.2; m = 'bollard' if k % 3 else 'lpost'
        if q == 'high': m = 'lstone' if k % 3 == 0 else None
        k += 1
        if not m or any(math.hypot(bx - a, bz - b) < (34 if m == 'lpost' else 17) for a, b in lp) or is_open(x, z, q, 3): continue
        t = dict(m=m, x=bx, z=bz, r=face(ux, uz), s=1.0)
        if ok(t, .8, 1.2): put(m, bx, bz, t['r'], QUAY[q][0], a=q); lp.append((bx, bz))
LIFE = dict(old=['laundry', 'crates', 'barrels', 'bench_', 'lstone', 'planter', 'baskets', 'cart', 'bamboo', 'planter'], west=['netrack', 'laundry', 'fishrack', 'crates', 'coil', 'barrels', 'bench_', 'planter', 'bamboo', 'baskets', 'netrack'], isle=['bench_', 'planter', 'laundry', 'barrels', 'lstone', 'crates', 'bamboo', 'bench_'], harbour=['crates', 'baskets', 'barrels', 'cart', 'fishrack', 'netrack', 'coil', 'bench_', 'planter', 'crates', 'coil', 'fishrack', 'barrels', 'sign_', 'planter', 'baskets'], yard=['netrack', 'crates', 'barrels', 'cart', 'coil', 'netrack', 'fishrack', 'crates', 'baskets', 'coil', 'barrels', 'planter'], plaza=['bench_', 'planter', 'cart', 'crates', 'lstone', 'sign_', 'planter', 'bench_', 'barrels', 'bamboo', 'lstone'], terrace=['bench_', 'lstone', 'bamboo', 'barrels', 'planter', 'bench_', 'lstone', 'bamboo', 'sign_'], high=['bench_', 'planter', 'bamboo', 'laundry', 'barrels', 'bench_', 'bamboo', 'planter', 'crates'])
for q, L in LIFE.items():
    P = QUAY[q][1]; xs = [p[0] for p in P]; zs = [p[1] for p in P]
    for m in L:                       # best of many spots: against a wall or the kerb, never in the middle of a street
        best = None
        for _ in range(420):
            x, z = R.uniform(min(xs), max(xs)), R.uniform(min(zs), max(zs)); H = [j for j in I if j['m'] in SOLID and math.hypot(j['x'] - x, j['z'] - z) < 45]
            if not inside((x, z), P): continue
            w = min(H, key=lambda j: math.hypot(j['x'] - x, j['z'] - z), default=None); r = w['r'] + R.choice((0, 90, 180, 270)) if w else R.uniform(0, 360); t = dict(m=m, x=x, z=z, r=r + R.uniform(-6, 6) * (m in ('crates', 'barrels', 'baskets', 'cart', 'coil')), s=1.0)
            if not ok(t, 2.6, .8): continue
            g = min([min(segd((x, z), a, b)[0] for a, b in zip(c, c[1:] + c[:1])) for c in map(corners, H)] + [sd((x, z), P)]) - max(FOOT[m][1:]); same = min([math.hypot(j['x'] - x, j['z'] - z) for j in I if j['m'] == m] + [90]); sc = g - min(same, 60) * .12
            if best is None or sc < best[0]: best = (sc, t)
        if best: t = best[1]; put(m, t['x'], t['z'], t['r'], QUAY[q][0], a='life')
        else: LOST.append((m, q, 'life'))
for i in [i for i in I if i['m'] == 'planter']: put('pine_c', i['x'], i['z'], R.uniform(0, 360), i['y'] + 2.6, R.uniform(.9, 1.1), a=i['a'], on='planter')
for i in [i for i in I if i['m'] == 'treering']: put(i.pop('tree'), i['x'], i['z'], R.uniform(0, 360), i['y'] + .5, 1.0, a=i['a'], on='treering')
# boats lie along quays, clear of ways and stairs
def moor(m, n, reach):
    c = 0; T = [(q, *p) for q in ('old', 'west', 'isle', 'harbour', 'yard', 'plaza', 'terrace') for p in rim(q, 3)]; R.shuffle(T); hl, hw = (8, 3) if m == 'rowboat' else (15, 5.4)
    for q, x, z, ux, uz, L in T:
        if c >= n: break
        if L < 9 or (m == 'fishboat' and q not in ('harbour', 'yard')): continue
        o = hw + 1.6; bx, bz = x + ux * o, z + uz * o; a, b = (bx - uz * hl, bz + ux * hl), (bx + uz * hl, bz - ux * hl); S = strip(a, b, hw)
        if any(quay_at(p) for p in S) or any(hit(S, k) for k in KEEP) or any(math.hypot(bx - e[0], bz - e[1]) < hl + 6 for e in EXIT) or any(j['m'] in ('rowboat', 'fishboat') and math.hypot(j['x'] - bx, j['z'] - bz) < (30 if m == 'rowboat' else 44) for j in I) or any(j['a'] == 'pillar' and hit(S, corners(j)) for j in I) or math.hypot(bx, bz) < 100 + hl or ground(bx, bz) > -5: continue
        put(m, bx, bz, math.degrees(math.atan2(-uz * -1, 0)) if False else face(ux, uz), 0, a='boats'); c += 1
    return c
nb = (moor('fishboat', 5, 6), moor('rowboat', 15, 6))
# ---------------------------------------------------------------- forest and shore
def rd(x, z): return min(dline(ROAD, x, z), dline(WROAD, x, z), dline(SWROAD, x, z))
clr = lambda x, z, m=0: all(math.hypot(x - a, z - b) > c + m for a, b, c in CLEAR); BIG = dict(umb_a=11, umb_b=8, pine_a=5, pine_b=6, pine_c=3, cyp_a=6, cyp_b=5, shrub=3.4, reeds=2, fern_=1, bould_a=5, bould_b=8, bould_c=2.6, drift_=6, bamboo=6)
def free(x, z, r): return not any(math.hypot(i['x'] - x, i['z'] - z) < r + (BIG.get(i['m']) or max(FOOT.get(i['m'], (2,)))) * i['s'] * (.8 if i['m'] in BIG else 1) for i in I)
def nearway(x, z, m): return any(hit(box(x, z, m), k) for k in KEEP)
def scatter(n, models, test, r, a, smin=.85, smax=1.18, sink=.5, tries=90):
    c = 0
    for _ in range(n * tries):
        if c >= n: break
        t = R.uniform(0, 360); q = rb(t) * math.sqrt(R.random()); x, z = pol(t, q)
        if quay_at((x, z)) or math.hypot(x, z) < 100 or not test(x, z) or not free(x, z, r) or nearway(x, z, r): continue
        m = R.choice(models); put(m, x, z, R.uniform(0, 360), ground(x, z) - sink, R.uniform(smin, smax), a=a); c += 1
    return c
slope = lambda x, z: max(abs(ground(x + 3, z) - ground(x - 3, z)), abs(ground(x, z + 3) - ground(x, z - 3))) / 6
wood = lambda x, z: ground(x, z) > 4.4 and edge(x, z) > 7 and rd(x, z) > 11 and clr(x, z) and slope(x, z) < .6
GRP = []                                             # groves: trees stand in groups with undergrowth, open ground between them stays open
for _ in range(6000):
    if len(GRP) >= 34: break
    t = R.uniform(0, 360); q = rb(t) * math.sqrt(R.random()); x, z = pol(t, q); r = R.choice((13, 17, 22, 28))
    if not quay_at((x, z)) and wood(x, z) and all(math.hypot(x - a, z - b) > r + c + 11 for a, b, c in GRP): GRP.append((x, z, r))
def grove(x, z, m=0): return any(math.hypot(x - a, z - b) < c + m for a, b, c in GRP)
SH = []                                              # reed beds along the shore
for _ in range(20000):
    if len(SH) >= 15: break
    t = R.uniform(0, 360); q = rb(t) * math.sqrt(R.random()); x, z = pol(t, q)
    if -2.0 < ground(x, z) < .4 and not quay_at((x, z)) and math.hypot(x, z) > 110 and all(math.hypot(x - a, z - b) > 44 for a, b in SH): SH.append((x, z))
N = {}; N['umbrella'] = scatter(16, ['umb_a', 'umb_b', 'umb_b'], lambda x, z: wood(x, z) and rd(x, z) > 15 and clr(x, z, 6), 13, 'forest', .85, 1.15, .7); N['trees'] = scatter(150, ['cyp_a', 'cyp_a', 'cyp_b', 'pine_a', 'pine_b'], lambda x, z: wood(x, z) and grove(x, z), 4.6, 'forest', .8, 1.25); N['bamboo'] = scatter(22, ['bamboo'], lambda x, z: wood(x, z) and rd(x, z) < 42, 6, 'forest', .9, 1.2, .2); N['small'] = scatter(30, ['pine_c', 'cyp_b'], wood, 5, 'forest', .7, 1.0)
N['shrub'] = scatter(80, ['shrub'], lambda x, z: ground(x, z) > 3 and rd(x, z) > 8 and clr(x, z, -4) and grove(x, z, 4), 2.2, 'forest', .8, 1.35); N['fern'] = scatter(90, ['fern_'], lambda x, z: ground(x, z) > 3.5 and rd(x, z) > 6.5 and clr(x, z, -4) and grove(x, z, 5), 1.0, 'forest', .9, 1.5, .1); N['wood rocks'] = scatter(26, ['bould_a', 'bould_b', 'bould_c', 'bould_a'], lambda x, z: wood(x, z) and grove(x, z, 7) and not grove(x, z, -6), 4, 'forest', .7, 1.3, .9)
N['headland'] = scatter(16, ['bould_b', 'bould_a', 'bould_b'], lambda x, z: math.hypot(x - HEAD[0], z - HEAD[1]) < 74, 6, 'shore', .9, 1.6, 1.4); N['boulder'] = scatter(64, ['bould_a', 'bould_a', 'bould_c', 'bould_b'], lambda x, z: -6 < ground(x, z) < 4 and rd(x, z) > 13 and math.hypot(x - BEACH[0], z - BEACH[1]) > 60, 5, 'shore', .7, 1.3, .9); N['marsh'] = scatter(70, ['reeds'], lambda x, z: math.hypot(x - MARSH[0], z - MARSH[1]) < 84 and -2.6 < ground(x, z) < 1.2, 2, 'shore', sink=.2, tries=300); N['reeds'] = scatter(60, ['reeds'], lambda x, z: -2.4 < ground(x, z) < .6 and any(math.hypot(x - a, z - b) < 13 for a, b in SH), 1.5, 'shore', .85, 1.3, .2, 900); N['drift'] = scatter(12, ['drift_'], lambda x, z: .4 < ground(x, z) < 3.6 and rd(x, z) > 10, 6, 'shore', .8, 1.1, .25, 300)
# ---------------------------------------------------------------- edge: cliffs of different height, a second row, mountains, solid wall
W = []; nw = 96; RIM = [pol(360 * i / nw, rb(360 * i / nw)) for i in range(nw)]
for i in range(nw): (x0, z0), (x1, z1) = RIM[i], RIM[(i + 1) % nw]; W.append([round((x0 + x1) / 2, 2), round((z0 + z1) / 2, 2), round(math.dist((x0, z0), (x1, z1)) + 4, 2), round(math.degrees(math.atan2(-(z1 - z0), x1 - x0)), 3)])
a = 0.0; k = 0
while a < 360:
    q = rb(a); m = ('cliff_a', 'cliff_b', 'cliff_c', 'cliff_b', 'cliff_c')[k % 5]; s = R.choice((.66, .8, .95, 1.1, 1.32)) * R.uniform(.94, 1.06); p0, p1 = pol(a - 4, rb(a - 4)), pol(a + 4, rb(a + 4)); tx, tz = p1[0] - p0[0], p1[1] - p0[1]; l = math.hypot(tx, tz); ox, oz = tz / l, -tx / l; x, z = pol(a, q); hw = dict(cliff_a=74, cliff_b=62, cliff_c=82)[m] * s; dp = dict(cliff_a=40, cliff_b=36, cliff_c=42)[m] * s; put(m, x + ox * (dp * .80 + 1), z + oz * (dp * .80 + 1), face(-ox, -oz), R.uniform(-10, 0), s, a='edge'); a += math.degrees(hw * 1.22 / q); k += 1
for i in range(24): a = 360 * (i + .3) / 24; q = rb(a) + 118 + R.uniform(-6, 78); put(('cliff_b', 'cliff_a', 'cliff_c')[i % 3], *pol(a, q), face(*[-v for v in pol(a, 1)]) + R.uniform(-18, 18), -6, R.choice((1.15, 1.4, 1.75, 2.3)) * R.uniform(.92, 1.08), a='edge')
for i in range(12): a = 360 * (i + R.uniform(-.25, .25)) / 12; q = (880, 1040, 960)[i % 3] + R.uniform(-30, 30); put(('mount_a', 'mount_b', 'mount_c')[(i * 2 + i // 4) % 3], *pol(a, q), face(*[-v for v in pol(a, 1)]) + R.uniform(-18, 18), -10, R.uniform(.75, 1.2), a='far')
FALLS = [dict(a=a, w=w) for a, w in ((262, 24), (318, 18), (12, 22), (214, 16))]

if __name__ == '__main__':
    bad = []; F = [i for i in I if i['m'] in FOOT]
    for n_, a in enumerate(F):
        for b in F[n_ + 1:]:
            if {a['a'], b['a']} == {'pillar'} or abs(a['y'] - b['y']) > 14 and 'pillar' not in (a['a'], b['a']): continue
            if math.hypot(a['x'] - b['x'], a['z'] - b['z']) < 90 and hit(corners(a), corners(b)) and not (a['m'].startswith('pil') and a['s'] * 30 < math.hypot(a['x'] - b['x'], a['z'] - b['z']) - max(FOOT[b['m']]) * .8): bad.append(('OVERLAP', a['m'], a['x'], a['z'], b['m'], b['x'], b['z']))
    ex = list(EXIT) + [(x, z) for x in range(-640, 641, 12) for z in range(-460, 641, 12) if edge(x, z) > 2 and not quay_at((x, z)) and ground(x, z) >= -1]; worst = (0, 0, 0); wet = land_ = 0
    for x in range(-640, 641, 16):
        for z in range(-460, 641, 16):
            if edge(x, z) < 2: continue
            if quay_at((x, z)) or math.hypot(x, z) < 88 or ground(x, z) >= 0: land_ += 1; continue
            wet += 1; q = min(math.hypot(x - a, z - b) for a, b in ex); worst = max(worst, (round(q), x, z))
    cnt = {}
    for i in I: cnt[i['m']] = cnt.get(i['m'], 0) + 1
    json.dump(dict(items=I, quays={n: dict(y=y, p=[[round(v, 3) for v in p] for p in P]) for n, (y, P) in QUAY.items()}, open=OPEN, ways={n: dict(W=w['W'], s=w['s'], p=[[round(v, 3) for v in p] for p in WP[n]]) for n, w in WAYS.items()}, wall=W, falls=FALLS, road=ROAD, wroad=WROAD, swroad=SWROAD, clear=CLEAR, islets=ISLETS, marsh=MARSH, beach=BEACH, head=HEAD), open(D + '/plan.json', 'w'))
    H = sum(v for q, v in cnt.items() if q.startswith('house')); print('items', len(I), '| houses', H, '| towers', sum(v for q, v in cnt.items() if q.startswith('tower')), '| boats', nb, '| exits', len(EXIT), '| scatter', N); print('water', round(100 * wet / (wet + land_)), '% of the area | furthest from a way out', worst); print('NO ROOM', LOST); print('PROBLEMS', len(bad)); [print('  ', *b) for b in bad[:40]]
    from PIL import Image, ImageDraw
    S = 1700; q = S / 1300; cx, cz = -20, 100; im = Image.new('RGB', (S, S), (24, 34, 40)); d = ImageDraw.Draw(im); T = lambda x, z: (S / 2 + (x - cx) * q, S / 2 + (z - cz) * q); st = 5
    for x in range(-690, 660, st):
        for z in range(-560, 780, st):
            e = edge(x, z)
            if e < -3: continue
            h = ground(x, z); c = (46, 74, 86) if h < -6 else (62, 94, 102) if h < -1 else (112, 118, 112) if h < 1.4 else (142, 138, 120) if h < 3.8 else (78, 100, 78) if h < 9 else (96, 112, 92); a = T(x, z); d.rectangle([a[0], a[1], a[0] + st * q, a[1] + st * q], fill=c)
    for P in (ROAD, WROAD, SWROAD): d.line([T(*p) for p in P], fill=(168, 154, 126), width=10)
    for i in I:
        if i['a'] in ('edge',): f = dict(cliff_a=(74, 40), cliff_b=(62, 36), cliff_c=(82, 42))[i['m']]; a = math.radians(i['r']); u, v = f[0] * i['s'], f[1] * i['s']; d.polygon([T(i['x'] + u * math.cos(t) * math.cos(a) + v * math.sin(t) * math.sin(a), i['z'] - u * math.cos(t) * math.sin(a) + v * math.sin(t) * math.cos(a)) for t in [k * .449 for k in range(14)]], fill=(66, 74, 78), outline=(88, 98, 102))
        if i['a'] == 'pillar': k = dict(pil_a=(19, [(15, -7, 13), (-13, 9, 11)]), pil_b=(25, [(-20, -9, 17), (17, 13, 15), (4, -22, 12)]), pil_c=(14, [(-11, 7, 9.5)]))[i['m']]; a = math.radians(i['r']); [d.ellipse([*T(i['x'] + (-x * math.cos(a) + z * math.sin(a)) * i['s'] - r * i['s'], i['z'] + (x * math.sin(a) + z * math.cos(a)) * i['s'] - r * i['s']), *T(i['x'] + (-x * math.cos(a) + z * math.sin(a)) * i['s'] + r * i['s'], i['z'] + (x * math.sin(a) + z * math.cos(a)) * i['s'] + r * i['s'])], fill=(84 + 9 * j, 94 + 9 * j, 92 + 9 * j)) for j, (x, z, r) in enumerate([(0, 0, k[0])] + k[1])]
    for n, (y, P) in QUAY.items(): d.polygon([T(*p) for p in P], fill=(128, 138, 146) if y < 10 else (172, 176, 170) if y > 20 else (156, 164, 170), outline=(208, 212, 210))
    C = dict(octbase=90, hall=57); [d.ellipse([*T(i['x'] - C[i['m']], i['z'] - C[i['m']]), *T(i['x'] + C[i['m']], i['z'] + C[i['m']])], fill=(156, 164, 170) if i['m'] == 'octbase' else (70, 130, 124)) for i in I if i['m'] in C]
    for n, w in WAYS.items():
        for a, b in zip(WP[n], WP[n][1:]): h = min(1, a[2] / 40); d.polygon([T(*p) for p in strip(a, b, w['W'] / 2)], fill=(int(170 + 60 * h), int(160 + 60 * h), int(140 + 60 * h)))
    for i in I:
        if i['m'] in BL: a = math.radians(90 - i['r']); c, s = math.cos(a), math.sin(a); L = BL[i['m']] / 2; d.polygon([T(*p) for p in strip((i['x'] - c * L, i['z'] - s * L), (i['x'] + c * L, i['z'] + s * L), BW[i['m']] / 2)], fill=(190, 160, 120))
        elif i['m'] == 'pier': u = look(i['r']); d.polygon([T(*p) for p in strip((i['x'] - u[0] * 10, i['z'] - u[1] * 10), (i['x'] + u[0] * 10, i['z'] + u[1] * 10), 5)], fill=(176, 150, 112))
        elif i['m'] in FOOT and i['a'] != 'pillar': c = corners(i); d.polygon([T(*p) for p in c], fill=(104, 78, 62) if i['m'].startswith(('house', 'ware')) else (224, 196, 120) if i['m'].startswith('tower') else (70, 130, 124) if i['m'] in SOLID else (214, 92, 70) if i['m'] in ('qsteps', 'jetty') else (196, 176, 130)); (d.line([T(*c[0]), T(*c[1])], fill=(240, 220, 150), width=3) if i['m'] in SOLID else None)
        elif i['m'] in ('rowboat', 'fishboat'): u = look(i['r'] + 90); L = 7 if i['m'] == 'rowboat' else 13.5; d.line([T(i['x'] - u[0] * L, i['z'] - u[1] * L), T(i['x'] + u[0] * L, i['z'] + u[1] * L)], fill=(236, 232, 214), width=5)
        elif i['m'] == 'ladder': a = T(i['x'], i['z']); d.ellipse([a[0] - 4, a[1] - 4, a[0] + 4, a[1] + 4], fill=(214, 92, 70))
        elif i['m'] in BIG: a = T(i['x'], i['z']); r = dict(umb_a=25, umb_b=16, pine_a=9, pine_b=9, cyp_a=6, cyp_b=5, bamboo=6, shrub=3, pine_c=4).get(i['m'], 2) * i['s'] * q; g = (38, 66, 50) if r > 4 else (120, 128, 98); (d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], outline=g, width=3) if i['m'].startswith('umb') else d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], fill=g))
    [d.ellipse([*T(x - r, z - r), *T(x + r, z + r)], outline=(230, 220, 160), width=2) for x, z, r in CLEAR]; im.save(D + '/chk/_plan2.jpg', quality=88)
