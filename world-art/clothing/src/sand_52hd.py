"""Sand 52 in HD (52-hd.png): long dark wrap robe with a high collar, long sleeves and a diagonal closing, split at both sides; broad linen waist wrap. Everything for everyone. Sheet v52 (the strip along the bottom is free for the accessories).
Parts: HighRobe (body and collar, ends at the hip), HighRobeFront and HighRobeBack (whole panels, moved by bones: skirt_52.py, the same grid as Sand 7), HighSleeveR/L, RobeSash (the waist wrap, a dye of its own). Reused: SandGatherHip, SandOpenSandalR/L, SandFootR/L (sandshared), BaggyLegR/L (43, l43).
Construction after sand_07hd.py: body and panels read ONE painting in two strips (front, back). The robe is whole under the sash, so either can be worn without the other. The wearer's left front lies on top."""
from hd import *
from scipy.interpolate import PchipInterpolator
S, K5 = 'v52', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
YB = -2.12; SLIT = -.40; YJ = -.62          # hem, top of the slits, hinge of the moving panels: as Sand 7, so its bones and cloth entry fit
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(-.55, .086), (-.80, .100), (-1.0, .116), (-1.4, .152), (YB, .216)]; O_ = lambda y: pk(OQ, y)          # distance from the body, from the waist down (Sand 7)
DP = [(1.02, .118, .118), (.72, .124, .114), (.42, .124, .104), (.16, .132, .112), (.08, .126, .108), (.01, .082, .080), (-.20, .070, .070), (-.45, .076, .076), (-.60, .086, .086)]          # it hangs over the sash a little
SQ = [(1.0, .048), (.60, .052), (.12, .046), (.0, .026), (-.46, .024), (-.60, .016)]; SD = lambda y: pk(SQ, y)          # the sides, beside the arms
EQ = [(SLIT, .50), (-.46, .68), (-.52, .87), (-.57, .985), (YJ, 1.03), (-1.0, 1.04), (YB, 1.10)]; E_ = lambda y: pk(EQ, y)          # edge of the slit along the outline: .5 = middle of the side, 1 = corner
APEX, WIDE = .66, .30; NK = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (.98 - APEX)) ** .95          # neck opening
FX = lambda x: 96 - 64 * np.asarray(x, float); BX = lambda x: 288 + 64 * np.asarray(x, float)          # x on the body -> across the painting, front and back
CX_ = PchipInterpolator([-2.2, YB, -1.2, YJ, -.46, -.10, .08, .28, .48, APEX], [.555, .56, .635, .70, .72, .73, .69, .54, .30, 0.])          # edge of the upper front, from the neck to the hem
WT, WB = .03, -.46; WH = (WT - WB) * 64          # sash, top and bottom
# ---------------------------------------------------------------- paint
def calm(c, k=.45):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def softfold(c, x, y0, y1, d, a, w=3.0):
    q = S01((c.y - V(y0)) / (V(y1) - V(y0))); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def dash(c, d, q, m):
    """row of stitches where d = 0, along q"""
    g = np.exp(-(d / .36) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)          # thread in the colour of the cloth, as on the approved outfits
def turned(c, e, w, q, m=1., st=1.5):
    """turned edge: e = distance from the edge, w = its width, stitches st inside its inner line"""
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.1, keep=.55, shadow=.62, sr=1.9); c.D *= 1 - .46 * np.exp(-((e - w - .1) / .5) ** 2) * m; dash(c, e - w + st, q, m)
def seam_(c, pts, offs=(1.7,), w=.55, depth=.9, a=.50):
    c.seam(pts, depth, w, False); ink(c, pts, w * .9, a)
    if offs: stitches(c, pts, offs)
def line_(c, pts, plus):
    """distance from a line (plus where the mask says so) and the place along it"""
    from scipy.spatial import cKDTree
    A = np.array(pts, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(A, axis=0).T))]; s = np.arange(0, L[-1], .12); d, i = cKDTree(np.stack([np.interp(s, L, A[:, k]) for k in (0, 1)], 1)).query(np.stack([c.x.ravel(), c.y.ravel()], 1), distance_upper_bound=20); d = np.minimum(d, 20).reshape(c.x.shape); return np.where(plus, d, -d), s[np.minimum(i, len(s) - 1)].reshape(c.x.shape)
def wedge(c, x, y0, d, l, w=4.2):
    """flat pointed shadow under a gather, as drawn: starts narrow at (x, y0)"""
    m = c.poly([(x, V(y0)), (x + d + w / 2, V(y0) + l), (x + d - w / 2, V(y0) + l)], .7); c.shade(m * sstep(V(y0) + l + 1, V(y0) + l * .45, c.y), .80)
def paint_v52():
    """across: u = 64 * (t - .5). 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(YB); J, c = split('rob', S, [(18, 8), (1004, 8)], 384, H, K5, 5201); c.ripple(.10, 9, 6)
    # the lower front with its neck band, then the upper front over it
    ed = lambda s_: [(float(FX(s_ * NK(y))), V(y)) for y in np.linspace(1.03, APEX, 9)]
    y_ = TOP - c.y / 64; e, q = line_(c, ed(1) + [(float(FX(-.12)), V(APEX - .12))], c.x < np.where(y_ > APEX, FX(NK(y_)), 96 + (APEX - y_) * 64)); f_ = sstep(132, 122, c.x); turned(c, e, 5.8, q, sstep(-.2, .2, e) * f_ * sstep(V(.45), V(.50), c.y))
    low_ = np.r_[np.linspace(APEX, -.62, 34), np.linspace(-.70, -2.16, 12)]; P_ = ed(-1) + [(float(FX(CX_(y))), V(y)) for y in low_[1:]]; e, q = line_(c, P_, c.x > np.where(y_ > APEX, FX(-NK(y_)), FX(CX_(np.clip(y_, -2.2, APEX))))); f_ = sstep(200, 176, c.x); on_ = sstep(-.25, .25, e) * f_
    c.layer(on_ * sstep(150, 118, c.x), CLO, 1.5, keep=0, shadow=.75, sr=2.6); turned(c, e, 6.0, q, on_); dash(c, e - 1.3, q, on_); c.D *= 1 - .50 * np.exp(-((e + .3) / .55) ** 2) * f_
    # folds: from the armpits, over the sash, under the sash
    for a in ((38, V(.42), 58, V(.28), 1.4), (156, V(.44), 128, V(.30), 1.4), (228, V(.44), 256, V(.30), .9), (348, V(.44), 320, V(.30), .9)): crease(c, *a, 2.8 if a[0] < 200 else 3.6, .11)
    for x, d, l in ((40, 5, 15), (72, 3, 11), (108, -2, 10), (134, -4, 13), (152, -5, 16), (232, 5, 15), (258, 3, 11), (300, -2, 10), (322, -3, 12), (344, -5, 15)): softfold(c, x, -.02, .02 + l / 40, d, 1.0 if x < 200 else .7, 3.2)
    for x, y0, y1, d, a in ((78, -.50, -1.6, -3, 1.4), (104, -.80, -2.0, 1, 1.3), (128, -.50, -1.95, 3, 1.5), (147, -.70, -2.0, 3, 1.3), (240, -.52, -1.9, -4, 1.5), (264, -.85, -2.0, -2, 1.3), (312, -.85, -2.0, 2, 1.3), (336, -.52, -1.9, 4, 1.5)): softfold(c, x, y0, y1, d, a)
    for x, d, l in ((82, -4, 26), (122, 5, 34), (150, 4, 24), (236, -3, 30), (262, -2, 20), (318, 3, 24), (342, 4, 32)): wedge(c, x, -.44, d, l)
    for x, y0, d in ((112, -1.35, 1), (138, -1.05, 1), (252, -1.2, -1), (326, -1.1, 1)): m = c.poly([(x, V(y0)), (x + 7 * d, H + 4), (x - 3 * d, H + 4)], .6); c.shade(m, .88)
    # middle of the back, shoulder line of the back, side seams
    seam_(c, [(288, 0), (288, H)])
    w_ = c.x % 192; w = np.minimum(w_, 192 - w_); e = w - np.interp(c.y, [V(a) for a, _ in EQ], [(b - .5) * 64 for _, b in EQ]); on_ = sstep(V(SLIT) - 1, V(SLIT) + 3, c.y)
    seam_(c, [(192, V(.26)), (192, V(SLIT))], (1.6,)); seam_(c, [(.2, V(.26)), (.2, V(SLIT))], (-1.6,))
    turned(c, e, 5.6, c.y, on_); turned(c, H - c.y, 6.2, c.x)
    calm(c); fine(J, 1.05, .98, celshade=.36, dirt=.015, wear=.55)
    # sleeve, half way round: 0 = inside, 32-96 = front (and back), 128 = outside
    h = (1 - YS) * 64; A, c = pnt('slv', S, 18, 1040, 128, h, K5, 5203, smooth=2.4); c.ripple(.14, 9, 6); e_ = (1 - .04) * 64
    for a in ((22, 24, 50, 38, 1.4), (104, 18, 86, 34, 1.3), (20, e_ - 6, 46, e_ + 3, 1.5), (100, e_ + 5, 70, e_ - 4, 1.5), (26, e_ + 16, 52, e_ + 8, 1.3), (110, e_ - 12, 84, e_ - 7, 1.1), (92, h - 12, 74, h - 24, 1.1), (30, h - 14, 42, h - 28, 1.0)): crease(c, *a, 2.7, .10)
    seam_(c, [(127.6, 0), (127.6, h)], ()); turned(c, h - c.y, 6.6, c.x); calm(c); fine(A, 1.05, .97, celshade=.36, dirt=.015, wear=.55)
    # collar, its inside, shoulders, lining
    L, c = pnt('collar', S, 680, 1040, 200, 27, 3.9, 5204, smooth=1.6); c.ripple(.22, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); turned(c, e, 5.0, np.where(c.y < np.minimum(c.x, 200 - c.x), c.x, c.y)); seam_(c, [(100, 0), (100, 27)], ()); ink(c, [(0, 24.5), (200, 24.5)], .7, .45); calm(c); fine(L, 1.10, .96)
    I, c = pnt('collarin', S, 680, 1170, 200, 20, 3.2, 5205, smooth=2, col='#b8b6b4'); c.ripple(.4, 3, 7); seam_(c, [(0, 4.5), (200, 4.5)], (1.6,)); fine(I, 1.02, .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 1480, 1040, 42, 60, 3.6, 5206, smooth=2); c.ripple(.2, 7, 6); calm(c); fine(T, 1.05, 1.05); lining(S, 1660, 1040, 5207, '#7d7876')
    # sash: three turns, the upper one lies over the one under it
    W, c = pnt('sah', S, 18, 1640, 384, WH, 5.0, 5208, True, 1.7); t = c.x / 64; c.ripple(.10, 4, 12)
    for i in (2, 1):
        d = c.y - B_(t, i) * WH; m = sstep(.25, -.25, d); c.layer(m, CLO, 1.0, keep=.4, shadow=.42, sr=1.7); c.H += .5 * np.exp(-((d + 1.1) / .8) ** 2); c.D *= 1 - .40 * np.exp(-((d - .3) / .5) ** 2); dash_l(c, d + 1.9, c.x)
    dash_l(c, WH - c.y - 1.9, c.x)
    for u, v, du, dv, a in ((46, 6, 34, 2, .8), (150, 7, -36, -2, .8), (96, 15.5, 44, 1.5, .9), (58, 26, 40, -2.5, .9), (148, 26, -30, 1.5, .8), (236, 6, 42, 2, .8), (336, 15, -46, 2, .9), (300, 26, 42, -2, .8), (240, 25, 26, 2, .7)): crease(c, u, v, u + du, v + dv, a, 1.4, .05)
    calm(c, .12); fine(W, 1.02, .96, twill=.020, celshade=.22, wear=.20, dirt=.02)
    B, c = pnt('tab', S, 1480, 1310, 40, 13, 6, 5209, smooth=1.5); c.ripple(.12, 4, 6); e = np.minimum(np.minimum(c.y, 13 - c.y), 40 - c.x); dash_l(c, e - 1.8, np.where(np.minimum(c.y, 13 - c.y) < 40 - c.x, c.x, c.y)); calm(c, .12); fine(B, 1.04, 1.0, twill=.020, celshade=.18, wear=.2, dirt=.02)
def dash_l(c, d, q):
    """stitches on light cloth: a little darker than the cloth"""
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)); c.H += .3 * g; c.D *= (1 - .20 * g) * (1 - .10 * np.exp(-(d / .8) ** 2))
def B_(t, i):
    """edges of the turns of the sash round the body, 0 = top, 1 = bottom; they rise and fall a little, smooth all round"""
    t = np.asarray(t, float) * np.pi / 3; return (0 * t + (0, .345, .665, 1.)[i]) + (0, .030, -.034, 0)[i] * np.sin(t - 1.05) + (0, .010, .012, 0)[i] * np.sin(2 * t + i)
# ---------------------------------------------------------------- robe
full = surf(DP, .040); low = lambda y: float(S01((-.42 - np.mean(y)) / .18)); GN = lambda y: .85 * float(S01((np.mean(y) - YJ) / .5))          # no relief at the join: there both edges are straight lines
bs = lambda t, y: lerp(full(t, max(np.mean(y), -.6)), O_(max(np.mean(y), -1.0)) + 0 * np.asarray(t, float), low(y))
sides = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), bs(t, y)); UF = lambda t: 64 * (np.asarray(t, float) - .5)
def edge(T, y, col=(.5, .97, 1.03)):
    """columns from the slit to the middle: the first one follows the edge, the corner keeps its two columns as long as the edge has not passed it"""
    e = E_(y); a, b = max(.97, e + .025), max(1.03, e + .055); return np.where(T <= col[0], e, np.where(T <= col[1], a, np.where(T <= col[2], b, b + (T - col[2]) / (2 - col[2]) * (2 - b))))
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def join(M):
    """robe and panels meet in one line: same points, same normals"""
    k = (O_(YJ - .12) - O_(YJ + .06)) / .18
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) < .004 and n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])]); M.N[i] = q / np.linalg.norm(q)
    return M
def highrobe():
    M = Mesh('HighRobe', 'Torso'); p = P['rob']; ys = [1.02, .945, .86, .75, APEX, .50, .32, .16, .08, .01, -.20, SLIT, -.46, -.52, -.57, YJ]; vn = vneck(APEX, WIDE, .98); fw = lambda T, y: vn(T, y) if y > 0 else edge(T, y)
    for at, w in ((lambda T: T, fw), (lambda T: 4 - T, fw), (lambda T: 3 + T, edge), (lambda T: 7 - T, edge)):          # front right, front left, back left, back right: each from the slit to the middle
        sheet(M, p, 1, .5, TF, ys, sides, TOP, lambda T, y, at=at, w=w: at(w(T, y)), GN, .030, 6, tuck=(1, 0), ends=(-1, 0), lp=P['lin'], uf=UF, med=MED(p))
    X0 = .295; X = np.array([X0, X0 + .025, .42, .56, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder: one smooth piece from front to back
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat(((X - X0) / (1.014 - X0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    collar52(M)
    for b in (0, 1): sheet(M, p, 1, .5, np.linspace(1.05, 2.95, 9) + 3 * b, [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: 0 * np.asarray(t, float) + O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.030, .016, .034, .050])), TOP, gain=0, uf=UF)          # lip behind the top of each panel: no light through the join
    return join(M.finish(56))
def collar52(M, back=1.33, front=1.195, r0=(.675, .660), r1=(.750, .740), n=19, base=.93, th=.038, half=(148., 153.5)):
    """high collar, wide enough inside (.70) for the headband at the neck; its front edges run on in the line of the neck opening. half = angle at the top and at the foot"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .10, .42, .80, 1.]); cu = np.linspace(2, 198, n); rr = lambda i, k: lerp(r1[i], r0[i], (k / .8) ** 1.5) if k <= .8 else r0[i] - .07 * (k - .8) / .2; rl = lambda k: c.rel(cu, np.full(n, k * 27)) * .7 - MED(c) * .7; pa = lambda k: np.radians(np.linspace(-1, 1, n) * lerp(half[0], half[1], k))
    def ring_(k, d, dy=0): a = pa(k); top = back - (back - front) * ((1 - np.cos(a)) / 2) ** 1.6; return np.stack([np.sin(a) * (rr(0, k) - d), lerp(top + dy, base, k), np.cos(a) * (rr(1, k) - d)], 1)
    O = [ring_(k, -rl(k)) for k in q]; I = [ring_(k, th) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], ring_(0, th * .5, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
    for a, d in ((0, -1), (-1, 1)): w = pa(.5)[a]; face(M, np.stack([[o[a] for o in O], [i[a] for i in I]], 1), c.uv(np.array([2., 5.]) if a == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
PY = np.linspace(YJ, YB, 11)
def panel_(name, back):
    """one whole panel, 8 columns by 10 rows: outside, thin folded edge and inside in the lining colour are one closed skin. Bones: skirt_52.py"""
    M = Mesh(name, 'Torso'); p = P['rob']
    def wp(T, y): e = E_(y); return e + (T + 1) / 2 * (4 - 2 * e) + 3 * back
    sheet(M, p, 1, .5, np.linspace(-1, 1, 9), PY, lambda t, y: 0 * np.asarray(t, float) + O_(y), TOP, wp, lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), .030, 11, ends=(1, 1), uf=UF, med=MED(p), lp=P['lin']); return join(M.finish(56))
YS = -.76; TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def highsleeve(M):
    p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [1.004, .93, .78, .56, .32, .12, -.04, -.20, -.44, -.64, -.735, YS], limb_off([(1.0, .030), (.86, .052), (.50, .066), (.12, .070), (-.10, .076), (-.40, .088), (-.68, .108), (YS, .112)], .42), 1.0, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=5, th=.034, lp=P['lin']); capend(M, p, G[0], h=.036)
WO = lambda t: np.interp(np.asarray(t, float) % 6, [0, .97, 1.03, 2.0, 2.97, 3.03, 3.97, 4.03, 5.0, 5.97, 6.0], [.052, .056, .098, .112, .098, .056, .056, .094, .106, .094, .052])
def robesash():
    """three turns of linen. Rows follow the edges of the turns, so every turn stands out by itself"""
    M = Mesh('RobeSash', 'Torso'); p = P['sah']; T = [.02, .5, .97, 1.03, 1.30, 1.58, 1.86, 2.14, 2.42, 2.70, 2.97, 3.03, 3.5, 3.97, 4.03, 4.34, 4.67, 5.0, 5.33, 5.66, 5.97, 6.02]
    Q = [0, .10, .5, .93, 1.05, 1.5, 1.93, 2.05, 2.5, 2.92, 3.]; pr = lambda q: float(np.interp(q, Q, [-.012, .010, .024, .018, -.008, .017, .012, -.012, .010, .006, -.014]))
    def yf(t, q): i = min(int(q), 2); return WT - (B_(t, i) * (1 - q + i) + B_(t, i + 1) * (q - i)) * (WT - WB)
    sheet(M, p, 1, .5, T, Q, lambda t, q: WO(t) + pr(q) * np.where(side6(np.asarray(t, float) % 6), .6, 1.), WT, gain=.7, tuck=(1, 1), yf=yf, uf=lambda t: 64 * np.asarray(t, float), med=MED(p))
    at = lambda x, y, u: (x, y, -.5 - float(WO(2 - x)) - u); strip3(M, 'tab', [at(-.60 - .02 * k, lerp(-.150, -.435, k), lerp(.020, .024, k)) for k in np.linspace(0, 1, 4)], [(0, 0, -1)] * 4, .19, .020, sub=0); return M.finish(56)          # the end, tucked in at the left
B52 = dict(HighRobe=(highrobe, S), HighRobeFront=(lambda: panel_('HighRobeFront', 0), S), HighRobeBack=(lambda: panel_('HighRobeBack', 1), S), **two(S, 'HighSleeve', 'Arm', highsleeve), RobeSash=(robesash, S))
if __name__ == '__main__':
    ms = run('sand52', {S: (2048, 2048)}, [paint_v52], B52, [])
    import skirt_52; skirt_52.write(ms, S)