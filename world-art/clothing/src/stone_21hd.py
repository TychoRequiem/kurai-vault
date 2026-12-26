"""Stone 21 in HD (21-hd.png): maroon robe over the RIGHT shoulder only, one wide sleeve, a stitched band that crosses chest and back in one line; black sleeveless high-neck top; broad leather belt laced with a cord. Everything for everyone. Sheet v21 (free for the accessories from y 1800 down, 2048 numbers).
Parts: StoneHighNeck (the top, whole, can be worn alone), StoneOneRobe (shoulder, chest, back, waist down to the hinge, and the band as one ribbon from belt over the shoulder to belt), StoneOneRobeFrontR/L and StoneOneRobeBack (whole panels with bones, SPEC below), StoneOneSleeveR (right arm only), StoneLaceBelt (a dye of its own).
Layout "two fronts, one back" after sand_12hd.py, top after mist_17hd.py, sleeve after mist_18hd.py, files with bones after stone_19hd.py. Robe and panels read ONE painting in two strips (front, back)."""
from hd import *
from scipy.interpolate import PchipInterpolator
from sand_52hd import calm, softfold, dash, turned, seam_, line_, wedge
from mist_17hd import shoulder_, soft
S, KR = 'v21', 4.7; TOP = 1.02; V = lambda y: (TOP - y) * 64; pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
YJ, YB = -.40, -1.54          # hinge of the panels, just under the belt; hem at the middle of the thigh
WT, WB = .05, -.375; WH = (WT - WB) * 64          # belt
TA, TB = .38, 3.38; WS = 3.24 * 64; SF, SB = .40, .60          # left edge of the two strips along the outline; the fronts reach to SF, the back to SB: .2 overlap at the side
FX = lambda x: 64 * (2 - np.asarray(x, float) - TA); BX = lambda x: 64 * (5 + np.asarray(x, float) - TB); UF = lambda t: 64 * (np.asarray(t, float) - TA); UK = lambda t: 64 * (np.asarray(t, float) - TB)
EF = PchipInterpolator([-3, -.10, .02, .30, .66, .85, .96, 1.2], [-.95, -.94, -.88, -.55, -.03, .21, .335, .42])          # x of the diagonal edge, front (from the drawing)
EB = PchipInterpolator([-3, -.10, .02, .30, .56, .80, .96, 1.2], [-.84, -.83, -.73, -.34, .00, .235, .335, .42])          # and back
BW, HB = .215, .14          # width of the band; how far under it the robe itself ends
XO = lambda y: .008 + .30 * np.clip((YJ - np.asarray(y, float)) / (YJ - YB), 0, 1)          # half of the opening in front
# ---------------------------------------------------------------- paint
def fold_(c, u, y0, y1, d, a, w=3.0): softfold(c, u, y0, y1, d, a, w)
def paint_robe():          # c.D[:9]: the shadow of the hem (np.roll in Canvas.layer) comes round to the first rows and drew a black line over the shoulder
    H = V(YB); y_ = lambda c: TOP - c.y / 64
    for n, x0, seed, E, X, back in (('rfr', 18, 2101, EF, FX, 0), ('rbk', 1030, 2102, EB, BX, 1)):
        A, c = pnt(n, S, x0, 8, WS, H, KR, seed, smooth=2.4); c.ripple(.10, 9, 6); s = -1 if back else 1; below = sstep(V(YJ) - 1, V(YJ) + 2, c.y); x_ = lambda x: float(X(x))
        ln = [(x_(E(y)), V(y)) for y in np.linspace(1.05, -.2, 30)]; e, q = line_(c, ln, (c.x - X(E(y_(c)))) * s < 0); e = np.where(c.y < V(-.12), e, 20)
        c.D *= 1 - .50 * np.exp(-((e - BW * 64 - .4) / .9) ** 2) * (1 - below); c.D *= 1 - .16 * np.exp(-((e - BW * 64 - 2) / 3.) ** 2) * (1 - below)          # shadow beside the band
        # folds: from the right shoulder and armpit towards the belt, drawn together above it
        L = ((1.02, .54, .22, .22, 1.0), (1.0, .26, .02, .09, 1.0), (.62, .84, .16, .46, .7), (-.42, .24, .20, .10, .7)) if not back else ((1.02, .54, .26, .20, 1.0), (1.0, .24, .04, .09, 1.0), (.60, .80, .20, .44, .7))
        for a, y0, b, y1, k in L: soft(c, (x_(a), V(y0)), (x_(b), V(y1)), .09 * s, 3.4, 1.25 * k)
        for x, d, l in ((.84, 5, 14), (.52, 3, 10), (.12, 2, 12), (-.28, -2, 9), (-.60, -3, 7)): softfold(c, x_(x), .06, .06 + l / 40, d * s, .8, 3.2)
        for x, d, l in ((.86, -4, 26), (.46, 3, 18), (-.50, -3, 20), (-.84, 4, 27)): wedge(c, x_(x), -.36, d * s, l)
        for x, y0, y1, d, a in ((.88, -.44, -1.42, -4, 1.4), (.52, -.50, -1.48, -2, 1.1), (-.50, -.50, -1.48, 2, 1.1), (-.88, -.44, -1.42, 4, 1.4), (1.24, -.46, -1.46, -3, 1.1), (-1.24, -.46, -1.46, 3, 1.1)): softfold(c, x_(x), y0, y1, d * s, a)
        for x, y0, d in ((.66, -.92, 1), (-.62, -.84, -1)): m = c.poly([(x_(x), V(y0)), (x_(x) + 7 * d * s, H + 4), (x_(x) - 3 * d * s, H + 4)], .6); c.shade(m, .90)
        seam_(c, [(6.6 if not back else WS - 6.6, V(.30)), (6.6 if not back else WS - 6.6, V(YJ))], (-1.6 * s,))
        if back: seam_(c, [(x_(0), V(-.02)), (x_(0), H)], (1.7,))
        else:          # turned edges of the opening
            for sg in (1, -1): g = (c.x - X(0)) * sg - XO(y_(c)) * 64; turned(c, g, 5.2, c.y, below * sstep(-1.5, -1.0, g))
        lo = 64 * ((SB if back else SF) - .38) if not back else UK(4 - SB); hi = WS - lo
        for g in (c.x - lo, hi - c.x): turned(c, g, 4.6, c.y, below)
        turned(c, H - c.y, 6.4, c.x); dash(c, H - c.y - 2.4, c.x, 1.); c.D[:9] = c.D[9]; calm(c, .30); fine(A, 1.05, .97, celshade=.32, dirt=.015, wear=.45)
    # sleeve, half way round: 0 = inside, 32-96 = front (and back), 128 = outside
    h = (1.004 - YS) * 64; A, c = pnt('slv', S, 1420, 835, 128, h, KR, 2103, smooth=2.4); c.ripple(.12, 9, 6)
    for a in ((24, 22, 52, 38, 1.4), (104, 16, 84, 32, 1.3), (36, 44, 44, 86, 1.4), (84, 40, 80, 90, 1.3), (108, 46, 112, 88, 1.2), (60, 56, 60, 92, 1.0), (12, 50, 16, 86, .9)): crease(c, *a, 2.9, .07)
    for a in ([(70, 34), (78, h + 4), (67, h + 4)], [(100, 40), (110, h + 4), (101, h + 4)]): m = c.poly(a, .6); c.shade(m, .89)
    seam_(c, [(127.6, 0), (127.6, h)], ()); turned(c, h - c.y, 6.4, c.x); dash(c, h - c.y - 2.4, c.x, 1.); c.D[:9] = c.D[9]; calm(c, .30); fine(A, 1.05, .97, celshade=.32, dirt=.015, wear=.45)
    # the band: one long strip, sewn on along both sides
    B, c = pnt('bnd', S, 18, 1285, LB, BW * 64, KR, 2104, smooth=1.4); c.ripple(.16, 3, 12); h = BW * 64; c.H += .35 * np.sin(np.pi * S01(c.y / h)) ** .4; [dash(c, g - 2.2, c.x, 1.) for g in (c.y, h - c.y)]; [ink(c, [(0, y), (LB, y)], .5, .40) for y in (.2, h - .2)]; calm(c, .3); fine(B, 1.10, 1.02, celshade=.16, wear=.45, dirt=.01)
    T, c = pnt('should', S, 18, 1510, 42, 60, 4.2, 2105, smooth=2); c.ripple(.2, 7, 6); calm(c, .3); fine(T, 1.05, 1.05); lining(S, 430, 1510, 2106, '#7d7876')
def paint_top():
    """round the body: 0 right side, 64-192 front, 192-256 left side, 256-384 back"""
    A, c = pnt('hn', S, 18, 835, 384, V(-.36), 3.6, 2111, True, 2.4); c.ripple(.05, 12, 8)
    for a in ((64, .56, 120, .20, .8), (192, .56, 136, .20, .8), (194, .20, 134, .04, .8), (62, .20, 122, .04, .8), (256, .54, 312, .20, .8), (384, .54, 328, .20, .8), (254, .18, 312, .04, .7), (386, .18, 328, .04, .7)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .10, 3.6, 1.6 * a[4])
    for o in (0, 192):          # armholes: turned edge
        for x, d in ((64 + o, 1), (o if o else 384, -1)): q = [(x + 3.8 * d, -4), (x + 3.8 * d, V(.42)), (x + 1.4 * d, V(.30)), (x - 8 * d, V(.20))]; ink(c, q, .5, .45); c.seam(q, .7, .5, False); stitches(c, q, (1.6 * -d if d > 0 else 1.6,))
    seam_(c, [(320, 0), (320, V(-.36))], (1.7,)); [seam_(c, [(x, V(.20)), (x, V(-.36))], (1.6,)) for x in (32, 224)]; calm(c, .2); fine(A, 1.08, .98, celshade=.26, dirt=.015, wear=.42)
    C, c = pnt('collar', S, 18, 1362, 200, 27, 4.4, 2112, True, 1.7); c.ripple(.16, 4, 9); c.H += .9 * np.sin(np.pi * S01(c.y / 22)) ** .7 * (c.y < 22); m = c.rect(-3, -3, 210, 3.6); c.hem(m, 1.0, .6); stitches(c, [(-2, 4.6), (202, 4.6)], (0,)); d = c.y - 22; c.D *= 1 - .46 * np.exp(-(d / .8) ** 2); stitches(c, [(-2, 20.2), (202, 20.2)], (0,)); calm(c, .2); fine(C, 1.10, .98, celshade=.2, dirt=.01, wear=.4)
    I, c = pnt('collarin', S, 940, 1362, 200, 20, 3.2, 2113, True, 2, '#b4b4b4'); calm(c); fine(I, 1., .66, twill=.01, celshade=.1, dirt=.02)
    H_, c = pnt('sho', S, 235, 1510, 42, 60, 3.8, 2114, smooth=2.2); c.ripple(.06, 8, 8); q = [(36.6, -2), (36.6, 62)]; ink(c, q, .45, .42); stitches(c, [(38.3, -2), (38.3, 62)], (0,)); calm(c, .2); fine(H_, 1.08, 1.08, celshade=.14, dirt=.01, wear=.35)
def paint_belt():
    W, c = pnt('blt', S, 18, 1168, 384, WH, 3.6, 2121, True, 1.6); c.H += .16 * c.noise(2.5, 6) + .7 * np.sin(np.pi * S01(c.y / WH)) ** .4
    for e in (c.y, WH - c.y): m = sstep(2.6, 2.2, e); c.layer(m, CLO, .8, keep=.6, shadow=.5, sr=1.2); c.D *= 1 - .4 * np.exp(-((e - 2.7) / .45) ** 2); dash(c, e - 4.4, c.x, 1.)
    seam_(c, [(228, 3), (228, WH - 3)], (1.6, -1.6)); m = sstep(200, 206, c.x); d = c.y - WH * .47; c.H -= .5 * np.exp(-(d / .6) ** 2) * m; c.D *= 1 - .34 * np.exp(-(d / .6) ** 2) * m          # one line along the back, as drawn
    for s in (1, -1):          # the two ends in front: a line of stitches and the holes
        e = (128 - c.x) * s - GAP * 64; dash(c, e - 1.9, c.y, 1. * (np.abs(c.x - 128) < 30)); c.D *= 1 - .4 * np.exp(-((e - .2) / .6) ** 2)
        for y in HOLES: r = np.hypot(c.x - 128 + s * HX * 64, c.y - (WT - y) * 64); c.H += .5 * np.exp(-((r - 1.7) / .5) ** 2); c.D *= 1 - .72 * sstep(1.4, .9, r)
    fine(W, 1.06, .96, twill=0, celshade=.18, wear=.8, dirt=.05, rough=.68)
    G, c = pnt('bak', S, 560, 1510, 40, WH, 3.6, 2122, smooth=1.6, col='#8a8a8a'); c.H += .2 * c.noise(2, 5); fine(G, .80, .70, twill=0, celshade=.1, dirt=.05, rough=.74)
    R_, c = pnt('crd', S, 740, 1510, 10, 30, 7, 2123, smooth=.8, col='#361a0b', tint=0); q = ((c.x + c.y * .9) / 5.0) % 1; c.H += .6 * np.sin(np.pi * q) ** .7; c.D *= 1 - .30 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); R_.done(rough=.8, dirt=.05)
# ---------------------------------------------------------------- top
HP = [(1.02, .080, .074), (.86, .068, .062), (.74, .060, .054), (.42, .060, .050), (.10, .050, .046), (-.10, .034, .032), (-.36, .020, .020)]; hb = surf(HP, .020)
def top_(t, y):
    """falls back towards the arms, so nothing stands beside them (Mist 17)"""
    y = float(np.mean(y)); t = np.asarray(t, float); return np.where(side6(t % 6), .018 + .012 * float(S01((.2 - y) / .2)), np.minimum(hb(t, y), .030 + .06 * np.abs(np.sin(np.pi * (t - 1))) ** .6 + .05 * (np.abs(t % 3 - 2) < .5)))
def highneck():
    M = Mesh('StoneHighNeck', 'Torso'); p = P['hn']; T = [.02, .5, .97, 1.03, 1.18, 1.45, 1.72, 2.0, 2.28, 2.55, 2.82, 2.97, 3.03, 3.5, 3.97, 4.03, 4.3, 4.65, 5.0, 5.35, 5.7, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [.988, .90, .70, .48, .28, .10, -.10, -.34], top_, TOP, None, .7, tuck=(1, 0), mod=neckmod(1.002, 1.002), med=MED(p))
    shoulder_(M, P['sho'], top_, np.array([0, .02, .34, .62, .88, .960, 1.000, 1.012]), np.array([0, 0, .004, .008, .009, .008, .002, -.040]), 1.010, (1, -1))
    c, ci = P['collar'], P['collarin']; n = 25; q = np.array([0, .06, .30, .60, .82, 1.]); cu = np.linspace(0, 200, n); a = np.linspace(-np.pi, np.pi, n); top = 1.262 - .058 * ((1 - np.cos(a)) / 2) ** 1.4          # a = 0 at the back
    rg = lambda k, d, dy=0: np.stack([np.sin(a) * (lerp(.634, .598, k ** .8) - d), lerp(top + dy, 1.000, k), np.cos(a) * (float(np.interp(k, [0, .6, 1.], [.630, .608, .600])) - d)], 1); O = [rg(k, -b) for k, b in zip(q, (.002, .010, .012, .010, .004, 0))]; I = [rg(k, .040) for k in (0, .4, 1.)]
    X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); face(M, [O[-1], O[-1] * [.90, 1, .90]], X, c.uv(0, np.array([26.5, 24.]))[1], (0, -1, 0)); M.grid([O[0], rg(0, .018, .012), I[0]], X, c.uv(0, np.array([0, .8, 1.6]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + np.array([0, .4, 1.]) * 18)[1], flip=True); return M.finish(56)
# ---------------------------------------------------------------- robe
DP = [(1.02, .104, .104), (.72, .114, .108), (.42, .118, .106), (.20, .138, .122), (.11, .132, .116), (.03, .090, .086), (-.20, .080, .078), (YJ, .086, .082)]          # it hangs over the belt a little
SQ = [(1.0, .046), (.60, .052), (.14, .052), (.02, .040), (-.20, .046), (YJ, .080)]; full = surf(DP, .040)
OF = lambda y: pk([(YJ, .092), (-.60, .126), (-1.0, .168), (YB, .240)], y); OFS = lambda y: pk([(YJ, .092), (-.60, .120), (-1.0, .185), (YB, .300)], y)          # fronts: distance from the body in front, and at the side
OB = lambda y: pk([(YJ, .086), (-.60, .108), (-1.0, .150), (YB, .225)], y); OBS = lambda y: OFS(y) - .048 * float(S01((YJ + .02 - np.mean(y)) / .16))          # the back lies inside the fronts at the side
GN = lambda y: .85 * float(S01(abs(np.mean(y) - YJ) / .30))          # no relief at the join: there both edges are straight lines
low = lambda y: float(S01((-.22 - np.mean(y)) / .16))
def body_(t, y):
    t = np.asarray(t, float) % 6; o = np.where(side6(t), pk(SQ, y), full(t, max(np.mean(y), YJ))); b = np.where(side6(t), OFS(YJ), np.where(t < 3.5, OF(YJ), OB(YJ))); return lerp(o, b, low(y))
TF = np.array([.5, .97, 1.03, 1.18, 1.36, 1.55, 1.75, 2.0])
def to_edge(T, e): T = np.asarray(T, float); return np.where(T > 1.03, 1.03 + (T - 1.03) / .97 * (e - 1.03), T)
# the band: its upper edge from the belt in front, over the shoulder close to the neck, to the belt behind; nr = the way the cloth looks there
YQ = [.00, .10, .24, .40, .56, .72, .85, .95]; Z_ = lambda y, b: (1 if b else -1) * (.5 + float(full(np.array([(5 + float(EB(y))) if b else (2 - float(EF(y)))]), y)[0]) + .012)
OVER = [((.405, 1.012, -.612), (0, .40, -.92)), ((.495, 1.060, -.522), (.08, .74, -.66)), ((.605, 1.098, -.350), (.20, .94, -.26)), ((.680, 1.122, -.120), (.28, .96, -.04)), ((.680, 1.124, .120), (.28, .96, .04)), ((.605, 1.100, .350), (.20, .94, .26)), ((.495, 1.062, .522), (.08, .74, .66)), ((.405, 1.014, .612), (0, .40, .92))]
QP = [((float(EF(y)), y, Z_(y, 0)), (0, .05, -1)) for y in YQ] + OVER + [((float(EB(y)), y, Z_(y, 1)), (0, .05, 1)) for y in YQ[::-1]]
QA, QN = np.array([a for a, _ in QP], float), np.array([b for _, b in QP], float); QL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(QA, axis=0), axis=1))]; LB = float(QL[-1] * 64)
def lay_(v, h, q):
    """puts a point of the band on the robe, h above it: flat on chest and back, round over the edge of the shoulder; its side at the neck may stand up"""
    x, y, z = v; sg = 1 if z > 0 else -1; x_ = min(abs(x), .97) * np.sign(x); t = np.array([5 + x_ if sg > 0 else 2 - x_]); az = abs(z)
    if y <= .995: k = float(S01((y - .03) / .06)); return A3(x, y, sg * (.5 + float(full(t, y)[0]) + lerp(.002 + .3 * h, .010 + h, k)))          # behind the belt it lies close
    zc = .54; d = A3(az - zc, y - .985); f = .5 + float(full(t, 1.0)[0]) - zc
    if az > zc: r = np.hypot(*d) + 1e-9; w = d[1] / r; return A3(x, .985 + d[1] / r * (lerp(f, .062, w) + .010 + h), sg * (zc + d[0] / r * (lerp(f, .062, w) + .010 + h)))
    ys = float(np.interp(az, [0, .26, zc], [1.058, 1.057, 1.048])) + .010 + h; return A3(x, max(y, ys) if q < .9 else ys, z)
def band(M, n=41):
    p = P['bnd']; s = np.linspace(0, QL[-1], n); a = np.stack([PchipInterpolator(QL, QA[:, i])(s) for i in range(3)], 1); nr = np.stack([PchipInterpolator(QL, QN[:, i])(s) for i in range(3)], 1); nr /= np.linalg.norm(nr, axis=1, keepdims=True); t = np.gradient(a, axis=0); u = np.cross(t, nr); u /= np.linalg.norm(u, axis=1, keepdims=True); u *= np.sign((u @ A3(1, -.8, 0)).mean())
    nr = np.cross(u, t); nr /= np.linalg.norm(nr, axis=1, keepdims=True); nr *= np.sign((nr * QN[np.minimum(np.searchsorted(QL, s), len(QN) - 1)]).sum(1, keepdims=True))
    q, up = (0, .07, .50, .93, 1.), (.010, .022, .024, .020, -.030); G = np.stack([[lay_(v, h, k) for v in a + u * BW * k] for k, h in zip(q, up)]); X = p.uv(s * 64, 0)[0]; m = n // 2; fl = lambda G_, o: (np.cross(G_[0][m + 1] - G_[0][m], G_[1][m] - G_[0][m]) @ o) > 0
    M.grid(G, X, p.uv(0, np.array(q) * BW * 64)[1], flip=fl(G, nr[m])); I = np.stack([G[0], G[0] + u * .010 - nr * .035, G[0] + u * .034 - nr * .080]); M.grid(I, X, p.uv(0, np.array([.1, 1.6, 4.0]))[1], flip=fl(I, -u[m]))          # its edge towards the neck is folded in
def join(M):
    """robe and panels meet in one line: same points, same normals"""
    sl = lambda f: (f(YJ - .12) - f(YJ)) / .12; kf, kb, ks = sl(OF), sl(OB), sl(OFS)
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .55: continue
        if n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + min(OF(YJ), OB(YJ)) - .012: q = np.array([0, kf if v[2] < 0 else kb, np.sign(v[2])])
        elif abs(v[0]) > 1 + OFS(YJ) - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([np.sign(v[0]), ks, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
def onerobe():
    M = Mesh('StoneOneRobe', 'Torso'); f, b = P['rfr'], P['rbk']; ys = [1.02, .945, .84, .70, .54, .38, .24, .14, .06, -.03]
    sheet(M, f, 1, .5, TF, ys, body_, TOP, lambda T, y: to_edge(T, 2 - float(EF(y)) - HB), .80, .034, tuck=(1, 0), uf=UF, med=MED(f)); sheet(M, b, 1, .5, TF, ys, body_, TOP, lambda T, y: 7 - to_edge(T, 2 - float(EB(y)) - HB), .80, .034, tuck=(1, 0), uf=UK, med=MED(b))
    R_ = np.array([.5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5]); yr = [.02, -.10, -.26, YJ]          # the waist, whole all round under the belt
    for p, uf, a in ((f, UF, 0), (b, UK, 3)):
        sheet(M, p, 1, .5, R_ + a, yr, body_, TOP, None, lambda y: .5 * GN(y), .030, tuck=(1, 0), uf=uf, med=MED(p))
        sheet(M, p, 1, .5, R_ + a, [YJ + .03, YJ - .02, YJ - .06, YJ - .10], lambda t, y, a=a: np.where(side6(np.asarray(t, float) % 6), OFS(YJ), OB(YJ) if a else OF(YJ)) - float(np.interp(-np.mean(y), [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .10], [.034, .034, .040, .046])), TOP, gain=0, uf=uf)          # lip behind the top of each panel: no light through the join
    s_ = P['should']; W = np.array([0, .09, .20, .34, .5, .66, .80, .91, 1.]); K = np.array([0, .22, .45, .68, .84, .95, 1.]); XI = np.array([.445, .50, .59, .72, .775, .72, .59, .50, .445]); G = []          # shoulder: one smooth piece from front to back, hollow round the neck, its inner edge under the band
    for i, xi in enumerate(XI):
        r = []
        for k in K:
            x = lerp(xi, 1.014, k); o = lambda q: float(full(np.array([(5 + min(x, .97)) if q else (2 - min(x, .97))]), 1.0)[0]) + .5; f_, b_ = o(0), o(1); h = float(np.interp(x, [.4, .8, .93, .985, 1.014], [.006, .010, .004, -.010, -.040])); y, z = ((.975, -f_ + .050), (1.020, -f_ + .020), (1.040, -f_ + .080), (1.048, -.26), (1.049, 0), (1.048, .26), (1.040, b_ - .080), (1.020, b_ - .020), (.975, b_ - .050))[i]; r.append((x, y + (h if 0 < i < 8 else min(h, 0) * .4), z))
        G.append(r)
    G = np.array(G); a_, b_ = s_.uv((G[..., 0] - .44) / .574 * 40.5, np.repeat((W * 60)[:, None], len(K), 1)); face(M, G, a_, b_, (0, 1, 0)); band(M); return join(M.finish(56))
FT = np.array([0, 1, 2, 3, 4, 5, 6.])
def front_(name, left):
    """one front, 6 columns by 9 rows, one closed skin: outside, turned edge, lining"""
    M = Mesh(name, 'Torso'); f = P['rfr']; ys = np.linspace(YJ, YB, 10)
    def w(T, y): e = 2 - float(XO(np.mean(y))); t = np.interp(T, FT, [SF, .70, .97, 1.03, lerp(1.03, e, .34), lerp(1.03, e, .68), e]); return 4 - t if left else t
    def off(t, y): t = np.asarray(t, float); past = np.clip((SF + .10 - np.where(t < 2, t, 4 - t)) / .10, 0, 1); return np.where(side6(t % 6), OFS(y) + .012 * past * float(S01((YJ - np.mean(y)) / .2)), OF(y))
    sheet(M, f, 1, .5, FT[::-1] if left else FT, ys, off, TOP, w, lambda y: .60 * float(S01((YJ - np.mean(y)) / .40)), .030, 10, ends=(1, 1), uf=UF, med=MED(f), lp=P['lin']); return join(M.finish(56))
def back_():
    """the back, 12 columns by 9 rows, round both corners to a little past the middle of the side, under the fronts"""
    M = Mesh('StoneOneRobeBack', 'Torso'); b = P['rbk']; T = [4 - SB, 3.70, 3.97, 4.03, 4.34, 4.67, 5.0, 5.33, 5.66, 5.97, 6.03, 6.30, 6 + SB]
    sheet(M, b, 1, .5, T, np.linspace(YJ, YB, 10), lambda t, y: np.where(side6(np.asarray(t, float) % 6), OBS(y), OB(y)), TOP, None, lambda y: .60 * float(S01((YJ - np.mean(y)) / .40)), .030, 10, ends=(1, 1), uf=UK, med=MED(b), lp=P['lin']); return join(M.finish(56))
YS = -.55; TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def sleeve1(M):
    p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [1.004, .93, .78, .56, .32, .10, -.12, -.32, -.51, YS], limb_off([(1.0, .034), (.86, .060), (.50, .096), (.12, .148), (-.12, .190), (-.32, .232), (YS, .285)], .16), 1.004, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=7, th=.034, lp=P['lin']); r = G[0]; flat(M, [r, r * [.95, 1, .95] + [0, .028, 0], r * [.80, 1, .80] + [0, .042, 0], r * [.45, 1, .45] + [0, .048, 0], r * [0, 1, 0] + [0, .049, 0]], p, (0, 1, 0))
# ---------------------------------------------------------------- belt
GAP, HX, HOLES = .115, .195, (-.055, -.165, -.275)          # half of the gap between its ends, the holes
WO = lambda t: np.interp(np.asarray(t, float) % 6, [0, .97, 1.03, 2.0, 2.97, 3.03, 3.97, 4.03, 5.0, 5.97, 6.0], [.094, .096, .122, .142, .122, .096, .096, .120, .132, .120, .094])
def lacebelt():          # two sheets: the painting begins at t 0
    M = Mesh('StoneLaceBelt', 'Torso'); p = P['blt']; mid = (WT + WB) / 2
    yf = lambda t, y: mid + (y - mid) * (1 - .17 * np.exp(-((np.abs(np.asarray(t) - 2) - GAP) / .07) ** 2))          # the ends in front are a little lower, with round corners
    for T, e in (([2 + GAP, 2.18, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97], (1, 0)), ([-.03, .03, .5, .97, 1.03, 1.35, 1.68, 1.82, 2 - GAP], (0, 1))): sheet(M, p, 1, .5, T, [WT, WT - .022, -.10, -.225, WB + .022, WB], lambda t, y: WO(t) - (.012 if y in (WT, WB) else 0), WT, gain=.7, th=.034, line=6, ends=e, uf=lambda t: 64 * np.asarray(t, float), yf=yf, med=MED(p))
    b = P['bak']; sheet(M, b, 1, .5, [1.75, 2.0, 2.25], [WT - .035, mid, WB + .035], lambda t, y: WO(t) - .030, WT, gain=0, tuck=(1, 1), uf=lambda t: 20 + (np.asarray(t, float) - 2) * 64)
    zf = lambda x, y, u: (x, y, -.5 - float(WO(2 - x)) - u); c = P['crd']; r = .0165; rod(M, c, zf(HX, HOLES[0], .006), zf(-HX, HOLES[0], .006), r, 4, (0, 0, -1), rows=1)
    for a, b_ in zip(HOLES, HOLES[1:]):
        rod(M, c, zf(HX, a, .004), zf(-HX, b_, .004), r, 4, (0, 0, -1), rows=1); m = (a + b_) / 2
        for q in ((-HX, a, 0, m), (0, m, HX, b_)): rod(M, c, zf(q[0], q[1], .004 if q[0] else .026), zf(q[2], q[3], .026 if not q[2] else .004), r, 4, (0, 0, -1), rows=1)          # over the other one
    k = HOLES[2] - .012; [rod(M, c, zf(s * HX, HOLES[2], .004), zf(0, k, .022), r, 4, (0, 0, -1), rows=1) for s in (1, -1)]; pillow(M, c, A3(*zf(0, k - .004, .006)), (.074, .066, .050), n=(3, 3), gain=0, edge=.7)          # knot
    for s, l in ((1, .235), (-1, .205)): e = A3(*zf(s * .075, k - l, .004)); g = A3(*zf(s * .045, k - .10, .020)); rod(M, c, zf(s * .010, k - .01, .030), tuple(g), r, 5, None, 0, 1); rod(M, c, tuple(g), tuple(e), r, 5, None, 0, 1)
    return M.finish(50)
SPEC = dict(StoneOneRobeFrontR=dict(pre='ORR', x=(.90, .28), hinge=YJ, step=.38, rows=3, hem=YB, back=0), StoneOneRobeFrontL=dict(pre='ORL', x=(-.28, -.90), hinge=YJ, step=.38, rows=3, hem=YB, back=0), StoneOneRobeBack=dict(pre='ORB', x=(.62, 0., -.62), hinge=YJ, step=.38, rows=3, hem=YB, back=1)); OFF = dict(StoneOneRobeFrontR=OF, StoneOneRobeFrontL=OF, StoneOneRobeBack=OB)
def right_(): M = Mesh('StoneOneSleeveR', 'Right Arm'); sleeve1(M); return M.finish(58)
B21 = dict(StoneHighNeck=(highneck, S), StoneOneRobe=(onerobe, S), StoneOneRobeFrontR=(lambda: front_('StoneOneRobeFrontR', 0), S), StoneOneRobeFrontL=(lambda: front_('StoneOneRobeFrontL', 1), S), StoneOneRobeBack=(back_, S), StoneOneSleeveR=(right_, S), StoneLaceBelt=(lacebelt, S))
if __name__ == '__main__':
    ms = run('stone21', {S: (2048, 2048)}, [paint_robe, paint_top, paint_belt], B21, [])
    import json, geo, moving_4344 as M4; D = [M4.skinned(ms[n], s, OFF[n], f'{R}/models/hq_{S}_{n.lower()}.glb') for n, s in SPEC.items()]
    for d in D: d['prefix'] = d['pre']
    json.dump(D, open(f'{R}/models/stone21_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=np.array((2048, 2048), float)); np.savez(f'{R}/models/stone21_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print({n: len(m.F) for n, m in ms.items()}, 'sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
