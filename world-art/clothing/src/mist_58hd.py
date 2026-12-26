"""Mist 58 in HD (58-hd.png), a senior fighter: short flat grey vest to the waist with a low standing collar, closed at the wearer's left with a flap and two wooden toggles; dark teal coat with close long sleeves and four long tails (split in front, behind and at both sides); plain dark sash. Sheet v58 (free: beside the sleeve top on the right).
Parts: SplitCoat (body to the hinge, close collar), SplitCoatFront and SplitCoatBack (two loose halves each, moved by bones: skirt_58.py), SplitCoatSleeveR/L, PlainSash, WaistVest. Vest = slot over, coat = slot top, sash = slot belt: each can be worn without the others.
Construction after mist_18hd.py (coat body, hinge at y -.50), mist_14hd.py (loose halves), mist_16hd.py (vest, collar). Nothing painted is meant to follow another dye, except wood and cord of the toggles (undyed)."""
from hd import *
from scipy.interpolate import PchipInterpolator
S, K8, KV = 'v58', 4.6, 4.85; TOP = 1.02; V = lambda y: (TOP - y) * 64
YB, YJ, VH = -1.94, -.50, -.13          # hem of the tails, hinge just under the sash, hem of the vest
TA, TB = .30, 3.30; WS = 3.4 * 64          # the two strips of the coat, front and back
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(-.46, .083), (YJ, .086), (-.75, .102), (-1.0, .124), (-1.4, .166), (YB, .222)]; O_ = lambda y: pk(OQ, y)          # distance from the body, front and back
SQ = [(1.0, .036), (.60, .036), (.12, .034), (.0, .030), (-.24, .030), (-.38, .060), (YJ, .084), (-.75, .102), (-1.0, .124), (-1.4, .160), (YB, .200)]; SD = lambda y: pk(SQ, y)          # the sides: thin beside the arm
SB = SQ[:8] + [(-1.0, .140), (-1.4, .235), (YB, .340)]          # the back tails flare further out, so they show behind the front ones as drawn
DP = [(1.02, .082, .078), (.72, .086, .076), (.42, .082, .070), (.10, .070, .064), (-.12, .062, .062), (-.40, .076, .076), (YJ, .086, .086)]          # close: the vest lies over it
EF = [(YJ, .52), (-.72, .54), (-1.2, .71), (YB, .93)]; EB = [(YJ, .66), (-.72, .64), (-1.2, .54), (YB, .43)]          # slit at the side: edge of the front and of the back half along the outline (.5 = middle of the side, 1 = corner)
WU = [(YJ, .0), (-.60, .0), (-.80, .022), (YB, .150)]; WL = [(YJ, -.030), (-.58, -.030), (-.68, .0), (-.80, .022), (YB, .150)]          # half opening in the middle: upper (wearer's right) and lower half, which runs on a little under it at the top
FX = lambda x: 64 * (2 - np.asarray(x, float) - TA); BX = lambda x: 64 * (5 + np.asarray(x, float) - TB)
WT, WB = -.045, -.455; WH = (WT - WB) * 64          # sash
XC = -.40; SL = lambda x: np.interp(x, [XC, -.33, -.10, 0], [.775, .800, .885, .925])          # vest: closing line, and the slanted upper edge of the flap
TY = (.555, .150)          # toggles
WOOD, ROPE = '#7d6a55', '#93897a'
# ---------------------------------------------------------------- paint
def calm(c, k=.40):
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
itp = lambda c, Q: np.interp(c.y, [V(a) for a, _ in Q], [b for _, b in Q])
def paint_v58():
    H = V(YB); ends = dict(celshade=.32, dirt=.015, wear=.45)
    for n, x0, seed, back in (('cfr', 8, 5801, 0), ('cbk', 1034, 5802, 1)):          # coat: body and tails, one painting in front and one behind
        F, c = pnt(n, S, x0, 8, WS, H, K8, seed, smooth=2.4); c.ripple(.10, 9, 6); mid = float(FX(0) if not back else BX(0)); below = sstep(V(YJ) - 2, V(YJ) + 2, c.y); s_ = np.abs(c.x - mid) / 64; X = lambda x: mid + 64 * x
        # seams: the middle, and one from the armhole down to the hem (as drawn)
        if back: seam_(c, [(mid, 0), (mid, V(YJ))], (1.7, -1.7))
        else:
            m = sstep(mid + 6.8, mid + 6.4, c.x) * (1 - below); c.layer(m, CLO, 1.1, keep=.6, shadow=.6, sr=2.0); ink(c, [(mid + 6.6, 0), (mid + 6.6, V(YJ))], .5, .5); stitches(c, [(mid + 6.6, 0), (mid + 6.6, V(YJ))], (1.7, )); seam_(c, [(mid, 0), (mid, V(YJ))], ())
        for q in (1, -1): seam_(c, [(X(q * 1.02), V(.36)), (X(q * .86), V(.24)), (X(q * .74), V(.06)), (X(q * .67), V(-.20)), (X(q * .70), V(YJ)), (X(q * .80), V(-1.2)), (X(q * .90), H)], (1.6 * q,), .5, .8, .42)
        # folds: at the armpits, out from under the sash
        for a in ((.90, .44, .58, .30, 1.1), (.88, .16, .56, .06, 1.0)): [crease(c, X(q * a[0]), V(a[1]), X(q * a[2]), V(a[3]), a[4], 3.0, .11 * -q) for q in (1, -1)]
        for x, y0, y1, d, a in ((.42, -.50, -1.85, 5, 1.2), (.56, -.62, -1.8, 5, .9), (1.12, -.55, -1.8, 4, 1.0)): [softfold(c, X(q * x), y0, y1, q * d, a) for q in (1, -1)]
        for x, d, l in ((.30, 1, 26), (.52, 3, 32), (.86, 4, 24)): [wedge(c, X(q * x), -.44, q * d, l) for q in (1, -1)]
        for x, y0 in ((.36, -1.15), (.62, -1.35)): [c.shade(c.poly([(X(q * x), V(y0)), (X(q * x) + 7 * q, H + 4), (X(q * x) - 3 * q, H + 4)], .6), .90) for q in (1, -1)]
        # turned edges: slit in the middle, slits at the sides, hem
        e = (s_ - itp(c, WU)) * 64; turned(c, e, 4.8, c.y, below); c.D *= 1 - .5 * np.exp(-(e / .5) ** 2) * below
        t = (c.x / 64 + TA) if not back else (c.x / 64 + TB - 3); t = np.minimum(t, 4 - t); e = (t - itp(c, EB if back else EF)) * 64; turned(c, e, 4.8, c.y, below); turned(c, H - c.y, 6.2, c.x); calm(c); fine(F, 1.05, .97, **ends)
    # vest: 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners
    HV = V(VH); J, c = split('vst', S, [(18, 905), (1004, 905)], 384, HV, KV, 5803); c.ripple(.10, 9, 6); f_ = lambda x: 96 - 64 * np.asarray(x, float)
    for q in ((38, V(.30), 58, V(.20), .8), (154, V(.30), 134, V(.20), .8), (38, V(.08), 56, V(.14), .8), (154, V(.06), 138, V(.12), .7), (229, V(.30), 260, V(.20), .8), (347, V(.32), 316, V(.20), .8), (232, V(.04), 262, V(.12), .7), (345, V(.04), 316, V(.10), .7)): crease(c, *q, 3.6, .10)
    x_ = 1.5 - c.x / 64; y_ = TOP - c.y / 64; front = c.x < 192; xs = np.linspace(0, XC, 14); P_ = [(float(f_(.30)), V(1.02)), (float(f_(.10)), V(.95))] + [(float(f_(x)), V(float(SL(x)))) for x in xs] + [(float(f_(XC)), V(VH - .1))]
    e, q = line_(c, P_, (x_ > XC) & (y_ < np.where(x_ > 0, 9, SL(x_)))); g = sstep(-.25, .25, e) * front * sstep(24, 34, c.x); c.layer(g * sstep(70, 100, c.x), CLO, 1.5, keep=0, shadow=.75, sr=2.6); turned(c, e, 5.0, q, g); c.D *= 1 - .55 * np.exp(-((e + .35) / .6) ** 2) * front * (c.x > 88)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): e = d * (c.x - x) + 26 * S01((V(.56) - c.y) / (V(.56) - V(.08))) ** 2 - .4; turned(c, e, 5.0, c.y, sstep(-3, -1, e) * sstep(V(.04), V(.16), c.y))
    for x in (0., 192.): seam_(c, [(x + .2, V(.9)), (x + .2, HV)], (1.6,))
    turned(c, HV - c.y, 5.6, c.x)
    for y in TY: v, x = V(y), float(f_(XC)); c.D *= 1 - .26 * np.exp(-((c.y - v - 3.0) / 2.0) ** 2) * sstep(x - 13, x - 9, c.x) * sstep(x + 13, x + 9, c.x)
    calm(c, .30); fine(J, 1.05, .98, celshade=.30, dirt=.015, wear=.50)
    # sleeve, half way round: 0 = inside, 32-96 = front (and back), 128 = outside
    h = (1 - YS) * 64; A, c = pnt('slv', S, 18, 1300, 128, h, K8, 5804, smooth=2.4); c.ripple(.14, 9, 6)
    for a in ((24, 22, 52, 36, 1.2), (104, 16, 84, 30, 1.1), (34, 52, 56, 62, 1.4), (92, 50, 70, 60, 1.3), (108, 62, 84, 70, 1.2), (30, 72, 54, 66, 1.0), (60, 78, 62, 98, .8)): crease(c, *a[:4], a[4] * .8, 3.0, .09)
    seam_(c, [(127.6, 0), (127.6, h)], ()); turned(c, h - c.y, 6.0, c.x); calm(c); fine(A, 1.05, .97, **ends)
    # collars, insides, shoulders, lining, top of the sleeve
    L, c = pnt('collar', S, 660, 1300, CW, CH, 3.9, 5805, smooth=1.6); c.ripple(.16, 5, 9); e = np.minimum(np.minimum(c.y, c.x), CW - c.x); turned(c, e, 4.6, np.where(c.y < np.minimum(c.x, CW - c.x), c.x, c.y)); ink(c, [(-2, CH - 2.4), (CW + 2, CH - 2.4)], .8, .5); calm(c, .3); fine(L, 1.08, .96, celshade=.26, dirt=.015, wear=.5)
    I, c = pnt('collarin', S, 660, 1412, CW, 15, 3.2, 5806, smooth=2, col='#b8b6b4'); c.ripple(.4, 3, 7); seam_(c, [(0, 4), (CW, 4)]); calm(c, .3); fine(I, 1.02, .66, twill=0, celshade=.15)
    N, c = pnt('nek', S, 660, 1488, 200, 16, 3.9, 5807, smooth=1.5); c.ripple(.2, 3, 8); dash(c, c.y - 3.4, c.x, 1.); seam_(c, [(0, 12.4), (200, 12.4)], (-1.6,)); calm(c); fine(N, 1.06, .92, celshade=.2)
    for n, x, seed in (('shouldv', 660, 5808), ('should', 840, 5809)): T, c = pnt(n, S, x, 1590, 42, 60, 3.6, seed, smooth=2); c.ripple(.2, 7, 6); turned(c, 41 - c.x, 4.6, c.y) if n == 'shouldv' else None; calm(c); fine(T, 1.05, 1.05)
    lining(S, 1020, 1590, 5810, '#7d7b7c')
    T, c = pnt('slt', S, 1140, 1590, 74, 74, 3.5, 5811, smooth=2.4); c.ripple(.10, 11, 8); [crease(c, *q) for q in ((12, 22, 34, 30, 1.0, 3.0, .08), (60, 50, 40, 44, 1.0, 3.0, -.08))]; calm(c); fine(T, 1.05, 1.05, celshade=.2, dirt=.01, wear=.3)
    # wood and cord of the toggles, undyed
    W, c = pnt('wod', S, 1440, 1590, 7, 18, 8, 5812, smooth=.8, col=WOOD, tint=0); c.H += .3 * c.noise(4, .5); c.D *= 1 - .30 * sstep(2.6, 1.4, np.minimum(c.y, 18 - c.y)); [c.seam([(-1, y), (8, y)], .5, .3, False) for y in (3., 15.)]; W.done(rough=.72, dirt=.1)
    R_, c = pnt('rop', S, 1520, 1590, 30, 11, 6, 5813, smooth=1., col=ROPE, tint=0); c.Cl = 1; f = np.abs(np.sin(np.pi * (c.x + 1.15 * c.y) / 6.4)); c.H += 1.5 * f ** .6; c.D *= 1 - .42 * np.exp(-(f / .22) ** 2); calm(c, .12); fine(R_, 1., 1., twill=0, celshade=.10, wear=.1, dirt=.03)
    # sash: one long cloth wound round three times; the turns cross a little
    W, c = pnt('sah', S, 18, 1888, 384, WH, 4.95, 5814, True, 1.7); c.ripple(.10, 4, 12); w = lambda a, f, p: a * np.sin(2 * np.pi * f * c.x / 384 + p)
    for y0, a, f, p in ((WH * .36, 3.4, 1, .6), (WH * .66, 3.0, 1, 3.4)): e = c.y - y0 - w(a, f, p) - w(.5, 5, p); k = sstep(-.2, .2, e); c.layer(k, CLO, 1.1, keep=.35, shadow=.70, sr=2.0); c.D *= 1 - .50 * np.exp(-((e + .3) / .5) ** 2); c.H += .35 * np.exp(-((e - 1.0) / .7) ** 2)
    for u, v, du, dv, a in ((40, 7, 34, -3, .9), (150, 6, -34, 3, .8), (110, 15, 40, 3, .9), (70, 21, -30, -2, .8), (232, 6, 40, 3, .9), (340, 8, -36, -3, .8), (300, 15, 40, 2, .8), (246, 21, 30, -2, .8), (180, 14, 20, 4, .8), (12, 13, 22, 3, .8)): crease(c, u, v, u + du, v + dv, a, 1.7, .06)
    c.D *= 1 - .30 * sstep(1.6, .2, WH - c.y); calm(c); fine(W, 1.05, .97, twill=.028, celshade=.28, wear=.35, dirt=.02)
# ---------------------------------------------------------------- coat
full = surf(DP, .036); low = lambda y: float(S01((-.26 - np.mean(y)) / .20)); GN = lambda y: .75 * float(S01((np.mean(y) - YJ) / .4)) * float(np.interp(np.mean(y), [-.05, .10], [.35, 1.]))          # no relief at the join: there both edges are straight lines
def sides(t, y): t = np.asarray(t, float); return np.where(side6(t % 6), SD(y), lerp(full(t, max(np.mean(y), YJ)), O_(y) + 0 * t, low(y)))
UF = lambda t: 64 * (np.asarray(t, float) - TA); UBK = lambda t: 64 * (np.asarray(t, float) - TB)
TF = np.array([.5, .97, 1.03, 1.25, 1.50, 1.75, 2.0])
def join(M):
    """coat and tails meet in one line: same points, same normals"""
    k, ks = [(f(YJ - .12) - f(YJ + .06)) / .18 for f in (O_, SD)]
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .55: continue
        if n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])])
        elif abs(v[0]) > 1 + SD(YJ) - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([np.sign(v[0]), ks, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
def shoulders(M, s_, prof, X, H_, y0, tuck):
    """one smooth piece from front to back over each shoulder"""
    W = np.array([0, .10, .28, .5, .72, .90, 1.]); X = np.array(X)
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(prof(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f_, b_ = o(1.0), o(1.0, 1); G.append([(x * q, y + y0 + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975 - y0, -f_ + .050), (1.016, -f_ + .020), (1.030, -f_ + .075), (1.038, 0), (1.030, b_ - .075), (1.016, b_ - .020), (.975 - y0, b_ - .050)))])
        G = np.array(G); a_, c_ = s_.uv(np.repeat(((X - X[0]) / (X[-1] - X[0]) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, c_, (0, 1, 0))
def splitcoat():
    M = Mesh('SplitCoat', 'Torso'); f, b = P['cfr'], P['cbk']; ys = [1.02, .90, .72, .48, .24, .04, -.20, -.36, YJ]
    for at, p, uf in ((lambda T: T, f, UF), (lambda T: 4 - T, f, UF), (lambda T: 3 + T, b, UBK), (lambda T: 7 - T, b, UBK)): sheet(M, p, 1, .5, at(TF), ys, sides, TOP, None, GN, .034, 0, tuck=(1, 0), uf=uf, med=MED(p))
    shoulders(M, P['should'], full, [.295, .32, .42, .60, .82, .955, .998, 1.012], [-.03, 0, .004, .008, .008, .002, -.008, -.036], -.010, 0)
    p = P['nek']; n = 29; a = np.linspace(0, 2 * np.pi, n); u = np.abs((np.linspace(0, 2, n) + 1) % 2 - 1) * 198 + 1; c_ = -np.cos(a); fr = S01((c_ - .5) / .4); nt = .115 * S01((c_ - .925) / .075) ** .8          # close standing collar, a little open in front; the neck headband (radius .655) goes round it
    ring_ = lambda y, r: np.stack([np.sin(a) * r, 0 * a + y, np.cos(a) * r], 1); Q = [ring_(1.170 - nt, .592 + 0 * a), ring_(1.187 - nt, .616 - .010 * fr), ring_(1.170 - nt, .636 - .014 * fr), ring_(1.07 - .3 * nt, .636 - .014 * fr), ring_(.985 - .050 * fr, .640 - .012 * fr)]; Q = np.stack(Q)
    M.grid(Q, p.uv(u, 0)[0], p.uv(0, np.array([.3, 1.4, 2.6, 8.5, 15.4]))[1], flip=(np.cross(Q[2][1] - Q[2][0], Q[3][0] - Q[2][0]) @ (Q[2][0] * [1, 0, 1])) > 0)
    I = np.stack([Q[0], ring_(.97, .592 + 0 * a)]); M.grid(I, p.uv(u, 0)[0], p.uv(0, np.array([14.2, 15.6]))[1], flip=(np.cross(I[0][1] - I[0][0], I[1][0] - I[0][0]) @ (I[0][0] * [1, 0, 1])) < 0)
    for p, uf, a in ((f, UF, .5), (b, UBK, 3.5)): sheet(M, p, 1, .5, [a, a + .47, a + .53, a + 1.0, a + 1.5, a + 2.0, a + 2.47, a + 2.53, a + 3.0], [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(YJ), O_(YJ)) - float(np.interp(-np.mean(y), [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.034, .032, .040, .048])), TOP, gain=0, uf=uf)          # lip behind the top of the tails: no light through the join
    return join(M.finish(56))
PY = np.linspace(YJ, YB, 10); TH = np.array([0, .22, .47, .53, .78, 1.0, 1.24, 1.5])          # rows; columns of one half, from the side slit (0) over the corner (.5) to the middle (1.5)
def tails(name, back):
    """front or back: two loose halves, each closed all round. At the top of the side the front lies over the back; further down they part"""
    M = Mesh(name, 'Torso'); p = P['cbk' if back else 'cfr']; b = 3 * back; E = EB if back else EF; Qs = SB if back else SQ
    def cols(y, W): e, w = pk(E, y), pk(W, y); return np.where(TH <= .47, e + (min(.97, e + .94) - e) * TH / .47 if e < .96 else e + 0 * TH, np.where(TH < .531, 1.03, 1.03 + (TH - .53) / .97 * (2 - w - 1.03)))
    def off(t, y):
        s = np.asarray(t, float) - b; s = np.minimum(s, 4 - s); g = float(S01((YJ - np.mean(y)) / .22)); under = S01((.74 - s) / .12) * float(S01((np.mean(y) + 1.15) / .25)); return np.where(side6(np.asarray(t, float) % 6), pk(Qs, y), O_(y)) + (-.036 * under * (.35 + .65 * g) if back else .012 * under * g)
    kw = dict(gain=lambda y: .60 * float(S01((YJ - np.mean(y)) / .45)), th=.030, line=len(PY), ends=(1, 1), uf=UBK if back else UF, med=MED(p), lp=P['lin'])
    sheet(M, p, 1, .5, TH, PY, off, TOP, lambda T, y: b + cols(np.mean(y), WU), **kw)
    lo = lambda t, y: off(t, y) - .030 * S01((2.16 - (np.asarray(t, float) - b)) / .14) * float(S01((YJ - np.mean(y)) / .08)) * float(S01((np.mean(y) + .86) / .14))
    sheet(M, p, 1, .5, TH, PY, lo, TOP, lambda T, y: b + 4 - cols(np.mean(y), WL)[::-1], **kw); return join(M.finish(56))
YS = -.64; TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def splitsleeve(M):          # from arm y -.40 down .145 off the arm: the cuff of the Work Gloves (47, .118) goes inside
    p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [1.004, .93, .78, .54, .28, .06, -.16, -.40, YS + .012, YS], limb_off([(1.0, .030), (.86, .044), (.50, .052), (.10, .066), (-.18, .088), (-.40, .146), (YS + .012, .160), (YS, .150)], .45), 1.0, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=4, th=.034, lp=P['lin']); r = G[0]
    q = np.array([r, r * [.90, 1, .90] + [0, .026, 0], r * [.0005, 1, .0005] + [0, .036, 0]]); face(M, q, *P['slt'].uv(37 + q[..., 0] * 64, 37 + q[..., 2] * 64), (0, 1, 0))          # own piece of the sheet, normal scale: seen in every sprint
# ---------------------------------------------------------------- sash
WO = lambda t: np.interp(np.asarray(t, float) % 6, [0, .97, 1.03, 2.0, 2.97, 3.03, 3.97, 4.03, 5.0, 5.97, 6.0], [.052, .056, .096, .108, .096, .056, .056, .096, .108, .096, .052])
def SO(t, y): t = np.asarray(t, float); y = np.mean(y); return np.where(side6(t % 6), np.maximum(WO(t), SD(y) + .026), WO(t) + .010 * float(S01((-.30 - y) / .1))) - .016 * (y > WT - .01) - .012 * (y < WB + .01)
def plainsash():
    M = Mesh('PlainSash', 'Torso'); p = P['sah']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [WT, WT - .022, -.15, -.25, -.35, WB + .022, WB], SO, WT, gain=1.0, tuck=(1, 1), uf=lambda t: 64 * np.asarray(t, float), med=MED(p)); return M.finish(56)
# ---------------------------------------------------------------- vest
VP = [(1.02, .134, .146), (.60, .138, .138), (.20, .134, .126), (VH, .142, .138)]; vfull = surf(VP, .040); vside = lambda y: pk([(1.0, .054), (.60, .062), (VH, .070)], y); vbs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), vside(y), lerp(vfull(t, y), .146 - .006 * (np.asarray(t, float) % 6 > 3.5), float(S01((.30 - np.mean(y)) / .34)))); UV = lambda t: 64 * (np.asarray(t, float) - .5)
CW, CH = 270, 23
sm = lambda x: (lambda q: q * q * (3 - 2 * q))(np.clip(np.asarray(x, float), 0, 1))
def collar58(M, n=31, th=.036):
    """low standing collar, open in front in a V (room for the plate of the neck headband). a = angle from the back"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .08, .36, .80, 1.]); s = np.linspace(-1, 1, n); cu = 2 + (s + 1) / 2 * (CW - 4); up = lambda k: 1 - min(k / .9, 1.)
    pa = lambda k: np.radians(s * lerp(141., 175., min(k / .9, 1.) ** 1.5))
    def ring_(k, d, dy=0.):
        a = pa(k); t = np.degrees(np.abs(a)); fr = sm((t - 85) / 60); bk = sm((80 - t) / 60); u = up(k); top = 1.225 - .055 * sm((t - 80) / 70); foot = .990 - .080 * sm((t - 128) / 44); rx = .716 + .018 * u; rz = lerp(.680, .672, fr) + bk * .028 * u + fr * .010 * u; o = d - (.036 + .030 * fr) * max(0., (k - .88) / .12); return np.stack([np.sin(a) * (rx + o), lerp(top + dy, foot, k), np.cos(a) * (rz + o)], 1)
    rl = lambda k: c.rel(cu, np.full(n, k * CH)) * .6 - MED(c) * .6; O = [ring_(k, th + rl(k)) for k in q]; I = [ring_(k, 0.) for k in q]; X = c.uv(cu, 0)[0]
    M.grid(O, X, c.uv(0, q * CH)[1]); M.grid([O[0], ring_(0, th * .5, .011), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, .5 + q * 14)[1], flip=True)
    for i, d in ((0, -1), (-1, 1)): w = pa(.5)[i]; face(M, np.stack([[o[i] for o in O], [r[i] for r in I]], 1), c.uv(np.array([2., 5.]) if i == 0 else np.array([CW - 2., CW - 5.]), 0)[0], c.uv(0, q * CH)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
def tube(M, p, pts, nr, r, u0=0., n=5, arc=230, v=(.6, 10.4)):
    """rope along 3D points: the outer side of a round section, open towards the cloth"""
    pts, nr = np.asarray(pts, float), np.asarray(nr, float); t = np.gradient(pts, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nr = nr - t * (nr * t).sum(1, keepdims=True); nr /= np.linalg.norm(nr, axis=1, keepdims=True); a = np.cross(t, nr); an = np.radians(np.linspace(-arc / 2, arc / 2, n)); r = np.broadcast_to(r, len(pts))[:, None]
    G = np.stack([pts + r * (np.cos(k) * nr + np.sin(k) * a) for k in an]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; j = n // 2; f = np.cross(G[j, 1] - G[j, 0], G[j + 1, 0] - G[j, 0]) @ nr[0]; M.grid(G, p.uv(u0 + s * U, 0)[0], p.uv(0, np.linspace(*v, n))[1], flip=f > 0)
def peg(M, p, x, y, z, l=.125, r=.040, n=7):
    """wooden peg, standing: round, a little thinner towards the ends"""
    an = np.linspace(0, 2 * np.pi, n); G = np.stack([np.stack([x + np.sin(an) * r * k, 0 * an + y + h * l, z - np.cos(an) * r * k], 1) for h, k in ((1., .02), (1., .74), (.90, .92), (0, 1.02), (-.90, .92), (-1., .74), (-1., .02))]); f = np.cross(G[3][1] - G[3][0], G[4][0] - G[3][0]) @ (G[3][0] - [x, y, z]); M.grid(G, p.uv(np.linspace(.4, 6.6, n), 0)[0], p.uv(0, np.array([.4, 1.2, 2.2, 9, 15.8, 16.8, 17.6]))[1], flip=f > 0)
def waistvest():
    M = Mesh('WaistVest', 'Torso'); p = P['vst']; ST_ = np.array([.5, .74, .97, 1.03, 1.30, 1.56, 1.80, 2.0, 2.20, 2.40, 2.70, 2.97, 3.03, 3.26, 3.5]); vn = vneck(.90, .20, 1.0)
    for b in (0, 1): sheet(M, p, 1, .5, ST_ + 3 * b, [1.02, .945, .86, .70, .48, .26, .04, VH + .010, VH], lambda t, y: vbs(t, y) - .008 * (np.mean(y) < VH + .005), TOP, None if b else (lambda T, y: vn(T, y)), lambda y: .8, .034, 3, tuck=(1, 0), uf=UV, med=MED(p), lp=P['lin'])
    shoulders(M, P['shouldv'], vfull, [.295, .32, .42, .56, .72, .88, .965, 1.012, 1.026], [-.03, 0, .004, .008, .012, .014, .012, .004, -.034], .014, 0); collar58(M)
    for y in TY:
        z = lambda x, u: on(vbs, x, y, u)[2]; a = [XC + .125, XC - .125]
        for x in a: peg(M, P['wod'], x, y, z(x, .036))
        for d in (.020, -.020): xs = np.linspace(a[0], a[1], 5); tube(M, P['rop'], [(x, y + d * (1 - 1.6 * np.sin(np.pi * k)), z(x, .034 + .022 * (k in (0, 1)) + .012 * np.sin(np.pi * k))) for x, k in zip(xs, np.linspace(0, 1, 5))], [(0, 0, -1.)] * 5, .022, 3 + 90 * max(d, 0))
        for x in a: tube(M, P['rop'], [(x + .044, y - .012, z(x, .040)), (x + .026, y - .008, z(x, .076)), (x, y, z(x, .088)), (x - .026, y + .008, z(x, .076)), (x - .044, y + .012, z(x, .040))], [(.9, 0, -.4), (.5, 0, -.85), (0, 0, -1), (-.5, 0, -.85), (-.9, 0, -.4)], .019, 8)          # the cord goes round each peg
    return M.finish(56)
def shirt58(t, l):
    """plain cloth under the coat, sleeves end inside those of the coat"""
    m = t.rect(-9, -9, 400, 140); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m); h = 1.56 * 64; m = l.rect(-9, -9, 270, h); l.layer(m, '#e2e2e2', 0); l.ripple(.4, 9, 6, m)
B58 = dict(SplitCoat=(splitcoat, S), SplitCoatFront=(lambda: tails('SplitCoatFront', 0), S), SplitCoatBack=(lambda: tails('SplitCoatBack', 1), S), **two(S, 'SplitCoatSleeve', 'Arm', splitsleeve), PlainSash=(plainsash, S), WaistVest=(waistvest, S))
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('mist58', shirt58)
    ms = run('mist58', {S: (2048, 2048)}, [paint_v58], B58, [])
    import skirt_58; skirt_58.write(ms, S)
