"""Stone Village plan: x east, z south, y up from the water, origin = world (8750, 300, 24000).
rot: 0 faces north (-z), 90 west, 180 south, 270 east. python plan.py -> plan.json + chk/_plan.jpg + printed faults."""
import json, math, os, random
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); LOW = 8.0
# ---------------------------------------------------------------- geometry helpers
def area(P): return sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P))) / 2
def segd(p, a, b): dx, dz = b[0] - a[0], b[1] - a[1]; L = dx * dx + dz * dz or 1e-9; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dz) / L)); return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dz), t
def inside(p, P):
    c = False; x, z = p
    for i in range(len(P)):
        (x0, z0), (x1, z1) = P[i - 1], P[i]
        if (z0 > z) != (z1 > z) and x < (x1 - x0) * (z - z0) / (z1 - z0) + x0: c = not c
    return c
def sd(p, P): q = min(segd(p, P[i - 1], P[i])[0] for i in range(len(P))); return q if inside(p, P) else -q      # > 0 inside
def smooth(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def spline(P, step=4.0):
    P = [tuple(map(float, p)) for p in P]; Q = [tuple(2 * a - b for a, b in zip(P[0], P[1]))] + P + [tuple(2 * a - b for a, b in zip(P[-1], P[-2]))]; o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]; n = max(2, int(math.dist(b, c) / step))
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t * t + (3 * q - p - 3 * r + s) * t ** 3) for p, q, r, s in zip(a, b, c, d)))
    return o + [P[-1]]
def blob(cx, cz, rx, rz, n=14, amp=.07, seed=1): r = random.Random(seed); return [(cx + rx * math.cos(2 * math.pi * i / n) * (1 + r.uniform(-amp, amp)), cz + rz * math.sin(2 * math.pi * i / n) * (1 + r.uniform(-amp, amp))) for i in range(n)]
_g = np.random.default_rng(12).random((64, 64))
def noise1(x, z, f): u, v = x * f + 11.3, z * f + 7.7; i, j = math.floor(u), math.floor(v); a, b = u - i, v - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); g = lambda p, q: _g[p % 64, q % 64]; return float((g(i, j) * (1 - a) + g(i + 1, j) * a) * (1 - b) + (g(i, j + 1) * (1 - a) + g(i + 1, j + 1) * a) * b)
def noise(x, z, f): return noise1(x * .80 - z * .60, x * .60 + z * .80, f) * .62 + noise1(x * .34 + z * .94 + 91, z * .34 - x * .94 + 37, f * 1.9) * .38
def face(dx, dz): return math.degrees(math.atan2(-dx, -dz)) % 360
# ---------------------------------------------------------------- plateaus (flat tops of rock blocks): height, outline
MESA = dict(
    north=(26, [(-152, -98), (-156, -178), (-122, -222), (-46, -232), (56, -228), (128, -204), (140, -168), (138, -120), (116, -88), (40, -78), (-44, -80), (-104, -86)]),
    west=(26, [(-352, -44), (-226, -46), (-212, -4), (-208, 84), (-207, 136), (-206, 214), (-238, 268), (-352, 276)]),
    highw=(46, [(-352, 56), (-292, 58), (-284, 104), (-285, 164), (-292, 226), (-352, 236)]),
    eastn=(46, [(192, -148), (194, -196), (212, -240), (352, -246), (352, -98), (290, -92), (234, -94), (206, -112)]),
    southe=(26, [(184, 238), (222, 210), (352, 204), (352, 392), (236, 392), (186, 338)]),
    c1=(26, [(-150, 88), (-112, 78), (-74, 84), (-66, 118), (-74, 158), (-104, 166), (-146, 162), (-154, 126)]),
    c2=(26, [(38, 8), (88, 0), (110, 22), (108, 66), (78, 86), (42, 80), (32, 46)]),
    leader=(26, blob(0, -322, 63, 60, 16, .04, 3)), small=(32, blob(122, -348, 29, 27, 11, .06, 5)), isle=(10, blob(238, 72, 46, 40, 14, .05, 7)))
for n in list(MESA): y, P = MESA[n]; MESA[n] = (y, [tuple(map(float, p)) for p in (P if area(P) > 0 else P[::-1])])
def top(x, z): return max([y for y, P in MESA.values() if inside((x, z), P)] + [-99])
# ---------------------------------------------------------------- water: outline of every pool at the waterline
POOL = dict(
    lake=[(150, -66), (196, -72), (238, -44), (268, 12), (330, 30), (352, 96), (344, 170), (286, 188), (214, 184), (150, 166), (126, 116), (122, 50), (130, -10)],
    brook=[(160, -262), (198, -262), (190, -200), (184, -130), (198, -60), (148, -56), (148, -120), (156, -200)],
    north=[(-214, -300), (-170, -262), (-80, -250), (60, -250), (176, -264), (232, -290), (244, -380), (190, -446), (60, -470), (-90, -466), (-190, -430), (-228, -370)],
    tarn=[(-336, -268), (-300, -280), (-272, -256), (-280, -224), (-318, -214), (-342, -238)])
def water(x, z): return max(sd((x, z), P) for P in POOL.values())
# ---------------------------------------------------------------- canyon outline (polar) and the road out
RB = [(0, 344), (20, 356), (38, 432), (52, 498), (68, 494), (84, 478), (96, 478), (112, 492), (128, 500), (142, 436), (160, 360), (180, 344), (200, 356), (214, 398), (228, 424), (244, 452), (262, 480), (278, 484), (296, 470), (312, 432), (326, 392), (342, 356), (360, 344)]
def rb(a):
    a %= 360
    for (a0, r0), (a1, r1) in zip(RB, RB[1:]):
        if a0 <= a <= a1: return r0 + (r1 - r0) * smooth((a - a0) / (a1 - a0))
def edge(x, z): return (rb(math.degrees(math.atan2(z, x))) - math.hypot(x, z)) * .94 + (noise(x, z, .03) - .5) * 10
GORGE = spline([(0, 440), (-4, 490), (-20, 540), (-14, 590), (22, 640), (30, 690)], 10)
def dline(P, x, z): return min(segd((x, z), a, b)[0] for a, b in zip(P, P[1:]))
# ---------------------------------------------------------------- streets (paved or trodden): points, half width, height, kind
ST = dict(
    main=([(0, 446), (0, 400), (0, 352), (-12, 300), (8, 238), (18, 176), (0, 120), (-18, 66), (-8, 8), (0, -38)], 9, LOW, 'pave'),
    lakeway=([(24, 172), (62, 158), (104, 142), (112, 100), (114, 40), (106, -22), (70, -62), (24, -58), (0, -34)], 6, LOW, 'pave'),
    westlane=([(14, 200), (-40, 196), (-96, 212), (-150, 208), (-180, 170), (-180, 110), (-178, 40), (-160, 4), (-100, 34), (-50, 30), (-16, 40)], 6, LOW, 'pave'),
    drill=([(0, 350), (-60, 330), (-110, 352), (-190, 348), (-196, 290), (-172, 226)], 6, LOW, 'dust'),
    quarry=([(-168, 6), (-190, -40), (-206, -90), (-232, -140), (-258, -176)], 7, LOW, 'dust'),
    southe=([(40, 340), (92, 316), (142, 290)], 6, LOW, 'pave'), landing=([(262, -28), (286, -20), (302, 0), (296, 14)], 6, LOW, 'dust'),
    u_north=([(0, -80), (0, -150), (0, -230)], 8, 26, 'pave'), u_n2=([(-128, -120), (-60, -118), (0, -132), (62, -96)], 5, 26, 'pave'), u_n3=([(0, -160), (60, -160), (138, -156)], 5, 26, 'pave'),
    u_west=([(-228, -40), (-232, 20), (-226, 74), (-222, 120), (-226, 170), (-216, 200)], 5, 26, 'pave'), u_w2=([(-228, 176), (-250, 206), (-296, 252)], 4.5, 26, 'dust'), u_w3=([(-296, 78), (-296, 140), (-300, 206)], 4, 46, 'dust'),
    u_se=([(188, 290), (252, 292), (300, 286)], 5, 26, 'pave'), u_se2=([(252, 292), (262, 236)], 4.5, 26, 'dust'), u_se3=([(262, 294), (270, 372)], 4.5, 26, 'dust'), u_en=([(196, -166), (248, -164), (262, -98)], 5, 46, 'pave'), u_en2=([(250, -166), (318, -176)], 4.5, 46, 'dust'),
    u_c1=([(-152, 122), (-110, 124), (-68, 114)], 5, 26, 'pave'), u_c1b=([(-108, 124), (-108, 166)], 5, 26, 'pave'), u_c2=([(34, 46), (50, 60), (52, 30), (62, 6)], 5, 26, 'pave'))
WP = {n: spline(p, 4) for n, (p, *_) in ST.items()}
# stairs: foot, top, width.  bridges: kind, ends (x, y, z), width
STAIR = dict(main=((0, 8, -34), (0, 26, -79), 18), west=((-164, 8, 200), (-207, 26, 200), 12), c1=((-108, 8, 206), (-108, 26, 165), 11), c2=((-10, 8, 46), (34, 26, 46), 11), se=((142, 8, 290), (186, 26, 290), 12), high=((-246, 26, 138), (-285, 46, 138), 10), cliff=((262, 8, -22), (262, 46, -94), 11))
BRIDGE = dict(archw=('arch', (-207, 26, 118), (-152, 26, 122), 13), great=('arch', (-68, 26, 114), (36, 26, 62), 14), leader=('arch', (0, 26, -230), (0, 26, -264), 14), stairarch=('arch', (138, 26, -156), (194, 46, -166), 13), plank1=('rope', (62, 26, 5), (62, 26, -79), 9), plank2=('rope', (-227, 26, -42), (-150, 26, -112), 9), hang=('rope', (60, 26, -334), (95, 32, -345), 8), pierw=('pier', (120, 9, 72), (193, 10, 72), 10), piers=('pier', (238, 10, 113), (232, 9, 190), 10), piern=('pier', (252, 10, 36), (286, 9, 4), 10))
PLAZA = [(0, 356, 46), (18, 174, 36), (0, -150, 24)]; DRILL = (-236, 346, 58); QUARRY = (-256, -168, 58)
# ---------------------------------------------------------------- buildings: kind, x, z, looks at
RAD = dict(hall=37, minor=17, academy=28, shop=18, tea=20, clinic=19, smithy=18, dojo=31, pot=12.5, tier=15.5, tall=11, twin=18.5, flat=14.5, trio=19, hive=12.5, block=16, gate=26)
I = []
def put(m, x, z, to=None, y=None, rot=None, s=1.0, a='', **kw):
    y = top(x, z) if y is None and top(x, z) > 0 else (LOW if y is None else y); rot = rot if rot is not None else face(to[0] - x, to[1] - z) if to else 0
    I.append(dict(m=m, x=round(x, 2), y=round(y, 2), z=round(z, 2), r=round(rot % 360, 1), s=round(s, 3), a=a, **kw)); return I[-1]
HOUSE = [('tier', 98, -190, 60, -160), ('twin', 100, -118, 62, -120), ('hive', 36, -204, 8, -190), ('tall', -26, -206, -4, -200), ('pot', -118, -197, -110, -170),
    ('tier', -262, -16, -232, -10), ('trio', -312, 10, -260, 22), ('pot', -262, 40, -230, 40), ('hive', -252, 84, -226, 84), ('hive', -246, 244, -236, 206), ('flat', -318, 254, -290, 246), ('pot', -322, 82, -298, 84), ('tall', -322, 124, -298, 124), ('hive', -322, 204, -300, 200), ('tier', -326, 164, -299, 166),
    ('tier', -112, 100, -110, 124), ('tall', -132, 146, -112, 140), ('hive', -88, 142, -106, 138),
    ('trio', 304, 240, 266, 250), ('pot', 226, 254, 236, 290), ('tier', 228, 332, 236, 296), ('twin', 310, 322, 276, 316), ('hive', 296, 366, 270, 362), ('tall', 320, 283, 306, 286),
    ('tier', 232, -208, 240, -168), ('hive', 276, -216, 268, -170), ('flat', 318, -146, 310, -172), ('pot', 226, -130, 246, -150), ('tall', 318, -212, 312, -180), ('pot', 294, -112, 266, -120),
    ('pot', 48, 262, 6, 256), ('flat', 40, 298, -8, 296), ('tier', -52, 296, -12, 296), ('twin', 74, 372, 36, 358), ('block', -72, 372, -36, 356), ('hive', 60, 410, 26, 384), ('pot', -58, 416, -22, 392), ('trio', 96, 250, 60, 210), ('block', 88, 104, 110, 104), ('hive', 48, 120, 8, 126),
    ('tier', -58, 6, -14, 6), ('pot', -46, -36, -8, -24), ('twin', -104, -8, -100, 32), ('tall', -52, 68, -20, 62), ('flat', -138, -40, -166, -4), ('hive', -138, 48, -120, 28), ('hive', 34, -30, 6, -26), ('tier', -122, 262, -120, 214), ('pot', -92, 300, -84, 336), ('flat', -46, 156, -34, 192), ('block', -140, 396, -140, 354), ('trio', 128, 344, 98, 314)]
SPECIAL = [('hall', 0, -326, 0, -240), ('minor', 124, -350, 96, -345), ('academy', -88, -164, -4, -150), ('tea', 80, 46, 52, 46), ('shop', 74, 200, 30, 178), ('clinic', -58, 240, 4, 238), ('smithy', -300, -110, -250, -134), ('dojo', 240, 74, 194, 72)]
for m, x, z, fx, fz in SPECIAL + HOUSE: put(m, x, z, (fx, fz), a='house', t=len(I) % 5)
put('gate', 0, 448, rot=180, a='gate')
def near_way(x, z, r):
    """how far a building circle reaches over a street on the same level (positive = fault)"""
    y = top(x, z); y = LOW if y < 0 else y; o = -99
    for n, (p, w, h, k) in ST.items():
        if h == y: o = max(o, r + w - dline(WP[n], x, z))
    return o
if __name__ == '__main__':
    bad = []; B = [i for i in I if i['m'] in RAD]
    for n, a in enumerate(B):
        ra = RAD[a['m']]
        for b in B[n + 1:]:
            g = math.dist((a['x'], a['z']), (b['x'], b['z'])) - ra - RAD[b['m']]
            if g < 1.5 and a['y'] == b['y'] and a['m'] != 'gate' and b['m'] != 'gate': bad.append(('TOO CLOSE', a['m'], a['x'], a['z'], b['m'], b['x'], b['z'], round(g, 1)))
        if a['m'] == 'gate': continue
        w = near_way(a['x'], a['z'], ra * .92)
        if w > 1: bad.append(('ON THE STREET', a['m'], a['x'], a['z'], round(w, 1)))
        for q, (y, P) in MESA.items():
            s = sd((a['x'], a['z']), P)
            if y == a['y'] and s > 0 and s < ra - .5 and a['x'] > -290 and a['x'] < 290: bad.append(('OVER THE RIM', a['m'], a['x'], a['z'], q, round(ra - s, 1)))
            if y > a['y'] and s > -ra - 2.5: bad.append(('IN THE ROCK', a['m'], a['x'], a['z'], q, round(s + ra, 1)))
        if a['y'] == LOW and water(a['x'], a['z']) > -ra - 6: bad.append(('IN THE WATER', a['m'], a['x'], a['z'], round(water(a['x'], a['z']) + ra, 1)))
        if edge(a['x'], a['z']) < ra + 2 and a['y'] < 40: bad.append(('IN THE WALL', a['m'], a['x'], a['z'], round(edge(a['x'], a['z']) - ra, 1)))
        for q, (f, t, w) in STAIR.items():
            d = segd((a['x'], a['z']), (f[0], f[2]), (t[0], t[2]))[0] - w / 2 - ra
            if d < 1.5: bad.append(('ON A STAIR', a['m'], a['x'], a['z'], q, round(d, 1)))
        for q, (k, f, t, w) in BRIDGE.items():
            d = segd((a['x'], a['z']), (f[0], f[2]), (t[0], t[2]))[0] - w / 2 - ra
            if d < .5: bad.append(('UNDER OR ON A BRIDGE', a['m'], a['x'], a['z'], q, round(d, 1)))
    json.dump(dict(items=I, mesa=MESA, pool=POOL, stair=STAIR, bridge=BRIDGE), open(D + '/plan.json', 'w')); print('houses', len(HOUSE), 'items', len(I), 'FAULTS', len(bad)); [print('  ', *b) for b in bad]
    from PIL import Image, ImageDraw
    S = 1500; q = S / 1080; T = lambda x, z: (S / 2 + x * q, S / 2 + (z - 60) * q); im = Image.new('RGB', (S, S), (120, 92, 78)); d = ImageDraw.Draw(im)
    for x in range(-540, 541, 6):
        for z in range(-480, 601, 6):
            if edge(x, z) > 0 or (z > 440 and dline(GORGE, x, z) < 20): a = T(x, z); c = (70, 132, 140) if water(x, z) > 0 else (196, 164, 126); d.rectangle([*a, a[0] + 9, a[1] + 9], fill=c)
    C = {8: (0, 0, 0), 10: (206, 176, 140), 26: (218, 190, 152), 32: (222, 196, 160), 46: (236, 212, 178)}
    def way(n): p, w, y, k = ST[n]; d.line([T(*a) for a in WP[n]], fill=(150, 124, 100) if k == 'pave' else (184, 148, 108), width=int(2 * w * q), joint='curve')
    [way(n) for n in ST if ST[n][2] == LOW]
    for x, z, r in PLAZA[:2]: d.ellipse([*T(x - r, z - r), *T(x + r, z + r)], fill=(150, 124, 100))
    for (x, z, r), c in ((DRILL, (214, 182, 130)), (QUARRY, (170, 138, 116))): d.ellipse([*T(x - r, z - r), *T(x + r, z + r)], outline=c, width=5)
    for y, P in sorted(MESA.values(), key=lambda m: m[0]): d.polygon([T(*p) for p in P], fill=C[y], outline=(96, 66, 52)); d.line([T(*p) for p in P + P[:1]], fill=(96, 66, 52), width=5)
    [way(n) for n in ST if ST[n][2] > LOW]
    for f, t, w in STAIR.values(): d.line([T(f[0], f[2]), T(t[0], t[2])], fill=(90, 70, 60), width=int(w * q)); [d.line([T(f[0] + (t[0] - f[0]) * i / 9 - (t[2] - f[2]) / math.dist(f, t) * w / 2, f[2] + (t[2] - f[2]) * i / 9 + (t[0] - f[0]) / math.dist(f, t) * w / 2), T(f[0] + (t[0] - f[0]) * i / 9 + (t[2] - f[2]) / math.dist(f, t) * w / 2, f[2] + (t[2] - f[2]) * i / 9 - (t[0] - f[0]) / math.dist(f, t) * w / 2)], fill=(230, 210, 180), width=2) for i in range(10)]
    for k, f, t, w in BRIDGE.values(): d.line([T(f[0], f[2]), T(t[0], t[2])], fill=dict(arch=(226, 200, 164), rope=(120, 74, 48), pier=(120, 74, 48))[k], width=int(w * q))
    CL = [(172, 84, 58), (124, 70, 92), (196, 144, 66), (92, 122, 146), (140, 92, 66)]
    for i in I:
        if i['m'] in RAD:
            r = RAD[i['m']]; a = math.radians(i['r']); x, z = i['x'], i['z']; d.ellipse([*T(x - r, z - r), *T(x + r, z + r)], fill=CL[i.get('t', 0)] if i['a'] == 'house' and i['m'] not in dict((s[0], 1) for s in SPECIAL) else (222, 70, 50), outline=(50, 34, 30), width=2); d.line([T(x, z), T(x - math.sin(a) * r, z - math.cos(a) * r)], fill=(255, 240, 200), width=4); d.text(T(x - 9, z - 5), i['m'], fill=(255, 255, 255))
    im.save(D + '/chk/_plan.jpg', quality=88)
