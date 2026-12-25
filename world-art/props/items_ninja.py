"""Throwing tools and seals (2026-12-22): kunai, shuriken, senbon, seal tag, tagged kunai, smoke and flash bomb, chakra paper, three sealing plates.
python items_ninja.py tex  ->  items_ninja_*.png      gentle_blender items_ninja.py prev|one:<name>|export"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items_kit import *
P = dict(blade=(0, 0, 512, 128), wrap=(512, 0, 256, 128), cord=(768, 0, 256, 128), star=(0, 128, 256, 256), iron=(256, 128, 256, 128), steel=(256, 256, 256, 128),
         tag=(512, 128, 192, 384), chakra=(768, 128, 256, 256), smoke=(0, 384, 256, 256), flash=(256, 384, 256, 256), wood=(768, 384, 256, 256), monkey=(0, 640, 256, 256), trigram=(256, 640, 256, 256), armor=(512, 640, 256, 256),
         paper=(768, 640, 256, 128), rope=(512, 512, 256, 64), fuse=(512, 576, 256, 64), edge=(768, 768, 256, 128))
if 'tex' in sys.argv:
    import numpy as np
    A = Atlas('ninja', seed=12); pi = np.pi
    def blade(u, v, n):      # u base -> tip, v 0 = middle ridge, 1 = edge
        dark = .285 + .040 * n(22, 10) + .016 * n(3, 3); lit = .47 + .02 * n(40, 1.2) + .012 * n(3, 1)
        flat = mix(dark, lit, step(v + .05 * n(14, 6), .10, .62) * (.55 + .45 * step(u, .02, .30))); g = .70 + .06 * (v - .7) / .3 + .022 * n(1.3, 14)
        t = step(v + .010 * n(12, 3), .665, .69); c = mix(flat, g, t); c = c + .10 * np.exp(-((v - .672) / .012) ** 2) - .10 * np.exp(-((v - .645) / .014) ** 2) + .10 * np.exp(-(v / .03) ** 2)
        sc = np.clip(n(30, .8) - 2.1, 0, 1) * .16; c = c + sc - .10 * np.clip(n(4, 4) - 1.7, 0, 1) - .12 * step(-u, -.05, 0); rust = np.clip(n(7, 5) - 1.6, 0, 1) * (1 - t) * .5
        col = np.stack([c * .985, c * 1.0, c * 1.035], -1); col = mix(col, rgb(.30, .20, .14), rust)
        return col, .84 - .5 * rust, .44 - .14 * t + .04 * n(8, 8) + .3 * rust, 2.2 * n(9, 5) * (1 - t) * .5 + .8 * n(30, 1) * .4 - 5 * t * 0
    A.put(P['blade'], blade, .5)
    def wrap(u, v, n, base=rgb(.60, .545, .45), low=rgb(.27, .225, .18), k=6.0):      # cloth strip wound round the grip: u along, v around
        a = u * k + v; f = a % 1; thread = np.sin((u * k - v * 2.2) * 2 * pi * 9) * .5 + .5; weave = np.sin(f * 2 * pi * 10) * .5 + .5
        h = np.sqrt(np.clip(1 - (2 * f - 1) ** 2, 0, 1)); sh = step(f, 0, .16) * (1 - .55 * step(f, .80, 1)); dirt = np.clip(.45 + .28 * n(20, 26) + .18 * n(5, 5), 0, 1)
        c = mix(low, base, sh)[...] * (.86 + .10 * thread + .07 * weave)[..., None]; c = mix(c, c * rgb(.62, .54, .48), dirt * .75); c = mix(c, rgb(.33, .10, .08), np.clip(n(16, 22) - 1.75, 0, 1) * .0)
        return c, 0, .86 + .04 * n(3, 3), 5 * h + .8 * thread + .7 * weave
    A.put(P['wrap'], wrap, 1.0)
    def cord(u, v, n):
        a = u * 9; f = a % 1; h = np.sqrt(np.clip(1 - (2 * f - 1) ** 2, 0, 1)); tw = np.sin((a * 1.0 + v * 26) * 2 * pi) * .5 + .5; c = (.35 + .65 * h) * (.80 + .25 * tw) + .05 * n(9, 9)
        return c[..., None] * rgb(.40, .092, .078), 0, .80, 6 * h + 1.2 * tw
    A.put(P['cord'], cord)
    def iron(u, v, n):
        c = .235 + .03 * n(12, 12) + .025 * n(3, 3); w = np.clip(n(14, 14) - 1.3, 0, 1); c = c + w * .10; return np.stack([c * 1.0, c * .99, c * 1.02], -1), .78, .52 - w * .18 + .03 * n(6, 6), 1.6 * n(6, 6) + .3 * n(2, 2)
    A.put(P['iron'], iron, .5)
    def steel(u, v, n):
        c = .60 + .035 * n(40, 1.0) + .03 * n(14, 14) - .12 * np.clip(n(4, 4) - 1.6, 0, 1); return np.stack([c * .985, c, c * 1.03], -1), .85, .34 + .04 * n(10, 10), .6 * n(40, 1)
    A.put(P['steel'], steel, .4)
    def star(u, v, n):       # whole star seen from above
        x, y = (u - .5) * 2, (v - .5) * 2; r = np.hypot(x, y); a = np.arctan2(y, x); q = np.abs(((a / (pi / 2) + .5) % 1) - .5) * (pi / 2); along = r * np.cos(q); off = r * np.sin(q); half = STAR(along, np)
        e = off / np.maximum(half, 1e-3); t = step(e, .56, .62) * step(along, .30, .36); c = .29 + .035 * n(8, 8) + .03 * n(2.5, 2.5) + .10 * step(along, .15, .9); c = mix(c, .68 + .03 * n(2, 2), t) + .09 * np.exp(-((e - .585) / .03) ** 2) * step(along, .3, .36)
        rr = np.exp(-((r - .245) / .018) ** 2); c = c + .10 * rr - .10 * np.exp(-((r - .285) / .02) ** 2) + .12 * np.clip(n(24, 1) - 2, 0, 1); c = c + .08 * np.exp(-(off / .012) ** 2) * step(along, .34, .42)
        return np.stack([c * .985, c, c * 1.035], -1), .84, .45 - .14 * t + .04 * n(8, 8), 2 * n(8, 8) * (1 - t) - 3 * np.exp(-((r - .285) / .02) ** 2)
    def STAR(a, m): return m.interp(a, [0, .20, .30, .46, .60, 1.0], [.30, .205, .155, .20, .185, .012])
    A.put(P['star'], star, .5)
    def aged(u, v, n, base=rgb(.80, .735, .60), burn=.20, w=1., h=1.):
        fib = .018 * n(26, 1) + .018 * n(1, 20) + .012 * n(1.5, 1.5); spot = np.clip(n(16, 16) - .7, 0, 2) * .045; e = np.minimum(np.minimum(u, 1 - u) * w, np.minimum(v, 1 - v) * h) + .012 * n(12, 12); edge = np.exp(-np.clip(e, 0, 1) / .035)
        c = base * (1 + fib - spot)[..., None]; return mix(c, rgb(.42, .30, .17), edge * burn * 3)
    BLK = rgb(.075, .062, .058); RED = rgb(.55, .10, .075)
    def tag(u, v, n):
        H, W = u.shape; c = aged(u, v, n, w=1, h=2, burn=.17); f = lambda s, **k: ink(W, H, s, **k)
        fr = f([[(.075, .04, .022), (.07, .5, .03), (.08, .96, .02)], [(.925, .96, .024), (.93, .5, .028), (.92, .04, .02)], [(.07, .958, .024), (.5, .963, .03), (.93, .956, .022)], [(.07, .042, .022), (.5, .037, .03), (.93, .044, .024)]], dry=.6)
        c = mix(c, RED, fr * .92)
        # own sign: a closed eye of fire. spiral + three tongues + a falling stroke
        sp = [(.5 + (.045 + .021 * t) * math.cos(.9 + t * .62), .47 + (.045 + .021 * t) * .5 * math.sin(.9 + t * .62), .045 + .004 * t) for t in range(0, 12)]
        big = f([sp, [(.50, .64, .10), (.47, .70, .085), (.53, .77, .06), (.49, .84, .012)], [(.30, .60, .075), (.23, .665, .065), (.27, .73, .012)], [(.70, .60, .075), (.77, .665, .065), (.73, .73, .012)], [(.50, .335, .05), (.51, .25, .085), (.48, .17, .07), (.50, .105, .014)], [(.27, .30, .012), (.40, .275, .06), (.60, .282, .06), (.75, .30, .02)]], dry=.8, seed=5)
        r = np.random.default_rng(8); small = []
        for x in (.155, .845):
            for y in np.arange(.13, .90, .058):
                k = r.integers(0, 4); q = .038
                if k == 0: small += [[(x - q, y + .012, .018), (x + q, y + .010, .014)], [(x, y + .02, .018), (x - .012, y - .016, .010)]]
                elif k == 1: small += [[(x - q, y - .004, .012), (x, y + .014, .020), (x + q, y - .010, .010)]]
                elif k == 2: small += [[(x - .02, y + .018, .014), (x + .022, y, .018), (x - .02, y - .016, .010)]]
                else: small += [[(x - q, y + .014, .014), (x - q + .01, y - .014, .014), (x + q, y - .012, .012)], [(x + .004, y + .016, .014), (x + .012, y + .002, .010)]]
        c = mix(c, BLK, np.maximum(big, f(small, dry=.3)) * .94); fold = np.exp(-((v - .5) / .006) ** 2); return c * (1 - .10 * fold)[..., None], 0, .9, .25 * n(2, 2) + 2 * n(30, 30) - 3 * fold
    A.put(P['tag'], tag, .5)
    def chakra(u, v, n): return aged(u, v, n, base=rgb(.86, .815, .70), burn=.17) * (1 - .05 * np.exp(-((u - .5) / .008) ** 2))[..., None], 0, .9, .3 * n(2, 2) + 4 * n(30, 30)
    A.put(P['chakra'], chakra, .6)
    A.put(P['paper'], lambda u, v, n: (aged(u, v, n, burn=0), 0, .9, .3 * n(2, 2)), .5)
    A.put(P['edge'], lambda u, v, n: ((.80 + .16 * np.sin(v * 2 * pi * 11) + .06 * n(30, 1))[..., None] * rgb(.70, .62, .48), 0, .92, 2 * np.sin(v * 2 * pi * 11)))
    def ball(base, dark, band):      # paper and cloth ball: u around, v bottom -> top, folds run to the knot
        def f(u, v, n):
            a = u * 2 * pi; t = step(v, .45, 1); fo = np.sin(a * 9 + 1.5 * np.sin(a * 2) + (1 - v) * 3.0) * .5 + .5; fo = fo ** .7; fine = np.sin(a * 31 + v * 7) * .5 + .5
            c = mix(base, dark, (1 - fo) * (.14 + .34 * t)) * (.95 + .018 * n(3, 3) + .05 * n(24, 24) + .05 * fine * t)[..., None]; c = mix(c, dark * .7, np.clip(n(14, 14) - 1.2, 0, 1) * .5)
            b = np.exp(-((v - .40 - .02 * np.sin(a * 2)) / .052) ** 8); st = (np.sin((a * 40 + v * 60)) * .5 + .5); c = mix(c, band * (.75 + .3 * st)[..., None], b); ed = np.exp(-((np.abs(v - .40 - .02 * np.sin(a * 2)) - .06) / .010) ** 2); c = c * (1 - .45 * ed)[..., None]
            return c, 0, .96, 4 * fo * (.3 + t) * (1 - b) + 6 * b + .2 * n(2, 2) + 3 * n(24, 24)
        return f
    A.put(P['smoke'], ball(rgb(.44, .43, .41), rgb(.20, .195, .195), rgb(.19, .185, .20)), .7); A.put(P['flash'], ball(rgb(.60, .48, .29), rgb(.33, .235, .13), rgb(.50, .11, .08)), .7)
    def wood(u, v, n):
        g = np.sin((v * 13 + .35 * n(70, 14)) * 2 * pi) * .5 + .5; c = .78 + .22 * g + .05 * n(50, 1.2) + .05 * n(20, 20); c = c - .25 * np.clip(n(40, 1) - 1.8, 0, 1); return c[..., None] * rgb(.40, .265, .16), 0, .72, 2.0 * g + .8 * n(50, 1)
    A.put(P['wood'], wood, .7)
    A.put(P['rope'], lambda u, v, n: ((.55 + .45 * (np.sin((u * 14 + v * 2) * 2 * pi) * .5 + .5) + .05 * n(4, 4))[..., None] * rgb(.62, .50, .33), 0, .9, 5 * np.sin((u * 14 + v * 2) * 2 * pi)), .6)
    A.put(P['fuse'], lambda u, v, n: (mix((.6 + .4 * (np.sin((u * 18 + v * 2) * 2 * pi) * .5 + .5))[..., None] * rgb(.42, .36, .27), rgb(.10, .08, .07), step(u, .80, .93)), 0, .9, 4 * np.sin((u * 18 + v * 2) * 2 * pi)), .6)
    def plate(sign, col):
        def f(u, v, n):
            H, W = u.shape; w, _, _, wz = wood(v, u, n); w = w * .82; d = np.maximum(np.abs(u - .5), np.abs(v - .5)); p = aged((u - .5) / .76 + .5, (v - .5) / .76 + .5, n, burn=.14); q = 1 - step(d + .003 * n(8, 8), .372, .380); sh = np.exp(-np.clip(d - .376, 0, 1) / .018) * (1 - q)
            c = mix(w * (1 - .55 * sh)[..., None], p, q); c = mix(c, col, ink(W, H, sign[0], dry=.6) * .92 * q); c = mix(c, BLK, ink(W, H, sign[1], dry=.7, seed=9) * .94 * q); return c, 0, mix(.68, .9, q), wz * (1 - q) + 6 * q + .25 * n(2, 2)
        return f
    ci = lambda r, w, a0=0, a1=360, x=.5, y=.5, k=14: [(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / k)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / k)), w * (.75 + .35 * math.sin(i * 1.3 + r * 9))) for i in range(k + 1)]
    ray = lambda a, r0, r1, w0, w1: [(.5 + r0 * math.cos(math.radians(a)), .5 + r0 * math.sin(math.radians(a)), w0), (.5 + (r0 + r1) / 2 * math.cos(math.radians(a + 2)), .5 + (r0 + r1) / 2 * math.sin(math.radians(a + 2)), (w0 + w1) / 2 * 1.2), (.5 + r1 * math.cos(math.radians(a)), .5 + r1 * math.sin(math.radians(a)), w1)]
    mk = ([ci(.30, .022, 100, 455)], [ci(.10, .040, 20, 330), [(.5, .64, .05), (.47, .70, .045), (.53, .745, .012)], [(.39, .43, .05), (.32, .37, .05), (.34, .28, .012)], [(.61, .43, .05), (.68, .37, .05), (.66, .28, .012)], ci(.23, .020, 200, 340), ci(.23, .020, 30, 75), ci(.23, .020, 105, 150)])      # long arms round a stone
    tr = ([ci(.315, .020, 80, 438), ci(.165, .018, 10, 365)], [ci(.085, .036, 60, 380)] + [s for i in range(8) for s in ([ray(i * 45 + 22.5, .19, .285, .034, .016)] + ([[(.5 + .30 * math.cos(math.radians(i * 45)), .5 + .30 * math.sin(math.radians(i * 45)), .030), (.5 + .27 * math.cos(math.radians(i * 45 + 5)), .5 + .27 * math.sin(math.radians(i * 45 + 5)), .03)]]))])
    ar = ([[(.28, .74, .02), (.5, .77, .026), (.72, .74, .02), (.745, .5, .024), (.70, .28, .02), (.5, .235, .026), (.30, .28, .02), (.255, .5, .024), (.28, .74, .02)]], [[(.33, .64, .02), (.5, .67, .055), (.67, .64, .03)], [(.36, .52, .03), (.5, .54, .060), (.64, .52, .02)], [(.5, .70, .05), (.49, .5, .055), (.5, .31, .02)], [(.36, .40, .045), (.40, .33, .03), (.46, .30, .012)], [(.64, .40, .045), (.60, .33, .03), (.54, .30, .012)]])
    A.put(P['monkey'], plate(mk, rgb(.50, .11, .08)), .5); A.put(P['trigram'], plate(tr, rgb(.12, .17, .30)), .5); A.put(P['armor'], plate(ar, rgb(.45, .28, .08)), .5)
    # chakra paper burns, soaks and crumbles through the part colour in its script: half see-through sheet on top of that colour
    from PIL import Image; x, y, w, h = P['chakra']; c = A.C[y:y+h, x:x+w]; al = np.full((h, w, 1), .50); Image.fromarray((np.clip(np.concatenate([c, al], -1), 0, 1) * 255).astype('uint8'), 'RGBA').save(D + '/items_chakra_color.png')
    A.save(); print('tex ok'); sys.exit()

R = {k: reg(v) for k, v in P.items()}
def kunai(b=None, tag=False):
    """tip toward -z, ring at +z; hand sits at z .55. Fits 0.10 x 0.35 x 2.00"""
    b = b or B(); z0 = .115; L = 1.115; T = .046
    W = lambda t: .175 * (step1(t, 0, .13) * .42 + .58 if t < .13 else 1) * (1 if t < .13 else (1 - ((t - .13) / .87) ** 1.55)); N = 16; rows = []
    for i in range(N + 1):
        t = (i / N) ** 1.0; w = max(.002, W(t)); th = max(.002, T * (1 - .55 * t) * min(1, w / .05)); rows.append((t, z0 - L * t, w, th))
    f = .67      # where the ground edge starts
    for sy in (1, -1):
        for sx in (1, -1):
            for a, c in zip(rows, rows[1:]):
                for (y0, x0, v0), (y1, x1, v1) in (((0, 1, .01), (f, .50, .67)), ((f, .50, .67), (1, 0, .99))):
                    q = [(sx * r[3] * xx, sy * r[2] * yy, r[1]) for r, yy, xx in ((a, y0, x0), (c, y0, x0), (c, y1, x1), (a, y1, x1))]; b.face(q, [at(R['blade'], r[0], vv) for r, vv in ((a, v0), (c, v0), (c, v1), (a, v1))])
    t, z, w, th = rows[0]; b.face([(0, w, z), (th * .5, w * f, z), (th, 0, z), (th * .5, -w * f, z), (0, -w, z), (-th * .5, -w * f, z), (-th, 0, z), (-th * .5, w * f, z)], [at(R['iron'], .5 + .4 * math.cos(i), .5 + .4 * math.sin(i)) for i in range(8)])
    z_ = lambda pr, r, n=12, wr=1.0, **k: loft(b, [[(x, y, z) for x, y in ring(rx, ry, n, 2.3)] for z, rx, ry in pr], r, wrap=wr, **k)
    z_([(.085, .034, .062), (.095, .046, .086), (.150, .047, .080), (.165, .040, .064)], R['iron'], cap0=R['iron'])
    z_([(.160, .040, .063), (.168, .0465, .071), (.222, .0465, .070), (.230, .040, .062)], R['cord'])
    g = [(.226 + .448 * i / 7, .0420 + .003 * math.sin(math.pi * i / 7), .063 + .006 * math.sin(math.pi * i / 7)) for i in range(8)]; z_(g, R['wrap'])
    z_([(.670, .040, .062), (.676, .0465, .070), (.706, .0465, .069), (.714, .036, .056)], R['cord'], cap1=R['iron'])
    zc = .851; rr = .1215; tube(b, [(0, rr * math.sin(a), zc + rr * math.cos(a)) for a in [2 * math.pi * i / 22 for i in range(22)]], .0275, R['iron'], n=8, closed=True, up=(1, 0, 0)); tube(b, [(0, 0, .70), (0, 0, .745)], [.034, .030], R['iron'], n=8, cap1=R['iron'])
    return b
def step1(a, lo, hi): t = max(0, min(1, (a - lo) / (hi - lo))); return t * t * (3 - 2 * t)
HALF = [(0, .30), (.20, .205), (.30, .155), (.46, .20), (.60, .185), (1.0, .012)]
def shuriken():
    """four blades, flat in x/z, 0.70 x 0.05 x 0.70"""
    b = B(); r = .35; h = .025; hole = .070; interp = lambda a: next(y0 + (y1 - y0) * (a - x0) / (x1 - x0) for (x0, y0), (x1, y1) in zip(HALF, HALF[1:]) if x0 <= a <= x1 + 1e-9)
    uv = lambda x, z: at(R['star'], .5 + x / .7, .5 - z / .7); al = [.215, .30, .38, .46, .60, .80, 1.0]; th = [h, h * .96, h * .9, h * .84, h * .72, h * .45, h * .06]
    for k in range(4):
        c, s = math.cos(k * math.pi / 2), math.sin(k * math.pi / 2); X = lambda a, o: (r * (a * c - o * s), r * (a * s + o * c))
        for up in (1, -1):
            for side in (1, -1):
                for i in range(len(al) - 1):
                    a0, a1 = al[i], al[i+1]; w0, w1 = interp(a0), interp(a1); g0, g1 = (.58 if a0 > .32 else .92), (.58 if a1 > .32 else .92)
                    for (f0, f1, q0, q1) in ((0, None, 1, 1), (None, 1, 1, 0)):
                        e = [(a0, w0 * (f0 if f0 is not None else g0), th[i] * (1 if f0 == 0 else .8)), (a1, w1 * (f0 if f0 is not None else g1), th[i+1] * (1 if f0 == 0 else .8)), (a1, w1 * (f1 if f1 else g1), th[i+1] * (0 if f1 else .8)), (a0, w0 * (f1 if f1 else g0), th[i] * (0 if f1 else .8))]
                        p = [X(a, side * o) for a, o, _ in e]; b.face([(x, up * t, z) for (x, z), (_, _, t) in zip(p, e)], [uv(x, z) for x, z in p])
        # middle: fan between the hole and the four necks
        for up in (1, -1):
            n = 6; w = interp(al[0]); out = [X(al[0], w * (-1 + 2 * j / 2)) for j in range(3)]; q = X(.262, .262 * .80); nxt = (r * (al[0] * -s - (-w) * c), r * (al[0] * c + (-w) * -s)); out += [q, nxt]
            ang = [math.atan2(z, x) for x, z in out]; ang = [a + 2 * math.pi if a < ang[0] - 1e-6 else a for a in ang]; inn = [(hole * math.cos(a), hole * math.sin(a)) for a in ang]
            for j in range(4):
                ths = [th[0] * .8 if j_ in (0, 2, 4) else (th[0] if j_ == 1 else 0) for j_ in range(5)]; hs = h
                b.face([(inn[j][0], up * hs, inn[j][1]), (inn[j+1][0], up * hs, inn[j+1][1]), (out[j+1][0], up * ths[j+1], out[j+1][1]), (out[j][0], up * ths[j], out[j][1])], [uv(*inn[j]), uv(*inn[j+1]), uv(*out[j+1]), uv(*out[j])])
                if up == 1: b.face([(inn[j][0], hs, inn[j][1]), (inn[j+1][0], hs, inn[j+1][1]), (inn[j+1][0], -hs, inn[j+1][1]), (inn[j][0], -hs, inn[j][1])], [at(R['iron'], j / 4, .1), at(R['iron'], (j+1) / 4, .1), at(R['iron'], (j+1) / 4, .3), at(R['iron'], j / 4, .3)])
    return b
def senbon():
    """0.09 x 0.05 x 1.69, point toward -z, thread binding in the middle"""
    b = B(); f = lambda pr, r, n=8, **k: loft(b, [[(x, y, z) for x, y in ring(rx, ry, n)] for z, rx, ry in pr], r, **k)
    f([(.845, .002, .002), (.62, .021, .013), (.12, .030, .018), (.10, .030, .018)], R['steel']); f([(.105, .030, .018), (.10, .042, .023), (.03, .045, .025), (-.03, .045, .025), (-.10, .042, .023), (-.105, .030, .018)], R['cord'], n=10); f([(-.10, .030, .018), (-.12, .030, .018), (-.55, .021, .013), (-.845, .001, .001)], R['steel']); return b
def sheet(w, h, t, r, bend, nx=6, ny=8, rb=None, axis='z', flip=False):
    """thin bent paper with real thickness"""
    b = B(); e = R['edge']
    for s in (1, -1):
        q = r if s == 1 else (rb or r)
        for i in range(nx):
            for j in range(ny):
                c = [(i, j), (i+1, j), (i+1, j+1), (i, j+1)][::s]; b.face([(w * (a / nx - .5), h * (d / ny - .5), bend(a / nx, d / ny) + s * t / 2) for a, d in c], [at(q, (a / nx) if s == 1 else 1 - a / nx, d / ny) for a, d in c])
    P_ = [(i / nx, 0) for i in range(nx)] + [(1, j / ny) for j in range(ny)] + [(1 - i / nx, 1) for i in range(nx)] + [(0, 1 - j / ny) for j in range(ny)]
    for k in range(len(P_)):
        a, c = P_[k], P_[(k+1) % len(P_)]; f = lambda p, s: (w * (p[0] - .5), h * (p[1] - .5), bend(*p) + s * t / 2); b.face([f(a, 1), f(a, -1), f(c, -1), f(c, 1)], [at(e, k / len(P_), .5), at(e, k / len(P_), .45), at(e, (k+1) / len(P_), .45), at(e, (k+1) / len(P_), .5)])
    return b
def tagpaper(): return sheet(.64, 1.23, .012, R['tag'], lambda u, v: .019 * math.cos((u - .5) * 3.0) * (1 - 2 * v) + .010 * math.sin(v * 5))
def kunaitag():
    """tag for the tagged kunai: lies flat in x/z (0.43 x 0.09 x 0.83), hangs from the ring on a cord"""
    b = B(); s = sheet(.43, .70, .012, R['tag'], lambda u, v: .030 * math.sin((1 - v) * 3.4) + .010 * math.cos(u * 6), nx=4); b.add(s, lambda x, y, z: (x, z, -y + .065))
    tube(b, [(0, .000, -.27), (.012, .018, -.31), (-.008, .012, -.36), (0, .0, -.415)], .011, R['rope'], n=6, cap1=R['rope']); tube(b, [(-.03, .028, -.262), (.0, .036, -.258), (.03, .028, -.262)], .013, R['rope'], n=6, cap0=R['rope'], cap1=R['rope']); return b
def tagcord():
    """loop through the kunai ring down to the tag, long side z, tag end at +z"""
    b = B()
    for s in (1, -1): tube(b, [(0, .0, -.135), (.022 * s, .020, -.125), (.034 * s, .016, -.085), (.020 * s, .004, -.04), (.006 * s, 0, .0)], .012, R['rope'], n=6, wrap=.5)
    tube(b, [(0, 0, -.02), (0, 0, .03)], [.026, .024], R['rope'], n=7, cap0=R['rope'], cap1=R['rope'], wrap=.5); tube(b, [(0, 0, .02), (.008, .006, .07), (0, .0, .135)], .013, R['rope'], n=6, wrap=.5); return b
def bomb(r, fuse):
    """tied ball, 0.82 across"""
    b = B(); n = 20; prof = [(0, -.32), (.14, -.315), (.25, -.27), (.335, -.17), (.375, -.03), (.36, .09), (.30, .185), (.20, .235), (.10, .262)]; rings = []
    for q, y in prof:
        k = max(0, (y + .05) / .31); rings.append([((q * (1 + .055 * k * math.cos(a * 9))) * math.cos(a), y, (q * (1 + .055 * k * math.cos(a * 9))) * math.sin(a)) for a in [2 * math.pi * i / (n * 2) for i in range(n * 2)]])
    loft(b, rings, r, us=None); b2 = B()
    # region: u around, v height -> remap
    b.uv = [];
    for i in range(len(rings) - 1):
        for j in range(2 * n): h = lambda y: (y + .33) / .62; b.uv.append([at(r, (j + a) / (2 * n), h(prof[i + c][1])) for c, a in ((0, 0), (1, 0), (1, 1), (0, 1))])
    tube(b, [(.115 * math.cos(a), .262 + .008 * math.sin(3 * a), .115 * math.sin(a)) for a in [2 * math.pi * i / 14 for i in range(14)]], .034, R['cord'], n=6, closed=True)
    m = 14; top = [[(q * (1 + w * math.cos(a * 7)) * math.cos(a), y + w * .10 * math.sin(a * 5 + 1), q * (1 + w * math.cos(a * 7)) * math.sin(a)) for a in [2 * math.pi * i / (m * 2) for i in range(m * 2)]] for q, y, w in ((.085, .262, 0), (.105, .31, .10), (.17, .375, .20), (.155, .385, .20), (.05, .315, .05))]
    loft(b, top, (r[0], at(r, 0, .84)[1], r[2], at(r, 0, .99)[1])); b.uv[-m * 2 * 4:] = [[at(r, (j + a) / (2 * m), (.84, .92, .99, .97, .86)[i + c]) for c, a in ((0, 0), (1, 0), (1, 1), (0, 1))] for i in range(4) for j in range(2 * m)]
    if fuse: tube(b, [(.0, .30, .0), (.02, .40, .01), (.07, .47, .03), (.14, .50, .02)], .021, R['fuse'], n=7, cap1=R['fuse'])
    return b
def chakra(): return sheet(1.16, 1.33, .02, R['chakra'], lambda u, v: .045 * math.sin(v * 2.6 + .4) * (1 - .4 * math.cos(u * 3.1)) + .02 * math.cos(u * 6), nx=8)
def half(side):
    b = B(); tear = [(-.02, .5), (.03, .36), (-.025, .22), (.02, .08), (-.03, -.08), (.025, -.24), (-.015, -.38), (.02, -.5)]; X = lambda x: (x + .5); w, h = 1.16, 1.33
    out = [(x * w, y * h) for x, y in tear] + [(-.5 * w, -.5 * h), (-.5 * w, .5 * h)]; out = out if side < 0 else [(-0 + x * w, y * h) for x, y in tear][::-1] + [(.5 * w, .5 * h), (.5 * w, -.5 * h)][:2]
    if side > 0: out = [(x * w, y * h) for x, y in tear[::-1]] + [(.5 * w, .5 * h), (.5 * w, -.5 * h)]
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(out, out[1:] + out[:1])); out = out if a > 0 else out[::-1]
    return slab(b, out, .02, R['chakra'], 0, side=R['edge'], uvbox=(-w / 2, -h / 2, w / 2, h / 2), bend=lambda x, y: .03 * math.sin((y / h + .5) * 2.6 + .4))
def plate(k):
    """sealing plate: wooden board with a paper seal and an iron nail in each corner, 1.30 x 1.33 x 0.16"""
    b = B(); c = .07; w, h = .65, .665; o = [(-w + c, -h), (w - c, -h), (w, -h + c), (w, h - c), (w - c, h), (-w + c, h), (-w, h - c), (-w, -h + c)]; slab(b, o, .13, R[k], .022, side=R['wood'], rb=R['wood'], uvbox=(-w, -h, w, h))
    for x in (-.565, .565):
        for y in (-.58, .58): lathe(b, [(.030, .06), (.030, .070), (.018, .079)], R['iron'], n=7, axis='z', cap1=R['iron']); q = b.v[-0:]; k0 = 7 * 4 * 2 + 7 * 3; b.v[-k0:] = [(p[0] + x, p[1] + y, p[2]) for p in b.v[-k0:]]
    for y in (-.36, .36): slab(b, [(-.60, y - .06), (.60, y - .06), (.60, y + .06), (-.60, y + .06)], .02, R['wood'], 0); b.v[-(8 + 16):] = [(p[0], p[1], p[2] - .072) for p in b.v[-(8 + 16):]]
    b.v = [(-x, y, -z) for x, y, z in b.v]; return b      # sign on the front (-z), like the old plate
def own(f):      # own small sheet: uv 0..1
    def g():
        k = dict(R); R['chakra'] = (.01, .01, .99, .99); R['edge'] = (.02, .02, .98, .06); b = f(); R.update(k); return b
    return g
def kunaiv():      # village kunai: tip at +z, flat in x
    b = kunai(); b.v = [(y, x, -z) for x, y, z in b.v]; return b
ITEMS = {'KunaiVillage': (kunaiv, (.36, .12, 1.96)), 'Kunai': (kunai, (.10, .35, 2.0)), 'Shuriken': (shuriken, (.70, .05, .70)), 'Senbon': (senbon, (.09, .05, 1.69)), 'SealTag': (tagpaper, (.64, 1.23, .05)), 'KunaiTag': (kunaitag, (.43, .09, .83)),
         'TagCord': (tagcord, None), 'SmokeBomb': (lambda: bomb(R['smoke'], False), None), 'FlashBomb': (lambda: bomb(R['flash'], True), None), 'ChakraPaper': (own(chakra), None), 'ChakraPaperL': (own(lambda: half(-1)), None), 'ChakraPaperR': (own(lambda: half(1)), None),
         'PlateMonkey': (lambda: plate('monkey'), (1.30, 1.33, .16)), 'PlateTrigram': (lambda: plate('trigram'), (1.30, 1.33, .16)), 'PlateArmor': (lambda: plate('armor'), (1.30, 1.33, .16))}
a = sys.argv[sys.argv.index('--') + 1:]; start(); M = material('ninja'); one = [x[4:] for x in a if x.startswith('one:')]
O = [build(k, f(), M, s) for k, (f, s) in ITEMS.items() if not one or k in one[0].split(',')]
if 'export' in a: export(O, 'ninja')
elif 'exportpart' in a: export(O, 'part')
elif one: preview(O, 'chk_item.jpg', cols=2, res=(1500, 1000), turns=((0, 90, 40), (18, 60, 35), (90, 0, 40), (0, 0, 0)))
else: preview(O, 'chk_ninja.jpg', cols=5, res=(1700, 1020), turns=((20, 40, 25),))
