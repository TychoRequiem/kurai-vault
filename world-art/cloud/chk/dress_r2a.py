"""everything that stands on the land: buildings, rim cliffs, far peaks, spires, trees, props, edge wall -> exp/build.json (read in Studio through pk.py)
python dress.py ; groups: B buildings, C cliffs, F far, T trees, U undergrowth, P props ; E edge walls ; K colliders and marks per kit piece"""
import json, math, random, os
import numpy as np, plan as P
D = P.D; R = random.Random(77); I = json.load(open(D + '/plan.json'))['items']; L0 = P.L0
drop = 0; H = [i for i in I if i['m'] in P.HOUSE]
for a, n in (('market', 1), ('east', 2), ('south', 1)):                      # 48 -> 44 houses, thin the longest rows
    for i in [i for i in H if i['a'] == a and i['m'] in ('rnd_a', 'box_a', 'rnd_b', 'box_c')][2::4][:n]: I.remove(i); H.remove(i)
P.I = I; out = {k: [] for k in 'BCFTUPY'}; R2 = random.Random(202); taken = [(82, -352, 42, 44), (15, -285, 56, 44), (305, -90, 40, 36), (236, -238, 5, 5)]                           # taken: (x, z, r, y)
def add(g, m, x, y, z, r=0, s=1.0, v=0): out[g].append([m, round(float(x), 2), round(float(y), 2), round(float(z), 2), round(r % 360, 1), round(s, 3), v])
for i in I: add('B', i['m'], i['x'], i['y'], i['z'], i['r'], 1.0, i.get('v', 0))
POL = [(P.corners(i, 0.0), i['y'], P.HT.get(i['m'], 20)) for i in I]
def pd(p, Q): d = P.sd(p, Q); return d                                          # > 0 inside
SEG = [(a, b, s['w'] / 2, s['y']) for s in P.STREET.values() for a, b in zip(s['S'][::2], (s['S'][2::2] + [s['S'][-1]]))]
def seg(p, a, b): dx, dz = b[0] - a[0], b[1] - a[1]; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dz) / (dx * dx + dz * dz + 1e-9))); return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dz)
def level(x, z): m = P.mesa_at(x, z, 0); return m[1] if m else None
def road(x, z, y): return min([seg((x, z), a, b) - w for a, b, w, h in SEG if abs(h - y) < 6] + [math.hypot(x - c[0], z - c[1]) - c[2] for c, h in P.DISC if abs(h - y) < 6] + [math.hypot(x - c[0], z - c[1]) - c[2] for c in (P.TRAIN, P.ORE, P.FIRE) if y < 20] + [999])
def ways(x, z, y, top): return min([seg((x, z), (a[0], a[2]), (b[0], b[2])) - w['w'] / 2 for w in P.WAYS.values() for a, b in zip(w['P'], w['P'][1:]) if min(a[1], b[1]) - (99 if w['k'] == 'stair' else 5) < y + top and max(a[1], b[1]) + 12 > y] + [999])
def legs(x, z): return min([math.hypot(x - (w['P'][0][0] + (w['P'][-1][0] - w['P'][0][0]) * t), z - (w['P'][0][2] + (w['P'][-1][2] - w['P'][0][2]) * t)) - 9 for w in P.WAYS.values() for t in w.get('legs', [])] + [99])
def free(x, z, r, y=None, top=20, rd=None, crown=0, own=True):
    """a round thing of radius r with crown radius `crown` fits here"""
    if y is None: y = level(x, z); y = L0 if y is None else y
    m = P.mesa_at(x, z, r + 2.2 if y > 20 else -r - 6)
    if (y > 20) != bool(m) or (m and abs(m[1] - y) > .1): return False
    if y < 20 and (P.water(x, z) > -(r + 3) or P.edge(x, z) < r + 4): return False
    if road(x, z, y) < (r + 1.5 if rd is None else rd): return False
    if ways(x, z, y, top) < max(r, crown) + 1 or (y < 20 and legs(x, z) < r): return False
    if own and any(abs(q[4] - y) < 6 and seg((x, z), q[:2], q[2:4]) < r + q[5] for q in DOOR): return False
    for Q, h, t in POL:
        if abs(h - y) < 6 or (h < y < h + t) or (y < h < y + top):
            if pd((x, z), Q) > -max(r + 1.5, crown): return False
    if own and any(abs(q[3] - y) < 30 and math.hypot(x - q[0], z - q[1]) < r + q[2] for q in taken): return False
    return True
def near(p, y):                                                                       # nearest paved point: (gap, axis point)
    B_ = [(seg(p, a, c) - w, a, c) for a, c, w, h in SEG if abs(h - y) < 6]; best = (999, None)
    if B_: d, a, c = min(B_); dx, dz = c[0] - a[0], c[1] - a[1]; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dz) / (dx * dx + dz * dz + 1e-9))); best = (d, (a[0] + t * dx, a[1] + t * dz))
    for c, h in P.DISC:
        d = math.hypot(p[0] - c[0], p[1] - c[1]) - c[2]
        if abs(h - y) < 6 and d < best[0]: best = (d, (c[0], c[1]))
    return best
DOOR = []                                                                               # door paths stay open and are painted on the ground
def door(p, y, w=2.6):
    d, q = near(p, y)
    if q is None or d < .5: return
    l = math.dist(p, q); f = (d + 1.5) / l; DOOR.append([round(v, 1) for v in (*p, p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, y, w)])
for i in I:
    a = math.radians(i['r']); f = (-math.sin(a), -math.cos(a)); dep = max((c[0] - i['x']) * f[0] + (c[1] - i['z']) * f[1] for c in P.corners(i, 0.0)); door((i['x'] + f[0] * dep, i['z'] + f[1] * dep), i['y'], 2.6 if i['m'] in P.HOUSE else 4)
G = lambda x, z, y=None: P.ground(x, z) if y is None or y < 20 else y
# ---------------------------------------------------------------- rim, far peaks, spires
W = dict(cliff_a=(176, 78, 152), cliff_b=(158, 74, 106), cliff_c=(191, 88, 191)); a = 217.0; k = 0; seq = ['cliff_a', 'cliff_b', 'cliff_c', 'cliff_b', 'cliff_a', 'cliff_c']
def rimcliff(a, m, s): r0 = P.rb(a); w, d, h = W[m]; deep = 11 if any(P.sd((math.cos(math.radians(a)) * (r0 + 4), math.sin(math.radians(a)) * (r0 + 4)), q['P']) > -4 for q in P.MESA.values()) else 4; r = r0 + deep + d * s * .5; add('C', m, r * math.cos(math.radians(a)), -8, r * math.sin(math.radians(a)), -(a - 90) if False else 90 - a, s)
while a < 360 + 146:
    m = seq[k % len(seq)]; s = {'cliff_a': .92, 'cliff_b': 1.16, 'cliff_c': .84}[m] * R.uniform(.92, 1.08) * (.86 if 50 < a % 360 < 140 else 1); w = W[m][0] * s; da = math.degrees(w * .58 / (P.rb(a) + 40)); mid = a + da / 2
    if not (78 < mid % 360 < 108): rimcliff(mid, m, s)
    a += da; k += 1
GS = P.STREET['gate']['S']; Gx = lambda z: float(np.interp(z, [p[1] for p in GS], [p[0] for p in GS]))      # the pass: rock faces on both sides of the road
for z, sd, m in ((386, -1, 'pass_a'), (436, -1, 'pass_b'), (485, -1, 'pass_a'), (388, 1, 'pass_b'), (437, 1, 'pass_a'), (484, 1, 'pass_b')):
    t = math.atan2(Gx(z + 12) - Gx(z - 12), 24); nx, nz = math.cos(t) * sd, -math.sin(t) * sd; o = 31; add('C', m, Gx(z) + nx * o, 0, z + nz * o, 90 - math.degrees(math.atan2(nz, nx)), 1.0)
for i, a_ in enumerate((157, 164.5, 176.5, 184, 191.5, 199, 206.5)): r_ = P.rb(a_) + 17; add('C', ('brink_a', 'brink_b')[i % 2], r_ * math.cos(math.radians(a_)), 2, r_ * math.sin(math.radians(a_)), 90 - a_, 1.0)
for m, x, z, s in (('mount_a', -930, -230, .8), ('mount_c', -960, 330, .8), ('mount_b', -700, -610, .85), ('mount_a', -600, 690, .72), ('mount_b', 120, -720, .82), ('mount_c', 620, -640, .8), ('mount_b', 950, -120, .8), ('mount_a', 860, 460, .82), ('mount_c', 300, 700, .75)): add('F', m, x, -52, z, R.uniform(0, 360), s)
SP = [('spire_b', -560, -150, 1.0), ('spire_a', -600, 40, .95), ('spire_c', -530, 215, 1.05), ('spire_b', -610, 300, .9), ('spire_a', -520, -330, 1.0), ('spire_c', -690, -60, 1.2), ('spire_b', -760, 160, 1.1), ('spire_c', -480, 380, 1.1)]
for m, x, z, s in SP: add('F', m, x, -56 if m != 'spire_c' else -48, z, R.uniform(0, 360), s)
for x, z, m, rr, hh in ((-560, -150, 'spire_b', 25, 40), (-600, 40, 'spire_a', 18, 22), (-610, 300, 'spire_b', 24, 34), (-520, -330, 'spire_a', 19, 26)):
    f = math.atan2(-z, -x); add('F', 'pod', x + (rr + 3) * math.cos(f), hh, z + (rr + 3) * math.sin(f), P.face(0, 0, math.cos(f), math.sin(f)), 1.0)
for x, z, s in ((-250, -190, .9), (-60, -330, .8), (330, 210, .85), (220, -160, .7), (-300, 255, .8), (100, 300, .7), (-30, -205, .6)):                    # a few pillars inside the valley as well
    for q in range(60):
        u, v = x + R.uniform(-q, q) * .8, z + R.uniform(-q, q) * .8
        if P.mesa_at(u, v, -20) is None and free(u, v, 15 * s, L0, 90, own=True): add('F', 'spire_c', u, L0 - 6, v, R.uniform(0, 360), s); taken.append((u, v, 15 * s, L0)); break
# ---------------------------------------------------------------- props along the streets
def along(n, step, off, side, t0=0.0, t1=1.0, ph=0.0):
    S = P.STREET[n]; Q = S['S']; c = [0]
    for p, q in zip(Q, Q[1:]): c.append(c[-1] + math.dist(p, q))
    s = c[-1] * t0 + ph
    while s < c[-1] * t1:
        i = next(i for i in range(len(Q) - 1) if c[i + 1] >= s); f = (s - c[i]) / (c[i + 1] - c[i] + 1e-9); x, z = Q[i][0] + (Q[i + 1][0] - Q[i][0]) * f, Q[i][1] + (Q[i + 1][1] - Q[i][1]) * f; dx, dz = Q[i + 1][0] - Q[i][0], Q[i + 1][1] - Q[i][1]; l = math.hypot(dx, dz); n_ = (-dz / l * side, dx / l * side); o = S['w'] / 2 + off
        yield x + n_[0] * o, z + n_[1] * o, x, z, S['y']; s += step
def prop(m, x, z, tx, tz, r, y=L0, rd=.4, top=12, dr=0, s=1.0, sink=0):
    if not free(x, z, r, y, top, rd=rd): return False
    add('P', m, x, G(x, z, y) - sink, z, P.face(x, z, tx, tz) + dr, s); taken.append((x, z, r, y)); return True
for n, sd in (('market', 1), ('market', -1), ('north', 1), ('north', -1), ('top', -1), ('gate', 1), ('gate', -1), ('se', 1), ('sw', 1), ('ne', 1), ('nw', 1)):
    for i, (x, z, tx, tz, y) in enumerate(along(n, 58, 1.7 if n in ('market', 'north', 'top', 'gate') else .3, sd, 0, .72 if n == 'gate' else 1, 14 if sd > 0 else 43)): prop('lampc', x, z, tx, tz, 1.4, y, rd=.1)
k = 0
for sd in (1, -1):                                                                    # stalls stand between the houses, with their back to the gap
    for x, z, tx, tz, y in along('market', 7, 4.6, sd, .02, .97, 3):
        if k < 11 and prop(('stall_a', 'stall_b', 'stall_c')[k % 3], x, z, tx, tz, 5.0, y, rd=.6): k += 1
print('stalls', k)
for n, sd, m, st, off, r in (('market', 1, 'bench_', 47, 2.4, 3.2), ('market', -1, 'planter', 53, 4.4, 3.8), ('north', 1, 'bench_', 61, 2.6, 3.2), ('north', -1, 'flowerbox', 52, 3.6, 6), ('top', -1, 'planter', 49, 4.6, 3.8), ('top', 1, 'flowerbox', 57, 3.8, 6), ('top', 1, 'bench_', 71, 2.6, 3.2), ('gate', 1, 'flowerbox', 31, 3.6, 6), ('gate', -1, 'flowerbox', 31, 3.6, 6), ('market', 1, 'pots', 67, 4, 2.6), ('market', -1, 'crates', 59, 4.5, 3.6), ('se', 1, 'cart', 88, 6, 5), ('se', -1, 'woodpile', 77, 5, 3.4), ('north', 1, 'barrels', 83, 4, 2.6), ('sw', 1, 'woodpile', 90, 5, 3.4), ('market', 1, 'sacks', 73, 4, 2.8), ('ne', 1, 'crates', 70, 5, 3.6), ('nw', 1, 'barrels', 60, 4, 2.6), ('top', 1, 'barrels', 95, 4, 2.6)):
    for x, z, tx, tz, y in along(n, st, off, sd, .03, .9 if n != 'gate' else .45, 21): prop(m, x, z, tx, tz, r, y)
for (cx, cz, cr), y, L in ((P.PLAZA, L0, [('banner', 40), ('banner', 140), ('banner', 205), ('banner', 335), ('bench_', 65), ('bench_', 115), ('planter', 20), ('planter', 160)]), (P.NSQ, L0, [('banner', 60), ('banner', 120), ('bench_', 225), ('bench_', 315), ('planter', 200), ('planter', 340)]), (P.SCHOOL, 28, [('banner', 60), ('banner', 300), ('bench_', 100), ('bench_', 250), ('planter', 20)]), (P.COURT, 44, [('banner', 60), ('banner', 120), ('banner', 20), ('banner', 160), ('planter', 45), ('planter', 135), ('lampc', 75), ('lampc', 105), ('lampc', 190), ('lampc', 350)]), (P.OUT, L0, [('bench_', 170), ('bench_', 200), ('lampc', 120), ('lampc', 250)])):
    for m, a in L:
        rr = cr - {'bench_': 3.4, 'planter': 5, 'banner': 3.4, 'lampc': 2}[m]; x, z = cx + rr * math.cos(math.radians(a)), cz + rr * math.sin(math.radians(a))
        if min([99] + [seg((x, z), p, q) - w for p, q, w, h in SEG if abs(h - y) < 6]) > 2.2 and ways(x, z, y, 12) > 2.5: add('P', m, x, y + (.15 if y == L0 or y > 20 else 0), z, P.face(x, z, cx, cz), 1.0); taken.append((x, z, 3.5, y))
        else: print('skip', m, a, cx)
def spot(m, x, z, r, tx, tz, y=L0, reach=26, **kw):
    for q in range(0, reach):
        for b in range(1 if q == 0 else 10):
            u, v = x + q * math.cos(b * .628), z + q * math.sin(b * .628)
            if prop(m, u, v, tx, tz, r, y, **kw): return u, v
    print('NO SPOT', m, x, z)
SPOT = {}
for n, m, x, z, r, tx, tz in (('kitchen', 'pavil', -232, 262 - 60, 0, 0, 0),): pass
SPOT['kitchen'] = spot('pavil', 232, 262, 12, 186, 206, rd=-40, reach=8); SPOT['craft'] = spot('pavil', 206, -226, 12, 232, -262, rd=11); SPOT['barber'] = spot('pavil', -140, 160, 12, -140, 190, rd=11.5); SPOT['mission'] = spot('pavil', -44, -146, 12, 12, -112, rd=12, reach=40); [door((SPOT[n_][0] + (q_[0] - SPOT[n_][0]) * .1, SPOT[n_][1] + (q_[1] - SPOT[n_][1]) * .1), L0, 3.5) for n_, q_ in (('barber', (-140, 190)),)]; DOOR.append([*SPOT['mission'], SPOT['mission'][0] + (12 - SPOT['mission'][0]) * .68, SPOT['mission'][1] + (-112 - SPOT['mission'][1]) * .68, L0, 5]); DOOR.append([*SPOT['craft'], 226, -250, L0, 3.5]); SPOT['ferry'] = None
spot('pavil', -262, 196, 12, -220, 200, rd=-60, reach=2) if False else None; spot('well', -40, 200, 4.5, -10, 235); spot('well', 316, 40, 4.5, 336, 40, 36); spot('shrine', -350, 150, 5, -352, 118); spot('shrine', 100, -232, 5, 160, -148); spot('notice', 22, 262, 3.4, -10, 235); spot('notice', -20, -140, 3.4, 12, -112); spot('oretools', 262, -286, 6, 232, -268, rd=-12); spot('oretools', 206, -282, 6, 232, -268, rd=-12)
[spot('tableout', 62 + q, 200 + p, 3.8, 62, 222) for q, p in ((-24, -6), (24, -10))]; [spot('sign_', x, z, 2, tx, tz) for x, z, tx, tz in ((8, 208, -10, 235), (112, 196, 122, 180), (-24, -96, 12, -112), (-190, 160, -188, 138))]; [spot('lstone', x, z, 2, tx, tz) for x, z, tx, tz in ((-366, 134, -352, 118), (-338, 136, -352, 118), (-6, 142, 0, 100), (98, 60, 60, 60), (-180, -40, -150, -96))]
FEN = [(232 + 27 * math.cos(math.radians(b)), 262 + 27 * math.sin(math.radians(b))) for b in (-14, 8, 30, 52, 74, 96, 118)]
def at(m, x, z, tx, tz, y=None): add('P', m, x, G(x, z) if y is None else y, z, P.face(x, z, tx, tz), 1.0); taken.append((x, z, 4, L0))
[at('fence', x, z, 232, 262) for x, z in FEN if free(x, z, 3, L0, 8, rd=-60)]; cx, cz = SPOT['craft']; [at('craftb', cx + 5.7 * math.cos(a), cz + 5.7 * math.sin(a), cx + 20 * math.cos(a), cz + 20 * math.sin(a), L0 + .33) for a in (math.radians(b - 335.8) for b in (0, 120, 240))]
cx, cz = SPOT['barber']; at('barberset', cx, cz, *near((cx, cz), L0)[1], L0 + .33)
[at('target', x, z, -250, 186) for x, z in ((-300, 172), (-306, 187), (-301, 203), (-289, 217))]; at('dummies', -252, 214, -262, 190); at('dummies', -246, 158, -262, 182); at('bench_', -270, 150, -270, 186)
# ---------------------------------------------------------------- trees: crowns stay clear of houses, paths under them stay open
TR = dict(cedar_a=(4, 12, 62), cedar_b=(3.4, 10, 48), cyp_a=(3, 7, 44), cyp_b=(2.4, 5, 29), pine_a=(2.6, 9, 33), pine_b=(2.6, 11, 24), pine_c=(1.8, 5, 17), umb_a=(4, 24, 50), umb_b=(3, 15, 33)); nt = 0
def tree(m, x, z, s=1.0, r=None):
    global nt
    a, c, h = TR[m]; y = level(x, z); y = L0 if y is None else y
    if not free(x, z, a * s, y, h * s, crown=c * s * .85): return False
    if any(abs(t[3] - y) < 20 and math.hypot(t[0] - x, t[1] - z) < (c * s + t[2]) * .72 for t in TT): return False
    add('T', m, x, G(x, z, y) - .3, z, R.uniform(0, 360) if r is None else r, s); taken.append((x, z, a * s, y)); TT.append((x, z, c * s, y)); nt += 1; return True
TT = []; [taken.append((*v, 22, L0)) for v in SPOT.values() if v]; add('P', 'spout', -97.5, 37.6, -262, 90, .8)
for x, z in ((-70, 262), (-46, 170), (46, -72), (-268, 230), (300, 90), (-318, -30), (60, 262), (-110, -40)): next((1 for q in range(40) if tree('umb_a' if q < 20 else 'umb_b', x + R.uniform(-q, q), z + R.uniform(-q, q), .9)), None)
n = 0
while n < 4200 and nt < 175:
    n += 1; a, r = R.uniform(0, 360), 430 * math.sqrt(R.random()); x, z = r * math.cos(math.radians(a)), r * math.sin(math.radians(a)); e = P.edge(x, z); y = level(x, z)
    if e < 6 and y is None: continue
    m = R.choice(('cedar_a', 'cedar_b', 'cyp_a', 'cedar_b', 'cyp_b')) if e < 60 and y is None else R.choice(('pine_a', 'pine_b', 'pine_c', 'cyp_b', 'pine_a', 'umb_b')); tree(m, x, z, R.uniform(.82, 1.12))
for mm, k_ in (('isle', 3), ('pine', 4), ('moon', 2), ('crane', 2), ('lordb', 5)):
    c = P.cen(mm); got = 0
    for q in range(300):
        if got < k_ and tree(R.choice(('pine_c', 'pine_a', 'pine_b')) if mm != 'isle' or got else 'pine_a', c[0] + R.uniform(-1, 1) * (17 if mm != 'lordb' else 50), c[1] + R.uniform(-1, 1) * (17 if mm != 'lordb' else 45), R.uniform(.7, .95)): got += 1
    print(mm, 'trees', got)
print('trees', nt)
# ---------------------------------------------------------------- undergrowth and stones
n = c = 0
while n < 5000 and c < 230:
    n += 1; a, r = R.uniform(0, 360), 425 * math.sqrt(R.random()); x, z = r * math.cos(math.radians(a)), r * math.sin(math.radians(a)); y = level(x, z); e = P.edge(x, z); y_ = L0 if y is None else y
    if y is None and e < 4: continue
    foot = y is None and P.mesa_at(x, z, -17) is not None; near_t = any(math.hypot(t[0] - x, t[1] - z) < 15 and abs(t[3] - y_) < 5 for t in TT)
    if not (foot or near_t or e < 26 and y is None or R.random() < .10): continue
    m = R.choice(('under_a', 'under_b', 'under_c', 'shrub', 'shrub', 'bould_a', 'bould_c', 'bould_b' if foot or e < 26 else 'shrub')); rr = dict(under_a=6, under_b=6, under_c=6, shrub=3.6, bould_a=4.5, bould_b=8, bould_c=2.4)[m]
    if free(x, z, rr, y_, 8): add('U', m, x, G(x, z, y_) - .25, z, R.uniform(0, 360), R.uniform(.8, 1.15)); taken.append((x, z, rr, y_)); c += 1
for q in range(700):                                                                  # shore: reeds and stones on the waterline
    x, z = R.uniform(-440, 330), R.uniform(-330, 140); w = P.water(x, z)
    if -3.4 < w < -.6 and len([1 for u in out['U'] if u[0] in ('reeds', 'bould_c')]) < 120 and ways(x, z, 0, 9) > 5 and P.edge(x, z) > 8 and not any(math.hypot(x - t[0], z - t[1]) < 4.5 for t in taken): m = 'reeds' if R.random() < .66 else R.choice(('bould_c', 'bould_a')); add('U', m, x, G(x, z) - .4, z, R.uniform(0, 360), R.uniform(.8, 1.2)); taken.append((x, z, 2.5, 0))
print('under', len(out['U']))
# ---------------------------------------------------------------- edge: tall invisible walls, closed ring with the pass pulled in
pts = []; S = P.STREET['gate']['S']; Sx = lambda z: np.interp(z, [p[1] for p in S], [p[0] for p in S])
for a in range(96, 96 + 356, 4):
    r = P.rb(a) + 4.5; x, z = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
    if any(P.sd((x, z), q['P']) > -12 for q in P.MESA.values()):                    # beside a terrace the wall stands on its parapet, so nobody drops into the gap behind it
        while any(P.sd((x, z), q['P']) > -12 for q in P.MESA.values()) and not any(P.sd((x, z), q['P']) > .3 for q in P.MESA.values()): r -= .5; x, z = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        while any(P.sd((x, z), q['P']) > .9 for q in P.MESA.values()): r += .5; x, z = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
    if abs(x - Sx(z)) > 15: pts.append((x, z))
s = [(float(Sx(z)) + 14, z) for z in range(400, 515, 19)] + [(-60 + 22.3 * math.cos(math.radians(b)), 538 + 20.3 * math.sin(math.radians(b))) for b in range(-48, 229, 23)] + [(float(Sx(z)) - 14, z) for z in range(514, 399, -19)]      # round the landing at the outer end
ring = pts + s; E = [[round(float(v), 2) for v in (*a, *b)] for a, b in zip(ring, ring[1:] + ring[:1])]; print('ring', len(E), 'longest', max(math.dist(e[:2], e[2:]) for e in E))
# ---------------------------------------------------------------- outer landing and clouds
add('P', 'passgate', -60.6, 0, 514, 0); [add('P', m, -60 + r_ * math.cos(math.radians(b)), 5.2, 538 + r_ * .92 * math.sin(math.radians(b)), P.face(-60 + math.cos(math.radians(b)), 538 + math.sin(math.radians(b)), -60, 538)) for m, r_, b in (('lampc', 19.4, 22), ('lampc', 19.4, 158), ('bench_', 18, -8), ('bench_', 18, 188), ('banner', 19, 48), ('banner', 19, 132))]
[add('T', m, x, y, z, 40 * i, s_) for i, (m, x, y, z, s_) in enumerate((('pine_a', -72, 16.6, 706, .8), ('pine_c', -44, 16.6, 694, .9), ('pine_b', -56, 16.4, 716, .8)))]; [add('P', 'lampc', x, 16.8, 682, 180) for x in (-68, -52)]
out['Y'] = [[*v, 0] for v in json.load(open(D + '/exp/sky_place.json'))] + [[f'sheet{i}{j}', 0, 0, 0, 0, 1.0, 0] for i in range(3) for j in range(2)]
# ---------------------------------------------------------------- colliders and marks per kit piece
K = {}
for f in ('homes', 'halls', 'props', 'trees'):
    p = f'{D}/exp/{f}.json'
    if os.path.exists(p):
        j = json.load(open(p)); [K.__setitem__(n, dict(c=[[round(v, 2) if isinstance(v, float) else v for v in c] for c in j['col'].get(n, [])], a=j['at'].get(n) or {})) for n in j['col']]
Z = [[round(float(v), 1) for c in P.corners(i, 2.4) for v in c] + [i['y']] for i in I] + [[round(v[k] + 11 * (math.cos, math.sin)[k](b * math.pi / 5), 1) for b in range(10) for k in (0, 1)] + [L0] for v in SPOT.values() if v]; print('doors', len(DOOR), SPOT)
json.dump(dict(**out, E=E, K=K, S=SPOT, W=DOOR, Z=Z), open(D + '/exp/build.json', 'w'), separators=(',', ':'))
from collections import Counter
print({g: len(v) for g, v in out.items()}, Counter(i['m'] for i in H), len(H))
from PIL import Image, ImageDraw
im = Image.open(D + '/chk/_plan.jpg'); d = ImageDraw.Draw(im); q = lambda x, z: ((x + 520) * 1.55, (z + 500) * 1.55)
for g, col in (('T', (20, 90, 30)), ('U', (90, 130, 60)), ('P', (200, 60, 160)), ('C', (60, 60, 60)), ('F', (40, 40, 120))):
    for m, x, y, z, *_ in out[g]: u, v = q(x, z); r = 9 if g == 'T' else 4; d.ellipse([u - r, v - r, u + r, v + r], outline=col, width=2)
for e in E: d.line([q(*e[:2]), q(*e[2:])], fill=(255, 0, 0), width=2)
im.save(D + '/chk/_dress.jpg', quality=85)
