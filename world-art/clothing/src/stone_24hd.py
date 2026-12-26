"""Stone 24 in HD (24-hd.png): maroon wrap top over the RIGHT shoulder only, with one wide short sleeve and a sewn-on border that crosses chest and back; dark brown belt wound in three turns, tied with crossing thongs in front and behind; from it one long tan cloth in the middle, front and back, almost to the ankle. Everything for everyone. Sheet v24 (2048 x 1024; free for the accessories: x 1680 to 2040, y 0 to 430).
Parts: StoneShoulderWrap (shoulder, chest, back, border; hem y -.34 under the belt), StoneWideSleeveR (right arm only), StoneThongBelt (a dye of its own), StoneLongClothFront and StoneLongClothBack (whole panels with bones, SPEC below).
Not here: the black top is StoneHighNeck of 21 (the same garment); trousers, sandals and forearm wraps are shared pieces.
Wrap, border and sleeve after stone_21hd.py, turns of the belt after sand_52hd.py, panels after stone_22hd.py. Front and back panel read one painting."""
from hd import *
from scipy.interpolate import PchipInterpolator
from sand_52hd import calm, softfold, dash, turned, seam_, line_
from mist_17hd import soft
S, KR = 'v24', 4.7; SIZE = (2048, 1024); TOP = 1.02; V = lambda y: (TOP - y) * 64; pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
HEM = -.34; WT, WB = -.04, -.46; WH = (WT - WB) * 64          # hem of the wrap top; belt
YU, YJ, YB = -.36, -.45, -2.30          # panel: still top edge under the belt, hinge, hem
TA, TB = .38, 3.38; WS = 2.66 * 64; SF, SB = .40, .60
FX = lambda x: 64 * (2 - np.asarray(x, float) - TA); UF = lambda t: 64 * (np.asarray(t, float) - TA)
BX = lambda x: WS - 64 * (2 - np.asarray(x, float) - TA); UK = lambda t: WS - 64 * (7 - np.asarray(t, float) - TA)          # the back strip: mirrored, so it ends at the right side
E_ = PchipInterpolator([-3, -.10, .02, .30, .49, .66, .85, .96, 1.2], [-.95, -.94, -.88, -.55, -.285, -.03, .21, .335, .42])          # x of the diagonal edge, front and back
BW, HB = .225, .14          # width of the border; how far under it the cloth itself ends
# ---------------------------------------------------------------- paint
def paint_wrap():
    H = V(HEM); y_ = lambda c: TOP - c.y / 64
    for n, x0, seed, X, back in (('rfr', 18, 2401, FX, 0), ('rbk', 850, 2402, BX, 1)):
        A, c = pnt(n, S, x0, 8, WS, H, KR, seed, smooth=2.4); c.ripple(.10, 9, 6); s = -1 if back else 1; x_ = lambda x: float(X(x))
        ln = [(x_(E_(y)), V(y)) for y in np.linspace(1.05, -.2, 30)]; e, q = line_(c, ln, (c.x - X(E_(y_(c)))) * s < 0); e = np.where(c.y < V(-.12), e, 20)
        c.D *= 1 - .50 * np.exp(-((e - BW * 64 - .4) / .9) ** 2); c.D *= 1 - .16 * np.exp(-((e - BW * 64 - 2) / 3.) ** 2)          # shadow beside the border
        # folds: from shoulder and armpit towards the waist, drawn together above the belt
        L = ((.92, .46, .52, .24, 1.3), (.88, .18, .36, .02, 1.2), (-.06, .28, .34, .08, 1.1), (.62, .78, .40, .52, .9)) if not back else ((.92, .50, .50, .26, 1.3), (.90, .20, .42, .04, 1.2), (.10, .34, .50, .10, 1.0))
        for a, y0, b, y1, k in L: soft(c, (x_(a), V(y0)), (x_(b), V(y1)), .11 * s, 4.6, 1.15 * k)
        for x, d, l in ((.84, 5, 14), (.54, 3, 10), (.14, 2, 12), (-.26, -2, 9), (-.58, -3, 7)): softfold(c, x_(x), -.02, -.02 + l / 40, d * s, .65, 3.6)
        k = 6.6 if not back else WS - 6.6; seam_(c, [(k, V(.30)), (k, H)], (-1.6 * s,))
        if back: seam_(c, [(x_(0), V(.38)), (x_(0), H)], (1.7,))
        calm(c, .30); fine(A, 1.05, .97, celshade=.30, dirt=.015, wear=.45)
    # sleeve, half way round: 0 = inside, 32-96 = front (and back), 128 = outside
    h = (1.004 - YS) * 64; A, c = pnt('slv', S, 520, 655, 128, h, KR, 2403, smooth=2.4); c.ripple(.12, 9, 6)
    for a in ((24, 18, 52, 32, 1.4), (104, 12, 84, 26, 1.3), (36, 30, 46, 60, 1.4), (86, 28, 80, 62, 1.3), (110, 32, 114, 60, 1.2), (62, 38, 60, 62, 1.0), (12, 34, 16, 58, .9)): crease(c, *a, 3.0, .07)
    for a in ([(68, 24), (78, h + 4), (66, h + 4)], [(100, 28), (111, h + 4), (101, h + 4)]): m = c.poly(a, .6); c.shade(m, .89)          # flat folds that open towards the hem, as drawn
    seam_(c, [(127.6, 0), (127.6, h)], ()); turned(c, h - c.y, 6.8, c.x); calm(c, .30); fine(A, 1.05, .97, celshade=.30, dirt=.015, wear=.45)
    B, c = pnt('bnd', S, 520, 440, LB, BW * 64, KR, 2404, smooth=1.4); c.ripple(.14, 3, 12); h = BW * 64; dash(c, h - c.y - 2.3, c.x, 1.); dash(c, c.y - 2.0, c.x, 1.); [ink(c, [(0, y), (LB, y)], .5, .40) for y in (.2, h - .2)]; calm(c, .3); fine(B, 1.09, 1.03, celshade=.16, wear=.45, dirt=.01)
    T, c = pnt('should', S, 1145, 655, 42, 60, 4.2, 2405, smooth=2); c.ripple(.2, 7, 6); calm(c, .3); fine(T, 1.05, 1.05); lining(S, 1345, 655, 2406, '#7d7876')
def paint_belt():
    W, c = pnt('blt', S, 520, 530, 384, WH, 3.9, 2421, True, 1.6); c.H += .14 * c.noise(2.5, 6); t = c.x / 64; y = c.y / WH
    for i in range(3):          # each turn: rounded, an edge with one row of stitches, shade under it
        a, b = B_(t, i), B_(t, i + 1); k = S01((y - a) / (b - a)); on_ = (y >= a) & (y < b); c.H += .8 * np.sin(np.pi * k) ** .5 * on_; d = (y - b) * WH; c.D *= 1 - .50 * np.exp(-(d / .55) ** 2) - .22 * np.exp(-((d - 1.2) / 1.1) ** 2) * (d > 0)
        for e in ((y - a) * WH, (b - y) * WH): dash(c, e - 1.5, c.x, on_ * .8 * (i != 1))
    for x0, y0, x1, y1 in ((86, 5, 118, 9), (170, 4, 140, 8), (90, 23, 120, 20), (172, 24, 138, 21), (280, 4, 312, 8), (362, 5, 330, 9), (284, 23, 316, 20)): crease(c, x0, y0, x1, y1, .7, 1.6, .06)
    calm(c, .3); fine(W, 1.06, .96, twill=.010, celshade=.18, wear=.7, dirt=.04, rough=.72)
    R_, c = pnt('crd', S, 1460, 655, 10, 40, 6, 2423, smooth=.8, col='#21150f', tint=0); q = ((c.x + c.y * .9) / 5.0) % 1; c.H += .5 * np.sin(np.pi * q) ** .7; c.D *= 1 - .26 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); c.Cl = 1; R_.done(rough=.85, dirt=.05)
WP = 110.; HW = lambda y: np.interp(-np.asarray(y, float), [-YU, -YB], [.69, .83]); VP = lambda y: (YU + .02 - np.asarray(y, float)) * 64
def paint_cloth():
    H = float(VP(YB)); A, c = pnt('lng', S, 18, 440, WP, H, 4.7, 2431, smooth=2.6); c.ripple(.08, 11, 6); y = YU + .02 - c.y / 64; m = WP / 2; e = HW(y) * 64 - np.abs(c.x - m)
    turned(c, e, 4.8, c.y); turned(c, H - c.y, 6.6, c.x)
    # quiet: a few long soft folds that run out from the belt, two flat ones low down
    for x, y0, y1, d, a, w in ((-25, -.46, -1.50, -4, 1.5, 3.4), (-9, -.46, -1.15, -2, 1.0, 3.0), (12, -.46, -1.30, 3, 1.2, 3.2), (28, -.46, -1.75, 4, 1.5, 3.4), (-17, -1.45, -2.22, -3, 1.0, 3.6), (18, -1.60, -2.22, 2, 1.0, 3.6)):
        q = S01((c.y - VP(y0)) / (VP(y1) - VP(y0))); z = c.x - m - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * np.sin(np.pi * q ** .7) ** 1.2 * np.exp(-(z / w) ** 2)
    for x, y0, d in ((-20, -.46, -3), (25, -.46, 4)): k = c.poly([(m + x - .5, VP(y0)), (m + x + .5, VP(y0)), (m + x + d + 2.6, H * .55), (m + x + d - 2.6, H * .55)], .8); c.shade(k * sstep(H * .55, H * .30, c.y), .90)
    for x, d in ((-14, -4), (13, 3)): k = c.poly([(m + x, H * .62), (m + x + d + 3.4, H + 4), (m + x + d - 3.4, H + 4)], .8); c.shade(k * sstep(H * .60, H * .78, c.y), .92)
    c.D *= 1 - .36 * sstep(VP(-.58), VP(-.47), c.y); c.H = c.blur(c.H, .12); calm(c, .2); fine(A, 1.04, .97, celshade=.24, dirt=.015, wear=.40)
# ---------------------------------------------------------------- wrap top
DP = [(1.02, .104, .104), (.72, .114, .108), (.42, .118, .106), (.20, .136, .122), (.08, .140, .126), (.01, .128, .116), (-.05, .092, .088), (-.12, .070, .068), (HEM, .062, .062)]          # it bags over the belt a little and is flat under it
SQ = [(1.0, .046), (.60, .052), (.08, .056), (-.05, .044), (-.12, .036), (HEM, .034)]; full = surf(DP, .040); body_ = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y))
TF = np.array([.5, .97, 1.03, 1.18, 1.36, 1.55, 1.75, 2.0])
def to_edge(T, e): T = np.asarray(T, float); return np.where(T > 1.03, 1.03 + (T - 1.03) / .97 * (e - 1.03), T)
# the border: its upper edge from the belt in front, over the shoulder close to the neck, to the belt behind; nr = the way the cloth looks there
YQ = [-.10, .02, .12, .26, .40, .56, .72, .85, .95]; Z_ = lambda y, b: (1 if b else -1) * (.5 + float(full(np.array([(5 + float(E_(y))) if b else (2 - float(E_(y)))]), y)[0]) + .012)
OVER = [((.405, 1.012, -.612), (0, .40, -.92)), ((.495, 1.060, -.522), (.08, .74, -.66)), ((.605, 1.098, -.350), (.20, .94, -.26)), ((.680, 1.122, -.120), (.28, .96, -.04)), ((.680, 1.124, .120), (.28, .96, .04)), ((.605, 1.100, .350), (.20, .94, .26)), ((.495, 1.062, .522), (.08, .74, .66)), ((.405, 1.014, .612), (0, .40, .92))]
QP = [((float(E_(y)), y, Z_(y, 0)), (0, .05, -1)) for y in YQ] + OVER + [((float(E_(y)), y, Z_(y, 1)), (0, .05, 1)) for y in YQ[::-1]]
QA, QN = np.array([a for a, _ in QP], float), np.array([b for _, b in QP], float); QL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(QA, axis=0), axis=1))]; LB = float(QL[-1] * 64)
def lay_(v, h, q):
    """puts a point of the border on the cloth, h above it: flat on chest and back, round over the edge of the shoulder; its side at the neck may stand up"""
    x, y, z = v; sg = 1 if z > 0 else -1; x_ = min(abs(x), .97) * np.sign(x); t = np.array([5 + x_ if sg > 0 else 2 - x_]); az = abs(z)
    if y <= .995: k = float(S01((y + .10) / .10)); return A3(x, y, sg * (.5 + float(full(t, y)[0]) + lerp(.002 + .3 * h, .008 + h, k)))          # behind the belt it lies close
    zc = .54; d = A3(az - zc, y - .985); f = .5 + float(full(t, 1.0)[0]) - zc
    if az > zc: r = np.hypot(*d) + 1e-9; w = d[1] / r; return A3(x, .985 + d[1] / r * (lerp(f, .062, w) + .008 + h), sg * (zc + d[0] / r * (lerp(f, .062, w) + .008 + h)))
    ys = float(np.interp(az, [0, .26, zc], [1.058, 1.057, 1.048])) + .008 + h; return A3(x, max(y, ys) if q < .9 else ys, z)
def border(M, n=41):
    p = P['bnd']; s = np.linspace(0, QL[-1], n); a = np.stack([PchipInterpolator(QL, QA[:, i])(s) for i in range(3)], 1); nr = np.stack([PchipInterpolator(QL, QN[:, i])(s) for i in range(3)], 1); nr /= np.linalg.norm(nr, axis=1, keepdims=True); t = np.gradient(a, axis=0); u = np.cross(t, nr); u /= np.linalg.norm(u, axis=1, keepdims=True); u *= np.sign((u @ A3(1, -.8, 0)).mean())
    nr = np.cross(u, t); nr /= np.linalg.norm(nr, axis=1, keepdims=True); nr *= np.sign((nr * QN[np.minimum(np.searchsorted(QL, s), len(QN) - 1)]).sum(1, keepdims=True))
    q, up = (0, .07, .50, .94, 1.), (.008, .016, .016, .014, -.024); G = np.stack([[lay_(v, h, k) for v in a + u * BW * k] for k, h in zip(q, up)]); X = p.uv(s * 64, 0)[0]; m = n // 2; fl = lambda G_, o: (np.cross(G_[0][m + 1] - G_[0][m], G_[1][m] - G_[0][m]) @ o) > 0
    M.grid(G, X, p.uv(0, np.array(q) * BW * 64)[1], flip=fl(G, nr[m])); I = np.stack([G[0], G[0] + u * .010 - nr * .035, G[0] + u * .034 - nr * .080]); M.grid(I, X, p.uv(0, np.array([.1, 1.6, 4.0]))[1], flip=fl(I, -u[m]))          # its edge towards the neck is folded in
def wraptop():
    M = Mesh('StoneShoulderWrap', 'Torso'); f, b = P['rfr'], P['rbk']; ys = [1.02, .945, .84, .70, .54, .38, .24, .14, .06, -.01, -.06, -.12, HEM]; g = lambda y: .80 * float(S01((np.mean(y) + .16) / .2)) + .1
    sheet(M, f, 1, .5, TF, ys, body_, TOP, lambda T, y: to_edge(T, 2 - float(E_(y)) - HB), g, .034, tuck=(1, 0), uf=UF, med=MED(f)); sheet(M, b, 1, .5, TF, ys, body_, TOP, lambda T, y: 7 - to_edge(T, 2 - float(E_(y)) - HB), g, .034, tuck=(1, 0), uf=UK, med=MED(b))
    s_ = P['should']; W = np.array([0, .09, .20, .34, .5, .66, .80, .91, 1.]); K = np.array([0, .22, .45, .68, .84, .95, 1.]); XI = np.array([.445, .50, .59, .72, .775, .72, .59, .50, .445]); G = []          # shoulder: one smooth piece from front to back, hollow round the neck, its inner edge under the border
    for i, xi in enumerate(XI):
        r = []
        for k in K:
            x = lerp(xi, 1.014, k); o = lambda q: float(full(np.array([(5 + min(x, .97)) if q else (2 - min(x, .97))]), 1.0)[0]) + .5; f_, b_ = o(0), o(1); h = float(np.interp(x, [.4, .8, .93, .985, 1.014], [.006, .010, .004, -.010, -.040])); y, z = ((.975, -f_ + .050), (1.020, -f_ + .020), (1.040, -f_ + .080), (1.048, -.26), (1.049, 0), (1.048, .26), (1.040, b_ - .080), (1.020, b_ - .020), (.975, b_ - .050))[i]; r.append((x, y + (h if 0 < i < 8 else min(h, 0) * .4), z))
        G.append(r)
    G = np.array(G); a_, b_ = s_.uv((G[..., 0] - .44) / .574 * 40.5, np.repeat((W * 60)[:, None], len(K), 1)); face(M, G, a_, b_, (0, 1, 0)); border(M); return M.finish(56)
YS = -.06; TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def sleeve1():
    M = Mesh('StoneWideSleeveR', 'Right Arm'); p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [1.004, .93, .80, .62, .44, .28, .13, -.02, YS], limb_off([(1.0, .034), (.86, .062), (.62, .098), (.40, .142), (.20, .196), (.06, .240), (YS, .285)], .16), 1.004, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=6, th=.034, lp=P['lin'])
    r = G[0]; flat(M, [r, r * [.95, 1, .95] + [0, .028, 0], r * [.80, 1, .80] + [0, .042, 0], r * [.45, 1, .45] + [0, .048, 0], r * [0, 1, 0] + [0, .049, 0]], p, (0, 1, 0)); return M.finish(58)
# ---------------------------------------------------------------- belt
def B_(t, i):
    """edges of the turns round the body, 0 = top, 1 = bottom; they rise and fall a little"""
    t = np.asarray(t, float) * np.pi / 3; return (0 * t + (0, .36, .66, 1.)[i]) + (0, .022, -.024, 0)[i] * np.sin(t - 1.05) + (0, .010, .012, 0)[i] * np.sin(2 * t + i)
WO = lambda t: np.interp(np.asarray(t, float) % 6, [0, .97, 1.03, 2.0, 2.97, 3.03, 3.97, 4.03, 5.0, 5.97, 6.0], [.070, .074, .106, .122, .106, .074, .074, .104, .118, .104, .070])
QR = [0, .10, .5, .93, 1.05, 1.5, 1.93, 2.05, 2.5, 2.92, 3.]; PR = [-.012, .010, .020, .014, -.008, .013, .008, -.012, .010, .006, -.014]
def cord(M, pts, closed=False, r=.021, n=4):
    """cord along points that lie on the belt; the side towards the belt is left out"""
    p = P['crd']; A = np.array(pts, float); t = np.roll(A, -1, 0) - np.roll(A, 1, 0) if closed else np.gradient(A, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); o = A * [1, 0, 1]; o = np.where((np.abs(A[:, [0]]) > 1.02), np.sign(A) * [1, 0, 0], np.sign(A) * [0, 0, 1.]); o = o - t * (o * t).sum(1, keepdims=True); o /= np.linalg.norm(o, axis=1, keepdims=True); s = np.cross(t, o); an = np.radians(np.linspace(-125, 125, n + 1)); G = np.stack([A + (np.cos(a) * o + np.sin(a) * s) * r for a in an])
    if closed: G = np.concatenate([G, G[:, :1]], 1); A = np.vstack([A, A[:1]])
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))] * 64; v = 38 - np.abs(L % 76 - 38) + 1; m = 1; M.grid(G, p.uv(np.linspace(0, 10, n + 1), 0)[0][:, None] + 0 * v, np.repeat(p.uv(0, v)[1][None], n + 1, 0), flip=(np.cross(G[n // 2, 1] - G[n // 2, 0], G[n // 2 + 1, 0] - G[n // 2, 0]) @ o[0]) > 0)
def thongbelt():
    M = Mesh('StoneThongBelt', 'Torso'); p = P['blt']; T = [.02, .5, .97, 1.03, 1.30, 1.65, 2.0, 2.35, 2.70, 2.97, 3.03, 3.5, 3.97, 4.03, 4.34, 4.67, 5.0, 5.33, 5.66, 5.97, 6.02]; pr = lambda q: float(np.interp(q, QR, PR))
    def yf(t, q): i = min(int(q), 2); return WT - (B_(t, i) * (1 - q + i) + B_(t, i + 1) * (q - i)) * (WT - WB)
    sheet(M, p, 1, .5, T, QR, lambda t, q: WO(t) + pr(q) * np.where(side6(np.asarray(t, float) % 6), .6, 1.), WT, gain=.7, tuck=(1, 1), yf=yf, uf=lambda t: 64 * np.asarray(t, float), med=MED(p))
    mid = lambda t: WT - (float(B_(t, 1)) + float(B_(t, 2))) / 2 * (WT - WB)
    def at(t, y, u): x, z = outline(np.array([t % 6]), 1, .5, WO(np.array([t])) + .010 + u); return (float(x[0]), y, float(z[0]))
    f = lambda x: float(np.interp(abs(x), [0, .16, .34, .70, 1.], [-.082, -.052, .012, .030, .030]))          # two thongs go all round; in front and behind they cross twice, with a small eye in the middle
    TC = [.06, .94, 1.06, 1.34, 1.66, 1.84, 2.0, 2.16, 2.34, 2.66, 2.94, 3.06, 3.94]
    for s in (1, -1):
        pt = []
        for a in (0, 3):
            for t in TC[:-1]:
                x = (2 - t) if 1 <= t <= 3 else (1. if t < 1 else -1.); u = .004 if abs(abs(x) - .30) > .06 else (.014 if (x * s > 0) else .002); pt.append(at(t + a, mid(t + a) + s * f(x), u))
        cord(M, pt, True)
        for a in (2, 5):          # and a longer pair over it, from groove to groove
            cord(M, [at(a + s * x, WT - (WT - WB) * y, u) for x, y, u in ((-.72, .06, -.030), (-.62, .12, .004), (-.32, .31, .016 + .006 * s), (0, .51, .030 if s > 0 else .012), (.32, .71, .016 + .006 * s), (.62, .90, .004), (.72, .96, -.030))])
    return M.finish(50)
# ---------------------------------------------------------------- panels
OQ = [(YU, .068), (YJ, .078), (-.56, .098), (-.80, .130), (-1.0, .155), (-1.2, .178), (-1.5, .212), (-1.8, .248), (-2.0, .276), (-2.17, .294), (YB, .302)]; O_ = lambda y: pk(OQ, y)          # distance from the body: .03 clear of the balloon trousers
YP = [YU, YJ] + list(np.linspace(YJ, YB, 15)[1:])
def longcloth(name, back):
    """one whole flat panel, 8 columns by 15 rows, one closed skin: outside, turned edges, lining"""
    M = Mesh(name, 'Torso'); p = P['lng']; c_ = 5 if back else 2; sheet(M, p, 1, .5, np.linspace(-1, 1, 9), YP, lambda t, y: 0 * np.asarray(t, float) + O_(y), YU + .02, lambda T, y: c_ + np.asarray(T) * float(HW(np.mean(y))), lambda y: .60 * float(S01((YJ - np.mean(y)) / .30)), .026, 16, ends=(1, 1), uf=lambda t: WP / 2 + 64 * (np.asarray(t, float) - c_), med=MED(p), lp=P['lin']); return M.finish(56)
SPEC = dict(StoneLongClothFront=dict(pre='SLF', x=(.46, 0., -.46), hinge=YJ, step=.46, rows=4, hem=YB, back=0), StoneLongClothBack=dict(pre='SLB', x=(.46, 0., -.46), hinge=YJ, step=.46, rows=4, hem=YB, back=1))
B24 = dict(StoneShoulderWrap=(wraptop, S), StoneWideSleeveR=(sleeve1, S), StoneThongBelt=(thongbelt, S), StoneLongClothFront=(lambda: longcloth('StoneLongClothFront', 0), S), StoneLongClothBack=(lambda: longcloth('StoneLongClothBack', 1), S))
if __name__ == '__main__':
    ms = run('stone24', {S: SIZE}, [paint_wrap, paint_belt, paint_cloth], B24, [])
    import json, geo, moving_4344 as M4; at = np.array(SIZE, float); D = [M4.skinned(ms[n], s, O_, f'{R}/models/hq_{S}_{n.lower()}.glb', atlas=at) for n, s in SPEC.items()]
    for d in D: d['prefix'] = d['pre']
    json.dump(D, open(f'{R}/models/stone24_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=at); np.savez(f'{R}/models/stone24_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print({n: len(m.F) for n, m in ms.items()}, 'sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))