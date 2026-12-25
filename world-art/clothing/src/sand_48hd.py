"""Sand 48 in HD (48-hd.png): long open coat with a hood lying flat on the back and wide sleeves to the elbow; tunic with a V-neck. Everything for everyone. Sheet v48.
Parts, coat: TravelCoat (shoulders, hood, body to the hinge), TravelFrontR/L and TravelBack (moved by bones: skirt_48.py), TravelSleeveR/L. Tunic, a separate item: SlitTunic, TunicSleeveR/L (hidden under the coat).
Drawn: sand48_shirt. Shared: SandGatherHip, SandGatherLegR/L, SandShinWrapR/L, SandOpenSandalR/L, SandFootR/L (sheet sandshared).
Coat after the robe of Sand 12 (sand_12hd.py: same fronts, same bone layout), but nothing covers its waist: body and back panel meet in one line at the hinge, as the fronts do."""
from hd import *
from scipy.interpolate import PchipInterpolator
S, K = 'v48', 5.0; TOP = 1.02; V = lambda y: (TOP - y) * 64
YJ, YB = -.62, -2.00          # hinge of the moving panels, hem (torso space)
TA, TB = .38, 3.36; SF, SB = .40, .60          # left edge of the paintings along the outline; the front reaches to SF, the back to SB: they overlap .2 at the side
SAND, WINE = '#989286', '#664548'
at_ = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
XO = lambda y: at_([(1.02, .355), (.60, .375), (0, .42), (YJ, .455), (YB, .50)], y)          # half of the opening in front
OF = lambda y: at_([(0, .138), (YJ, .148), (-1.0, .186), (-1.4, .216), (YB, .265)], y); OFS = lambda y: at_([(0, .138), (YJ, .148), (-1.0, .210), (-1.4, .280), (YB, .375)], y)          # distance from the body, fronts
OB = lambda y: at_([(-.30, .148), (YJ, .150), (-.75, .158), (-1.0, .180), (-1.4, .210), (YB, .262)], y); OBS = lambda y: OFS(y) - .045          # the back; .045 further in at the side, under the front
UF = lambda t: 64 * (np.asarray(t, float) - TA); UBK = lambda t: 64 * (np.asarray(t, float) - TB); UE = lambda y: 64 * (2 - XO(y) - TA)
# tunic
HT_ = -.88; KT = 4.6; APEX, WIDE = .56, .215; UT = lambda t: 64 * (np.asarray(t, float) - .5); FX = lambda x: 96 - 64 * x; BX = lambda x: 288 + 64 * x          # hem (short and close: a longer one comes out through a raised thigh, see Leaf 46), neck opening
YS, YT = -.26, -.14          # ends of the coat sleeve and of the tunic sleeve on the arm
HW, HH = 110, 67          # painting of the hood: half, 0 = middle of the back; down = neck, over the crest, rim, lower edge
# ---------------------------------------------------------------- paint
def calm(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def softfold(c, x, y0, y1, d, a, w=3.0):
    q = S01((c.y - V(y0)) / (V(y1) - V(y0))); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def dash(c, d, q, m):
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def turned(c, e, w, q, m=1., st=1.6):
    """turned edge: e = distance from the edge, w = its width, stitches st inside its inner line"""
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.0, keep=.6, shadow=.55, sr=1.7); c.D *= 1 - .38 * np.exp(-((e - w - .1) / .45) ** 2) * m; dash(c, e - w + st, q, m)
FIN = dict(celshade=.24, dirt=.015, wear=.35)
def paint_coat():
    H = V(YB)
    F, c = pnt('fr', S, 18, 8, 84, H, K, 4801, smooth=2.4); c.ripple(.08, 9, 6)          # wearer's right front: 0 side, 40 corner, 72-80 opening
    for q in ((42, V(.40), 60, V(.22), 1.3), (42, V(.02), 60, V(-.14), 1.2)): crease(c, *q, 2.8, .11)
    for x, y0, y1, d, a in ((20, -.55, -1.95, -3, 1.4), (47, -.45, -2.0, -2, 1.5), (58, -.85, -2.05, 1, 1.1)): softfold(c, x, y0, y1, d, a)
    m = c.poly([(30, V(-1.15)), (35, H + 4), (24, H + 4)], .6); c.shade(m, .90)
    ys = (1.02, .60, 0, YJ, YB); ue = np.interp(c.y, [V(y) for y in ys], [UE(y) for y in ys]); e = ue - c.x; h = H - c.y
    turned(c, h, 6.2, c.x); turned(c, c.x - 64 * (SF - TA), 4.6, c.y, sstep(V(.05), V(-.05), c.y)); turned(c, e, 11.2, c.y); dash(c, e - 2.2, c.y, 1.); c.D *= 1 - .10 * sstep(.8, 0, e); calm(c); fine(F, 1.03, .96, **FIN)
    B_, c = pnt('bk', S, 470, 8, UBK(6 + SB), H, K, 4802, smooth=2.4); c.ripple(.08, 9, 6); x_ = lambda x: UBK(5 + x)          # x to the wearer's right
    for s_ in (1, -1):
        for a, y0, b, y1, k in ((.92, .10, .54, -.10, 1.3), (.90, -.26, .52, -.40, 1.1)): crease(c, x_(s_ * a), V(y0), x_(s_ * b), V(y1), k, 2.8, .11 * -s_)
    for x, y0, y1, d, a in ((-.78, -.45, -1.95, -3, 1.4), (-.30, -.15, -2.0, -2, 1.3), (.26, -.30, -1.9, 2, 1.2), (.72, -.45, -2.0, 3, 1.5), (-1.2, -.8, -2., -2, 1.2), (1.2, -.8, -2., 2, 1.2)): softfold(c, x_(x), y0, y1, d, a)
    for x, y0, d in ((-.60, -1.15, 1), (.56, -1.0, -1)): m = c.poly([(x_(x), V(y0)), (x_(x) + 7 * d, H + 4), (x_(x) - 3 * d, H + 4)], .6); c.shade(m, .90)
    turned(c, H - c.y, 6.2, c.x)
    for e in (c.x - UBK(4 - SB), UBK(6 + SB) - c.x): turned(c, e, 4.6, c.y, sstep(V(YJ) - 2, V(YJ) + 2, c.y))
    q = np.abs(c.x - x_(0)) / 64; lo = V(.22) - 64 * np.interp(q, [0, .44, .81, 1.], [0, .15, .44, .78]); c.D *= 1 - .30 * np.exp(-(np.clip(c.y - lo, 0, None) / 4.5) ** 2) * sstep(-3, 0, c.y - lo)          # soft shadow under the hood
    calm(c); fine(B_, 1.03, .96, **FIN)
    h = (1 - YS) * 64; A, c = pnt('slv', S, 18, 1010, 128, h, K, 4803, smooth=2.4); c.ripple(.14, 9, 6)          # half way round: 0 = inside, 32-96 front (and back), 128 = outside
    for q in ((92, 12, 74, 30, 1.5), (36, 14, 50, 32, 1.3), (118, 18, 104, 32, 1.1), (88, 40, 76, 62, 1.2), (40, 44, 48, 66, 1.1)): crease(c, *q, 2.7, .08)
    seamline(c, [(-2, 3.4), (130, 3.4)], (1.6,), .5, .7, .40); turned(c, h - c.y, 6.4, c.x); calm(c); fine(A, 1.05, .96, **FIN)
    # hood: crest, rim that dips in the middle of the back, bag under it with two hanging folds
    A, c = pnt('hod', S, 1525, 8, HW, HH, 4.5, 4804, smooth=2.0); c.ripple(.12, 9, 7); w = np.exp(-(c.x / 62) ** 2)
    c.D *= 1 - .34 * np.exp(-(np.clip(c.y - 30, 0, None) / 4.0) ** 2) * (c.y > 30) * w; c.D *= 1 - .45 * np.exp(-((c.y - 30) / .6) ** 2) * w; dash(c, c.y - 27.2, c.x, 1 - sstep(70, 80, c.x))
    for a, b, k in ((41, 14, 1.5), (50, 8, 1.1)): y = a - b * (c.x / 60) ** 2 * .55; g = np.exp(-(c.x / 38) ** 2); c.H += k * g * np.exp(-((c.y - y) / 2.6) ** 2)
    crease(c, 70, 40, 54, 52, 1.0, 2.6, .1); c.D *= 1 - .22 * sstep(9, 2, c.y); turned(c, 61.5 - c.y, 5.0, c.x); seamline(c, [(.3, 9), (.3, 62)], (1.7,), .5, .7, .40); turned(c, HW - c.x, 4.6, c.y, sstep(8, 12, c.y)); calm(c); fine(A, 1.05, 1.0, twill=.018, **FIN)
    T, c = pnt('should', S, 1370, 1210, 42, 60, 3.6, 4805, smooth=2); c.ripple(.2, 7, 6); seamline(c, [(38.6, 0), (38.6, 60)], (-1.6,), .5, .7, .36); calm(c); fine(T, 1.04, 1.04, **FIN); lining(S, 1740, 1210, 4806, '#7d7876')
def paint_tunic():
    """across: u = 64 * (t - .5); 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(HT_); J, c = split('tun', S, [(18, 1474), (936, 1474)], 384, H, KT, 4811); c.ripple(.10, 9, 6)
    for q in ((37, V(.40), 60, V(.24), 1.4), (155, V(.40), 132, V(.24), 1.4), (74, V(.18), 104, V(.08), 1.0), (40, V(-.12), 62, V(-.24), 1.2), (152, V(-.16), 128, V(-.28), 1.2), (229, V(.42), 258, V(.24), 1.4), (347, V(.42), 318, V(.24), 1.4), (232, V(-.14), 262, V(-.26), 1.2), (344, V(-.14), 314, V(-.26), 1.2)): crease(c, *q, 2.8, .11)
    for x, y0, d, a in ((52, -.48, -2, 1.2), (78, -.40, -1, 1.1), (116, -.44, 1, 1.1), (142, -.48, 2, 1.2), (246, -.46, -2, 1.2), (330, -.46, 2, 1.2)): softfold(c, x, y0, HT_ - .06, d, a, 2.8)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.6 * d, 0), (x + 2.6 * d, V(.36))], .4, .30)          # armhole seam, only where the arm lies
    for x, d in ((192, 1), (.2, 1)): seamline(c, [(x, 0), (x, V(-.60))], (1.6 * d,), .5, .7, .4); m = c.poly([(x - .3, V(-.58)), (x + .3, V(-.58)), (x + 1.6, H + 2), (x - 1.6, H + 2)], .3); c.shade(m, .40); m = c.poly([(384 + x - .3, V(-.58)), (384 + x + .3, V(-.58)), (384 + x + 1.6, H + 2), (384 + x - 1.6, H + 2)], .3) if x < 1 else 0 * c.H; c.shade(m, .40)          # short slits at the sides
    # bound neck: a band that follows the V, one short seam under its point
    ed = lambda s_: [(96 + s_ * 64 * WIDE * float(S01((y - APEX) / (.98 - APEX))) ** .95, V(y)) for y in (1.06, .98, .9, .8, .7, .62, APEX)]; a, b = ed(1), ed(-1)
    d = np.minimum(c.dist(a)[0].__abs__(), c.dist(b)[0].__abs__()); f = (np.abs(c.x - 96) < 34) * (c.y < V(APEX) + 9) * 1.; m = sstep(5.4, 5.0, d) * f; c.layer(m, CLO, 1.0, keep=.5, shadow=.55, sr=1.7); c.D *= 1 - .38 * np.exp(-((d - 5.4) / .45) ** 2) * f; dash(c, d - 3.8, c.y, f); dash(c, d - 1.6, c.y, f); c.D *= 1 - .10 * m; ink(c, [(96, V(APEX) - 1), (96, V(APEX) + 7.4)], .5, .55)
    turned(c, H - c.y, 6.0, c.x); calm(c, .45); fine(J, 1.03, .96, **FIN)
    h = (1 - YT) * 64; A, c = pnt('tsl', S, 690, 1010, 128, h, K, 4812, smooth=2.3); c.ripple(.16, 9, 6)
    for q in ((92, 10, 74, 26, 1.4), (36, 12, 50, 28, 1.3), (120, 34, 102, 46, 1.2), (84, 42, 70, 56, 1.1), (30, 40, 46, 50, 1.1)): crease(c, *q, 2.7, .09)
    seamline(c, [(-2, 3.4), (130, 3.4)], (1.6,), .5, .7, .40); turned(c, h - c.y, 6.0, c.x); calm(c, .45); fine(A, 1.04, .96, **FIN)
    L, c = pnt('collar', S, 1370, 1010, 200, 27, 3.1, 4813, smooth=1.6); c.ripple(.2, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; stitches(c, [(0, 6), (200, 6)], (0,)); ink(c, [(0, 25), (200, 25)], .6, .5); calm(c, .45); fine(L, 1.04, .96, **FIN)
    I, c = pnt('collarin', S, 1370, 1125, 200, 20, 3.1, 4814, smooth=2, col='#a8a4a2'); c.ripple(.4, 3, 7); fine(I, .95, .62, twill=0, celshade=.15)
    T, c = pnt('shouldt', S, 1550, 1210, 42, 60, 3.6, 4815, smooth=2); c.ripple(.2, 7, 6); seamline(c, [(38.6, 0), (38.6, 60)], (-1.6,), .5, .7, .36); calm(c, .45); fine(T, 1.03, 1.03, **FIN)
def paint_v48(): paint_coat(); paint_tunic()
# ---------------------------------------------------------------- coat
bul_ = lambda q: np.sin(np.pi * np.clip(q, 0, 2) / 2).clip(0) ** .5
SD = lambda y: at_([(.60, .030), (.42, .032), (.20, .070), (0, .128), (YJ, OFS(YJ))], y); SDB = lambda y: at_([(.60, .026), (.42, .028), (.20, .046), (0, .086), (YJ, OBS(YJ))], y)          # sides: thin beside the arm, front over back below
low = lambda y: float(S01((.32 - np.mean(y)) / .32))
def offF(t, y):
    t = np.asarray(t, float); f = lerp(.058, .132, bul_(t - 1)); return np.where(t < 1, SD(y), lerp(f, OF(y), low(y)))
BKP = [(1.02, .118), (.72, .120), (.42, .124), (.05, .134), (-.30, .148), (YJ, .150)]
def offB(t, y):
    t = np.asarray(t, float) % 6; b = lerp(.056, at_(BKP, y), bul_(t - 4)); return np.where(side6(t), SDB(y), lerp(b, at_(BKP, y), low(y)))
FQ = np.array([0, 1, 2, 3, 4, 5, 6, 7])          # side, side, corner (2), 3 on the front, band, edge
def wF(T, y): e = 2 - XO(y); return np.interp(T, FQ, [SF, .70, .97, 1.03, lerp(1.03, e - .17, .36), lerp(1.03, e - .17, .70), e - .17, e])
TBK = [4 - SB, 3.70, 3.97, 4.03, 4.34, 4.67, 5.0, 5.33, 5.66, 5.97, 6.03, 6.30, 6 + SB]
GN = lambda y: .85 * float(S01(abs(np.mean(y) - YJ) / .35))          # no relief at the join
LP = lambda: P['lin']
def flip_(M, a):
    for i in range(a, len(M.v)): v, u, f = M.v[i] * [-1, 1, 1], M.uv[i], M.f[i]; k = f.min(); M.add(v, u, (f - k)[:, ::-1])
def join(M):
    """body and panels meet in one line: same points, same normals"""
    sl = lambda f: (f(YJ - .12) - f(YJ + .06)) / .18; kf, ks, kb, kt = sl(OF), sl(OFS), sl(OB), sl(OBS)
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .5: continue
        x = abs(v[0]); sx = np.sign(v[0])
        if v[2] < -(.5 + OF(YJ) - .012) and n[2] < -.5: q = np.array([0, kf, -1.])
        elif v[2] > .5 + OB(YJ) - .012 and n[2] > .5: q = np.array([0, kb, 1.])
        elif x > 1 + OFS(YJ) - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([sx, ks, 0])
        elif abs(x - 1 - OBS(YJ)) < .010 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([sx, kt, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
LY = [YJ + .03, YJ - .02, YJ - .06, YJ - .09]; lipd = lambda y: float(np.interp(-y, [-q for q in LY], [.034, .034, .046, .062]))
def shoulders(M, s_, x0, f_, b_, dy=0., kx=1.):
    X = np.array([x0, x0 + .016, .46, .60, .75, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .006, .009, .010, .008, .002, -.008, -.036]); W = np.array([0, .10, .28, .5, .72, .90, 1.]); G = []
    for x, h in zip(X, H_): a = .5 + f_(min(x, .97)); z = .5 + b_(min(x, .97)); G.append([(x * kx, y + dy + (h if 0 < i < 6 else min(h, 0) * .4), q) for i, (y, q) in enumerate(((.975, -a + .050), (1.016, -a + .020), (1.030, -a + .075), (1.038, 0), (1.030, z - .075), (1.016, z - .020), (.975, z - .050)))])
    u, v = s_.uv(np.repeat(((X - x0) / (1.014 - x0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), u, v, (0, 1, 0))
def dunecoat():
    M = Mesh('TravelCoat', 'Torso'); f, b = P['fr'], P['bk']; ys = [1.02, .93, .78, .60, .42, .30, .16, 0, -.16, -.32, -.48, YJ]
    sheet(M, f, 1, .5, FQ, ys, offF, TOP, wF, GN, .032, len(ys), ends=(1, 1), uf=UF, med=MED(f), lp=LP())
    sheet(M, f, 1, .5, np.arange(8.), LY, lambda t, y: 0 * np.asarray(t, float) + OF(YJ) - lipd(y), TOP, lambda T, y: np.clip(wF(T, YJ), SF + .02, 2 - XO(YJ) - .02), gain=0, uf=UF)          # lip behind the join
    shoulders(M, P['should'], .340, lambda x: float(offF([2 - x], 1.0)[0]), lambda x: float(offB([5 + x], 1.0)[0]), .010); flip_(M, 0); uf = lambda t: UBK(np.where(np.asarray(t) < 3, np.asarray(t, float) + 6, t))
    sheet(M, b, 1, .5, TBK, [1.02, .80, .60, .42, .24, .05, -.16, -.32, -.48, YJ], offB, TOP, gain=GN, th=.030, line=5, ends=(1, 1), uf=uf, med=MED(b), mod=neckmod(1.0, 1.0), lp=LP())
    sheet(M, b, 1, .5, TBK[3:10], LY, lambda t, y: 0 * np.asarray(t, float) + OB(YJ) - lipd(y), TOP, gain=0, uf=uf)
    hood48(M); return join(M.finish(56))
AK = [0, 25, 50, 75, 80, 86, 100, 113, 118.5, 125, 150]          # degrees round the neck, 0 = back. Rows of the hood from the neck over the crest to the lower edge and under it
HK = [[(0, 0.97, 0.66), (0.28, 0.97, 0.6), (0.5, 0.97, 0.425), (0.64, 0.97, 0.17), (0.65, 0.97, 0.12), (0.655, 0.97, 0.04), (0.65, 0.97, -0.11), (0.605, 0.965, -0.25), (0.575, 0.963, -0.315), (0.54, 0.96, -0.38), (0.35, 0.93, -0.605)],
      [(0, 1.09, 0.655), (0.28, 1.09, 0.6), (0.5, 1.085, 0.43), (0.645, 1.075, 0.17), (0.655, 1.073, 0.12), (0.66, 1.07, 0.04), (0.655, 1.065, -0.11), (0.61, 1.055, -0.25), (0.58, 1.05, -0.315), (0.545, 1.045, -0.38), (0.355, 1.0, -0.61)],
      [(0, 1.2, 0.71), (0.3, 1.2, 0.645), (0.545, 1.195, 0.46), (0.69, 1.18, 0.18), (0.7, 1.178, 0.12), (0.71, 1.175, 0.04), (0.705, 1.165, -0.12), (0.66, 1.15, -0.28), (0.625, 1.14, -0.36), (0.585, 1.13, -0.43), (0.37, 1.06, -0.68)],
      [(0, 1.185, 0.8), (0.34, 1.18, 0.745), (0.61, 1.17, 0.6), (0.77, 1.155, 0.3), (0.78, 1.153, 0.21), (0.79, 1.15, 0.1), (0.785, 1.14, -0.1), (0.73, 1.135, -0.31), (0.69, 1.125, -0.41), (0.65, 1.115, -0.49), (0.405, 1.02, -0.705)],
      [(0, 0.9, 0.84), (0.385, 0.96, 0.825), (0.7, 1.045, 0.74), (0.85, 1.115, 0.47), (0.862, 1.115, 0.39), (0.865, 1.11, 0.24), (0.855, 1.1, -0.07), (0.79, 1.1, -0.36), (0.75, 1.09, -0.49), (0.705, 1.07, -0.57), (0.445, 0.93, -0.71)],
      [(0, 0.905, 0.775), (0.385, 0.965, 0.765), (0.7, 1.045, 0.7), (0.855, 1.11, 0.475), (0.865, 1.11, 0.395), (0.868, 1.108, 0.245), (0.858, 1.098, -0.065), (0.793, 1.098, -0.363), (0.753, 1.087, -0.495), (0.708, 1.065, -0.575), (0.448, 0.925, -0.71)],
      [(0, 0.62, 0.79), (0.42, 0.7, 0.78), (0.77, 0.84, 0.745), (0.915, 1.04, 0.6), (0.925, 1.085, 0.56), (0.92, 1.09, 0.34), (0.905, 1.085, -0.04), (0.85, 1.085, -0.42), (0.81, 1.06, -0.61), (0.755, 0.99, -0.67), (0.5, 0.81, -0.705)],
      [(0, 0.22, 0.715), (0.44, 0.37, 0.712), (0.81, 0.66, 0.7), (0.95, 0.95, 0.665), (0.955, 1.045, 0.655), (0.955, 1.055, 0.44), (0.945, 1.055, 0), (0.9, 1.05, -0.5), (0.86, 1.03, -0.665), (0.775, 0.87, -0.685), (0.545, 0.69, -0.695)],
      [(0, 0.23, 0.61), (0.43, 0.38, 0.61), (0.795, 0.67, 0.605), (0.93, 0.95, 0.6), (0.935, 1.02, 0.6), (0.935, 1.03, 0.44), (0.93, 1.03, 0), (0.88, 1.025, -0.5), (0.84, 1.0, -0.6), (0.755, 0.88, -0.615), (0.53, 0.7, -0.62)]]
HV = [1, 4, 10, 17, 29.6, 30.6, 45, 61.4, 66]; HE = [0, 0, .06, .06, .06, .055, .035, .012, -.03]
AC = [0, 12.5, 25, 37.5, 50, 62.5, 75, 80, 86, 100, 113, 118.5, 125, 137.5, 150]
def hood48(M):
    """hood lying on the back, one closed shape: round the neck like a wide collar, over the shoulders, its two ends on the chest beside the opening"""
    p = P['hod']; a = np.r_[-np.array(AC[:0:-1]), AC]; n = len(a); k = np.r_[-np.array(AK[:0:-1]), AK]; G = []; md = MED(p)
    for r, row in enumerate(HK):
        q = np.array(row, float); q = np.r_[q[:0:-1] * [-1, 1, 1], q]; g = PchipInterpolator(k, q)(a)
        if r > 3:          # never inside the coat: over the shoulder it stays on top, on chest and back in front of it
            for v in g: dy, dz = 1.045 + HE[r] - v[1], .628 + HE[r] - abs(v[2]); (v.__setitem__(1, v[1] + dy) if dy < dz else v.__setitem__(2, v[2] + dz * np.sign(v[2]))) if dy > 0 and dz > 0 else None
        G.append(g)
    G = np.array(G); u = np.abs(a) / 150 * HW
    for r in (6,): G[r] += np.stack([0 * a, 0 * a, np.cos(np.radians(a))], 1) * (.7 * (p.rel(u, np.full(n, HV[r])) - md))[:, None]
    X, Y = p.uv(np.repeat(np.clip(u, .4, HW - .4)[None], len(HV), 0), np.repeat(np.array(HV)[:, None], n, 1)); face(M, G[1:], X[1:], Y[1:], 'c'); i_ = G[:2]; lx, ly = LP().uv(np.stack([15 + 12 * np.sin(np.radians(a) * 3)] * 2), np.stack([0 * a + 5, 0 * a + 25])); M.grid(i_, lx, ly, flip=True)
    for j, s_ in ((-1, 1), (0, -1)):
        o = G[1:, j]; m = len(o); b = np.linspace(o[0], o[-1], m); w = np.radians(150); face(M, np.stack([o, b], 1), np.stack([X[1:, j], X[1:, j] - 14], 1), np.stack([Y[1:, j]] * 2, 1), A3(np.cos(w) * s_, 0, -np.sin(w)))
def dunefront(name, left):
    """one front, 7 columns by 9 rows (3 rows per bone), one closed skin: outside, turned edge, darker inside"""
    M = Mesh(name, 'Torso'); f = P['fr']; ys = np.linspace(YJ, YB, 10); sheet(M, f, 1, .5, FQ, ys, lambda t, y: np.where(np.asarray(t, float) < 1, OFS(y), OF(y)), TOP, wF, lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), .032, 10, ends=(1, 1), uf=UF, med=MED(f), lp=LP())
    if left: M.v = [q * [-1, 1, 1] for q in M.v]; M.f = [q[:, ::-1] for q in M.f]
    return join(M.finish(56))
def duneback():
    """the back, 12 columns by 10 rows, round both corners to a little past the middle of the side, under the fronts"""
    M = Mesh('TravelBack', 'Torso'); b = P['bk']; ys = np.linspace(YJ, YB, 11)
    sheet(M, b, 1, .5, TBK, ys, lambda t, y: np.where(side6(np.asarray(t, float) % 6), OBS(y), OB(y)), TOP, None, lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), .030, 11, ends=(1, 1), uf=lambda t: UBK(np.asarray(t, float)), med=MED(b), lp=LP()); return join(M.finish(56))
TS = [.02, .26, .5, .74, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def sleeve(M, p, pts, ys, th=.034): G = sheet(M, Half(p), .5, .5, TS, ys, limb_off(pts, .45), 1.0, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=5, th=th, lp=LP()); capend(M, Half(p), G[0], h=.040)
dunesleeve = lambda M: sleeve(M, P['slv'], [(1.0, .044), (.85, .078), (.40, .112), (0, .158), (YS, .205)], [1.0, .92, .76, .54, .30, .08, -.10, YS + .04, YS])
# ---------------------------------------------------------------- tunic
TP = [(1.02, .070, .070), (.72, .092, .084), (.40, .096, .084), (.05, .082, .076), (-.25, .066, .066), (-.50, .066, .066), (-.70, .080, .080), (HT_, .090, .090)]
tfull = surf(TP, .040); TSD = lambda y: at_([(1.0, .010), (.42, .012), (.10, .036), (-.34, .062), (-.62, .068), (HT_, .080)], y)
toff = lambda t, y: np.where(side6(np.asarray(t, float) % 6), TSD(y), tfull(t, y) + (.022 * float(S01((-.30 - np.mean(y)) / .3)) * (1 - bul_(np.asarray(t, float) % 3 - 1))))          # below the waist the corners stand off as far as the middle: the trousers lie under it
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def slittunic():
    M = Mesh('SlitTunic', 'Torso'); p = P['tun']; ys = [1.02, .93, .82, .69, APEX, .40, .16, -.08, -.32, -.52, -.70, HT_ + .06, HT_]; vn = vneck(APEX, WIDE, .98)
    for at, w, e in ((lambda T: T, vn, 1), (lambda T: 4 - T, vn, 1), (lambda T: 3 + T, None, 0), (lambda T: 7 - T, None, 0)): sheet(M, p, 1, .5, TF, ys, toff, TOP, lambda T_, y, at=at, w=w: at(w(T_, y) if w else T_), lambda y: .8 * float(S01((1.0 - y) / .2)), .030, 4, tuck=(1, 0), ends=(0, e), uf=UT, med=MED(p), lp=LP(), mod=neckmod(1.0, 1.0, .34))
    shoulders(M, P['shouldt'], .215, lambda x: float(tfull(np.array([2 - x]), 1.0)[0]), lambda x: float(tfull(np.array([5 + x]), 1.0)[0]), 0., .990); a = len(M.v) - 1; flip_(M, a)
    c, ci = P['collar'], P['collarin']; n = 17; q = np.array([0, .12, .5, 1.]); cu = np.linspace(2, 198, n)          # low band round the neck, its ends run on in the line of the V
    def ring(k, d, dy=0): w = np.radians(np.linspace(-1, 1, n) * lerp(157., 160., k)); g = (1 - np.cos(w)) / 2; return np.stack([np.sin(w) * (lerp(.632, .600, k) - d), lerp(1.105 - .055 * g ** 1.6 + dy, .990 - .035 * g, k), np.cos(w) * (lerp(.632, .596, k) - d)], 1)
    O = [ring(k, 0) for k in q]; I = [ring(k, .030) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], ring(0, .015, .010), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
    for j, d in ((0, -1), (-1, 1)): w = np.radians(158) * d; face(M, np.stack([[o[j] for o in O], [i[j] for i in I]], 1), c.uv(np.array([2., 5.]) if j == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
    return M.finish(56)
tunicsleeve = lambda M: sleeve(M, P['tsl'], [(1.0, .028), (.85, .050), (.40, .068), (.10, .088), (YT, .108)], [1.0, .92, .76, .52, .28, .08, YT + .05, YT], .030)
B48 = dict(TravelCoat=(dunecoat, S), TravelFrontR=(lambda: dunefront('TravelFrontR', 0), S), TravelFrontL=(lambda: dunefront('TravelFrontL', 1), S), TravelBack=(duneback, S), **two(S, 'TravelSleeve', 'Arm', dunesleeve), SlitTunic=(slittunic, S), **two(S, 'TunicSleeve', 'Arm', tunicsleeve))
def shirt48(t, l):
    """the tunic, drawn: under the shapes and, with the coat, its sleeves. Neck opening as in the shape"""
    nk = [(128 + s_ * 64 * (WIDE + .02) * float(S01((y - APEX) / (.98 - APEX))) ** .95, (1 - y) * 64) for s_, ys in ((1, (1.1, .98, .9, .8, .7, .62, APEX)), (-1, (.62, .7, .8, .9, .98, 1.1))) for y in ys]
    m = t.rect(-9, -9, 400, 140) * (1 - t.poly(nk, .3)); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m); h = (1 - YT - .04) * 64; m = l.rect(-9, -9, 270, h); l.layer(m, '#e2e2e2', 0); l.ripple(.4, 9, 6, m); m = l.rect(-9, h - 5, 270, h); l.hem(m, .8, .5)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('sand48', shirt48)
    ms = run('sand48', {S: (2048, 2048)}, [paint_v48], B48, [])
    import skirt_48; skirt_48.write(ms, S)
