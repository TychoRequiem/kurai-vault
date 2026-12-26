"""Mist 18 in HD (18-hd.png): slate wrap coat to the knee, broad dark collar band that runs on down the front edge to the hem, wide sleeves; dark waist band with a pale rope. Everything for everyone. Sheet v18 (the strip along the bottom is free for the accessories).
Parts: TideCoat (body to the hinge, collar band behind the neck), TideCoatFront and TideCoatBack (whole panels round both corners, moved by bones: skirt_18.py), TideSleeveR/L, TideSash (waist band with rope, a dye of its own), TideNeck (close neck of the drawn undershirt).
Construction after sand_52hd.py (body) and sand_12hd.py (panels round the corner). Body and panels read ONE painting in two strips, so the dark edge is one line from the neck to the hem. The wearer's left front lies on top.
The dark band and the rope are painted, not dyed: the coat can change colour without them."""
from hd import *
from scipy.interpolate import PchipInterpolator
S, K8 = 'v18', 4.85; TOP = 1.02; V = lambda y: (TOP - y) * 64
YB, YJ = -2.06, -.50          # hem; hinge of the moving panels: higher than Sand (-.62), just under the sash, so a raised thigh meets moving cloth and not the still coat
DARK, ROPE = '#0a1b38', '#a2a8b3'          # painted, not dyed: in the game the same as a dye of #2b3444 and #c6c9cf (worked out from pre() in cloth.py). c.Cl = 1: undyed, but cloth; without it hq.put makes undyed paint smooth as leather (rough .56), which shone brown in the sun
DARK2 = '#091120'
TA, TB = .40, 3.40; WS = 3.2 * 64          # each strip runs .1 past the middle of both sides
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(-.46, .083), (YJ, .086), (-.75, .102), (-1.0, .126), (-1.4, .168), (YB, .235)]; O_ = lambda y: pk(OQ, y)          # distance from the body, front and back
SQ = [(1.0, .046), (.60, .050), (.12, .044), (.0, .030), (-.24, .030), (-.38, .060), (YJ, .084), (-.75, .104), (-1.0, .132), (-1.4, .205), (YB, .315)]; SD = lambda y: pk(SQ, y)          # the sides: thin beside the arm, wide below the hand
DP = [(1.02, .118, .118), (.72, .126, .114), (.42, .128, .106), (.20, .138, .118), (.12, .132, .114), (.05, .084, .080), (-.20, .070, .070), (-.40, .078, .078), (YJ, .086, .086)]          # it hangs over the sash a little
APEX, WIDE = .44, .335; NK = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (.98 - APEX)) ** .95          # neck opening
BW = .31; BU = BW * 64          # width of the dark band
FX = lambda x: 64 * (2 - np.asarray(x, float) - TA); BX = lambda x: 64 * (5 + np.asarray(x, float) - TB)          # x on the body -> across the painting
CX_ = PchipInterpolator([-2.3, YB, -1.2, YJ, -.20, .04, .24, APEX], [.665, .65, .60, .555, .535, .455, .245, 0.])          # edge of the upper front, from the neck to the hem
WT, WB = .055, -.44; WH = (WT - WB) * 64; RY = -.175          # sash, top and bottom; height of the rope
# ---------------------------------------------------------------- paint
def calm(c, k=.45):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def softfold(c, x, y0, y1, d, a, w=3.0):
    q = S01((c.y - V(y0)) / (V(y1) - V(y0))); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def dash(c, d, q, m):
    g = np.exp(-(d / .36) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def turned(c, e, w, q, m=1., st=1.5):
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.1, keep=.55, shadow=.62, sr=1.9); c.D *= 1 - .46 * np.exp(-((e - w - .1) / .5) ** 2) * m; dash(c, e - w + st, q, m)
def seam_(c, pts, offs=(1.7,), w=.55, depth=.9, a=.50):
    c.seam(pts, depth, w, False); ink(c, pts, w * .9, a)
    if offs: stitches(c, pts, offs)
def line_(c, pts, plus):
    from scipy.spatial import cKDTree
    A = np.array(pts, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(A, axis=0).T))]; s = np.arange(0, L[-1], .12); d, i = cKDTree(np.stack([np.interp(s, L, A[:, k]) for k in (0, 1)], 1)).query(np.stack([c.x.ravel(), c.y.ravel()], 1), distance_upper_bound=34); d = np.minimum(d, 34).reshape(c.x.shape); return np.where(plus, d, -d), s[np.minimum(i, len(s) - 1)].reshape(c.x.shape)
def wedge(c, x, y0, d, l, w=4.2):
    m = c.poly([(x, V(y0)), (x + d + w / 2, V(y0) + l), (x + d - w / 2, V(y0) + l)], .7); c.shade(m * sstep(V(y0) + l + 1, V(y0) + l * .45, c.y), .80)
def band(c, e, q, m):
    """the dark band along an edge: a double layer that lies on the coat, a row of stitches along both sides"""
    k = sstep(-.25, .25, e) * sstep(BU + .22, BU - .22, e) * m; T0 = c.T.copy(); c.layer(k, DARK, 1.5, tint=0, keep=.35, shadow=.62, sr=2.3); c.T = lerp(T0, 0., sstep(.35, .85, e) * sstep(BU - .38, BU - .88, e) * m)          # the dye stops inside the dark: no undyed brown rim
    c.Cl = np.maximum(getattr(c, 'Cl', 0), k); c.H += .45 * np.exp(-((e - BU / 2) / (BU * .42)) ** 4) * k
    c.D *= 1 - .42 * np.exp(-((e - BU - .35) / .55) ** 2) * m; [dash(c, e - a, q, k) for a in (1.7, BU - 1.7)]
def paint_v18():
    H = V(YB); y_ = lambda c: TOP - c.y / 64
    F, c = pnt('cfr', S, 18, 8, WS, H, K8, 1801, smooth=2.4); c.ripple(.10, 9, 6); below = sstep(V(YJ) - 2, V(YJ) + 2, c.y)          # 38.4 / 166.4 = corners, 102.4 = middle
    turned(c, H - c.y, 6.2, c.x); [turned(c, e, 4.6, c.y, below) for e in (c.x, WS - c.x)]; seam_(c, [(6.6, V(.26)), (6.6, V(YJ))], (-1.6,)); seam_(c, [(WS - 6.6, V(.26)), (WS - 6.6, V(YJ))], (1.6,))
    ed = lambda s_: [(float(FX(s_ * NK(y))), V(y)) for y in np.linspace(1.05, APEX, 11)]; y = y_(c)
    # lower front with its band, then the upper front over it
    e, q = line_(c, ed(1) + [(float(FX(-.18)), V(APEX - .22))], c.x < np.where(y > APEX, FX(NK(y)), FX(0) + (APEX - y) * 52)); band(c, e, q, sstep(V(.16), V(.20), c.y) * sstep(FX(0) + 16, FX(0) + 12, c.x))
    low = np.r_[np.linspace(APEX, YJ, 34), np.linspace(YJ - .1, -2.2, 14)]; P_ = ed(-1) + [(float(FX(CX_(a))), V(a)) for a in low[1:]]; e, q = line_(c, P_, c.x > np.where(y > APEX, FX(-NK(y)), FX(CX_(np.clip(y, -2.3, APEX)))))
    on_ = sstep(-.25, .25, e); c.layer(on_ * sstep(FX(0) + 60, FX(0) + 30, c.x), CLO, 1.4, keep=.0, shadow=.75, sr=2.6)
    # folds: from the armpits, over the sash, under the sash
    for a in ((44, V(.42), 60, V(.28), 1.4), (161, V(.44), 136, V(.28), 1.4), (160, V(.20), 138, V(.12), 1.0), (44, V(.18), 58, V(.10), 1.0)): crease(c, *a, 2.8, .11)
    for x, d, l in ((46, 5, 15), (118, -2, 11), (142, -4, 14), (158, -5, 16)): softfold(c, x, -.02, .02 + l / 40, d, 1.0, 3.2)
    for x, y0, y1, d, a in ((48, -.50, -1.85, -3, 1.3), (112, -.62, -1.7, 3, 1.5), (134, -.52, -1.95, 5, 1.4), (154, -.60, -1.9, 4, 1.4), (24, -.55, -1.9, -3, 1.2), (182, -.55, -1.9, 3, 1.2)): softfold(c, x, y0, y1, d, a)
    for x, d, l in ((50, -3, 26), (108, 5, 34), (128, 4, 22), (156, 4, 32)): wedge(c, x, -.42, d, l)
    m = c.poly([(100, V(-.62)), (126, V(-1.62)), (123.5, V(-1.60))], .6); c.shade(m, .70)          # the long flat fold that starts beside the band, as drawn
    for x, y0, d in ((146, -1.05, 1), (54, -1.15, -1)): m = c.poly([(x, V(y0)), (x + 7 * d, H + 4), (x - 3 * d, H + 4)], .6); c.shade(m, .90)
    c.D *= 1 - .50 * np.exp(-((e + .3) / .55) ** 2); band(c, e, q, 1.)
    calm(c); fine(F, 1.05, .97, celshade=.34, dirt=.015, wear=.45)
    B, c = pnt('cbk', S, 1036, 8, WS, H, K8, 1802, smooth=2.4); c.ripple(.10, 9, 6); below = sstep(V(YJ) - 2, V(YJ) + 2, c.y); x_ = lambda x: float(BX(x))
    turned(c, H - c.y, 6.2, c.x); [turned(c, e, 4.6, c.y, below) for e in (c.x, WS - c.x)]; seam_(c, [(6.6, V(.26)), (6.6, V(YJ))], (-1.6,)); seam_(c, [(WS - 6.6, V(.26)), (WS - 6.6, V(YJ))], (1.6,))
    for s_ in (1, -1): [crease(c, x_(s_ * a), V(y0), x_(s_ * b), V(y1), k, 3.2, .11 * -s_) for a, y0, b, y1, k in ((.92, .44, .54, .30, 1.1), (.90, .18, .56, .11, 1.0))]
    for x, d, l in ((-.86, 5, 15), (-.45, 3, 11), (.20, -2, 10), (.55, -3, 12), (.88, -5, 15)): softfold(c, x_(x), -.02, .02 + l / 40, d, .8, 3.2)
    for x, y0, y1, d, a in ((-.80, -.52, -1.9, -4, 1.5), (-.38, -.60, -2.0, -2, 1.2), (.36, -.60, -2.0, 2, 1.2), (.78, -.52, -1.9, 4, 1.5), (-1.22, -.55, -1.9, -3, 1.2), (1.22, -.55, -1.9, 3, 1.2)): softfold(c, x_(x), y0, y1, d, a)
    for x, d, l in ((-.84, -3, 30), (-.44, -2, 20), (.42, 3, 24), (.80, 4, 32)): wedge(c, x_(x), -.42, d, l)
    for x, y0, d in ((-.60, -1.2, -1), (.56, -1.1, 1)): m = c.poly([(x_(x), V(y0)), (x_(x) + 7 * d, H + 4), (x_(x) - 3 * d, H + 4)], .6); c.shade(m, .90)
    seam_(c, [(x_(0), 0), (x_(0), H)]); calm(c); fine(B, 1.05, .97, celshade=.34, dirt=.015, wear=.45)
    # sleeve, half way round: 0 = inside, 32-96 = front (and back), 128 = outside
    h = (1 - YS) * 64; A, c = pnt('slv', S, 18, 1000, 128, h, K8, 1803, smooth=2.4); c.ripple(.14, 9, 6)
    for a in ((24, 22, 52, 38, 1.4), (104, 16, 84, 32, 1.3), (36, 44, 44, 84, 1.4), (84, 40, 80, 88, 1.3), (108, 46, 112, 86, 1.2), (60, 56, 60, 90, 1.0), (12, 50, 16, 84, .9)): crease(c, *a, 2.9, .07)
    m = c.poly([(70, 34), (78, h + 4), (67, h + 4)], .6); c.shade(m, .88); m = c.poly([(100, 40), (110, h + 4), (101, h + 4)], .6); c.shade(m, .90)
    seam_(c, [(127.6, 0), (127.6, h)], ()); turned(c, h - c.y, 6.6, c.x); calm(c); fine(A, 1.05, .97, celshade=.34, dirt=.015, wear=.45)
    # collar band behind the neck, its inside, shoulders, lining
    L, c = pnt('collar', S, 680, 1000, 200, BU, 3.9, 1804, smooth=1.6, col=DARK, tint=0); c.Cl = 1; c.ripple(.22, 4, 9); c.H += .7 * np.sin(np.pi * S01(c.y / BU)) ** .8; [dash(c, e - 1.7, c.x, 1.) for e in (c.y, BU - c.y)]; seam_(c, [(100, 0), (100, BU)], ()); calm(c); fine(L, 1.06, .98, celshade=.2, wear=.4)
    I, c = pnt('collarin', S, 680, 1110, 200, 20, 3.2, 1805, smooth=2, col=DARK2, tint=0); c.Cl = 1; c.ripple(.4, 3, 7); fine(I, 1.02, .70, twill=0, celshade=.15)
    T, c = pnt('should', S, 1480, 1000, 42, 60, 3.6, 1806, smooth=2); c.ripple(.2, 7, 6); calm(c); fine(T, 1.05, 1.05); lining(S, 1660, 1000, 1807, '#7d7876')
    N, c = pnt('nek', S, 680, 1200, 200, 14, 3.6, 1808, smooth=1.4); c.ripple(.2, 3, 8); seam_(c, [(0, 9.6), (200, 9.6)], (-1.6,)); fine(N, 1.05, .9, celshade=.2)
    # waist band: one broad piece of cloth, pulled in a little by the rope
    W, c = pnt('sah', S, 18, 1510, 384, WH, 5.0, 1809, True, 1.7); c.ripple(.10, 4, 12); r_ = (WT - RY) * 64
    for u, v, du, dv, a in ((40, r_ - 5, 26, -5, 1.0), (150, r_ - 6, -30, -3, .9), (110, r_ + 6, 34, 4, 1.0), (58, r_ + 7, -20, 5, .8), (232, r_ - 5, 34, -4, .9), (340, r_ - 6, -36, -4, .9), (300, r_ + 6, 40, 4, .9), (246, r_ + 7, 22, 5, .8)): crease(c, u, v, u + du, v + dv, a, 1.8, .06)
    c.D *= 1 - .34 * np.exp(-((c.y - r_) / 3.4) ** 2)          # the shadow of the rope
    for e in (c.y, WH - c.y): turned(c, e, 3.4, c.x)
    calm(c, .4); fine(W, 1.04, .97, twill=.028, celshade=.28, wear=.35, dirt=.02)
    # rope, painted: three strands
    R_, c = pnt('rop', S, 680, 1290, 192, 11, 5, 1810, smooth=1., col=ROPE, tint=0); c.Cl = 1; f = np.abs(np.sin(np.pi * (c.x + 1.15 * c.y) / 6.4)); c.H += 1.5 * f ** .6; c.D *= 1 - .42 * np.exp(-(f / .22) ** 2); c.D *= 1 - .16 * np.abs(c.y / 11 - .5) ** 2 * 4; c.H += .10 * np.sin(2 * np.pi * (c.x * .5 - c.y * .9)); calm(c, .12); fine(R_, 1.0, 1.0, twill=0, celshade=.10, wear=.1, dirt=.03)
    Q, c = pnt('tuf', S, 1480, 1250, 24, 16, 6, 1811, smooth=1., col='#9aa0ab', tint=0); c.Cl = 1; f = np.abs(np.sin(np.pi * (c.x + .8 * np.sin(c.y * .5)) / 2.6)); c.H += .9 * f; c.D *= 1 - .34 * np.exp(-(f / .25) ** 2); calm(c, .12); fine(Q, 1.02, .90, twill=0, celshade=.1, wear=.1, dirt=.03)
# ---------------------------------------------------------------- coat
full = surf(DP, .040); low = lambda y: float(S01((-.26 - np.mean(y)) / .20)); GN = lambda y: .85 * float(S01((np.mean(y) - YJ) / .4)) * float(np.interp(np.mean(y), [-.05, .10], [.35, 1.]))          # no relief at the join: there both edges are straight lines
def sides(t, y): t = np.asarray(t, float); return np.where(side6(t % 6), SD(y), lerp(full(t, max(np.mean(y), YJ)), O_(y) + 0 * t, low(y)))
UF = lambda t: 64 * (np.asarray(t, float) - TA); UBK = lambda t: 64 * (np.asarray(t, float) - TB)
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def join(M):
    """coat and panels meet in one line: same points, same normals"""
    k, ks = [(f(YJ - .12) - f(YJ + .06)) / .18 for f in (O_, SD)]
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .55: continue
        if n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])])
        elif abs(v[0]) > 1 + SD(YJ) - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([np.sign(v[0]), ks, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
def tidecoat():
    M = Mesh('TideCoat', 'Torso'); f, b = P['cfr'], P['cbk']; ys = [1.02, .945, .86, .75, .60, APEX, .30, .20, .12, .05, -.20, -.32, -.42, YJ]; vn = vneck(APEX, WIDE, .98); w = lambda T, y: vn(T, y) if y > 0 else T; id_ = lambda T, y: T
    for at, p, uf, wp in ((lambda T: T, f, UF, w), (lambda T: 4 - T, f, UF, w), (lambda T: 3 + T, b, UBK, id_), (lambda T: 7 - T, b, UBK, id_)):          # each from the middle of the side to the middle
        sheet(M, p, 1, .5, TF, ys, sides, TOP, lambda T, y, at=at, wp=wp: at(wp(T, y)), GN, .034, 5, tuck=(1, 0), ends=(0, 1 if p is f else 0), lp=P['lin'], uf=uf, med=MED(p))
    X0 = .295; X = np.array([X0, X0 + .025, .42, .56, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder: one smooth piece from front to back
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f_, b_ = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f_ + .050), (1.016, -f_ + .020), (1.030, -f_ + .075), (1.038, 0), (1.030, b_ - .075), (1.016, b_ - .020), (.975, b_ - .050)))])
        G = np.array(G); a_, c_ = s_.uv(np.repeat(((X - X0) / (1.014 - X0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, c_, (0, 1, 0))
    collar18(M)
    for p, uf, a in ((f, UF, .5), (b, UBK, 3.5)): sheet(M, p, 1, .5, [a, a + .47, a + .53, a + 1.0, a + 1.5, a + 2.0, a + 2.47, a + 2.53, a + 3.0], [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(YJ), O_(YJ)) - float(np.interp(-np.mean(y), [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.034, .032, .040, .048])), TOP, gain=0, uf=uf)          # lip behind the top of each panel: no light through the join
    return join(M.finish(56))
IN_ = [(0, 1.245, .700), (.42, 1.235, .565), (.68, 1.20, .20), (.705, 1.155, -.15), (.60, 1.10, -.42), (.46, 1.048, -.575), (.336, .992, -.646)]          # collar band: inner edge, from the middle of the back to the front
OUT = [(0, 1.020, .655), (.52, 1.030, .645), (.82, 1.048, .40), (.875, 1.050, .05), (.85, 1.044, -.30), (.785, 1.030, -.56), (.690, .990, -.646)]          # its outer edge
def collar18(M, n=12, th=.040):
    """the dark band lies on the shoulders and stands up behind the neck; in front it meets the painted band. Room inside: radius .67 for the headband at the neck"""
    c, ci = P['collar'], P['collarin']; s = np.linspace(0, 1, n)
    def path(Q): Q = np.array(Q); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; return np.stack([PchipInterpolator(L / L[-1], Q[:, i])(s) for i in range(3)], 1)
    two_ = lambda A: np.vstack([A[::-1] * [-1, 1, 1], A[1:]]); a, b = two_(path(IN_)), two_(path(OUT)); m = len(a); u = np.linspace(2, 198, m); t = np.gradient(a + b, axis=0); nr = np.cross(t, b - a); nr /= np.linalg.norm(nr, axis=1, keepdims=True); nr *= np.sign(nr[m // 2] @ np.array([0, .3, 1.]))
    q = np.array([0, .12, .5, .88, 1.]); up = np.array([.0, .016, .024, .014, -.022]); O = np.stack([a + (b - a) * k + nr * h for k, h in zip(q, up)]); d = a * [1, 0, 1]; d /= np.linalg.norm(d, axis=1, keepdims=True); X = c.uv(u, 0)[0]
    face_out = lambda G, x, y, o: M.grid(G, x, y, flip=((np.cross(G[0][m // 2 + 1] - G[0][m // 2], G[1][m // 2] - G[0][m // 2]) @ o) > 0))
    face_out(O, X, c.uv(0, q * BU)[1], nr[m // 2]); I = np.stack([a - d * th + [0, -.010, 0], np.stack([(a - d * th)[:, 0], np.minimum(a[:, 1] - .02, .97), (a - d * th)[:, 2]], 1)])
    face_out(np.stack([O[0], a - d * th * .5 + [0, .008, 0], I[0]]), X, c.uv(0, np.array([0, 1.2, 2.4]))[1], np.array([0, 1., 0])); face_out(I, ci.uv(u, 0)[0], ci.uv(0, np.array([1., 18.]))[1], -d[m // 2])
def panel_(name, back):
    """one whole panel round both corners, 12 columns by 10 rows, one closed skin: outside, turned edge, lining. The front lies over the back in the middle of the side. Bones: skirt_18.py"""
    M = Mesh(name, 'Torso'); p = P['cbk' if back else 'cfr']; T = np.array([.40, .70, .97, 1.03, 1.34, 1.67, 2.0, 2.33, 2.66, 2.97, 3.03, 3.30, 3.60]) + 3 * back; mid = .5 + 3 * back
    def off(t, y):
        t = np.asarray(t, float); past = np.maximum(mid + .06 - t, t - (mid + 3 - .06)).clip(0) / .16; g = float(S01((YJ - np.mean(y)) / .30)); return np.where(side6(t % 6), SD(y) + (-.034 - .012 * g if back else .020 * g) * past.clip(0, 1), O_(y))
    sheet(M, p, 1, .5, T, np.linspace(YJ, YB, 11), off, TOP, None, lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), .030, 11, ends=(1, 1), uf=UBK if back else UF, med=MED(p), lp=P['lin']); return join(M.finish(56))
YS = -.52; TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def tidesleeve(M):
    p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [1.004, .93, .78, .56, .32, .10, -.12, -.32, -.485, YS], limb_off([(1.0, .032), (.86, .056), (.50, .084), (.12, .126), (-.12, .164), (-.32, .202), (YS, .246)], .16), 1.0, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=7, th=.034, lp=P['lin']); capend(M, p, G[0], h=.036)
# ---------------------------------------------------------------- sash, rope, neck
WO = lambda t: np.interp(np.asarray(t, float) % 6, [0, .97, 1.03, 2.0, 2.97, 3.03, 3.97, 4.03, 5.0, 5.97, 6.0], [.052, .056, .102, .116, .102, .056, .056, .098, .110, .098, .052])
def SO(t, y): t = np.asarray(t, float); return np.where(side6(t % 6), np.maximum(WO(t), SD(y) + .030), np.maximum(WO(t), 0)) - .016 * float(np.exp(-((np.mean(y) - RY) / .07) ** 2))
def tube(M, p, pts, nr, r, u0=0., n=5, arc=230, v=(.6, 10.4)):
    """rope along 3D points: the outer side of a round section, open towards the cloth"""
    pts, nr = np.asarray(pts, float), np.asarray(nr, float); t = np.gradient(pts, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nr = nr - t * (nr * t).sum(1, keepdims=True); nr /= np.linalg.norm(nr, axis=1, keepdims=True); a = np.cross(t, nr); an = np.radians(np.linspace(-arc / 2, arc / 2, n)); r = np.broadcast_to(r, len(pts))[:, None]
    G = np.stack([pts + r * (np.cos(k) * nr + np.sin(k) * a) for k in an]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; j = n // 2; f = np.cross(G[j, 1] - G[j, 0], G[j + 1, 0] - G[j, 0]) @ nr[0]; M.grid(G, p.uv(u0 + s * U, 0)[0], p.uv(0, np.linspace(*v, n))[1], flip=f > 0)
def tidesash():
    M = Mesh('TideSash', 'Torso'); p = P['sah']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [WT, WT - .025, -.09, RY, -.26, WB + .025, WB], lambda t, y: SO(t, y) - (.014 if y in (WT, WB) else 0), WT, gain=.8, tuck=(1, 1), uf=lambda t: 64 * np.asarray(t, float), med=MED(p))
    r = P['rop']; ry = lambda t: RY - .022 * np.exp(-((np.asarray(t) - 2.0) / .5) ** 2)
    for q in ((.0, .5, .93, 1.0, 1.07, 1.4, 1.7, 2.0), (2.0, 2.3, 2.6, 2.93, 3.0, 3.07, 3.5, 4.0 - .07), (3.93, 4.0, 4.07, 4.5, 5.0, 5.5, 5.93, 6.0)):
        q = np.array(q); x, z = outline(q % 6, 1, .5, np.array([float(SO([a], RY)[0]) for a in np.where(np.isin(q, (1., 3., 4.)), q + np.where(q == 3, -.03, .03), q)]) + .012); pts = np.stack([x, ry(q), z], 1); n_ = np.cross([0, 1, 0], np.gradient(pts, axis=0)); n_ *= np.sign((n_ * pts * [1, 0, 1]).sum(1, keepdims=True)); tube(M, r, pts, n_, .043)
    zf = lambda x, y, u: (x, y, -.5 - float(SO([2 - x], y)[0]) - u); y0 = float(ry(2.0)); front = [(0, 0, -1.)]
    for x, l in ((.055, .0), (0., .008), (-.055, .0)): tube(M, r, [zf(x * .8, y0 + .088, .012), zf(x, y0 + .060, .062 + l), zf(x, y0, .092 + l), zf(x, y0 - .060, .062 + l), zf(x * .8, y0 - .088, .012)], [(0, .9, -.4), (0, .6, -.8), (0, 0, -1), (0, -.6, -.8), (0, -.9, -.4)], .036, 6 + x * 60, arc=250)          # knot: three turns round the rope
    for s_, l in ((1, .205), (-1, .235)):
        ye = y0 - .05 - l; tube(M, r, [zf(s_ * (.030 + .075 * k), y0 - .05 - l * k, .036) for k in (0, .35, .7, 1.)], front * 4, .034, 40)
        x = s_ * .105; tube(M, r, [zf(x - .050, ye - .010, .020), zf(x - .022, ye - .008, .052), zf(x + .022, ye - .006, .052), zf(x + .050, ye - .004, .020)], [(-.8, 0, -.5), (-.2, 0, -1), (.2, 0, -1), (.8, 0, -.5)], .036, 70, arc=260); pillow(M, P['tuf'], A3(*zf(x + s_ * .006, ye - .078, .012)), (.092, .115, .052), n=(3, 3), gain=.4, edge=.70)          # small knot and a frayed end
    return M.finish(56)
def tideneck():
    M = Mesh('TideNeck', 'Torso'); p = P['nek']; n = 25; a = np.linspace(0, 2 * np.pi, n); u = np.abs((np.linspace(0, 2, n) + 1) % 2 - 1) * 198 + 1; ring_ = lambda y, r: np.stack([np.sin(a) * r, 0 * a + y, np.cos(a) * r], 1)
    G = np.stack([ring_(1.145, .590), ring_(1.160, .618), ring_(1.145, .636), ring_(1.05, .634), ring_(.985 - .055 * S01((-np.cos(a) - .86) / .06), .595 + .045 * S01((-np.cos(a) - .5) / .3)[:, None][:, 0])]); X = p.uv(u, 0)[0]; M.grid(G, X, p.uv(0, np.array([.3, 1.4, 2.6, 8.5, 13.6]))[1], flip=(np.cross(G[2][1] - G[2][0], G[3][0] - G[2][0]) @ (G[2][0] * [1, 0, 1])) > 0); return M.finish(56)
def shirt18(t, l):
    """dark undershirt with a close neck and long sleeves, drawn: it shows in the V and at the wrist"""
    m = t.rect(-9, -9, 400, 140); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m); [crease(t, *q) for q in ((104, 30, 122, 40, 1.0, 2.4), (150, 26, 134, 38, 1.0, 2.4))]
    h = 1.78 * 64; m = l.rect(-9, -9, 270, h); l.layer(m, '#e2e2e2', 0); l.ripple(.4, 9, 6, m); m = l.rect(-9, h - 7, 270, h); l.hem(m, .8, .5); l.seam([(-2, h - 7), (258, h - 7)], .5, .5, True, 1.4)
B18 = dict(TideCoat=(tidecoat, S), TideCoatFront=(lambda: panel_('TideCoatFront', 0), S), TideCoatBack=(lambda: panel_('TideCoatBack', 1), S), **two(S, 'TideSleeve', 'Arm', tidesleeve), TideSash=(tidesash, S), TideNeck=(tideneck, S))
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('mist18', shirt18)
    ms = run('mist18', {S: (2048, 2048)}, [paint_v18], B18, [])
    import skirt_18; skirt_18.write(ms, S)