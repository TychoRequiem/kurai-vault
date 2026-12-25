"""Sand: sun-bleached cloth, wound and draped. Women: Dune Coat + tails. Men: Wound Tunic + shoulder cloth. Both: Bound Trousers. python sand.py [paint] [glb] [look numbers]"""
from hq6 import *
MAD, SBD = '#7c4a35', '#5d4632'
def stripes(c, y, h, cols=(MAD, LIN, MAD), n=None):
    """woven border: a few unequal stripes with small teeth"""
    m = c.rect(-9, y, c.w + 9, y + h); c.layer(m, SBD, 1.3, tint=0, shadow=.6); c.hem(m, 1.1, .6); k = h / (2 * len(cols) + 1)
    for i, q in enumerate(cols): a = y + (2 * i + 1) * k; t = c.rect(-9, a, c.w + 9, a + k * 1.1, soft=.12) if i != 1 else sstep(.12, -.12, np.abs(c.y - a - k * .55) - k * .9 * np.abs(((c.x / 6) % 1) - .5) * 2); c.paint(t, q, .9); c.H += .35 * t
def paint_S():
    B, c = paint('dune', 'sand', 0, 0, 384, 110, K6, 301, True, 2.6); folds.add(c, 'toB', 0, .9, None, 0, 110); c.ripple(.35, 8, 3); sides(c, 110, (32, 224, 320)); hemfolds(c, 106, 60, 11, 3, 1.7, 5)
    [pulls(c, x, 2, 4, 60, 120, 44, i, 1.6, 4) for i, x in enumerate((76, 180, 270, 370))]
    for x0, x1 in ((94, 111), (145, 162)): m = c.rect(x0, -3, x1, 114); c.layer(m, D2, 1.8, shadow=.8); c.hem(m, 1.4, .8); [c.seam([(x0 + q, 0), (x0 + q, 110)], .4, .4, True, 0) for q in (3.4, 13.4)]
    patchsq(c, 320, 48, 60, 58); c.seam([(-2, 96), (386, 96)], .6, .5, True, 1.3, True); finish(B, .3, 1., 1.14, .86, .06)
    W, c = paint('wound', 'sand', 0, 592, 384, 110, K6, 302, True, 2.2); c.ripple(.3, 7, 3); r = np.random.default_rng(4); xf = c.x / 384 * 2 * np.pi
    for i in range(8):                                                     # wide bands wound round the chest, rising to the left shoulder
        e = -22 + i * 17 + 13 * np.sin(xf + 2.4 + .1 * i) + r.uniform(-2, 2); d = c.y - e; m = sstep(-.3, .3, d); c.layer(m, ('#c8c8c8', '#b2b2b2', '#d2d2d2')[i % 3], 1.5, keep=.5, shadow=.85, sr=2.6); c.H += .5 * np.exp(-((d - 2.4) / 2.4) ** 2); c.seam([(x, float(-22 + i * 17 + 13 * np.sin(x / 384 * 2 * np.pi + 2.4 + .1 * i) + 3.4)) for x in np.linspace(0, 384, 40)], .35, .4, True, 0)
        [c.fold((x, float(-22 + i * 17 + 13 * np.sin(x / 384 * 2 * np.pi + 2.4) + 4)), (x + r.uniform(18, 46), float(-22 + i * 17 + 13 * np.sin((x + 30) / 384 * 2 * np.pi + 2.4) + r.uniform(8, 14))), bend=.1, w=2.6, amp=1.3, taper=(.3, .02)) for x in r.uniform(0, 384, 7)]
    finish(W, .3, .35, 1.12, .86, .07)
    T, c = paint('dtail', 'sand', 0, 1184, 176, 108, K6, 303, False, 2.6); c.ripple(.5, 16, 6); hemfolds(c, 104, 96, 7, 5, 2.3, 5.4); [c.seam([(x, 0), (x, 96)], .6, .5, True, 1.3, True) for x in (62, 118)]; stripes(c, 88, 13); hemband(c, 101, 9, D2, 1, 1)
    for x in (-3, 170): m = c.rect(x, -3, x + 9, 112); c.layer(m, D2, 1.6, shadow=.7); c.hem(m, 1.2, .7)
    finish(T, .4, .9, 1.08, .82, .06)
    L, c = paint('bound', 'sand', 978, 1184, 256, 106, 4, 304, True, 2.4); folds.add(c, 'lgA', 0, 1.1, c.rect(-9, -3, 265, 62, soft=6), 0, 90); c.ripple(.4, 8, 3); hemfolds(c, 62, 34, 11, 6, 2.2, 3.8); [c.seam([(x, 0), (x, 60)], .7, .5, True, 1.3, True) for x in (32, 160)]
    m = c.rect(6, 22, 58, 50, 3); c.layer(m, '#b8b8b8', 1.4, shadow=.7); c.hem(m, 1.2, .6); w = c.rect(-9, 60, 265, 112); c.layer(w, '#b4b4b4', 1.2, shadow=.8); c.D *= 1 - .3 * c.rect(-9, 60, 265, 66, soft=2)
    for i in range(7): e = 62 + i * 7 + 1.6 * np.sin(c.x / 256 * 2 * np.pi + i * 1.7); d = c.y - e; c.H += w * 1.2 * np.where(d > 0, np.exp(-(d / 4) ** 2), np.exp(-(d / .6) ** 2)); c.D *= 1 - .4 * w * np.exp(-((d + .8) / .8) ** 2)
    for i in range(8):                                                      # crossed cords
        for s in (1, -1): trim(c, [(i * 32, 62), (i * 32 + s * 48, 106)], 2.6, SBD, th=1.2, lines=0)
    for y in (61, 104): trim(c, [(-9, y), (265, y)], 4, SBD, th=1.5, lines=1)
    finish(L, .4, .9, 1.1, .86, .06)
    D, c = paint('drape', 'sand', 964, 1914, 144, 34, 4, 305, False, 1.8); r = np.random.default_rng(2); [c.fold((x, y), (x + L, y + r.uniform(-2, 2)), bend=r.uniform(-.03, .03), w=3.2, amp=a, taper=(.12, .04)) for x, y, L, a in ((-20, 9, 70, 1.5), (60, 7, 76, 1.3), (10, 17, 84, 1.7), (92, 19, 66, 1.4), (-10, 23, 60, 1.1))]; c.ripple(.3, 4, 9); m = c.rect(-9, 27, 150, 38); c.layer(m, MAD, 1.2, tint=0, shadow=.6); c.hem(m, 1, .5); c.seam([(-2, 29.4), (146, 29.4)], .4, .4, True, 0); m = c.rect(-9, -3, 150, 3); c.hem(m, 1.2, .8); D.done(weave=.07, dirt=.15, sun=.2, wear=.4)
    small('sand', 310, None, MAD, obiedge=None)
def dune():
    M = Mesh('DuneCoat', 'Torso'); bs = body3(M, 'dune', WAIST, [0, 5, 12, 20, 29, 38, 48, 60, 72, 84, 95, 97, 109.4], gap=(1.76, 2.24)); tops(M, x1=1.12, lift=.02)
    for s in (1, -1): lapel(M, bs, 'lap', s, .40, -.98, s * .30, .24, .02, .05, .07)
    n = A3(-.35, 0, -1); f = [(-.62, 1.10, .20), (-.60, 1.13, -.10), (-.56, 1.04, -.55), on(bs, -.30, .55, .055), on(bs, .10, .10, .055), on(bs, .52, -.30, .06), on(bs, .86, -.52, .05)]; b = [(-.62, 1.10, .20), (-.64, 1.07, .54), on(bs, -.68, .74, .06, True), on(bs, -.70, .30, .06, True), on(bs, -.70, -.05, .07, True), on(bs, -.69, -.30, .09, True)]
    strip3(M, 'drape', f, [(0, 1, .2), (0, 1, -.2), (0, .5, -1)] + [(0, 0, -1)] * 4, [.34, .40, .42, .36, .26], .05); strip3(M, 'drape', b, [(0, 1, 0), (0, .5, 1)] + [(0, 0, 1)] * 4, [.34, .42, .44, .46], .05); return M.finish(56)
def wound():
    M = Mesh('WoundTunic', 'Torso'); bs = body3(M, 'wound', PLAIN, [0, 6, 13, 21, 29, 37, 46, 55, 64, 73, 82, 91, 100, 109.4], neck=(.95, .985)); tops(M, lift=.01)
    p = P['drape']; n = 27; a = np.linspace(0, 2 * np.pi, n); f = (1 - np.cos(a)) / 2; x = np.abs((a / np.pi) % 2 - 1) * 140 + 2; G = []; vv = np.linspace(1, 33, 8)
    for v, q in zip(vv, np.radians([165, 128, 92, 56, 20, -20, -55, -90])): e = p.rel(x, np.full(n, v)) * 1.2; r = .66 + (.125 + e) * np.cos(q) + .015 * np.sin(3 * a); y = 1.13 - .04 * f + (.16 + e) * np.sin(q) + .025 * np.sin(2 * a + 1); G.append(np.stack([np.sin(a) * r * 1.05, y, np.cos(a) * r - .01], 1))
    M.grid(G, p.uv(x, 0)[0], p.uv(0, vv)[1])
    strip3(M, 'drape', [(-.50, 1.18, -.52), (-.55, 1.02, -.66), on(bs, -.56, .70, .07), on(bs, -.55, .30, .07), on(bs, -.52, -.12, .075), on(bs, -.50, -.38, .09)], [(0, .6, -1)] + [(0, 0, -1)] * 5, [.40, .46, .50, .52], .05); strip3(M, 'drape', [(-.42, 1.18, .52), (-.46, 1.02, .66), on(bs, -.46, .6, .07, True), on(bs, -.44, .1, .07, True), (-.42, -.5, .72), (-.40, -.95, .80)], [(0, .6, 1)] + [(0, 0, 1)] * 5, [.40, .46, .50, .54], .05); return M.finish(58)
def sandsash(): M = Mesh('WoundSash', 'Torso'); ring(M, 'obi', -.44, .50, obi_o(0)); ring(M, 'drape', -.60, .24, lambda t: obi_o(.05)(t), T=None, lean=.09); pillow(M, P['knot'], A3(-.60, -.70, -.80), (.26, .26, .13), rot_z(14), (5, 5), 1.); hang(M, -.70, -.74, .74, .22, .72, -1, -.05); hang(M, -.52, -.74, .58, .20, .75, -1, .05); return M.finish(56)
OFFC = [(0, .066), (.35, .095), (.7, .14), (1, .185)]
BS = dict(DuneCoat=(dune, 'sand'), DuneTailR=(lambda: coatskirt('DuneTail', 1, 'dtail', 1.50, OFFC, (3, 15), lambda f: 1 - .10 * (1 - f)), 'sand'), DuneTailL=(lambda: coatskirt('DuneTail', -1, 'dtail', 1.50, OFFC, (3, 15), lambda f: 1 - .10 * (1 - f)), 'sand'), WoundTunic=(wound, 'sand'), WoundSash=(sandsash, 'sand'),
    BoundLeg=(lambda: legskin('BoundLeg', 'bound', [(-.655, .040), (.02, .050), (.10, .125), (.25, .115), (.55, .070), (1.0, .020)]), 'sand'))
T1, T2, T3 = '#c0a57c', '#a98d66', '#8d8168'
LOOKS = [(('desert', 'guard'), dict(DuneCoat=T1, DuneTailR=T1, DuneTailL=T1, WoundSash='#8a5140', RobeSleeve='#d6c8a8', Boots='#d9cdb0', Headband='#6e5a44')),
         (('desert', 'desert'), dict(WoundTunic=T2, WoundSash='#7a6248', SleeveLong='#d8d0bd', BoundLeg=T3, Sandal='#6b5d4c', Headband='#6e5a44'))]
if __name__ == '__main__': run('sand', dict(sand=(2048, 2048)), [paint_S], BS, LOOKS)
