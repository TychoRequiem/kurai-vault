"""Sand 12 in HD (12-hd.png): long open robe with wide short sleeves, linen waist wrap with a thin cord. Everything for everyone. Sheet v12.
Parts: OpenRobe (shoulders, collar, two fronts to the hip, back to under the wrap), RobeFrontR/L and RobeBack (moved by bones: skirt_12.py), RobeSleeveR/L, LinenWrap (with its cord; belongs to the robe, it covers the place where the back is tucked in).
Drawn: sand12_shirt (dark mesh shirt). Reused: SandHip (7), BaggyLegR/L (43), OpenSandalR/L + BareToesR/L (4).
Order of the layers: front = body, wrap, robe; back = body, robe, wrap. They change places at the middle of the side, under the arm. Both fronts read one painting, mirrored."""
from hd import *
S, K12 = 'v12', 5.0; TOP = 1.02; V = lambda y: (TOP - y) * 64
YJ, YB = -.62, -2.00          # hinge of the moving panels, hem (torso space: just above the middle of the leg)
TA, TB = .38, 3.36; SF, SB = .40, .60          # left edge of the paintings along the outline; the front reaches to SF, the back to SB: they overlap .2 at the side
WINE, LIN = '#664548', '#d0cfcb'
at_ = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
XO = lambda y: at_([(1.02, .355), (.60, .375), (0, .42), (YJ, .455), (YB, .50)], y)          # half of the opening in front
OF = lambda y: at_([(0, .138), (YJ, .148), (-1.0, .186), (-1.4, .216), (YB, .265)], y); OFS = lambda y: at_([(0, .138), (YJ, .148), (-1.0, .210), (-1.4, .280), (YB, .375)], y)          # distance from the body, fronts; at the side it flares more, as drawn, so a leg that goes sideways stays under it
OB = lambda y: at_([(YJ, .082), (-.75, .100), (-1.0, .136), (-1.4, .166), (YB, .215)], y); OBS = lambda y: OFS(y) - .055          # the back: .05 further in, so the front lies over it at the side
UF = lambda t: 64 * (np.asarray(t, float) - TA); UBK = lambda t: 64 * (np.asarray(t, float) - TB); UE = lambda y: 64 * (2 - XO(y) - TA)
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
def tri(t):
    """+1 at the right front corner, -1 at the left one, smooth all round"""
    t = np.asarray(t, float) % 6; return np.where((t >= 1) & (t <= 3), np.cos(np.pi * (t - 1) / 2), -np.cos(np.pi * ((t - 3) % 6) / 4))
WY = -.01; WB = lambda t: np.interp(np.asarray(t, float) % 6, [0, .38, 1.0, 2.0, 3.0, 3.62, 6], [43.5, 43.5, 66, 55, 42.5, 42.5, 43.5])          # top of the wrap, its lower edge in units under that
def paint_v12():
    H = V(YB)
    F, c = pnt('fr', S, 18, 8, 84, H, K12, 1201, smooth=2.4); c.ripple(.08, 9, 6)          # wearer's right front: 0 side, 40 corner, 72-80 opening
    for q in ((42, V(.40), 60, V(.22), 1.3), (42, V(.02), 60, V(-.14), 1.2), (43, V(-.38), 62, V(-.30), 1.0)): crease(c, *q, 2.8, .11)
    for x, y0, y1, d, a in ((20, -.75, -1.95, -3, 1.4), (48, -.60, -2.0, -2, 1.5), (58, -.95, -2.05, 1, 1.1)): softfold(c, x, y0, y1, d, a)
    m = c.poly([(30, V(-1.15)), (35, H + 4), (24, H + 4)], .6); c.shade(m, .90)
    ue = np.interp(c.y, [V(y) for y in (1.02, .60, 0, YJ, YB)], [UE(y) for y in (1.02, .60, 0, YJ, YB)]); e = ue - c.x
    h = H - c.y; turned(c, h, 6.2, c.x); turned(c, c.x - 64 * (SF - TA), 4.6, c.y, sstep(V(.05), V(-.05), c.y))
    turned(c, e, 11.2, c.y); c.H += .5 * np.exp(-((e - 5.5) / 3.6) ** 2)          # the band along the opening, one line with the collar
    c.D *= 1 - .10 * sstep(.8, 0, e); calm(c, .45); fine(F, 1.03, .96, celshade=.26, dirt=.02, wear=.40)
    wb = 64 * (3 + 2 * SB) - 0 + 2 * 64 * (3.4 - TB); B_, c = pnt('bk', S, 470, 8, wb, H, K12, 1202, smooth=2.4); c.ripple(.08, 9, 6); x_ = lambda x: UBK(5 + x)          # middle of the back at 105; x to the wearer's right
    for s_ in (1, -1):
        for a, y0, b, y1, k in ((.92, .44, .52, .24, 1.4), (.90, .16, .50, .10, 1.1)): crease(c, x_(s_ * a), V(y0), x_(s_ * b), V(y1), k, 2.8, .11 * -s_)
    for x, y0, y1, d, a in ((-.80, -.70, -1.95, -3, 1.4), (-.36, -.68, -2.0, -2, 1.4), (.30, -.68, -1.9, 2, 1.3), (.74, -.70, -2.0, 3, 1.5), (-1.2, -.8, -2., -2, 1.2), (1.2, -.8, -2., 2, 1.2)): softfold(c, x_(x), y0, y1, d, a)
    for x, y0, d in ((-.58, -1.2, 1), (.54, -1.05, -1)): m = c.poly([(x_(x), V(y0)), (x_(x) + 7 * d, H + 4), (x_(x) - 3 * d, H + 4)], .6); c.shade(m, .90)
    seamline(c, [(x_(0), 0), (x_(0), H)], (1.7,), .5, .8, .44); h = H - c.y; turned(c, h, 6.2, c.x)
    for e in (c.x - UBK(3 + 1 - SB), UBK(6 + SB) - c.x): turned(c, e, 4.6, c.y, sstep(V(YJ) - 2, V(YJ) + 2, c.y))
    calm(c, .45); fine(B_, 1.03, .96, celshade=.26, dirt=.02, wear=.40)
    A, c = pnt('slv', S, 18, 1040, 256, 82, K12, 1203, True, 2.4); c.ripple(.16, 9, 6)
    for q in ((70, 12, 88, 30, 1.5), (118, 10, 104, 30, 1.4), (196, 12, 214, 30, 1.5), (250, 12, 236, 30, 1.4), (24, 18, 40, 30, 1.0), (12, 44, 20, 64, 1.0), (76, 40, 84, 66, 1.3), (108, 36, 102, 68, 1.2), (206, 40, 212, 66, 1.3), (238, 38, 232, 66, 1.2), (150, 40, 156, 62, 1.0)): crease(c, *q, 2.7, .08)
    seamline(c, [(32, 0), (32, 82)], (1.6,), .5, .7, .36); seamline(c, [(-2, 3.4), (258, 3.4)], (1.6,), .5, .7, .40); turned(c, 82 - c.y, 6.4, c.x); calm(c, .45); fine(A, 1.05, .96, celshade=.26, dirt=.02, wear=.40)
    L, c = pnt('collar', S, 1330, 1040, 200, 27, 3.45, 1204, smooth=1.6); c.ripple(.22, 4, 9); c.H += .9 * np.sin(np.pi * S01(c.y / 27)) ** .8; m = c.rect(-3, -3, 210, 2.4); c.hem(m, 1.0, .7); [stitches(c, [(0, q), (200, q)], (0,)) for q in (3.8,)]; seamline(c, [(0, 23), (200, 23)], (-1.8,), .6); seamline(c, [(100, 0), (100, 27)], (1.6,), .5, .6, .4); calm(c, .45); fine(L, 1.05, .97)
    I, c = pnt('collarin', S, 1330, 1160, 200, 20, 3.2, 1205, smooth=2, col='#b0aeac'); c.ripple(.4, 3, 7); fine(I, .95, .62, twill=0, celshade=.15)
    T, c = pnt('should', S, 1510, 8, 42, 60, 4.0, 1206, smooth=2); c.ripple(.2, 7, 6); calm(c, .45); seamline(c, [(38.6, 0), (38.6, 60)], (-1.6,), .5, .7, .36); fine(T, 1.04, 1.04); lining(S, 1700, 8, 1207, '#7d7876')
    # linen, not dyed with the robe: its own colour is painted
    W, c = pnt('wrp', S, 18, 1484, 384, 60, K12, 1208, True, 1.7, col=LIN, tint=0); t = c.x / 64; c.ripple(.10, 4, 14); vb = WB(t); w_ = tri(t)
    for v0, sl, up in ((36, 7.0, .9), (25, -3.4, .8), (14, 3.0, .8)):          # from below: each turn lies over the one under it
        q = v0 + sl * w_ + .7 * np.sin(t * np.pi / 3 * 3 + v0) + (v0 / 38) * 4.0 * np.exp(-((t - 1.3) / .8) ** 2); d = c.y - q; m = sstep(.25, -.25, d); c.layer(m, LIN, up, tint=0, keep=.55, shadow=.28, sr=1.8); c.H += .5 * np.exp(-((d + 1.1) / .8) ** 2); c.D *= 1 - .24 * np.exp(-((d - .25) / .42) ** 2)
    r = np.random.default_rng(12)
    for u, v, du, dv, a in ((92, 34, 40, 6, .9), (150, 25, -34, 5, .8), (270, 12, 44, 3, .8), (350, 26, -42, 4, .9), (290, 34, 46, -3, .8), (128, 45, 40, -5, .8)): crease(c, u, v, u + du, v + dv, a, 1.5, .06)
    e = vb - c.y; c.D *= 1 - .0 * e; stitches(c, [(x, float(WB(x / 64)) - 2.6) for x in np.linspace(0, 384, 49)], (0,)); c.H += .5 * np.exp(-((e - .7) / .6) ** 2); calm(c, .10); fine(W, 1.0, .95, twill=.020, celshade=.20, wear=.15, dirt=.02)
    C, c = pnt('cord', S, 1510, 280, 100, 8, 5, 1209, smooth=1., col='#202124', tint=0); c.H += .9 * np.sin(np.pi * S01(c.y / 8)) ** .7; stitches(c, [(0, 1.5), (100, 1.5)], (0,)); stitches(c, [(0, 6.5), (100, 6.5)], (0,)); fine(C, 1.1, 1.0, celshade=0, wear=.3, dirt=0)
    N, c = pnt('knot', S, 1510, 350, 24, 24, 6, 1210, smooth=1.4, col='#202124', tint=0); c.H += 1.4 * np.sin(np.pi * S01(c.x / 24)) + 1.0 * np.sin(np.pi * S01(c.y / 24)); [c.fold((q, 12), (12 + (q - 12) * .1, 12 + s_ * 8), w=1.8, amp=1.0, taper=(.3, .1)) for q in (2, 22) for s_ in (1, -1)]; fine(N, 1.1, .98, celshade=.2, wear=.3, dirt=0)
# ---------------------------------------------------------------- robe
bul_ = lambda q: np.sin(np.pi * np.clip(q, 0, 2) / 2).clip(0) ** .5
SD = lambda y: float(np.interp(-np.mean(y), [-.60, -.42, -.20, 0, -YJ], [.016, .020, .070, .128, .148]))          # side of the front: thin beside the arm, over the wrap below
def offF(t, y):
    t = np.asarray(t, float); f = lerp(.058, .132, bul_(t - 1)); return np.where(t < 1, SD(y), lerp(f, OF(y), float(S01((.32 - np.mean(y)) / .32))))
BKP = [(1.02, .118), (.72, .114), (.42, .096), (.05, .076), (-.22, .060)]
def offB(t, y):
    t = np.asarray(t, float) % 6; b = lerp(.050, at_(BKP, y), bul_(t - 4)); return np.where(side6(t), min(SD(y) * .4, .040), b)
FQ = np.array([0, 1, 2, 3, 4, 5, 6, 7])          # side, side, corner (2), 3 on the front, band, edge
def wF(T, y):
    e = 2 - XO(y); return np.interp(T, FQ, [SF, .70, .97, 1.03, lerp(1.03, e - .17, .36), lerp(1.03, e - .17, .70), e - .17, e])
GN = lambda y: .85 * float(S01(abs(np.mean(y) - YJ) / .35))          # no relief at the join
LP = lambda: P['lin']
def flip_(M, a):
    """copy of the pieces added since a to the wearer's left"""
    for i in range(a, len(M.v)): v, u, f = M.v[i] * [-1, 1, 1], M.uv[i], M.f[i]; k = f.min(); M.add(v, u, (f - k)[:, ::-1])
def join(M):
    """robe and fronts meet in one line: same points, same normals"""
    k, ks = [(f(YJ - .12) - f(YJ + .06)) / .18 for f in (OF, OFS)]
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .5: continue
        if v[2] < -(.5 + OF(YJ) - .012) and n[2] < -.5: q = np.array([0, k, -1.])
        elif abs(v[0]) > 1 + OF(YJ) - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([np.sign(v[0]), ks, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
def openrobe():
    M = Mesh('OpenRobe', 'Torso'); f, b = P['fr'], P['bk']; ys = [1.02, .93, .78, .60, .42, .30, .16, 0, -.16, -.32, -.48, YJ]
    sheet(M, f, 1, .5, FQ, ys, offF, TOP, wF, GN, .032, len(ys), ends=(1, 1), uf=UF, med=MED(f), lp=LP())
    sheet(M, f, 1, .5, np.arange(8.), [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: 0 * np.asarray(t, float) + OF(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.034, .034, .046, .062])), TOP, lambda T, y: np.clip(wF(T, YJ), SF + .02, 2 - XO(YJ) - .02), gain=0, uf=UF)          # lip behind the join
    X = np.array([.340, .356, .46, .60, .75, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .006, .009, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.]); G = []
    for x, h in zip(X, H_): a = .5 + float(offF([2 - min(x, .97)], 1.0)[0]); z = .5 + float(offB([5 + min(x, .97)], 1.0)[0]); G.append([(x, y + (h if 0 < i < 6 else min(h, 0) * .4), q) for i, (y, q) in enumerate(((.975, -a + .050), (1.016, -a + .020), (1.030, -a + .075), (1.038, 0), (1.030, z - .075), (1.016, z - .020), (.975, z - .050)))])
    a_, b_ = s_.uv(np.repeat(((X - .34) / .674 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), a_, b_, (0, 1, 0)); flip_(M, 0)
    T = [3.56, 3.97, 4.03, 4.28, 4.62, 5.0, 5.38, 5.72, 5.97, 6.03, 6.44]; sheet(M, b, 1, .5, T, [1.02, .93, .78, .58, .38, .16, -.04, -.22], offB, TOP, gain=.85, uf=lambda t: UBK(np.where(np.asarray(t) < 3, np.asarray(t, float) + 6, t)), med=MED(b), mod=neckmod(1.0, 1.0))
    collar12(M); return join(M.finish(56))
def collar12(M, back=1.215, front=1.075, n=19, base=.90, th=.042):
    """low collar, open in front: its foot lies on the fronts, where the painted band goes on"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .10, .35, .65, 1.]); cu = np.linspace(2, 198, n); rl = lambda k: c.rel(cu, np.full(n, k * 27)) * .7 - MED(c) * .7
    def pt(k, d, dy=0):
        a = np.radians(np.linspace(-1, 1, n) * lerp(147., 146., k)); g = (1 - np.cos(a)) / 2; top = back - (back - front) * g ** 1.6; j = k ** .8; rx = lerp(lerp(.665, .635, g), .672, j); rz = lerp(lerp(.655, .700, g), lerp(.580, .765, g), j); return np.stack([np.sin(a) * (rx - d), lerp(top + dy, base + .065 * g ** 3, k), np.cos(a) * (rz - d)], 1)
    O = [pt(k, -rl(k)) for k in q]; I = [pt(k, th) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], pt(0, th * .5, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
    for a, d in ((0, -1), (-1, 1)): w = np.radians(146.5) * d; face(M, np.stack([[o[a] for o in O], [i[a] for i in I]], 1), c.uv(np.array([2., 5.]) if a == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
def robefront(name, left):
    """one front, 7 columns by 9 rows (3 rows per bone), one closed skin: outside, turned edge, darker inside"""
    M = Mesh(name, 'Torso'); f = P['fr']; ys = np.linspace(YJ, YB, 10); sheet(M, f, 1, .5, FQ, ys, lambda t, y: np.where(np.asarray(t, float) < 1, OFS(y), OF(y)), TOP, wF, lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), .032, 10, ends=(1, 1), uf=UF, med=MED(f), lp=LP())
    if left: v = M.v; M.v = [q * [-1, 1, 1] for q in v]; M.f = [q[:, ::-1] for q in M.f]
    return join(M.finish(56))
def robeback():
    """the back, 12 columns by 10 rows, round both corners to a little past the middle of the side, under the fronts"""
    M = Mesh('RobeBack', 'Torso'); b = P['bk']; T = [4 - SB, 3.70, 3.97, 4.03, 4.34, 4.67, 5.0, 5.33, 5.66, 5.97, 6.03, 6.30, 6 + SB]; ys = np.linspace(YJ, YB, 11)
    sheet(M, b, 1, .5, T, ys, lambda t, y: np.where(side6(np.asarray(t, float) % 6), OBS(y), OB(y)), TOP, None, lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), .030, 11, ends=(1, 1), uf=lambda t: UBK(np.asarray(t, float)), med=MED(b), lp=LP()); return M.finish(56)
SLP = [(1.0, .040), (.85, .070), (.40, .098), (0, .140), (-.28, .184)]; TS = [.02, .33, .66, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def robesleeve(M):
    p = P['slv']; G = sheet(M, p, .5, .5, TS, [1.0, .92, .76, .54, .30, .08, -.12, -.24, -.28], limb_off(SLP, .45), 1.0, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=6, th=.034, lp=LP()); capend(M, p, G[0], h=.040)
WO = lambda t: np.interp(np.asarray(t, float) % 6, [0, .24, .36, .97, 1.03, 2.0, 2.97, 3.03, 3.64, 3.76, 4.0, 5.0, 6.0], [.140, .140, .034, .034, .066, .086, .066, .034, .034, .140, .140, .158, .140])
def linenwrap():
    M = Mesh('LinenWrap', 'Torso'); p = P['wrp']; T = [.02, .24, .36, .97, 1.03, 1.32, 1.6, 1.86, 2.14, 2.4, 2.68, 2.97, 3.03, 3.64, 3.76, 3.97, 4.03, 4.36, 4.68, 5.0, 5.32, 5.64, 5.97, 6.02]; Q = [0, .025, .16, .33, .50, .67, .84, .975, 1.]
    sheet(M, p, 1, .5, T, Q, lambda t, y: WO(t) - .014 * (y in (0, 1.)), 0, gain=.9, tuck=(1, 1), yf=lambda t, q: WY - q * WB(t) / 64, uf=lambda t: 64 * np.asarray(t, float), med=MED(p)); on2 = lambda x, y, u: (x, y, -.5 - float(WO(2 - x)) - u)
    yc = lambda x: -.305 - .035 * x; X = np.linspace(.60, -.60, 9); strip3(M, 'cord', [on2(x, yc(x), .010) for x in X], [(0, 0, -1)] * 9, .072, .022, sub=0)
    for x0, dx, l, w in ((.055, .055, .47, .075), (-.045, -.045, .40, .075)): strip3(M, 'cord', [on2(x0 + dx * q, -.33 - l * q, .030 - .010 * q) for q in np.linspace(0, 1, 4)], [(0, 0, -1)] * 4, w, .018, sub=0)
    pillow(M, P['knot'], A3(*on2(0, -.315, .012)), (.150, .125, .060), n=(4, 4), gain=.5, edge=.72); return M.finish(56)
B12 = dict(OpenRobe=(openrobe, S), RobeFrontR=(lambda: robefront('RobeFrontR', 0), S), RobeFrontL=(lambda: robefront('RobeFrontL', 1), S), RobeBack=(robeback, S), **two(S, 'RobeSleeve', 'Arm', robesleeve), LinenWrap=(linenwrap, S))
def shirt12(t, l):
    """sleeveless dark mesh shirt: a closed dark cloth with a calm net over it, band at the round neck"""
    el = lambda a, b: [(128 + a * np.cos(q), -4 + b * np.sin(q)) for q in np.linspace(0, np.pi, 15)]; nk = el(33, 17); m = t.rect(-9, -9, 400, 140) * (1 - t.poly(nk, .3)); t.layer(m, '#d4d4d6', 0); n = round(t.w / 9.6); u, v = t.x * n / t.w + t.y / 9.6, t.x * n / t.w - t.y / 9.6
    l_ = np.maximum(*(sstep(.95, .45, np.abs((q % 1) - .5) * 9.6 * .7) for q in (u, v))) * m; t.C = lerp(t.C, rgb('#7c7c80'), (.80 * l_)[..., None]); t.H += .4 * l_
    k = t.poly(el(38, 21.5), .3) * (1 - t.poly(nk, .3)) + t.rect(192, -9, 400, 4); k = np.clip(k, 0, 1); t.layer(k, '#9a9a9e', 1, shadow=.3); t.hem(k, 1, .6)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('sand12', shirt12)
    ms = run('sand12', {S: (2048, 2048)}, [paint_v12], B12, [])
    import skirt_12; skirt_12.write(ms, S)
