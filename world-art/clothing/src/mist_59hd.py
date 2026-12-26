"""Mist 59 in HD (59-hd.png): townsperson, boatman. Everything for everyone. Sheet v59.
Jacket: BoatJacket (crossed front, band round the neck, to the hinge at y -.50), BoatJacketFront and BoatJacketBack (short skirt of the jacket, moved by bones; the front lies over the back at the side), BoatSleeveR/L (wide, to the elbow).
Sash, a separate item: BoatSash (two turns of cloth and the knot), BoatSashEnds (the two broad hanging ends, one part, on the SAME bone places as BoatJacketFront, so both move as one).
RollLegR/L: straight trousers rolled up in a thick cuff below the knee. StrawThongR/L: straw sandal with an indigo strap and ankle tie, over the shared SandFoot.
Shared: SandGatherHip, SandFootR/L (sandshared). Drawn: mist59_shirt (V stays bare skin), mist59_pants.
Built with the parts of Mist 56 (crossed neck, collar band), Mist 18 (front over back at the side, join, sash) and Sand 8 (hanging end)."""
from hd import *
from scipy.interpolate import PchipInterpolator
import sand_shared as SS
S, KV = 'v59', 4.5; TOP = 1.02; V = lambda y: (TOP - y) * 64
JAC, SASH, TRO = '#3f4a66', '#a2acba', '#758296'
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
YJ, HEM, STEP = -.50, -1.24, .37
TA, TB = .40, 3.40; WS = 3.2 * 64          # each strip runs .1 past the middle of both sides
APEX, WIDE = .50, .355; NK = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (.98 - APEX)) ** .95
FX = lambda x: 64 * (2 - np.asarray(x, float) - TA); BX = lambda x: 64 * (5 + np.asarray(x, float) - TB)          # x on the body -> across the painting
CX_ = PchipInterpolator([-1.4, HEM, -.62, -.40, -.10, .08, .28, APEX], [.79, .79, .775, .76, .69, .56, .31, 0.])          # edge of the upper front; the wearer's left lies on top
BU = .235 * 64; YS = -.03; HS = (1 - YS) * 64          # band; end of the sleeve
OQ = [(-.40, .088), (YJ, .118), (-.70, .150), (-.90, .172), (HEM, .206), (-1.6, .235)]; O_ = lambda y: pk(OQ, y)          # distance of the jacket from the body, front and back, from the hip down
SQ = [(1.0, .010), (.42, .012), (.10, .036), (-.34, .058), (YJ, .070), (-.62, .080), (-.85, .108), (HEM, .160)]; SD = lambda y: pk(SQ, y)          # the sides
WT, WB = -.035, -.415; WH = (WT - WB) * 64          # sash
YE = -.22; UE = .78 * 64; HE = (YE + 1.58) * 64          # hanging ends: top (under the knot), size of the painting
XI = [(YE, .005), (-.42, .045), (-.62, .080), (-1.0, .120), (-1.6, .150)]; XO = [(YE, .150), (-.42, .350), (-.62, .475), (-1.0, .615), (-1.6, .750)]          # inner and outer edge
EHEM = lambda x: np.interp(x, [.14, .74], [-1.56, -1.39])
LEG = [(1.0, .028), (.80, .036), (.50, .058), (.22, .086), (.06, .092), (-.02, .080)]; CUF = [(.115, .084), (.098, .126), (.055, .150), (-.040, .154), (-.084, .134), (-.100, .084)]; YL = -.02
# ---------------------------------------------------------------- paint
def calm(c, k=.40):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def softfold(c, x, v0, v1, d, a, w=3.0):
    q = S01((c.y - v0) / (v1 - v0)); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def dash(c, d, q, m):
    g = np.exp(-(d / .36) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def turned(c, e, w, q, m=1., st=1.6):
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.0, keep=.6, shadow=.58, sr=1.8); c.D *= 1 - .42 * np.exp(-((e - w - .1) / .48) ** 2) * m; dash(c, e - w + st, q, m)
def line_(c, pts, plus):
    from scipy.spatial import cKDTree
    A = np.array(pts, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(A, axis=0).T))]; s = np.arange(0, L[-1], .12); d, i = cKDTree(np.stack([np.interp(s, L, A[:, k]) for k in (0, 1)], 1)).query(np.stack([c.x.ravel(), c.y.ravel()], 1), distance_upper_bound=34); d = np.minimum(d, 34).reshape(c.x.shape); return np.where(plus, d, -d), s[np.minimum(i, len(s) - 1)].reshape(c.x.shape)
def band(c, e, q, m):
    """band along the crossed edge, same cloth"""
    k = sstep(-.25, .25, e) * sstep(BU + .22, BU - .22, e) * m; c.layer(k, CLO, 1.4, keep=.35, shadow=.66, sr=2.2); c.D *= 1 - .50 * np.exp(-((e - BU - .3) / .55) ** 2) * m; [dash(c, e - a, q, k) for a in (1.7, BU - 1.7)]
FIN = dict(celshade=.32, dirt=.015, wear=.42)
def paint_jacket():
    H = V(HEM); y_ = lambda c: TOP - c.y / 64
    F, c = pnt('cfr', S, 18, 8, WS, H, KV, 5901, smooth=2.4); c.ripple(.10, 9, 6); y = y_(c); below = sstep(V(YJ) - 2, V(YJ) + 2, c.y)          # 38.4 / 166.4 = corners, 102.4 = middle
    turned(c, H - c.y, 6.2, c.x); [turned(c, e, 4.4, c.y, below) for e in (c.x, WS - c.x)]; [seamline(c, [(x, V(.26)), (x, V(YJ))], (o,), .5, .8, .42) for x, o in ((6.6, -1.6), (WS - 6.6, 1.6))]
    ed = lambda s_: [(float(FX(s_ * NK(y))), V(y)) for y in np.linspace(1.05, APEX, 11)]
    e, q = line_(c, ed(1) + [(float(FX(-.20)), V(APEX - .24))], c.x < np.where(y > APEX, FX(NK(y)), FX(0) + (APEX - y) * 53)); band(c, e, q, sstep(V(.18), V(.22), c.y) * sstep(FX(0) + 16, FX(0) + 12, c.x))          # lower front
    low = np.r_[np.linspace(APEX, -.62, 40), np.linspace(-.72, -1.38, 12)]; P_ = ed(-1) + [(float(FX(CX_(a))), V(a)) for a in low[1:]]; e, q = line_(c, P_, c.x > np.where(y > APEX, FX(-NK(y)), FX(CX_(np.clip(y, -1.4, APEX))))); on_ = sstep(-.25, .25, e)
    c.layer(on_ * sstep(FX(0) + 60, FX(0) + 30, c.x), CLO, 1.4, keep=0., shadow=.75, sr=2.6)
    for a in ((44, V(.42), 60, V(.28), 1.4), (161, V(.44), 137, V(.29), 1.5), (160, V(.18), 140, V(.09), 1.1)): crease(c, *a, 2.8, .11)
    for x, y0, y1, d, a in ((72, .22, -.06, 6, .9), (112, .16, -.08, -3, 1.1), (136, .20, -.08, -5, 1.3), (154, .12, -.10, -4, 1.1), (70, -.40, HEM + .06, -3, 1.1), (108, -.46, HEM + .10, 3, 1.2), (132, -.40, HEM + .05, 5, 1.5), (154, -.42, HEM + .06, 4, 1.4), (184, -.55, HEM + .06, 3, 1.1)): softfold(c, x, V(y0), V(y1), d, a, 3.1)
    for x, y0, d in ((126, -.44, 1), (76, -.44, -1)): m = c.poly([(x, V(y0)), (x + 8 * d, H + 4), (x - 2 * d, H + 4)], .6); c.shade(m, .87)          # long flat shadows, as in the drawing
    c.D *= 1 - .48 * np.exp(-((e + .3) / .55) ** 2); band(c, e, q, 1.); turned(c, H - c.y, 6.2, c.x, on_ * sstep(BU + .5, BU, e)); calm(c); fine(F, 1.05, .97, **FIN)
    B, c = pnt('cbk', S, 972, 8, WS, H, KV, 5902, smooth=2.4); c.ripple(.10, 9, 6); x_ = lambda x: float(BX(x)); below = sstep(V(YJ) - 2, V(YJ) + 2, c.y)
    turned(c, H - c.y, 6.2, c.x); [turned(c, e, 4.4, c.y, below) for e in (c.x, WS - c.x)]; [seamline(c, [(x, V(.26)), (x, V(YJ))], (o,), .5, .8, .42) for x, o in ((6.6, -1.6), (WS - 6.6, 1.6))]
    for s_ in (1, -1): [crease(c, x_(s_ * a), V(y0), x_(s_ * b), V(y1), k, 3.0, .11 * -s_) for a, y0, b, y1, k in ((.92, .44, .54, .28, 1.4), (.90, .10, .50, -.01, 1.2), (.62, .02, .20, -.06, .9))]
    for x, y0, y1, d, a in ((-.80, -.42, HEM + .06, -4, 1.4), (-.42, -.46, HEM + .10, -2, 1.1), (.36, -.44, HEM + .08, 2, 1.2), (.80, -.42, HEM + .06, 4, 1.4)): softfold(c, x_(x), V(y0), V(y1), d, a, 3.1)
    for x, y0, d in ((-.52, -.44, -1), (.56, -.44, 1)): m = c.poly([(x_(x), V(y0)), (x_(x) + 8 * d, H + 4), (x_(x) - 2 * d, H + 4)], .6); c.shade(m, .88)
    calm(c); fine(B, 1.05, .97, **FIN)          # no seam in the middle: the drawing has a plain back
    # sleeve, half way round: 0 = inside, 32-96 = front (and back), 128 = outside
    A, c = pnt('slv', S, 18, 690, 128, HS, KV, 5903, smooth=2.4); c.ripple(.14, 9, 6)
    for a in ((24, 16, 52, 34, 1.5), (104, 12, 84, 28, 1.3), (34, 34, 46, 58, 1.4), (86, 30, 80, 58, 1.2), (110, 34, 114, 58, 1.2), (62, 40, 60, 60, 1.0)): crease(c, *a, 2.9, .07)
    m = c.poly([(40, 26), (58, HS + 4), (44, HS + 4)], .6); c.shade(m, .86); m = c.poly([(100, 28), (110, HS + 4), (101, HS + 4)], .6); c.shade(m, .90)
    seamline(c, [(127.6, 0), (127.6, HS)], (), .5, .7, .4); turned(c, HS - c.y, 6.6, c.x); calm(c); fine(A, 1.05, .97, **FIN)
    T, c = pnt('cap', S, 1240, 690, 76, 76, 4.0, 5904, smooth=2.4); c.ripple(.2, 8, 7); calm(c); fine(T, 1.04, 1.04, **FIN)          # top of sleeve and trouser leg, at the scale of the rest
    T, c = pnt('should', S, 1570, 690, 42, 60, 3.6, 5905, smooth=2); c.ripple(.2, 7, 6); calm(c); fine(T, 1.05, 1.05, **FIN); lining(S, 1750, 690, 5906, '#8a8582')
    L, c = pnt('collar', S, 590, 1290, 200, BU, 3.2, 5907, smooth=1.5); c.ripple(.2, 4, 9); c.H += .7 * np.sin(np.pi * S01(c.y / BU)) ** .8; [dash(c, e - 1.7, c.x, 1.) for e in (c.y, BU - c.y)]; calm(c); fine(L, 1.06, .98, celshade=.2, wear=.4)
    I, c = pnt('collarin', S, 590, 1366, 200, 20, 3.2, 5908, smooth=2, col='#a8a4a2'); c.ripple(.4, 3, 7); fine(I, .95, .62, twill=0, celshade=.15)
LFIN = dict(twill=.026, celshade=.20, dirt=.01, wear=.16)          # light cloth
def endline(s_):
    """outline of a hanging end in its painting (|x| * 64, down from YE)"""
    ys = np.linspace(YE, -1.6, 24); L = lambda q: [(pk(q, y) * 64, (YE - y) * 64) for y in ys]; h = [(x * 64, (YE - (EHEM(x) + s_)) * 64) for x in np.linspace(.13, .77, 9)]
    a = [p for p in L(XI) if p[1] < np.interp(p[0], *zip(*h))]; b = [p for p in L(XO) if p[1] < np.interp(p[0], *zip(*h))]; lo, hi = a[-1][0], b[-1][0]; return [(a[0][0], -20)] + a + [p for p in h if lo < p[0] < hi] + b[::-1] + [(b[0][0], -20)]
def paint_sash():
    W, c = pnt('sah', S, 18, 1024, 384, WH, 5.0, 5911, True, 1.7); c.ripple(.10, 4, 12); u = c.x; j = WH * .50 + 1.3 * np.sin(u / 384 * 2 * np.pi * 2 + .6)          # two turns: the upper one lies over the lower one
    k = sstep(j + .25, j - .25, c.y); c.layer(k, CLO, 1.5, keep=.4, shadow=.72, sr=2.0); c.D *= 1 - .50 * np.exp(-((c.y - j - .3) / .6) ** 2)
    for y0, y1 in ((0, .46), (.54, 1.)): v = S01((c.y / WH - y0) / (y1 - y0)); c.H += .8 * np.sin(np.pi * v) ** .6
    for x, y, d, v, a in ((112, .20, 28, .34, 1.3), (108, .10, 40, .14, 1.0), (108, .72, 32, .60, 1.2), (110, .88, 44, .84, 1.0), (144, .20, 60 - 44, .34, 1.2), (148, .10, 40, .14, 1.0), (148, .72, 34, .60, 1.2), (146, .88, 46, .84, 1.0)): s_ = -1 if x < 128 else 1; c.fold((x, y * WH), (x + s_ * abs(d), v * WH), w=1.9, amp=a, taper=(.40, .06), bend=.05 * s_)          # drawn together at the knot
    for x, y, d, v in ((206, .16, 40, .30), (262, .36, 44, .22), (214, .80, 38, .68), (290, .66, 46, .84), (330, .20, 36, .36), (356, .84, 34, .70)): c.fold((x, y * WH), (x + d, v * WH), w=1.7, amp=.8, taper=(.2, .1))
    [dash(c, e - 1.5, u, 1.) for e in (c.y, WH - c.y)]; calm(c, .30); fine(W, 1.04, .96, **LFIN)
    for n, x, s_, seed in (('ena', 18, 0., 5912), ('enb', 300, .055, 5913)):
        G, c = pnt(n, S, x, 1175, UE, HE, 5.2, seed, smooth=2.0); c.ripple(.10, 11, 5); E = endline(s_); e, t, l = c.dist(E); e = np.abs(e); ex = lambda y, f: lerp(pk(XI, y), pk(XO, y), f) * 64
        yy = YE - c.y / 64; g_ = lambda q: np.interp(-yy, [-p for p, _ in q], [r for _, r in q]) * 64; w_ = 1.7 + 1.5 * (YE - yy).clip(0)
        for f, y1, a in ((.16, -1.0, 1.8), (.38, -1.40, 2.3), (.62, -1.15, 2.0), (.86, -.85, 1.6)): c.H += a * (1 - S01((YE - yy) / (YE - y1))) ** .8 * np.exp(-((c.x - lerp(g_(XI), g_(XO), f)) / w_) ** 2)          # folds that fan out from the knot
        m = c.poly([(ex(-.34, .55), (YE + .34) * 64), (ex(-1.25, .62), (YE + 1.25) * 64), (ex(-1.25, .47), (YE + 1.25) * 64)], .6); c.shade(m, .88)
        turned(c, e, 3.4, t * l, 1., 1.4); c.D *= 1 - .26 * np.exp(-((c.y - 4) / 7) ** 2); calm(c, .30); fine(G, 1.02, .99, **LFIN)
    Q, c = pnt('knot', S, 1880, 1175, 32, 32, 5.0, 5914, smooth=1.6); c.ripple(.2, 3, 8); c.H += 1.2 * np.sin(np.pi * S01(c.x / 32)); [c.fold((x, -2), (x + d, 34), w=2.0, amp=1.3, taper=(.12, .12), bend=.10 * np.sign(d)) for x, d in ((9, 3), (17, -1), (24, -4))]; c.D *= 1 - .20 * np.abs(c.y / 32 - .5) ** 2 * 4; calm(c, .30); fine(Q, 1.06, .95, **LFIN)
def paint_legs():
    h = (1 - YL) * 64; A, c = pnt('leg', S, 625, 690, 128, h, 4.7, 5921, smooth=2.6); c.ripple(.06, 9, 6)          # half way round: 0 = inside, 32-96 = front (and back), 128 = outside
    for a in ((106, 26, 84, 38, 1.1), (30, h - 5, 54, h - 17, 1.2), (102, h - 5, 80, h - 18, 1.4), (66, h - 4, 70, h - 22, 1.0), (122, h - 6, 114, h - 26, 1.0)): crease(c, *a, 2.9, .09)
    for x, y0, d in ((46, 22, 1), (88, 18, -1)): m = c.poly([(x, y0), (x + 6 * d, h + 3), (x - 4 * d, h + 3)], .6); c.shade(m, .89)
    seamline(c, [(127.6, 0), (127.6, h)], (), .5, .7, .4); seamline(c, [(.4, 0), (.4, h)], (), .5, .7, .4); c.D *= 1 - .28 * np.exp(-((c.y - h * .905) / 3.4) ** 2); calm(c, .32); fine(A, 1.04, .97, **LFIN)
    C_, c = pnt('cuf', S, 590, 1175, 128, 17, 5.2, 5922, smooth=1.8); c.ripple(.14, 4, 11); c.H += 1.1 * np.sin(np.pi * S01(c.y / 17)) ** .5          # the turned-up part
    for q in ((10, 14, 34, 9, 1.2), (52, 4, 78, 8, 1.1), (84, 14, 108, 10, 1.2), (118, 4, 100, 7, .9), (60, 15, 44, 12, .8)): crease(c, *q, 2.1, .10)
    ink(c, [(-2, 2.6), (130, 2.6)], .45, .40); dash(c, c.y - 4.2, c.x, 1.); seamline(c, [(127.4, 0), (127.4, 17)], (), .5, .7, .4); c.D *= 1 - .22 * sstep(13, 17, c.y); calm(c, .30); fine(C_, 1.07, .93, **LFIN)
STRAW, CORD = '#ab9b7a', '#a39372'          # as the straw sandals of Leaf 44: painted, not dyed
def straw(c, rows, k=5.2):
    """plaited straw, rows of crossing strands (leaf_44hd.py)"""
    h = c.h / rows
    for i in range(rows):
        v = (c.y - i * h) / h; m = (v >= 0) * (v < 1); q = (c.x / k + v * (.9 if i % 2 else -.9)) % 1; e = np.minimum(q, 1 - q); c.H += m * (1.1 * np.sin(np.pi * q) ** .6 + .8 * np.sin(np.pi * np.clip(v, 0, 1)) ** .6); c.D *= 1 - m * (.48 * np.exp(-(e / .09) ** 2) + .42 * np.exp(-(np.minimum(v, 1 - v) / .08) ** 2)); c.D *= 1 + m * .10 * np.sin(2 * np.pi * 3 * q)
def paint_sandal():
    Z, c = pnt('sol', S, 590, 1710, 128, 10, 6.4, 5931, False, 1., STRAW, 0); straw(c, 2, 5.12); Z.done(weave=0, dirt=.12, wear=.5, rough=.88, relief=1.2, pad=12)
    for n, x, sh in (('bed', 1290, .90), ('trd', 1590, .82)):
        X, c = pnt(n, S, x, 1175, 80, 104, 3.4, 5932 + (n == 'trd'), False, 1., CORD, 0); straw(c, 15, 6.2); c.D *= sh; X.done(weave=0, dirt=.14, wear=.5, rough=.9, relief=1.2, pad=8)
    N, c = pnt('cst', S, 590, 1540, 96, 8, 7.0, 5934, smooth=1.1); c.ripple(.2, 2, 7); c.H += .9 * np.sin(np.pi * S01(c.y / 8)) ** .5; [dash(c, e - 1.5, c.x, 1.) for e in (c.y, 8 - c.y)]; fine(N, 1.06, .96, twill=.012, celshade=.15, wear=.4)
    N, c = pnt('ast', S, 590, 1625, 128, 9, 6.4, 5935, smooth=1.2); c.ripple(.2, 3, 9); c.H += .9 * np.sin(np.pi * S01(c.y / 9)) ** .5; [c.fold((x, y), (x + d, y + 1), w=1.3, amp=.6, taper=(.2, .1)) for x, y, d in ((8, 3, 26), (52, 6, 26), (90, 3, 28))]; [dash(c, e - 1.5, c.x, 1.) for e in (c.y, 9 - c.y)]; fine(N, 1.06, .94, twill=.012, celshade=.2, wear=.4)
    R_, c = pnt('cor', S, 1480, 1625, 64, 6, 6.0, 5936, smooth=.9, col=STRAW, tint=0); c.H += .9 * np.sin(np.pi * S01(c.y / 6)) ** .6; f = np.abs(np.sin(np.pi * (c.x + 1.3 * c.y) / 3.4)); c.H += .5 * f; c.D *= 1 - .30 * np.exp(-(f / .22) ** 2); R_.done(weave=0, dirt=.08, wear=.3, rough=.88, relief=1.2, pad=10)
def paint_v59(): paint_jacket(); paint_sash(); paint_legs(); paint_sandal()
# ---------------------------------------------------------------- jacket
TP = [(1.02, .070, .070), (.72, .094, .084), (.40, .104, .088), (.16, .114, .100), (.04, .108, .096), (-.06, .084, .080), (-.30, .078, .078), (-.42, .088, .088), (YJ, .118, .118)]          # it hangs over the sash a little
full = surf(TP, .040); low = lambda y: float(S01((-.36 - np.mean(y)) / .14)); GN = lambda y: .8 * float(S01((1.0 - np.mean(y)) / .2)) * float(S01((np.mean(y) - YJ) / .4)) * float(np.interp(np.mean(y), [-.05, .10], [.35, 1.]))          # no relief at the join: there both edges are straight lines
def toff(t, y): t = np.asarray(t, float) % 6; return np.where(side6(t), SD(y), lerp(full(t, max(np.mean(y), YJ)), O_(y) + 0 * t, low(y)))
UF = lambda t: 64 * (np.asarray(t, float) - TA); UBK = lambda t: 64 * (np.asarray(t, float) - TB); TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def shoulders(M, X0=.362):
    X = np.array([X0, X0 + .025, .44, .56, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda b: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), 1.0)[0]) + .5; f_, b_ = o(0), o(1); G.append([(x * q * .992, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f_ + .050), (1.016, -f_ + .020), (1.030, -f_ + .075), (1.038, 0), (1.030, b_ - .075), (1.016, b_ - .020), (.975, b_ - .050)))])
        a_, c_ = s_.uv(np.repeat(((X - X0) / (1.014 - X0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), a_, c_, (0, 1, 0))
nk_ = lambda y: float(NK(y)); BH = .235 * 1.23
IN_ = [(0, 1.205, .690), (.42, 1.198, .556), (.665, 1.170, .20), (.695, 1.132, -.15), (.605, 1.092, -.42), (.480, 1.046, -.555), (nk_(1.0) + .006, 1.0, -.576), (nk_(.945), .945, -.572)]          # collar band: inner edge, from the middle of the back to the front
OUT = [(0, .990, .620), (.48, 1.008, .600), (.745, 1.044, .33), (.785, 1.052, .0), (.775, 1.046, -.32), (.720, 1.028, -.520), (nk_(1.0) + BH, .990, -.576), (nk_(.945) + BH, .935, -.572)]
def collarband(M, n=14, th=.036):
    """the band stands up behind the neck, lies on the shoulders and meets the painted band in front (Mist 56); it sinks into the front there, so no step is seen"""
    c, ci = P['collar'], P['collarin']; s = np.linspace(0, 1, n)
    def path(Q): Q = np.array(Q); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; return np.stack([PchipInterpolator(L / L[-1], Q[:, i])(s) for i in range(3)], 1)
    two_ = lambda A: np.vstack([A[::-1] * [-1, 1, 1], A[1:]]); a, b = two_(path(IN_)), two_(path(OUT)); m = len(a); u = np.linspace(2, 198, m); t = np.gradient(a + b, axis=0); nr = np.cross(t, b - a); nr /= np.linalg.norm(nr, axis=1, keepdims=True); nr *= np.sign(nr[m // 2] @ np.array([0, .3, 1.]))
    fl = S01((1 - np.abs(np.linspace(-1, 1, m))) / .16)[:, None]; th = th * fl; q = np.array([0, .12, .5, .88, 1.]); up = np.array([.0, .014, .020, .012, -.020]); O = np.stack([a + (b - a) * k + nr * h * (fl if h > 0 else 1) for k, h in zip(q, up)]); d = a * [1, 0, 1]; d /= np.linalg.norm(d, axis=1, keepdims=True); X = c.uv(u, 0)[0]
    face_out = lambda G, x, y, o: M.grid(G, x, y, flip=((np.cross(G[0][m // 2 + 1] - G[0][m // 2], G[1][m // 2] - G[0][m // 2]) @ o) > 0))
    face_out(O, X, c.uv(0, q * BU)[1], nr[m // 2]); I = np.stack([a - d * th + [0, -.010, 0], np.stack([(a - d * th)[:, 0], np.minimum(a[:, 1] - .02, .97), (a - d * th)[:, 2]], 1)])
    face_out(np.stack([O[0], a - d * th * .5 + [0, .008, 0], I[0]]), X, c.uv(0, np.array([0, 1.2, 2.4]))[1], np.array([0, 1., 0])); face_out(I, ci.uv(u, 0)[0], ci.uv(0, np.array([1., 18.]))[1], -d[m // 2])
def join(M):
    """jacket and panels meet in one line: same points, same normals (Mist 18)"""
    k, ks = [(f(YJ - .12) - f(YJ + .06)) / .18 for f in (O_, SD)]
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .55: continue
        if n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])])
        elif abs(v[0]) > 1 + SD(YJ) - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([np.sign(v[0]), ks, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
def boatjacket():
    M = Mesh('BoatJacket', 'Torso'); f, b = P['cfr'], P['cbk']; ys = [1.02, .94, .84, .72, .60, APEX, .34, .20, .08, -.05, -.25, -.42, YJ]; vn = vneck(APEX, WIDE, .98); w = lambda T, y: vn(T, y); id_ = lambda T, y: T
    for at, p, uf, wp in ((lambda T: T, f, UF, w), (lambda T: 4 - T, f, UF, w), (lambda T: 3 + T, b, UBK, id_), (lambda T: 7 - T, b, UBK, id_)): sheet(M, p, 1, .5, TF, ys, toff, TOP, lambda T, y, at=at, wp=wp: at(wp(T, y)), GN, .030, 3, tuck=(1, 0), ends=(0, 1 if p is f else 0), lp=P['lin'], uf=uf, med=MED(p))
    shoulders(M); collarband(M)
    for p, uf, a in ((f, UF, .5), (b, UBK, 3.5)): sheet(M, p, 1, .5, [a, a + .47, a + .53, a + 1.0, a + 1.5, a + 2.0, a + 2.47, a + 2.53, a + 3.0], [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(YJ), O_(YJ)) - float(np.interp(-np.mean(y), [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.034, .032, .040, .048])), TOP, gain=0, uf=uf)          # lip behind the top of each panel: no light through the join
    return join(M.finish(56))
def panel_(name, back):
    """short skirt of the jacket, one whole panel round both corners, closed skin. The front lies over the back in the middle of the side"""
    M = Mesh(name, 'Torso'); p = P['cbk' if back else 'cfr']; T = np.array([.40, .70, .97, 1.03, 1.34, 1.67, 2.0, 2.33, 2.66, 2.97, 3.03, 3.30, 3.60]) + 3 * back; mid = .5 + 3 * back
    def off(t, y):
        t = np.asarray(t, float); past = np.maximum(mid + .06 - t, t - (mid + 3 - .06)).clip(0) / .16; g = float(S01((YJ - np.mean(y)) / .25)); return np.where(side6(t % 6), SD(y) + (-.034 - .012 * g if back else .020 * g) * past.clip(0, 1), O_(y))
    sheet(M, p, 1, .5, T, [YJ, -.58, -.68, -.80, -.93, -1.08, HEM + .015, HEM], off, TOP, None, lambda y: .55 * float(S01((YJ - np.mean(y)) / .35)), .028, 8, ends=(1, 1), uf=UBK if back else UF, med=MED(p), lp=P['lin']); return join(M.finish(56))
def topcap(M, r, h=.040):
    """closes a sleeve or trouser leg, with cloth at the scale of the rest"""
    q = np.array([r, r * [.95, 1, .95] + [0, h * .62, 0], r * [.70, 1, .70] + [0, h * 1.0, 0], r * [.001, 1, .001] + [0, h * 1.12, 0]]); k = P['cap']; face(M, q, k.uv(38 + q[..., 0] * 64, 0)[0], k.uv(0, 38 + q[..., 2] * 64)[1], (0, 1, 0))
TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def boatsleeve(M):
    p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [1.0, .92, .76, .54, .32, .12, .01, YS], limb_off([(1.0, .030), (.86, .054), (.54, .088), (.24, .132), (.06, .168), (YS, .190)], .18), 1.0, gain=lambda y: .85 * float(S01((1.0 - y) / .14)), line=5, th=.034, lp=P['lin']); topcap(M, G[0])
# ---------------------------------------------------------------- sash
WO = lambda t: np.interp(np.asarray(t, float) % 6, [0, .97, 1.03, 2.0, 2.97, 3.03, 3.97, 4.03, 5.0, 5.97, 6.0], [.090, .096, .122, .134, .122, .096, .096, .120, .130, .120, .090]); SP_ = [(WT, -.026), (WT - .022, -.002), (-.125, .012), (-.205, .006), (-.225, -.008), (-.320, .006), (WB + .022, -.004), (WB, -.026)]
def SO(t, y): return WO(t) + pk(SP_, y)
def boatsash():
    M = Mesh('BoatSash', 'Torso'); p = P['sah']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [y for y, _ in SP_], SO, WT, gain=.8, tuck=(1, 1), uf=lambda t: 64 * np.asarray(t, float), med=MED(p))
    pillow(M, P['knot'], A3(0, -.215, -(.5 + .128)), (.350, .390, .140), rot_z(3), (6, 6), .9, edge=.50); v = M.v[-1]; x, y = v[:, 0] / .175, (v[:, 1] + .215) / .195; v[:, 0] *= 1 - np.where(y > 0, .14, .26) * y ** 2; v[:, 1] -= .195 * .16 * y * x ** 2; return M.finish(56)          # rounded corners, narrower below
OE = lambda y: float(np.interp(-np.mean(y), [-YE, .30, .415, -YJ], [.176, .184, .180, .178])) if np.mean(y) > YJ else O_(y) + .060
def boatends():
    """both hanging ends in one part: 5 columns by 9 rows each, one closed skin; both sides show the cloth itself"""
    M = Mesh('BoatSashEnds', 'Torso'); F = np.array([0, .09, .20, .31, .45, .60, .76, .90, .985, 1.]); k = np.array([0, .05, .28, .52, .76, .95, 1.])
    for s_, n, up in ((1, 'ena', 0.), (-1, 'enb', .055)):
        p = P[n]; G, X, Y = [], [], []
        for f in F:
            xo = lambda y: np.array([lerp(pk(XI, q), pk(XO, q), a) for q, a in zip(y, k)]); y = np.full(len(k), YE); x = xo(y)
            for _ in range(6): y = lerp(YE, EHEM(x) + up, f); x = xo(y)
            u, v = x * 64, (YE - y) * 64; o = np.array([OE(q) for q in y]); g = 1 - .55 * S01((YE - y) / .9); fold = .020 * g * np.sin(k * 3.0 * np.pi + (1.2 if s_ > 0 else 2.6)) * S01(f * 6 + .3) + .006 * (np.abs(k - .5) < .45); G.append(np.stack([s_ * x, y, -(.5 + o + fold + (p.rel(u, v) - MED(p)) * .7 * S01(f * 6))], 1)); a, b = p.uv(u, v); X.append(a); Y.append(b)
        G, X, Y = map(np.array, (G, X, Y)); I = G + [0, 0, .026]; face(M, G, X, Y, (0, 0, -1)); face(M, I, X, Y, (0, 0, 1)); e = 1.2 * p.c.k
        for a, d, w in ((0, -s_, 1), (-1, s_, -1)): face(M, np.stack([G[:, a], I[:, a]], 1), np.stack([X[:, a], X[:, a] + e * w], 1), np.stack([Y[:, a], Y[:, a]], 1), (d, 0, 0))
        face(M, np.stack([G[-1], I[-1]]), np.stack([X[-1], X[-1]]), np.stack([Y[-1], Y[-1] - e]), (0, -1, 0))
    return M.finish(56)
# ---------------------------------------------------------------- trousers
def rollleg(M):
    p = Half(P['leg']); G = sheet(M, p, .5, .5, TS, [1.0, .90, .72, .50, .30, .14, .06, YL], limb_off(LEG, .5), 1.0, gain=lambda y: .85 * float(S01((1.0 - y) / .14)), tuck=(0, 0)); topcap(M, G[0], .036)
    q = Half(P['cuf']); y0, y1 = CUF[0][0], CUF[-1][0]; tilt = lambda t: .012 * np.cos(np.pi * (np.asarray(t, float) % 4 - 1.5) / 2)          # the roll sits a little higher in front
    sheet(M, q, .5, .5, TS, [y for y, _ in CUF], limb_off(CUF, .5), y0, gain=.8, tuck=(1, 1), kv=17 / ((y0 - y1) * 64), yf=lambda t, y: y + tilt(t))
# ---------------------------------------------------------------- straw sandal
def strawthong(M):
    """sole of the shared sandals in plaited straw, two turns of plait; strap from between the toes; two straw cords up to the ankle tie"""
    p = Half(P['sol']); st = SS.ST_; G = [SS.solering(o, y) for y, o in ((-.862, .076), (-.874, .094), (-.922, .100), (-.936, .088), (-.950, .098), (-.996, .094), (-1.010, .076))]; face(M, G, p.uv(st * U, 0)[0], p.uv(0, np.array([.3, 1.0, 4.2, 5.0, 5.8, 9.0, 9.7]))[1], 'c')
    for e, q, d in ((G[0], P['bed'], 1), (G[-1], P['trd'], -1)): r = np.stack([e[:9], e[16:7:-1]], 1); r[8, 1] = r[8, 0]; r[0, 1] = r[0, 0]; face(M, r, *q.uv((r[..., 0] + .625) * 64, (r[..., 2] + 1.0) * 64), (0, d, 0))
    c = P['cst']; SS.strap(M, c, np.radians([99, 84, 62, 40, 20, 6, -2]), [.752, .725, .690, .645, .600, .565, .550], .088, .028); SS.strap(M, c, np.radians([99, 114, 132, 150, 166, 176, 182]), [.752, .725, .695, .650, .605, .570, .555], .088, .032)
    k = SS.foot(np.radians(99), .756, .026); pillow(M, c, k + [0, .004, -.006], (.080, .070, .045), rot_x(-35), (3, 3), .2, edge=.6); front = [(0, 0, -1.)]; tube(M, c, [k + [0, .0, .006], k + [0, -.075, -.004]], front * 2, .026, 3, 200)
    y, h = -.500, .092; sheet(M, Half(P['ast']), .5, .5, [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02], [y, y - .012, y - h + .012, y - h], limb_off([(y, .038), (y - .012, .052), (y - h + .012, .054), (y - h, .040)], .55), y, gain=0, tuck=(1, 1), kv=9 / (h * 64))
    for s_ in (1, -1): x = .5 * s_; o = s_ * (.030 if s_ > 0 else .022); tube(M, P['cor'], [(x + o, -.880, -.40), (x + o * 1.3, -.76, -.30), (x + o * 1.3, -.64, -.12), (x + o, -.555, .02)], [(s_, 0, 0)] * 4, .024, 4, 230)          # straw cords beside the ankle
    yk, xk = y - h / 2, .20; pillow(M, P['ast'], A3(xk, yk, -(.5 + .050)), (.105, .125, .050), rot_z(6), (4, 4), .2, edge=.55)          # knot of the tie, on the front towards the outside
    for d, L in ((1, .150), (-1, .110)): SS.ribbon2(M, c, np.array([(xk + d * a, yk + b, -(.5 + z)) for a, b, z in ((.030, -.004, .062), (.030 + L * .35, -.006, .078), (.030 + L * .7, -.026 - .02 * (d > 0), .076), (.030 + L, -.058 - .05 * (d > 0), .064), (.032 + L * 1.04, -.064 - .054 * (d > 0), .063))]), np.array([(0, .1, -1.)] * 5), np.array([.050, .064, .074, .080, .080])[:, None], .014)          # its two ends
def tube(M, p, pts, nr, r, n=5, arc=230, v=None):
    pts, nr = np.asarray(pts, float), np.asarray(nr, float); t = np.gradient(pts, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nr = nr - t * (nr * t).sum(1, keepdims=True); nr /= np.linalg.norm(nr, axis=1, keepdims=True); a = np.cross(t, nr); an = np.radians(np.linspace(-arc / 2, arc / 2, n)); r = np.broadcast_to(r, len(pts))[:, None]
    G = np.stack([pts + r * (np.cos(k) * nr + np.sin(k) * a) for k in an]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))] * U; j = n // 2; f = np.cross(G[j, 1] - G[j, 0], G[j + 1, 0] - G[j, 0]) @ nr[0]; M.grid(G, p.uv(1 + s, 0)[0], p.uv(0, np.linspace(.4, p.h - .4, n))[1], flip=f > 0)
B59 = dict(BoatJacket=(boatjacket, S), BoatJacketFront=(lambda: panel_('BoatJacketFront', 0), S), BoatJacketBack=(lambda: panel_('BoatJacketBack', 1), S), **two(S, 'BoatSleeve', 'Arm', boatsleeve), BoatSash=(boatsash, S), BoatSashEnds=(boatends, S), **two(S, 'RollLeg', 'Leg', rollleg), **two(S, 'StrawThong', 'Leg', strawthong, cr=50))
def shirt59(t, l):
    """the jacket, drawn: under the shapes. The V stays open, there the skin shows; sleeves to the elbow"""
    nk = [(128 + s_ * 64 * (WIDE + .02) * float(S01((y - APEX) / (.98 - APEX))) ** .95, (1 - y) * 64) for s_, ys in ((1, (1.1, .98, .9, .8, .7, .6, APEX)), (-1, (.6, .7, .8, .9, .98, 1.1))) for y in ys]
    m = t.rect(-9, -9, 400, 140) * (1 - t.poly(nk, .3)); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m); m = l.rect(-9, -9, 270, 60); l.layer(m, '#e2e2e2', 0); l.ripple(.4, 9, 6, m)
def pants59(t, l):
    """trousers to the knee, drawn: they end inside the rolled cuff, the shin stays bare"""
    k = t.rect(-9, 84, 400, 140); t.layer(k, '#dcdcdc', 0); k = l.rect(-9, -9, 270, 65); l.layer(k, '#dcdcdc', 0); l.ripple(.4, 9, 6, k)
# ---------------------------------------------------------------- bones: 2 rows, 3 columns; the ends use the places of the front panel
X3 = (.5, 0., -.5); SPEC = dict(BoatJacketFront=dict(pre='BF', x=X3, hinge=YJ, step=STEP, rows=2, hem=HEM, back=0, side=1), BoatJacketBack=dict(pre='BB', x=X3, hinge=YJ, step=STEP, rows=2, hem=HEM, back=1, side=1), BoatSashEnds=dict(pre='SE', x=X3, hinge=YJ, step=STEP, rows=2, hem=HEM, back=0))
import moving_4344 as M4
_w = M4.weights
def weights59(s, V):
    """as moving_4344; round the side the cloth hangs still at the top and goes along more and more towards the hem (skirt_16.py)"""
    W = _w(s, V)
    if s.get('side'): d = S01((YJ - V[:, 1]) / (YJ - HEM)); f = 1 - (1 - S01((np.abs(V[:, 2]) - .04) / .46)) * (1 - .8 * d * d * (3 - 2 * d)); W[:, 1:] *= f[:, None]; W[:, 0] = 1 - W[:, 1:].sum(1)
    return W
M4.weights = weights59
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('mist59', shirt59, pants59)
    ms = run('mist59', {S: (2048, 2048)}, [paint_v59], B59, [])
    import json, geo; D = [M4.skinned(ms[n], s, O_, f'{R}/models/hq_{S}_{n.lower()}.glb') for n, s in SPEC.items()]; json.dump(D, open(f'{R}/models/mist59_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=np.array((2048, 2048), float)); np.savez(f'{R}/models/mist59_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print('sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
