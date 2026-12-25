"""Scrolls, food, spoon and fish (sheet "goods"), tools of the trade, ores and belt bags (sheet "work"). 2026-12-22
python items_goods.py tex      gentle_blender items_goods.py prev:goods|prev:work|one:<names>|export:goods|export:work"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items_kit import *
KIND = ['respec', 'gates', 'eye', 'slug', 'rare', 'earth', 'heaven']
G = {**{'c_' + k: (0, i * 128, 256, 128) for i, k in enumerate(KIND)}, **{'l_' + k: (256, i * 128, 256, 128) for i, k in enumerate(KIND)},
     'wood': (512, 0, 256, 128), 'roll': (768, 0, 128, 128), 'cord': (896, 0, 128, 128), 'rice': (512, 128, 256, 256), 'nori': (768, 128, 128, 256), 'steel': (896, 128, 128, 256), 'soup': (512, 384, 256, 256), 'bowl': (768, 384, 256, 128), 'bowlin': (768, 512, 256, 64),
     'stick': (768, 576, 256, 32), 'noodle': (768, 608, 256, 32), 'cake': (512, 640, 128, 128), 'egg': (640, 640, 128, 128), 'meat': (768, 640, 128, 128), 'onion': (896, 640, 128, 128), 'fish': (512, 768, 256, 128), 'fin': (768, 768, 128, 128), 'cut': (896, 768, 128, 128), 'open': (0, 896, 512, 128), 'spoon': (512, 896, 256, 128), 'edge': (768, 896, 256, 128)}
K = {'haft': (0, 0, 512, 128), 'iron': (512, 0, 256, 256), 'edge': (768, 0, 256, 128), 'wrap': (768, 128, 256, 128), 'bamboo': (0, 128, 512, 128), 'coal': (0, 256, 256, 256), 'rawiron': (256, 256, 256, 256), 'rawsteel': (512, 256, 256, 256), 'sulfur': (768, 256, 256, 256),
     'crystal': (0, 512, 128, 128), 'ingot': (128, 512, 128, 128), 'ingots': (0, 640, 256, 128), 'floatr': (256, 512, 128, 128), 'cork': (384, 512, 128, 128), 'canvas': (512, 512, 256, 256), 'slate': (768, 512, 256, 256), 'leather': (0, 768, 256, 256), 'leatherd': (256, 768, 256, 256), 'brass': (512, 768, 128, 128), 'strap': (640, 768, 256, 64), 'roll': (640, 832, 256, 64), 'rolle': (896, 768, 128, 128), 'cuff': (512, 896, 256, 128), 'bar': (768, 896, 256, 128), 'thread': (256, 640, 256, 64), 'dark': (256, 704, 256, 64)}
if 'tex' in sys.argv:
    import numpy as np
    pi = np.pi; tau = 2 * pi; BLK = rgb(.075, .062, .058); col = lambda c, k: c[..., None] * k
    def aged(u, v, n, base=rgb(.80, .735, .60)): return base * (1 + .018 * n(26, 1) + .018 * n(1, 20) - np.clip(n(16, 16) - .7, 0, 2) * .045)[..., None]
    def wood(k, rep=13, dirt=.3):
        def f(u, v, n):
            g = np.sin((v * rep + .35 * n(70, 14)) * tau) * .5 + .5; c = .78 + .22 * g + .05 * n(50, 1.2) + .05 * n(20, 20) - .25 * np.clip(n(40, 1) - 1.8, 0, 1) - dirt * np.clip(n(30, 20) - .8, 0, 1) * .4; return col(c, k), 0, .72, 2.0 * g + .8 * n(50, 1)
        return f
    def cloth(k, k2=None, t=26):      # plain weave with wear
        def f(u, v, n):
            w = np.sin(u * tau * t) * np.sin(v * tau * t); c = .90 + .04 * w + .07 * n(26, 26) + .03 * n(4, 4); c = col(c, k); c = mix(c, (k2 if k2 is not None else k * 1.5), np.clip(n(9, 9) - 1.5, 0, 1) * .35); return c, 0, .9, .22 * w + 3 * n(26, 26)
        return f
    def hide(k, wear=.35):
        def f(u, v, n):
            g = n(2.2, 2.2); c = .92 + .09 * n(44, 44) + .022 * g; e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); rub = np.exp(-e / .035) * (.6 + .3 * n(10, 10)); cr = np.exp(-(n(26, 26) / .05) ** 2) * np.clip(n(50, 50), 0, 1); c = col(c - .14 * cr, k); st = np.exp(-((e - .06) / .006) ** 2) * (np.sin((u + v) * tau * 26) > 0); c = mix(c, k * 1.75, rub * wear); c = mix(c, rgb(.62, .54, .40), st * .75); return c, 0, .62 + .06 * g + .1 * rub, .8 * g - 3 * cr - 3 * np.exp(-((e - .06) / .012) ** 2)
        return f
    def iron(b=.235, w=.12):
        def f(u, v, n): c = b + .03 * n(22, 22) + .016 * n(3, 3); q = np.clip(n(14, 14) - 1.2, 0, 1); c = c + w * q; r = np.clip(n(18, 18) - 1.3, 0, 1) * .5; return mix(np.stack([c, c * .99, c * 1.02], -1), rgb(.29, .17, .10), r), .8 - .6 * r, .50 - .15 * q + .3 * r, 3 * n(16, 16) + .3 * n(3, 3)
        return f
    cordf = lambda k: (lambda u, v, n: (col((.42 + .58 * (np.sin((u * 10 + v * 2) * tau) * .5 + .5)) + .05 * n(5, 5), k), 0, .82, 5 * np.sin((u * 10 + v * 2) * tau)))
    def windf(k, rep=9):
        def f(u, v, n): a = (u * rep + v) % 1; h = np.sqrt(np.clip(1 - (2 * a - 1) ** 2, 0, 1)); return col((.38 + .60 * h) * (.95 + .07 * n(16, 16) + .04 * np.sin((u * 60 - v * 40) * tau)), k), 0, .86, 5 * h
        return f
    # ------------------------------------------------------------ goods
    A = Atlas('goods', seed=21)
    DYE = dict(respec=(.155, .205, .32), gates=(.155, .24, .165), eye=(.31, .08, .085), slug=(.19, .305, .315), rare=(.50, .355, .14), earth=(.20, .15, .125), heaven=(.74, .69, .58)); TRIM = dict(heaven=(.55, .36, .13), rare=(.33, .10, .07))
    def cover(k):
        d, tr = rgb(*DYE[k]), rgb(*TRIM.get(k, (.66, .50, .24)))
        def f(u, v, n):      # u along the roll, v around; small hemp-leaf weave, gold trim at the ends
            w = np.sin(u * tau * 40) * np.sin(v * tau * 26); p, q = u * 14, v * 9; a = np.minimum(np.abs(((p + q) % 1) - .5), np.abs(((p - q) % 1) - .5)); dia = np.exp(-(a / .055) ** 2); do = np.exp(-(np.hypot(((p + q) % 1) - .0 - np.round(((p + q) % 1)), ((p - q) % 1) - np.round(((p - q) % 1))) / .10) ** 2)
            c = col(.92 + .05 * w + .08 * n(26, 26), d); c = mix(c, d * 1.45 + .03, .45 * dia); c = mix(c, tr, .55 * do); e = np.minimum(u, 1 - u); t = 1 - step(e, .078, .082); c = mix(c, col(.88 + .10 * w + .10 * np.sin(v * tau * 34) * np.sin(e * tau * 25), tr), t); ln = np.exp(-((e - .088) / .005) ** 2); c = c * (1 - .5 * ln)[..., None]; c = mix(c, c * .55, np.clip(n(18, 18) - 1.2, 0, 1) * .5)
            return c, 0, .82 - .15 * t, .7 * w + 1.2 * dia + 2 * t
        return f
    ci = lambda r, w, a0=0, a1=360, x=.5, y=.5, k=14, s=.5: [(x + s * r * math.cos(math.radians(a0 + (a1 - a0) * i / k)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / k)), w * s * (.75 + .35 * math.sin(i * 1.3 + r * 9))) for i in range(k + 1)]
    L = lambda *p: [(.5 + (x - .5) * .5, y, w * .5) for x, y, w in p]
    SIGN = dict(respec=[ci(.27, .10, 70, 390), L((.70, .72, .02), (.80, .62, .09), (.66, .56, .02)), ci(.07, .10, 0, 300)],
        gates=[L((.20, .80, .05), (.50, .86, .11), (.82, .79, .03)), L((.32, .80, .10), (.30, .50, .09), (.33, .16, .02)), L((.68, .80, .10), (.70, .50, .09), (.66, .16, .02)), L((.26, .60, .04), (.50, .625, .07), (.76, .59, .03)), L((.5, .44, .09), (.5, .36, .02))],
        eye=[L((.10, .50, .02), (.30, .72, .09), (.55, .76, .10), (.90, .52, .02)), L((.12, .48, .02), (.45, .28, .07), (.88, .50, .02)), ci(.115, .11, 40, 380), L((.40, .92, .05), (.42, .82, .01)), L((.60, .92, .05), (.59, .83, .01))],
        slug=[L((.12, .26, .02), (.35, .20, .11), (.62, .26, .13), (.74, .46, .10), (.66, .64, .07), (.60, .70, .03)), L((.62, .68, .04), (.52, .86, .05)), L((.68, .66, .04), (.76, .85, .05)), L((.30, .40, .05), (.42, .46, .06), (.54, .42, .02))],
        rare=[L((.5, .90, .02), (.49, .62, .11), (.5, .12, .02)), L((.12, .54, .02), (.40, .51, .10), (.90, .53, .02)), L((.28, .76, .04), (.36, .66, .01)), L((.72, .76, .04), (.64, .66, .01)), L((.28, .28, .04), (.37, .39, .01)), L((.72, .28, .04), (.63, .39, .01))],
        earth=[L((.10, .24, .03), (.36, .72, .10), (.50, .46, .08), (.68, .82, .11), (.90, .24, .02)), L((.14, .15, .03), (.5, .12, .09), (.88, .16, .02))],
        heaven=[L((.14, .80, .04), (.5, .84, .09), (.86, .79, .02)), ci(.12, .09, 100, 440, y=.56), L((.16, .36, .02), (.32, .26, .09), (.5, .34, .06), (.68, .25, .09), (.86, .34, .02)), L((.28, .14, .02), (.5, .11, .07), (.72, .15, .02))])
    def label(k):
        def f(u, v, n):
            H, W = u.shape; c = aged(u, v, n); e = np.minimum(np.minimum(u, 1 - u) * 2, np.minimum(v, 1 - v)); c = mix(c, rgb(.45, .32, .18), np.exp(-np.clip(e + .01 * n(10, 10), 0, 1) / .03) * .6); fr = np.exp(-((e - .09) / .010) ** 2); c = mix(c, rgb(.50, .11, .08), fr * .7); return mix(c, BLK, ink(W, H, SIGN[k], dry=.6, seed=4) * .95), 0, .9, .25 * n(2, 2) + 2 * n(26, 26)
        return f
    for k in KIND: A.put(G['c_' + k], cover(k), .5); A.put(G['l_' + k], label(k), .5)
    A.put(G['wood'], wood(rgb(.36, .225, .135)), .6)
    def roll(u, v, n):
        x, y = u - .5, v - .5; r = np.hypot(x, y); s = (r * 26 + np.arctan2(y, x) / tau) % 1; c = .62 + .38 * step(np.abs(s - .5), .08, .25); return col(c + .04 * n(4, 4), rgb(.80, .71, .55)), 0, .92, 4 * step(np.abs(s - .5), .08, .3)
    A.put(G['roll'], roll, .6); A.put(G['cord'], cordf(rgb(.52, .12, .09)), .6)
    def rice(u, v, n, base=rgb(.93, .905, .85)):      # packed grains
        H, W = u.shape; from scipy.spatial import cKDTree; q = np.random.default_rng(6); P = q.random((2600, 2)); P = np.concatenate([P + d for d in ((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1))]); an = q.random(2600) * pi; an = np.tile(an, 5); d, i = cKDTree(P).query(np.stack([u, v], -1), k=2); w = d[..., 1] - d[..., 0]; g = step(w, 0, .007); t = .5 + .5 * np.cos(an[i[..., 0]])
        c = base * (.80 + .16 * g + .05 * t)[..., None]; return c * (1 + .03 * n(40, 40))[..., None], 0, .55, 3.2 * np.sqrt(np.clip(w / .016, 0, 1))
    A.put(G['rice'], rice, .55)
    A.put(G['nori'], lambda u, v, n: (col(.9 + .22 * n(3, 14) * .5 + .15 * n(5, 5) * .5 + .1 * np.sin(v * tau * 30), rgb(.085, .115, .075)), 0, .50 + .05 * n(5, 5), 1.6 * n(4, 12)), .6)
    A.put(G['steel'], lambda u, v, n: (col(.56 + .03 * n(1, 40) + .03 * n(12, 12), rgb(.985, 1, 1.03)), .8, .38, .5 * n(1, 30)), .4)
    def soup(u, v, n):
        x, y = u - .5, v - .5; r = np.hypot(x, y); c = col(.95 + .06 * n(30, 30), rgb(.60, .36, .14)); f1 = np.exp(-((n(26, 26) - .3) / .10) ** 2); c = mix(c, rgb(.80, .55, .24), f1 * .55)
        z = np.zeros_like(u); q = np.random.default_rng(3)      # noodle strands
        for k in range(26):
            a, o, b, w, p = q.random() * pi, (q.random() - .5) * .8, .05 + .07 * q.random(), 5 + 5 * q.random(), q.random() * 6; X, Y = x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a); d = np.abs(Y - o - b * np.sin(X * w + p)); t = 1 - step(d, .011, .015); h = np.sqrt(np.clip(1 - (d / .015) ** 2, 0, 1)); c = mix(c, col(.70 + .32 * h, rgb(.93, .78, .48)), t); c = mix(c, c * .55, (1 - step(d, .014, .024)) * (1 - t)); z = z * (1 - t) + t * (h + .1 * k)
        return c, 0, .28 + .15 * (z > 0), 3 * z
    A.put(G['soup'], soup, .5)
    def bowl(u, v, n):      # u around, v foot -> rim
        c = col(.96 + .05 * n(30, 30) + .02 * n(4, 4), rgb(.17, .20, .235)); b = np.exp(-((v - .86) / .035) ** 6); wv = np.exp(-((v - .60 - .045 * np.sin(u * tau * 7)) / .018) ** 4) + np.exp(-((v - .50 - .045 * np.sin(u * tau * 7 + 1.2)) / .014) ** 4); c = mix(c, rgb(.80, .74, .62), np.clip(b + wv * .9, 0, 1) * (.86 + .06 * n(6, 6))); drip = np.clip(n(9, 22) - 1.4, 0, 1); c = mix(c, rgb(.40, .27, .17), (1 - step(v, .10, .16)) * .9 + .25 * drip); return c, 0, .30 + .35 * (v < .13), .6 * n(20, 20)
    A.put(G['bowl'], bowl, .5); A.put(G['bowlin'], lambda u, v, n: (col(.95 + .05 * n(20, 8), rgb(.74, .68, .56)), 0, .32, 0))
    A.put(G['stick'], lambda u, v, n: (mix(col(.95 + .08 * n(30, 1), rgb(.40, .14, .085)), rgb(.13, .09, .08), step(u, .80, .82) * (1 - step(u, .86, .88)) + step(u, .92, .93)), 0, .42, .4 * n(30, 1)), .4); A.put(G['noodle'], lambda u, v, n: (col(.92 + .06 * n(20, 3), rgb(.93, .78, .48)), 0, .4, 0))
    def cake(u, v, n):
        x, y = u - .5, v - .5; r = np.hypot(x, y); a = np.arctan2(y, x); c = col(.98 + .02 * n(8, 8), rgb(.95, .92, .87)); p = np.zeros_like(u)
        for k in range(3): p = np.maximum(p, 1 - step(np.abs(r - .10 - .075 * (((a / tau + k / 3) % 1) * 1.0)), .016, .026) * 1.0)
        return mix(c, rgb(.82, .33, .36), p * (r > .07) * (r < .27)), 0, .5, 0
    A.put(G['cake'], cake)
    def egg(u, v, n): r = np.hypot(u - .5, v - .5); c = mix(rgb(.96, .94, .89), rgb(.93, .55, .13), 1 - step(r, .24, .255)); return c * (1 - .12 * np.exp(-((r - .25) / .02) ** 2) + .02 * n(8, 8))[..., None], 0, .35 + .2 * (r > .25), -30 * np.clip(r, 0, .25) ** 2
    A.put(G['egg'], egg)
    A.put(G['meat'], lambda u, v, n: (mix(col(.95 + .06 * n(10, 10), rgb(.60, .33, .22)), rgb(.86, .68, .54), np.clip(np.exp(-((np.abs(np.hypot(u - .5, (v - .5) * 1.1) - .24 + .02 * n(14, 14))) / .035) ** 2) + step(np.hypot(u - .5, v - .5), .42, .45), 0, 1) * .85), 0, .45, 1.5 * n(6, 6)), .5)
    A.put(G['onion'], lambda u, v, n: (mix(rgb(.72, .83, .50), rgb(.20, .42, .14), step(np.hypot(u - .5, v - .5), .18, .40)) * (1 + .04 * n(6, 6))[..., None], 0, .5, 0))
    def fish(u, v, n):      # u nose -> tail, v belly -> back
        c = mix(rgb(.72, .72, .67), rgb(.20, .27, .27), step(v + .03 * n(16, 6), .42, .80)); q = u * 34; row = np.floor(v * 15); s = ((q + (row % 2) * .5) % 1) - .5; t = (v * 15) % 1; sc = np.exp(-((np.hypot(s * 1.1, t - .1) - .62) / .10) ** 2) * step(u, .24, .28); c = c * (1 - .26 * sc)[..., None]; c = c * (1 + .06 * n(14, 14))[..., None]; c = mix(c, rgb(.55, .30, .16), np.exp(-((v - .53) / .035) ** 2) * step(u, .22, .3) * .5)
        g = np.exp(-((np.hypot((u - .13) * 1.5, (v - .48) * .55) - .16) / .010) ** 2) * (u > .14); c = c * (1 - .6 * g)[..., None]; e = np.hypot((u - .085) * 2, v - .60); c = mix(c, rgb(.86, .76, .42), 1 - step(e, .055, .062)); c = mix(c, BLK, 1 - step(e, .030, .036)); sp = np.clip(n(3, 3) - 1.9, 0, 1) * (v > .55); return mix(c, BLK, sp), .25, .30 + .06 * n(6, 6), 3 * sc - 4 * g
    A.put(G['fish'], fish, .5); A.put(G['fin'], lambda u, v, n: (col(.62 + .38 * (np.sin((v * 9) * tau) * .5 + .5) + .05 * n(8, 8), rgb(.42, .36, .29)), 0, .5, 3 * np.sin(v * 9 * tau)), .6); A.put(G['cut'], lambda u, v, n: (col(.9 + .1 * n(6, 6), rgb(.5, .15, .12)), 0, .5, 0))
    def opened(u, v, n):      # unrolled paper: u = down the sheet, v = across
        H, W = u.shape; c = aged(u, v, n); e = np.minimum(v, 1 - v); c = mix(c, rgb(.17, .24, .22), (1 - step(e, .07, .075)) * .95); c = mix(c, rgb(.60, .44, .20), np.exp(-((e - .083) / .006) ** 2)); q = np.random.default_rng(4); s = []
        big = [ci(.24, .05, 20, 350, x=.30, s=.25), ci(.10, .06, 80, 400, x=.30, s=.25), [(.30 + .25 * .0, .84, .018), (.30, .70, .006)], [(.30, .30, .006), (.30, .16, .018)], [(.215, .5, .018), (.255, .5, .006)], [(.345, .5, .006), (.385, .5, .018)]]
        for x in np.arange(.46, .95, .055):
            for y in np.arange(.80, .18, -.115): k = q.integers(0, 3); a = .013; s += [[(x - a, y + .02, .007), (x + a, y + .015, .005)], [(x, y + .035, .007), (x + .004, y - .03, .004)]] if k == 0 else [[(x - a, y - .02, .005), (x, y + .03, .008), (x + a, y - .025, .004)]] if k == 1 else [[(x + a, y + .03, .006), (x - a, y, .007), (x + a, y - .028, .004)]]
        return mix(c, BLK, np.maximum(ink(W, H, big, seed=7), ink(W, H, s, dry=.3)) * .93), 0, .9, .25 * n(2, 2) + 3 * n(30, 30)
    A.put(G['open'], opened, .5); A.put(G['spoon'], wood(rgb(.47, .31, .18), 4, .8), .35); A.put(G['edge'], lambda u, v, n: (col(.80 + .16 * np.sin(v * tau * 11) + .06 * n(30, 1), rgb(.70, .62, .48)), 0, .92, 2 * np.sin(v * tau * 11)))
    A.save()
    # ------------------------------------------------------------ work
    A = Atlas('work', seed=33)
    A.put(K['haft'], wood(rgb(.47, .315, .19), 8, .7), .7); A.put(K['iron'], iron(.25, .16), .7)
    A.put(K['edge'], lambda u, v, n: (col(mix(.27 + .03 * n(12, 12), .60 + .03 * n(2, 20), step(u + .05 * n(14, 10), .35, .7)), rgb(.985, 1, 1.03)), .85, .42, 2 * n(10, 10) * (1 - step(u, .3, .7))), .5)
    A.put(K['wrap'], windf(rgb(.42, .35, .27), 8), .8); A.put(K['thread'], windf(rgb(.40, .09, .075), 26), .5); A.put(K['dark'], windf(rgb(.13, .12, .13), 20), .6)
    def bamboo(u, v, n):      # one joint in the middle of the strip
        c = .92 + .06 * n(60, 1.5) + .06 * n(40, 16); c = col(c, rgb(.62, .44, .21)); k = np.exp(-((u - .5) / .010) ** 2); g = np.exp(-(np.clip(.5 - u, 0, 1) / .035)) * (u < .5); c = mix(c, rgb(.33, .20, .10), .75 * k + .35 * g); return mix(c, rgb(.36, .24, .12), np.clip(n(14, 6) - 1.5, 0, 1) * .5), 0, .42, 7 * k + .5 * n(50, 1.2)
    A.put(K['bamboo'], bamboo, .6)
    def rock(base, vein=None, vm=0., glint=0., m=0., ro=.85):
        def f(u, v, n):
            a = n(30, 24); c = .86 + .13 * a + .08 * n(7, 5) + .05 * n(2, 2); cr = np.exp(-(n(20, 14) / .05) ** 2) * np.clip(n(40, 40) + .3, 0, 1); c = col(c - .28 * cr, base); M = np.full_like(u, m); R = np.full_like(u, ro)
            if vein is not None: q = np.exp(-((n(26, 15) + .25 * n(5, 5)) / .17) ** 2) * step(n(36, 36), -.1, .5); c = mix(c, vein * (1 + .10 * n(3, 3))[..., None], q); M = M * (1 - q) + vm * q; R = R * (1 - q) + .38 * q
            else: q = 0
            if glint: g = np.clip(n(1.6, 1.6) - 2.0, 0, 1) * glint; c = c + g[..., None]; M = M + g
            return c, M, R, 6 * a * .5 + 1.5 * n(6, 5) - 5 * cr + 2 * q
        return f
    A.put(K['coal'], rock(rgb(.150, .150, .165), glint=.30, m=.05, ro=.50), .13); A.put(K['rawiron'], rock(rgb(.40, .285, .225), rgb(.60, .58, .57), .8), .7); A.put(K['rawsteel'], rock(rgb(.225, .24, .275), rgb(.62, .67, .75), .85, glint=.5), .7); A.put(K['sulfur'], rock(rgb(.36, .345, .30), rgb(.74, .62, .16), 0.), .7)
    A.put(K['crystal'], lambda u, v, n: (mix(rgb(.62, .46, .08), rgb(.95, .84, .30), step(v + .06 * n(10, 10), .1, .9)) * (.95 + .07 * n(3, 20))[..., None], 0, .30, 1.5 * n(2, 16)), .5)
    def ingot(b, k, ro):
        def f(u, v, n): e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); c = b + .022 * n(30, 30) + .015 * n(3, 3) - .22 * np.clip(n(4, 4) - 1.9, 0, 1) + .16 * np.exp(-e / .03); return col(c, k), .85, ro + .015 * n(20, 20), .6 * n(22, 22) - 3 * np.clip(n(4, 4) - 1.9, 0, 1)
        return f
    A.put(K['ingot'], ingot(.34, rgb(1.0, .955, .92), .52), .5)
    def steelbar(u, v, n):
        f = ingot(.43, rgb(.97, 1, 1.04), .40)(u, v, n); w = np.sin((v * 7 + .5 * n(60, 20)) * tau) * .012; return f[0] + w[..., None], f[1], f[2], f[3]
    A.put(K['ingots'], steelbar, .25)
    A.put(K['floatr'], lambda u, v, n: (mix(col(.94 + .08 * n(16, 16), rgb(.50, .10, .075)), rgb(.45, .33, .22), np.clip(n(8, 8) - 1.6, 0, 1)), 0, .34, .5 * n(16, 16))); A.put(K['cork'], lambda u, v, n: (col(.92 + .07 * n(8, 8) - .4 * np.clip(n(2, 2) - 1.6, 0, 1), rgb(.68, .53, .36)), 0, .8, -3 * np.clip(n(2, 2) - 1.6, 0, 1)))
    A.put(K['canvas'], cloth(rgb(.50, .43, .31), rgb(.66, .58, .44)), .6); A.put(K['slate'], cloth(rgb(.155, .17, .205), rgb(.27, .29, .33)), .6); A.put(K['leather'], hide(rgb(.27, .168, .108)), .6); A.put(K['leatherd'], hide(rgb(.150, .112, .093)), .6)
    A.put(K['brass'], lambda u, v, n: (col(.92 + .08 * n(10, 10), rgb(.52, .40, .20)), .85, .40, .5 * n(8, 8)))
    A.put(K['strap'], lambda u, v, n: (mix(col(.9 + .08 * n(20, 8), rgb(.23, .15, .10)), rgb(.60, .52, .38), (np.exp(-((np.abs(v - .5) - .36) / .03) ** 2) * (np.sin(u * tau * 30) > 0)) * .7), 0, .6, .6 * n(4, 4) - 3 * np.exp(-((np.abs(v - .5) - .36) / .05) ** 2)), .5)
    A.put(K['roll'], cloth(rgb(.33, .30, .25)), .6); A.put(K['rolle'], lambda u, v, n: (lambda r: (col(.55 + .45 * step(np.abs(((r * 14 + np.arctan2(v - .5, u - .5) / tau) % 1) - .5), .10, .3), rgb(.36, .33, .27)), 0, .9, 5 * step(np.abs(((r * 14 + np.arctan2(v - .5, u - .5) / tau) % 1) - .5), .1, .3)))(np.hypot(u - .5, v - .5)), .6)
    A.put(K['cuff'], cloth(rgb(.18, .17, .185), rgb(.30, .28, .28)), .6); A.put(K['bar'], iron(.30, .16), .6)
    A.save(); print('tex ok'); sys.exit()

g = {k: reg(v) for k, v in G.items()}; w = {k: reg(v) for k, v in K.items()}
def fix(b, o, fn): return b.add(o, fn)
# ---------------------------------------------------------------- goods
def scroll(k):
    """tied scroll, long side x, 1.90 x 0.60 x 0.60; the loose edge of the silk shows as a step"""
    b = B(); n = 22; X = [-.72, -.70, .70, .72]; rad = lambda t: .236 + .024 * t; rings = []
    for x, q in zip(X, (.975, 1, 1, .975)): rings.append([(x, q * rad(j / n) * math.cos(2 * math.pi * j / n + .6), q * rad(j / n) * math.sin(2 * math.pi * j / n + .6)) for j in range(n + 1)])
    loft(b, rings, g['c_' + k], us=[0, .012, .988, 1], closed=False); a = .6
    b.face([(X[1], rad(0) * math.cos(a), rad(0) * math.sin(a)), (X[2], rad(0) * math.cos(a), rad(0) * math.sin(a)), (X[2], rad(1) * math.cos(a), rad(1) * math.sin(a)), (X[1], rad(1) * math.cos(a), rad(1) * math.sin(a))], [at(g['edge'], *p) for p in ((0, .4), (1, .4), (1, .5), (0, .5))])
    for s in (1, -1):
        lathe(b, [(.238, .715 * s), (.232, .735 * s), (.13, .742 * s)], g['roll'], n=20, axis='x'); m = 20 * 2; b.uv[-m:] = [[at(g['roll'], .5 + r_ * math.cos(2 * math.pi * t / 20), .5 + r_ * math.sin(2 * math.pi * t / 20)) for r_, t in ((r0, j), (r1, j), (r1, j + 1), (r0, j + 1))] for r0, r1 in ((.49, .47), (.47, .27)) for j in range(20)]
        lathe(b, [(.115, .738 * s), (.128, .76 * s), (.128, .80 * s), (.085, .825 * s), (.080, .845 * s), (.125, .872 * s), (.140, .905 * s), (.118, .938 * s), (.06, .95 * s)], g['wood'], n=14, axis='x', cap1=g['wood'])
    for x in (-.40, .40): tube(b, [(x, .265 * math.cos(t), .265 * math.sin(t)) for t in [2 * math.pi * i / 20 for i in range(20)]], .020, g['cord'], n=6, closed=True, up=(1, 0, 0), wrap=.5)
    # knot and two ends on the right cord
    for s in (1, -1): tube(b, [(.40, .275, .02 * s), (.40 + .03 * s, .292, .07 * s), (.40 + .07 * s, .262, .15 * s), (.40 + .10 * s, .205, .215 * s)], [.020, .019, .017, .021], g['cord'], n=6, cap1=g['cord'], wrap=.5)
    lathe(b, [(.02, .258), (.036, .268), (.036, .288), (.02, .30)], g['cord'], n=8, axis='y', cap1=g['cord']); q = 8 * 3 * 4 + 8 * 3; b.v[-q:] = [(p[0] + .40, p[1], p[2]) for p in b.v[-q:]]
    for a0 in (1.15, 1.15 + math.pi):      # paper label front and back
        s = 7; R0 = .2665; da = 1.15 / s; f = lambda x, i, r=R0: (x, r * math.cos(a0 + i * da), r * math.sin(a0 + i * da))
        for i in range(s): b.face([f(-.27, i), f(.27, i), f(.27, i + 1), f(-.27, i + 1)], [at(g['l_' + k], *p) for p in ((0, 1 - i / s), (1, 1 - i / s), (1, 1 - (i + 1) / s), (0, 1 - (i + 1) / s))])
        for x in (-.27, .27): [b.face([f(x, i), f(x, i + 1), f(x, i + 1, .245), f(x, i, .245)], [at(g['edge'], *p) for p in ((0, .4), (.1, .4), (.1, .43), (0, .43))]) for i in range(s)]
        for i in (0, s): b.face([f(-.27, i), f(.27, i), f(.27, i, .245), f(-.27, i, .245)], [at(g['edge'], *p) for p in ((0, .4), (.4, .4), (.4, .43), (0, .43))])
    return b
def scrollopen():
    """opened weapon scroll: roll on top (along x), paper hanging down, 3.17 x 4.33 x 0.79"""
    b = B(); R0 = .29; n = 18; top = 2.165 - R0; loft(b, [[(x, top + R0 * math.sin(t), -.05 + R0 * math.cos(t)) for t in [2 * math.pi * j / n for j in range(n)]] for x in (-1.22, 1.22)], g['c_gates'], cap0=g['roll'], cap1=g['roll'])
    for s in (1, -1): lathe(b, [(.12, 1.20 * s), (.13, 1.30 * s), (.10, 1.34 * s), (.10, 1.38 * s), (.17, 1.43 * s), (.18, 1.49 * s), (.14, 1.56 * s), (.07, 1.585 * s)], g['wood'], n=14, axis='x', cap1=g['wood']); q = 14 * 7 * 4 + 14 * 3; b.v[-q:] = [(p[0], p[1] + top, p[2] - .05) for p in b.v[-q:]]
    m = 14; y0 = top; y1 = -2.05; Z = lambda t: -.05 + R0 + .05 * math.sin(t * 5.5) * t + .10 * t * t - .02; f = lambda x, i, d: (x, y0 + (y1 - y0) * i / m, Z(i / m) + d)
    for d in (.012, -.012):
        for i in range(m): b.face([f(-1.16, i, d), f(1.16, i, d), f(1.16, i + 1, d), f(-1.16, i + 1, d)][::1 if d < 0 else -1], [at(g['open'], *p) for p in ((i / m, 1), (i / m, 0), ((i + 1) / m, 0), ((i + 1) / m, 1))][::1 if d < 0 else -1])
    for x in (-1.16, 1.16): [b.face([f(x, i, .012), f(x, i, -.012), f(x, i + 1, -.012), f(x, i + 1, .012)], [at(g['edge'], *p) for p in ((i / m, .4), (i / m, .43), ((i + 1) / m, .43), ((i + 1) / m, .4))]) for i in range(m)]
    lathe(b, [(.05, -1.24), (.085, -1.22), (.085, 1.22), (.05, 1.24)], g['wood'], n=10, axis='x', cap0=g['wood'], cap1=g['wood']); q = 10 * 3 * 4 + 20 * 3; b.v[-q:] = [(p[0], p[1] - 2.08, p[2] + Z(1)) for p in b.v[-q:]]
    return b
def onigiri():
    """rice triangle, 0.72 wide and high (x, y), 0.29 thick (z); seaweed strip on the foot"""
    b = B(); N = 30; r = .115; C = [(-.245, -.225), (.245, -.225), (0, .235)]; out = []
    for k, (cx, cy) in enumerate(C):
        a0 = (210, 330, 90)[k]
        for i in range(10): a = math.radians(a0 - 60 + 120 * i / 9); out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    c = (0, -.05); s = lambda q, z: [(c[0] + (x - c[0]) * q + (random.random() - .5) * .006, c[1] + (y - c[1]) * q + (random.random() - .5) * .006, z) for x, y in out]; random.seed(2); prof = [(.30, .140), (.62, .143), (.84, .128), (.95, .092), (1, .040), (1, -.040), (.95, -.092), (.84, -.128), (.62, -.143), (.30, -.140)]
    R = [s(q, z) for q, z in prof]; uv = lambda p: at(g['rice'], .5 + p[0] * 1.1 + p[2] * .3, .5 + p[1] * 1.1 + p[2] * .3)
    for i in range(len(R) - 1):
        for j in range(N):
            q = [R[i][j], R[i+1][j], R[i+1][(j+1) % N], R[i][(j+1) % N]]; side = abs(R[i][j][2] + R[i+1][j][2]) < .215; tri = lambda t: 1 - abs(((t / .9) % 2) - 1); arc = lambda m: sum(math.dist(out[a], out[a + 1]) for a in range(m)) if m < N else sum(math.dist(out[a], out[(a + 1) % N]) for a in range(N))
            b.face(q, [at(g['rice'], .04 + .92 * tri(arc(j + e) * 1.1), .5 + p[2] * 1.3) for p, e in zip(q, (0, 0, 1, 1))] if side else [uv(p) for p in q])
    for k, f in ((0, 1), (-1, -1)): b.face(R[k][::f], [uv(p) for p in R[k][::f]])
    path = [(.150, .03), (.152, -.02), (.152, -.17), (.142, -.275), (.108, -.336), (.050, -.352), (-.050, -.352), (-.108, -.336), (-.142, -.275), (-.152, -.17), (-.152, -.02), (-.150, .03)]; W = .155; f = lambda i, x, d=0: (x, path[i][1] * (1 + d * 2.2), path[i][0] * (1 + d * 5)); m = len(path) - 1
    for i in range(1, m - 1):
        for x0, x1 in ((-W, 0), (0, W)): b.face([f(i, x0, .004), f(i + 1, x0, .004), f(i + 1, x1, .004), f(i, x1, .004)], [at(g['nori'], (x + W) / (2 * W), 1 - i_ / m) for x, i_ in ((x0, i), (x0, i + 1), (x1, i + 1), (x1, i))])
        for x in (-W, W): b.face([f(i, x, .004), f(i + 1, x, .004), f(i + 1, x * .97, -.03), f(i, x * .97, -.03)], [at(g['nori'], .1, .1), at(g['nori'], .2, .1), at(g['nori'], .2, .15), at(g['nori'], .1, .15)])
    for i in (1, m - 1): b.face([f(i, -W, .004), f(i, W, .004), f(i, W, -.03), f(i, -W, -.03)], [at(g['nori'], .1, .1), at(g['nori'], .9, .1), at(g['nori'], .9, .15), at(g['nori'], .1, .15)])
    return b
def disc(b, x, y, z, r, h, top, side, n=12, tilt=(0, 0), sx=1.0):
    o = B(); lathe(o, [(r * .96, -h / 2), (r, -h / 2 + .01), (r, h / 2 - .008), (r * .94, h / 2)], side, n=n, cap0=top, cap1=top, sq=(sx, 1)); ca, sa, cb, sb = math.cos(tilt[0]), math.sin(tilt[0]), math.cos(tilt[1]), math.sin(tilt[1])
    def T(p, q, s): q, s = q * ca - s * sa, q * sa + s * ca; p, q = p * cb - q * sb, p * sb + q * cb; return (p + x, q + y, s + z)
    return b.add(o, T)
def ramen():
    """bowl upright (+y): stoneware, broth with noodles, egg halves, fish cake, pork, spring onion, chopsticks across the rim"""
    b = B(); n = 26; loft(b, [[(r * math.cos(a), y, r * math.sin(a)) for a in [2 * math.pi * j / n for j in range(n)]] for r, y in ((.27, -.40), (.29, -.395), (.285, -.33), (.40, -.30), (.54, -.18), (.625, .0), (.665, .19), (.67, .225), (.655, .245))], g['bowl'], cap0=g['cut']); b.uv[-n * 0 - n:] = [[at(g['bowl'], .5 + .1 * math.cos(i), .05), at(g['bowl'], .5 + .1 * math.cos(i + 1), .05), at(g['bowl'], .5, .04)] for i in range(n)]
    for i in range(8):
        for j in range(n): b.uv[i * n + j] = [at(g['bowl'], (j + d) / n, (0, .02, .09, .16, .40, .68, .93, .98, 1)[i + e]) for e, d in ((0, 0), (1, 0), (1, 1), (0, 1))]
    loft(b, [[(r * math.cos(a), y, r * math.sin(a)) for a in [2 * math.pi * j / n for j in range(n)]] for r, y in ((.655, .245), (.632, .235), (.60, .10))], g['bowlin']); y = .125
    c = [[(r * math.cos(a), y + d + .012 * math.sin(a * 5 + r * 20), r * math.sin(a)) for a in [2 * math.pi * j / n for j in range(n)]] for r, d in ((.612, -.01), (.42, .015), (.2, .03))]; uv = lambda p: at(g['soup'], .5 + p[0] / 1.26, .5 - p[2] / 1.26)
    for i in range(2):
        for j in range(n): q = [c[i][j], c[i+1][j], c[i+1][(j+1) % n], c[i][(j+1) % n]]; b.face(q, [uv(p) for p in q])
    b.face(c[2], [uv(p) for p in c[2]])
    for x, z, t in ((-.30, -.20, (.25, .1)), (-.05, -.36, (.3, 0))): o = B(); lathe(o, [(.02, -.09), (.10, -.075), (.145, -.02), (.150, .035), (.142, .045)], g['cut'], n=14, cap1=g['egg'], sq=(1.18, .95)); o.uv = [[at(g['cake'], .05, .05)] * len(q) if len(q) == 4 else q for q in o.uv]; ca, sa = math.cos(t[0]), math.sin(t[0]); b.add(o, lambda p, q, s, x=x, z=z, ca=ca, sa=sa: (p + x, q * ca - s * sa + y + .055, q * sa + s * ca + z))
    disc(b, .24, y + .05, -.27, .155, .035, g['cake'], g['bowlin'], 14, (.35, .15)); disc(b, .40, y + .045, -.02, .13, .035, g['cake'], g['bowlin'], 14, (.1, -.35))
    for i, (x, z) in enumerate(((-.36, .10), (-.27, .27))): disc(b, x, y + .055 + .02 * i, z, .175, .032, g['meat'], g['cut'], 14, (-.25, .22), 1.15)
    random.seed(5)
    for i in range(9): a, r = random.uniform(-.9, 2.2), random.uniform(.05, .33); disc(b, .12 + r * math.cos(a) * .7, y + .045, .10 + r * math.sin(a) * .7, .038, .03, g['onion'], g['onion'], 7, (random.uniform(-.5, .5), random.uniform(-.5, .5)))
    for x0, x1, d in ((.60, -.06, 0), (.72, .08, .012)): tube(b, [(x0 - .30, .275 + d, .92 - .32), (x0 - .36, .278 + d, .30), (x1 - .22, .27 + d, -.60 - .08)][::1], [.026, .024, .017], g['stick'], n=6, cap0=g['stick'], cap1=g['stick'], us=[1, .62, 0])
    return b
def spoon():
    """carved wooden spoon, bowl at -z, 0.43 x 0.11 x 1.85"""
    b = B(); n = 12; S = [(-.925, .02, .012, -.02), (-.91, .075, .022, -.028), (-.85, .150, .040, -.036), (-.74, .205, .050, -.040), (-.60, .215, .050, -.038), (-.47, .175, .044, -.028), (-.36, .095, .034, -.008), (-.28, .055, .030, .006), (-.10, .042, .027, .016), (.40, .043, .026, .012), (.75, .058, .024, .004), (.88, .060, .022, .000), (.925, .035, .012, -.002)]
    rings = []
    for z, rx, ry, y in S:
        q = max(0, min(1, (rx - .08) / .10)) if z < -.3 else 0; rings.append([(p, y + h - (q * .062 * max(0, 1 - (p / (rx * .86)) ** 2) if h > 0 else 0), z) for p, h in ring(rx, ry, n, 2.4)])
    return loft(b, rings, g['spoon'], cap0=g['spoon'], cap1=g['spoon'])
def fish():
    """river fish, nose at -z, belly down, 0.30 x 0.62 x 1.60"""
    b = B(); n = 12; S = [(-.80, .012, .02, .0), (-.76, .045, .065, .0), (-.64, .095, .140, .01), (-.44, .135, .205, .015), (-.18, .145, .225, .01), (.10, .120, .185, .01), (.34, .075, .120, .015), (.50, .040, .070, .02), (.58, .028, .062, .02)]
    R = [[(rx * math.cos(a), y + ry * math.sin(a), z) for a in [2 * math.pi * j / n - math.pi / 2 for j in range(n)]] for z, rx, ry, y in S]; L = lambda z: (z + .80) / 1.38
    for i in range(len(R) - 1):
        for j in range(n): q = [R[i][j], R[i+1][j], R[i+1][(j+1) % n], R[i][(j+1) % n]]; b.face(q, [at(g['fish'], L(S[i_][0]), .5 + .5 * math.sin(2 * math.pi * (j_ % n) / n - math.pi / 2) * .98) for i_, j_ in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))])
    b.face(R[0][::-1], [at(g['fish'], .01, .5)] * n); fin = lambda P, t=.018: slab(B(), P, t, g['fin'], 0)
    side = lambda x, y, z: (z, y, -x)      # outline drawn in (z, y)
    for P in ([(.54, -.02), (.80, -.27), (.735, .02), (.80, .33), (.54, .07)], [(-.22, .22), (.18, .16), (.14, .27), (-.10, .37)], [(-.02, -.18), (.22, -.14), (.17, -.27)]): a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); b.add(fin([(-x, y) for x, y in (P if a < 0 else P[::-1])]), lambda x, y, z: (z, y, -x))
    for s in (1, -1): b.add(fin([(-.13, -.05), (.13, -.02), (.10, .05), (-.12, .03)], .014), lambda x, y, z, s=s: (s * (.135 + z + abs(x + .13) * .12), y - .06, -.33 + (x + .13)))
    return b
# ---------------------------------------------------------------- work
def pickaxe():
    """2.33 x 2.81 x 0.34; haft along y, forged head along x near the top"""
    b = B(); f = lambda pr, r, n=10, **k: loft(b, [[(x, y, z) for x, z in ring(rx, rz, n, 2.6)] for y, rx, rz in pr], r, **k)
    f([(-1.40, .085, .070), (-1.37, .105, .088), (-1.22, .098, .082), (-.80, .078, .062), (.0, .074, .058), (.70, .082, .066), (1.38, .102, .084), (1.40, .085, .07)], w['haft'], cap0=w['cork'], cap1=w['cork'])
    f([(-1.02, .086, .070), (-1.00, .098, .081), (-.42, .092, .076), (-.40, .080, .065)], w['wrap'], n=12); f([(.74, .088, .070), (.75, .100, .082), (.84, .102, .084), (.85, .09, .072)], w['thread'], n=10)
    cy = lambda x: 1.13 - .30 * (abs(x) / 1.165) ** 1.8; S = []
    for x, h, t in ((-1.165, .070, .100), (-1.10, .080, .098), (-.90, .092, .085), (-.60, .105, .088), (-.30, .130, .110), (-.17, .185, .150), (.17, .185, .150), (.30, .130, .110), (.60, .100, .088), (.90, .066, .062), (1.08, .034, .034), (1.165, .006, .006)): S.append([(x, cy(x) + p, q) for q, p in ring(t, h, 8, 3.4, math.pi / 8)])
    loft(b, S[4:8], w['iron'], wrap=1); loft(b, S[:5][::-1], w['edge'], cap1=w['edge']); loft(b, S[7:], w['edge']); loft(b, [[(p, y, q) for p, q in ring(a, c, 8, 3.4, math.pi / 8)] for y, a, c in ((.93, .125, .112), (.95, .150, .150), (1.30, .150, .150), (1.32, .125, .112))], w['iron'], cap0=w['iron'], cap1=w['iron'])
    for s in (1, -1): lathe(b, [(.040, .145), (.038, .160), (.02, .170)], w['bar'], n=8, axis='z', cap1=w['bar']); q = 8 * 2 * 4 + 24; b.v[-q:] = [(p[0], p[1] + 1.12, p[2] * s) for p in b.v[-q:]]
    slab(b, [(-.03, -.05), (.03, -.05), (.03, .05), (-.03, .05)], .09, w['bar'], .008, axis='y'); q = 8 + 32 + 16; b.v[-q:] = [(p[0], p[1] + 1.385, p[2]) for p in b.v[-q:]]
    return b
def rod():
    """bamboo fishing rod, grip at -z, line eye at +z, 0.23 x 0.20 x 9.19"""
    b = B(); z0 = -4.59; L = 9.17; J = 9; n = 8; R = lambda t: .072 - .052 * t
    for k in range(J):
        a, c = -3.45 + (4.58 + 3.45) * k / J, -3.45 + (4.58 + 3.45) * (k + 1) / J; t = lambda z: (z - z0) / L; m = (a + c) / 2; loft(b, [[(x, y, z) for x, y in ring(R(t(z)) * q, R(t(z)) * q, n)] for z, q in ((a, 1), (m - .05, 1), (m - .012, 1.16), (m + .012, 1.16), (m + .05, 1), (c, 1))], w['bamboo'], us=[0, .47, .49, .51, .53, 1])
    f = lambda pr, r, **k: loft(b, [[(x, y, z) for x, y in ring(q, q, 10)] for z, q in pr], r, **k); f([(-4.595, .055), (-4.57, .088), (-4.48, .092), (-4.45, .078)], w['cork'], cap0=w['cork']); f([(-4.46, .080), (-4.44, .090), (-3.50, .084), (-3.46, .070)], w['wrap'], us=[0, .02, .98, 1]); f([(-3.47, .070), (-3.46, .080), (-3.38, .080), (-3.37, .066)], w['thread'])
    for z in (-1.9, .4, 2.4, 3.9): r = R((z - z0) / L); f([(z - .07, r), (z - .06, r + .008), (z + .06, r + .008), (z + .07, r)], w['thread']); tube(b, [(0, -r - .035 + .035 * math.cos(a), z + .035 * math.sin(a)) for a in [2 * math.pi * i / 10 for i in range(10)]], .008, w['bar'], n=5, closed=True, up=(1, 0, 0))
    r = .02; f([(4.49, r), (4.50, r + .01), (4.57, r + .01), (4.595, .01)], w['thread'], cap1=w['thread']); tube(b, [(.0, -.045 + .03 * math.cos(a), 4.52 + .03 * math.sin(a)) for a in [2 * math.pi * i / 10 for i in range(10)]], .007, w['bar'], n=5, closed=True, up=(1, 0, 0))
    lathe(b, [(.03, -3.30), (.034, -3.28), (.034, -3.20), (.03, -3.18)], w['bar'], n=6, axis='z', cap0=w['bar'], cap1=w['bar']); return b
def bobber():
    """cork float, red below, peg through the middle, 0.49 across"""
    b = B(); f = lambda pr, r, **k: lathe(b, pr, r, n=16, **k); f([(.02, -.17), (.09, -.16), (.17, -.11), (.225, -.03), (.235, .02)], w['floatr']); f([(.235, .02), (.238, .028), (.238, .045), (.232, .052)], w['dark'], wrap=1); f([(.232, .052), (.20, .13), (.13, .18), (.05, .20)], w['cork']); f([(.030, -.245), (.034, -.235), (.034, -.15)], w['haft'], cap0=w['haft']); f([(.034, .19), (.030, .235), (.02, .245)], w['haft'], cap1=w['haft']); return b
def chunk(seed, pts=26, sq=(1, 1, 1), cuts=0):
    """broken rock: hull of random points"""
    import bmesh, bpy; r = random.Random(seed); bm = bmesh.new()
    for i in range(pts):
        a, c = r.uniform(0, 2 * math.pi), r.uniform(-1, 1); k = math.sqrt(1 - c * c) ; q = r.uniform(.86, 1); bm.verts.new((sq[0] * q * k * math.cos(a), sq[1] * q * c, sq[2] * q * k * math.sin(a)))
    res = bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.delete(bm, geom=[v for v in res['geom_interior'] if isinstance(v, bmesh.types.BMVert)], context='VERTS'); bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(14), verts=bm.verts, edges=bm.edges); bmesh.ops.bevel(bm, geom=list(bm.edges), offset=.045, segments=1, affect='EDGES', clamp_overlap=True); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); F = [[tuple(v.co) for v in f.verts] for f in bm.faces]; N = [tuple(f.normal) for f in bm.faces]; bm.free(); return F, N
def lump(b, seed, r, pos, size, pts=26, scale=.42):
    F, N = chunk(seed, pts);
    for f, nn in zip(F, N):
        k = max(range(3), key=lambda i: abs(nn[i])); i, j = [(2, 1), (0, 2), (0, 1)][k]; o = random.Random(seed * 7 + k).random() * .2; q = [tuple(pos[a] + p[a] * size[a] for a in range(3)) for p in f]; b.face(q, [at(r, max(.01, min(.99, .5 + p[i] * scale + o - .1)), max(.01, min(.99, .5 + p[j] * scale - o + .1))) for p in f])
def ore(k):
    """lumps of rock, 1.30 x 0.65 x 1.30"""
    b = B(); r = w[k]
    if k == 'coal':
        for i, (x, y, z, s) in enumerate(((-.22, -.03, -.16, .40), (.27, -.06, -.20, .36), (.02, -.05, .30, .38), (-.36, -.12, .28, .26), (.40, -.13, .24, .25), (.03, .14, .0, .26))): lump(b, 40 + i, r, (x, y, z), (s, s * .72, s), 18, .36)
    else:
        for i, (x, y, z, s) in enumerate(((-.10, .0, -.04, .54), (.34, -.10, .22, .34), (-.30, -.12, .36, .28))): lump(b, dict(rawiron=11, rawsteel=23, sulfur=31)[k] + i, r, (x, y, z), (s, s * .60, s), 22 if i == 0 else 16)
        if k == 'sulfur':
            random.seed(9)
            for i in range(13):
                a = random.uniform(0, 6.28); d = random.uniform(0, .36); x, z = -.06 + d * math.cos(a), -.02 + d * math.sin(a); h = random.uniform(.12, .25) * (1.2 - d); t = random.uniform(.045, .08); lx, lz = math.cos(a) * d * .7, math.sin(a) * d * .7; y = .30 - d * d * 1.3; R_ = lambda q, s: [(x + lx * s + q * p, y - .10 + h * s * 1.5, z + lz * s + q * c) for p, c in ring(1, 1, 6)]
                loft(b, [R_(t, 0), R_(t * 1.05, .62), R_(t * .1, 1.0)], w['crystal'], cap1=w['crystal'])
                for m in range(-(12 + 6), 0): pass
                nf = 6 * 2 + 6; b.uv[-nf:] = [[at(w['crystal'], .1 + .15 * j, .02), at(w['crystal'], .1 + .15 * j, .6), at(w['crystal'], .22 + .15 * j, .6), at(w['crystal'], .22 + .15 * j, .02)] for j in range(6)] + [[at(w['crystal'], .1 + .15 * j, .6), at(w['crystal'], .15 + .15 * j, .98), at(w['crystal'], .17 + .15 * j, .98), at(w['crystal'], .22 + .15 * j, .6)] for j in range(6)] + [[at(w['crystal'], .5, .95)] * 3 for j in range(6)]
    return b
def ingots(k):
    """three cast bars, two below and one across, 1.30 x 0.65 x 1.30"""
    b = B(); r = w[k]
    def bar(cx, cy, cz, L, W, H, yaw):
        o = B(); S = [(-H / 2, .97, .95), (-H / 2 + .02, 1, 1), (H / 2 - .035, .94, .82), (H / 2, .905, .73)]; P = [[(sx * L / 2 * a, y, sz * W / 2 * c) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for y, a, c in S]
        for i in range(3):
            for j in range(4): q = [P[i][j], P[i+1][j], P[i+1][(j+1) % 4], P[i][(j+1) % 4]]; v0, v1 = (0, .08, .85, 1)[i], (0, .08, .85, 1)[i+1]; u = .45 if j % 2 else 1; o.face(q, [at(r, 0, v0 * .5), at(r, 0, v1 * .5), at(r, u, v1 * .5), at(r, u, v0 * .5)])
        o.face(P[3], [at(r, *p) for p in ((0, .5), (1, .5), (1, 1), (0, 1))]); o.face(P[0][::-1], [at(r, *p) for p in ((0, .5), (1, .5), (1, 1), (0, 1))])
        d = [(-L * .30, -W * .20), (L * .30, -W * .20), (L * .30, W * .20), (-L * .30, W * .20)]; e = [(x * .93, z * .85) for x, z in d]; y = H / 2 + .001      # shallow stamped trough
        ca, sa = math.cos(yaw), math.sin(yaw); b.add(o, lambda x, y, z: (cx + x * ca - z * sa, cy + y, cz + x * sa + z * ca))
    bar(-.32, -.165, .0, 1.27, .54, .32, math.pi / 2 + .03); bar(.32, -.165, .01, 1.27, .54, .32, math.pi / 2 - .04); bar(.0, .160, -.02, 1.22, .52, .32, .16); return b
def soft(b, prof, r, n=20, us=None, cap0=None, cap1=None, rep=2):
    """padded box: rings of (y, half x, half z, z shift) up the y axis, squarish; u around, v up"""
    R = [[(x, y, z + s) for x, z in ring(a, c, n, 4.2, math.pi / n)] for y, a, c, s in prof]; H = prof[-1][0] - prof[0][0]; mid = R[len(R) // 2]; MX = max(max(q[1], q[2]) for q in prof)
    for i in range(len(R) - 1):
        for j in range(n):
            k = 0 if abs(mid[j][0] - mid[(j + 1) % n][0]) >= abs(mid[j][2] - mid[(j + 1) % n][2]) else 2      # front and back straight on, sides at the same scale
            def uv(i_, j_): return at(r, .5 + .48 * (R[i_][j_ % n][k] - (prof[i_][3] if k else 0)) / MX, .02 + .96 * (prof[i_][0] - prof[0][0]) / H)
            b.face([R[i][j], R[i+1][j], R[i+1][(j+1) % n], R[i][(j+1) % n]], [uv(i, j), uv(i + 1, j), uv(i + 1, j + 1), uv(i, j + 1)])
    for k, c in ((0, cap0), (-1, cap1)):
        if c: xs = [p[0] for p in R[k]]; zs = [p[2] for p in R[k]]; b.face(R[k][::1 if k else -1], [at(c, (p[0] - min(xs)) / (max(xs) - min(xs) + 1e-6), (p[2] - min(zs)) / (max(zs) - min(zs) + 1e-6)) for p in R[k][::1 if k else -1]])
    return b
def flap(b, W, path, r, t=.022, bow=.06):
    """leather lid: path of (y, z) from the back over the top to the front, rounded lower edge"""
    acc = [0]
    for p, q in zip(path, path[1:]): acc.append(acc[-1] + math.dist(p, q))
    m = len(path); X = [-1, -.6, 0, .6, 1]; nrm = []
    for i in range(m): p, q = path[max(0, i - 1)], path[min(m - 1, i + 1)]; d = math.dist(p, q); nrm.append(((q[1] - p[1]) / d, -(q[0] - p[0]) / d))
    def P(i, k, s): y, z = path[i]; ny, nz = nrm[i]; e = (acc[i] / acc[-1]); x = X[k] * W * (1 - .10 * max(0, e - .7) / .3); drop = bow * max(0, e - .55) / .45 * (1 - X[k] ** 2); return (x, y - drop + ny * s * t / 2, z + nz * s * t / 2)
    U = lambda i, k: at(r, .5 + X[k] * .48, 1 - (.02 + .96 * acc[i] / acc[-1]))
    for s in (1, -1):
        for i in range(m - 1):
            for k in range(4): q = [(i, k), (i, k + 1), (i + 1, k + 1), (i + 1, k)][::s]; b.face([P(i_, k_, s) for i_, k_ in q], [U(*c) for c in q])
    for i in range(m - 1):
        for k in (0, 4): b.face([P(i, k, 1), P(i, k, -1), P(i + 1, k, -1), P(i + 1, k, 1)], [U(i, k), U(i, k), U(i + 1, k), U(i + 1, k)])
    for k in range(4): b.face([P(m - 1, k, 1), P(m - 1, k, -1), P(m - 1, k + 1, -1), P(m - 1, k + 1, 1)], [U(m - 1, k)] * 2 + [U(m - 1, k + 1)] * 2)
    return b
def strap(b, W, path, x=0, t=.018, r=None):
    o = B(); acc = 0; m = len(path)
    for i in range(m - 1):
        (y0, z0), (y1, z1) = path[i], path[i + 1]; d = math.dist(path[i], path[i + 1]); ny, nz = (z1 - z0) / d * t, -(y1 - y0) / d * t; u0, u1 = acc % 1, acc % 1 + d; acc += d; k = max(1, u1); f = lambda s, y, z, e: (x + s * W / 2, y + ny * e, z + nz * e); [o.face([f(-1, y0, z0, e), f(1, y0, z0, e), f(1, y1, z1, e), f(-1, y1, z1, e)][::e], [at(w['strap'], a / k, c) for a, c in ((u0, 0), (u0, 1), (u1, 1), (u1, 0))][::e]) for e in (1, -1)]; [o.face([f(-1, y, z, 1), f(1, y, z, 1), f(1, y, z, -1), f(-1, y, z, -1)], [at(w['strap'], .1, .02), at(w['strap'], .2, .02), at(w['strap'], .2, .05), at(w['strap'], .1, .05)]) for y, z, on in ((y0, z0, i == 0), (y1, z1, i == m - 2)) if on]
        for s in (-1, 1): o.face([f(s, y0, z0, 1), f(s, y0, z0, -1), f(s, y1, z1, -1), f(s, y1, z1, 1)], [at(w['strap'], a, c) for a, c in ((.1, .04), (.1, .0), (.2, .0), (.2, .04))])
    return b.add(o)
def pouch():
    """waxed canvas hip pouch, 0.77 x 0.92 x 0.51, front = +z"""
    b = B(); soft(b, [(-.44, .24, .13, .0), (-.42, .30, .17, .0), (-.30, .355, .205, .012), (-.02, .365, .205, .008), (.26, .338, .188, 0), (.36, .325, .170, 0), (.415, .29, .11, -.01)], w['canvas'], cap0=w['canvas'], cap1=w['canvas'])
    flap(b, .372, [(.20, -.195), (.36, -.185), (.425, -.10), (.43, .06), (.36, .19), (.18, .222), (.02, .236)], w['leather'], bow=.09)
    strap(b, .10, [(.10, .245), (-.10, .252), (-.20, .250)], 0);
    for x in (-.215, .215): strap(b, .085, [(.42, -.19), (.0, -.225), (-.36, -.195)], x)
    tube(b, [(-.085, -.13, .268), (.085, -.13, .268)], [.026, .026], w['haft'], n=8, cap0=w['haft'], cap1=w['haft']); tube(b, [(0, -.13, .285), (0, -.09, .28), (0, -.05, .262)], .013, w['thread'], n=6); strap(b, .77, [(-.355, -.17), (-.36, -.10)], 0) if False else None
    return b
def holster():
    """kunai holster for leg or arm, 0.30 x 0.90 x 0.22, front = +z, two ring ends showing"""
    b = B(); soft(b, [(-.45, .085, .045, -.02), (-.43, .110, .062, -.02), (-.10, .135, .080, -.015), (.20, .142, .086, -.012), (.24, .138, .082, -.012), (.272, .13, .055, -.012)], w['slate'], n=16, cap0=w['slate'], cap1=w['leatherd'])
    flap(b, .146, [(.10, -.100), (.245, -.098), (.285, -.05), (.285, .03), (.235, .080), (.10, .092), (.0, .092)], w['leatherd'], t=.016, bow=.05); soft(b, [(-.31, .124, .076, -.018), (-.305, .131, .083, -.018), (-.235, .134, .085, -.018), (-.23, .126, .078, -.018)], w['strap'], n=16)
    for x in (-.065, .065): tube(b, [(x, .28, -.02), (x, .345, -.02)], [.021, .019], w['wrap'], n=6); tube(b, [(x, .40 + .040 * math.cos(a), -.02 + .040 * math.sin(a)) for a in [2 * math.pi * i / 12 for i in range(12)]], .011, w['bar'], n=5, closed=True, up=(1, 0, 0))
    lathe(b, [(.022, .098), (.022, .108), (.012, .113)], w['brass'], n=8, axis='z', cap1=w['brass']); q = 8 * 2 * 4 + 24; b.v[-q:] = [(p[0], p[1] + .0, p[2] - .002) for p in b.v[-q:]]; return b
def satchel():
    """wide back bag with a bedroll. Built upright (x wide, y up, +z = away from the body), turned at the end to the old frame (up = +z, away = -y): 1.75 x 0.61 x 1.40"""
    o = B(); soft(o, [(-.70, .62, .17, .0), (-.68, .70, .215, .0), (-.50, .775, .262, .01), (-.10, .79, .270, .01), (.22, .75, .235, 0), (.31, .72, .215, 0), (.355, .66, .13, -.01)], w['leatherd'], n=24, cap0=w['leatherd'], cap1=w['leatherd'], rep=4); flap(o, .80, [(.10, -.255), (.30, -.245), (.37, -.14), (.375, .10), (.31, .235), (.10, .285), (-.18, .300)], w['leather'], t=.026, bow=.10)
    for x in (-.42, .42):
        strap(o, .115, [(.28, .262), (.10, .306), (-.20, .322), (-.36, .305), (-.50, .288)], x); s = [(x - .078, -.30), (x + .078, -.30), (x + .078, -.17), (x - .078, -.17)]
        tube(o, [(*p, .328) for p in s], .014, w['brass'], n=5, closed=True, up=(0, 0, 1)); tube(o, [(x, -.17, .335), (x, -.29, .335)], .010, w['brass'], n=5)
    R0 = .165; lathe(o, [(R0 * .96, -.79), (R0, -.77), (R0 * .985, -.45), (R0 * .90, -.42), (R0 * .985, -.39), (R0, 0), (R0 * .985, .39), (R0 * .90, .42), (R0 * .985, .45), (R0, .77), (R0 * .96, .79)], w['roll'], n=14, axis='x', cap0=w['rolle'], cap1=w['rolle']); q = 14 * 10 * 4 + 14 * 6; o.v[-q:] = [(p[0], p[1] + .53, p[2] - .02) for p in o.v[-q:]]
    for x in (-.42, .42): strap(o, .075, [(.53 + (R0 + .004) * math.sin(a), -.02 - (R0 + .004) * math.cos(a)) for a in [math.pi * i / 6 - .5 for i in range(9)]], x)
    for s in (1, -1): soft(p := B(), [(-.60, .045, .10, 0), (-.56, .07, .13, 0), (-.20, .075, .135, 0), (-.16, .055, .11, 0)], w['leather'], n=12, cap0=w['leather'], cap1=w['leather']); o.add(p, lambda x, y, z, s=s: (x + s * .800, y, z + .01))
    return B().add(o, lambda x, y, z: (x, -z, y))
def weight():
    """training weight: padded cuff round the shin with six iron bars and two straps, 1.05 x 1.46 x 1.08"""
    b = B(); S = lambda y, a, r: [(x, y, z) for x, z in ring(a, a * 1.0, 24, 9, math.pi / 24)]
    for hh, k in ((0, 0),): loft(b, [S(-.73, .478, 0), S(-.72, .500, 0), S(-.69, .507, 0), S(.69, .507, 0), S(.72, .500, 0), S(.73, .478, 0)], w['cuff'], us=[0, .02, .05, .95, .98, 1], wrap=1)
    loft(b, [S(-.73, .478, 0), S(-.66, .46, 0)], w['cuff'], us=[0, .1]); loft(b, [S(.73, .478, 0), S(.66, .46, 0)], w['cuff'], us=[0, .1])
    for side in range(4):
        for x in ((-.30, 0, .30) if side % 2 == 0 else (-.25, .25)):
            o = B(); slab(o, [(x - .10, -.56), (x + .10, -.56), (x + .10, .56), (x - .10, .56)], .034, w['iron'], .012, uvbox=(x - .56, -.56, x + .56, .56)); a = side * math.pi / 2; ca, sa = math.cos(a), math.sin(a); b.add(o, lambda p, y, z, ca=ca, sa=sa: ((p * ca + (z + .520) * sa), y, (-p * sa + (z + .520) * ca)))
    for y in (-.36, .36): loft(b, [S(y - .062, .510, 0), S(y - .055, .534, 0), S(y + .055, .534, 0), S(y + .062, .510, 0)], w['strap'], us=None, wrap=1); n = 24 * 3; b.uv[-n:] = [[at(w['strap'], (j % 6 + d) / 6, (0, .06, .94, 1)[i + e]) for e, d in ((0, 0), (1, 0), (1, 1), (0, 1))] for i in range(3) for j in range(24)]
    return b
GOODS = {**{'Scroll_' + k: ((lambda k=k: scroll(k)), (1.90, .60, .60)) for k in KIND}, 'ScrollOpen': (scrollopen, (3.17, 4.33, .79)), 'Onigiri': (onigiri, (.72, .72, .29)), 'Ramen': (ramen, None), 'Spoon': (spoon, (.43, .11, 1.85)), 'Fish': (fish, None)}
WORK = {'Pickaxe': (pickaxe, (2.33, 2.81, .34)), 'Rod': (rod, (.23, .20, 9.19)), 'Bobber': (bobber, None), **{n: ((lambda k=k: ore(k)), (1.30, .65, 1.30)) for n, k in (('Coal', 'coal'), ('RawIron', 'rawiron'), ('RawSteel', 'rawsteel'), ('Sulfur', 'sulfur'))}, 'Iron': (lambda: ingots('ingot'), (1.30, .65, 1.30)), 'Steel': (lambda: ingots('ingots'), (1.30, .65, 1.30)),
        'Pouch': (pouch, (.77, .92, .51)), 'Holster': (holster, (.30, .90, .22)), 'Satchel': (satchel, (1.75, .61, 1.40)), 'Weight': (weight, (1.05, 1.46, 1.08))}
a = sys.argv[sys.argv.index('--') + 1:]; start(); one = [x[4:].split(',') for x in a if x.startswith('one:')]; which = 'goods' if any('goods' in x for x in a) or (one and one[0][0] in GOODS) else 'work'; T = GOODS if which == 'goods' else WORK; M = material(which)
O = [build(k, f(), M, s, angle=28 if k in ('Coal', 'RawIron', 'RawSteel', 'Sulfur') else 38) for k, (f, s) in T.items() if not one or k in one[0]]
if any(x.startswith('export') for x in a): export(O, which)
elif one: preview(O, 'chk_item.jpg', cols=4, res=(1600, max(420, 400 * len(O))), turns=((22, -30, 0), (22, 150, 0), (0, 90, 0), (80, 0, 0)))
else: preview(O, f'chk_{which}.jpg', cols=5, res=(1700, 1020), turns=((24, -32, 18),))
