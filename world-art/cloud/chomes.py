"""Cloud houses: stacked round drums with one glazed lattice ring, beaten-metal domes; white timbered blocks with roof terraces.
blender -b --python chomes.py -- prev|check|export <out> <names|all>. Front = -Y."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from homes import *
def nk(n): k = Kit(n); k.col = []; k.at = {}; return k
def band(k, R, z, h=1.0, o=.35, mat='blue', seg=32, c=(0, 0)): k.ring(mat, [(R - .4, z), (R + o, z + .12), (R + o, z + h - .12), (R - .4, z + h)], seg, c, None, [.6, .95, 1, .85])
def winband(k, R, z, h, n=20, c=(0, 0), seg=32, lit=.35, mat='blue', rows=3, sd=1, skip=()):
    """the ring of glazed lattice every round house here wears: panes set back, dark bars in front"""
    r = random.Random(sd); q = R - .75
    for i in range(n):
        a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n; m = 'paper' if r.random() < lit else 'pane'
        for t in range(2):
            u, v = a + (b - a) * t / 2, a + (b - a) * (t + 1) / 2; P = lambda w, z_: V((c[0] + q * math.cos(w), c[1] + q * math.sin(w), z_)); k.poly(m, [P(u, z - .1), P(v, z - .1), P(v, z + h + .1), P(u, z + h + .1)], [(0, 0), (.1, 0), (.1, .1), (0, .1)], [1, 1, .74, .74])
        f = rfr(R - .45, math.degrees(a), z + h / 2, c); k.box('navy', f(0, 0, 0), (.42, .6, h + .1), f.R, 0)
        f = rfr(R - .56, math.degrees((a + b) / 2), z + h / 2, c); k.box('navy', f(0, 0, 0), (.16, .3, h + .1), f.R, 0)
    for j in range(rows): zz = z + h * (j + 1) / (rows + 1); k.ring('navy', [(q, zz - .09), (R - .42, zz - .09), (R - .42, zz + .09), (q, zz + .09)], seg, c, 1, [.6, .9, 1, .8])
    k.ring(mat, [(q - .1, z - .75), (R + .3, z - .5), (R + .3, z + .12), (q - .1, z + .16)], seg, c, 1, [.6, .9, 1, .8]); k.ring(mat, [(q - .1, z + h - .1), (R + .3, z + h - .06), (R + .3, z + h + .5), (q - .1, z + h + .7)], seg, c, 1, [.5, .7, 1, .9])
def bulge(k, R0, z0, R1, z1, out=1.2, mat='plaster', seg=32, c=(0, 0), n=5):
    """swelling plaster ring between two radii"""
    P = [(R0 + (R1 - R0) * i / n + out * math.sin(pi * i / n) ** .8, z0 + (z1 - z0) * i / n) for i in range(n + 1)]; k.ring(mat, P, seg, c, max(2, round(2 * pi * max(R0, R1) / 20)), [.74] + [1] * (n - 1) + [.92])
def dome(k, mat, R, z, h, c=(0, 0), seg=32, steps=0, ribs=10, fin=1.0, over=1.1, p=2.3):
    """round metal roof with a rolled brim, optional stepped cap and a finial"""
    P = [(R * math.cos(a) ** (2 / p) if a < pi / 2 - 1e-6 else 0, z + .55 + h * math.sin(a) ** (2 / p)) for a in [pi / 2 * i / 7 for i in range(8)]]; top = P[-1][1]
    if steps: P = [q for q in P if q[0] > R * .62]; r, zz = P[-1]; w = r / (steps + 1)
    for_ = [(R - 1.6, z - .1), (R + over, z - .1), (R + over + .25, z + .2), (R + over, z + .55), (R, z + .55)]; k.ring(mat, for_, seg, c, None, [.45, .7, .95, 1, .9])
    k.ring(mat, P, seg, c, None, [.85] + [1] * (len(P) - 1))
    if steps:
        for i in range(steps): r2 = r - w * (i + .35); k.ring(mat, [((r if i == 0 else r - w * (i - .65) - .1), zz + 1.05 * i), (r2, zz + 1.05 * i + .1), (r2 - .1, zz + 1.05 * (i + 1))], seg, c, None, [.8, .72, 1])
        r3 = r - w * steps; top = zz + 1.05 * steps + .9; k.ring(mat, [(r - w * (steps - .65) - .1, zz + 1.05 * steps), (r3 * .7, zz + 1.05 * steps + .55), (0, top)], seg, c, None, [1, 1, 1])
    else:
        for i in range(ribs): a = 2 * pi * (i + .5) / ribs; k.tube(mat, [V((c[0] + r_ * math.cos(a), c[1] + r_ * math.sin(a), h_ + .06)) for r_, h_ in P[:-1]], .2, 5, .92, True, 1)
    if fin: finial(k, c[0], c[1], top - .55 * fin, fin)
def foot(k, R, c=(0, 0), z=1.4, seg=32): k.ring('stone', [(R + 1.5, -6), (R + 1.1, 0), (R + .8, z - .3), (R + .5, z), (R - 1.2, z)], seg, c, None, [.5, .72, 1, 1, .85])
def porch(k, R, a=270, z=1.4, w=4.8, c=(0, 0), hood=False, lampy=True):
    f = rfr(R, a, z, c); doorway(k, f, w, 8, True, hood)
    if not hood:                                    # round little canopy on two brackets
        k.box('tileb', f(0, 1.7, 9.55), (w + 3.6, 3.9, .3), f.R, .1); k.box('timber', f(0, 1.7, 9.28), (w + 3.0, 3.4, .26), f.R, 0, .7); [k.beam('timber', f(s * (w / 2 + .8), .05, 6.6), f(s * (w / 2 + .8), 2.9, 9.2), .32, .36, 0) for s in (-1, 1)]
    if lampy: lamp(k, *f(w / 2 + 1.1, 2.5, 9.3), .8)
def dish(k, R, z, c=(0, 0), seg=32, flare=2.6, h=4.2, mat='plaster'):
    """flared bowl with a soil bed: roof garden"""
    k.ring(mat, [(R, z), (R + flare * .35, z + h * .45), (R + flare, z + h), (R + flare + .1, z + h + 1.1), (R + flare - .8, z + h + 1.1), (R + flare - .9, z + h + .2)], seg, c, None, [.75, .95, 1, 1, .95, .6]); k.ring('timber', [(R + flare - .1, z + h + 1.0), (R + flare + .35, z + h + 1.05), (R + flare + .35, z + h + 1.45), (R + flare - 1.0, z + h + 1.45), (R + flare - 1.0, z + h + 1.0)], seg, c, None, [.7, 1, 1, 1, .8]); lump(k, 'moss', (c[0], c[1], z + h + .1), R + flare - .85, 1.5, 18, 3, .9)
    return z + h + 1.2

def rnd_a():
    k = nk('rnd_a'); R = 11.2; foot(k, R); W = [(20, 2.6, 4.4, 8.2), (70, 2.6, 4.4, 8.2), (120, 2.6, 4.4, 8.2), (190, 2.6, 4.4, 8.2)]; rwall(k, 'plaster', R, R - .3, 1.4, 11.2, [(270, 4.8, 1.4, 9.4)] + W, 32, .7, cols=(.72, 1)); [wframe(k, rfr(R - .15, a, z0), w, z1 - z0, a == 120, shut=0) for a, w, z0, z1 in W]; porch(k, R - .05)
    winband(k, R + .5, 11.6, 4.6, 22, sd=3); bulge(k, R + .7, 16.5, 9.2, 20.4, .9); band(k, R + .9, 16.2, .9); rwall(k, 'plaster', 9.2, 8.9, 20.3, 27.4, [(a, 2.4, 22.2, 25.8) for a in (270, 326, 30, 90, 150, 214)], 32, .7, nz=2, cols=(.85, 1)); [wframe(k, rfr(9.05, a, 22.2), 2.4, 3.6, a in (270, 30)) for a in (270, 326, 30, 90, 150, 214)]; band(k, 9.0, 27.2, .8)
    dome(k, 'tileb', 9.4, 27.9, 5.6, steps=3); cowl(k, 7.2, 4.2, 20.2, 5.5, .9, 40); k.col = [['c', 0, 0, R, -4, 16.5], ['c', 0, 0, 9.6, 16, 31]]; return k
def rnd_b():
    k = nk('rnd_b'); foot(k, 9.8); z = 1.4; R = 9.6; W = [(330, 2.4, 4.6, 8.4), (30, 2.4, 4.6, 8.4), (150, 2.4, 4.6, 8.4)]; rwall(k, 'plaster', R, 9.0, 1.4, 11.6, [(270, 4.8, 1.4, 9.4)] + W, 32, .7, cols=(.72, 1)); [wframe(k, rfr(9.4, a, z0), w, z1 - z0, a == 30) for a, w, z0, z1 in W]; porch(k, R - .05); band(k, 9.0, 11.4, 1.1)
    for i, (r0, r1, z0, z1) in enumerate(((8.6, 9.7, 12.4, 20.6), (8.8, 9.9, 21.4, 29.6), (9.0, 10.1, 30.4, 38.2))):   # cups standing in each other
        A = [(20 + 72 * j + 36 * i, 2.2, z0 + 2.6, z0 + 6.0) for j in range(5)]; rwall(k, 'plaster', r0, r1, z0, z1, A, 32, .7, nz=2, cols=(.74, 1)); [wframe(k, rfr(r0 + (r1 - r0) * .5, a, b), w, e - b, (i + j) % 3 == 0) for j, (a, w, b, e) in enumerate(A)]; k.ring('plaster', [(r1, z1), (r1 - .2, z1 + .35), (r0 - .2, z1 + .4)], 32, (0, 0), 3, [1, 1, .8]); band(k, r0 + .1, z1 + .1, .9, .3, 'blue' if i < 2 else 'timber')
    k.ring('plaster', [(9.0, 38.3), (10.8, 38.6), (10.8, 39.0), (9.6, 39.1)], 32, (0, 0), 3, [.6, .8, 1, 1]); winband(k, 10.6, 39.4, 4.6, 22, sd=5, lit=.5); t = dish(k, 10.4, 44.1); k.at = dict(crown=[0, 0, t]); k.col = [['c', 0, 0, 9.9, -4, 39], ['c', 0, 0, 11.4, 39, t + .3]]; return k
def rnd_c():
    k = nk('rnd_c'); R = 16.0; foot(k, R); A = [a for a in range(0, 360, 30) if a not in (270,)]; W = [(a, 3.0, 4.2, 8.4) for a in A if a not in (240, 300)]; rwall(k, 'plaster', R, R, 1.4, 11.0, [(270, 5.4, 1.4, 9.4)] + W, 40, .7, cols=(.72, 1)); [wframe(k, rfr(R, a, z0), w, z1 - z0, a % 90 == 0, bars=2) for a, w, z0, z1 in W]; porch(k, R, w=5.4, hood=True, lampy=False); band(k, R, 10.8, 1.0, .5, 'timber', 40)
    for s in (-1, 1): f = rfr(R, 270 + 21 * s, 1.4); k.box('stone', f(0, 1.1, .9), (4.2, 2.0, 1.8), f.R, .12); lump(k, 'moss', f(0, 1.1, 1.6), 1.1, 1.2, 8, s, 1)
    winband(k, R + .9, 12.1, 6.2, 30, seg=40, sd=9, lit=.45, rows=4); k.ring('plaster', [(R - .2, 11.7), (R + 1.0, 11.75)], 40, (0, 0), 1, [.6, .7]); dome(k, 'plum', R + 1.0, 18.8, 10.5, seg=40, ribs=14, fin=1.4, over=1.5); f = rfr(R * .72, 62, 0); cowl(k, f.p.x, f.p.y, 24.5, 6.2, 1.0, 100); k.col = [['c', 0, 0, R + .2, -4, 12], ['c', 0, 0, R + 1.2, 12, 19.6], ['c', 0, 0, R - 1.8, 19.6, 25.5]]; return k
def rnd_d():
    k = nk('rnd_d'); foot(k, 6.8); H = 50; W = [(270 + 95 * i, 1.9, 10 + 6.2 * i, 13.6 + 6.2 * i) for i in range(6)]; rwall(k, 'plasterb', 6.6, 5.2, 1.4, H, [(270, 4.4, 1.4, 9.4)] + W[1:], 28, .7, nz=6, cols=(.7, 1)); Rz = lambda z: 6.6 - 1.4 * (z - 1.4) / (H - 1.4); [wframe(k, rfr(Rz((b + e) / 2), a, b), w, e - b, i % 2 == 0) for i, (a, w, b, e) in enumerate(W) if i]; porch(k, 6.5, w=4.4)
    for z in (12, 24, 36, 47): band(k, Rz(z), z, .9, .32, 'plaster', 28)
    bulge(k, 5.2, H - .1, 7.4, H + 4.2, .3, seg=28, mat='plaster'); winband(k, 7.8, H + 4.6, 4.4, 16, seg=28, sd=4, lit=.6, rows=2)
    ribroof(k, [(10.4, H + 9.0), (7.4, H + 10.6), (3.6, H + 14.2), (.9, H + 19.0)], 28, ribs=8, mat='tile', wall=6.6); finial(k, 0, 0, H + 18.0, 1.3); k.col = [['c', 0, 0, 6.2, -4, H + 3], ['c', 0, 0, 8, H + 3, H + 13]]; return k
def twin():
    k = nk('twin'); A, Bc = (-5.6, 1.0), (10.2, -1.2); foot(k, 11, A); foot(k, 7.4, Bc, 1.36)
    W = [(a, 2.6, 4.4, 8.4) for a in (300, 180, 130, 80)]; rwall(k, 'plaster', 11, 10.6, 1.4, 12, [(250, 4.8, 1.4, 9.4)] + W, 32, .7, A, (.72, 1)); [wframe(k, rfr(10.8, a, b, A), w, e - b, a == 300) for a, w, b, e in W]; porch(k, 10.95, 250, c=A); band(k, 10.6, 11.8, 1, .5, 'timber', c=A); winband(k, 11.3, 13.1, 5, 22, A, sd=7); bulge(k, 11.4, 18.4, 10.2, 22, .8, c=A); dome(k, 'tileb', 10.0, 21.9, 6.6, A, ribs=12, fin=1.1)
    W = [(a, 2.2, b, b + 3.6) for a, b in ((270, 5), (330, 5), (40, 5), (300, 17), (20, 17), (90, 28), (240, 28), (330, 28))]; rwall(k, 'plasterg', 7.4, 6.6, 1.4, 34, W, 28, .7, Bc, (.72, 1), 5); [wframe(k, rfr(7.4 - .8 * (b + 1.8 - 1.4) / 32.6, a, b, Bc), w, e - b, i % 3 == 0) for i, (a, w, b, e) in enumerate(W)]; [band(k, 7.4 - .8 * z / 32.6, z, .9, .3, 'blue', 28, Bc) for z in (12.4, 24)]; band(k, 6.6, 33.4, 1, .8, 'blue', 28, Bc)
    ribroof(k, [(9.6, 34.2), (6.6, 36.0), (3.2, 39.4), (.8, 43.8)], 28, Bc, 8, 'tile', wall=6.4); finial(k, *Bc, 42.9, 1.1); k.col = [['c', *A, 11, -4, 19], ['c', *A, 9, 19, 26], ['c', *Bc, 7.2, -4, 35], ['c', *Bc, 5, 35, 39]]; return k
def flatroof(k, w, d, z, c=(0, 0), h=2.6, hatch=True, mat='plaster', cap='timber'):
    """terrace roof: parapet all round, pale boards, drain spouts"""
    k.box('trim', (c[0], c[1], z + .1), (w - 1.2, d - 1.2, .3), None, 0, .8, (1, 0, 0))
    for x, y, a, L in box4(w, d):
        R = rz(a); m = V((c[0] + x, c[1] + y, z)) + R @ V((L / 2, .45, h / 2)); k.box(mat, m, (L - (0 if a % 180 == 0 else 1.8), .9, h), R, 0); k.box(cap, V((c[0] + x, c[1] + y, z + h + .16)) + R @ V((L / 2, .45, 0)), (L + (.5 if a % 180 == 0 else -1.55), 1.4, .34), R, .05)
        for q in (.25, .75): p = V((c[0] + x, c[1] + y, z + .5)) + R @ V((L * q, 0, 0)); o = R @ V((0, -1, 0)); k.tube('iron', [p - o * .3, p + o * 1.1], .2, 6, 1, True, 1)
def pent(k, w, d, z, c=(0, 0), o=2.3, h=1.5, mat='tile'):
    """tiled skirt roof round a block"""
    a = [(c[0] - w / 2, c[1] - d / 2), (c[0] + w / 2, c[1] - d / 2), (c[0] + w / 2, c[1] + d / 2), (c[0] - w / 2, c[1] + d / 2)]; b = [(c[0] - w / 2 - o, c[1] - d / 2 - o), (c[0] + w / 2 + o, c[1] - d / 2 - o), (c[0] + w / 2 + o, c[1] + d / 2 + o), (c[0] - w / 2 - o, c[1] + d / 2 + o)]
    for i in range(4):
        j = (i + 1) % 4; n = V((0, -1, 1)) if i == 0 else V((1, 0, 1)) if i == 1 else V((0, 1, 1)) if i == 2 else V((-1, 0, 1)); up = UPZ - n * .5; q = [V((*b[i], z)), V((*b[j], z)), V((*a[j], z + h)), V((*a[i], z + h))]; fq(k, mat, q, n, [.95, .95, .8, .8], V((-n.x, -n.y, h / o))); g = [p - UPZ * .35 for p in q]; fq(k, 'timber', g, -n, .6); fq(k, 'timber', [g[0], g[1], q[1], q[0]], V((n.x, n.y, 0)), .85); d_ = (q[2] - q[1]); k.beam(mat, q[1] + UPZ * .1, q[2] + UPZ * .1, .5, .34, .06, .9)
    for x, y, an, L in box4(w, d):
        R = rz(an); m = int(L // 2.6)
        for i in range(m + 1): p = V((c[0] + x, c[1] + y, z - .1)) + R @ V((.5 + (L - 1) * i / m, 0, 0)); u = R @ V((0, -1, 0)); k.beam('timber', p + UPZ * .5, p + u * (o - .3) - UPZ * .34, .3, .36, 0, .8)
def box_a():
    k = nk('box_a'); w, d = 24, 18; slab(k, 'stone', w + 1.2, d + 1.2, -6, 1.6, batter=.4); storey(k, w, d, 1.6, 9.6, 'plaster', {0: [(-5, 4.8, 0, 8, 'o'), (4.6, 5.0, 2.6, 4.4, 'lg')], 1: [(-3.5, 2.8, 3, 3.8, 'p'), (4, 2.8, 3, 3.8, 'p')], 2: [(-6, 2.8, 3, 3.8, 'p'), (5, 2.8, 3, 3.8, 'l')], 3: [(0, 2.8, 3, 3.8, 'p')]}, base=1, every=6); doorway(k, Fr((-5, -d / 2, 1.6), (0, -1, 0)), 4.8, 8, True, False); awning(k, Fr((0, -d / 2 - .1, 0), (0, -1, 0)), 21, 4.6, 11.2, 1.7, 'tile'); belt(k, w, d, 11.0)
    beamends(k, w, d, 11.5, n=7, sides=(0, 1, 2, 3), o=1.7); W, D = w + 2.4, d + 2.4; z = 12.0; k.box('timber', (0, 0, z - .06), (W + .1, D + .1, .4), None, .05, .85); storey(k, W, D, z + .1, 9.0, 'plaster', {0: [(-8, 3, 2.6, 4, 'l'), (0, 5.4, 2.6, 4, 'pg'), (8, 3, 2.6, 4, 'p')], 1: [(-5, 3, 2.6, 4, 'ps'), (4, 3, 2.6, 4, 'p')], 2: [(-7, 3, 2.6, 4, 'p'), (2, 3, 2.6, 4, 'l'), (9, 2.4, 2.6, 4, 'p')], 3: [(-4, 3, 2.6, 4, 'p'), (4, 3, 2.6, 4, 'p')]}, every=5.5, top=1); belt(k, W, D, 21.0); flatroof(k, W, D, 21.4)
    k.box('plaster', (6, 3.5, 23.6), (8, 7, 4.6), None, 0); k.box('tileb', (6, 3.5, 26.1), (9.4, 8.4, .5), None, .12); f = Fr((6, 0, 21.6), (0, -1, 0)); k.box('blue', f(0, .06, 2.0), (3.0, .2, 3.6), f.R, .04, 1, (0, 0, 1)); cowl(k, -8, 5, 21.6, 4.8, .9, 200); k.ring('stone', [(1.2, 21.4), (1.5, 23.2), (1.2, 23.3), (0, 23.1)], 10, (-8.5, -4.5), 1); lump(k, 'moss', (-8.5, -4.5, 23.0), 1.3, 1.6, 8, 3)
    k.col = [['b', 0, 0, 4, w, d, 15, 0], ['b', 0, 0, 17.6, W, D, 12.4, 0], ['b', 6, 3.5, 24, 8, 7, 5, 0]]; return k
def box_b():
    k = nk('box_b'); slab(k, 'stone', 21.2, 21.2, -6, 1.6, (-7.4, 1.4), .4); slab(k, 'stone', 15.2, 15.2, -6, 1.58, (10.4, 4.2), .4)
    storey(k, 20, 20, 1.6, 10, 'plaster', {0: [(-4.4, 5, 0, 8, 'o'), (5, 5, 2.8, 4.2, 'lg')], 1: [(-7, 2.4, 3, 3.8, 'p')], 2: [(-5, 3, 3, 3.8, 'p'), (5, 3, 3, 3.8, 'p')], 3: [(-5, 3, 3, 3.8, 'l'), (5, 3, 3, 3.8, 'p')]}, (-7.4, 1.4), base=1, every=5); doorway(k, Fr((-11.8, -8.6, 1.6), (0, -1, 0)), 5, 8); storey(k, 14, 14, 1.6, 10, 'plasterg', {0: [(1, 5.4, 2.8, 4.2, 'pg')], 1: [(0, 3, 3, 3.8, 'l')], 2: [(1, 3, 3, 3.8, 'p')]}, (10.4, 4.2), base=1, every=6); belt(k, 14, 14, 11.3, (10.4, 4.2)); flatroof(k, 14, 14, 11.8, (10.4, 4.2), 2.4)
    pent(k, 20, 20, 11.2, (-7.4, 1.4)); storey(k, 20, 20, 11.6, 9.4, 'plaster', {0: [(-5, 3, 3, 4, 'l'), (0, 3, 3, 4, 'p'), (5, 3, 3, 4, 'p')], 1: [(-5, 4.4, 1.0, 6.8, 'pg'), (4, 3, 3, 4, 'p')], 2: [(-4, 3, 3, 4, 'l'), (5, 3, 3, 4, 'p')], 3: [(-5, 3, 3, 4, 'ps'), (4, 3, 3, 4, 'p')]}, (-7.4, 1.4), every=5); belt(k, 20, 20, 20.8, (-7.4, 1.4)); flatroof(k, 20, 20, 21.12, (-7.4, 1.4), 2.4)
    c = (-9.4, 3.4); rwall(k, 'plaster', 6.4, 6.2, 21.3, 26, [], 28, .7, c, nz=1); winband(k, 6.8, 26.2, 4.2, 14, c, 28, .5, sd=6, rows=2); dome(k, 'teal', 6.8, 30.9, 4.6, c, 28, ribs=8, fin=.9); cowl(k, -.6, 8, 21.2, 5, .9, 20); [k.box('trim', (10.4 + s * 3, 4.2, 13.1), (3.2, 1.2, .28), None, .05) for s in (-1, 1)]; [k.box('timber', (10.4 + s * 3 + t * 1.1, 4.2, 12.5), (.3, 1, 1.0), None) for s in (-1, 1) for t in (-1, 1)]
    k.col = [['b', -7.4, 1.4, 9, 20, 20, 26, 0], ['b', 10.4, 4.2, 4.5, 14, 14, 15, 0], ['c', *c, 6.4, 21, 33]]; return k
def lowrail(k, w, d, z, h=1.9):
    """boarded foot of the wall under one low rail; the plaster above stays plain"""
    for x, y, a, L in box4(w, d):
        R = rz(a); o = V((x, y, z)); k.box('timber', o + R @ V((L / 2, -.02, h + (.02 if a % 180 else 0))), (L, .42, .34), R); n = 3
        for i in range(n): k.box('timber', o + R @ V((L * (i + .5) / n, -.02 - .015 * (i % 2), h / 2)), (L / n, .22, h), R, 0, .82 + .1 * (i % 2))
def box_c():
    k = nk('box_c'); w = 15.6; slab(k, 'stone', w + 1.2, w + 1.2, -6, 1.6, batter=.4); storey(k, w, w, 1.6, 9.6, 'plasterg', {0: [(-2.6, 4.6, 0, 8, 'o'), (4.4, 2.8, 2.8, 4.2, 'l')], 1: [(0, 3, 3, 3.8, 'p')], 2: [(-3, 3, 3, 3.8, 'p')], 3: [(0, 3, 3, 3.8, 'l')]}, base=1); doorway(k, Fr((-2.6, -w / 2, 1.6), (0, -1, 0)), 4.6, 8); belt(k, w, w, 11.0); z = 11.5
    for i in range(2): W = w + 1.2 * (i + 1); beamends(k, W - 1.2, W - 1.2, z, n=5, sides=(0, 1, 2, 3), o=.95); k.box('timber', (0, 0, z + .4), (W + .1, W + .1, .36), None, .05, .85); storey(k, W, W, z + .56, 8.6, 'plaster', {0: [(-3.6, 3, 2.4, 4, 'l' if i else 'p'), (3.6, 3, 2.4, 4, 'p')], 1: [(-3.6, 3, 2.4, 4, 'p'), (3.6, 3, 2.4, 4, 'ps')], 2: [(-3.6, 3, 2.4, 4, 'p'), (3.6, 3, 2.4, 4, 'l')], 3: [(-3.6, 3, 2.4, 4, 'ps'), (3.6, 3, 2.4, 4, 'p')]}, top=1); lowrail(k, W, W, z + .56); belt(k, W, W, z + 9.0); (pent(k, w + 1.2, w + 1.2, z + 8.3, o=2.1, h=1.2, mat='tileb') if i == 0 else None); z += 9.4
    H = Hull(W, W, z + .1, 9.0, eave=2.6, over=2.4, lift=.6, lifte=.5, prow=.8, curve=1.2); H.roof(k, 'tileb'); [H.gable(k, s * W / 2, s) for s in (-1, 1)]; [porthole(k, Fr((s * W / 2, 0, z + 3.4), (s, 0, 0)), 1.4, s > 0) for s in (-1, 1)]; cowl(k, 4.4, 4.6, z + 4.6, 5.4, .9, 60); balcony(k, Fr((0, -(w + 1.2) / 2, 12.1), (0, -1, 0)), 12, 3.2)
    k.col = [['b', 0, 0, 14, w + 1, w + 1, 34, 0]]; attic(k, H); return k
def pod():
    """round room built into a rock wall (wall = +Y side); hangs on three struts, out of reach"""
    k = nk('pod'); R = 8.4; c = (0, 0); bulge(k, 3.0, -7, 7.6, 0, 1.0, 'plaster'); k.ring('plaster', [(0, -7.6), (3.0, -7)], 32, c, 1, [.6, .7]); band(k, 7.8, -.2, 1.0); rwall(k, 'plaster', 7.8, 8.0, .7, 3.2, [], 32, .7, nz=1); winband(k, R, 3.4, 4.8, 20, sd=12, lit=.5); dome(k, 'tileb', R + .2, 8.6, 5.0, steps=3, fin=.8)
    for x in (-5, 0, 5): k.beam('timber', (x * .5, 1 - abs(x) * .1, -6.0 if x == 0 else -3.8), (x * 1.3, 10.5, -13), .8, .9, .06)
    k.box('stone', (0, 9.0, 1), (13, 8, 15), None, .5); k.ground = -12; k.col = []; k.views = [((-22, -36, 6), (0, 0, 1)), ((26, -28, 22), (0, 0, 1)), ((14, -20, -22), (0, 0, 0)), ((34, 8, 4), (0, 2, 0))]; return k
KIT = dict(rnd_a=rnd_a, rnd_b=rnd_b, rnd_c=rnd_c, rnd_d=rnd_d, twin=twin, box_a=box_a, box_b=box_b, box_c=box_c, pod=pod)
if __name__ == '__main__': run(KIT)
