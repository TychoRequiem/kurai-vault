"""Leaf 44 in HD (44-hd.png): townsperson, everything for everyone. Sheets: v44 (wrap dress: body, hips, legs, sleeves, collar band), s44 (belt, apron with pocket and bow, split-toe socks, straw sandals). Under it: Calf Trousers of 2.
Parts: WrapDress (to the waist), DressHip, DressVeil, DressTailR/L (go with the legs), DressSleeveR/L; ClothBelt; LinenApron (hips), LinenFlapR/L (go with the legs), ApronBow; TabiR/L, StrawSoleR/L. Drawn: leaf44_shirt (linen, crossed collar).
Body, hips and legs of the dress read one painting (as the Long Coat of 6 and the skirt of 43), so nothing steps at the hip. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
S, B, KD = 'v44', 's44', 5.1; TOP = 1.02; V = lambda y: (TOP - y) * 64
HEMY = -.28; YB = -2 + HEMY          # hem of the dress on the leg; the same height counted on the torso
FLOOR = -1.055                        # height of the dark floor under the hips
CUT = -.50                            # here the upper body ends and the hip piece starts (under the belt)
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
DSK = [(-.40, .088), (-.62, .098), (-.82, .112), (-1.0, .135), (-1.40, .190), (YB, .300)]; O_ = lambda y: pk(DSK, y)
DP = [(1.02, .058, .060), (.72, .125, .100), (.42, .140, .100), (.05, .112, .088), (-.25, .095, .090), (-.50, .092, .092)]
XV = .47; WR = -.375                   # wrap: the band ends here, under the belt
def paint_v44():
    H = V(YB); J, c = split('drs', S, [(8, 8), (688, 8), (1368, 8)], 384, H, KD, 4801); c.ripple(.34, 9, 6); yb = V(CUT); r = np.random.default_rng(44)
    ov = c.poly([(196, -4), (150, -4), (128, 32), (100, 84), (100, 100), (117, 100), (117, H + 4), (196, H + 4)], .3); c.layer(ov, CLO, 1.1, keep=1, shadow=.6, sr=2.0)          # the left half lies over the right one
    for q in ((70, 44, 88, 58, 1.4), (186, 44, 168, 60, 1.4), (68, 74, 90, 82, 1.2), (188, 72, 160, 84, 1.4), (182, 86, 150, 90, 1.2), (260, 46, 286, 60, 1.4), (380, 46, 354, 60, 1.4), (262, 74, 292, 82, 1.2), (378, 74, 348, 82, 1.2)): crease(c, *q, 2.7, .11)
    for x in np.linspace(6, 384, 23, endpoint=False) + r.uniform(-4, 4, 23): c.fold((x, yb - 4), (x + r.uniform(-3, 3), yb - r.uniform(12, 19)), w=2.1, amp=.9 * r.uniform(.5, 1.2), taper=(.42, .05)); c.fold((x + 7, yb + 6), (x + 7 + r.uniform(-3, 3), yb + r.uniform(16, 32)), w=2.2, amp=.9 * r.uniform(.5, 1.2), taper=(.42, .05))          # held in by the belt
    for x, y0, y1, d, a in ((16, 26, 104, -4, 1.6), (46, 40, 110, 4, 1.4), (66, 24, 108, 2, 1.6), (88, 50, 112, 4, 1.4), (150, 44, 112, 3, 1.3), (176, 36, 110, -4, 1.5), (194, 22, 108, -2, 1.6), (212, 40, 110, -4, 1.4), (240, 26, 104, 4, 1.6), (264, 24, 110, 2, 1.6), (290, 44, 112, -3, 1.4), (350, 44, 112, 3, 1.4), (376, 24, 110, -2, 1.6)): c.fold((x, yb + y0), (x + d, yb + y1), bend=.03, w=2.8, amp=a, taper=(.10, .10))
    for x, d in ((72, 1), (184, -1), (270, 1), (370, -1)): m = c.poly([(x, yb + 46), (x + 9 * d, H + 4), (x - 2 * d, H + 4)], .5); c.shade(m, .82)          # long flat shadow, as drawn
    c.D *= 1 - .26 * np.exp(-((c.y - yb - 10) / 7) ** 2); y = H - 6.6; m = c.rect(-9, y, 393, H + 9); c.layer(m, CLO, 1.0, keep=.6, shadow=.6, sr=1.8); c.hem(m, 1.1, .7); ink(c, [(-2, y), (386, y)], .5, .45); stitches(c, [(-2, y), (386, y)], (1.6, 3.1))
    ink(c, [(117, 96), (117, H)], .5, .5); stitches(c, [(117, 96), (117, H)], (-2.2,)); seamline(c, [(320, 6), (320, H)], (1.8,), .5, .8, .45)          # edge of the wrap; seam in the middle of the back
    for x in (32, 224): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    fine(J, 1.04, .94)
    A, c = split('slv', S, [(18, 1112), (850, 1112)], 256, 67, 6.2, 4802, 2.3); c.ripple(.33, 8, 6)
    for x, y0, x1, y1, a in ((18, 14, 42, 28, 1.4), (76, 12, 96, 30, 1.6), (134, 16, 154, 34, 1.4), (166, 16, 190, 28, 1.4), (204, 12, 216, 34, 1.5), (236, 16, 246, 36, 1.4)): crease(c, x, y0, x1, y1, a, 2.6, .10)
    for x, y0, d, a in ((14, 34, 4, 1.4), (52, 30, -4, 1.4), (84, 34, 3, 1.5), (112, 30, -4, 1.4), (144, 34, 4, 1.3), (180, 32, -3, 1.4), (212, 34, 4, 1.4), (240, 30, -4, 1.3)): c.fold((x, y0), (x + d, 61), bend=.03, w=2.8, amp=a, taper=(.10, .06))
    seamline(c, [(-2, 5), (258, 5)], (1.6,)); seamline(c, [(160, 0), (160, 67)], (1.6,)); y = 60.2; m = c.rect(-9, y, 270, 80); c.layer(m, CLO, .9, keep=.6, shadow=.55); c.hem(m, 1.1, .7); ink(c, [(-2, y), (258, y)], .5, .42); stitches(c, [(-2, y), (258, y)], (1.6, 3.1)); fine(A, 1.05, .95)
    L, c = pnt('lap', S, 18, 1560, 200, 14, 6.2, 4803, smooth=1.3); c.ripple(.28, 3, 8); c.H += .7 * np.sin(np.pi * S01(c.y / 14)) ** .5; [stitches(c, [(0, y), (200, y)], (0,)) for y in (2.0, 12.0)]; fine(L, 1.06, 1.0)
    T, c = pnt('should', S, 1700, 1112, 42, 60, 3.0, 4804, smooth=2); c.ripple(.3, 7, 6); fine(T, 1.05, 1.05); lining(S, 1700, 1330, 4805, '#a09a98')
md = neckmod(1.0, .985); full = surf(DP, .040); low = lambda y: float(S01((-.34 - np.mean(y)) / .16)); bs = lambda t, y: lerp(full(t, y), O_(y) + 0 * np.asarray(t, float), low(y)); GN = lambda y: .425 + .425 * float(S01((np.mean(y) + .5) / .5))
FR = [.02, .5, .97, 1.03, 1.14, 1.30, 1.48, 1.66, 1.84, 2.0]; FL = [2.0001, 2.16, 2.34, 2.52, 2.70, 2.86, 2.97, 3.03, 3.5, 3.97, 4.0]; BK = [4.0, 4.03, 4.33, 4.67, 5.0, 5.33, 5.67, 5.97, 6.02]
def wrapdress():
    M = Mesh('WrapDress', 'Torso'); p = P['drs']; ys = [1.02, .90, .75, .60, .48, .32, .10, -.12, -.28, -.38, CUT]; vn = vneck(.48, .40); vl = lambda T_, y: vn(T_, y) - .0035 * (np.arange(len(T_)) == 0) * (y < .5)          # the halves overlap a hair below the neck: no specks
    for T, w in ((FR, vn), (FL, vl), (BK, None)): sheet(M, p, 1, .5, T, ys, arm_side(bs), TOP, w, GN, .04, tuck=(1, 0), mod=md)
    tops(M, x0=.36, x1=1.015, lift=-.004, z=.568); neckband(M, bs, 'lap', 1, .40, .40, .0, .20, -.004, .036); neckband(M, bs, 'lap', -1, .40, WR, XV, .20, .002, .028); return M.finish(56)
def dresship():
    M = Mesh('DressHip', 'Torso'); p = P['drs']
    for T in (FR, [1.9966] + FL[1:], BK): sheet(M, p, 1, .5, T, [CUT, -.62, -.80, -1.0], bs, TOP, None, GN, .034, 2, lp=P['lin'])
    return M.finish(56)
def dressveil():
    """dark layer that stays with the hips: closes the view when a leg swings"""
    M = Mesh('DressVeil', 'Torso'); T = [.02, .5, .97, 1.03, 1.5, 2., 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5., 5.5, 5.97, 6.02]; sheet(M, P['lin'], 1, .5, T, [-.90, -1.12, -1.32], lambda t, y: 0 * np.asarray(t, float) + O_(y) - .058, -.90, gain=0, uf=lambda t: 15 + 12 * np.sin(np.asarray(t) * 2), kv=.8)
    X_ = np.array([-1.06, -.5, 0, .5, 1.06]); q = P['lin']          # floor of the hips in the lining of the dress: under it the trousers' own floor caught the light in its weave (light dots)
    G = np.array([[(x, FLOOR, z) for x in X_] for z in (-.56, 0, .56)]); X, Y = q.uv(np.linspace(3, 27, 5), 0)[0], q.uv(0, np.array([4, 15, 26]))[1]; M.grid(G, X, Y, flip=np.cross(G[1, 0] - G[0, 0], G[1, 1] - G[0, 0])[1] > 0); return M.finish(54)
def tail_(M, left=False):
    """half of the skirt, from the middle of the back round the outside to the middle of the front; moves with its own leg. The left half reaches a little over the right one"""
    p = P['drs']; T = np.array([-.9999, -.67, -.33, -.03, .03, .34, .66, .97, 1.03, 1.26, 1.50, 1.75, 1.999]); ys = [1.012, 1.0, .76, .50, .24, -.02, HEMY + .02, HEMY]; off = lambda t, y: 0 * np.asarray(t, float) + (O_(y - 2) if np.mean(y) <= 1.0 else .035)
    k_ = lambda t: np.interp(np.asarray(t, float), [-1, -.33, -.03, .03, .34, .66, .97, 1.03, 1.26, 2.2], [-1, -.33, -.045, .045, .34, .66, .925, 1.075, 1.26, 2.2]); uf = (lambda t: 256 - k_(t) * 64) if left else (lambda t: k_(t) * 64 + (384 if np.min(t) < 0 else 0)); gn = lambda y: .425 + .2 * float(S01((1.0 - y) / .5)); kw = dict(th=.036, line=8, lp=P['lin'], v0=V(-1.0), med=MED(p))
    sheet(M, p, .5, .5, T[:5], ys, off, 1.0, None, gn, ends=(1, 0), uf=uf, **kw)
    if left:
        T2 = np.r_[T[4:], 2.17]; def_ = lambda Q, y, t: np.where((np.asarray(t) > 2.1)[:, None], np.stack([0 * t - .67, Q[:, 1], np.full(len(t), -(.5 + off(t, y)[0] + .014))], 1), Q)          # over the middle
        sheet(M, p, .5, .5, T2, ys, off, 1.0, None, gn, ends=(0, 1), uf=uf, mod=def_, **kw)
    else: sheet(M, p, .5, .5, T[4:], ys, off, 1.0, None, gn, ends=(0, 1), uf=uf, **kw)
DSL = [(1.0, .024), (.90, .050), (.60, .080), (.30, .112), (.10, .140), (.065, .150), (-.015, .160), (-.03, .146)]
dresssleeve = lambda M: capring(M, P['slv'], limb2(M, P['slv'], LT2, [1.0, .93, .80, .62, .44, .26, .085, .065, .02, -.018, -.03], limb_off(DSL, .45), 1.0, gain=lambda y: .85 * float(S01((1.0 - y) / .14)), line=4, lp=P['lin'], th=.036)[0])
BV = dict(WrapDress=(wrapdress, S), DressHip=(dresship, S), DressVeil=(dressveil, S), **two(S, 'DressTail', 'Leg', tail_, lambda M: tail_(M, True)), **two(S, 'DressSleeve', 'Arm', dresssleeve))
# ---------------------------------------------------------------- belt, apron, socks, sandals
AT, AH, AS = -.60, .16, .30; AL = .08          # AL: the halves end a little lower than the painting was made for (stretched), so a raised thigh shows a whole strip of linen, no lone points
#         # apron: top on the torso, hem on the leg, side edge (distance from the back edge of the body's side)
WA = 248; UA = lambda t: np.interp(np.asarray(t, float), [AS, .97, 1.03, 2.0, 2.97, 3.03, 4 - AS], [1, 42, 58, 124, 190, 206, WA - 1]); VA = lambda y: (AT - y) * 64; HA = VA(AH - 2); 
def straw(c, rows, k=5.2):
    """plaited straw, rows of crossing strands"""
    h = c.h / rows
    for i in range(rows):
        v = (c.y - i * h) / h; m = (v >= 0) * (v < 1); q = (c.x / k + v * (.9 if i % 2 else -.9)) % 1; e = np.minimum(q, 1 - q); c.H += m * (1.1 * np.sin(np.pi * q) ** .6 + .8 * np.sin(np.pi * np.clip(v, 0, 1)) ** .6); c.D *= 1 - m * (.48 * np.exp(-(e / .09) ** 2) + .42 * np.exp(-(np.minimum(v, 1 - v) / .08) ** 2)); c.D *= 1 + m * .10 * np.sin(2 * np.pi * 3 * q)
def paint_s44():
    r = np.random.default_rng(144); A, c = pnt('apr', B, 18, 18, WA, HA, 6.2, 4821, smooth=2.4); c.ripple(.34, 9, 6)
    for x in np.linspace(8, 242, 16) + r.uniform(-4, 4, 16): c.fold((x, 1), (x + (x - 124) * .05 + r.uniform(-2, 2), r.uniform(12, 26)), w=2.2, amp=1.1 * r.uniform(.6, 1.2), taper=(.42, .05))          # gathered under the belt
    for x, y0, d, a in ((24, 22, -4, 1.4), (62, 16, -3, 1.4), (108, 30, -2, 1.1), (146, 18, 3, 1.5), (174, 26, 5, 1.6), (222, 20, 4, 1.4)): c.fold((x, y0), (x + d, HA - 6), bend=.03, w=2.9, amp=a, taper=(.10, .12))
    m = c.poly([(154, 20), (145, 66), (140, 66)], .6); c.shade(m, .86); px, py = float(UA(1.37)), VA(-1.335); m = c.rect(px - 16.6, py - 14.5, px + 16.6, py + 16.4, 1.); c.D *= 1 - .42 * c.blur(m, .7); c.D *= 1 - .24 * np.exp(-((c.y - 3) / 5) ** 2)
    e = np.minimum(np.minimum(c.x, WA - c.x), HA - c.y); m = sstep(5.4, 5.0, e); c.layer(m, CLO, .9, keep=.7, shadow=.5, sr=1.7); c.D *= 1 - .34 * np.exp(-((e - 5.5) / .45) ** 2)
    for pts in ([(3.6, 0), (3.6, HA - 3.6), (WA - 3.6, HA - 3.6), (WA - 3.6, 0)],): stitches(c, pts, (0,))
    stitches(c, [(4, HA - 2.0), (WA - 4, HA - 2.0)], (0,)); fine(A, 1.05, .95, celshade=.28)
    K_, c = pnt('pkt', B, 1600, 18, 34, 36, 7, 4822, smooth=1.4); c.ripple(.28, 6, 5); m = c.rect(-3, -3, 40, 6.2); c.layer(m, CLO, .9, keep=.6, shadow=.55); c.hem(m, 1., .6); ink(c, [(-1, 6.2), (35, 6.2)], .45, .45); stitches(c, [(0, 4.8), (34, 4.8)], (0,)); stitches(c, [(2.2, 0), (2.2, 33.8), (31.8, 33.8), (31.8, 0)], (0,)); crease(c, 7, 30, 15, 22, .7, 2.2); fine(K_, 1.06, .98, celshade=.2)
    U_, c = pnt('blt', B, 18, 552, 384, 19, 5.1, 4823, True, 1.6); c.ripple(.28, 3, 11); c.H += .8 * np.sin(np.pi * S01(c.y / 19)) ** .5
    for x, y, d in ((70, 8, 22), (150, 11, 26), (250, 8, 24), (330, 12, 26)): c.fold((x, y), (x + d, y + r.uniform(-1, 1)), w=1.7, amp=.6, taper=(.2, .1))
    [stitches(c, [(-2, y), (386, y)], (0,)) for y in (2.7, 16.3)]; [seamline(c, [(x, 0), (x, 19)], (1.5,), .5, .6, .4) for x in (224,)]; fine(U_, 1.07, .93, celshade=.24)
    E, c = pnt('tie', B, 18, 680, 192, 7, 7.0, 4824, smooth=1.1); c.ripple(.25, 2, 9); c.H += .7 * np.sin(np.pi * S01(c.y / 7)) ** .5; [stitches(c, [(0, y), (192, y)], (0,)) for y in (1.4, 5.6)]; fine(E, 1.05, .95, celshade=.2)
    Q, c = pnt('knot', B, 1600, 300, 32, 32, 6.5, 4825, smooth=1.5); c.ripple(.5, 3, 8); c.H += 1.6 * np.sin(np.pi * S01(c.x / 32)) + 1.0 * np.sin(np.pi * S01(c.y / 32)); [c.fold((q, 16), (16 + (q - 16) * .1, 16 + s_ * 10), w=2.3, amp=1.2, taper=(.3, .1)) for q in (2, 30) for s_ in (1, -1)]; fine(Q, 1.06, .95, celshade=.25)
    G, c = pnt('hang', B, 1880, 18, 22, 66, 6.2, 4826, smooth=1.6); c.ripple(.4, 14, 5); [c.fold((x, -4), (x + d, y), w=2.3, amp=1.2, taper=(.45, .02), bend=.03) for x, d, y in ((7, -2, 40), (12, 1, 54), (16, 2, 36))]; y = 60.5; ink(c, [(-1, y), (23, y)], .45, .45); stitches(c, [(-1, 62.4), (23, 62.4)], (0,)); [stitches(c, [(x, 0), (x, 62)], (0,)) for x in (1.6, 20.4)]; fine(G, 1.05, .95)
    W, c = pnt('tab', B, 18, 760, 256, 28, 7.0, 4827, True, 1.7); c.ripple(.3, 5, 6); [crease(c, x, y, x + d, y + 6, 1.1, 2.1, .1) for x, y, d in ((76, 13, 16), (116, 13, -16), (20, 14, 18), (150, 15, 14), (210, 13, 16), (240, 17, -14))]; seamline(c, [(96, 0), (96, 28)], (1.5,), .5, .7, .42); seamline(c, [(-2, 4.6), (258, 4.6)], (-1.5,), .5, .5, .4); seamline(c, [(224, 0), (224, 28)], (1.5,), .5, .6, .4); fine(W, 1.04, .90, celshade=.28)
    Y, c = pnt('toe', B, 620, 1230, 48, 44, 6, 4828, smooth=1.7); c.ripple(.3, 5, 6); crease(c, 8, 12, 22, 9, .8, 2.1); crease(c, 40, 12, 27, 9, .8, 2.1); fine(Y, 1.04, .92, celshade=.24)
    Z, c = pnt('sol', B, 18, 985, 256, 11, 7.6, 4829, True, 1., '#ab9b7a', 0); straw(c, 2); Z.done(weave=0, dirt=.14, wear=.5, rough=.88, relief=1.2, pad=12)
    X, c = pnt('trd', B, 18, 1100, 80, 104, 4.2, 4830, False, 1., '#a39372', 0); straw(c, 13, 6.2); e = np.abs(c.x - 40); c.D *= 1 - .30 * np.exp(-((e - 33) / 1.0) ** 2); X.done(weave=0, dirt=.16, wear=.5, rough=.9, relief=1.2, pad=8)
    N, c = pnt('thg', B, 420, 1100, 90, 8, 8, 4831, smooth=1.); c.H += 1.4 * np.sin(np.pi * S01(c.y / 8)); c.ripple(.25, 2, 5); [stitches(c, [(0, y), (90, y)], (0,), h=.2) for y in (4,)]; fine(N, 1.05, .95, celshade=.15)
    lining(B, 420, 1230, 4832, '#8c8a86')
BLT = [(-.360, .097), (-.372, .112), (-.50, .117), (-.628, .112), (-.640, .097)]          # tight round the waist, so a lifted apron half passes wholly over it
TW = [.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97, 4.0, 4.03, 4.65, 5.35, 5.97, 6.02]
BLW = [(-.358, .108), (-.372, .150), (-.50, .160), (-.628, .150), (-.642, .108)]          # wider belt for other clothes (vest hems, belt loops); the dress takes it off, the tight one lies inside it
def clothbelt(name='ClothBelt', BLT=BLT):
    M = Mesh(name, 'Torso'); sheet(M, P['blt'], 1, .5, TW, [y for y, _ in BLT], lambda t, y: pk(BLT, y) + .003 * np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2), -.36, gain=.5, kv=19 / (.28 * 64), tuck=(1, 1)); return M.finish(56)
# KuraiSeam44 2026-12-25: hip part and halves of the apron follow ONE surface (AF in front, AR at the sides). Below the hip joint the hip part is a round shell about the axis of the legs (radius .5 + AF(-1)): the top of a half lies
# just inside it and comes out of it at the same spot in every pose, so there is no loose hem at the join. Near the join both have the same painting, the same columns and the same normals.
AF = lambda y: float(np.interp(-np.mean(y), [.60, .625, .66, .76, 1.0, 1.1, 1.2, 1.4, 1.92], [.097, .110, .148, .162, .183, .191, .210, .258, .305]))
AR = lambda y: float(np.interp(-np.mean(y), [.60, .625, .66, .76, 1.0, 1.2, 1.4, 1.92], [.097, .110, .148, .162, .183, .192, .236, .300]))
TA = [AS, .56, .82, .97, 1.03, 1.26, 1.5, 1.75, 2.0]; AX = .5 + AF(-1.0); PHI = np.radians([4, 8, 20, 36, 52]); DIP = .30; RAD = lambda a: float(np.interp(a, PHI, [1, 1, 1.047, 1.07, .98]))          # a little wider lower down: the dark veil of the dress stays inside
YT = lambda t: np.interp(np.asarray(t, float), [AS, .56, .82, .97], [.80, .90, .98, 1.0])          # upper edge of a half
fold_ = lambda t: np.minimum(np.asarray(t, float), 4 - np.asarray(t, float))
def onesurface(M, dy, lo, hi, skip=0):
    """same normals on both sides of the join: slope of the one surface instead of that of the hidden edges. dy = from this limb to the torso"""
    V, N = M.V, M.N; y = V[:, 1] + dy
    for i in range(len(V)):
        if not lo < y[i] < hi: continue
        fr = N[i, 2] < -.45 and V[i, 2] < -.5; sd = abs(N[i, 0]) > .45 and N[i, 0] * V[i, 0] > 0 and abs(V[i, 0] + (dy and .5 * np.sign(V[i, 0]))) > 1.0
        if not (fr or sd) or -V[i, 2] - .5 > AF(y[i]) + .010: continue
        g = AF if fr else AR; k = (g(y[i] - .05) - g(y[i] + .05)) / .10; h = np.hypot(N[i, 0], N[i, 2]); q = np.array([N[i, 0] / h, k, N[i, 2] / h]); N[i] = q / np.linalg.norm(q)
    return M
def linenapron():
    M = Mesh('LinenApron', 'Torso'); up = [AT, -.625, -.66, -.76, -.88, -1.0]; ys = up + [-1.0 - AX * a for a in PHI]; T = TA + [4 - t for t in TA[-2::-1]]; ph = lambda y: max(0., (-1.0 - y) / AX)
    z0 = lambda t: np.where(fold_(t) < 1, .5 - fold_(t), -AX); drop = lambda t, a: np.maximum(-z0(t) * RAD(a) * np.sin(a), DIP * a / PHI[-1] * (fold_(t) < 1.0))
    def yf(t, y):          # height for the painting: below the join it runs back up, so the shadow painted for the pocket does not show on the shell
        a = ph(y); d = drop(t, a); q = -1.0 - AX * PHI[1]; return np.where(fold_(t) < .9, -1.0 - d, np.where(-1.0 - d < q, q + .8 * (q + 1.0 + d), -1.0 - d)) if a else np.full(len(t), y, float)
    def rnd_(Q, y, t):
        a = ph(y)
        if not a: return Q
        Q = Q.copy(); Q[:, 1] = -1.0 - drop(t, a); f = Q[:, 2] < 0; Q[f, 2] *= np.cos(a) * RAD(a); return Q
    sheet(M, P['apr'], 1, .5, T, ys, lambda t, y: np.where(fold_(t) < 1.0, AR(max(y, -1.0)), AF(max(y, -1.0))), AT, gain=lambda y: float(np.interp(y, [-.95, -.72], [.04, .42])), th=.016, line=5, lp=P['lin'], ends=(1, 1), uf=UA, yf=yf, mod=rnd_)
    return onesurface(M.finish(54), 0, -1.17, -.80)
def flap_(M, left=False):
    p = P['apr']; T = TA[:-1] + [1.999] + ([2.04] if left else []); ys = [1.03, 1.02, 1.0, .955, .915, .76, .58, .36, AL + .02, AL]          # the upper edge rolls inwards over the edge of the skirt: a thigh that pushes forward shows one round piece of linen
    def yf(t, y): b = YT(t); return b - (1.0 - y) if y > .91 else lerp(b - .085, .58, .45) if y > .7 else np.full(len(t), y, float)
    def off(t, y):
        yy = yf(t, y) - 2; a = np.array([AR(v) if q < 1.0 else AF(v) for q, v in zip(t, yy)]); return a * 0 + .02 if y > 1.025 else a * 0 + .105 if y > 1.01 else np.array([O_(v) + .017 for v in yy]) if y > .99 else a - .010 if y > .95 else a
    over = lambda Q, y, t: np.where((np.asarray(t) > 2.03)[:, None], np.stack([0 * t - .54, Q[:, 1], np.full(len(t), -(.5 + off(t, y)[0 if len(t) < 2 else -2] - .012))], 1), Q); uf = lambda t: UA(4 - np.asarray(t, float) if left else t)
    kv = (HA - VA(-1.07)) / ((.93 - AL) * 64); sheet(M, p, .5, .5, T, ys, off, 1.0, None, lambda y: .04 + .30 * float(S01((.70 - y) / .5)), .024, 10, ends=(1, 1), uf=uf, mod=over if left else None, v0=VA(-1.07) - .07 * 64 * kv, kv=kv, med=MED(p), lp=P['lin'], yf=yf)
    if not left:
        y = .655; o = AF(y - 2) + .5; a = np.degrees(np.arctan((AF(.44 - 2) - AF(.87 - 2)) / .43)); pillow(M, P['pkt'], A3(.13, y, -o + .004), (.48, .47, .022), rot_x(a), (4, 4), .3, edge=.9)          # the pocket lies on the leg, so it does not bend over the hip
def apronbow():
    """the ties run up from the apron to a small flat bow ON the belt: there no leg comes in the poses of the game (it hung below the belt)"""
    M = Mesh('ApronBow', 'Torso'); m = lambda t: 2 + np.abs(((np.asarray(t, float) - 5) * 64 / 188 + 1) % 2 - 1) * 188; up = lambda t: .205 * S01((.5 - np.abs(np.asarray(t, float) - 5) / 2) / .5)
    sheet(M, P['tie'], 1, .5, [3.55, 3.97, 4.0, 4.03, 4.3, 4.65, 5.0, 5.35, 5.7, 5.97, 6.03, 6.45], [-.622, -.634, -.68, -.722, -.734], lambda t, y: 0 * np.asarray(t, float) + .130 + pk([(-.622, .016), (-.634, .038), (-.68, .044), (-.722, .038), (-.734, .014)], y), -.622, gain=.4, uf=m, kv=7 / (.112 * 64), tuck=(1, 1), ends=(1, 1), yf=lambda t, y: y + up(t))
    k = P['knot']; z = .5 + .152; y0 = -.475
    for s in (1, -1): pillow(M, k, A3(s * .195, y0 + .014, z), (.365, .240, .064), rot_y(180) @ rot_z(-12 * s), (5, 5), .5, edge=.55, bend=.0)
    pillow(M, k, A3(0, y0, z + .012), (.115, .150, .084), rot_y(180), (4, 4), .4); h = P['hang']; q = np.linspace(0, 1, 5); u = np.array([0, 5, 11, 17, 22.])
    for x0, L, w, lean, dz in ((-.045, .235, .105, -.085, .0), (.045, .205, .10, .085, .008)):          # two short ends, flat on the belt
        y = y0 - .03 - L * q; w_ = w * (1 + .2 * q); G = np.stack([np.stack([x0 + (i - 2) / 4 * w_ + lean * q, y, z + .006 + dz + h.rel(np.full(5, u[i]), q * 66) * .5], 1) for i in range(5)], 1); X, Y = h.uv(u, 0)[0], h.uv(0, q * 66)[1]; M.grid(G, X, Y, flip=True); M.grid(G - [0, 0, .016], X, Y, flip=False)
    return M.finish(56)
# foot: closed sock with the big toe apart
BOT, EX = -.872, .55; TPI = ([-.42, -.54, -.62, -.69, -.725], [-.600, -.655, -.705, -.765, -.835])          # instep: z, height
def loft(M, p, zs, tops_, xa, xb, slant=0.):
    a = np.linspace(0, np.pi, 9); G = []
    for i, (z, t) in enumerate(zip(zs, tops_)):
        x0, x1 = xa(z), xb(z); c, w = (x0 + x1) / 2, (x1 - x0) / 2; k = .55 if i == len(zs) - 1 else 1.; X = c + w * (.86 if k < 1 else 1) * np.sign(np.cos(a)) * np.abs(np.cos(a)) ** EX; Y_ = BOT + (t - BOT) * np.sin(a).clip(0) ** EX; G.append(np.stack([X, Y_, z + slant * (X - xa(z)) / (x1 - x0)], 1))
    G.append(np.stack([lerp(G[-1][:, 0], G[-1][:, 0].mean(), .75), np.full(9, BOT + .02), G[-1][:, 2] - .012], 1)); G = np.array(G); u = np.linspace(2, p.w - 2, 9); v = np.linspace(2, p.h - 2, len(G)); X, Y = p.uv(u, 0)[0], p.uv(0, v)[1]; n = np.cross(G[1, 4] - G[0, 4], G[0, 5] - G[0, 4]); M.grid(G, X, Y, flip=np.cross(G[1, 4] - G[0, 4], G[1, 5] - G[0, 4])[1] < 0)
def tabi(M):
    sheet(M, P['tab'], .5, .5, LQ, [-.48, -.492, -.56, -.66, -.78, -.90], limb_off([(-.48, .040), (-.492, .050), (-.60, .050), (-.70, .056), (-.90, .062)], .75), -.48, gain=.8, tuck=(1, 0), kv=28 / (.42 * 64)); p = P['toe']
    loft(M, p, *TPI, lambda z: -.52 + .20 * (-.42 - z), lambda z: .53 - .24 * (-.42 - z))
    loft(M, p, [-.60, -.70, -.78, -.835, -.862], [-.735, -.762, -.785, -.812, -.842], lambda z: -.455, lambda z: -.125); loft(M, p, [-.60, -.70, -.78, -.835, -.862], [-.735, -.765, -.790, -.815, -.845], lambda z: -.090, lambda z: .445, .10)
def inst(x, z):
    t = np.interp(-z, [-q for q in TPI[0]], TPI[1]); x0, x1 = -.52 + .20 * (-.42 - z), .53 - .24 * (-.42 - z); q = min(1., abs((x - (x0 + x1) / 2) / ((x1 - x0) / 2))); return BOT + (t - BOT) * (1 - q ** (2 / EX)) ** (EX / 2)
def strawsole(M):
    """same sole as the present sandals (sandal2), in straw, with a strap from between the toes"""
    fr = lambda t: np.where((t % 4 > 1) & (t % 4 < 2), np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)), 0.); so = lambda t, o: rnd(t, o, .8) + .335 * fr(t) ** .30 * (o > .02); G = []; sole = P['sol']
    for y, o in ((-.862, .080), (-.872, .096), (-.925, .100), (-.934, .094), (-.990, .098), (-1.010, .080)): x, z = outline(LT, .5, .5, so(LT, o)); G.append(np.stack([x, 0 * x + y, z], 1))
    face(M, G, sole.uv(LT * U, 0)[0], sole.uv(0, np.array([.3, .9, 5.0, 5.8, 10.0, 10.8]))[1], 'c'); soleflat(M, G[-1], P['trd'], -1); soleflat(M, G[0], P['trd'], 1)
    from hq5 import ribbon
    for q in (1, -1):
        W, N = [(-.107, BOT + .03, -.775), (-.107, -.775, -.755)], [(0, .3, -1), (0, .5, -1)]
        for k in (0, .22, .45, .70, .92): x = lerp(-.107, q * .47, k); z = lerp(-.715, -.590, k); W.append((x, inst(x, z) + .020, z)); N.append((q * .5 * k ** 3, 1, -.6))
        W += [(q * .575, -.752, -.530), (q * .592, -.770, -.40), (q * .595, -.862, -.20)]; N += [(q * .8, .4, -.5), (q, .1, 0), (q, 0, 0)]; N = np.array(N, float); ribbon(M, P['thg'], np.array(W), N / np.linalg.norm(N, axis=1, keepdims=True), .050)
BS = dict(ClothBelt=(clothbelt, B), ClothBeltWide=(lambda: clothbelt('ClothBeltWide', BLW), B), LinenApron=(linenapron, B), **{k: ((lambda f=f: onesurface(f(), -2, -1.32, -1.03)), B) for k, (f, _) in two(B, 'LinenFlap', 'Leg', flap_, lambda M: flap_(M, True)).items()}, ApronBow=(apronbow, B), **two(B, 'Tabi', 'Leg', tabi), **two(B, 'StrawSole', 'Leg', strawsole))
def shirt44(t, l):
    """linen undershirt with a crossed collar: a narrow edge shows in the neck of the dress"""
    hole = t.poly([(108, -9), (152, -9), (131, 13)], .3); m = t.rect(-9, -9, 400, 140) * (1 - hole); t.layer(m, '#e2e2e2', 0); t.ripple(.5, 9, 6, m)
    [crease(t, *q) for q in ((68, 44, 92, 62, 1.5, 2.6), (188, 44, 164, 62, 1.5, 2.6), (76, 96, 104, 88, 1.3, 2.5), (180, 94, 152, 102, 1.3, 2.5), (262, 50, 290, 66, 1.5, 2.6), (378, 50, 350, 66, 1.5, 2.6))]
    for pts in ([(99, -3), (124, 21)], [(161, -3), (113, 44)]): d, _, _ = t.dist(pts); t.D *= 1 - .34 * np.exp(-(d / .6) ** 2) * m
    m = l.rect(-9, -9, 270, 58); l.layer(m, '#e2e2e2', 0); l.ripple(.5, 9, 6, m); l.seam([(-2, 54), (258, 54)], .5, .5, True, 1.4)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf44', shirt44, None)
    if 'low' not in sys.argv: run('leaf44hd', {S: (2048, 2048)}, [paint_v44], BV, [])
    SETS.clear()
    if 'top' not in sys.argv: run('leaf44low', {B: (2048, 2048)}, [paint_s44], BS, [])
