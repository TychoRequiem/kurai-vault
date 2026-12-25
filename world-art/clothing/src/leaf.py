"""Leaf: forest greens, light cloth in layers. Women: Wrap Tunic, Petal Skirt, Bow Sash, Petal Sleeves. Men: Layered Vest, Split Tails. python leaf.py [paint] [glb] [look numbers]"""
from hq6 import *
def paint_L():
    B, c = paint('wrapt', 'leaf', 0, 0, 384, 110, K6, 201, True, 2.6); folds.add(c, 'toB', 0, .9, None, 0, 110); c.ripple(.35, 7, 3)
    [c.seam([(x, 0), (x, 110)], .7, .5, True, 1.3, True) for x in (32, 224)]; c.seam([(-2, 20), (64, 20)], .6, .5, True, 1.3); c.seam([(192, 20), (386, 20)], .6, .5, True, 1.3, True)
    inn = c.poly([(100, -4), (156, -4), (131, 40)], .3); c.layer(inn, LIN, .4, tint=0, shadow=.4); c.ripple(.5, 3, 2, inn); c.seam([(128, 0), (129, 36)], .4, .4, True, 0)
    ov = c.poly([(200, -4), (152, -4), (128, 36), (88, 112), (200, 112)], .3); c.layer(ov, GREY, 2.0, keep=1, shadow=.85, sr=3)
    pulls(c, 90, 84, 9, -100, 8, 78, 5, 2.3, 4.6, ov); pulls(c, 170, 4, 4, 60, 130, 34, 6, 1.5, 3.6, ov); pulls(c, 74, 84, 4, -110, -60, 50, 7, 1.7, 4., 1 - ov); pulls(c, 320, 92, 6, -170, -115, 50, 8, 1.8, 5); pulls(c, 320, 92, 6, -65, -10, 50, 9, 1.8, 5)
    for q in (.30, .52, .74): c.seam([(152 + 30 * q, 6 + 6 * q), (140 + 34 * q, 50), (100 + 70 * q, 104)], .5, .45, True, 1.2)
    patchsq(c, 320, 50)
    hemband(c, 98, 12, D2, 1); finish(B, .22)
    V, c = paint('layv', 'leaf', 0, 592, 384, 110, K6, 202, True, 2.4); folds.add(c, 'toA', 0, .8, None, 0, 110); c.ripple(.35, 7, 3); [c.seam([(x, 0), (x, 110)], .7, .5, True, 1.3, True) for x in (32, 224)]
    for y0, k in ((66, 0), (34, 1), (-6, 2)):                                       # three layers of leaf shaped cloth, the upper one on top
        for x0, x1, m0 in ((64 + 0, 124, 1), (132, 192, -1), (256, 320, 0), (320, 384, 0)):
            w = x1 - x0; mid = x0 + w * (.5 + .16 * m0); pts = [(x0 - (6 if m0 >= 0 else 0), y0), (x1 + (6 if m0 <= 0 and x1 in (192, 320, 384) else 0), y0), (x1 + (4 if x1 != 124 else 0), y0 + 26), (mid, y0 + 44), (x0 - (4 if x0 != 132 else 0), y0 + 26)]
            m = c.poly(pts, .3); c.layer(m, ('#b9b9b9', GREY, '#d4d4d4')[k], 1.8, keep=.7, shadow=.85, sr=3); c.hem(m, 1.6, .9); c.seam([(x0 + 1, y0 + 22), (mid, y0 + 39.5), (x1 - 1, y0 + 22)], .5, .45, True, 0); c.seam([(mid, y0 + 4), (mid, y0 + 38)], .4, .4, False); pulls(c, mid, y0 + 42, 5, -150, -30, 26, int(x0 + y0 + 90), 1.2, 3, m)
    pl = c.rect(121, -4, 135, 114); c.layer(pl, '#3b352c', 1.6, tint=0, shadow=.8); c.hem(pl, 1.3, .7)
    for y in (12, 30, 48, 66, 84): m = c.rect(113, y - 2.6, 143, y + 2.6, 1); c.layer(m, LEA, 1.4, tint=0, shadow=.7); c.hem(m, .9, .5); [rivet2d(c, x, y, 1.6, BRS) for x in (116, 140)]
    hemband(c, 100, 10, D2, 1, 1); finish(V, .25)
    S, c = paint('petal', 'leaf', 0, 1184, 176, 108, K6, 203, False, 2.6); c.ripple(.5, 16, 6)
    for x, sd in ((44, 1), (132, 2)): pulls(c, x, -8, 7, 62, 118, 112, sd, 2.4, 5.6); c.seam([(x, 4), (x + 1, 96)], .6, .5, True, 1.3, True); [c.seam([(x, y), (x + s * 26, y - 22)], .35, .4, False) for y in (46, 66, 86) for s in (1, -1)]
    e = [(x, 100 - 0 * x) for x in (-3, 180)]; m = c.rect(-9, 96, 190, 112); c.layer(m, LIN, 1.6, tint=0, shadow=.8); c.hem(m, 1.4, .8); c.seam([(0, 98.5), (176, 98.5)], .4, .4, True, 0); c.seam([(0, 104), (176, 104)], .4, .4, True, 0)
    for x in (-3, 171): m = c.rect(x, -3, x + 8, 97); c.layer(m, D2, 1.4, shadow=.6); c.hem(m, 1.2, .7)
    finish(S, .3, .8, 1.08, .84)
    S, c = paint('under', 'leaf', 0, 1776, 176, 84, 3.2, 204, False, 2.2, '#8e8e8e'); per = 176 / 11; f = (c.x / per) % 1; c.H += 3.0 * np.where(f < .8, f / .8, (1 - f) / .2); c.D *= 1 - .5 * np.exp(-((f - .9) / .07) ** 2); hemband(c, 76, 8, '#5d5d5d', 1, 1); finish(S, .35, .7)
    O, c = paint('obi', 'leaf', 964, 1184, 256, 42, 4.2, 205, True, 1.7); drapes(c, 6, 3, 6.4, 2.4, 3.6, 1.7, .45, 256); m = c.rect(-9, -3, 265, 5); c.layer(m, LIN, 1.4, tint=0, shadow=.7); c.hem(m, 1.1, .7); m = c.rect(-9, 36, 265, 46); c.layer(m, D2, 1.4, shadow=.7); c.hem(m, 1.1, .7); O.done(weave=.06, dirt=.1, sun=.2)
    L, c = paint('lap', 'leaf', 964, 1386, 176, 15, K6, 206, False, 1.2, '#4c4a3e'); c.layer(np.ones_like(c.H), '#40443a', 0, tint=0); c.ripple(.35, 2, 6); m = c.rect(-9, -3, 190, 3.6); c.layer(m, LIN, 1.3, tint=0, shadow=.6); c.hem(m, 1., .6); [c.seam([(0, y), (176, y)], .4, .4, True, 0) for y in (6, 13)]; L.done(weave=.05, dirt=.08, sun=.15)
    L = P['collar'] = Piece('leaf', 964, 1490, 200, 27, K6, 207, smooth=1.8); c = L.c; base(c, D2); c.ripple(.6, 3, 5); c.H += 1.6 * np.sin(np.pi * np.clip(c.y / 27, 0, 1)); trimline(c, -3, -3, 210, 5); c.seam([(0, 15), (200, 15)], .6, .5, True, 1.3, True); L.done(weave=.045, dirt=.08, sun=.2)
    I = P['collarin'] = Piece('leaf', 964, 1650, 200, 20, 2.9, 208, smooth=2); c = I.c; base(c, '#7a7a7a'); c.ripple(.9, 3, 5); I.done(weave=.04, dirt=0, shade=lerp(1., .6, c.y / c.h))
    A, c = paint('psl', 'leaf', 600, 1776, 256, 58, 3.7, 209, True, 2.2); c.ripple(.5, 8, 4); [pulls(c, 32 + 64 * i, 60, 6, -140, -40, 44, 20 + i, 1.8, 3.8) for i in range(4)]; c.seam([(-2, 6), (258, 6)], .7, .5, True, 1.4, True); m = c.rect(-9, 50, 265, 62); c.layer(m, LIN, 1.5, tint=0, shadow=.8); c.hem(m, 1.3, .8); c.seam([(-2, 53), (258, 53)], .4, .4, True, 0); finish(A, .12, .8); bits('leaf', 1562, 1660, 210, 600, 2004)
NECKV = dict(neck=(.93, .985))
PY = [0, 5, 12, 20, 28, 36, 45, 55, 65, 76, 87, 97, 99, 109.4]
def tunic():
    M = Mesh('WrapTunic', 'Torso'); bs = body3(M, 'wrapt', WAIST, PY); tops(M); lapel(M, bs, 'lap', 1, .40, .30, -.02, .19, .004, .035); lapel(M, bs, 'lap', -1, .40, -.62, .62, .21, .03, .055); return M.finish(56)
def bowsash():
    M = Mesh('BowSash', 'Torso'); ring(M, 'obi', -.42, .56, obi_o(0)); ring(M, 'cord', -.66, .085, obi_o(.085)); bow(M, 0, -.66, .74); pillow(M, P['knot'], A3(.0, -.70, -.79), (.17, .15, .09), np.eye(3), (4, 4), 1.); return M.finish(56)
def petals(s):
    M = leg('PetalSkirt', s); legcloth(M, s, 'under', [(0, .058), (.4, .085), (.75, .15), (1, .175)], 1.30, rows=7, gain=.5)
    h = lambda f: .66 + .34 * np.abs(np.sin(np.pi * np.clip(f * 2, 0, 2))) ** .7; legcloth(M, s, 'petal', [(0, .072), (.3, .115), (.7, .185), (1, .225)], 1.12, h, a=-.50, b=-.50, rows=9, gain=.6); return M.finish(60)
def petalsleeve():
    pt = lambda d: (lambda Q, y, t: Q + np.stack([0 * t, -d * np.clip((1.0 - np.mean(y)) / .8, 0, 1) ** 1.5 * np.abs(np.cos(np.pi * (t - .5))) , 0 * t], 1))
    return armcloth('PetalSleeve', 'psl', .92, [(0, .020), (.15, .040), (.6, .085), (1, .135)], pt(.10), two=('psl', .56, [(0, .030), (.2, .062), (.7, .125), (1, .175)], pt(.13)))
def layervest():
    M = Mesh('LayerVest', 'Torso'); body3(M, 'layv', PLAIN, [0, 5, 14, 24, 31, 38, 46, 56, 64, 72, 82, 92, 100, 101, 109.4]); tops(M, lift=.02); collar_(M, 1.30, 1.10, .565, .70, 150); return M.finish(56)
def tails(s):
    M = leg('LeafTail', s); legcloth(M, s, 'petal', [(0, .070), (.4, .10), (1, .17)], 1.25, lambda f: 1 - .30 * f * (1 - f) * 2 + .06 * np.sin(np.pi * f), rows=8, gain=.7, ks=(4, 15), u0=1); return M.finish(60)
BL = dict(WrapTunic=(tunic, 'leaf'), BowSash=(bowsash, 'leaf'), PetalSkirtR=(lambda: petals(1), 'leaf'), PetalSkirtL=(lambda: petals(-1), 'leaf'), PetalSleeve=(petalsleeve, 'leaf'), LayerVest=(layervest, 'leaf'), LeafTailR=(lambda: tails(1), 'leaf'), LeafTailL=(lambda: tails(-1), 'leaf'))
G1, G2, OL, DK = '#6f7f58', '#4f5f49', '#8a8a5e', '#4a4b46'
LOOKS = [(('fighter_leaf', 'guard'), dict(WrapTunic=G1, BowSash='#7a5c40', PetalSkirtR=G1, PetalSkirtL=G1, PetalSleeve=G1, Boots='#d9cdb0', ArmWrap='#d9cdb0', Headband='#4d5a4a')),
         (('fighter_leaf', 'fighter_leaf'), dict(LayerVest=G2, LeafTailR=G2, LeafTailL=G2, Sleeve='#8a8674', Trouser='#5c564a', Belt='#ffffff', Boots='#c7b998', ArmGuard='#5c6a48', Headband='#4d5a4a'))]
if __name__ == '__main__': run('leaf', dict(leaf=(2048, 2048)), [paint_L], BL, LOOKS)
