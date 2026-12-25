"""Sand 11 in HD (11-hd.png): large drape over the right shoulder, knotted at the left hip, hanging below the knee over the right leg; under it a black ribbed sleeveless shirt with a high collar. Sheet v11 (the lower part is free for the accessories).
Parts: RibShirt; ShoulderDrape (still part on the torso, with the band round the left side and the knot), DrapeFront and DrapeBack (moved by bones: skirt_11.py). Trousers, bandages and sandals come from the shared Sand pieces.
Drape: ONE painting in two strips (front, back), each from the middle of the right side to the middle of the left side; w = 0 right side, 32 right corner, 96 middle, 160 left corner. The still part ends in a fold that hangs over the hinge: that hides the join. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from scipy.interpolate import PchipInterpolator
S, KD = 'v11', 4.5; TOP = 1.045; V = lambda y: (TOP - y) * 64
YJ, YP, YB, YO = -.62, -.595, -2.24, -1.93          # hinge; top edge of the panels (hidden behind the fold); lowest point at the inner edge; hem at the outside
pk = lambda q, y: np.interp(-np.asarray(y, float), [-a for a, _ in q], [b for _, b in q])
OQ = [(-.55, .082), (-.80, .100), (-1.0, .118), (-1.4, .150), (-1.9, .194), (YB, .228)]; O_ = lambda y: pk(OQ, y)          # panels: distance from the body
XE = [(1.02, .43), (.80, .30), (.50, .07), (.20, -.20), (-.05, -.46), (-.25, -.68), (-.36, -.77), (-.62, -.74), (-.80, -.69), (-1.2, -.52), (-1.7, -.29), (YB, -.10)]
_e = PchipInterpolator([-a for a, _ in XE], [b for _, b in XE]); X_ = lambda y: _e(-np.asarray(y, float)); W_ = lambda y: 64 * (1.5 - X_(y))          # inner edge of the drape: x, and the same in the painting
HB = lambda w: YO + (YB - YO) * S01((np.asarray(w, float) - 32) / (W_(YB) - 32)) ** 1.15          # slanted hem
KX, KY = -.755, -.435          # knot
YE = lambda w: -.632 - .070 * S01((132 - np.asarray(w, float)) / 100) - .010 * np.sin(np.asarray(w, float) / 9.5)          # lower edge of the still part: a loose fold that droops from the knot to the right hip and hides the hinge
def calm(c, k=.12):
    """the coarse noise of the shared finish shows as clouds on a light colour: only the fine grain stays (as in Sand 7)"""
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def dash(c, d, q, m):
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def turned(c, e, q, m, wd=5.4):
    """turned edge with a row of stitches, e = distance inside the edge"""
    k = sstep(wd, wd - .4, e) * m; c.layer(k, CLO, .9, keep=.7, shadow=.5, sr=1.7); c.D *= 1 - .32 * np.exp(-((e - wd - .1) / .45) ** 2) * m; dash(c, e - wd + 1.5, q, m)
# ---------------------------------------------------------------- paint
def paint_v11():
    H = V(YB); J, c = split('drp', S, [(18, 10), (926, 10)], 384, H, KD, 11001, 2.6); c.ripple(.07, 10, 7); w = np.where(c.x < 192, c.x, 384 - c.x); y = TOP - c.y / 64; slope = np.gradient(W_(y[:, 0]), c.y[:, 0])[:, None]; e = (W_(y) - w) / np.sqrt(1 + slope ** 2); up = sstep(-.62, -.56, y)
    F = lambda a, b, bend, wd, amp, tp=(.08, .06), side=(0, 1): [c.fold((q(a[0]), V(a[1])), (q(b[0]), V(b[1])), bend=bend * s, w=wd, amp=amp, taper=tp, skew=2.0 if s > 0 else 2.0) for i, (q, s) in enumerate(((lambda u: u, 1), (lambda u: 384 - u, -1))) if i in side]
    # pleats that run with the edge and close up towards the knot
    for o, a, y0, y1 in ((8.5, 1.5, 1.1, -.42), (17, 1.7, 1.1, -.30), (27, 1.4, 1.1, .10)):
        d = e - o * np.interp(-y, [-1.02, .05, .36], [1., .72, .30]); m = sstep(y1, y1 + .25, y) * up; c.H += a * m * np.where(d < 0, np.exp(-(d / 5.0) ** 2), np.exp(-(d / 1.1) ** 2)); c.D *= 1 - .30 * np.exp(-((d - .9) / .7) ** 2) * m
    m = sstep(3.4, 0, np.abs(e - 2.2)) * up; c.H += 1.2 * m          # rolled edge
    # large folds: from the shoulder and the right side to the knot
    F((44, .74), (139, -.27), .10, 5.2, 2.7); F((34, .28), (139, -.36), .10, 5.4, 2.7); F((12, -.10), (138, -.44), .07, 4.8, 2.4); F((60, .10), (132, -.26), .07, 3.6, 1.5); F((6, .50), (40, .22), .10, 3.4, 1.3)
    # below the fold: from the knot down over the leg
    F((141, -.60), (112, -1.42), -.05, 4.6, 2.4, (.10, .04)); F((136, -.58), (78, -1.72), -.06, 5.4, 2.6, (.10, .04)); F((128, -.56), (44, -1.30), -.07, 4.8, 2.2, (.10, .04)); F((70, -1.30), (56, -1.98), .02, 4.2, 1.7, (.06, .20)); F((18, -.80), (12, -1.78), .02, 4.0, 1.5, (.06, .10), (0,)); F((22, -.95), (14, -1.70), .02, 4.2, 1.5, (.06, .10), (1,))
    for q, s in ((lambda u: u, 1), (lambda u: 384 - u, -1)): m = c.poly([(q(116), V(-1.05)), (q(96), H + 4), (q(84), H + 4)], .8); c.shade(m, .92)
    # the still part ends in a fold; soft shadow of it on the panel
    t = (YE(w) - y) * 64; c.D *= 1 - .30 * np.exp(-(np.clip(t, 0, 99) / 3.4) ** 2) * sstep(-1.0, .5, t); c.H += .9 * np.exp(-((t + 3.4) / 2.4) ** 2)
    # everything runs together at the knot
    k = np.exp(-(((w - 64 * (1.5 - KX)) / 15) ** 2 + ((y - KY) * 64 / 14) ** 2)); c.D *= 1 - .20 * k
    # bound armhole, sewn edges of the hanging part, hem
    for x, d in ((32, 1), (352, -1)): a = c.poly([(x - d, -4), (x + 3.4 * d, -4), (x + 3.4 * d, V(.34)), (x - d, V(.26))], .25); c.layer(a, CLO, .8, keep=.7, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.4 * d, 0), (x + 3.4 * d, V(.34)), (x - d, V(.26))], .4, .34); stitches(c, [(x + 2.2 * d, 0), (x + 2.2 * d, V(.36))], (0,))
    low = sstep(-.70, -.80, y); turned(c, e, c.y, low); turned(c, w - .6, c.y, sstep(-.95, -1.05, y), 4.6); h = (y - HB(w)) * 64 * .96; turned(c, h, c.x, sstep(-1.45, -1.55, y), 6.2)
    calm(c); fine(J, 1.03, .97, celshade=.17, dirt=.015, wear=.35)
    # band round the left side: the ends of the cloth, pleated towards the knot
    B, c = pnt('band', S, 18, 1690, 104, 25, KD, 11002, smooth=1.8); c.ripple(.08, 5, 9); T_ = c.x / 64 + 2.7; yt, yb = (-.24 - YT(T_)) * 64, (-.24 - YL(T_)) * 64; q = (c.y - yt) / (yb - yt)
    for p_, a in ((.26, 1.6), (.52, 1.9), (.76, 1.5)): d = (q - p_ - .04 * np.sin(c.x / 16 + p_ * 9)) * 21; c.H += a * np.where(d < 0, np.exp(-(d / 3.6) ** 2), np.exp(-(d / 1.0) ** 2)); c.D *= 1 - .30 * np.exp(-((d - .9) / .7) ** 2)
    c.D *= 1 - .25 * sstep(10, 0, c.x); calm(c); fine(B, 1.04, .98, celshade=.22, dirt=.015, wear=.3)
    N, c = pnt('knot', S, 1840, 330, 32, 34, 5.6, 11003, smooth=1.3); c.H += 1.6 * np.sin(np.pi * S01(c.x / 32)) ** .7
    for a, b, bd, am in (((2, 25), (30, 14), -.10, 2.0), ((2, 17), (29, 6), -.10, 1.8), ((4, 32), (31, 23), -.08, 1.7)): c.fold(a, b, bend=bd, w=2.9, amp=am, taper=(.3, .3))
    calm(c); fine(N, 1.05, .95, celshade=.24, dirt=.02, wear=.3)
    L, c = pnt('loop', S, 1840, 540, 40, 18, 4.5, 11004, smooth=1.2); c.H += .9 * np.sin(np.pi * S01(c.y / 18)) ** .6; [c.fold((-2, q), (42, q + .6), w=1.7, amp=1.1, taper=(.3, .3)) for q in (6.5, 12)]; calm(c); fine(L, 1.05, .98, celshade=.2, dirt=.02, wear=.3)
    T, c = pnt('should', S, 1840, 8, 42, 60, 4.0, 11005, smooth=2.2); c.ripple(.08, 9, 6)
    for x, a in ((9.5, 1.6), (18.5, 1.7), (28.5, 1.3)): d = c.x - x - .8 * np.sin(c.y / 11); c.H += a * np.where(d < 0, np.exp(-(d / 4.6) ** 2), np.exp(-(d / 1.1) ** 2)); c.D *= 1 - .28 * np.exp(-((d - .9) / .7) ** 2)
    stitches(c, [(39.4, 0), (39.4, 60)], (0,)); ink(c, [(37.6, 0), (37.6, 60)], .45, .34); calm(c); fine(T, 1.04, 1.04, celshade=.2, dirt=.01); lining(S, 1840, 640, 11006, '#8f8b84')
    # ribbed shirt
    rib = lambda c, x, n, a=.42: (lambda q: (setattr(c, 'H', c.H + a * (q - .5)), setattr(c, 'D', c.D * (1 - .22 * (1 - q) ** 2))))(.5 + .5 * np.cos(2 * np.pi * x / n))
    h = V(-.50); R_, c = pnt('rib', S, 18, 1010, 384, h, 4.4, 11007, True, 2.4); c.ripple(.16, 10, 6)
    for q in ((40, V(.30), 66, V(.12), 1.3), (152, V(.30), 126, V(.12), 1.3), (150, V(-.06), 122, V(-.18), 1.2), (42, V(-.06), 70, V(-.18), 1.2), (232, V(.34), 258, V(.16), 1.3), (344, V(.34), 318, V(.16), 1.3), (232, V(-.05), 262, V(-.17), 1.2)): crease(c, q[0] + 32, q[1], q[2] + 32, *q[3:], 3.0, .11)
    rib(c, c.x, 3.2)
    for x, d in ((64, 1), (192, -1), (256, 1), (384, -1)): a = c.poly([(x - d, -4), (x + 3.4 * d, -4), (x + 3.4 * d, V(.34)), (x - d, V(.26))], .25); c.layer(a, CLO, .8, keep=.1, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.4 * d, 0), (x + 3.4 * d, V(.34)), (x - d, V(.26))], .4, .34); stitches(c, [(x + 2.0 * d, 0), (x + 2.0 * d, V(.36))], (0,))
    fine(R_, 1.04, .96, twill=.010, celshade=.24, dirt=.02, wear=.35)
    C, c = pnt('collar', S, 700, 1690, 200, 29, 4.5, 11008, smooth=1.6); rib(c, c.x, 2.5, .40); c.H += 1.3 * np.sin(np.pi * S01(c.y / 13)) ** .7 * (c.y < 13); d = c.y - 13.2; c.D *= 1 - .38 * np.exp(-(d / .8) ** 2); fine(C, 1.06, .96, twill=.01, celshade=.16, dirt=.02)
    I, c = pnt('collarin', S, 700, 1850, 200, 20, 3.2, 11009, smooth=2, col='#b4b0a8'); rib(c, c.x, 2.5, .3); fine(I, 1., .66, twill=0, celshade=.1)
    U_, c = pnt('shsh', S, 1840, 750, 42, 60, 3.0, 11010, smooth=2); rib(c, c.x, 3.2); stitches(c, [(39.4, 0), (39.4, 60)], (0,)); ink(c, [(37.6, 0), (37.6, 60)], .45, .34); fine(U_, 1.05, 1.05, twill=.01, dirt=.02)
# ---------------------------------------------------------------- shapes
YT = lambda t: np.interp(np.asarray(t, float), [2.70, 3.0, 3.5, 4.0, 4.32], [-.325, -.30, -.27, -.25, -.24]); YL = lambda t: np.interp(np.asarray(t, float), [2.70, 3.0, 3.5, 4.0, 4.32], [-.55, -.575, -.60, -.615, -.62])
DR = [(1.02, .112, .112), (.72, .126, .116), (.42, .126, .106), (.05, .112, .098), (-.25, .104, .096), (-.45, .104, .100)]; body = surf(DR, .05); ROLL = [(-.44, .100), (-.52, .110), (-.575, .116), (-.610, .108), (-.632, .078), (-.65, .064)]
SID = [(1.0, .046), (.62, .056), (.2, .062), (-.3, .080), (-.50, .102)]          # beside the right arm
def drape(t, y):
    y = float(np.mean(y)); k = float(S01((-.26 - y) / .18)); a = np.where(side6(np.asarray(t, float) % 6), pk(SID, y), body(t, max(y, -.45))); return lerp(a, float(pk(ROLL, y)) + 0 * a, k)
def shoulder_(M, s_, prof, X, H_, y0, qs):
    """smooth piece over the shoulder, from front to back"""
    W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in qs:
        G = []
        for x, h in zip(X, H_): o = lambda b: float(prof(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), 1.0)[0]) + .5 - .05 * (x > .99); f, b = o(0), o(1); G.append([(x * q, y0 + y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((-.055, -f + .040), (-.014, -f + .006), (0, -f + .075), (.008, 0), (0, b - .075), (-.014, b - .006), (-.055, b - .040)))])
        G = np.array(G); a, b = s_.uv(np.repeat((S01((X - X[1]) / (X[-2] - X[1])) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a, b, (0, 1, 0))
def shoulderdrape():
    M = Mesh('ShoulderDrape', 'Torso'); p = P['drp']; T = np.r_[.5, .97, np.linspace(1.03, 2.03, 10)]; te = lambda y: 2 - float(X_(y)); ys = [1.041, .93, .80, .64, .47, .30, .13, -.04, -.18, -.30, -.41, -.50, -.575, -.612, -.634, -.65]
    w_ = lambda T, y: np.where(T < 1.03, T, 1.03 + (T - 1.03) * (te(y) - 1.03)); gn = lambda y: .95 * float(S01((np.mean(y) + .64) / .12))
    for b in (0, 1):
        yd = lambda t, y: y + (YE(np.minimum((np.asarray(t, float) - .5) * 64, 384 - (np.asarray(t, float) - .5) * 64)) + .640) * S01((-.36 - y) / .2)          # rows bend down to the drooping edge
        sheet(M, p, 1, .5, T, ys, drape, TOP, (lambda T, y: 7 - w_(T, y)) if b else w_, gn, .040, ends=(0, 1), yf=yd, uf=lambda t: 64 * (np.asarray(t, float) - .5), med=MED(p)); sheet(M, p, 1, .5, T[[0, 1, 2, 5, 8, 11]], [-.52, -.66, -.76], lambda t, y: 0 * np.asarray(t, float) + float(np.interp(-np.mean(y), [.52, .66, .76], [.058, .056, .040])), TOP, (lambda T, y: 7 - w_(T, y)) if b else w_, 0, uf=lambda t: 64 * (np.asarray(t, float) - .5))          # second sheet: cloth behind the join when a panel swings out
    X = np.array([.405, .425, .50, .60, .70, .80, .90, .965, 1.000, 1.014]); H_ = np.array([-.040, 0, .010, .005, .012, .010, .010, .003, -.012, -.072]); shoulder_(M, P['should'], drape, X, H_, 1.052, (1,))
    q = P['band']; T2 = [2.70, 2.84, 2.97, 3.03, 3.27, 3.5, 3.73, 3.97, 4.03, 4.17, 4.32]; sn = lambda y: np.sin(np.pi * S01(-np.mean(y)))
    sheet(M, q, 1, .5, T2, [0, -.08, -.26, -.45, -.62, -.80, -.94, -1.0], lambda t, y: np.interp(np.asarray(t, float), [2.7, 2.97, 3.5, 4.0, 4.32], [.050, .060, .054, .060, .052]) + .030 * sn(y) ** .6, -.24, gain=.8, th=.03, tuck=(1, 1), yf=lambda t, y: YT(t) + (YT(t) - YL(t)) * y, uf=lambda t: np.clip((np.asarray(t, float) - 2.7) * 64, .5, 103.5), med=float(np.median(q.S)) / U)
    pillow(M, P['knot'], A3(KX, KY, -.575), (.27, .30, .115), rot_z(-14), (6, 6), 1., edge=.50); base_ = A3(KX, KY, -.572); lp = P['loop']
    for an, dx, L_, D_, wd, th in ((28, -.045, .150, .115, .075, .040), (-24, .020, .178, .150, .085, .046)):          # two turns of the cloth over each other, the second one on top
        k = np.radians(np.linspace(-84, 84, 8)); e = A3(-np.sin(np.radians(an)), np.cos(np.radians(an)), 0); sd = np.cross(e, A3(0, 0, -1.)); f = np.radians(np.linspace(-105, 105, 7)); G = []
        for q in k: n = e * np.sin(q) * .8 + A3(0, 0, -np.cos(q)); n /= np.linalg.norm(n); c_ = base_ + A3(dx, 0, 0) + e * L_ * np.sin(q) + A3(0, 0, -D_ * np.cos(q)); w = .72 + .28 * np.cos(q); G.append([c_ + sd * wd * w * np.sin(g) + n * th * np.cos(g) for g in f])
        G = np.array(G); X, Y = lp.uv(np.repeat(np.linspace(1, 39, 8)[:, None], 7, 1), np.repeat(np.linspace(.5, 17.5, 7)[None], 8, 0)); face(M, G, X, Y, (0, 0, -1))
    return M.finish(58)
def panel_(name, back):
    """hanging part of the drape: outside, folded edge and inside are one closed skin. Bones: skirt_11.py"""
    M = Mesh(name, 'Torso'); p = P['drp']; T = np.r_[.5, .74, .97, np.linspace(1.03, 2.03, 8)]; te = lambda y: 2 - float(X_(y)); w_ = lambda T, y: np.where(T < 1.03, T, 1.03 + (T - 1.03) * (te(y) - 1.03)); wt = lambda t: (7 - t if back else t); wu = lambda t: 64 * (wt(np.asarray(t, float)) - .5)          # wu = w of the painting, 0 at the right side, also for the back
    PY = np.r_[YP, -.66, -.78, np.linspace(-.94, YB + .02, 8), YB]; yf = lambda t, y: YP + (y - YP) * (HB(wu(t)) - YP) / (YB - YP)
    sheet(M, p, 1, .5, T, PY, lambda t, y: O_(yf(t, y)) + .004 + .010 * (not back) + .038 * (wu(t) < 32) * S01((-.62 - yf(t, y)) / .22), TOP, lambda T, y: wt(w_(T, y)), lambda y: .85 * float(S01((YP - np.mean(y)) / .14)), .030, 12, ends=(1, 1), uf=lambda t: 64 * (np.asarray(t, float) - .5), med=MED(p), lp=P['lin'], yf=yf); return M.finish(56)
SH = [(1.02, .054, .054), (.72, .066, .058), (.42, .066, .052), (.05, .052, .044), (-.25, .042, .038), (-.50, .040, .036)]; sb = surf(SH, .022)
def shirt_(t, y):
    y = float(np.mean(y)); a = np.where(side6(np.asarray(t, float) % 6), .018, np.minimum(sb(t, y), .030 + .06 * np.abs(np.sin(np.pi * (np.asarray(t, float) - 1))) ** .6 + .05 * (np.abs(np.asarray(t, float) % 3 - 2) < .5))); return lerp(a, .020 + 0 * a, float(S01((-.22 - y) / .18)))
def ribshirt():
    M = Mesh('RibShirt', 'Torso'); p = P['rib']; T = [.02, .5, .97, 1.03, 1.2, 1.45, 1.72, 2.0, 2.28, 2.55, 2.8, 2.97, 3.03, 3.5, 3.97, 4.03, 4.25, 4.6, 5.0, 5.4, 5.75, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [1.02, .90, .72, .48, .22, -.02, -.22, -.40, -.49], shirt_, TOP, None, .6, tuck=(1, 0), mod=neckmod(1.012, 1.012), med=MED(p))
    X = np.array([.150, .175, .36, .54, .72, .88, .960, 1.000, 1.012]); shoulder_(M, P['shsh'], shirt_, X, np.array([-.03, 0, .003, .005, .006, .005, .001, -.010, -.040]), 1.022, (1, -1))
    c, ci = P['collar'], P['collarin']; n = 25; q = np.array([0, .07, .24, .44, .50, .75, 1.]); cu = np.linspace(.5, 199.5, n); a = np.linspace(-np.pi, np.pi, n); top = 1.255 - .070 * ((1 - np.cos(a)) / 2) ** 1.4          # a = 0 at the back
    rg = lambda k, d, dy=0: np.stack([np.sin(a) * (lerp(.655, .600, k ** .8) - d), lerp(top + dy, .90, k), np.cos(a) * (lerp(.650, .592, k ** .8) - d)], 1); blg = np.array([.006, .018, .026, .014, 0, 0, 0]); O = [rg(k, -b) for k, b in zip(q, blg)]; I = [rg(k, .042) for k in (0, .4, 1.)]
    X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 29)[1]); M.grid([O[0], rg(0, .018, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + np.array([0, .4, 1.]) * 18)[1], flip=True); return M.finish(56)
B11 = dict(RibShirt=(ribshirt, S), ShoulderDrape=(shoulderdrape, S), DrapeFront=(lambda: panel_('DrapeFront', 0), S), DrapeBack=(lambda: panel_('DrapeBack', 1), S))
if __name__ == '__main__':
    ms = run('sand11', {S: (2048, 2048)}, [paint_v11], B11, [])
    import skirt_11; skirt_11.write(ms, S)
