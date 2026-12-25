"""Sand village kit, second round (2026-12-22): new house types, bridges, walls, work-yard details, better cliffs. Same use as sand.py:
gentle_blender sand2.py prev <name> [camZ lookZ] <names> | export <file> <names>   Front = -Y, units = studs."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sand
from sand import *
from finish import hole, cut, seat
from sand import fq, Tw, portal, flagcloth, sail, pi, blockh, side, slitf, loft, rr, capf, wob, torons, ballcap, arch
I3 = Matrix.Identity(3)

# ---------- helpers
def mudwall(k, a, b, h, t=1.5, er=.3, sd=0, mat='adobe', ends=True):
    """free-standing earth wall: wide foot, rounded worn top"""
    a, b = V((a[0], a[1], 0)), V((b[0], b[1], 0)); L = (b - a).length; d = (b - a) / L; n = V((-d.y, d.x, 0)); m = max(2, int(L / 1.9)); T = TILE[mat]; S = []
    for i in range(m + 1):
        p = a + d * L * i / m; hh = h + er * 2 * NZ.noise(V((p.x * .22 + sd, p.y * .22, 3))) + er * NZ.noise(V((p.x * .7, p.y * .7 + sd, 8))); w = 1 + .12 * NZ.noise(V((p.x * .3, p.y * .3, sd + 5)))
        o = [(t * .5 + .55, -1.4), (t * .5 + .45, .7), (t * .5 + .1, 1.7), (t * .5 - .02, hh * .7), (t * .5 - .12, hh - .5), (t * .5 - .45, hh - .06), (0, hh)]
        S.append([p + n * (x * w) + UPZ * z for x, z in o] + [p - n * (x * w) + UPZ * z for x, z in o[-2::-1]])
    C = [.55, .78, .95, 1, 1, 1, 1, 1, 1, 1, .95, .78, .55]; N = len(S[0]); v = [0]
    for j in range(N - 1): v.append(v[-1] + (S[0][j + 1] - S[0][j]).length / T)
    for i in range(m):
        for j in range(N - 1): q = [S[i][j], S[i + 1][j], S[i + 1][j + 1], S[i][j + 1]]; uv = [(L * i / m / T, v[j]), (L * (i + 1) / m / T, v[j]), (L * (i + 1) / m / T, v[j + 1]), (L * i / m / T, v[j + 1])]; k.poly(mat, q[::-1], uv[::-1], [C[j + 1], C[j + 1], C[j], C[j]])
    if ends:
        for s, i in ((-1, 0), (1, m)):
            q = S[i]; q = q if s < 0 else q[::-1]; uv = [((p - a).dot(n) / T, p.z / T) for p in q]; nn = (q[3] - q[0]).cross(q[6] - q[0]); q, uv = (q, uv) if nn.dot(d * s) > 0 else (q[::-1], uv[::-1]); k.poly(mat, q, uv, .9)
def archrow(k, y, t, x0, x1, ar, zt, mat='adobe', n=10):
    """wall along X with round-topped openings: ar = [(centre, half width, spring height)]"""
    def b(x):
        for c, r, h in ar:
            if abs(x - c) < r - 1e-6: return h + math.sqrt(max(0, r * r - (x - c) ** 2))
        return -1.2
    xs = sorted({x0, x1, *[c + r * math.cos(pi * i / n) for c, r, h in ar for i in range(1, n)], *[c + s * (r - 1e-3) for c, r, h in ar for s in (-1, 1)], *[c + s * (r + 1e-3) for c, r, h in ar for s in (-1, 1)]})
    for a, c in zip(xs, xs[1:]):
        if c - a < 5e-3: continue
        A, C = b(a + 1e-4), b(c - 1e-4)
        for s in (-1, 1):
            yy = y + s * t / 2
            for z0, z1 in ((0, .35), (.35, .7), (.7, 1)): fq(k, mat, [(a, yy, A + (zt - A) * z0), (c, yy, C + (zt - C) * z0), (c, yy, C + (zt - C) * z1), (a, yy, A + (zt - A) * z1)], (0, s, 0), [.6 if A < 0 and z0 == 0 else 1, .6 if C < 0 and z0 == 0 else 1, 1, 1])
        if A > 0: fq(k, mat, [(a, y - t / 2, A), (c, y - t / 2, C), (c, y + t / 2, C), (a, y + t / 2, A)], (0, 0, -1), .55)
    for c, r, h in ar:
        for s in (-1, 1): fq(k, mat, [(c + s * r, y - t / 2, -1.2), (c + s * r, y + t / 2, -1.2), (c + s * r, y + t / 2, h + .12), (c + s * r, y - t / 2, h + .12)], (-s, 0, 0), [.5, .5, .8, .8])
    for s, x in ((-1, x0), (1, x1)): fq(k, mat, [(x, y - t / 2, -1.2), (x, y + t / 2, -1.2), (x, y + t / 2, zt), (x, y - t / 2, zt)], (s, 0, 0), [.6, .6, 1, 1])
def potprof(s, t=1.0, z=0):
    """smooth jar profile with a rolled lip"""
    return [(r * s, z + (q * s * t if q > 0 else q)) for r, q in ((0, -.15), (.55, -.15), (.88, .35), (1.11, .9), (1.21, 1.5), (1.16, 2.0), (.99, 2.45), (.74, 2.8), (.54, 3.05), (.5, 3.2), (.66, 3.36), (.7, 3.45), (.57, 3.5), (.43, 3.3), (0, 2.9))]
POTCOL = [.4, .55, .8, .95, 1, 1, .98, .92, .82, .85, .95, 1, .9, .4, .25]
def vjar(k, x, y, z=0, s=1.0, m='adobe', tall=1.0):
    m = {'trim': 'clayr', 'ochre': 'clayo'}.get(m, m); k.ring(m, potprof(s, tall, z), 20 if s >= .7 else 14, (x, y), 1, POTCOL)
def but(k, x, y, h, r0=1.9, r1=1.0, pin=2.6, lean=(0, 0)):
    """clay buttress that ends in a rounded point above the wall"""
    P = [(0, -1.2), (.12, 2), (.5, h * .5), (.85, h * .92), (1, h + pin * .45), (1, h + pin * .85), (1, h + pin)]; R = [r0, r0 * .93, (r0 + r1) / 2, r1 * 1.05, r1 * .85, r1 * .45, .08]
    k.tube('adobe', [V((x + lean[0] * a, y + lean[1] * a, z)) for a, z in P], R, 12, [.55, .85, 1, 1, 1, 1, 1], True, None)
def spouts(k, w, d, h, c=(0, 0), z=0, n=3, sides=(0, 90, 180, 270)):
    """wooden gutters through the parapet"""
    for a in sides:
        L = (w if a % 180 == 0 else d) - 9
        for i in range(n): f = side(w, d, h, a, -L / 2 + L * i / max(1, n - 1), h + 1.0, c); f.p = f.p + UPZ * z; k.box('timber', f(0, 1.2, 0), (.7, 3.0, .45), f.R, .08, .85)
def shutter(k, f, w=2.6, h=3.2, mat='trim'):
    """deep little window with two plank shutters, one ajar"""
    k.box('adobe', f(0, .1, -.3), (w + 1.5, .9, .6), f.R, .16); k.box('timber', f(0, .15, h + .25), (w + 1.7, .8, .5), f.R, .08); hole(k, f, -w / 2, w / 2, 0, h, 1.0)
    k.box(mat, f(-w * .25, .2, h / 2), (w * .5 - .06, .2, h), f.R, .05); R = f.R @ Matrix.Rotation(math.radians(-62), 3, 'Z'); q = f(w / 2 + .1, .75, h / 2); k.box(mat, q, (w * .5, .2, h), R, .05); [k.box('timber', f(-w * .25, .34, zz), (w * .42, .1, .28), f.R, .03) for zz in (.5, h - .5)]
def lad(k, x, y, z, h, a=0, lean=2.0):
    R = Matrix.Rotation(math.radians(a), 3, 'Z'); P = lambda u, v, w: V((x, y, z)) + R @ V((u, v, w)); [k.tube('timber', [P(s, -lean, -.2), P(s * .92, .1, h)], .17, 6, 1, True, 1) for s in (-.9, .9)]; n = int(h / 1.25)
    for i in range(1, n): t = i / n; k.tube('timber', [P(-1.15, -lean * (1 - t) - .1, h * t), P(1.15, -lean * (1 - t) - .1, h * t)], .13, 6, .9, True, 1)

# ---------- houses
def stepped():
    """three stacked flat-roofed blocks with an outside stair, roof terraces and a reed-cloth shade"""
    k = Kit('stepped'); w, d = 42, 34; z = blockh(k, w, d, 14, 4, par=1.0); c = (-6, 4); z2 = blockh(k, 27, 23, 11, 3.5, c, z, 1.0, False); c3 = (-11, 6.5); z3 = blockh(k, 14, 14, 9, 3, c3, z2, 1.2, False)
    k.bx = [(0, 0, z / 2 - .5, w, d, z + 1, 0), (*c, (z + z2) / 2, 27, 23, z2 - z, 0), (*c3, (z2 + z3) / 2, 14, 14, z3 - z2, 0)]; k.cyl = []
    portal(k, side(w, d, 14, 0, -8, 0), 5.6, 9, hood=True); [shutter(k, side(w, d, 14, 0, x, 6.2)) for x in (5, 13)]; [slitf(k, side(w, d, 14, a, x, 8.4), n) for a, x, n in ((180, -8, 5), (180, 8, 4), (270, -5, 4), (270, 8, 3))]
    portal(k, side(27, 23, 11, 0, 4, z, c), 4.2, 7.4, .9, 1.0, cloth='cloth', light=False); shutter(k, side(27, 23, 11, 0, -6, z + 3.6, c), 2.2, 2.8); [slitf(k, side(27, 23, 11, a, 0, z + 5, c), n) for a, n in ((180, 5), (270, 4), (90, 3))]; [slitf(k, side(14, 14, 9, a, 0, z2 + 4, c3), 3) for a in (0, 90, 180, 270)]
    for W, D, H, C, Z, N in ((w, d, 14, (0, 0), 0, 8), (27, 23, 11, c, z, 6), (14, 14, 9, c3, z2, 4)):
        for a in (0, 90, 180, 270):
            L = (W if a % 180 == 0 else D) - 8
            for i in range(N):
                f = side(W, D, H, a, -L / 2 + L * i / (N - 1), H - 1.6, C); f.p = f.p + UPZ * Z; k.tube('timber', [f(0, -.4, 0), f(0, U(1.3, 1.9), 0)], .27, 6, .85, True, 1)
    n = 16; H = z + 1.8; x = w / 2 + 2.3
    for i in range(n): zz = H * (i + 1) / n; k.box('adobe', (x, -d / 2 + 2 + 1.42 * (i + .5), zz / 2 - .6), (4.6, 1.5, zz + 1.2), I3, .1, .84 + .14 * (i % 2))
    y1 = -d / 2 + 2 + 1.42 * n; k.box('adobe', (x - .4, y1 + 2.6, H / 2 - .6), (5.4, 5.2, H + 1.2), I3, .2); k.bx += [('ramp', x, -d / 2 + 2, y1, 4.6, H), (x - .4, y1 + 2.6, H / 2 - .6, 5.4, 5.2, H + 1.2, 0)]; k.tube('adobe', [V((x + 2.2, -d / 2 + 1.6, 1.4)), V((x + 2.2, y1, H + 1.7)), V((x + 2.2, y1 + 5, H + 1.7))], .55, 8, 1, True, 1)
    X = [(10, -13), (18.5, -13), (18.5, 1), (10, 1)]; [k.beam('timber', (a, b, z), (a, b, z + 7.6 + (1 if b > 0 else 0)), .42, .42, .05) for a, b in X]; sail(k, [V((a, b, z + 7.6 + (1 if b > 0 else 0))) for a, b in X], 'linen', .8); vjar(k, 9.4, 12, z, 1.2); vjar(k, 12.2, 13, z, .9, 'trim'); lad(k, 9.6, 6, z, 12, -90, 2.4); return wob(k, .3)

def fort():
    """archive house: tall buttressed earth walls with clay points and rows of beams"""
    k = Kit('fort'); w, d, h = 46, 28, 22; z = blockh(k, w, d, h, 3, par=1.4); tw, td, th = 15, 13, 40; blockh(k, tw, td, th, 2.5, (0, -8.5), 0, 1.4); k.bx = [(0, 0, z / 2 - .5, w + 1, d + 1, z + 1, 0), (0, -8.5, th / 2, tw + 1, td + 1, th + 3, 0)]; k.cyl = []
    for i in range(6):
        x = -w / 2 + 1.5 + (w - 3) * i / 5
        for s in (-1, 1):
            if s < 0 and abs(x) < 9: continue
            but(k, x, s * (d / 2 + .5), h + 2.6, 2.1, 1.05, 4.2 if i in (0, 5) else 3.0, (0, -s * .9))
    for y in (-5, 5):
        for s in (-1, 1): but(k, s * (w / 2 + .4), y, h + 2.6, 2.0, 1.0, 3.0, (-s * .9, 0))
    for x in (-tw / 2 + .8, tw / 2 - .8, 0):
        but(k, x, -8.5 - td / 2 - .2, th + 2.4, 1.6 if x else 1.2, .95, 5.2 if x == 0 else 3.6, (0, 1.4)) if x else k.tube('adobe', [V((0, -8.5, th + 1)), V((0, -8.5, th + 6)), V((0, -8.5, th + 9.5))], [2.6, 1.5, .1], 12, 1, True, None)
    [but(k, x, -8.5 + td / 2 - .5, th + 2.4, 1.0, .9, 3.6) for x in (-tw / 2 + 1, tw / 2 - 1)]; k.tube('timber', [V((0, -8.5, th + 9)), V((0, -8.5, th + 13))], [.22, .12], 6, 1)
    portal(k, side(tw, td, th, 0, 0, 0, (0, -8.5)), 6, 10, 1.4, 1.6, cloth='ochre')
    for zz, n in ((15, 5), (24, 5), (32, 5)):
        for a in (0, 90, 270):
            L = (tw if a == 0 else td) - 5
            for i in range(n):
                if a and zz < 25: continue
                f = side(tw, td, th, a, -L / 2 + L * i / (n - 1), zz, (0, -8.5)); k.tube('timber', [f(0, -.4, 0), f(0, U(1.8, 2.4), .05)], .27, 6, .85, True, 1)
    for a in (0, 90, 180, 270):
        L = (w if a % 180 == 0 else d) - 7; n = 10 if a % 180 == 0 else 5
        for zz in (11.5, 18):
            for i in range(n):
                x = -L / 2 + L * i / (n - 1)
                if a == 0 and abs(x) < 9.5: continue
                f = side(w, d, h, a, x, zz); k.tube('timber', [f(0, -.4, 0), f(0, U(1.6, 2.2), .05)], .26, 6, .85, True, 1)
    [slitf(k, side(w, d, h, a, x, 14), 3) for a, x in ((0, -15.2), (0, 15.2), (180, -12.5), (180, 12.5), (90, 0), (270, 0))]; [slitf(k, side(w, d, h, a, x, 6.5), 3) for a, x in ((0, -15.2), (0, 15.2), (180, 4.5), (180, -4.5))]; slitf(k, side(tw, td, th, 0, 0, 27, (0, -8.5)), 3, 1.1, 3.0); slitf(k, side(tw, td, th, 0, 0, 34.5, (0, -8.5)), 4, 1.0, 1.8)
    [flagcloth(k, side(w, d, h, 0, x, 20.6), 3.4, 11, 'cloth') for x in (-10.4, 10.4)]; return wob(k, .4)

def vault(k, xc, w, y0, y1, zs, rise, base=.8):
    """barrel-vaulted long room"""
    n = 12; r = w / 2; P = [(xc + r + base, -1.2), (xc + r + base * .8, 1.2), (xc + r + .1, 2.4), (xc + r, zs)] + [(xc + r * math.cos(pi * i / n), zs + rise * math.sin(pi * i / n)) for i in range(1, n)] + [(xc - r, zs), (xc - r - .1, 2.4), (xc - r - base * .8, 1.2), (xc - r - base, -1.2)]; T = TILE['adobe']; v = [0]
    for a, b in zip(P, P[1:]): v.append(v[-1] + math.hypot(b[0] - a[0], b[1] - a[1]) / T)
    m = 5; C = [.55, .8, .95] + [1] * (len(P) - 6) + [.95, .8, .55]
    for i in range(m):
        a, b = y0 + (y1 - y0) * i / m, y0 + (y1 - y0) * (i + 1) / m
        for j in range(len(P) - 1): q = [V((P[j][0], a, P[j][1])), V((P[j][0], b, P[j][1])), V((P[j + 1][0], b, P[j + 1][1])), V((P[j + 1][0], a, P[j + 1][1]))]; fq2 = [(a / T, v[j]), (b / T, v[j]), (b / T, v[j + 1]), (a / T, v[j + 1])]; k.poly('adobe', q, fq2, [C[j], C[j], C[j + 1], C[j + 1]])
    for y, s in ((y0, -1), (y1, 1)):
        q = [V((x, y, z)) for x, z in P]; c = V((xc, y, zs * .6))
        for a, b in zip(q, q[1:] + q[:1]): fq(k, 'adobe', [c, a, b, c], (0, s, 0), [.98, .65 if a.z < 0 else 1, .65 if b.z < 0 else 1, .98]) if False else k.poly('adobe', [c, a, b] if s < 0 else [c, b, a], [(u.x / T, u.z / T) for u in ([c, a, b] if s < 0 else [c, b, a])], .97)
        rim = [V((x + (x - xc) * .035, y + s * .25, z + (.35 if z >= zs else 0))) for x, z in P[3:-3]]; k.tube('adobe', rim, .55, 8, 1, True, None)
def vaults():
    """workshop of three long barrel vaults, chimneys and a work yard bench"""
    k = Kit('vaults'); D = [(-14.2, 13.2, 9, 6.6, 0), (0, 14.6, 11, 7.6, -2.4), (14.2, 13.2, 9, 6.6, 0)]; k.cyl = []; k.bx = []
    for x, w, zs, rise, dy in D: vault(k, x, w, -16 + dy, 16, zs, rise); k.bx += [(x, dy / 2, zs / 2 + 1, w + .6, 32 - dy, zs + 3, 0), (x, dy / 2, zs + 2 + rise * .28, w * .72, 32 - dy, rise * 1.05, 0)]
    portal(k, Fr((0, -18.4, 0), (0, -1, 0)), 6.4, 9.6, 1.2, 1.2, cloth='ochre'); [portal(k, Fr((s * 14.2, -16, 0), (0, -1, 0)), 4.6, 7.6, 1.0, 1.0, cloth=None, light=False) for s in (-1, 1)]; [slitf(k, Fr((x, -16.0, 10.2), (0, -1, 0)), 3, .9, 1.7, .6) for x in (-14.2, 14.2)]; slitf(k, Fr((0, -18.4, 13.2), (0, -1, 0)), 3, 1.0, 2.0, .6)
    [slitf(k, Fr((x, 16, 5.5), (0, 1, 0)), 4) for x in (-14.2, 0, 14.2)]; [slitf(k, Fr((s * 20.85, y, 5), (s, 0, 0)), 4, 1.1, 1.8) for s in (-1, 1) for y in (-7, 7)]
    for x, y, h, r in ((-14.2, 8, 23, 1.7), (0, 9, 27, 2.0), (14.2, 4, 22, 1.6)): k.ring('adobe', [(r + .5, 12), (r + .2, h - 5), (r, h - 1.2), (r + .45, h - .9), (r + .45, h - .2), (r, h), (r - .5, h), (r - .6, h - 1.5), (0, h - 1.6)], 14, (x, y), 1, [.8, 1, 1, .9, 1, 1, .6, .3, .2]); [k.box('dark', (x + r * .95 * math.cos(a), y + r * .95 * math.sin(a), h - 2.6), (.5, .5, 1.3), (0, 0, math.degrees(a))) for a in (0, pi / 2, pi, 3 * pi / 2)]
    for x, w, zs, rise, dy in D:
        for i in range(5): y = -12 + dy + 6 * i; [k.tube('timber', [V((x + s * (w / 2 - .5), y, zs + .6)), V((x + s * (w / 2 + 1.4), y, zs + .7))], .25, 6, .85, True, 1) for s in ((-1, 1) if x == 0 else (1 if x > 0 else -1,))]
    return wob(k, .3)

def windtower():
    """square wind tower over a low house: tall open slots at the top catch the breeze"""
    k = Kit('windtower'); w, d, h = 28, 26, 12; z = blockh(k, w, d, h, 4, par=1.0); o = rr(13, 13, 1.6, 3, 5); H = 56
    loft(k, 'adobe', o, [(.9, z - .4), (.6, z + 1.5), (.2, 24), (-.3, 38), (-.3, 39), (.3, 39.3), (.35, 40.3), (-.2, 40.7)], (2, 3), [.65, .9, 1, .95, .7, 1, 1, .8]); k.box('dark', (2, 3, 47), (9.4, 9.4, 13), I3)
    for i in range(4):
        q = Matrix.Rotation(pi / 2 * i, 3, 'Z'); Q = lambda a, b, c: V((2, 3, c)) + q @ V((a, b, 0))
        for j in range(5): k.box('adobe', Q(-6 + 3 * j, -5.9, 47), (1.25, 1.3, 13.4), q, .18)
        k.box('adobe', Q(0, -5.75, 46.6), (12, 1.0, .7), q, .1); [k.beam('timber', Q(-8, -4.3 + e, zz), Q(8, -4.3 + e, zz), .38, .38, .05) for zz, e in ((38, 0), (43.5, .5), (50.2, 0))]
        for j in range(4): c_ = Q(-4.5 + 3 * j, -6.1, 52.6); k.ring('adobe', [(1.05, 52.2), (1.05, 53.4)], 10, (c_.x, c_.y), 1) if False else k.box('adobe', Q(-4.5 + 3 * j, -5.8, 53.0), (1.9, 1.0, 1.4), q, .3)
    loft(k, 'adobe', o, [(-.2, 53.4), (.7, 53.8), (.9, 54.4), (.9, 55.6), (.5, 56.2), (-1.0, 56.2)], (2, 3), [.6, .8, 1, 1, 1, .95]); capf(k, 'adobe', o, -1.0, 56.2, (2, 3)); [but(k, 2 + a * 5.6, 3 + b * 5.6, 55.5, .9, .8, 2.4) for a in (-1, 1) for b in (-1, 1)]
    k.bx = [(0, 0, z / 2 - .5, w, d, z + 1, 0), (2, 3, (z + H) / 2, 13.4, 13.4, H - z, 0)]; k.cyl = []
    portal(k, side(w, d, h, 0, -6, 0), 5.2, 8.4, hood=True); shutter(k, side(w, d, h, 0, 6, 5.0)); [slitf(k, side(w, d, h, a, 0, 6.5), 5) for a in (90, 180, 270)]; spouts(k, w, d, h, n=3); portal(k, Fr((2, 3 - 6.9, z), (0, -1, 0)), 3.6, 6.4, .8, .8, light=False); [slitf(k, Fr((2 + s * 6.75, 3, 25), (s, 0, 0)), 3, 1.0, 1.8) for s in (-1, 1)]; slitf(k, Fr((2, 3 - 6.75, 30), (0, -1, 0)), 3, 1.0, 1.8)
    X = [(-12, -11), (-3, -11), (-3, 6), (-12, 6)]; [k.beam('timber', (a, b, z), (a, b, z + 7.4), .4, .4, .05) for a, b in X[:2] + X[3:]]; sail(k, [V((a, b, z + 7.4 + (1.2 if i == 2 else 0))) for i, (a, b) in enumerate(X)], 'ochre', 1.0); vjar(k, -10.6, 9.6, z, 1.1); return wob(k, .3)

def granary():
    """cone-shaped cold store: stepped clay rings, a vent cap, low porch in front"""
    k = Kit('granary'); t = Tw(k, 20.5, seg=48); r, z = 20.5, 2.2; n = 11; t.col[-1] = .95; t.body(20.1, 6, .3, 3); z = t.z
    for i in range(n):
        r1 = 19.4 * (1 - ((i + 1) / (n + 1.6)) ** 1.25) + .2; h = 3.5; R0 = t.r; t.cy.append([(R0 + r1) / 2 + .6, t.z - 1, t.z + h]); t.add(R0 - .55, t.z + .25, .72); t.add(r1 + .35, t.z + h - .5, 1); t.add(r1, t.z + .4, 1)
    zt = t.z; t.add(3.2, zt + .3, .7); t.add(3.0, zt + 3.2, 1); t.add(3.7, zt + 3.5, .9); t.add(3.7, zt + 4.3); t.dome(2.0, 4); t.done(); [k.box('dark', (3.0 * math.cos(a), 3.0 * math.sin(a), zt + 1.9), (.5, 1.0, 1.7), (0, 0, math.degrees(a))) for a in [pi * i / 4 for i in range(8)]]
    zp = blockh(k, 13, 13, 9, 2.6, (0, -21.5), 0, .8); k.bx = [(0, -21.5, zp / 2 - .5, 13, 13, zp + 1, 0)]; portal(k, side(13, 13, 9, 0, 0, 0, (0, -21.5)), 4.8, 7.6, 1.1, 1.2, cloth='linen'); [slitf(k, side(13, 13, 9, a, 0, 5, (0, -21.5)), 3) for a in (90, 270)]
    for i in range(30): a = math.radians(-60 + i * 21); zz = 10 + i * 1.15; f = rnd_(t.at(zz) - .3, math.degrees(a), zz); k.tube('timber', [f(0, -.6, 0), f(0, 1.5, .1)], .24, 6, .85, True, 1)
    t.slits(20, 5.2, 3, 1.0, 1.5); t.slits(140, 5.2, 3, 1.0, 1.5); t.band(2.4, .7); return wob(k, .35)

def beehives():
    """family yard of clay beehive rooms joined by a low wall"""
    k = Kit('beehives'); k.bx = []; k.cyl = []
    for x, y, r, h, a in ((-10, 3, 9.2, 21, -80), (8.5, 7, 8.0, 17.5, -100), (4, -9.5, 6.4, 14, -40), (-15.5, -12.5, 5.2, 11, 20)):
        t = Tw(k, r, (x, y), 30); t.body(r * .97, 4.5, .15, 2, .1); t.p.pop(); t.col.pop(); z0 = t.z; n = 9
        for i in range(1, n + 1): q = i / n; t.add(max(.9, r * .97 * (1 - q ** 1.9)) if i < n else .9, z0 + (h - z0) * q)
        t.add(1.1, h + .3, .8); t.add(1.0, h + .9); t.add(0, h + .95, .9); t.cy = [[r + .2, -1.5, h * .42], [r * .84, h * .42, h * .66], [r * .55, h * .66, h * .88]]; t.done(); portal(k, t.fr(a, 0, -.5), 3.8, 6.4, .9, 1.4, cloth=('cloth', 'ochre', 'linen', 'cloth')[int(r) % 4], light=r > 6)
        for q in range(3):
            zz = h * (.38 + .17 * q); m = 7 - q
            for i in range(m): f = t.fr(360 * (i + .5 * (q % 2)) / m + 12, zz, -.2); k.tube('timber', [f(0, -.6, 0), f(0, 1.1, .5)], .2, 6, .85, True, 1)
        t.slits(a + 150, 5, 2, .9, 1.4)
    for a, b in (((-19, -6), (-19, 6)), ((-2, 12), (1.5, 12)), ((14, -2), (13.2, -8.5))): mudwall(k, a, b, 5, 1.6, .3, 2)
    vjar(k, -3, -5, 0, 1.3); vjar(k, -5.6, -7, 0, .9, 'trim'); vjar(k, 14.5, -11.5, 0, 1.0, 'ochre'); k.bx += [(-19, 0, 2, 2, 12, 6, 0), (13.2, -6, 2, 2, 8, 6, 10)]; return wob(k, .3)

def courthouse():
    """walled family yard you can walk into: gate, two-storey corner house, shaded gallery, clay oven"""
    k = Kit('courthouse'); W, D = 25, 22; k.cyl = []; H = 8.2
    for a, b, s in (((-W, -D), (-6, -D), 1), ((6, -D), (W, -D), 2), ((W, -D), (W, D), 3), ((-W, D), (W, D), 4), ((-W, -D), (-W, D), 5)): mudwall(k, a, b, H, 1.9, .35, s)
    [k.ring('adobe', [(2.5, -1), (2.3, 1.6), (1.9, 2.6), (1.8, 11), (2.3, 11.6), (2.3, 12.6), (1.4, 13.6), (0, 14.6)], 16, (s * 6, -D), None, [.55, .8, 1, 1, .9, 1, 1, 1]) for s in (-1, 1)]; [k.ring('adobe', [(1.9, -1), (1.8, 1.6), (1.5, 2.6), (1.4, H + .6), (0, H + 2)], 14, (sx * W, sy * D), None, [.55, .8, 1, 1, 1]) for sx in (-1, 1) for sy in (-1, 1)]
    k.beam('timber', (-6.5, -D, 10.6), (6.5, -D, 10.6), .9, 1.1, .1); k.beam('timber', (-7.5, -D, 12.1), (7.5, -D, 12.1), .6, .6, .08); noren(k, Fr((0, -D - .6, 10.2), (0, -1, 0)), 7.6, 2.8, 4, 'cloth')
    c = (-12, 9); z = blockh(k, 23, 22, 12, 3.5, c, 0, 1.0); c2 = (-15, 12); z2 = blockh(k, 15, 14, 10, 3, c2, z, 1.0, False); f = side(23, 22, 12, 0, 4, 0, c); portal(k, f, 5, 8.4, cloth='ochre'); shutter(k, side(23, 22, 12, 0, -5, 5, c)); slitf(k, side(23, 22, 12, 90, 0, 7, c), 4); portal(k, side(15, 14, 10, 0, 2, z, c2), 3.8, 6.8, .8, .8, light=False); slitf(k, side(15, 14, 10, 90, 0, z + 4.6, c2), 3); [slitf(k, side(15, 14, 10, a, 0, z + 4.6, c2), 4) for a in (180, 270)]; [slitf(k, side(23, 22, 12, a, 0, 8.4, c), 5) for a in (180, 270)]
    spouts(k, 23, 22, 12, c, 0, 3, (0, 90)); spouts(k, 15, 14, 10, c2, z, 2)
    for x in (5, 14, 23): k.beam('timber', (x, 10, -.6), (x, 10, 9.6), .7, .7, .1); k.beam('timber', (x, 10, 9.4), (x, 21.6, 10.4), .5, .6, .06)
    k.beam('timber', (3, 10, 9.7), (24, 10, 9.7), .7, .7, .08)
    for i in range(12): y = 9.4 + i * 1.05; k.box('timber', (13.5, y, 10.2 + .09 * i), (21.5, .92, .26), (0, 0, U(-.6, .6)), .05, U(.72, 1.05))
    k.ring('adobe', [(3.4, -.5), (3.3, 1.4), (3.1, 2.2), (2.6, 3.6), (1.6, 4.8), (.9, 5.2), (.9, 5.8), (.5, 5.8), (.4, 5)], 18, (18, -14), 1, [.6, .9, 1, 1, 1, .8, .9, .5, .2]); k.box('dark', (15.0, -14, 1.7), (.7, 1.7, 1.7), I3); k.box('adobe', (14.8, -14, .5), (1.6, 3.4, 1.0), I3, .2); [k.tube('timber', [V((20 + .7 * (i % 3), -18.6 + .1 * i, .35 + .6 * (i // 3))), V((14.8 + .7 * (i % 3), -19 + .1 * i, .35 + .6 * (i // 3)))], .33, 7, U(.8, 1), True, 1) for i in range(7)]
    vjar(k, 1.5, 17.5, 0, 1.5); vjar(k, 4.6, 18.6, 0, 1.2, 'trim'); vjar(k, 8.4, 18.8, 0, 1.4); vjar(k, -22, -18.5, 0, 1.2, 'ochre'); k.box('adobe', (18, 18.4, .7), (10, 3.2, 2.2), I3, .3); k.box('cloth', (18, 18.2, 1.95), (9, 2.6, .35), I3, .12)
    k.bx = [(-15.5, -D, 5, 19, 2.6, 12, 0), (15.5, -D, 5, 19, 2.6, 12, 0), (W, 0, 4, 2.6, 2 * D, 9, 0), (0, D, 4, 2 * W, 2.6, 9, 0), (-W, 0, 4, 2.6, 2 * D, 9, 0), (*c, z / 2 - .5, 23, 22, z + 1, 0), (*c2, (z + z2) / 2, 15, 14, z2 - z, 0), (13.5, 15.8, 10.6, 21.5, 13, .8, 0), (18, 18.4, .7, 10, 3.2, 2.2, 0)]; k.cyl = [(18, -14, 3.2, -1, 4.6)] + [(x, 10, .5, -1, 10) for x in (5, 14)]; return wob(k, .25)

def arcade():
    """market arcade: five open arches with stalls inside, walkable roof with a stair at the end"""
    k = Kit('arcade'); L = 52; w = 10.4; h = 13.6; ar = [((i - 2) * w, 4.15, 6.0) for i in range(5)]; archrow(k, -6.5, 2.0, -L / 2, L / 2, ar, h); k.cyl = []
    k.box('adobe', (0, 6.6, h / 2 - .6), (L, 1.8, h + 1.2), I3, .2); [k.box('adobe', (s * (L / 2 - .8), 0, h / 2 - .6), (1.8, 13, h + 1.2), I3, .2) for s in (-1, 1)]; k.box('adobe', (0, 0, h + .3), (L + 1, 15.4, 1.2), I3, .3); k.box('dark', (0, 0, h - .35), (L - 2, 11.4, .1), I3)
    for s in (-1, 1): mw = Kit('x'); mudwall(mw, (-L / 2 - .2, s * 7.2), (L / 2 + .2, s * 7.2), 1.9, .9, .12, s); merge(k, mw, 0, 0, h + .6)
    for i in range(6): x = (i - 2.5) * w; k.box('trim', (x, -7.7, 6.1), (1.9, .5, .6), I3, .1) if abs(x) < L / 2 else None
    for i in range(16): x = -L / 2 + 2 + (L - 4) * i / 15; k.tube('timber', [V((x, -7.0, h - .9)), V((x, -9.3, h - .85))], .26, 6, .85, True, 1)
    for i, m in ((0, 'ochre'), (1, 'linen'), (3, 'cloth'), (4, 'ochre')):
        x = (i - 2) * w; sail(k, [V((x - 4.6, -13, 7.6)), V((x + 4.6, -13, 7.6)), V((x + 4.6, -7.6, 10.4)), V((x - 4.6, -7.6, 10.4))], m, .55); [k.beam('timber', (x + s * 4.5, -13, -.6), (x + s * 4.5, -13, 7.8), .36, .36, .05) for s in (-1, 1)]
    for i in range(5):
        x = (i - 2) * w; k.box('timber', (x, 4.6, 3.0), (8.4, 2.4, .3), I3, .05); [k.box('timber', (x + s * 3.8, 4.6, 1.4), (.35, 2.2, 3), I3, .05) for s in (-1, 1)]; k.box('timber', (x, 5.2, 6.4), (8.4, 1.4, .25), I3, .04)
        for j in range(4): vjar(k, x - 3 + 2 * j + U(-.2, .2), 4.7, 3.2, U(.42, .6), ('adobe', 'trim', 'ochre', 'linen')[(i + j) % 4]); vjar(k, x - 3 + 2 * j + U(-.2, .2), 5.1, 6.55, U(.34, .46), ('trim', 'ochre', 'adobe')[(i * 2 + j) % 3])
        if i in (0, 1, 3, 4): k.box('timber', (x, -9.6, 1.4), (7.4, 2.6, 2.8), I3, .1); [k.ring(m, [(.95, 2.8), (1.05, 3.4), (.9, 3.45), (.5, 3.75), (0, 3.9)], 12, (x - 2.5 + 1.7 * j, -9.6), 1, [.6, .9, 1, 1, 1]) for j, m in enumerate((('ochre', 'horn', 'trim', 'cloth'), ('linen', 'ochre', 'cloth', 'horn'))[i % 2])]
    [slitf(k, Fr(((i - 2) * w, 7.5, 7.2), (0, 1, 0)), 3 + i % 2, 1.0, 1.9) for i in (0, 1, 3, 4)]; k.box('trim', (0, 7.55, 2.2), (L - .6, .25, .6), I3, .05); [k.tube('timber', [V((x, 7.0, h - .9)), V((x, 9.0, h - .85))], .26, 6, .85, True, 1) for x in range(-24, 25, 6)]
    [lamp(k, Fr(((i - 1.5) * w, -7.4, 9.3), (0, -1, 0))) for i in range(4)]; n = 13; H = h + .9; x = L / 2 + 2.4
    for i in range(n): zz = H * (i + 1) / n; k.box('adobe', (x, -11.5 + 1.4 * (i + .5), zz / 2 - .6), (4.6, 1.5, zz + 1.2), I3, .1, .84 + .14 * (i % 2))
    y1 = -11.5 + 1.4 * n; k.tube('adobe', [V((x + 2.2, -12, 1.4)), V((x + 2.2, y1, H + 1.7))], .5, 8, 1, True, 1)
    k.bx = [(0, 6.6, h / 2 - .5, L, 1.8, h + 1, 0), (0, 0, h + .2, L + 1, 15.4, 1.4, 0), (0, 4.6, 1.6, L - 2, 2.4, 3.4, 0), ('ramp', x, -11.5, y1, 4.6, H)] + [(s * (L / 2 - .8), 0, h / 2 - .5, 1.8, 13, h + 1, 0) for s in (-1, 1)] + [((i - 2.5) * w, -6.5, h / 2 - .5, 2.1, 2, h + 1, 0) for i in range(1, 5)] + [((i - 2) * w, -9.6, 1.4, 7.4, 2.6, 2.8, 0) for i in (0, 1, 3, 4)]; return wob(k, .22)

# ---------- ways over the roofs
def claybridge():
    """clay footbridge, 40 long, slim arch below, rounded rails; ends run into the houses"""
    k = Kit('claybridge'); L = 40; n = 20; w = 3.6; zt = lambda x: 1.6 * (1 - (2 * x / L) ** 2); zb = lambda x: -8.2 + 6.2 * math.sqrt(max(0, 1 - (2 * x / L) ** 2)) if abs(x) < L / 2 else -8.2
    for i in range(n):
        a, b = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n
        fq(k, 'adobe', [(a, -w, zt(a)), (b, -w, zt(b)), (b, w, zt(b)), (a, w, zt(a))], (0, 0, 1), .95); fq(k, 'adobe', [(a, -w - .5, zb(a)), (b, -w - .5, zb(b)), (b, w + .5, zb(b)), (a, w + .5, zb(a))], (0, 0, -1), .55)
        for s in (-1, 1): y = s * (w + .5); fq(k, 'adobe', [(a, y, zb(a)), (b, y, zb(b)), (b, y, zt(b) + 1.2), (a, y, zt(a) + 1.2)], (0, s, 0), [.75, .75, 1, 1]); fq(k, 'adobe', [(a, s * (w - .5), zt(a) - .1), (b, s * (w - .5), zt(b) - .1), (b, s * (w - .5), zt(b) + 1.2), (a, s * (w - .5), zt(a) + 1.2)], (0, -s, 0), [.7, .7, 1, 1])
    for s in (-1, 1): k.tube('adobe', [V((-L / 2 + L * i / n, s * w, zt(-L / 2 + L * i / n) + 1.5)) for i in range(n + 1)], .75, 8, 1, True, None); [k.tube('timber', [V((x, s * (w + .1), zb(x) + 1.4)), V((x, s * (w + 1.7), zb(x) + 1.5))], .26, 6, .85, True, 1) for x in (-14, -7, 0, 7, 14)]
    k.bx = [(x, 0, zt(x) - .75, 8.3, 7.2, 1.5, 0) for x in (-16, -8, 0, 8, 16)] + [(0, s * (w + .1), 1.3, L, .9, 3.0, 0) for s in (-1, 1)]; k.cyl = []; return wob(k, .15)
def plankbridge():
    """rope-and-plank bridge, 30 long, 5 wide, hangs a little"""
    k = Kit('plankbridge'); L = 30; z = lambda x: -1.5 * (1 - (2 * x / L) ** 2); m = 27
    for i in range(m): x = -L / 2 + L * (i + .5) / m; k.box('timber', (x, U(-.12, .12), z(x)), (.94, 5.0 + U(-.3, .3), .24), (0, 0, U(-2, 2)), .05, U(.7, 1.05))
    for s in (-1, 1):
        k.tube('rope', [V((-L / 2 + L * i / 14, s * 2.2, z(-L / 2 + L * i / 14) - .2)) for i in range(15)], .16, 6, 1, True, 1); k.tube('rope', [V((-L / 2 + L * i / 14, s * 2.6, z(-L / 2 + L * i / 14) * 1.15 + 3.0)) for i in range(15)], .15, 6, 1, True, 1)
        for i in range(1, 12): x = -L / 2 + L * i / 12; k.tube('rope', [V((x, s * 2.3, z(x) - .1)), V((x, s * 2.6, z(x) * 1.15 + 3.0))], .07, 4, .9, False, 1)
        for e in (-1, 1): k.beam('timber', (e * L / 2, s * 2.6, -1.2), (e * L / 2, s * 2.7, 4.0), .55, .55, .08); k.tube('rope', [V((e * L / 2, s * 2.65, q)) for q in (2.6, 3.3)], .42, 8, 1, True, 1)
    k.bx = []; k.cyl = []; return k

# ---------- walls, work and trade
def lowwall(name, sd, L=18, h=4.6, gap=False):
    k = Kit(name)
    if gap: mudwall(k, (-L / 2, 0), (-1.2, 0), h, 1.5, .8, sd); mudwall(k, (2.4, .1), (L / 2, 0), h - 1.6, 1.5, 1.1, sd + 3); [k.box('adobe', (U(-1, 2.4), U(-1.6, 1.6), .3), (U(.8, 1.5), U(.6, .9), .6), (U(-15, 15), U(-15, 15), U(0, 90)), .12, U(.8, 1)) for _ in range(7)]
    else: mudwall(k, (-L / 2, 0), (L / 2, 0), h, 1.5, .3, sd); [k.ring('adobe', [(1.35, -1), (1.25, 1.6), (1.05, 2.4), (1.0, h + .3), (.7, h + .8), (0, h + 1.0)], 12, (s * L / 2, 0), None, [.55, .8, 1, 1, 1, 1]) for s in (-1, 1)]
    k.cyl = []; k.bx = [(0, 0, h / 2 - .5, L, 1.9, h, 0)]; return k
def waterstore():
    """row of tall water jars on a stand with a dripping trough and dipper"""
    k = Kit('waterstore'); k.box('adobe', (0, 0, .55), (13, 3.6, 2.2), I3, .3); [vjar(k, -4.6 + 3.1 * i, .1, 1.55, 1.25 + .1 * (i % 2), ('adobe', 'trim', 'adobe', 'adobe')[i], 1.25) for i in range(4)]; [k.beam('timber', (x, 1.6, -.5), (x, 1.6, 8.2), .4, .4, .05) for x in (-6.6, 6.6)]; k.beam('timber', (-7.4, 1.6, 8.2), (7.4, 1.6, 8.2), .36, .36, .05); [k.beam('timber', (x, 1.6, 8.2), (x, -2.6, 7.2), .3, .3, .04) for x in (-6.6, 6.6)]; sail(k, [V((-7, -2.8, 7.2)), V((7, -2.8, 7.2)), V((7, 1.7, 8.3)), V((-7, 1.7, 8.3))], 'linen', .35)
    k.box('timber', (0, -2.9, .7), (6, 1.8, 1.5), I3, .15, .85); k.box('pane', (0, -2.9, 1.38), (5.2, 1.2, .1), I3); vjar(k, 5.6, -3.2, 0, .8, 'trim'); k.bx = [(0, 0, 2.4, 13, 3.6, 6.4, 0)]; k.cyl = []; return k
def oven():
    k = Kit('oven'); k.ring('adobe', [(3.5, -.6), (3.3, 1.4), (3.1, 2.3), (2.6, 3.9), (1.6, 5.1), (.9, 5.5), (.9, 6.2), (.5, 6.2), (.4, 5.3)], 20, (0, 0), 1, [.55, .9, 1, 1, 1, .8, .9, .5, .2]); f = Fr((0, -2.9, 0), (0, -1, 0)); A = arch(2.2, 2.4, 8); k.box('dark', (0, -2.8, 1.75), (1.9, 1.24, 1.9), I3); k.tube('adobe', [f(x, .15, .9 + z) for x, z in A], .4, 8, .95, True, 1); k.box('adobe', (0, -3.7, .45), (4.2, 2.2, 1.1), I3, .2)
    [k.tube('timber', [V((3.9 + .75 * (i % 3) + .35 * (i // 3), -2.2, .35 + .62 * (i // 3))), V((3.9 + .75 * (i % 3) + .35 * (i // 3), 2.0 + U(-.3, .3), .35 + .62 * (i // 3)))], .34, 7, U(.75, 1), True, 1) for i in range(7 - 1)]; k.beam('timber', (-2.9, -4.5, 0), (-2.4, -2.6, 6.2), .16, .16, .03); k.box('timber', (-2.32, -2.35, 6.6), (1.3, .15, 1.5), (0, 0, 15), .04); vjar(k, -4.4, -1, 0, .9, 'adobe'); k.cyl = [(0, 0, 3.2, -1, 5)]; k.bx = []; return k
def potrack():
    """potter's shelf: drying pots, wheel and clay heap"""
    k = Kit('potrack'); [k.beam('timber', (x, y, -.5), (x, y, 8.4), .34, .34, .05) for x in (-5, 0, 5) for y in (-1, 1)]
    for z in (1.4, 3.9, 6.4): [k.box('timber', (0, y, z), (11, .85, .18), (0, 0, U(-.4, .4)), .04, U(.8, 1.05)) for y in (-.9, 0, .9)]; [vjar(k, x + U(-.2, .2), U(-.3, .3), z + .15, U(.44, .62), random.choice(('adobe', 'trim', 'ochre', 'adobe', 'horn'))) for x in (-4.2, -2.9, -1.5, 1.4, 2.8, 4.2) if U(0, 1) < .88]
    k.ring('timber', [(1.5, 1.9), (1.5, 2.15), (0, 2.16)], 16, (3, -4), 1, [.7, 1, 1]); k.tube('timber', [V((3, -4, -.2)), V((3, -4, 2))], .25, 8); vjar(k, 3, -4, 2.2, .55); k.ring('adobe', [(2.0, -.2), (1.7, .6), (1.0, 1.2), (0, 1.5)], 14, (-2.6, -4), 1, [.6, .85, .9, .9]); vjar(k, -5.6, -3, 0, 1.0, 'trim'); k.bx = [(0, 0, 3.6, 11, 2.6, 9, 0)]; k.cyl = []; return k
def dyeyard():
    """three dye vats, cloth drying on lines above"""
    k = Kit('dyeyard'); k.cyl = []
    for i, m in enumerate(('cloth', 'ochre', 'linen')): x = -6 + 6 * i; k.ring('adobe', [(2.7, -.6), (2.5, 1.6), (2.6, 2.1), (2.3, 2.3), (1.95, 2.2), (1.9, 1.5)], 18, (x, 0), 1, [.55, 1, 1, 1, .8, .5]); k.ring(m, [(1.95, 1.75), (0, 1.75)], 18, (x, 0), 1, [.6, .6]); k.cyl.append((x, 0, 2.5, -1, 2.2))
    [k.beam('timber', (x, y, -.6), (x, y, 10), .42, .42, .06) for x in (-10.5, 10.5) for y in (3.4, 6.6)]; [k.tube('rope', [V((-10.5 + 21 * i / 8, y, 9.7 - .5 * math.sin(pi * i / 8))) for i in range(9)], .09, 5, 1, False, 1) for y in (3.4, 6.6)]
    for y, L in ((3.4, ((-7.6, 4.2, 6.2, 'cloth'), (-2.2, 4.6, 7.0, 'ochre'), (4.2, 5.4, 5.6, 'linen'))), (6.6, ((-5, 5, 6.6, 'ochre'), (1.6, 4.4, 5.4, 'cloth'), (7, 3.8, 6.8, 'linen')))): [hangcloth(k, x, y, 9.3, w, h, m) for x, w, h, m in L]
    k.tube('timber', [V((-6.8, -2.4, -.2)), V((-5.6, .6, 5.2))], .16, 6, 1); vjar(k, 9.4, -.6, 0, 1.0); k.bx = []; return k
def hangcloth(k, x, y, z, w, h, m):
    T = TILE[m]; g, n = 5, 5; P = lambda a, b: V((x - w / 2 + w * a / g, y + .28 * math.sin(a * 1.4 + b * .7 + x) * (b / n), z - .12 * math.sin(pi * a / g) - h * b / n))
    for a in range(g):
        for b in range(n): q = [P(a, b + 1), P(a + 1, b + 1), P(a + 1, b), P(a, b)]; uv = [(v.x / T, v.z / T) for v in q]; k.poly(m, q, uv, 1); k.poly(m, q[::-1], uv[::-1], .78)
def clothline():
    k = Kit('clothline'); [k.beam('timber', (s * 8, 0, -.6), (s * 8.2, 0, 9.2), .4, .4, .05) for s in (-1, 1)]; [k.beam('timber', (s * 8.2, -1.2, 8.6), (s * 8.2, 1.2, 8.6), .28, .28, .04) for s in (-1, 1)]; k.tube('rope', [V((-8.1 + 16.2 * i / 8, 0, 8.7 - .5 * math.sin(pi * i / 8))) for i in range(9)], .08, 5, 1, False, 1); [hangcloth(k, *q) for q in ((-5.2, 0, 8.4, 3.2, 4.4, 'linen'), (-1.2, 0, 8.25, 3.6, 5.4, 'cloth'), (3.0, 0, 8.25, 2.8, 3.8, 'linen'), (6.1, 0, 8.4, 2.2, 4.8, 'ochre'))]; k.cyl = [(-8, 0, .4, -1, 9), (8, 0, .4, -1, 9)]; k.bx = []; return k
def windfence():
    """woven screen against blown sand, sand heaped at its foot"""
    k = Kit('windfence'); L = 18; [k.beam('timber', (x, 0, -.8), (x + U(-.2, .2), U(-.2, .2), 7.4 + U(-.5, .4)), .4, .4, .05) for x in (-9, -3, 3, 9)]; [k.tube('timber', [V((-9.6, -.25, z)), V((9.6, -.25, z + U(-.2, .2)))], .14, 6, 1, True, 1) for z in (1.6, 4.2, 6.4)]
    for i in range(60): x = -8.9 + 17.8 * i / 59; k.box('timber', (x, .05 * (-1) ** i, 3.4 + U(-.2, .2)), (.24, .14, 6.8 + U(-.5, .5)), (0, U(-1.5, 1.5), 0), 0, U(.95, 1.35))
    n = 9
    for s, w, h in ((-1, 4.2, 2.0), (1, 2.6, 1.0)):
        G = lambda i, j: V((-10.5 + 21 * i / n, s * w * j / 4 * (1 - .5 * abs(2 * i / n - 1) ** 3), h * (1 - (j / 4)) ** 1.6 * max(0, 1 - abs(2 * i / n - 1) ** 2.6) * (1 + .25 * math.sin(i * 2.1)) - .12 - .25 * (j == 4)))
        for i in range(n):
            for j in range(4): fq(k, 'dune', [G(i, j), G(i + 1, j), G(i + 1, j + 1), G(i, j + 1)], (0, s * .3, 1), 1)
    k.cyl = []; k.bx = [(0, 0, 3, 18.6, .8, 8, 0)]; return k
def bricks():
    """mud bricks drying in the sun, a stack, mould and mud pit"""
    k = Kit('bricks'); [k.box('adobe', (-5 + 1.7 * i + U(-.1, .1), -3 + 1.05 * j + U(-.08, .08), .3), (1.4, .75, .55), (0, 0, U(-4, 4)), .07, U(.72, 1.0)) for i in range(5) for j in range(5) if U(0, 1) < .92]
    for z in range(6):
        for i in range(5):
            for j in range(3):
                if z > 3 and i > 3 - (z - 3): continue
                k.box('adobe', ((5 + 1.5 * i if z % 2 == 0 else 5.2 + 1.5 * i), 1.0 + .85 * j, .3 + .58 * z), (1.42, .78, .54), (0, 0, U(-2, 2)), .06, U(.7, 1.0))
    k.ring('adobe', [(2.4, -.2), (2.2, .5), (1.6, .6), (1.4, .35), (0, .4)], 16, (6.5, -4), 1, [.5, .7, .6, .45, .5]); k.beam('timber', (5.2, -5.2, .5), (8.0, -2.4, 4.2), .18, .18, .03); k.box('timber', (1.6, -4.6, .35), (3.4, .2, .6), (0, 0, 12), .03); k.box('timber', (1.8, -3.6, .35), (3.4, .2, .6), (0, 0, 12), .03); k.bx = [(8, 1.8, 1.6, 7.6, 2.8, 3.6, 0)]; k.cyl = []; return k
def sandtools():
    """shovels, rake, broom and a hand barrow for clearing sand; wall at +Y"""
    k = Kit('sandtools'); k.beam('timber', (-4.5, .7, 4.6), (4.5, .7, 4.6), .3, .3, .05); [(k.tube('timber', [V((x, .75, -.8)), V((x, .72, 5.3))], [.27, .2], 7, .9, True, 1), k.beam('timber', (x, 2.5, -.3), (x, .85, 3.6), .24, .24, .04), k.ring('adobe', [(.8, -.4), (.62, .5), (.3, .75), (0, .78)], 10, (x, .75), 1, [.6, .95, 1, 1])) for x in (-4.3, 4.3)]
    for x, t in ((-3, 0), (-1.4, 1), (.4, 0), (2.2, 2)):
        k.tube('timber', [V((x, -1.1, .4)), V((x + .1, .5, 7.2))], .13, 6, 1)
        if t == 0: k.box('iron', (x - .02, -1.25, .5), (1.1, .16, 1.5), (13, 0, 0), .05)
        elif t == 1: k.beam('timber', (x - 1.1, -1.15, .35), (x + 1.1, -1.15, .35), .25, .25, .03); [k.box('timber', (x - .9 + .36 * i, -1.25, .05), (.12, .12, .6), I3) for i in range(6)]
        else: k.ring('linen', [(.8, -.05), (.5, 1.1), (.18, 1.6)], 9, (x, -1.05), 1, [.5, .8, .8])
    k.box('timber', (5.6, -1.6, 1.4), (3.4, 2.6, .25), (0, 8, 0), .05); [k.box('timber', (5.6, -1.6 + s * 1.3, 1.9), (3.4, .2, 1.0), (0, 8, 0), .04) for s in (-1, 1)]; k.ring('dune', [(1.2, 1.5), (.7, 2.4), (0, 2.7)], 10, (5.7, -1.6), 1); [k.beam('timber', (3.9, -1.6 + s * 1.1, 1.2), (1.6, -1.6 + s * 1.1, 1.9), .2, .2, .03) for s in (-1, 1)]; k.disc('timber', (7.2, -1.6, .75), (0, 1, 0), .75, .3, 12); k.cyl = []; k.bx = [(5.6, -1.6, 1.2, 3.6, 2.8, 2.4, 0)]; return k
def seat():
    """clay bench with cushions and a low table"""
    k = Kit('seat'); k.box('adobe', (0, 1.2, .75), (11, 2.8, 2.3), I3, .35); k.box('adobe', (0, 2.6, 1.9), (11, 1.0, 4.4), I3, .35); [k.box(m, (x, 1.0, 2.1), (3.0, 2.2, .5), (0, 0, U(-3, 3)), .2) for x, m in ((-3.4, 'cloth'), (0, 'ochre'), (3.4, 'cloth'))]; k.ring('timber', [(1.7, 1.5), (1.7, 1.75), (0, 1.76)], 14, (0, -2.6), 1, [.7, 1, 1]); [k.beam('timber', (q * 1.0, -2.6 + p * 1.0, -.2), (q * .8, -2.6 + p * .8, 1.6), .22, .22, .03) for q in (-1, 1) for p in (-1, 1)]; vjar(k, .3, -2.5, 1.76, .38, 'trim'); vjar(k, -.6, -2.9, 1.76, .2, 'horn'); k.cyl = [(0, -2.6, 1.6, -1, 1.7)]; k.bx = [(0, 1.6, .8, 11, 3.4, 2.5, 0)]; return k
def roofset():
    """roof clutter: water tank, vent pots, rug over a rack, bird perch"""
    k = Kit('roofset'); k.ring('adobe', [(2.6, -.2), (2.5, 3.4), (2.2, 4.2), (1.2, 4.7), (1.2, 5.1), (0, 5.2)], 18, (-4, 1), 1, [.65, 1, 1, .9, 1, .9]); k.ring('trim', [(2.55, 2.5), (2.68, 2.55), (2.68, 3.0), (2.5, 3.05)], 18, (-4, 1), 1); [k.ring('adobe', [(.75, -.2), (.6, 1.9), (.8, 2.1), (.8, 2.5), (.45, 2.5), (.4, 1.6), (0, 1.5)], 12, (x, y), 1, [.7, 1, 1, 1, .7, .3, .2]) for x, y in ((.2, 2.6), (1.9, 3.0))]; [k.beam('timber', (x, -2, -.2), (x, -2, 4.4), .28, .28, .04) for x in (1, 6)]; k.beam('timber', (.4, -2, 4.4), (6.6, -2, 4.4), .28, .28, .04); hangcloth(k, 3.5, -2.2, 4.5, 3.8, 3.6, 'cloth'); hangcloth(k, 3.5, -1.8, 4.5, 3.8, 2.2, 'cloth'); k.tube('timber', [V((6, 3, -.2)), V((6, 3, 9.5))], [.2, .12], 6, 1); k.beam('timber', (4.8, 3, 8.6), (7.2, 3, 8.6), .16, .16, .02); vjar(k, -1.2, -2.2, 0, .8, 'ochre'); k.cyl = [(-4, 1, 2.4, -.2, 5)]; k.bx = []; return k
def shutters(): k = Kit('shutters'); shutter(k, Fr((0, 0, 0), (0, -1, 0)), 3.0, 3.8); k.box('timber', (0, -1.3, -.55), (4.6, 1.6, .22), I3, .04); vjar(k, -.9, -1.3, -.45, .34, 'trim'); vjar(k, .8, -1.4, -.45, .28, 'ochre'); k.cyl = []; k.bx = []; return k
def slatawn():
    """timber slat awning on two props; wall at y=0"""
    k = Kit('slatawn'); [k.beam('timber', (s * 4.6, .8, 0), (s * 4.6, -5, -1.7), .3, .36, .04) for s in (-1, 0, 1)]; [k.beam('timber', (s * 4.2, .8, -4.2), (s * 4.2, -4.0, -1.6), .28, .28, .04) for s in (-1, 1)]
    for i in range(11): t = i / 10; k.box('timber', (U(-.1, .1), .2 - 5.1 * t, .28 - 1.68 * t), (10.4 + U(-.4, .4), .34, .12), (-16, 0, U(-.6, .6)), .03, U(.72, 1.1))
    k.cyl = []; k.bx = []; return k
def poolrim():
    """spring basin: worn stone kerb in two steps around round water, r 22 outside"""
    random.seed(4); k = Kit('poolrim'); k.ring('strata', [(22.2, -2), (22.2, .2), (19.3, .2), (19.3, -.55), (16.75, -.55), (16.75, -2.4)], 40, (0, 0), 1, [.4, .5, .5, .42, .42, .4])
    for r0, r1, z0, n in ((19.2, 22.4, .55, 30), (16.6, 19.4, -.25, 26)):
        for i in range(n):
            a, b = 2 * pi * i / n + .012, 2 * pi * (i + 1) / n - .012; j = U(-.35, .45); z = z0 + U(-.1, .12); P = lambda r, g, q: V((r * math.cos(g), r * math.sin(g), q)); T = TILE['strata'] * .6
            t = [P(r0, a, z), P(r1 + j, a, z), P(r1 + j, b, z), P(r0, b, z)]; o = U(0, 1); k.poly('strata', t, [(v.x / T + o, v.y / T) for v in t], U(.78, 1.02)); c = (t[0] + t[2]) / 2
            for q0, q1 in ((0, 1), (1, 2), (2, 3), (3, 0)): e = (t[q0] + t[q1]) / 2 - c; fq(k, 'strata', [t[q0], t[q1], t[q1] - UPZ * 2.2, t[q0] - UPZ * 2.2], e, .62)
    k.ring('dune', [(16.8, -.5), (14, -2.2), (8, -4.2), (0, -4.8)], 36, (0, 0), 4, [.8, .62, .5, .42]); k.cyl = []; k.bx = []; return k

# ---------- land
def rock2(name, sd, rx, ry, h, seg=60, steps=2, lean=0):
    """sandstone mass: ridged buttresses, deep clefts, set-back ledges with sand on them; rolling sand-covered top"""
    k = Kit(name); T = TILE['strata']; r_ = random.Random(sd); beds = []; z = -14
    while z < h: t = r_.uniform(6, 17); beds.append((z, min(h, z + t), r_.uniform(-1, 1))); z += t
    led = sorted(h * (q + r_.uniform(-.06, .06)) for q in ([.42, .74][:steps] if steps > 1 else [.6][:steps])); R = (rx + ry) / 2; am = min(1, R / 50)
    def bed(z): b = next((b for b in beds if b[0] <= z <= b[1]), beds[-1]); u = (z - b[0]) / max(.1, b[1] - b[0]); return b[2] * 1.6 + 1.5 * math.sin(pi * min(1, max(0, u))) ** .6
    zs = sorted({q for b in beds for q in (b[0] + .02, b[0] + (b[1] - b[0]) * .3, b[0] + (b[1] - b[0]) * .7, b[1] - .6)} | {q + e for q in led for e in (-.4, .4)} | {3.0}); zs = [q for i, q in enumerate(zs) if i == 0 or q - zs[i - 1] > .3]
    def P(i, z):
        a = 2 * pi * (i % seg) / seg; c, s = math.cos(a), math.sin(a); e = (abs(c) ** 2.7 + abs(s) ** 2.7) ** (-1 / 2.7); t = max(0, z) / h
        big = 1 - abs(NZ.noise(V((c * 1.9 + sd * 3.1, s * 1.9, z * .004)))) * 2.6; mid = 1 - abs(NZ.noise(V((c * 4.6 + sd, s * 4.6 + 9, z * .009)))) * 2.4; fine = NZ.noise(V((c * 13, s * 13 + sd, z * .03))); f2 = NZ.noise(V((c * 22, s * 22 + sd, z * .12)))
        inset = sum((5.5 + 4.5 * NZ.noise(V((c * 2.3 + q, s * 2.3, sd)))) * am for q in led if z > q); foot = max(0, 1 - max(0, z + 4) / (h * .14 + 6)) ** 2 * 7 * am
        o = (big * 9 + mid * 4.5 + fine * 1.8 + f2 * .9 - 9) * am + bed(z) * am - inset + foot - 5 * t * am; crest = (NZ.noise(V((c * 1.7 + sd * 2, s * 1.7, 1.5))) * .10 + NZ.noise(V((c * 5, s * 5, sd))) * .05) * h * t ** 4
        return V((c * (rx * e + o) + lean * t, s * (ry * e + o), z + crest + NZ.noise(V((c * 3, s * 3, sd + z * .03))) * 1.5))
    G = [[P(i, z) for z in zs] for i in range(seg)]; d = lambda q: math.hypot(q.x - lean * max(0, q.z) / h, q.y); M = len(zs); vv = [0]
    for j in range(1, M): vv.append(vv[-1] + min(sum((G[i][j] - G[i][j - 1]).length for i in range(seg)) / seg, (zs[j] - zs[j - 1]) * 1.6 + 1.2) / T)
    ct = [[max(.60, min(1.06, .98 + (d(G[i][j]) - (d(G[i - 2][j]) + d(G[(i + 2) % seg][j])) / 2) * .05 - (.08 if j and zs[j] - zs[j - 1] < .9 else 0))) for j in range(M)] for i in range(seg)]
    for i in range(seg):
        u0, u1 = [round(2 * pi * R / T) * q / seg for q in (i, i + 1)]; I = (i + 1) % seg
        for j in range(M - 1):
            q = [G[i][j], G[I][j], G[I][j + 1], G[i][j + 1]]; n = (q[1] - q[0]).cross(q[3] - q[0]); wide = (d(q[0]) + d(q[1]) - d(q[2]) - d(q[3])) / 2 > 3.2; m = 'dune' if wide and n.length > 1e-6 and n.normalized().z > .72 and zs[j] > 6 else 'strata'
            k.poly(m, q, [(p.x / 18, p.y / 18) for p in q] if m == 'dune' else [(u0, vv[j]), (u1, vv[j]), (u1, vv[j + 1]), (u0, vv[j + 1])], .78 if m == 'dune' else [ct[i][j], ct[I][j], ct[I][j + 1], ct[i][j + 1]])
    top = [G[i][-1] for i in range(seg)]; c = sum(top, V((0, 0, 0))) / seg; zc = c.z; ts = [0, .035, .12, .26, .44, .64, .84]; sm = lambda t: t * t * (3 - 2 * t)
    def C(i, t):
        p = top[i % seg]; q = p.lerp(c, t); hz = NZ.noise(V((q.x * .022 + sd, q.y * .022, 4))) * 7 * am + NZ.noise(V((q.x * .06, q.y * .06 + sd, 9))) * 2.2 * am; s = sm(min(1, t * 1.7)); q.z = p.z * (1 - s) + (zc + 1.5) * s + hz * s + (1.1 if t > 0 else 0) * min(1, t * 9); return q
    cz = C(0, 1); cz = V((c.x, c.y, sum(C(i, .84).z for i in range(seg)) / seg))
    for i in range(seg):
        for a, b in zip(ts, ts[1:]):
            q = [C(i, a), C(i + 1, a), C(i + 1, b), C(i, b)]
            if b == ts[1]: u0, u1 = [round(2 * pi * R / T) * e / seg for e in (i, i + 1)]; k.poly('strata', q, [(u0, vv[-1]), (u1, vv[-1]), (u1, vv[-1] + .06), (u0, vv[-1] + .06)], .98)
            else: k.poly('dune', q, [(p.x / 18, p.y / 18) for p in q], [.86, .86, .95, .95] if a < .1 else .95)
        q = [C(i, ts[-1]), C(i + 1, ts[-1]), cz]; k.poly('dune', q, [(p.x / 18, p.y / 18) for p in q], .95)
    k.cyl = []; k.bx = [(lean * .4, 0, h / 2 - 4, rx * 1.78, ry * 1.78, h, 0)]; return k
def rockarch2():
    """natural arch over the narrow way in, layers lie flat across it"""
    k = Kit('rockarch'); T = TILE['strata']; n = 40; seg = 26; pts = []
    for i in range(n + 1): a = pi * i / n; pts.append((V((-44 * math.cos(a), 4 * math.sin(a * 2), -10 + 88 * abs(math.sin(a)) ** .72)), 12.5 - 4.5 * math.sin(a)))
    R = []
    for i, (p, r) in enumerate(pts):
        t = (pts[min(n, i + 1)][0] - pts[max(0, i - 1)][0]).normalized(); y = V((0, 1, 0)); x = y.cross(t).normalized(); L = []
        for b in [2 * pi * j / seg for j in range(seg)]:
            o = x * math.cos(b) + y * math.sin(b) * 1.25; q = p + o * r; w = 1 + .20 * NZ.noise(q * .045) + .10 * NZ.noise(q * .13); st = .055 * math.sin(q.z * .85 + 1.5 * NZ.noise(q * .02)) * (1 - abs(x.z * math.cos(b))) + .03 * math.sin(q.z * 2.3); L.append(p + o * r * (w + st))
        R.append(L)
    for i in range(n):
        for j in range(seg):
            q = [R[i][j], R[i][(j + 1) % seg], R[i + 1][(j + 1) % seg], R[i + 1][j]]; nn = (q[1] - q[0]).cross(q[3] - q[0]); nn = nn.normalized() if nn.length > 1e-6 else UPZ; c = .95 if nn.z > -.3 else .72
            uv = [(p.x / T, p.y / T) for p in q] if abs(nn.z) > .78 else [(p.y / T, p.z / T) for p in q] if abs(nn.x) > abs(nn.y) else [(p.x / T, p.z / T) for p in q]; k.poly('strata', q, uv, [c * (1 if p.z > 5 else .82) for p in q])
    k.cyl = []; k.bx = [(s * 43, 0, 26, 22, 28, 74, 0) for s in (-1, 1)]; return k
def scree(name, sd):
    """fallen blocks at the foot of a cliff"""
    r_ = random.Random(sd); k = Kit(name)
    for i in range(9): rr_ = r_.choice((1.4, 1.8, 2.4, 3.2, 4.6)); b = sand.boul('b', sd * 10 + i, rr_); merge(k, b, r_.uniform(-14, 14), r_.uniform(-5, 5), -rr_ * .25)
    k.cyl = []; k.bx = []; return k

NEW = dict(stepped=stepped, fort=fort, vaults=vaults, windtower=windtower, granary=granary, beehives=beehives, courthouse=courthouse, arcade=arcade, claybridge=claybridge, plankbridge=plankbridge,
    lowwall_a=lambda: lowwall('lowwall_a', 3), lowwall_b=lambda: lowwall('lowwall_b', 17, 16, 4.8, True), waterstore=waterstore, oven=oven, potrack=potrack, dyeyard=dyeyard, clothline=clothline, windfence=windfence, bricks=bricks, sandtools=sandtools, seat=seat, roofset=roofset, shutters=shutters, slatawn=slatawn, poolrim=poolrim,
    rock_a=lambda: rock2('rock_a', 3, 92, 44, 176), rock_b=lambda: rock2('rock_b', 8, 74, 40, 136), rock_c=lambda: rock2('rock_c', 12, 44, 38, 92, 48, 1), spire=lambda: rock2('spire', 21, 14, 12, 64, 30, 1, 3), rockarch=rockarch2, scree_a=lambda: scree('scree_a', 5), scree_b=lambda: scree('scree_b', 9))
sand.SAND.clear(); sand.SAND.update(NEW)
_tx = {'adobe': 'adobe2', 'strata': 'strata3'}
_m0 = sand.mats
def mats():
    M = _m0()
    for m, t in _tx.items():
        for n in M[m].node_tree.nodes:
            if n.type == 'TEX_IMAGE': f = os.path.basename(n.image.filepath).split('_')[-1]; cs = n.image.colorspace_settings.name; n.image = bpy.data.images.load(f'{S_}/tex/{t}_{f}', check_existing=True); n.image.colorspace_settings.name = cs
    for c in ('clayr', 'clayo'): M[c] = M['adobe'].copy()
    return M
sand.mats = mats
if __name__ == '__main__': sand.run()
