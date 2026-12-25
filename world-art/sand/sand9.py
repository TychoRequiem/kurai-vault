"""Sand village kit, ninth file (2026-12-23, round four): old wall and pillars, well, caravan rest, training ring, yard gate, weapon rack, sandstone training rocks, thicker rock arch, rock pass and way stone.
heavy.ps1 blender sand9.py <log> prev|export <file> <names>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sand, sand2, sand5, sand6, sand7, sand8
from sand6 import *
from sand import noren, sail
from sand5 import n3, ss, cl
from sand2 import mudwall, vjar, hangcloth
from mathutils import noise as NZ
sand.seat = lambda k, *a, **b: k
TILE.update(glow=8, iron=8, bronze=8, paper=8, strata=30)

def grid(k, mat, G, col, uv, flip=False):
    """patch from a grid of points; col(i,j) and uv(i,j) per point"""
    for i in range(len(G) - 1):
        for j in range(len(G[0]) - 1):
            I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; I = I[::-1] if flip else I; q = [G[a][b] for a, b in I]
            if min((q[1] - q[0]).length, (q[2] - q[1]).length, (q[3] - q[2]).length, (q[0] - q[3]).length) < 1e-5: q = [p for n, p in enumerate(q) if (p - q[n - 1]).length > 1e-5]; I = I[:len(q)]
            if len(q) > 2: k.poly(mat, q, [uv(a, b) for a, b in I], [col(a, b) for a, b in I])

def drum(k, c, R, r, h, sd, jag=0, mat='strata', flutes=9, col=1.0):
    """one worn stone drum of a pillar; axis = R z; jag > 0 breaks the top"""
    T = TILE[mat]; N = 36; Z = [0, .10, .5, .9, 1.0]; B = [.94, 1, 1, 1, .94]; c = V(c)
    def P(i, j):
        a = 2 * pi * i / N; x, y = math.cos(a), math.sin(a); rr = r * B[j] * (1 - .045 * abs(math.cos(flutes * a / 2)) ** 6 - .05 * max(0, n3(x * 1.6 + sd, y * 1.6, Z[j] * h * .5)) * 3); z = Z[j] * h
        if jag: z -= Z[j] * jag * (.5 + n3(x * 1.3 + sd * 2, y * 1.3, 4) + .5 * n3(x * 4 + sd, y * 4, 1))
        return c + R @ V((rr * x, rr * y, z))
    G = [[P(i, j) for j in range(5)] for i in range(N + 1)]; U_ = max(1, round(2 * pi * r / T * 2) / 2)
    grid(k, mat, G, lambda i, j: col * (.7, .92, 1, .95, .75)[j] * (1 + .08 * n3(i * .5, j, sd)), lambda i, j: (U_ * i / N + sd * .13, Z[j] * h / T + sd * .29), False)
    for j, s in ((4, 1), (0, -1)):
        m = sum((G[i][j] for i in range(N)), V((0, 0, 0))) / N + R @ V((0, 0, (-.25 * jag if s > 0 else 0)))
        for i in range(N): q = [G[i][j], G[i + 1][j], m]; q = q if s > 0 else q[::-1]; k.poly(mat, q, [((p - c).dot(R @ V((1, 0, 0))) / T + .3, (p - c).dot(R @ V((0, 1, 0))) / T + .3) for p in q], .9 * col)
I3_ = Matrix.Identity(3)
def rotm(x=0, y=0, z=0): return Matrix.Rotation(math.radians(z), 3, 'Z') @ Matrix.Rotation(math.radians(y), 3, 'Y') @ Matrix.Rotation(math.radians(x), 3, 'X')
def rubble(k, pts, sd, s0=.8, s1=2.0):
    r_ = random.Random(sd)
    for x, y in pts: s = r_.uniform(s0, s1); k.box('strata', (x, y, s * .22), (s * r_.uniform(1, 1.6), s, s * .8), (r_.uniform(-25, 25), r_.uniform(-25, 25), r_.uniform(0, 180)), .18 * s, r_.uniform(.8, 1))
def plinth(k, x, y, s, sd):
    k.box('strata', (x, y, .1), (s * 2.9, s * 2.9, 2.4), (0, 0, 4 * sd), .22, .85); k.box('strata', (x, y, 1.65), (s * 2.45, s * 2.45, .9), (0, 0, 4 * sd), .2, 1)
def column(k, x, y, n, r, sd, lean=0, a=0, band=None, jag=2.2):
    R = rotm(0, lean, a); p = V((x, y, 1.9)); r_ = random.Random(sd)
    for i in range(n):
        h = r_.uniform(2.5, 3.1); last = i == n - 1; o = V((r_.uniform(-.12, .12), r_.uniform(-.12, .12), 0)); drum(k, p + R @ o, R @ rotm(0, 0, r_.uniform(0, 40)), r * (1 - .02 * i), h, sd * 7 + i, jag if last else 0)
        if band == i: k.ring('trim', [(r * 1.0, p.z + h * .35), (r * 1.035, p.z + h * .38), (r * 1.035, p.z + h * .62), (r * 1.0, p.z + h * .65)], 32, (p.x, p.y), None, [.7, 1, 1, .7]) if not lean else None
        p = p + R @ V((0, 0, h - .03))
def pillar_a():
    """tall broken pillar on a square foot, painted band half worn"""
    k = Kit('pillar_a'); plinth(k, 0, 0, 2.3, 1); column(k, 0, 0, 5, 2.2, 3, band=3); rubble(k, [(3.9, 1.6), (4.6, -.6), (-3.8, 2.4), (1.2, -4.2)], 4); k.cyl = []; k.bx = []; return k
def pillar_b():
    """stump with its fallen drums lying in a row"""
    k = Kit('pillar_b'); plinth(k, 0, 0, 2.3, 2); column(k, 0, 0, 2, 2.2, 11, jag=1.6)
    for i, (x, y, a) in enumerate(((6.2, -.6, 6), (9.3, -.2, -9), (13.2, .9, 24))): R = rotm(0, 90, a); drum(k, V((x, y, 1.75)) , R, 2.1, 2.7, 31 + i, 1.2 if i == 2 else 0)
    rubble(k, [(4.2, 2.6), (16.8, 2.2), (15.9, -.9), (-2.6, -3.9), (11.5, -2.9)], 9); k.cyl = []; k.bx = []; return k
def pillar_c():
    """leaning pillar, three drums"""
    k = Kit('pillar_c'); plinth(k, 0, 0, 2.2, 5); column(k, .1, 0, 3, 2.1, 19, lean=9, a=30, jag=2.6); rubble(k, [(3.6, 2.2), (4.9, .4), (2.4, 4.4), (-3.7, -1.2)], 12, .8, 1.7); k.cyl = []; k.bx = []; return k
def oldwall():
    """stretch of the old outer wall: rough courses, one arch still standing, the rest tumbled"""
    k = Kit('oldwall'); r_ = random.Random(8)
    def col(x, n, w=3.4, d=2.6, y=0):
        z = -1.4
        for c in range(n + 1):
            h = r_.uniform(1.55, 1.9); o = (w * .11 if c % 2 else -w * .11); ww = w * r_.uniform(.96, 1.02) * (.55 if c == n and r_.random() < .4 else 1); k.box('strata', (x + o, y + r_.uniform(-.08, .08), z + h / 2), (ww, d * r_.uniform(.94, 1.05), h - .05), (r_.uniform(-1.2, 1.2), r_.uniform(-1.2, 1.2), r_.uniform(-2, 2)), .16, r_.uniform(.8, 1)); z += h
        return z
    for i, n in enumerate((2, 3, 5, 6)): col(-17 + 3.4 * i, n)
    for x in (-3.4, 6.2): col(x, 5, 3.6, 3.2)
    cx, R = 1.4, 4.2; z0 = 8.3
    for i in range(9): a = pi * (i + .5) / 9; k.box('strata', (cx + (R + .85) * math.cos(a), 0, z0 + (R + .85) * math.sin(a) * .92), (1.95, 2.9, 1.72), (0, -math.degrees(a), 0), .16, r_.uniform(.85, 1))
    for x, z, w in ((-3.6, 9.4, 3.0), (-3.3, 11.1, 2.7), (-2.0, 12.6, 3.0), (.6, 14.1, 3.6), (3.6, 14.0, 2.4), (6.3, 9.4, 3.2)): k.box('strata', (x, 0, z), (w, 2.6, 1.7), (r_.uniform(-1.5, 1.5), r_.uniform(-1.5, 1.5), 0), .16, r_.uniform(.85, 1))
    for i, n in enumerate((4, 2, 1)): col(9.8 + 3.4 * i, n)
    rubble(k, [(19, 1), (20.5, -1.6), (13, -3), (10, 3), (16.4, 3.1), (-19.6, .6), (-14, -2.8), (-9, 3), (3.2, -3.4), (-1, 2.7)], 15, 1.0, 2.3); k.cyl = []; k.bx = []; return k
def well():
    """road well: stone ring, clay-footed frame with a roller, bucket on a rope, drinking basin"""
    k = Kit('well'); r_ = random.Random(2)
    for c in range(3):
        n = 15
        for i in range(n): a = 2 * pi * (i + .5 * (c % 2)) / n; k.box('strata', (3.2 * math.cos(a), 3.2 * math.sin(a), .3 + c * .98), (1.0, 1.36, .97 if c else 1.5), (0, 0, math.degrees(a)), .12, r_.uniform(.8, 1))
    k.ring('strata', [(2.75, -.5), (2.75, 2.8)][::-1], 28, (0, 0), 2, [.55, .3]); k.poly('water', [(2.78 * math.cos(2 * pi * i / 20), 2.78 * math.sin(2 * pi * i / 20), .9) for i in range(20)], [(.5 + .3 * math.cos(2 * pi * i / 20), .5 + .3 * math.sin(2 * pi * i / 20)) for i in range(20)], .7); k.ring('strata', [(6.0, -.6), (5.9, .22), (5.7, .3), (3.4, .34)], 30, (0, 0), 3, [.6, .9, .95, .8])
    for s in (-1, 1): k.ring('adobe', [(1.05, -.6), (.95, 1.2), (.7, 3.4), (.45, 3.7)], 12, (s * 4.6, 0), None, [.6, .95, 1, .9]); k.beam('timber', (s * 4.6, 0, 2.6), (s * 4.35, 0, 9.4), .55, .55, .07); k.beam('timber', (s * 4.4, 0, 7.0), (s * 2.9, 0, 8.7), .3, .3, .05)
    k.beam('timber', (-5.6, 0, 9.3), (5.6, 0, 9.3), .6, .6, .08); k.tube('timber', [V((-4.4, 0, 6.6)), V((4.4, 0, 6.6))], .42, 10, 1, True, 1); k.tube('rope', [V((-.7, 0, 6.6)), V((.7, 0, 6.6))], .56, 10, 1, True, 2)
    k.tube('timber', [V((5.0, 0, 6.6)), V((5.0, 0, 5.3))], .13, 6, 1, True, 1); k.tube('timber', [V((4.3, 0, 6.6)), V((5.1, 0, 6.6))], .16, 6, 1, True, 1); k.tube('rope', [V((.4, -.5, 6.5)), V((.4, -.5, 4.7))], .07, 5, 1, True, 1)
    k.ring('timber', [(0, 3.35), (.58, 3.35), (.75, 4.6), (.62, 4.6), (.55, 3.9), (0, 3.9)], 12, (.4, -.5), 2, [.6, .8, 1, .9, .6, .5]); k.tube('rope', [V((-.3, -.5, 4.5)), V((.4, -.5, 5.1)), V((1.1, -.5, 4.5))], .06, 5, 1, True, 1)
    sail(k, [V((-5.4, -4.2, 8.5)), V((5.4, -4.2, 8.5)), V((5.4, .2, 9.75)), V((-5.4, .2, 9.75))], 'ochre', .7, 7); [k.beam('timber', (s * 5.3, 0, 9.3), (s * 5.3, -4.3, 8.35), .26, .26, .04) for s in (-1, 1)]; [k.beam('timber', (s * 5.3, -4.2, -.8), (s * 5.3, -4.2, 8.6), .36, .36, .05) for s in (-1, 1)]; k.beam('timber', (-5.6, -4.2, 8.35), (5.6, -4.2, 8.35), .26, .26, .04)
    vjar(k, 6.6, 3.2, 0, 1.0, 'clayr'); vjar(k, 7.9, 1.7, 0, .75, 'adobe'); k.cyl = []; k.bx = []; return k
def rest():
    """caravan resting place: worn clay walls on three sides, big cloth over posts and wall, bench with cushions, mats, jars, saddle loads"""
    k = Kit('rest'); random.seed(12); mudwall(k, (-13, 7), (13, 7), 7.2, 1.9, .5, 4); mudwall(k, (-13, 7), (-13, -3.5), 5.6, 1.9, .9, 9); mudwall(k, (13, 7), (13, .5), 5.0, 1.9, 1.1, 14)
    X = (-10.5, -3.5, 3.5, 10.5)
    for i, x in enumerate(X): k.ring('adobe', [(.9, -.6), (.8, .6), (.45, 1.0)], 10, (x, -5.5), None, [.6, .95, .9]); k.beam('timber', (x, -5.5, -.4), (x, -5.5, 9.4), .5, .5, .07); k.beam('timber', (x, 6.2, 6.0), (x, 6.2, 8.3), .45, .45, .06); k.beam('timber', (x, 6.6, 8.15), (x, -6.2, 9.35), .34, .34, .05)
    k.beam('timber', (-11.4, -5.5, 9.25), (11.4, -5.5, 9.25), .4, .4, .06); k.beam('timber', (-11.4, 6.2, 8.1), (11.4, 6.2, 8.1), .4, .4, .06)
    G = lambda i, j: V((-11.2 + 22.4 * i / 24, 6.6 - 13.2 * j / 10, 8.45 + 1.22 * j / 10 - .7 * abs(math.sin(pi * 3 * (i / 24 - .031) / .938)) * math.sin(pi * j / 10) ** .7)); sheet(k, G, 24, 10, lambda i, j: ('cloth', 'linen')[(i // 3) % 2], .1)
    H = lambda i, j: V((-11.2 + 22.4 * i / 24, -6.62 - .06 * j, 9.66 - (.55 + .5 * abs(math.sin(pi * i / 3))) * j)); sheet(k, H, 24, 1, lambda i, j: ('cloth', 'linen')[(i // 3) % 2], .08)
    k.box('adobe', (0, 5.0, .75), (21, 2.4, 1.9), None, .25)
    for x, m in ((-8.2, 'cloth'), (-5.4, 'ochre'), (-1.4, 'linen'), (1.6, 'cloth'), (6.0, 'ochre'), (8.6, 'cloth')): k.box(m, (x, 4.9, 1.92), (2.4, 2.0, .5), (0, 0, U(-6, 6)), .2); k.box(m, (x + U(-.2, .2), 5.75, 2.7), (2.0, .6, 1.4), (-14, 0, U(-6, 6)), .22, .9)
    for x, y, w, d, a, m, e in ((-5.6, .2, 7.2, 5.0, 3, 'cloth', 'ochre'), (3.6, .6, 6.4, 4.8, -5, 'ochre', 'linen')): k.box(e, (x, y, .12), (w, d, .16), (0, 0, a), .04); k.box(m, (x, y, .17), (w - .9, d - .9, .16), (0, 0, a), .04)
    P = sand6.table(k, -5.6, .2, 3.6, 2.2, 3, 1.4, .24); vjar(k, 10.4, 3.4, 0, 1.15, 'clayr'); vjar(k, 11.0, 1.4, 0, .85, 'adobe'); vjar(k, -11.2, -1.6, 0, 1.0, 'clayo'); sand5.bundle(k, 8.6, -1.6, 0, 1.1, 'linen', 20); sand5.bundle(k, 9.3, -.3, 1.5, .85, 'cloth', -30); sand7.crate(k, 10.6, -3.3, 0, 2.4, 12)
    k.cyl = []; k.bx = []; return k
def ringkerb():
    """trodden training ring: worn sand floor, kerb of flat stones with four openings, four wrapped posts"""
    k = Kit('ringkerb'); R = [0, 2, 4, 6, 8, 10, 12, 13.4, 14.6]; N = 48; P = lambda i, j: V((R[j] * math.cos(2 * pi * i / N), R[j] * math.sin(2 * pi * i / N), .16 if j < 7 else .10 if j < 8 else -.25))
    G = [[P(i, j) for j in range(9)] for i in range(N + 1)]; c = lambda i, j: cl(.55, 1.0, (.86, .80, .74, .70, .72, .76, .84, .9, 1)[j] + .16 * n3(math.cos(2 * pi * i / N) * R[j] * .3, math.sin(2 * pi * i / N) * R[j] * .3, 2)); grid(k, 'dune', [[G[i][j] for j in range(9)][::-1] for i in range(N + 1)], lambda i, j: c(i, 8 - j), lambda i, j: (G[i][8 - j].x / 18, G[i][8 - j].y / 18))
    r_ = random.Random(6)
    for i in range(44):
        a = 360 * (i + .5) / 44; d = min(abs((a - q + 180) % 360 - 180) for q in (0, 90, 180, 270))
        if d < 9: continue
        t = math.radians(a); q = 14.5 + r_.uniform(-.2, .2); k.box('strata', (q * math.cos(t), q * math.sin(t), .08), (1.15 * r_.uniform(.85, 1.15), 1.85 * r_.uniform(.85, 1.05), .8), (r_.uniform(-4, 4), r_.uniform(-4, 4), a), .16, r_.uniform(.82, 1))
    for a in (45, 135, 225, 315):
        t = math.radians(a); x, y = 16 * math.cos(t), 16 * math.sin(t); k.ring('adobe', [(.95, -.6), (.85, .5), (.45, .9)], 10, (x, y), None, [.6, .95, .9]); k.tube('timber', [V((x, y, 0)), V((x, y, 5.0))], .34, 9, 1, True, 1)
        for z, m in ((3.0, 'cloth'), (3.45, 'linen'), (3.9, 'cloth')): k.ring(m, [(.33, z), (.42, z + .04), (.42, z + .42), (.33, z + .46)], 12, (x, y), 1, [.8, 1, 1, .8])
    k.cyl = []; k.bx = []; return k
def yardgate():
    """entrance of the training yard: two clay posts, double beam, short split curtain"""
    k = Kit('yardgate')
    for s in (-1, 1): k.ring('adobe', [(1.55, -1), (1.45, 1.0), (1.2, 1.8), (1.05, 6.0), (1.0, 8.6), (1.35, 8.9), (1.35, 9.6), (1.0, 9.9), (0, 10.1)], 18, (s * 5.6, 0), None, [.55, .85, .95, 1, .9, .95, 1, 1, 1]); k.ring('trim', [(1.0, 7.3), (1.12, 7.35), (1.12, 8.0), (1.0, 8.05)], 18, (s * 5.6, 0), None, [.8, 1, 1, .8])
    k.beam('timber', (-7.6, 0, 9.0), (7.6, 0, 9.0), .8, .75, .1); k.beam('timber', (-6.4, 0, 7.75), (6.4, 0, 7.75), .5, .5, .07); [k.box('timber', (x, 0, 8.4), (.4, .4, .9), None, .05) for x in (-2.4, 0, 2.4)]
    [hangcloth(k, -3.3 + 2.2 * i, 0, 7.55, 2.05, 1.7, ('cloth', 'linen')[i % 2]) for i in range(4)]; k.cyl = []; k.bx = []; return k
def armrack():
    """rack with practice swords and spears, round straw shields hung on its side"""
    k = Kit('armrack'); r_ = random.Random(3)
    for s in (-1, 1): k.box('timber', (s * 4.4, 0, .1), (.7, 3.0, .5), None, .08); k.beam('timber', (s * 4.4, 0, -.4), (s * 4.4, 0, 6.6), .45, .45, .06); k.beam('timber', (s * 4.4, 1.2, .2), (s * 4.4, .1, 3.4), .26, .26, .04)
    for z in (1.0, 3.4, 5.7): k.beam('timber', (-5.0, 0, z), (5.0, 0, z), .3, .36, .05)
    for i in range(6): x = -3.8 + .8 * i; R = rotm(-9 + r_.uniform(-2, 2), r_.uniform(-3, 3), 0); k.box('timber', (x, -.55, 3.2), (.22, .16, 4.6), R, .05, r_.uniform(.9, 1.25)); k.box('cloth' if i % 2 else 'linen', V((x, -.55, 3.2)) + R @ V((0, 0, 1.75)), (.28, .22, 1.1), R, .06)
    for i in range(3): x = 1.4 + .85 * i; k.tube('timber', [V((x, -1.0, .1)), V((x + .1, -.25, 8.4))], .13, 7, 1, True, 1); k.ring('iron', [(.12, 8.2), (.26, 8.7), (0, 10.0)], 4, (x + .1, -.22), 1); k.tube('cloth', [V((x + .1, -.27, 7.7)), V((x + .1, -.25, 8.2))], .19, 7, 1, True, 1)
    k.cyl = []; k.bx = []; return k
def trainrock(name, sd, h):
    """sandstone cap for one training rock: sits over the pulled rock, its ropes stay visible in the waist"""
    k = Kit(name); T = 20; N = 40; Z = [0, .12, .26, .36, .5, .64, .78, .9, 1]; W = [1.0, 1.03, .97, .88, .87, .93, .84, .66, .40]
    def P(i, j):
        a = 2 * pi * i / N; x, y = math.cos(a), math.sin(a); q = max(x * math.cos(b) + y * math.sin(b) for b in [sd + 2 * pi * m / 7 + .25 * math.sin(m * 3 + sd) for m in range(7)]); t = Z[j]
        r = 6.35 * W[j] * min(1.04, .92 / q) * (1 + .13 * n3(x * 1.4 + sd, y * 1.4, t * 2.2) + .05 * n3(x * 5, y * 5 + sd, t * 6)); return V((r * x + 1.0 * n3(sd, 0, 0) * t, r * y, (h * t + (1.5 * n3(x * 1.2 + sd, y * 1.2, 7) if t > .6 else 0)) - .4))
    G = [[P(i, j) for j in range(9)] for i in range(N + 1)]; grid(k, 'strata', G, lambda i, j: (.62, .85, .95, .7, .72, .98, 1, 1, .98)[j] * (1 + .1 * n3(i * .45, j * .8, sd)), lambda i, j: (2 * i / N, Z[j] * h * 1.25 / T))
    m = sum((G[i][8] for i in range(N)), V((0, 0, 0))) / N + V((0, 0, .35))
    for i in range(N): q = [G[i][8], G[i + 1][8], m]; k.poly('strata', q, [(p.x / T, p.y / T) for p in q], .98)
    k.cyl = []; k.bx = []; return k
def span_b():
    """the outer rock bridge again, with a heavy belly, buttressed ends and hanging noses"""
    k = Kit('span_b'); sd, W, z0, zt, wy, th, skew = 7, 92, 26, 70, 27, 23, -14; T = 48; n = 56; seg = 30; R = []
    for i in range(n + 1):
        t = i / n; x = -W + 2 * W * t; e = abs(2 * t - 1); top = zt + 5 * e ** 2 + 2.2 * n3(x * .05, sd); bot = z0 + (zt - th - z0) * (1 - e ** 2.3) ** .5 if e < 1 else z0; bot = min(bot, top - th * .8) - 9 * max(0, n3(x * .055 + 3, sd, 2)) * (1 - e); y0 = skew * (2 * t - 1) + 4 * n3(x * .03, sd, 4); w = wy * (1 + .3 * e ** 2) * (1 + .25 * n3(x * .07, sd, 9)); L = []
        for j in range(seg):
            a = 2 * pi * j / seg; c, s = math.cos(a), math.sin(a); u = math.copysign(abs(c) ** .62, c); v = math.copysign(abs(s) ** .7, s); z = (top + bot) / 2 + v * (top - bot) / 2; y = y0 + u * w / 2 * (1 - .34 * (v < 0) * abs(v)); o = 2.0 * n3(x * .09, z * .13, y * .1 + sd) + 1.0 * math.sin(z * .55 + 2 * n3(x * .04, sd)) + .7 * n3(x * .3, z * .3, y * .3)
            dz = -5.5 * max(0, n3(x * .16, y * .16, sd)) * (v < -.5); L.append(V((x, y + o * u, z + o * v * .8 + dz)))
        R.append(L)
    for i in range(n):
        for j in range(seg):
            J = (j + 1) % seg; q = [R[i][j], R[i][J], R[i + 1][J], R[i + 1][j]]; nn = (q[1] - q[0]).cross(q[3] - q[0]); up = abs(nn.normalized().z) > .72 if nn.length > 1e-6 else True; uv = [(p.x / T, p.y / T) for p in q] if up else [(p.x / T, p.z / T) for p in q]; k.poly('strata', q[::-1], uv[::-1], [cl(.55, 1, .62 + (p.z - (zt - th - 6)) / th * .7) for p in q[::-1]])
    for L, rev in ((R[0], False), (R[-1], True)):
        c = sum(L, V((0, 0, 0))) / seg
        for j in range(seg): q = [c, L[j], L[(j + 1) % seg]]; q = q[::-1] if not rev else q; k.poly('strata', q[::-1], [(p.y / T, p.z / T) for p in q[::-1]], .8)
    k.cyl = []; k.bx = []; return k
def waves(k, c, s, mat='horn', y=0):
    """own road mark: three wave lines under a small round, in relief on a board facing -y"""
    c = V(c)
    for i, (z, w) in enumerate(((.35, .72), (-.1, 1.0), (-.55, .72))): k.tube(mat, [c + V((s * w * (-1 + 2 * q / 16), -.06 + y, s * (z + .13 * math.sin(q / 16 * 4 * pi + i)))) for q in range(17)], .06 * s + .03, 6, 1, True, 1)
    k.disc(mat, c + V((0, -.04 + y, .82 * s)), (0, -1, 0), .17 * s, .1, 14)
def waystone():
    """way stone at the fork: carved stone with a board pointing to the pass (+x), lamp on the other side"""
    k = Kit('waystone'); k.box('strata', (0, 0, .2), (4.0, 3.4, 1.8), (0, 0, 6), .25, .85); S = [(-1.25, -.85), (1.25, -.85), (1.25, .85), (-1.25, .85)]
    for i in range(4): z = .9 + 1.9 * i; w = 1 - .07 * i; k.box('strata', (.05 * (-1) ** i, 0, z + .95), (2.6 * w, 1.9 * w, 1.86), (0, 0, (-1) ** i * 2), .16, .9 + .03 * i)
    k.box('strata', (0, 0, 8.75), (2.9, 2.3, .6), (0, 0, 3), .2, 1); k.ring('trim', [(0, 0)], 3) if False else None
    B = [(-1.6, 5.4), (4.4, 5.4), (5.5, 6.6), (4.4, 7.8), (-1.6, 7.8)]; f, b = [V((x, -1.28, z)) for x, z in B], [V((x, -1.0, z)) for x, z in B]; T = 8
    k.poly('trim', f, [(p.x / T, p.z / T) for p in f], 1); k.poly('trim', b[::-1], [(p.x / T, p.z / T) for p in b[::-1]], .8); [k.poly('trim', [f[(i + 1) % 5], f[i], b[i], b[(i + 1) % 5]], [(0, 0), (.4, 0), (.4, .05), (0, .05)], .85) for i in range(5)]; waves(k, (1.6, -1.28, 6.5), 1.05)
    k.beam('timber', (0, 0, 7.2), (-2.9, 0, 7.2), .3, .3, .05); k.tube('iron', [V((-2.6, 0, 7.1)), V((-2.6, 0, 6.5))], .05, 5); k.ring('paper', [(.35, 4.7), (.72, 5.05), (.82, 5.6), (.72, 6.15), (.35, 6.5)], 14, (-2.6, 0), 1); k.ring('iron', [(0, 4.62), (.42, 4.62), (.42, 4.75)], 12, (-2.6, 0), 1); k.ring('iron', [(.42, 6.45), (.42, 6.58), (0, 6.6)], 12, (-2.6, 0), 1); rubble(k, [(2.6, 1.4), (-2.3, 1.7), (3.1, -.8)], 5, .6, 1.2); k.cyl = []; k.bx = []; return k
def rockpass():
    """mouth of the rock pass towards the coast: arched cut in a rock shoulder, timber frame, carved board, dark inside. Front = -y, mouth at y=0, 30 deep"""
    k = Kit('rockpass'); hw, top = 9.0, 16.0; A = [(-hw, -3), (-hw, 0), (-hw, 4), (-hw, 7.5)] + [(-hw * math.cos(pi * i / 14), 7.5 + (top - 7.5) * math.sin(pi * i / 14)) for i in range(1, 14)] + [(hw, 7.5), (hw, 4), (hw, 0), (hw, -3)]
    S = [(30, 0), (24, 0), (18, 0), (12, 0), (7, 0), (3, .1), (.8, .7), (-.4, 2.0), (-.2, 4.5), (1.5, 8), (4.5, 11.5), (9, 14.5), (15, 16.5), (22, 18), (30, 19)]; T = 48; n = len(A); G = []
    for i, (x, z) in enumerate(A):
        a = pi * i / (n - 1); d = V((-math.cos(a) * 1.25, 0, math.sin(a) * 1.05)); L = []
        for j, (y, o) in enumerate(S): q = 1.1 if j < 6 else 1.1 + min(3.2, o * .4); e = n3(x * .13, z * .13 + 5, y * .10 + o * .11); f = n3(x * .32, z * .32, y * .25 + o * .3); p = V((x, y, z)) + d * (o * (1 + .28 * n3(a * 1.6, 3, 1) if o else 0)); s = q * (e * 1.3 + f * .55); p += V((math.copysign(1, x if abs(x) > .1 else 1) * abs(d.x) * s * (-1 if j < 6 else 1), -s * .7 if j > 5 else 0, d.z * s * (-1 if j < 6 else 1))); L.append(p)
        G.append(L)
    ln = [0]
    for j in range(1, len(S)): ln.append(ln[-1] + sum((G[i][j] - G[i][j - 1]).length for i in range(n)) / n)
    al = [0]
    for i in range(1, n): al.append(al[-1] + (G[i][9] - G[i - 1][9]).length)
    dk = [.05, .10, .2, .36, .56, .75, .9, 1, 1, .98, .97, 1, 1, 1, 1]
    def uv(i, j): p = G[i][j]; return (al[i] / T, ln[j] / T) if j > 6 and abs(p.x) < 14 and p.z > 14 else ((p.y + p.x * .3) / T, p.z / T) if j != 7 and j != 8 else (p.x / T, p.z / T)
    grid(k, 'strata', G, lambda i, j: dk[j], lambda i, j: (al[i] / T, ln[j] / T), False)
    fq(k, 'dark', [(-hw - 1.5, 29.6, -3), (hw + 1.5, 29.6, -3), (hw + 1.5, 29.6, top + 1.5), (-hw - 1.5, 29.6, top + 1.5)], (0, -1, 0), .3)
    for y in (2.6, 12.5):   # timber frames
        for s in (-1, 1): k.beam('timber', (s * 7.7, y, -.8), (s * 7.3, y, 11.4), .9, .9, .1, .95 if y < 5 else .5); k.beam('timber', (s * 7.4, y, 8.6), (s * 5.0, y, 11.3), .5, .5, .07, .95 if y < 5 else .5)
        k.beam('timber', (-8.6, y, 11.7), (8.6, y, 11.7), 1.0, .95, .1, 1 if y < 5 else .5)
    B = V((0, 2.0, 13.4)); k.box('trim', B, (6.2, .4, 2.6), None, .08); waves(k, B + V((0, -.2, -.05)), 1.15); [k.beam('timber', (s * 2.6, 2.2, 11.9), (s * 2.6, 2.2, 14.9), .3, .3, .04) for s in (-1, 1)]
    k.cyl = []; k.bx = []; return k
S9 = dict(pillar_a=pillar_a, pillar_b=pillar_b, pillar_c=pillar_c, oldwall=oldwall, well=well, rest=rest, ringkerb=ringkerb, yardgate=yardgate, armrack=armrack, trainrock_a=lambda: trainrock('trainrock_a', 1.3, 8.6), trainrock_b=lambda: trainrock('trainrock_b', 4.1, 7.6), trainrock_c=lambda: trainrock('trainrock_c', 7.7, 9.4), span_b=span_b, waystone=waystone, rockpass=rockpass)
sand.SAND.clear(); sand.SAND.update(S9)
if __name__ == '__main__': sand.run()
