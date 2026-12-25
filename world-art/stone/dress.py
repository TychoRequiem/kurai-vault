"""Stone Village dressing: props, stands, plants. python dress.py -> dress.json (list) + chk/_dress.jpg. Every piece keeps off streets, stairs, bridges, doors, water and rims."""
import json, math, random
import plan as P
D = P.D; L = []; R = random.Random(77); ROOT = 1
SZ = dict(lowwall=4.6, lowwall_b=3.8, stall_e=6.4, stall_f=6.4, display=5, agave=2.6, grass=1.6, grass_b=1.6, bould_a=5, bould_b=8, bould_c=2.8, well=4.6, notice=3.4, shrine=4, lpost=1.6, lstone=1.8, planter=3.4, cart=5.5, crates=3.6, stall_b=6.2, stall_c=6.2, stall_d=6.6, kiln=11, target=2.6, crane=7, cutblocks=6, oretub=3, laundry=8, barrels=3, bench_=3.6, sacks=2.6, pots=2.6, tableout=4.4, woodpile=3.4, pine_a=4, pine_b=4, pine_c=4, pine_t=4, shrub=3)
DOOR = [(i['x'] - math.sin(math.radians(i['r'])) * (P.RAD[i['m']] + 4), i['z'] - math.cos(math.radians(i['r'])) * (P.RAD[i['m']] + 4), i['y'], 6.5 if i['m'] in ('hall', 'academy', 'dojo', 'gate') else 4.4) for i in P.I]
PLZ = [(0, 356, 46, 8), (18, 174, 36, 8), (0, -150, 24, 26)]
def level(x, z): y = P.top(x, z); return y if y > 0 else P.LOW
def ok(x, z, r, y=None, street=1.0, rim=2.0, plaza=False, wall=3.0, own=None):
    y = level(x, z) if y is None else y
    if y == P.LOW and (P.water(x, z) > -r - 9 or P.top(x, z) > 0 or P.edge(x, z) < r + wall): return False
    for y_, Q in P.MESA.values():
        s = P.sd((x, z), Q)
        if y_ == y and s > 0 and s < r + rim: return False
        if y_ > y and s > -r - 2.5: return False
    if P.edge(x, z) < r + 2: return False
    if street > -50 and P.near_way(x, z, r) > -street: return False
    if not plaza and any(math.hypot(x - a, z - b) < q + r for a, b, q, h in PLZ if h == y): return False
    if any(i is not own and abs(i['y'] - y) < 14 and math.hypot(x - i['x'], z - i['z']) < P.RAD[i['m']] + r + .6 for i in P.I if i['m'] != 'gate'): return False
    if abs(x) < 56 and abs(z - 448) < 11 + r: return False
    if any(abs(h - y) < 6 and math.hypot(x - a, z - b) < q + r for a, b, h, q in DOOR): return False
    for f, t, w in P.STAIR.values():
        d, u = P.segd((x, z), (f[0], f[2]), (t[0], t[2]))
        if d < w / 2 + r + 3: return False
    for k, f, t, w in P.BRIDGE.values():
        d, u = P.segd((x, z), (f[0], f[2]), (t[0], t[2]))
        if d < w / 2 + r + 2 and (y >= min(f[1], t[1]) - 1 or k == 'arch'): return False
    return all(abs(q['y'] - y) > 8 or math.hypot(x - q['x'], z - q['z']) > SZ.get(q['m'], 3) * q['s'] + r + .5 for q in L)
def add(m, x, z, r=0, s=1.0, g='Props', y=None, **kw): L.append(dict(m=m, x=round(x, 2), y=round(level(x, z) if y is None else y, 2), z=round(z, 2), r=round(r % 360, 1), s=round(s, 3), g=g, **kw)); return True
def tryadd(m, x, z, r=0, s=1.0, g='Props', **kw): return ok(x, z, SZ.get(m, 3) * s, **kw) and add(m, x, z, r, s, g)
def to(x, z, a, b): return P.face(a - x, b - z)
# ---------------------------------------------------------------- market
mx, mz = 18, 174; add('well', mx, mz, 20)
for a, m in ((52, 'stall_e'), (130, 'stall_c'), (188, 'stall_d'), (216, 'stall_f'), (288, 'stall_b'), (319, 'stall_e')): x, z = mx + 28 * math.cos(math.radians(a)), mz + 28 * math.sin(math.radians(a)); add(m, x, z, to(x, z, mx, mz))
for a, m in ((70, 'sacks'), (146, 'crates'), (202, 'pots'), (302, 'barrels'), (6, 'planter')): x, z = mx + 31 * math.cos(math.radians(a)), mz + 31 * math.sin(math.radians(a)); add(m, x, z, to(x, z, mx, mz))
# ---------------------------------------------------------------- arrival square
for a, m, r in ((28, 'planter', 38), (152, 'planter', 38), (62, 'bench_', 37), (118, 'bench_', 37), (335, 'cart', 38), (318, 'bench_', 38)): x, z = r * math.cos(math.radians(a)), 356 + r * math.sin(math.radians(a)); add(m, x, z, to(x, z, 0, 356) + (180 if m == 'bench_x' else 0))
for a in (16, 74, 106, 226, 314): x, z = 43 * math.cos(math.radians(a)), 356 + 43 * math.sin(math.radians(a)); add('lpost', x, z, to(x, z, 0, 356))
for a in (40, 140, 225, 320): x, z = 21 * math.cos(math.radians(a)), -150 + 21 * math.sin(math.radians(a)); add('lstone', x, z)
# ---------------------------------------------------------------- places kept free for the working objects (written to func.json)
SZ.update(barber=5.6, _mboard=6.6, _tboard=6.6, _rock=7, _exp=4.4, _camp=4.4, _kunai=5, _chakra=5, _park=5, _kitchen=10.5, _trash=2.2, _bag=2.4, _lit=8, _plant=5.4, _sup=2.8, _ore=4.6)
FX = []
def near(m, x, z, y=None, face=None, tag=None, rmax=70, **kw):
    for q in [0] + [1.5 * j for j in range(1, int(rmax / 1.5))]:
        for j in range(1 if q == 0 else 12):
            a = 6.283 * j / 12 + q; u, v = x + q * math.cos(a), z + q * math.sin(a)
            if (y is None or level(u, v) == y) and ok(u, v, SZ[m], **{**dict(street=.6), **kw}):
                r = to(u, v, *face) if face else R.uniform(0, 360); add(m, u, v, r, 1.0, 'Props'); FX.append([tag or m, L[-1]['x'], L[-1]['y'], L[-1]['z'], L[-1]['r']]); return True
    print('NO PLACE', m, x, z)
def fixed(m, x, z, face, y=None): add(m, x, z, to(x, z, *face), 1.0, 'Props', y=y); FX.append([m, L[-1]['x'], L[-1]['y'], L[-1]['z'], L[-1]['r']])
DX, DZ = P.DRILL[:2]; pol = lambda a, r: (DX + r * math.cos(math.radians(a)), DZ + r * math.sin(math.radians(a)))
fixed('_mboard', -39.4, 363, (0, 356)); fixed('_tboard', *pol(310, 46), (DX, DZ))
for a in (30, 62, 262, 288): fixed('_rock', *pol(a, 33), (DX, DZ))
for a in (112, 134): fixed('_exp', *pol(a, 38), (DX, DZ))
fixed('_camp', *pol(88, 30), (DX, DZ)); fixed('_kunai', *pol(194, 6), pol(194, 40)); fixed('_chakra', *pol(330, 18), (DX, DZ))
near('barber', 52, 150, 8, (18, 174)); near('_kitchen', 60, 118, 8, (18, 174)); near('_camp', 296, 262, 26); near('_park', -190, 330, 8, tag='_park1'); near('_park', -316, 70, 46, tag='_park2')
for x, z in ((40, 220), (-20, 238), (-60, 290), (90, 330), (-150, 90), (60, 20), (-60, -40), (120, -130)):
    near('_trash', x, z); near('_trash', FX[-1][1] + 3, FX[-1][3] + 3) if len([1 for f in FX if f[0] == '_trash']) < 14 else None
for x, z in ((70, 160), (-40, 200), (-130, 250), (100, 280), (-200, 60), (150, 100), (-30, -60), (60, -160)): near('_bag', x, z)
for x, z in ((-70, 200), (130, 220), (-170, -40), (90, -80)): near('_lit', x, z, 8 if z > -60 else 26)
for x, z in ((30, 250), (-90, 330), (110, 350), (-40, 130), (-130, 40), (110, 180), (30, 70), (-30, -180), (60, -230), (-240, 60)): near('_plant', x, z)
near('_sup', 60, 240, tag='_sup1'); near('_sup', -220, 100, tag='_sup2'); near('_sup', -60, 80, 8, tag='_drop')
for i, (x, z) in enumerate(((-262, -178), (-246, -210), (-282, -212), (-294, -168), (-232, -146), (-300, -146))): near('_ore', x, z, 8, tag='_ore', wall=-1, street=-99, rmax=24)
# ---------------------------------------------------------------- lamps, buntings, benches on the streets
def along(n, step, off, first=12):
    W = P.WP[n]; u = 0; nx = first; i = 0
    for a, b in zip(W, W[1:]):
        l = math.dist(a, b)
        while u + l >= nx:
            t = (nx - u) / l; sg = 1 if i % 2 else -1; tx, tz = (b[0] - a[0]) / l, (b[1] - a[1]) / l; yield a[0] + tx * l * t - tz * off * sg, a[1] + tz * l * t + tx * off * sg, a[0] + tx * l * t, a[1] + tz * l * t, (tx, tz); nx += step; i += 1
        u += l
for n, (p, w, h, k) in P.ST.items():
    for x, z, cx, cz, t in along(n, 34 if w > 7 else 40, w + 2.4, 16):
        if k == 'pave' or n in ('drill', 'quarry'): tryadd('lpost' if h == P.LOW or w > 7 else 'lstone', x, z, to(x, z, cx, cz), street=.2, rim=.6)
def bunt(x, z, r):
    a = math.radians(r); q = [(x + s * 17 * math.cos(a), z - s * 17 * math.sin(a)) for s in (-1, 1)]
    if all(ok(*p, 1.6, street=.2, rim=.3, plaza=True) for p in q): add('bunting', x, z, r); [L.append(dict(m='_pole', x=p[0], z=p[1], y=level(*p), r=0, s=.6, g='-')) for p in q]; return True
    return False
nb = 0
for n in ('main', 'u_north', 'westlane', 'lakeway', 'u_west', 'u_se', 'u_en'):
    last = None
    for x, z, cx, cz, t in along(n, 6, 0, 10):
        if last and math.dist(last, (cx, cz)) < 96: continue
        if bunt(cx, cz, P.face(*t)): last = (cx, cz); nb += 1
# ---------------------------------------------------------------- quarry and training ground
qx, qz = P.QUARRY[:2]
add('crane', -262, -196, 150); add('cutblocks', -240, -204, 20); add('cutblocks', -224, -190, 100, .9); add('cutblocks', -284, -190, 200, .8); add('oretub', -238, -176, 60); add('oretub', -222, -168, 150); add('kiln', -204, -168, 60, .9); add('lpost', -246, -150, 200); add('lpost', -276, -168, 90); add('woodpile', -274, -140, 60); add('display', -272, -126, 120); add('notice', -20, 321, to(-20, 321, 0, 356))
dx, dz, dr = P.DRILL
for i, a in enumerate((150, 172, 194, 216, 238)): x, z = dx + 44 * math.cos(math.radians(a)), dz + 44 * math.sin(math.radians(a)); add('target', x, z, to(x, z, dx, dz))
for a in (20, 100, 126, 250, 322): x, z = dx + 50 * math.cos(math.radians(a)), dz + 50 * math.sin(math.radians(a)); tryadd('lpost', x, z, to(x, z, dx, dz), street=.2)
for a, m in ((98, 'bench_'), (76, 'bench_'), (46, 'barrels')): x, z = dx + 48 * math.cos(math.radians(a)), dz + 48 * math.sin(math.radians(a)); tryadd(m, x, z, to(x, z, dx, dz), street=.2)
# ---------------------------------------------------------------- shrines and wells
for x, z, a, b in ((-66, 330, -70, 350), (150, -178, 120, -160), (-290, -70, -262, -60), (278, 268, 262, 270), (-30, 100, -12, 100)): tryadd('shrine', x, z, to(x, z, a, b))
for x, z in ((-160, 72), (62, 330), (-250, 224), (300, -190), (-120, -138)): tryadd('well', x, z, R.uniform(0, 360))
# ---------------------------------------------------------------- yards: something in use beside every house
KIT = ['crates', 'barrels', 'pots', 'woodpile', 'sacks', 'bench_', 'tableout', 'planter', 'cart', 'pots', 'barrels']
for n, i in enumerate(P.I):
    if i['m'] in ('gate', 'minor', 'hall'): continue
    c = 0; r0 = P.RAD[i['m']]
    for sd in R.sample((52, -52, 78, -78, 104, -104, 130, -130), 8):
        m = KIT[(n * 3 + c * 5) % len(KIT)]; a = math.radians(i['r'] + sd); q = r0 + SZ[m] + .9; x, z = i['x'] - math.sin(a) * q, i['z'] - math.cos(a) * q
        if tryadd(m, x, z, i['r'] + sd * .0 + R.uniform(-12, 12), street=.4): c += 1
        if c == 2: break
nw = 0; SZ['lowwall'] = 2.2; SZ['lowwall_b'] = 2.0                                # yard walls behind and beside the houses, with gaps
for n, i in enumerate(P.I):
    if i['m'] in ('gate', 'minor', 'hall', 'dojo'): continue
    q = P.RAD[i['m']] + R.uniform(7.5, 11); st = math.degrees(11.4 / q); j = 0
    for sd in [180 + st * u for u in range(-6, 7)]:
        j += 1
        if abs(sd - 180) > 112 or (j + n) % 5 == 0: continue
        a = math.radians(i['r'] + sd); x, z = i['x'] - math.sin(a) * q, i['z'] - math.cos(a) * q; m = 'lowwall' if (j + n) % 3 else 'lowwall_b'; tx, tz = math.cos(a), -math.sin(a)
        if all(ok(x + tx * e, z + tz * e, 1.3, street=1.2, rim=1.2, y=i['y']) for e in (-4.6, 0, 4.6)) and level(x, z) == i['y']: add(m, x, z, i['r'] + sd, 1.0, 'Props'); nw += 1
SZ['lowwall'] = 5.2; SZ['lowwall_b'] = 4.2; print('yard walls', nw)
nl = 0
for _ in range(900):
    x, z = R.uniform(-330, 330), R.uniform(-240, 420)
    if nl < 9 and min(math.hypot(x - i['x'], z - i['z']) - P.RAD[i['m']] for i in P.I) < 16 and ok(x, z, 8, street=3) and all(math.hypot(x - q['x'], z - q['z']) > 70 for q in L if q['m'] == 'laundry'): add('laundry', x, z, R.choice((0, 30, 60, 90, 120))); nl += 1
# ---------------------------------------------------------------- ladders out of the water on the steep rock rims
SZ['_ladder'] = 2.0; ld = []
for n, (y, Q) in P.MESA.items():
    for i in range(len(Q)):
        a, b = Q[i - 1], Q[i]; l = math.dist(a, b); tx, tz = (b[0] - a[0]) / l, (b[1] - a[1]) / l; nx, nz = -tz, tx; mx_, mz_ = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if P.inside((mx_ + nx, mz_ + nz), Q): nx, nz = -nx, -nz                 # n = outward
        x, z = mx_, mz_
        if P.water(x + nx * 5, z + nz * 5) < 2 or P.top(x + nx * 5, z + nz * 5) > 0: continue
        if any(P.segd((x, z), (f[0], f[2]), (t[0], t[2]))[0] < w / 2 + 6 for f, t, w in P.STAIR.values()) or any(P.segd((x, z), (f[0], f[2]), (t[0], t[2]))[0] < w / 2 + 6 for _, f, t, w in P.BRIDGE.values()): continue
        if any(math.dist((x, z), q) < 62 for q in ld): continue
        ld.append((x, z)); FX.append(['_ladder', round(x, 2), y, round(z, 2), round(P.face(nx, nz) % 360, 1)])
print('ladders', len(ld), ld)
# ---------------------------------------------------------------- rails on the rims next to upper streets and squares
nr = 0
for n, (y, Q) in P.MESA.items():
    for i in range(len(Q)):
        a, b = Q[i - 1], Q[i]; l = math.dist(a, b); m = int((l - 1) // 12)
        if m < 1: continue
        tx, tz = (b[0] - a[0]) / l, (b[1] - a[1]) / l; nx, nz = -tz, tx; nx, nz = (nx, nz) if P.inside(((a[0] + b[0]) / 2 + nx, (a[1] + b[1]) / 2 + nz), Q) else (-nx, -nz)
        for j in range(m):
            u = (l - m * 12) / 2 + 12 * j + 6; x, z = a[0] + tx * u + nx * 1.6, a[1] + tz * u + nz * 1.6
            if any(math.dist((x, z), q) < 8.5 for q in ld): continue
            if P.edge(x, z) < 8 or any(o != n and yy > y and P.sd((x, z), QQ) > -9 for o, (yy, QQ) in P.MESA.items()): continue
            near = min([P.dline(P.WP[s], x, z) - P.ST[s][1] for s in P.ST if P.ST[s][2] == y] + [math.hypot(x, z + 150) - 24 if n == 'north' else 99])
            if near > 15 and n not in ('leader', 'small', 'isle', 'c1', 'c2'): continue
            if any(P.segd((x, z), (f[0], f[2]), (t[0], t[2]))[0] < w / 2 + 6.9 for f, t, w in P.STAIR.values()) or any(P.segd((x, z), (f[0], f[2]), (t[0], t[2]))[0] < w / 2 + 6.9 for _, f, t, w in P.BRIDGE.values()): continue
            if any(abs(q['y'] - y) < 14 and math.hypot(x - q['x'], z - q['z']) < P.RAD[q['m']] + 1.5 for q in P.I): continue
            add('railing', x, z, P.face(nx, nz), 1, 'Props', y=y); L[-1]['m'] = 'railing'; nr += 1
# ---------------------------------------------------------------- trees: few and wind-bent, in groups where ground is bare
SZ['railing'] = 2.2; nt = 0
SPOT = [(-30, 262), (30, 232), (120, 392), (-104, 398), (-176, 300), (-214, 262), (120, 300), (150, 356), (-126, 330), (-150, -24), (-88, 60), (76, -52), (120, -40), (-136, 226), (-300, -190), (-206, -214), (-170, -190), (60, -200), (-20, -110), (70, -170), (-100, -112), (-60, -214), (210, 354), (340, 380), (222, 300), (342, 212), (204, -224), (340, -108), (282, -190), (300, -232), (-342, -30), (-300, 46), (-250, 118), (-342, 60), (-342, 230), (-300, 268), (-50, -292), (46, -354), (-46, -356), (40, -290), (0, -376), (90, 18), (-84, 100), (298, 60), (-70, 180), (300, 40), (-280, 300), (-300, 330), (180, 210), (90, 170), (-20, 420), (40, 440), (-330, -140)]
for n, (x, z) in enumerate(SPOT):
    for _ in range(14):
        m = ('pine_a', 'pine_b', 'pine_c', 'pine_t')[n % 4]; s = R.uniform(.62, .95) if m != 'pine_t' else R.uniform(.6, .85); u, v = x + R.uniform(-9, 9), z + R.uniform(-9, 9)
        if ok(u, v, 4.2, street=2.5, rim=.5) and all(math.hypot(u - q['x'], v - q['z']) > 17 for q in L if q['m'][:4] == 'pine'): add(m, u, v, R.uniform(-50, 50) + 90, s, 'Nature'); nt += 1; break
# ---------------------------------------------------------------- rocks and dry plants: clumps round rocks, along walls, shores and house feet
def clump(x, z, big=True):
    if big and tryadd(R.choice(('bould_a', 'bould_c', 'bould_a', 'bould_b')), x, z, R.uniform(0, 360), R.uniform(.55, 1.0), 'Nature', street=2, wall=0):
        for _ in range(R.randint(3, 6)): a, q = R.uniform(0, 6.3), R.uniform(5, 13); tryadd(R.choice(('agave', 'grass', 'grass', 'grass_b', 'shrub', 'agave')), x + q * math.cos(a), z + q * math.sin(a), R.uniform(0, 360), R.uniform(.7, 1.25), 'Nature', street=.5, wall=0, rim=.4)
    else:
        for _ in range(R.randint(2, 4)): a, q = R.uniform(0, 6.3), R.uniform(0, 6); tryadd(R.choice(('agave', 'grass', 'grass', 'grass_b')), x + q * math.cos(a), z + q * math.sin(a), R.uniform(0, 360), R.uniform(.7, 1.25), 'Nature', street=.5, wall=0, rim=.4)
for _ in range(1500):
    x, z = R.uniform(-350, 350), R.uniform(-420, 470)
    if P.edge(x, z) < 3 or math.dist((x, z), P.DRILL[:2]) < 60 or math.dist((x, z), P.QUARRY[:2]) < 44 or min([99] + [math.hypot(x - q['x'], z - q['z']) for q in L if q['m'][:5] in ('bould', 'agave', 'grass', 'grass_b')]) < 21: continue
    clump(x, z, R.random() < .5)
np_ = 0
for _ in range(900):                               # loose stones on the bare sand
    x, z = R.uniform(-340, 340), R.uniform(-330, 430)
    if np_ < 110 and math.dist((x, z), P.DRILL[:2]) > 54 and tryadd('bould_c', x, z, R.uniform(0, 360), R.uniform(.22, .5), 'Nature', street=.3, wall=0, rim=.4): np_ += 1
G = P.GORGE
for i in range(2, len(G) - 1):                      # both sides of the road through the gorge
    for sg in (-1, 1):
        tx, tz = G[i + 1][0] - G[i][0], G[i + 1][1] - G[i][1]; l = math.hypot(tx, tz); o = R.uniform(12.5, 15.5); x, z = G[i][0] - tz / l * o * sg, G[i][1] + tx / l * o * sg
        if z > 478 and i % 2 == (sg > 0): add(R.choice(('grass', 'agave', 'grass_b', 'bould_c', 'grass')), x, z, R.uniform(0, 360), R.uniform(.7, 1.1), 'Nature', y=8)
for i in (3, 8, 13, 18): add('lpost', *(lambda a, b: (a[0] + 12.2 * (1 if i % 2 else -1), a[1]))(G[min(i, len(G) - 2)], 0), 90 if i % 2 else 270, 1, 'Props', y=8)
for m, x, y, z, t in (('hive', 379.6, 79.5, 58.6, 2), ('tall', -367.6, 64.8, 359.5, 1), ('pot', -386.5, 69.0, 174.7, 0), ('tier', -346.6, 74.1, -285, 3), ('tall', 252.7, 84.7, -436.4, 0), ('pot', 366.3, 78.2, 347.3, 1), ('hive', -265.7, 84.9, 467.5, 2)): add(m, x, z, to(x, z, 0, 0), 1, 'Cliffs', y=y - .3, t=t)      # dwellings on the ledges
L = [q for q in L if q['m'][0] != '_']
if __name__ == '__main__':
    import collections; print(collections.Counter(q['m'] for q in L)); print('pieces', len(L), 'trees', nt, 'rails', nr, 'buntings', nb, 'laundry', nl)
    json.dump(L, open(D + '/dress.json', 'w')); json.dump(FX, open(D + '/func.json', 'w')); print(len(FX), 'working places')
    from PIL import Image, ImageDraw
    im = Image.open(D + '/chk/_plan.jpg'); d = ImageDraw.Draw(im); q = 1500 / 1080; T = lambda x, z: (750 + x * q, 750 + (z - 60) * q); C = dict(pine=(20, 90, 30), agav=(90, 130, 40), gras=(150, 150, 60), boul=(70, 60, 60), lpos=(255, 220, 60), lsto=(255, 220, 60), stal=(255, 60, 200), rail=(60, 30, 20), bunt=(255, 0, 0), shru=(60, 110, 40))
    for i in L: r = SZ.get(i['m'], 3) * i['s'] * q; c = T(i['x'], i['z']); d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=C.get(i['m'][:4], (255, 255, 255)), outline=(0, 0, 0))
    im.save(D + '/chk/_dress.jpg', quality=88)
