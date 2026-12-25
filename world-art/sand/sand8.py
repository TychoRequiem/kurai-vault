"""Sand village kit, eighth file (2026-12-23, round two): own plaster colours inside the walk-in houses (lin_*), four own shop interiors (in_*), trim for the beehive houses, trough and saddle packs.
heavy.ps1 blender sand8.py <log> export <file> <names>.   lin_*/in_*/beetrim use the same pivot as their house. Materials of lin_*: horn = wall plaster, clayr = lower band, trim = painted line."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sand, sand2, sand5, sand6
from sand6 import *
from sand import Tw, noren, sail
from mathutils import noise as NZ
sand.seat = lambda k, *a, **b: k   # these pieces belong to a house that is already placed
TILE.update(glow=8, iron=8, bronze=8, paper=8)
def disp(k, am, f=.05):
    """same unevenness as wob() gives the house, so the lining follows its wall"""
    d = lambda p: V((NZ.noise(p * f + V((3, 0, 0))), NZ.noise(p * f + V((0, 7, 0))), .25 * NZ.noise(p * f + V((0, 0, 11))))) * am * 2 * min(1, max(0, p.z / 6)); k.m = {m: [([V(q) + d(V(q)) for q in P[0]], *P[1:]) for P in L] for m, L in k.m.items()}; k.cyl = []; k.bx = []; return k
def lining(name, c, ri, holes, zt, zc, seg, am, f=.05, hb=3.9, band=True, zig=0, bulge=None, z0u=4.62, tw=()):
    k = Kit(name); r = ri - .16; H = [(math.radians(a), math.radians(b)) for a, b in sorted(holes)]; ln = .42
    lv = [('clayr', .2, 2.0), ('clayr', 2.0, hb), ('trim', hb, hb + ln), ('horn', hb + ln, zt)] if band else [('horn', z0u, zt)]; T = 16
    P = lambda q, g, z: V((c[0] + q * math.cos(g), c[1] + q * math.sin(g), z))
    for j in range(len(H)):
        a, b = H[j][1], H[(j + 1) % len(H)][0] + (2 * pi if j == len(H) - 1 else 0); sg = max(3, round((b - a) / (2 * pi) * seg)); u = max(1, round((b - a) * ri / T))
        for m, z0, z1 in lv:
            o = r - (.07 if m == 'trim' else 0); k.ring(m, [(o, z0), (o, z1)], sg, c, u, [.62 if z0 < 1 else .95, .95], b, a)
            if m == 'trim': k.ring(m, [(r, z1), (o, z1)][::-1], sg, c, u, [1, .8], b, a); k.ring(m, [(r, z0), (o, z0)], sg, c, u, [.6, .6], b, a)
            for g, s in ((a, 1), (b, -1)): fq(k, m, [P(ri + .1, g, z0), P(o, g, z0), P(o, g, z1), P(ri + .1, g, z1)], V((math.sin(g), -math.cos(g), 0)) * s, .8)
        if zig:   # painted row of small triangles above the band
            n = int((b - a) * ri / 1.5)
            for i in range(n):
                g0 = a + (b - a) * (i + .12) / n; g1 = a + (b - a) * (i + .88) / n; gm = (g0 + g1) / 2; q = [P(r - .1, g0, hb + ln + .22), P(r - .1, g1, hb + ln + .22), P(r - .1, gm, hb + ln + 1.15)]; k.poly('trim', q[::-1], [(0, 0), (.1, 0), (.05, .1)][::-1], 1)
    U_ = max(1, round(2 * pi * ri / T)); k.ring('horn', [(r, zt), (r, zc - .05)], seg, c, U_, [.95, .72], 2 * pi, 0); k.ring('horn', [(ri + .1, zt), (r, zt)][::-1], seg, c, U_, [.7, .7], 0, 2 * pi) if False else None
    for a, b in H:
        m = max(2, int((b - a) * ri / 2)); [fq(k, 'horn', [P(ri + .1, a + (b - a) * q / m, zt), P(r, a + (b - a) * q / m, zt), P(r, a + (b - a) * (q + 1) / m, zt), P(ri + .1, a + (b - a) * (q + 1) / m, zt)], (0, 0, -1), .7) for q in range(m)]
    if bulge:   # side tower that swells into the room gets the same coat
        bx, by, br = bulge; A = [i for i in range(-180, 541) if math.hypot(bx + br * math.cos(math.radians(i)), by + br * math.sin(math.radians(i))) < ri + .1]; A = [i for i in A if i + 360 not in A or i - 360 in A or True]; m0 = math.degrees(math.atan2(c[1] - by, c[0] - bx)); hw = max(abs((i - m0 + 180) % 360 - 180) for i in A); a, b = math.radians(m0 - hw), math.radians(m0 + hw)
        for m, z0, z1 in lv + [('horn', zt, zc - .05)]: o = .07 if m == 'trim' else 0; k.ring(m, [(br + o - .02, z0), (br + o, z0 + .01), (br + o, z1 - .01), (br + o - .02, z1)], 14, (bx, by), 1, [.62 if z0 < 1 else .95, .95, .95, .95], a, b)
    if band:   # floor with straight texture (the old one ran together in the middle)
        q = [V((c[0] + (ri - .1) * math.cos(2 * pi * i / 48), c[1] + (ri - .1) * math.sin(2 * pi * i / 48), .235)) for i in range(48)]; k.poly('adobe', q, [((p.x + .37 * p.y) / 19, (p.y - .37 * p.x) / 19) for p in q], .86)
    for a, R0 in tw:   # the hall's three side towers: coat over the outside windows that end up in the room
        t = math.radians(a); bx, by = 43 * math.cos(t), 43 * math.sin(t); w = math.radians(71); k.ring('horn', [(R0 - .3, z0u - .06), (R0 + 1.15, z0u), (R0 + 1.6, 10), (R0 + 1.6, 14), (R0 + 1.4, zc - .05)], 22, (bx, by), 4, [.6, .85, .95, .95, .75], t + pi - w, t + pi + w)
    return disp(k, am, f)
C0 = (0, 4.6)
def lin_shop(): return lining('lin_shop', C0, 13, [(-132, -81), (-70, -48)], 10.4, 14.6, 40, .3, zig=1)
def lin_tea(): return lining('lin_tea', (0, 0), 17.6, [(-100, -80), (-66, -34), (-146, -114)], 9.8, 13.6, 44, .3, zig=1)
def lin_clinic(): return lining('lin_clinic', (0, 0), 16.4, [(-100.5, -79.5)], 10.0, 13.4, 42, .3, bulge=(-17, 9, 7.35))
def lin_hall(): return lining('lin_hall', (0, 0), 40, [(-101.5, -78.5)], 14.5, 19, 64, .55, .03, band=False, z0u=5.0, tw=((-28, 15), (152, 17), (66, 13)))
def lin_dojo(): return lining('lin_dojo', (0, 0), 22.6, [(-104.5, -75.5)], 11.6, 16.2, 48, .35, .03, band=False)
# ---------- shop interiors: door at -59 deg, counter along the front left, wall radius 12.7 round (0, 4.6)
def W(a, r=12.7): g = math.radians(a); return Fr(V((C0[0] + r * math.cos(g), C0[1] + r * math.sin(g), .2)), (-math.cos(g), -math.sin(g), 0))
def base(name, sd, rug, edge, lamps=((0, 0),)):
    I = Kit(name); random.seed(sd); I.cyl = []; I.bx = []
    for q in (.3, 1.35, 2.4): I.beam('timber', (-12.4 * math.cos(q), 4.6 - 12.4 * math.sin(q), 14.1), (12.4 * math.cos(q), 4.6 + 12.4 * math.sin(q), 14.1), .6, .7, .08, .7)
    for q, r in lamps: x, y = r * math.cos(q), 4.6 + r * math.sin(q); I.beam('iron', (x, y, 14.0), (x, y, 12.3), .1, .1, 0); I.ring('paper', [(.4, 10.3), (.8, 10.8), (.9, 11.4), (.7, 12.0), (.35, 12.3)], 12, (x, y), 1, [.85, 1, 1, 1, .9]); I.ring('timber', [(0, 12.3), (.45, 12.3), (.45, 12.45), (0, 12.46)], 10, (x, y), 1)
    if rug: I.ring(edge, [(5.0, .24), (5.0, .31), (4.2, .33)], 28, (1, 5), 2, [.8, 1, 1]); I.ring(rug, [(4.2, .33), (0, .35)], 28, (1, 5), 1)
    return I
def bowl(I, p, s=.42, m='horn'): I.ring(m, [(.45 * s, p.z), (.5 * s, p.z + .12 * s), (s, p.z + .75 * s), (.88 * s, p.z + .75 * s), (.4 * s, p.z + .3 * s), (0, p.z + .28 * s)], 10, (p.x, p.y), 1, [.6, .8, 1, 1, .7, .6])
def sack(I, x, y, s=1.0, m='linen', z=.2): I.ring(m, [(.75 * s, z), (1.05 * s, z + .5 * s), (1.0 * s, z + 1.4 * s), (.5 * s, z + 2.0 * s), (.28 * s, z + 2.15 * s), (.5 * s, z + 2.55 * s), (.3 * s, z + 2.5 * s), (0, z + 2.3 * s)], 12, (x, y), 1, [.55, .9, 1, .95, .6, 1, .7, .5])
def crate(I, x, y, a, s=2.2, z=.2):
    R = Matrix.Rotation(math.radians(a), 3, 'Z'); P = lambda u, v, q: V((x, y, z)) + R @ V((u, v, q)); I.box('timber', P(0, 0, s * .5), (s, s, s - .1), R, .06, .85); [I.box('timber', P(p * s * .5, q * s * .5, s * .5), (.3, .3, s), R, .04) for p in (-1, 1) for q in (-1, 1)]; return P
def in_noodle():
    """kitchen of a noodle house: clay stove with two kettles and a hood, drying rack, low tables"""
    I = base('in_noodle', 41, None, None, ((2.2, 5.4), (.1, 5.6))); f = W(90, 11.4)
    I.box('clayo', f(0, .2, 1.5), (8.4, 3.0, 3.0), f.R, .25); I.box('clayo', f(0, -.9, 3.6), (8.4, .8, 2.0), f.R, .2, .9)
    for x in (-2.2, 2.2):
        I.box('dark', f(x, 1.66, 1.1), (1.7, .14, 1.5), f.R); I.box('glow', f(x, 1.70, .72), (1.3, .12, .5), f.R); [I.box('clayo', f(x + s * 1.02, 1.76, 1.15), (.34, .3, 1.9), f.R, .08) for s in (-1, 1)]; I.box('clayo', f(x, 1.76, 2.1), (2.4, .32, .36), f.R, .08)
        p = f(x, .3, 0); I.ring('iron', [(.9, 3.0), (1.25, 3.4), (1.2, 4.1), (1.32, 4.25), (1.1, 4.25), (1.0, 3.9), (0, 3.85)], 16, (p.x, p.y), 1, [.6, .8, 1, 1, .7, .5, .4])
    I.ring('linen', [(0, 3.95), (1.0, 3.93)][::-1], 14, tuple(f(-2.2, .3, 0).xy), 1, [.9, 1])
    # hood: tapered clay funnel up to the ceiling
    A = [f(-4.2, -1.2, 6.9), f(4.2, -1.2, 6.9), f(4.2, 1.9, 6.9), f(-4.2, 1.9, 6.9)]; B = [f(-1.3, -1.2, 14.0), f(1.3, -1.2, 14.0), f(1.3, .5, 14.0), f(-1.3, .5, 14.0)]
    for i, n in ((1, f.d), (2, f.n), (3, -f.d)): fq(I, 'clayo', [A[i], A[(i + 1) % 4], B[(i + 1) % 4], B[i]], n + UPZ * .1, [.95, .95, .7, .7])
    fq(I, 'dark', A, (0, 0, -1), .6); I.box('timber', f(0, 1.95, 6.95), (8.8, .3, .5), f.R, .05); [I.box('timber', f(s * 4.25, .4, 6.95), (.3, 3.3, .5), f.R, .05) for s in (-1, 1)]; [I.beam('timber', f(s * 4.25, 1.8, 0), f(s * 4.25, 1.8, 6.8), .35, .35, .05) for s in (-1, 1)]
    for i in range(5): x = -3 + 1.5 * i; I.beam('iron', f(x, 2.15, 6.8), f(x, 2.15, 5.6), .07, .07, 0); I.ring('iron', [(0, 5.0), (.35, 5.15), (.38, 5.5), (0, 5.45)], 8, tuple(f(x, 2.15, 0).xy), 1)
    # noodles drying on a rack
    f = W(38, 11.2); [I.beam('timber', f(s * 2.6, 0, 0), f(s * 2.6, 0, 6.6), .28, .28, .04) for s in (-1, 1)]; [I.box('timber', f(s * 2.6, 0, .15), (.35, 2.0, .3), f.R, .05) for s in (-1, 1)]
    for z in (6.4, 3.4):
        I.beam('timber', f(-2.9, 0, z), f(2.9, 0, z), .2, .2, .03)
        for i in range(11): x = -2.2 + .44 * i; L = U(2.1, 2.6); [I.box('horn', f(x, s * .13, z - L / 2 + .08), (.26, .05, L), f.R, 0, U(.85, 1)) for s in (-1, 1)]
    shelf(I, W(136), 6.4, 8.4, 4); [sack(I, *W(a, r)(0, 0, 0).xy, s, m) for a, r, s, m in ((160, 11.4, 1.0, 'linen'), (171, 11.2, .85, 'linen'), (165, 9.5, .8, 'ochre'))]; f = W(8, 11.6); pot(I, f(0, 0, 0).x, f(0, 0, 0).y, .2, 1.35); pot(I, *W(20, 11.5)(0, 0, 0).xy, .2, 1.0)
    for x, y, a in ((-5.4, 3.6, 78), (4.6, 6.2, 100)):
        P = table(I, x, y, 4.4, 2.4, a, 1.5, .22); [bowl(I, P(u, v, 1.64), .4, m) for u, v, m in ((-1.2, .5, 'horn'), (1.1, -.5, 'clayr'), (.9, .6, 'horn'))]; I.ring('clayo', [(.2, P(0, 0, 1.63).z), (.42, P(0, 0, 1.93).z), (.38, P(0, 0, 2.23).z), (0, P(0, 0, 2.5).z)], 9, tuple(P(0, 0, 0).xy), 1)
    return I
def blade(I, f, x, z, L=5.2, o=.62):
    """sword lying on two pegs"""
    I.box('iron', f(x - L * .12, o, z), (L * .7, .09, .26), f.R, 0); I.box('cloth', f(x + L * .36, o, z), (L * .24, .2, .24), f.R, .05); I.box('bronze', f(x + L * .235, o, z), (.1, .34, .5), f.R, .03)
def in_arms():
    """smith's shop: sword wall, spear stand, anvil and grindstone"""
    I = base('in_arms', 42, 'cloth', 'ochre'); f = W(90, 12.5); I.box('timber', f(0, .1, 5.2), (8.6, .24, 7.0), f.R, .06, .7); [I.box('timber', f(s * 4.2, .25, 4.6), (.4, .5, 9.0), f.R, .06) for s in (-1, 1)]; I.box('trim', f(0, .3, 9.0), (9.4, .6, .5), f.R, .08)
    for i in range(6): z = 2.2 + i * 1.12; blade(I, f, .3 * (-1) ** i, z, 5.8 - .3 * (i % 3)); [I.box('timber', f(s * 1.5, .45, z - .22), (.2, .6, .2), f.R, .03) for s in (-1, 1)]
    f = W(48, 12.0); [I.box('timber', f(0, .2, z), (6.6, .7, .35), f.R, .05) for z in (.6, 4.6)]; [I.box('timber', f(s * 3.2, .2, 2.6), (.35, .7, 5.2), f.R, .05) for s in (-1, 1)]
    for i in range(6):
        x = -2.4 + .96 * i; I.tube('timber', [f(x, .55, .4), f(x + .1, .25, 8.6)], .12, 6, U(.8, 1), True, 1); q = f(x + .1, .25, 8.6); I.ring('iron', [(.13, q.z - .1), (.24, q.z + .35), (0, q.z + 1.5)], 4, (q.x, q.y), 1)
    f = W(134, 12.4); shelf(I, f, 6.4, 8.4, 3, 'none') if False else None
    [I.box('timber', f(s * 3.0, .6, 3.4), (.35, 1.6, 6.8), f.R, .05) for s in (-1, 1)]; [I.box('timber', f(0, .6, z), (6.0, 1.6, .22), f.R, .03) for z in (1.2, 3.8, 6.6)]
    for z, m in ((1.31, 'clayr'), (3.91, 'cloth')):
        for x in (-1.9, 0, 1.9): I.box('timber', f(x, .7, z + .4), (1.5, 1.1, .8), f.R, .05, .9); [I.beam('iron', f(x + u, .4, z + .75), f(x + u, 1.0, z + 1.0), .1, .22, 0) for u in (-.45, -.15, .15, .45)]
    for x in (-1.6, 1.4): I.disc('trim', f(x, .75, 7.75), f.n + UPZ * .25, 1.05, .16, 16, .95); I.disc('bronze', f(x, .86, 7.78), f.n + UPZ * .25, .3, .14, 10, 1)
    # anvil on a block, hammer, water tub
    I.ring('timber', [(1.15, .2), (1.05, 1.6), (0, 1.62)], 14, (-5.2, 6.6), 1, [.6, .9, 1]); I.box('iron', (-5.2, 6.6, 1.95), (1.0, .8, .7), None, .1); I.box('iron', (-5.2, 6.6, 2.55), (2.5, 1.0, .6), None, .12); I.ring('iron', [(.42, 0), (.3, .5), (0, 1.1)], 8, (0, 0), 1) if False else None; I.beam('timber', (-5.5, 6.3, 2.95), (-4.4, 6.9, 2.95), .16, .16, .02); I.box('iron', (-5.6, 6.25, 3.02), (.45, .8, .42), Matrix.Rotation(.5, 3, 'Z'), .05)
    I.ring('timber', [(1.0, .2), (1.2, 1.9), (1.05, 1.9), (.95, 1.5), (0, 1.5)], 14, (-8.3, 4.2), 1, [.6, 1, 1, .5, .4]); I.ring('iron', [(1.1, .7), (1.16, .72), (1.18, .95), (1.1, .97)], 14, (-8.3, 4.2), 1)
    # grindstone in its frame
    g = Fr((7.6, 5.4, .2), (-1, 0, 0)); [I.beam('timber', g(s * .9, -1.3, 0), g(s * .9, 0, 2.6), .28, .28, .04) for s in (-1, 1)]; [I.beam('timber', g(s * .9, 1.3, 0), g(s * .9, 0, 2.6), .28, .28, .04) for s in (-1, 1)]; I.disc('horn', g(-.25, 0, 2.6), g.d, 1.45, .5, 22, .8); I.beam('iron', g(-1.4, 0, 2.6), g(1.5, 0, 2.6), .16, .16, 0); I.beam('iron', g(1.5, 0, 2.6), g(1.5, 0, 1.8), .14, .14, 0)
    # armour on a stand
    f = W(168, 11.0); p = f(0, 0, 0); I.beam('timber', p, f(0, 0, 5.0), .35, .35, .05); I.box('timber', f(0, 0, .15), (2.0, 2.0, .3), f.R, .06); I.ring('trim', [(.75, 2.6), (1.05, 3.2), (1.2, 4.3), (.9, 5.0), (.35, 5.2), (0, 5.2)], 12, (p.x, p.y), 1, [.6, .9, 1, 1, .8, .7]); I.ring('cloth', [(1.35, 1.3), (1.15, 2.0), (.85, 2.75)], 12, (p.x, p.y), 1, [.7, .9, 1]); [I.box('bronze', f(s * 1.15, 0, 4.7), (.9, 1.0, .3), f.R, .1) for s in (-1, 1)]; I.ring('iron', [(.62, 5.5), (.66, 5.9), (.5, 6.5), (0, 6.75)], 12, (p.x, p.y), 1); I.beam('timber', f(0, 0, 5.0), f(0, 0, 5.7), .3, .3, 0)
    crate(I, *W(12, 11.0)(0, 0, 0).xy, 15); return I
def in_cloth():
    """tailor and bag maker: bolts of cloth, a loom with half a rug, clothes on a pole, cloths hung between the beams"""
    I = base('in_cloth', 43, 'ochre', 'cloth', ((1.0, 6.0),)); C = ('cloth', 'ochre', 'linen', 'clayr')
    for a, w in ((90, 7.4), (56, 5.6)):
        f = W(a, 12.4 if a == 90 else 12.2); [I.box('timber', f(s * w / 2, .7, 4.2), (.35, 1.9, 8.4), f.R, .05) for s in (-1, 1)]; I.box('timber', f(0, -.16, 4.2), (w, .14, 8.0), f.R, 0, .5)
        for r in range(4):
            z = 1.0 + r * 2.3; I.box('timber', f(0, .7, z), (w, 1.9, .22), f.R, .03)
            if r == 3: continue
            x = -w / 2 + .65
            while x < w / 2 - .5:
                m = random.choice(C[:3])
                if random.random() < .6:
                    for q, (u, v) in enumerate(((0, .42), (.82, .42), (.41, 1.12))):
                        if x + u < w / 2 - .45: I.tube(m if q else random.choice(C[:3]), [f(x + u, -.05, z + v), f(x + u, 1.6, z + v)], .39, 9, U(.85, 1), True, 1)
                    x += 1.75
                else: [I.box(random.choice(C[:3]), f(x + .25, .7, z + .28 + .34 * q), (1.15, 1.3, .32), f.R, .1, U(.85, 1)) for q in range(4)]; x += 1.45
    # loom
    f = W(130, 10.6); [I.beam('timber', f(s * 2.5, 0, 0), f(s * 2.5, 0, 7.4), .4, .4, .06) for s in (-1, 1)]; [I.box('timber', f(s * 2.5, 0, .2), (.5, 2.6, .4), f.R, .06) for s in (-1, 1)]; [I.tube('timber', [f(-2.9, 0, z), f(2.9, 0, z)], .24, 8, 1, True, 1) for z in (7.0, 1.2)]; [I.beam('linen', f(-2 + .25 * i, 0, 1.2), f(-2 + .25 * i, 0, 7.0), .05, .05, 0) for i in range(17)]
    for z0, z1, m in ((1.4, 2.0, 'cloth'), (2.0, 2.3, 'ochre'), (2.3, 3.1, 'linen'), (3.1, 3.4, 'cloth'), (3.4, 4.2, 'ochre')): I.box(m, f(0, 0, (z0 + z1) / 2), (4.3, .14, z1 - z0), f.R, 0)
    I.box('timber', f(0, .2, 4.6), (4.8, .2, .28), f.R, .04); I.box('timber', f(0, 2.6, 1.3), (3.6, 1.1, .25), f.R, .05); [I.box('timber', f(s * 1.5, 2.6, .6), (.3, .9, 1.2), f.R, .04) for s in (-1, 1)]
    # clothes on a pole
    f = W(20, 11.0); [I.beam('timber', f(s * 3, 0, 0), f(s * 3, 0, 6.4), .3, .3, .05) for s in (-1, 1)]; [I.box('timber', f(s * 3, 0, .15), (.4, 2.0, .3), f.R, .05) for s in (-1, 1)]; I.beam('timber', f(-3.3, 0, 6.3), f(3.3, 0, 6.3), .22, .22, .03)
    for i, m in enumerate(('cloth', 'linen', 'ochre', 'cloth')):
        x = -2.1 + 1.4 * i; g = Fr(f(x, 0, 0), (f.d + f.n * .35).normalized()); I.beam('timber', g(-1.0, 0, 5.75), g(1.0, 0, 5.75), .12, .12, 0); I.beam('iron', g(0, 0, 5.75), g(0, 0, 6.3), .07, .07, 0); I.box(m, g(0, 0, 4.0), (1.5, .34, 3.4), g.R, .14); [I.box(m, g(s * .98, 0, 5.0), (.6, .3, 1.3), g.R, .12, .92) for s in (-1, 1)]; I.box('trim', g(0, 0, 3.9), (1.56, .4, .3), g.R, .05)
    # cloths drying between two ceiling beams
    for x0, y0, x1, y1, m in ((-6.0, 1.2, -1.0, 2.6, 'cloth'), (-6.6, 7.6, -1.4, 8.6, 'ochre')):
        I.beam('rope', (x0, y0, 13.0), (x1, y1, 13.0), .1, .1, 0); [I.beam('rope', (x, y, 12.95), (x, y, 14.35), .1, .1, 0) for x, y in ((x0, y0), (x1, y1))]; d = V((x1 - x0, y1 - y0, 0)); n = V((-d.y, d.x, 0)).normalized(); sheet(I, lambda i, j, p=V((x0, y0, 13.0)), d=d, n=n: p + d * (.1 + .8 * i / 8) + n * (.12 * math.sin(i * 1.3 + j * .4)) - UPZ * 2.6 * j / 4, 8, 4, m, .08)
    P = table(I, -5.6, 3.8, 4.4, 2.4, 80, 2.8, .22, False); [I.box(C[q % 3], P(-1.2 + .1 * q, 0, 3.05 + .3 * q), (1.5, 1.6, .28), None, .1) for q in range(3)]; I.tube('ochre', [P(.2, -.7, 3.28), P(1.6, .5, 3.28)], .34, 9, 1, True, 1)
    for a, r, s in ((160, 11.2, 1.0), (174, 11.0, .8)): p = W(a, r)(0, 0, 0); I.ring('ochre', [(1.0 * s, .2), (1.35 * s, 1.0), (1.25 * s, 2.0 * s), (1.1 * s, 2.0 * s), (1.0 * s, 1.5 * s), (0, 1.5 * s)], 14, (p.x, p.y), 1, [.6, .95, 1, .8, .5, .5]); [I.tube(random.choice(C[:3]), [p + V((u, v, 1.2)), p + V((u * 1.5, v * 1.5, 3.4 * s + U(-.3, .3)))], .28, 8, 1, True, 1) for u, v in ((-.45, 0), (.35, .4), (.3, -.45))]
    return I
def in_paper():
    """paper and seal maker: scroll racks, writing table, sheets on the line, tool chest"""
    I = base('in_paper', 44, 'linen', 'cloth')
    for a, w in ((90, 7.2), (58, 5.6)):
        f = W(a, 12.4 if a == 90 else 12.2); [I.box('timber', f(s * w / 2, .7, 4.2), (.35, 1.9, 8.4), f.R, .05) for s in (-1, 1)]; I.box('timber', f(0, -.16, 4.2), (w, .14, 8.0), f.R, 0, .5)
        for r in range(5): I.box('timber', f(0, .7, 1.0 + r * 1.8), (w, 1.9, .2), f.R, .03)
        n = int(w / 1.8); [I.box('timber', f(-w / 2 + w * i / n, .7, 4.6), (.16, 1.8, 7.2), f.R, .02) for i in range(1, n)]
        for r in range(4):
            for i in range(n):
                x = -w / 2 + w * (i + .5) / n; h = random.choice((2, 3, 3, 5))
                for u, v in ((-.42, .32), (.38, .32), (-.02, .92), (-.72, .92), (.7, .92))[:h]:
                    if abs(u) > w / n / 2 - .36: continue
                    z = 1.1 + r * 1.8 + v; I.tube('horn', [f(x + u, 0, z), f(x + u, 1.5, z)], .28, 8, U(.8, 1), True, 1); I.tube('timber', [f(x + u, 1.5, z), f(x + u, 1.72, z)], .1, 6, 1, True, 1)
    P = table(I, 1.0, 8.2, 5.2, 2.6, 0, 1.6, .22, False); I.box('cloth', P(0, -2.2, .25), (2.2, 1.9, .5), None, .2); I.box('horn', P(-.3, 0, 1.77), (2.6, 1.5, .06), None, 0); [I.box('dark', P(-1.3 + .45 * i, .1, 1.81), (.1, .9, .02), None, 0) for i in range(4)]; I.box('dark', P(1.7, .3, 1.85), (.7, .5, .2), None, .04); I.tube('timber', [P(1.3, -.5, 1.8), P(2.2, -.7, 1.8)], .06, 5, 1, True, 1); I.ring('clayo', [(.3, P(0, 0, 1.73).z), (.4, P(0, 0, 2.2).z), (.25, P(0, 0, 2.6).z), (0, P(0, 0, 2.5).z)], 9, tuple(P(-2.1, .6, 0).xy), 1)
    # line with fresh sheets
    A, B = V((-10.6, 5.6, 9.2)), V((-4.4, 14.6, 9.2)); [I.beam('timber', V((q.x, q.y, .2)), q + UPZ * .4, .3, .3, .05) for q in (A, B)]; [I.box('timber', V((q.x, q.y, .35)), (1.6, 1.6, .3), None, .06) for q in (A, B)]; I.beam('rope', A, B, .09, .09, 0); d = (B - A); n = V((-d.y, d.x, 0)).normalized()
    for i in range(5): sheet(I, lambda a, b, i=i: A + d * (.08 + .175 * i + .15 * a / 3) + n * (.07 * math.sin(b + a + i)) - UPZ * (3.2 * b / 4), 3, 4, 'horn', .05)
    f = W(22, 12.55); I.box('timber', f(0, .15, 9.2), (3.6, .3, .3), f.R, .05); I.box('horn', f(0, .1, 6.2), (3.0, .08, 5.8), f.R, 0); I.box('timber', f(0, .15, 3.2), (3.4, .3, .3), f.R, .05); I.ring('dark', [(0, 0), (0, 0)], 3) if False else None; I.disc('cloth', f(0, .17, 6.6), f.n, .95, .06, 20, 1); I.box('dark', f(0, .16, 4.6), (1.4, .04, .22), f.R, 0)
    f = W(5, 10.8); I.box('timber', f(0, 0, 1.3), (4.4, 2.3, 2.4), f.R, .12); [I.box('bronze', f(x, 0, 1.3), (.3, 2.36, 2.46), f.R, .04) for x in (-1.5, 1.5)]; I.box('timber', f(0, 0, 2.6), (4.7, 2.6, .35), f.R, .08)
    p = W(172, 11.2)(0, 0, 0); I.ring('clayo', [(.9, .2), (1.2, 1.2), (1.0, 2.6), (.85, 2.6), (.8, 2.0), (0, 1.9)], 14, (p.x, p.y), 1, [.6, 1, 1, .7, .5, .4]); [I.tube('horn', [p + V((u, v, 1.2)), p + V((u * 1.6, v * 1.6, 4.2))], .2, 7, 1, True, 1) for u, v in ((-.3, .1), (.3, .2), (0, -.35), (.1, .4))]
    return I
# ---------- outside
def beetrim():
    """trim for the beehive yard: painted lines, cloth roof over the big door, jars, bench, firewood"""
    k = Kit('beetrim'); random.seed(77)
    for x, y, r, h, a in ((-10, 3, 9.2, 21, -80), (8.5, 7, 8.0, 17.5, -100), (4, -9.5, 6.4, 14, -40), (-15.5, -12.5, 5.2, 11, 20)):
        q = Kit('x'); t = Tw(q, r, (x, y), 30); t.body(r * .97, 4.5, .15, 2, .1); t.p.pop(); t.col.pop(); z0 = t.z; n = 9
        for i in range(1, n + 1): w = i / n; t.add(max(.9, r * .97 * (1 - w ** 1.9)) if i < n else .9, z0 + (h - z0) * w)
        for zz, m, e in ((h * .60, 'trim', .5), (h * .655, 'ochre', .3), (h * .84, 'trim', .4)): k.ring(m, [(t.at(zz) - .1, zz), (t.at(zz) + .13, zz + .04), (t.at(zz + e) + .13, zz + e - .04), (t.at(zz + e) - .1, zz + e)], 30, (x, y), None, [.7, 1, 1, .9])
        for i in range(int(r * 2.2)):   # row of painted triangles between the lines
            b = 2 * pi * i / int(r * 2.2); d = .32 / r * 2.2; za, zb = h * .69, h * .69 + 1.3; P = lambda g, z: V((x + (t.at(z) + .06) * math.cos(g), y + (t.at(z) + .06) * math.sin(g), z)); p = [P(b - d, za), P(b + d, za), P(b, zb)]; k.poly('trim', p, [(0, 0), (.1, 0), (.05, .1)], 1)
        f = t.fr(a, 0)
        if r > 8.5:   # cloth roof on two posts
            z1 = 9.0; T0 = lambda i, j: f(-4 + 8 * i / 8, -.9 + 8.2 * j / 5, z1 + .9 - 2.0 * j / 5 - .5 * math.sin(pi * j / 5) * (1 - .4 * abs(i - 4) / 4)); sheet(k, T0, 8, 5, lambda i, j: 'ochre' if i % 2 else 'linen', .1); [k.beam('timber', f(s * 3.9, 7.0, -1), f(s * 3.9, 7.0, 8.3), .4, .4, .06) for s in (-1, 1)]; k.beam('timber', f(-4.4, 7.1, 7.95), f(4.4, 7.1, 7.95), .32, .32, .05); k.beam('timber', f(-4.4, -.4, 9.75), f(4.4, -.4, 9.75), .32, .32, .05)
            k.box('timber', f(5.6, 1.6, 1.25), (3.4, 1.2, .28), f.R, .05); [k.box('timber', f(5.6 + s * 1.3, 1.6, .5), (.3, 1.0, 1.4), f.R, .04) for s in (-1, 1)]
        if r > 6: s = 1 if r != 8 else -1; p = f(s * 4.6, 1.3, 0); sand2.vjar(k, p.x, p.y, 0, .95, 'clayr'); p = f(s * 6.0, .9, 0); sand2.vjar(k, p.x, p.y, 0, .65, 'ochre' if False else 'clayo')
        if 6 < r < 7: g = f(-4.6, 1.6, 0); [k.tube('timber', [V((g.x, g.y, 0)) + f.d * (-1.3) + f.n * (.45 * u) + UPZ * v, V((g.x, g.y, 0)) + f.d * 1.3 + f.n * (.45 * u) + UPZ * v], .25, 6, U(.75, 1), True, 1) for u, v in ((-1, .2), (0, .2), (1, .2), (-.5, .62), (.5, .62), (0, 1.03))]
    return disp(k, .35)
def trough():
    """long drinking trough of clay with a water jar at its head"""
    k = Kit('trough'); L, w = 13, 3.0
    for s in (-1, 1): k.box('adobe', (0, s * (w / 2 - .3), .9), (L, .7, 2.6), None, .2); k.box('adobe', (s * (L / 2 - .3), 0, .9), (.7, w, 2.6), None, .2)
    k.box('adobe', (0, 0, .5), (L - .6, w - .6, 1.0), None, 0, .5); fq(k, 'water', [(-L / 2 + .5, -w / 2 + .5, 1.75), (L / 2 - .5, -w / 2 + .5, 1.75), (L / 2 - .5, w / 2 - .5, 1.75), (-L / 2 + .5, w / 2 - .5, 1.75)], (0, 0, 1)); k.box('strata', (0, -w / 2 - .7, -.1), (L + 1, 1.6, .5), None, .12); sand2.vjar(k, L / 2 + 1.9, 0, 0, 1.25, 'clayr')
    [k.beam('timber', (x, 0, -.5), (x, 0, 6.0), .4, .4, .06) for x in (-L / 2 - 1.2, L / 2 + .55)] if False else None; k.cyl = []; k.bx = [(0, 0, .9, L, w, 2.6, 0)]; return k
def packs():
    """saddle load set down for the night: two bags, rolled rugs, water skins, a coil of rope"""
    k = Kit('packs'); random.seed(5)
    for x, a, m in ((-1.9, 8, 'cloth'), (1.9, -12, 'ochre')): R = Matrix.Rotation(math.radians(a), 3, 'Z'); k.box(m, V((x, 0, .95)), (2.8, 1.7, 2.1), R, .35); k.box(m, V((x, -.35, 1.75)), (2.86, 1.6, .7), R, .25, .9); [k.box('trim', V((x, 0, 1.0)) + R @ V((u, 0, 0)), (.24, 1.86, 2.24), R, .08) for u in (-.8, .8)]; [k.box('bronze', V((x, 0, 1.3)) + R @ V((u, -.98, 0)), (.34, .1, .4), R, .03) for u in (-.8, .8)]
    for z, y, m in ((.45, 1.7, 'linen'), (.45, 2.6, 'cloth'), (1.2, 2.15, 'ochre')): k.tube(m, [(-2.7, y, z), (2.7, y, z)], .47, 10, 1, True, 1); [k.tube('rope', [(u - .1, y, z), (u + .1, y, z)], .51, 10, 1, True, 1) for u in (-1.6, 1.6)]
    for x, y, s in ((4.2, -.4, 1), (4.7, .9, .85)): k.ring('trim', [(0, -.05), (.7 * s, 0), (.95 * s, .5 * s), (.8 * s, 1.2 * s), (.25 * s, 1.7 * s), (.22 * s, 2.1 * s), (0, 2.1 * s)], 10, (x, y), 1, [.5, .6, 1, 1, .8, 1, .7])
    k.ring('rope', [(.5, 0), (1.0, .05), (1.05, .5), (.5, .55)], 14, (-4.4, .3), 1); k.cyl = []; k.bx = [(0, .9, .9, 7.4, 3.8, 2.0, 0)]; return k
def rodrack():
    """stand behind the glass maker's blow pipes (local axes of the glass house)"""
    k = Kit('rodrack')
    for x in (-2.5, 1.5): k.beam('timber', (x, -8.35, -.6), (x, -8.35, 7.0), .4, .4, .06); k.beam('timber', (x, -8.35, .2), (x, -5.0, .2), .4, .4, .06); k.beam('timber', (x, -5.2, .3), (x, -8.2, 3.6), .3, .3, .05)
    k.beam('timber', (-2.9, -8.05, 6.75), (1.9, -8.05, 6.75), .36, .36, .06); k.beam('timber', (-2.9, -5.2, .42), (1.9, -5.2, .42), .36, .5, .06); [k.box('timber', V((x, -7.85, 7.02)), (.14, .5, .3), None, 0) for x in [-1.75 + .45 * i for i in range(7)]]; k.cyl = []; k.bx = []; return k
def watersail():
    """striped sun cloth over the water jars, on four posts, open to the front"""
    k = Kit('watersail'); G = lambda i, j: V((-7.5 + 15 * i / 10, 2.0 - 7.8 * j / 6, 8.55 + 1.5 * j / 6 - .55 * math.sin(pi * j / 6) * (1 - .5 * abs(i - 5) / 5) - (.0 if j < 6 else .0))); sheet(k, G, 10, 6, lambda i, j: 'ochre' if i % 2 else 'linen', .1)
    H = lambda i, j: V((-7.5 + 15 * i / 10, -5.82 - .05 * j, 10.05 - (.45 + .5 * (i % 2 == 0)) * j)); sheet(k, H, 10, 1, lambda i, j: 'ochre' if i % 2 else 'linen', .08)
    for x in (-6.9, 6.9): k.beam('timber', (x, -5.7, -.8), (x, -5.7, 9.95), .42, .42, .06); k.beam('timber', (x, 1.7, 8.2), (x, -5.8, 9.8), .3, .3, .05); k.beam('timber', (x, -5.7, 7.6), (x * .74, -5.7, 9.6), .24, .24, .04)
    k.beam('timber', (-7.7, -5.7, 9.85), (7.7, -5.7, 9.85), .36, .36, .06); k.cyl = []; k.bx = []; return k
def sill():
    """step and threshold in front of the roof door of the corner house (local axes of terrace)"""
    k = Kit('sill'); x, y, z = -12, -5.6, 17
    k.box('strata', (x, y - .1, z + .6), (5.0, 1.7, 2.0), None, .12); k.box('strata', (x, y - 1.55, z + .2), (6.0, 1.5, 1.0), None, .12); k.box('timber', (x, y + .1, z + 1.66), (4.5, 1.2, .16), None, .04); k.cyl = []; k.bx = []; return k
def step():
    """three wooden treads from a parapet down to the roof"""
    k = Kit('step')
    for i in range(3): h = 2.5 - .85 * i; k.box('timber', (0, -.7 - 1.3 * i, h - .12), (4.4, 1.4, .24), None, .05); [k.box('timber', (s * 1.8, -.7 - 1.3 * i, h / 2 - .1), (.35, .9, h), None, .04) for s in (-1, 1)]
    k.cyl = []; k.bx = []; return k
def stairtrim():
    """clay frames and wooden bars for the three small openings under the outside stairs (local axes of stairs)"""
    k = Kit('stairtrim'); x0 = -11 * 1.45 / 2 - 2
    for i in range(3):
        x, y, z = x0 + 1.45 * (5.5 + i * 2.2), -2.9, 2.2 + i * .9; [k.box('adobe', (x + s * .56, y, z), (.34, .5, 1.9), None, .08) for s in (-1, 1)]; k.box('adobe', (x, y - .06, z - .92), (1.7, .72, .26), None, .08); k.box('timber', (x, y, z), (.12, .14, 1.5), None, 0); k.box('timber', (x, y - .02, z + .1), (.8, .14, .12), None, 0)
    k.cyl = []; k.bx = []; return k
S8 = dict(lin_hall=lin_hall, stairtrim=stairtrim, rodrack=rodrack, watersail=watersail, sill=sill, step=step, lin_shop=lin_shop, lin_tea=lin_tea, lin_clinic=lin_clinic, lin_dojo=lin_dojo, in_noodle=in_noodle, in_arms=in_arms, in_cloth=in_cloth, in_paper=in_paper, beetrim=beetrim, trough=trough, packs=packs)
sand.SAND.clear(); sand.SAND.update(S8)
if __name__ == '__main__': sand.run()
