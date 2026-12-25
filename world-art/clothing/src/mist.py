"""Mist: dark blue-grey, high collars, oiled cloth and striped wraps against the rain. Women: Fog Coat + split skirt. Men: Banded Tunic + Rain Mantle. Both: Striped Wraps. python mist.py [paint] [glb] [look numbers]"""
from hq6 import *
PAL, DEEP, RO = '#a9b4bb', '#30373f', .62
def paint_M():
    B, c = paint('fog', 'mist', 0, 0, 384, 110, K6, 401, True, 2.5); folds.add(c, 'toB', 0, .55, None, 0, 110); c.ripple(.3, 8, 3); sides(c, 110, (32, 224)); [c.seam([(x, 20), (x + d, 110)], .6, .5, True, 1.3, True) for x, d in ((286, 6), (354, -6))]
    ov = c.poly([(60, -4), (160, -4), (166, 22), (150, 40), (150, 112), (60, 112)], .3); c.layer(ov, GREY, 2.0, keep=1, shadow=.85, sr=3); trim(c, [(161, -6), (167, 22), (150.5, 41), (150.5, 114)], 5, PAL, 2.2, lines=1); pulls(c, 146, 44, 6, 120, 200, 60, 3, 1.8, 4.4, ov); pulls(c, 78, 98, 6, -80, -20, 60, 4, 1.7, 4.6, ov)
    for y in (32, 50, 68, 86):                                                      # cord and toggle closings
        trim(c, [(134, y), (168, y)], 2.4, DEEP, th=1.4, lines=0); m = c.rect(140, y - 2.8, 147, y + 2.8, 1.2); c.layer(m, '#c2b79c', 2.2, tint=0, shadow=.9); c.hem(m, 1.0, .8); [(c.layer(q, DEEP, 1.6, tint=0, shadow=.7), c.hem(q, .8, .5)) for q in (sstep(3.4, 2.8, np.hypot(c.x - 170, c.y - y)) * sstep(1.0, 1.5, np.hypot(c.x - 170, c.y - y)),)]
    patchsq(c, 320, 48); c.seam([(256, 20), (320, 14), (384, 20)], .6, .5, True, 1.3, True); hemband(c, 101, 9, D2, 1, 1); finish(B, .15, .8, 1.12, .84, .03, rough=RO)
    T, c = paint('bandt', 'mist', 0, 592, 384, 110, K6, 402, True, 1.9); r = np.random.default_rng(6); ph = c.x / 384 * 2 * np.pi; sides(c, 110, (32, 224))
    for i in range(12):                                                             # bandage-like strips, every third one pale
        e = -4 + i * 9.4 + r.uniform(1, 2.6) * np.sin(ph + r.uniform(0, 6)) + r.uniform(-.8, .8); d = c.y - e; m = sstep(-.2, .2, d) * sstep(13, 12.5, d); c.layer(m, PAL if i % 3 == 2 else GREY if i % 3 else '#aaaaaa', 1.1, tint=0 if i % 3 == 2 else 1, keep=.3, shadow=.75, sr=1.8); c.H += m * .9 * np.sin(np.pi * np.clip(d / 11, 0, 1)) ** .6
    c.H += .25 * c.noise(1.1, 5); [trim(c, [(x, -6), (x + d, 114)], 8, DEEP, lines=2) for x, d in ((86, 8), (170, -8), (282, -4), (358, 4))]; [buckle2d(c, x, 52, 10, 10) for x in (90, 166)]; finish(T, .2, .9, 1.1, .85, .05)
    S, c = paint('fskirt', 'mist', 0, 1184, 176, 108, K6, 403, False, 2.5); c.ripple(.4, 18, 7); hemfolds(c, 108, 104, 6, 7, 2.0, 5.6); [c.seam([(x, 0), (x, 98)], .6, .5, True, 1.3, True) for x in (44, 132)]
    for i, y in enumerate((80, 88)): m = c.rect(-9, y, 190, y + 4); c.layer(m, PAL, .9, tint=0, shadow=.5); c.hem(m, .8, .4)
    hemband(c, 98, 12, D2, 1, 1); [(c.layer(m, PAL, 1.5, tint=0, shadow=.7), c.hem(m, 1.2, .7)) for m in (c.rect(-3, -3, 4, 112), c.rect(172, -3, 180, 112), c.rect(84, -3, 92, 112))]; finish(S, .25, .8, 1.06, .82, .03, rough=RO)
    A, c = paint('swrap', 'mist', 978, 1184, 256, 62, 4, 404, True, 1.5); r = np.random.default_rng(8); ph = c.x / 256 * 2 * np.pi
    for i in range(10): e = -3 + i * 6.8 + 2.2 * np.sin(ph + i * 2.1) + .5 * np.sin(2 * ph + i); d = c.y - e; m = sstep(-.18, .18, d); c.layer(m, PAL if i % 3 == 1 else '#b4b4b4' if i % 2 else GREY, 1.0, tint=0 if i % 3 == 1 else 1, keep=.4, shadow=.8, sr=1.5); c.H += m * .9 * np.sin(np.pi * np.clip(d / 9, 0, 1)) ** .6
    c.H += .3 * c.noise(1., 4); A.done(weave=.05, dirt=.2, wear=.9, sun=.2, rough=.7)
    N, c = paint('mantle', 'mist', 978, 1440, 256, 48, 4, 405, True, 2.); c.ripple(.4, 8, 5); hemfolds(c, 48, 40, 13, 9, 1.7, 4.2); [c.seam([(i * 32 + 16, 0), (i * 32 + 16, 44)], .6, .5, True, 1.3, True) for i in range(8)]; m = c.rect(-9, 36, 265, 39.5); c.layer(m, PAL, 1., tint=0, shadow=.5); c.hem(m, .8, .4); hemband(c, 42, 8, D2, 1, 1); finish(N, .15, .8, 1.12, .86, .03, rough=RO)
    small('mist', 410, DEEP, PAL, obiedge=PAL, rough=RO)
def fog():
    M = Mesh('FogCoat', 'Torso'); bs = body3(M, 'fog', WAIST, [0, 5, 12, 20, 29, 38, 48, 58, 68, 79, 90, 100, 102, 109.4]); tops(M); collar_(M, 1.44, 1.22, .655, .74, 170); strip3(M, 'lap', [(-.38, 1.02, -.56), on(bs, -.61, .74, .02), on(bs, -.60, .62, .02), on(bs, -.36, .36, .02), on(bs, -.355, -.1, .02), on(bs, -.355, -.52, .02)], [(0, .4, -1)] + [(0, 0, -1)] * 5, [.14, .15], .03); return M.finish(56)
def fogskirt(s):
    M = leg('FogSkirt', s); o = [(0, .066), (.35, .10), (.7, .155), (1, .185)]
    legcloth(M, s, 'fskirt', o, 1.56, lambda f: .93 + .10 * f, ks=(0, 8), u0=1, u1=87, rows=8, gain=.6); legcloth(M, s, 'fskirt', [(v, d + .008) for v, d in o], 1.64, lambda f: 1 - .05 * f, ks=(8, 15), u0=89, u1=175, rows=8, gain=.6); return M.finish(60)
def mantle():
    M = Mesh('RainMantle', 'Torso'); keep = P['should']
    for top_, L, o in ((lambda X: .995 + 0 * X, .92, 0), (lambda X: 1.0 + 0 * X, .56, .05)): drape(M, type('q', (), dict(w=384, h=48, S=P['mantle'].S, rel=lambda s, x, y: P['mantle'].rel(np.asarray(x) / 1.5, y), uv=lambda s, x, y: P['mantle'].uv(np.asarray(x) / 1.5, y)))(), [.4, 5, 11, 17, 23, 30, 36, 40, 43, 47.6], top_, lambda X, L=L: .99 - L - .16 * (1 - np.abs(X)).clip(0) ** 1.2, lambda t, f, o=o: np.where(side6(t), .060, .085 + .060 * bul(t)) + .055 * f + o, .9)
    caps(M, (1, -1), .36, .055, .08); collar_(M, 1.46, 1.22, .645, .78, 158); pillow(M, P['metal'], A3(.0, .95, -.74), (.16, .16, .05), np.eye(3), (4, 4), .2); return M.finish(56)
def bandtunic(): M = Mesh('BandTunic', 'Torso'); body3(M, 'bandt', PLAIN, [0, 5, 10, 16, 24, 32, 40, 48, 56, 64, 72, 80, 88, 97, 109.4], neck=(.95, .985)); tops(M); return M.finish(56)
def wraps(): return armcloth('StripeWrap', 'swrap', .98, [(0, .030), (.5, .034), (1, .030)], cap=False, gain=1.2, top=.06, inner=.6)
def cordbelt(): M = Mesh('CordBelt', 'Torso'); ring(M, 'obi', -.46, .46, obi_o(-.01)); [ring(M, 'cord', y, .075, obi_o(.07)) for y in (-.60, -.70)]; pillow(M, P['knot'], A3(.52, -.66, -.80), (.17, .19, .10), np.eye(3), (4, 4), 1.); hang(M, .45, -.70, .62, .11, .76, -1, -.03); hang(M, .58, -.70, .50, .11, .78, -1, .04); return M.finish(56)
BM = dict(FogCoat=(fog, 'mist'), FogSkirtR=(lambda: fogskirt(1), 'mist'), FogSkirtL=(lambda: fogskirt(-1), 'mist'), RainMantle=(mantle, 'mist'), BandTunic=(bandtunic, 'mist'), StripeWrap=(wraps, 'mist'), CordBelt=(cordbelt, 'mist'))
B1, B2 = '#5e7386', '#4c5a68'
LOOKS = [(('fighter_mist', 'guard'), dict(FogCoat=B1, FogSkirtR=B1, FogSkirtL=B1, CordBelt=B2, StripeWrap=B2, ShinTape='#50545c', Headband='#3d4a56')),
         (('fighter_mist', 'fighter_mist'), dict(BandTunic=B1, RainMantle=B2, CordBelt='#4a4038', StripeWrap=B1, Trouser='#4a5058', ShinTape='#50545c', Headband='#3d4a56'))]
if __name__ == '__main__': run('mist', dict(mist=(2048, 2048)), [paint_M], BM, LOOKS)
