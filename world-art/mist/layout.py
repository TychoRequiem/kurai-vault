"""Mist layout: writes layout.json (all placements) and _plan.jpg (map), and checks it offline.
x east, z south, y up, relative to the village centre at the water surface (world 6000, 300, 24000).
rot = turn round Y in degrees: 0 faces north (-z), 180 south, 90 west, 270 east. Streets at 6, hall deck 18."""
import json, math, os, random, sys
D = os.path.dirname(os.path.abspath(__file__)); R = random.Random(7); ST = 6.0
# quay blocks (x0, x1, z0, z1)
LAND = dict(plaza=(-70, 70, 204, 330), oq_ne=(-270, -164, -240, 70), oq_nw=(-385, -290, -150, 70), oq_sw=(-385, -290, 90, 170), oq_se=(-270, -164, 90, 170), harbour=(164, 330, -85, 85), yard=(90, 290, 105, 250), terrace=(-250, -90, 190, 320), isle=(-70, 70, -340, -204))
# half sizes (across the front, depth), measured on the ground incl. steps and awnings; front is the first value of the depth pair
FOOT = dict(house_a=(10.2, 17, 15.6), house_b=(9.4, 13, 11.5), house_c=(12.8, 17.4, 11.2), house_d=(13.8, 15.4, 13.8), house_e=(15.8, 13, 10.8), house_f=(15.8, 12.4, 10.2), ware=(19.8, 11.8, 11.8), tower_a=(13, 15, 13), tower_b=(10, 16, 10), shop=(15.8, 19.6, 13.8), tea=(21.8, 22, 15.8), clinic=(17.8, 19.4, 13.8), dojo=(33.2, 31, 31), smithy=(15.8, 12, 11.8), market=(24.4, 11.4, 11.4), boatshed=(22.4, 13.4, 13.4), hut=(7.8, 11, 6), landing=(9.2, 5.8, 5.8), gate=(29, 11, 13), planter=(3.8, 3.8, 3.8), well=(3.8, 3.4, 3.4), shrine=(3.8, 3.5, 3.5), lpost=(1.2, 1.2, 1.2), lstone=(1.8, 1.8, 1.8), laundry=(9.9, 2, 2), netrack=(8, 3, 3), fishrack=(5.4, 1, 1), crates=(3.4, 4, 2), barrels=(3, 3.4, 1.8), baskets=(3, 3, 1.8), cart=(5, 3.2, 3.2), bench_=(3.6, 1.1, 1.1), sign_=(3.6, 1, 1), coil=(2.6, 1.6, 1.6), bollard=(1.1, 1.1, 1.1), ltower=(10, 12, 10), pil_a=(25, 23, 23), pil_b=(34, 31, 31), pil_c=(18, 17, 17))
SOLID = {'house_a', 'house_b', 'house_c', 'house_d', 'house_e', 'house_f', 'ware', 'tower_a', 'tower_b', 'shop', 'tea', 'clinic', 'dojo', 'smithy', 'market', 'boatshed', 'hut', 'landing', 'gate', 'ltower'}
I = []
def corners(i, grow=0.0):
    f = FOOT[i['m']]; a = math.radians(i['r']); c, s = math.cos(a), math.sin(a); q = i['s']; w, fr, bk = f[0] * q + grow, f[1] * q + grow, f[2] * q + grow
    return [(i['x'] + u * c + v * s, i['z'] - u * s + v * c) for u, v in ((-w, -fr), (w, -fr), (w, bk), (-w, bk))]
def hit(A, B):
    for P, Q in ((A, B), (B, A)):
        for k in range(4):
            (x0, z0), (x1, z1) = P[k], P[(k + 1) % 4]; n = (z1 - z0, x0 - x1); a = [n[0] * x + n[1] * z for x, z in P]; b = [n[0] * x + n[1] * z for x, z in Q]
            if max(a) <= min(b) + 1e-6 or max(b) <= min(a) + 1e-6: return False
    return True
def put(m, x, z, rot=0, y=ST, s=1.0, area='', **kw): I.append(dict(m=m, x=round(x, 2), y=round(y, 2), z=round(z, 2), r=round(rot % 360, 1), s=round(s, 3), a=area, **kw)); return I[-1]
DIR = {0: (0, -1), 90: (-1, 0), 180: (0, 1), 270: (1, 0)}
def row(area, seq, rot, line, a, b, gap=None):
    """houses side by side with their fronts on `line`, from a to b along the street"""
    w = [2 * FOOT[m][0] for m in seq]; free = (b - a - sum(w)) / max(1, len(seq) - 1) if len(seq) > 1 else 0; assert free >= 1.2 or len(seq) == 1, (area, seq, 'row too full', round(free, 1)); free = min(free, gap or 7); u = a; dx, dz = DIR[rot]
    for m, ww in zip(seq, w):
        f = FOOT[m][1]; c = u + ww / 2; off = R.choice((0, 0, .8, 1.5)); x, z = (line - dx * (f + off), c) if dx else (c, line - dz * (f + off)); put(m, x, z, rot, area=area, t=R.randrange(4)); u += ww + free

# ---------- centre
put('octbase', 0, 0, 0, 0, area='hall'); put('hall', 0, 0, 180, 18, area='hall')          # dais to the south wall is behind you when you enter from the north; main door looks south
I[-1]['r'] = 0                                                                              # hall front (-z side of the kit) turned below
I[-1]['r'] = 180.0
for rot, n in ((180, 2), (0, 2), (90, 1), (270, 1)):
    dx, dz = DIR[rot]
    for i in range(n): c = 84 + 40 * i + 20; put('causeway', dx * c, dz * c, 90 if dx else 0, 0, area='causeway')
    c = 84 + 40 * n + 20; put('ramp', dx * c, dz * c, rot, 0, area='causeway')              # its low end is the kit front, away from the hall
# ---------- bridges over the 20 wide canals (they run along the kit Y axis)
for m, x, z, r in (('br_stone', -280, 0, 90), ('br_wood', -280, -110, 90), ('br_wood', -280, 128, 90), ('br_roof', -225, 80, 0), ('br_stone', -338, 80, 0), ('br_roof', 80, 228, 90), ('br_stone', -80, 262, 90), ('br_wood', -224, 180, 0), ('br_stone', 205, 95, 0), ('br_wood', 262, 95, 0)): put(m, x, z, r, 0, area='bridge')
for i in range(5): put('pier', -164 + 9.4 + 18.8 * i, -222, 90, 0, area='walkway')           # plank walk to the house island
for i in range(8): put('pier', 340 + 20 * i, 0, 90, 0, area='pier')
for dz in (-10, 0, 10): put('pier', 500, dz, 90, 0, area='pier')
put('landing', 500, -9.0, 180, 5.6, area='pier', why='ferry landing at the end of the long pier: travellers from the sea arrive here')
# ---------- old quarter
A = 'oq_ne'; put('clinic', -245, -33, 180, area=A, t=0)
row(A, ['house_e', 'house_b', 'house_f', 'house_a', 'house_c'], 90, -257, -236, -92, 9); row(A, ['house_b', 'house_f', 'house_a', 'house_d', 'house_c', 'house_e'], 90, -213, -200, -18, 7)
row(A, ['house_c', 'house_b'], 0, 17, -262, -208, 5); put('tower_b', -183, 44, 270, area=A)
A = 'oq_nw'; row(A, ['house_a', 'house_e', 'house_b', 'house_c'], 270, -303, -146, -16, 8); row(A, ['house_f', 'house_d', 'house_a', 'house_b', 'house_e'], 270, -345, -148, -6, 7); row(A, ['house_f', 'house_b'], 0, 17, -372, -312, 9)
A = 'oq_sw'; put('tower_a', -362, 148, 270, area=A); row(A, ['house_c', 'house_e'], 0, 118 + 14, -340, -292, 4) if False else None; put('house_c', -312, 152, 0, area=A, t=1); put('shrine', -318, 108, 180, area=A); put('house_b', -372, 108, 270, area=A, t=2)
A = 'oq_se'; put('house_a', -251.6, 152.2, 0, area=A, t=2); put('house_e', -190, 148.6, 0, area=A, t=0); put('well', -196, 108, 0, area=A)
# ---------- harbour
A = 'harbour'; put('tea', 212, -62, 180, area=A); put('shop', 282, -63, 180, area=A); put('market', 246, 58, 0, area=A); put('tower_a', 311, 62, 90, area=A); put('house_c', 184, 64, 0, area=A, t=2)
# ---------- craft yard
A = 'yard'; put('smithy', 124, 136, 180, area=A); put('boatshed', 246, 222, 90, area=A); put('ware', 182, 232, 0, area=A, t=0); put('ware', 262, 150, 90, area=A, t=2); put('house_d', 116, 188, 90, area=A, t=1); put('tower_b', 277, 185, 90, area=A); put('house_f', 178, 138, 180, area=A, t=3)
# ---------- training terrace, plaza, island
A = 'terrace'; put('dojo', -168, 264, 0, area=A); put('shrine', -106, 306, 0, area=A)
A = 'plaza'; put('gate', 0, 316, 180, area=A); put('house_e', -50, 226, 270, area=A, t=1); put('house_a', -48, 292, 270, area=A, t=0); put('house_c', 48, 292, 90, area=A, t=3); put('house_b', 54, 252, 90, area=A, t=0); put('house_d', 50, 214 + 6, 90, area=A, t=2) if False else None; put('well', -28, 258, 0, area=A)
A = 'isle'; row(A, ['house_e', 'house_a', 'house_b'], 270, -36.5, -300, -214, 7); row(A, ['house_b', 'house_c', 'house_f'], 90, 38, -300, -210, 7); row(A, ['house_a', 'house_d', 'house_c'], 180, -304, -44, 40, 6); put('well', 0, -262, 0, area=A); put('tower_a', -56, -326, 180, area=A) if False else None; put('tower_b', 58, -326, 90, area=A)
# ---------- rock pillars in the water
for m, x, z, r, s in (('pil_c', -88, 142, 40, 1.0), ('pil_a', -112, -140, 200, 1.0), ('pil_b', 128, -168, 90, 1.0), ('pil_b', 415, -205, 10, 1.1), ('pil_a', 432, 148, 300, 1.15), ('pil_c', 356, 238, 120, 1.0), ('pil_b', -150, -420, 250, 1.05), ('pil_a', 118, -452, 70, 1.2), ('pil_c', -350, -236, 330, 1.1), ('pil_c', 300, -330, 20, 1.2)): put(m, x, z, r, 0, s, area='pillar')
for x, z in ((522, 118), (-440, -470)): pass
put('ltower', 474, 44, 180, 5.0, area='outside', why='harbour light on its own rock, marks the pier in fog'); put('hut', -452, -112, 270, 5.2, area='outside', why="fisher's hut with net racks on the west shore, end of the bridge path"); put('shrine', 40, 452, 90, 7, area='outside', why='small shrine beside the forest road')

# ---------- ground: height of the natural land above the water
import numpy as np
rx, rz, cz0 = 610.0, 620.0, 10.0
_g = np.random.default_rng(3).random((64, 64))
def noise(x, z, f): u, v = x * f + 11.3, z * f + 7.7; i, j = math.floor(u), math.floor(v); a, b = u - i, v - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); g = lambda p, q: _g[p % 64, q % 64]; return (g(i, j) * (1 - a) + g(i + 1, j) * a) * (1 - b) + (g(i, j + 1) * (1 - a) + g(i + 1, j + 1) * a) * b
def edge(x, z):      # studs inside the boundary
    q = math.hypot(x / rx, (z - cz0) / rz); return (1 - q) * (rx + rz) / 2 * 1.0
def smooth(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
ROAD = [(0, 326), (-8, 372), (-26, 418), (4, 470), (22, 520), (0, 590)]; WROAD = [(-385, 0), (-415, -4), (-446, -40), (-438, -84), (-432, -112)]; SWROAD = [(-446, -40), (-478, 60), (-440, 190), (-356, 330), (-190, 430), (-26, 418)]
def dline(P, x, z):
    b = 1e9
    for (x0, z0), (x1, z1) in zip(P, P[1:]): L = (x1 - x0) ** 2 + (z1 - z0) ** 2; t = max(0, min(1, ((x - x0) * (x1 - x0) + (z - z0) * (z1 - z0)) / L)); b = min(b, math.hypot(x - x0 - t * (x1 - x0), z - z0 - t * (z1 - z0)))
    return b
CLEAR = [(-100, 480, 46), (130, 440, 44), (-300, 420, 40), (-500, 110, 40), (-490, -200, 36)]      # open fighting ground
ISLETS = [(474, 44, 26, 5.5), (330, -430, 34, 7), (-300, -430, 40, 8), (380, 360, 38, 7), (190, -330, 20, 5), (20, -540, 34, 6), (520, -120, 24, 5)]
def shore(x, z):     # signed distance-like: > 0 is land
    n = (noise(x, z, .018) - .5) * 46 + (noise(x, z, .06) - .5) * 14; s = z - 352 + n; w = -428 - x + n; s -= max(0, x - 300) * .9; a = max(s, w); return min(a, 1e9)
def ground(x, z):
    e = edge(x, z); h = -16 + 2.5 * noise(x, z, .03); l = shore(x, z)
    if dline(ROAD, x, z) < 22 and z > 322: l = max(l, 26 - dline(ROAD, x, z))
    if dline(SWROAD, x, z) < 22: l = max(l, 26 - dline(SWROAD, x, z))
    if dline(WROAD, x, z) < 22 and x < -384: l = max(l, 24 - dline(WROAD, x, z))
    top = 6 + 5 * smooth((l - 30) / 90) * noise(x, z, .02) + 2.2 * (noise(x, z, .05) - .5) * smooth((l - 20) / 40); land = -16 + (top + 16) * smooth((l + 26) / 40); h = max(h, land)
    for ix, iz, r, t in ISLETS: q = math.hypot(x - ix, z - iz) + (noise(x, z, .07) - .5) * 14; h = max(h, -16 + (t + 16) * smooth((r + 16 - q) / 34))
    h = max(h, -16 + (20 + 2 * noise(x, z, .05)) * smooth((44 - e) / 40))                      # walkable beach all along the edge
    d = min(dline(ROAD, x, z), dline(WROAD, x, z), dline(SWROAD, x, z)); f = 6.0
    if d < 20 and l > 4: h = h + (f - h) * smooth((20 - d) / 12)
    for cx, c_, r in CLEAR: q = math.hypot(x - cx, z - c_); h = h + (6.4 - h) * smooth((r + 14 - q) / 14) if q < r + 14 and l > 10 else h
    for x0, x1, z0, z1 in LAND.values():     # nothing pokes through the quays; the sea bed stays low in front of them
        qx, qz = max(x0 - x, 0, x - x1), max(z0 - z, 0, z - z1); q = math.hypot(qx, qz);
        if q == 0: h = min(h, -4)
    return h
def free(x, z, r, all_=True):
    for i in I:
        if i['m'] in ('causeway', 'octbase', 'hall', 'ramp'): q = 95 if i['m'] in ('octbase', 'hall') else 24
        else: f = FOOT.get(i['m']); q = max(f) * i['s'] if f else BIG.get(i['m'], 2.0) * i['s'] * .5
        if math.hypot(i['x'] - x, i['z'] - z) < q + r: return False
    return True
BIG = dict(pine_a=3, pine_b=3, pine_c=2, cyp_a=5, cyp_b=4, shrub=3, reeds=2, fern_=1, bould_a=8, bould_b=13, bould_c=4, br_stone=30, br_wood=26, br_roof=28, pier=20, rowboat=14, fishboat=26, drift_=8, mount_a=0, mount_b=0, mount_c=0)
inq = lambda x, z, m=0: any(x0 - m < x < x1 + m and z0 - m < z < z1 + m for x0, x1, z0, z1 in LAND.values())
# ---------- quay furniture: kerbs, stairs, ladders, bollards, lamps
OPEN = []      # stretches of quay edge that must stay open (side, position, half width)
def gap(x, z):
    for i in I:
        m = i['m']
        if m in ('br_stone', 'br_wood', 'br_roof'):
            L = {'br_stone': 17, 'br_wood': 14, 'br_roof': 15}[m]; w = {'br_stone': 7.6, 'br_wood': 6, 'br_roof': 7.6}[m]; a = i['r'] in (90, 270); dx, dz = abs(x - i['x']), abs(z - i['z']);
            if (dx < L and dz < w) if a else (dz < L and dx < w): return True
        if m == 'pier' and abs(x - i['x']) < 12.5 and abs(z - i['z']) < 6.4: return True
        if m == 'ramp' and math.hypot(x - i['x'], z - i['z']) < 24 and (abs(x - i['x']) < 13.4 if i['r'] in (0, 180) else abs(z - i['z']) < 13.4): return True
    if 316 < z < 340 and abs(x) < 21: return True
    if -386.5 < x < -383 and abs(z) < 11: return True
    return False
STEPS = [('plaza', 'w', 222), ('plaza', 'e', 296), ('oq_ne', 'w', -60), ('oq_ne', 'w', -170), ('oq_ne', 'e', -80), ('oq_ne', 'e', 28), ('oq_ne', 'n', -190), ('oq_nw', 'e', -40), ('oq_nw', 'n', -330), ('oq_nw', 'w', -90), ('oq_sw', 's', -312), ('oq_sw', 'e', 104), ('oq_se', 'e', 104), ('oq_se', 's', -245), ('harbour', 'e', -50), ('harbour', 'e', 40), ('harbour', 'w', -50), ('harbour', 's', 180), ('harbour', 'n', 250), ('yard', 'w', 170), ('yard', 'e', 180), ('yard', 'n', 140), ('yard', 's', 130), ('terrace', 'n', -120), ('terrace', 's', -230), ('terrace', 'w', 240), ('isle', 'w', -280), ('isle', 'e', -250), ('isle', 'n', 20), ('isle', 's', 45)]
SIDE = dict(n=(0, 'z0'), s=(180, 'z1'), w=(90, 'x0'), e=(270, 'x1'))
stp = []
for q, sd, u in STEPS:
    x0, x1, z0, z1 = LAND[q]; rot = SIDE[sd][0]; lo, hi = ((x0, x1) if sd in 'ns' else (z0, z1)); done = False; dx, dz = DIR[rot]
    for o in sorted(range(-120, 121, 2), key=abs):
        v = u + o
        if not lo + 9 < v < hi - 9: continue
        x, z = {'n': (v, z0), 's': (v, z1), 'w': (x0, v), 'e': (x1, v)}[sd]; ix, iz = x - dx * 5, z - dz * 5; sq = [(ix - 3, iz - 3), (ix + 3, iz - 3), (ix + 3, iz + 3), (ix - 3, iz + 3)]
        if any(gap(*p) for p in ((x, z), (x + 8 * dz, z + 8 * dx), (x - 8 * dz, z - 8 * dx))) or any(math.hypot(x - a, z - b) < 24 for a, b in stp) or any(i['m'] in FOOT and hit(corners(i, 2.0), sq) for i in I): continue
        put('qsteps', x, z, rot, 0, area=q); stp.append((x, z)); done = True; break
    if not done: print('no room for a stair:', q, sd, u)
kerb = []; lad = 0
for q, (x0, x1, z0, z1) in LAND.items():
    for sd in 'nswe':
        a, b = (x0, x1) if sd in 'ns' else (z0, z1); P = lambda u: {'n': (u, z0), 's': (u, z1), 'w': (x0, u), 'e': (x1, u)}[sd]; run = []; u = a + 1
        blocked = lambda u: gap(*P(u)) or any(math.hypot(P(u)[0] - x, P(u)[1] - z) < 5.4 for x, z in stp) or (q == 'yard' and sd == 's' and 238 < u < 254 + 4)
        while u <= b:
            if not blocked(u): run.append(u)
            if (blocked(u) or u + 1 > b) and run:
                s, e = run[0] - 1, run[-1] + 1; n = max(1, math.ceil((e - s) / 20 - .001)); L = (e - s) / n
                for i in range(n): x, z = P(s + L * (i + .5)); kerb.append(dict(m='kerb', x=round(x, 2), y=ST, z=round(z, 2), r=float(SIDE[sd][0]), s=1.0, sx=round(L / 20, 4), a=q))
                m = max(0, int((e - s) // 70))
                for i in range(m): x, z = P(s + (e - s) * (i + .5) / m + 3); put('ladder', x, z, SIDE[sd][0], 0, area=q) if not blocked(s + (e - s) * (i + .5) / m + 3) else None
                for i in range(int((e - s) // 24)):
                    uu = s + 12 + 24 * i; x, z = P(uu); dx, dz = DIR[SIDE[sd][0]]; bx, bz = x - dx * 4.0, z - dz * 4.0
                    if all(math.hypot(bx - j['x'], bz - j['z']) > max(FOOT.get(j['m'], (3,))) + 1.4 for j in I if j['m'] in FOOT) and not any(hit(corners(j, .8), [(bx - 1.3, bz - 1.3), (bx + 1.3, bz - 1.3), (bx + 1.3, bz + 1.3), (bx - 1.3, bz + 1.3)]) for j in I if j['m'] in FOOT) and R.random() < .75: put('bollard' if i % 2 else 'lpost', bx, bz, SIDE[sd][0] if i % 2 else (SIDE[sd][0] + 180), area=q) if all(math.hypot(bx - j['x'], bz - j['z']) > 9 for j in I if j['m'] == 'lpost') else None
                run = []
            u += 1
I += kerb
# ---------- street life, by hand
P_ = [('laundry', -222.5, -118, 0), ('laundry', -222.5, -62, 0), ('laundry', -334, -92, 0), ('laundry', -334, -38, 0), ('crates', -262, -122, 90), ('barrels', -178, -44, 0), ('baskets', -176, -100, 30), ('cart', -180, -142, 100), ('bench_', -174, -20, 270), ('bench_', -174, 20, 270), ('lstone', -190, -14, 0), ('lstone', -190, 14, 0), ('planter', -176, -178, 0), ('planter', -176, -66, 0), ('netrack', -372, -120, 90), ('netrack', -374, 40, 90), ('fishrack', -374, 4 + 14, 90), ('crates', -375, -60, 0), ('coil', -379, -40, 0), ('bench_', -296, 26, 90), ('barrels', -298, 60, 0), ('lstone', -350, 104, 0), ('bench_', -336, 120, 0), ('planter', -300, 120, 0), ('sign_', -300, 14, 0), ('cart', -240, 104, 20), ('planter', -172, 160, 0), ('bench_', -186, 118, 0), ('crates', -262, 104, 0),
      ('cart', 306, 28, 20), ('crates', 208, 72, 10), ('crates', 286, 70, 60), ('barrels', 278, 48, 0), ('baskets', 214, 44, 0), ('baskets', 274, 66, 40), ('fishrack', 318, -30, 90), ('fishrack', 318, -16, 90), ('netrack', 316, 26 + 8, 90) if False else ('coil', 322, 18, 0), ('planter', 246, -36, 0), ('planter', 180, -34, 0), ('planter', 180, 34, 0), ('planter', 246, 24, 0), ('bench_', 232, -34, 180), ('bench_', 260, -34, 180), ('bench_', 214, 0, 90), ('sign_', 172, -22, 0), ('lstone', 176, -17, 0), ('lstone', 176, 17, 0), ('coil', 324, -8, 40), ('barrels', 306, -46, 0),
      ('netrack', 150, 168, 0), ('netrack', 150, 182, 0), ('fishrack', 212, 172, 0), ('fishrack', 212, 180, 0), ('crates', 206, 214, 0), ('barrels', 142, 150, 0), ('coil', 220, 196, 0), ('cart', 200, 192, 200), ('baskets', 222, 154, 0), ('crates', 240, 170, 80), ('lpost', 170, 190, 0), ('lpost', 218, 128, 180), ('planter', 100, 118, 0) if False else ('barrels', 150, 122, 0),
      ('lstone', -190, 222, 0), ('lstone', -146, 222, 0), ('bench_', -240, 210, 0), ('bench_', -100, 240, 90), ('planter', -240, 300, 0), ('planter', -104, 206, 0), ('sign_', -98, 276, 90), ('barrels', -238, 262, 0),
      ('planter', -24, 222, 0), ('planter', 24, 222, 0), ('planter', 24, 262, 0), ('bench_', -14, 262, 270) if False else ('bench_', 24, 272, 90), ('bench_', -30, 270, 270), ('lstone', -17, 304, 0), ('lstone', 17, 304, 0), ('cart', 26, 238, 60), ('sign_', -20, 212, 0), ('crates', 60, 272, 0), ('barrels', -60, 262, 0),
      ('planter', -18, -262, 0), ('planter', 18, -262, 0), ('bench_', 0, -252, 180), ('bench_', 0, -272, 0), ('laundry', -52 + 4, -330, 0), ('crates', 60, -212, 0), ('baskets', -60, -212, 0), ('lstone', -17, -212, 0), ('lstone', 17, -212, 0), ('barrels', 26, -238, 0)]
P_ = [p for p in P_ if p[0] != 'laundry'] + [('laundry', -176, -118, 90), ('laundry', -174, -206, 90), ('laundry', -296, -134, 90), ('laundry', -20, -234, 0), ('laundry', -240, 232, 90)]
WAY = []
for i in I:
    a = math.radians(i['r']); q = {'br_stone': 22, 'br_wood': 19, 'br_roof': 20, 'ramp': 27, 'qsteps': -5}.get(i['m'])
    if q: WAY += [(i['x'] - s_ * math.sin(a) * q, i['z'] - s_ * math.cos(a) * q) for s_ in ((1, -1) if i['m'].startswith('br') else (1,))]
def clear_(m, x, z, r_):
    t = dict(m=m, x=x, z=z, r=r_, s=1.0); c = corners(t, .5); L = [q for q in LAND.values() if q[0] <= x <= q[1] and q[2] <= z <= q[3]]
    if not L or max(max(L[0][0] - a, a - L[0][1], L[0][2] - b, b - L[0][3]) for a, b in c) > -2.6: return False
    if any(hit(corners(t, 2.4), [(a - 2, b - 2), (a + 2, b - 2), (a + 2, b + 2), (a - 2, b + 2)]) for a, b in WAY): return False
    return not any(j['m'] in FOOT and math.hypot(j['x'] - x, j['z'] - z) < 70 and hit(c, corners(j, .3)) for j in I)
for m, x, z, r in P_:
    for o in sorted(((a, b) for a in range(-26, 27, 2) for b in range(-26, 27, 2)), key=lambda p: math.hypot(*p)):
        if clear_(m, x + o[0], z + o[1], r): put(m, x + o[0], z + o[1], r, area='life'); break
    else: print('no room for', m, x, z)
for i in [i for i in I if i['m'] == 'planter']: put('pine_c', i['x'], i['z'], R.uniform(0, 360), ST + 2.6, R.uniform(.92, 1.12), area=i['a'], on='planter')
for m, x, z, r in (('rowboat', 152, -40, 10), ('rowboat', -276, -36, 92), ('rowboat', -284, -76, 88), ('rowboat', -283, 40, 90), ('rowboat', -252, 77, 2), ('rowboat', 340, 60, 95), ('fishboat', 372, 14.5, 0), ('fishboat', 420, -15, 180), ('fishboat', 340, -58, 90), ('rowboat', 444, 9.6, 0), ('rowboat', 80, 270, 90), ('rowboat', -84, 224, 90), ('fishboat', 304, 214, 90), ('rowboat', -120, -232.6, 0), ('rowboat', 76, -276, 88), ('rowboat', -408, 30, 80), ('fishboat', 215, 266, 3)): put(m, x, z, r, 0, area='boats')
# ---------- forest
def scatter(n, models, test, r, area, tries=60, smin=.85, smax=1.18, sink=.5):
    c = 0
    for _ in range(n * tries):
        if c >= n: break
        a = R.uniform(0, 2 * math.pi); q = math.sqrt(R.random()); x, z = q * rx * math.cos(a), cz0 + q * rz * math.sin(a)
        if not test(x, z) or inq(x, z, 5) or not free(x, z, r): continue
        put(R.choice(models), x, z, R.uniform(0, 360), ground(x, z) - sink, R.uniform(smin, smax), area=area); c += 1
    return c
slope = lambda x, z: max(abs(ground(x + 3, z) - ground(x - 3, z)), abs(ground(x, z + 3) - ground(x, z - 3))) / 6
rd = lambda x, z: min(dline(ROAD, x, z), dline(WROAD, x, z), dline(SWROAD, x, z)); clr = lambda x, z, m=0: all(math.hypot(x - a, z - b) > c + m for a, b, c in CLEAR)
wood = lambda x, z: ground(x, z) > 4.6 and edge(x, z) > 6 and rd(x, z) > 11 and clr(x, z) and slope(x, z) < .55
N = {}
N['trees'] = scatter(190, ['cyp_a', 'cyp_a', 'cyp_b', 'pine_a', 'pine_a', 'pine_b'], wood, 7.5, 'forest'); N['small'] = scatter(46, ['pine_c', 'cyp_b'], wood, 5, 'forest', smin=.7, smax=1.0); N['shrub'] = scatter(80, ['shrub'], lambda x, z: ground(x, z) > 3 and rd(x, z) > 8 and clr(x, z, -6), 2.4, 'forest'); N['fern'] = scatter(110, ['fern_'], lambda x, z: ground(x, z) > 3.5 and rd(x, z) > 6.5 and clr(x, z, -8), 1.4, 'forest', sink=.1)
N['boulder'] = scatter(70, ['bould_a', 'bould_a', 'bould_c', 'bould_b'], lambda x, z: ground(x, z) > -5 and rd(x, z) > 13 and clr(x, z, 2), 5, 'shore', smin=.7, smax=1.25, sink=.9); N['reeds'] = scatter(110, ['reeds'], lambda x, z: -2.4 < ground(x, z) < .6, 2.2, 'shore', sink=.2, tries=400); N['drift'] = scatter(14, ['drift_'], lambda x, z: .4 < ground(x, z) < 3.4 and rd(x, z) > 10, 6, 'shore', tries=400, sink=.25, smin=.8)
# ---------- edge: cliffs in two rows, mountains behind, solid wall
n = 40
for i in range(n):
    a = 2 * math.pi * (i + .5) / n; m = ('cliff_a', 'cliff_b', 'cliff_c')[(i * 7 + i // 3) % 3]; o = 34 + R.uniform(-2, 4); nx, nz = math.cos(a) / rx, math.sin(a) / rz; l = math.hypot(nx, nz); x, z = rx * math.cos(a) + nx / l * o, cz0 + rz * math.sin(a) + nz / l * o; gate_ = abs(x) < 60 and z > 0; put(m, x, z, 90 - math.degrees(math.atan2(nz, nx)), R.uniform(-3, 0), R.uniform(.96, 1.12), area='edge')
for i in range(26): a = 2 * math.pi * (i + .2) / 26; put(('cliff_b', 'cliff_a')[i % 2], (rx + 118) * math.cos(a), cz0 + (rz + 118) * math.sin(a), 90 - math.degrees(a), -4, R.uniform(1.55, 1.95), area='edge')
for i in range(11): a = 2 * math.pi * (i + R.uniform(-.2, .2)) / 11; q = 1010 + 90 * (i % 2); put(('mount_a', 'mount_b', 'mount_c')[i % 3], q * math.cos(a), cz0 + q * math.sin(a), 90 - math.degrees(a) + R.uniform(-14, 14), -10, R.uniform(.9, 1.15), area='far')
W = []; nw = 80
for i in range(nw): a0, a1 = 2 * math.pi * i / nw, 2 * math.pi * (i + 1) / nw; x0, z0, x1, z1 = rx * math.cos(a0), cz0 + rz * math.sin(a0), rx * math.cos(a1), cz0 + rz * math.sin(a1); W.append([round((x0 + x1) / 2, 2), round((z0 + z1) / 2, 2), round(math.hypot(x1 - x0, z1 - z0) + 3, 2), round(math.degrees(math.atan2(-(z1 - z0), x1 - x0)), 3)])
FALLS = [dict(a=a, w=w) for a, w in ((-92, 26), (-38, 18), (14, 22), (-150, 20))]

# ---------- checks
if __name__ == '__main__':
    bad = []; F = [i for i in I if i['m'] in FOOT and i['a'] != 'pillar']
    for n_, a in enumerate(F):
        for b in F[n_ + 1:]:
            if math.hypot(a['x'] - b['x'], a['z'] - b['z']) < 80 and hit(corners(a), corners(b)): bad.append(('OVERLAP', a['m'], a['x'], a['z'], b['m'], b['x'], b['z']))
        if a['a'] in LAND or a['a'] == 'life':
            q = [L for L in LAND.values() if L[0] <= a['x'] <= L[1] and L[2] <= a['z'] <= L[3]]
            if not q: bad.append(('IN WATER', a['m'], a['x'], a['z'])); continue
            L = q[0]; over = max(max(L[0] - x, x - L[1], L[2] - z, z - L[3]) for x, z in corners(a))
            if over > .3 and a['m'] != 'gate': bad.append(('OVER EDGE', a['m'], a['x'], a['z'], round(over, 1)))
    for i in I:      # bridge heads, stairs and causeway feet stay clear
        if i['m'] in ('br_stone', 'br_wood', 'br_roof', 'qsteps', 'ramp'):
            a = math.radians(i['r']); d = {'br_stone': 22, 'br_wood': 19, 'br_roof': 20, 'ramp': 27}.get(i['m'])
            for s in ((1, -1) if i['m'].startswith('br') else (1,)):
                x, z = (i['x'] + math.sin(a) * 5, i['z'] + math.cos(a) * 5) if d is None else (i['x'] - s * math.sin(a) * d, i['z'] - s * math.cos(a) * d)
                for b in F:
                    c = corners(b, 2.0); sq = [(x - 2, z - 2), (x + 2, z - 2), (x + 2, z + 2), (x - 2, z + 2)]
                    if hit(c, sq): bad.append(('BLOCKED WAY', i['m'], i['x'], i['z'], b['m'], b['x'], b['z']))
    far = 0      # from any water cell: how far to a way out
    ex = [(i['x'], i['z']) for i in I if i['m'] in ('qsteps', 'ladder')]; worst = (0, 0, 0); M = 0
    for x in range(-600, 601, 12):
        for z in range(-600, 621, 12):
            if edge(x, z) < 2 or inq(x, z): continue
            if ground(x, z) >= -1: ex.append((x, z))
    for x in range(-600, 601, 20):
        for z in range(-600, 621, 20):
            if edge(x, z) < 2 or inq(x, z) or ground(x, z) >= 0 or math.hypot(x, z) < 93: continue
            q = min(math.hypot(x - a, z - b) for a, b in ex)
            if q > worst[0]: worst = (round(q), x, z)
    cnt = {}
    for i in I: cnt[i['m']] = cnt.get(i['m'], 0) + 1
    json.dump(dict(items=I, land=LAND, wall=W, falls=FALLS, rx=rx, rz=rz, cz=cz0, road=ROAD, wroad=WROAD, swroad=SWROAD, clear=CLEAR), open(D + '/layout.json', 'w'))
    print('items', len(I), '| kerbs', len(kerb), '| scatter', N, '| water exit worst', worst); print({k: v for k, v in sorted(cnt.items())}); print('PROBLEMS', len(bad)); [print('  ', *b) for b in bad[:60]]
    from PIL import Image, ImageDraw
    S = 1500; q = S / 1360; im = Image.new('RGB', (S, S), (30, 44, 52)); d = ImageDraw.Draw(im); T = lambda x, z: (S / 2 + x * q, S / 2 + (z - 10) * q); st = 6
    for x in range(-680, 681, st):
        for z in range(-680, 700, st):
            e = edge(x, z); h = ground(x, z) if e > -3 else None
            if h is not None: c = (54, 82, 92) if h < -4 else (78, 108, 112) if h < 0 else (150, 142, 120) if h < 3.4 else (82, 104, 78); a = T(x, z); d.rectangle([a[0], a[1], a[0] + st * q, a[1] + st * q], fill=c)
    [d.line([T(*p) for p in P], fill=(170, 156, 128), width=9) for P in (ROAD, WROAD, SWROAD)]; [d.rectangle([*T(x0, z0), *T(x1, z1)], fill=(132, 142, 150)) for x0, x1, z0, z1 in LAND.values()]
    C = dict(octbase=88, hall=57); [d.ellipse([*T(i['x'] - C[i['m']], i['z'] - C[i['m']]), *T(i['x'] + C[i['m']], i['z'] + C[i['m']])], fill=(150, 160, 166) if i['m'] == 'octbase' else (70, 130, 124)) for i in I if i['m'] in C]
    for i in I:
        if i['m'] in FOOT:
            c = corners(i); d.polygon([T(*p) for p in c], fill=(96, 78, 66) if i['m'].startswith(('house', 'ware')) else (70, 130, 124) if i['m'] in SOLID else (110, 110, 104) if i['m'].startswith('pil') else (200, 170, 110)); m = ((c[0][0] + c[1][0]) / 2, (c[0][1] + c[1][1]) / 2)
            if i['m'] in SOLID: d.line([T(*c[0]), T(*c[1])], fill=(240, 210, 120), width=3)
        elif i['m'] in ('causeway', 'ramp', 'br_stone', 'br_wood', 'br_roof', 'pier'): L, w = dict(causeway=(20, 12), ramp=(20, 12), br_stone=(17, 6), br_wood=(14, 4.5), br_roof=(15, 6), pier=(10, 5))[i['m']]; a = i['r'] in (90, 270); u, v = (L, w) if a else (w, L); d.rectangle([*T(i['x'] - u, i['z'] - v), *T(i['x'] + u, i['z'] + v)], fill=(186, 176, 160))
        elif i['m'] in ('rowboat', 'fishboat', 'qsteps', 'ladder'): a = T(i['x'], i['z']); d.ellipse([a[0] - 4, a[1] - 4, a[0] + 4, a[1] + 4], fill=(230, 90, 70) if i['m'] in ('qsteps', 'ladder') else (230, 230, 220))
        elif i['a'] in ('forest', 'shore'): a = T(i['x'], i['z']); r = 4 if i['m'][:3] in ('cyp', 'pin') else 2; d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], fill=(34, 62, 44) if r == 4 else (120, 130, 90))
    [d.ellipse([*T(x - r, z - r), *T(x + r, z + r)], outline=(230, 220, 160), width=2) for x, z, r in CLEAR]; im.save(D + '/chk/_plan.jpg', quality=88)
