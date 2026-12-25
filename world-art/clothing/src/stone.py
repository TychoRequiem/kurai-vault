"""Stone: heavy ochre and brown cloth, one-sided coats, thick padding. Women: Ridge Coat (one side over a quilted vest) + skirt. Men: Boulder Coat + pad. Both: Knee Pad Trousers. python stone.py [paint] [glb] [look numbers]"""
from hq6 import *
OCH, RST, PEA = '#8a6634', '#5c3527', '#3a302a'
def cushions(c, m, x0, x1, y0, y1, nx, ny, amp=2.6, off=.5):
    """thick padding: stitched in diamonds (nx must be whole for a piece that goes round)"""
    p, q = (c.x - x0) / (x1 - x0) * nx, (c.y - y0) / (y1 - y0) * ny; u, v = p + q * .5, p - q * .5; a, b = np.abs(np.sin(np.pi * u)), np.abs(np.sin(np.pi * v)); h = (a * b) ** .42; c.H += amp * h * m; c.D *= 1 - .42 * m * np.exp(-(np.minimum(a, b) / .16) ** 2)
def paint_T():
    B, c = paint('ridge', 'stone', 0, 0, 384, 110, K6, 501, True, 2.3, '#8f8a84'); c.layer(np.ones_like(c.H), PEA, 0, tint=0); cushions(c, np.ones_like(c.H), 128, 256, 0, 110, 5, 6)
    trim(c, [(196, -4), (196, 114)], 7, RST, lines=1); r = c.poly([(-10, -4), (150, -4), (140, 34), (152, 72), (160, 112), (-10, 112)], .3) + c.poly([(296, -4), (394, -4), (394, 112), (318, 112), (310, 60)], .3); r = np.clip(r, 0, 1); c.layer(r, GREY, 3.0, keep=0, shadow=.95, sr=4)      # the coat covers the right half
    folds.add(c, 'toB', 0, .9, r, 0, 110); c.ripple(.4, 8, 3, r); pulls(c, 96, 96, 9, -150, -20, 74, 5, 2.2, 5.2, r); pulls(c, 80, 6, 4, 50, 110, 36, 6, 1.6, 4, r); c.seam([(32, 0), (32, 110)], .8, .5, True, 1.4, True)
    trim(c, [(150, -6), (140, 34), (152, 72), (160, 114)], 15, OCH, 5, 2.2, lines=2); trim(c, [(296, -6), (310, 60), (318, 114)], 10, OCH, -3, 2., lines=1); [(c.layer(q, LEA, 1.8, tint=0, shadow=.8), c.hem(q, 1, .6), rivet2d(c, 176, y, 2, BRS), rivet2d(c, 150, y - 1, 1.6, BRS)) for y in (54, 78) for q in (c.rect(144, y - 4, 182, y + 4, 1.5),)]
    hemband(c, 100, 10, PEA, 0, 1); finish(B, .3, 1., 1.12, .84, .06)
    V, c = paint('boul', 'stone', 0, 592, 384, 110, K6, 502, True, 2.3); cushions(c, np.ones_like(c.H), 0, 384, 14, 100, 14, 5, 3.2); c.ripple(.4, 4, 4); sides(c, 110, (32, 224))
    y_ = c.rect(-9, -4, 393, 15); c.layer(y_, D2, 2.2, shadow=.8); c.hem(y_, 1.6, .9); c.seam([(-2, 12), (386, 12)], .5, .45, True, 0)
    ov = c.poly([(62, 8), (160, 8), (146, 112), (62, 112)], .3); c.layer(ov * 1., GREY, 1.2, keep=1, shadow=.95, sr=3.4); trim(c, [(160, 6), (146, 114)], 11, RST, 3, 2.2, lines=2)
    for y in (28, 52, 76): q = c.poly([(120, y - 4), (166, y - 6), (170, y), (166, y + 6), (120, y + 4)], .25); c.layer(q, LEA, 2., tint=0, shadow=.85); c.hem(q, 1.1, .7); [rivet2d(c, x, y, 1.9, BRS) for x in (126, 162)]; c.seam([(130, y), (158, y)], .4, .4, True, 0)
    patchsq(c, 320, 50, 64, 58, '#cecece'); hemband(c, 100, 10, PEA, 0, 1); finish(V, .3, .8, 1.12, .84, .06)
    S, c = paint('rskirt', 'stone', 0, 1184, 176, 108, K6, 503, False, 2.5); folds.add(c, 'tA', 0, .5, None, 0, 108) if os.path.exists(folds.D + '/tA.npz') and False else None; c.ripple(.5, 16, 6); hemfolds(c, 90, 86, 6, 7, 2.4, 6); [c.seam([(x, 0), (x, 86)], .7, .5, True, 1.4, True) for x in (60, 120)]
    m = c.rect(-9, 84, 190, 112); c.layer(m, D2, 2.4, shadow=.9, sr=3); cushions(c, m, 0, 176, 84, 110, 9, 2, 1.8); trim(c, [(-9, 84), (190, 84)], 5, OCH, th=1.8, lines=1); [(c.layer(m, OCH, 2., tint=0, shadow=.8), c.hem(m, 1.4, .8), c.seam([(x, 0), (x, 110)], .4, .4, True, 0)) for m, x in ((c.rect(-3, -3, 9, 112), 6), (c.rect(167, -3, 180, 112), 170))]; finish(S, .45, .9, 1.06, .82, .06)
    L, c = paint('knee', 'stone', 978, 1184, 256, 106, 4, 504, True, 2.4); folds.add(c, 'lgB', 0, 1.0, None, 0, 100); c.ripple(.4, 8, 3); hemfolds(c, 92, 26, 11, 6, 1.9, 4); [c.seam([(x, 0), (x, 92)], .8, .5, True, 1.4, True) for x in (32, 160)]
    m = c.rect(66, 38, 126, 76, 5); c.layer(m, '#8f8a84', 2.4, shadow=.9, sr=3); cushions(c, m, 66, 126, 38, 76, 3, 3, 2.2, 0); c.hem(m, 1.6, .9); trim(c, [(66, 38), (126, 38), (126, 76), (66, 76), (66, 38)], 3, RST, th=1.6, lines=0); m = c.rect(-9, 90, 265, 112); c.layer(m, PEA, 1.8, tint=0, shadow=.8); c.hem(m, 1.4, .8); [trim(c, [(-9, y), (265, y)], 3.4, LEA, th=1.4, lines=0) for y in (94, 101)]; finish(L, .45, .9, 1.1, .84, .06)
    A, c = paint('padsl', 'stone', 978, 1616, 144, 9, 3.6, 505, True, 1.); c.H += np.sin(c.y); A.done()
    small('stone', 510, OCH, RST, '#cfcfcf')
    P['knit'] = P['collar']
def paint_pad():
    A, c = paint('pads', 'stone', 0, 0, 256, 78, 4, 520, True, 2.0); cushions(c, np.ones_like(c.H), 0, 256, 4, 70, 9, 5, 3.0); c.ripple(.4, 4, 4); trim(c, [(-9, 5), (265, 5)], 8, OCH, th=1.8, lines=1); hemband(c, 68, 10, RST, 0, 1); finish(A, .2, .8, 1.12, .84, .06)
def ridge():
    M = Mesh('RidgeCoat', 'Torso'); bs = body3(M, 'ridge', [(1.02, .09, .09), (.6, .145, .11), (.2, .135, .10), (-.3, .085, .08), (-1.1, .13, .13)], [0, 5, 12, 20, 29, 38, 48, 58, 68, 79, 90, 98, 101, 109.4]); tops(M, (1,), x1=1.10, lift=.035); tops(M, (-1,), lift=-.01)
    lapel(M, bs, 'lap', 1, .42, -.60, -.42, .27, .045, .07, .10); lapel(M, bs, 'lap', -1, .42, .40, -.05, .22, .01, .05, .06); return M.finish(56)
def boulder():
    M = Mesh('BoulderCoat', 'Torso'); body3(M, 'boul', [(1.02, .10, .10), (.4, .155, .135), (-.4, .145, .130), (-1.1, .150, .145)], [0, 5, 13, 16, 22, 28, 36, 44, 52, 60, 68, 76, 84, 92, 100, 109.4]); tops(M, x1=1.08, lift=.04); n = 25; p = P['obi']; a = np.linspace(0, 2 * np.pi, n); f = (1 - np.cos(a)) / 2; x = a / 2 / np.pi * 288; G = []; vv = np.linspace(1, 33, 7)
    for v, q in zip(vv, np.radians([170, 125, 85, 45, 5, -40, -85])): e = p.rel(x, np.full(n, v)) * 1.; r = .665 + (.12 + e) * np.cos(q); G.append(np.stack([np.sin(a) * r * 1.06, 1.17 - .07 * f + (.19 + e) * np.sin(q), np.cos(a) * r], 1))
    M.grid(G, p.uv(np.abs((x / 142 + 1) % 2 - 1) * 142 + 1, 0)[0], p.uv(0, vv)[1]); return M.finish(56)
def rskirt(s): return coatskirt('RidgeSkirt', s, 'rskirt', 1.55 if s > 0 else 1.05, [(0, .07), (.35, .105), (.75, .165), (1, .19)], (0, 15) if s > 0 else (3, 15), (lambda f: 1 - .10 * (1 - f)) if s > 0 else (lambda f: .82 + .18 * f))
def bouldertail(s): return coatskirt('BoulderTail', s, 'rskirt', 1.02, [(0, .075), (.4, .12), (1, .19)], (2, 15), lambda f: .9 + .1 * f)
def ropebelt(): M = Mesh('RopeBelt', 'Torso'); ring(M, 'obi', -.45, .48, obi_o(0)); [ring(M, 'cord', y, h, obi_o(o)) for y, h, o in ((-.56, .12, .085), (-.70, .12, .085))]; pillow(M, P['knot'], A3(-.45, -.70, -.82), (.24, .30, .15), rot_z(8), (5, 5), 1.); hang(M, -.52, -.80, .70, .15, .79, -1, -.05); hang(M, -.38, -.80, .55, .15, .81, -1, .05); return M.finish(56)
def padsleeve(): return armcloth('PadArm', 'pads', 1.22, [(0, .05), (.2, .085), (.6, .095), (.9, .10), (1, .085)], gain=.9, inner=.5)
BT = dict(RidgeCoat=(ridge, 'stone'), RidgeSkirtR=(lambda: rskirt(1), 'stone'), RidgeSkirtL=(lambda: rskirt(-1), 'stone'), RopeBelt=(ropebelt, 'stone'), BoulderCoat=(boulder, 'stone'), BoulderTailR=(lambda: bouldertail(1), 'stone'), BoulderTailL=(lambda: bouldertail(-1), 'stone'),
    KneeLeg=(lambda: legskin('KneeLeg', 'knee', [(-.655, .05), (-.44, .085), (-.40, .085), (-.2, .085), (.1, .085), (.4, .055), (1.0, .020)]), 'stone'))
O1, O2, O3 = '#9a7448', '#7c5c42', '#6b5a48'
LOOKS = [(('fighter_stone', 'guard'), dict(RidgeCoat=O1, RidgeSkirtR=O1, RidgeSkirtL=O1, RopeBelt='#5a4030', Sleeve='#7a6a58', Boots='#a08c6c', ArmWrap='#b9a88a', Headband='#4e3b30')),
         (('fighter_stone', 'fighter_stone'), dict(BoulderCoat=O2, BoulderTailR=O2, BoulderTailL=O2, RopeBelt='#4e3b30', Sleeve='#8a7458', KneeLeg=O3, Sandal='#4a4038', ArmGuard='#6e5a48', Headband='#4e3b30'))]
if __name__ == '__main__': run('stone', dict(stone=(2048, 2048)), [paint_T], BT, LOOKS)
