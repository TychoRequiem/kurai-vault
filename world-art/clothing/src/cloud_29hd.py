"""Cloud 29 in HD (29-hd.png): short white jacket, open in front, stand collar, short wide sleeves, thin ochre edge; under it a crimson crossover tunic (left over right) to the middle of the thigh with side slits, held by a thin black cord that goes round twice and is tied on the wearer's left. Everything for everyone. Sheet v29 (2048 x 2048).
Parts: CloudShortJacket, CloudShortSleeveR/L, CloudCrossTunic (still, down to the hinge under the lower cord, with the cord belt), CloudCrossTunicFront (with the two ends of the cord) and CloudCrossTunicBack (whole panels with bones, SPEC below).
Not here: trousers, forearm and shin wraps, sandals (shared). Drawn: cloud29_shirt (white, V in front, for the tunic's dye): "python cloud_29hd.py cloth".
After cloud_27hd.py (jacket, sleeve, panels) and cloud_26hd.py (crossover, files). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash
from mist_18hd import turned, line_, seam_
from mist_17hd import soft
from stone_19hd import same, uf_, pk
from cloud_25hd import white, tube
S, KT, KJ = 'v29', 4.5, 4.7; TOP = 1.02; V = lambda y: (TOP - y) * 64; F_ = lambda t: float(uf_(t))
OCHRE, CORD = same('#a08a55'), same('#2b2b2e')          # painted, not dyed: thin edge of the jacket, cord of the tunic
YJ, YB = -.375, -1.36          # hinge of the panels, under the middle of the lower cord; hem
YC, RC = (-.270, -.375), .043          # the two turns of the cord, half its thickness
JH, SH = -.20, .27          # hem of the jacket, of the sleeve
XE = lambda y: np.interp(y, [JH, 1.0], [.520, .370])          # half of the opening of the jacket
APEX, WIDE, XV, WR = .60, .36, .74, -.24          # neck opening of the tunic; where the upper band goes under the cord
EQ = [(YJ, .465), (-.48, .47), (-.58, .55), (-.75, .68), (-1.0, .78), (YB, .87)]; E_ = lambda y: pk(EQ, y)          # edge of the side slit along the outline: .5 = middle of the side, 1 = corner
ED = 3.0          # width of the ochre edge
# ---------------------------------------------------------------- paint
def calm2(c, k=.10):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 1.0 else 1.)          # light cloth: no blotches at all
def edge_(c, e, q, m=1.):
    """narrow binding of another colour along an edge; the dye stops there (cloud_27hd.py)"""
    k = sstep(ED + .25, ED - .25, e) * m; c.layer(k, OCHRE, .9, tint=0, keep=.6, shadow=.5, sr=1.5); c.Cl = np.maximum(getattr(c, 'Cl', 0), np.clip(k * 1.5, 0, 1)); c.D *= 1 - .45 * np.exp(-((e - ED - .1) / .45) ** 2) * m; dash(c, e - ED - 1.9, q, m)
def paint_tunic():
    H = V(YB); J, c = split('tun', S, [(18, 8), (1044, 8)], 384, H, KT, 29001); c.ripple(.06, 9, 6)
    for a in ((F_(1.10), .30, F_(1.60), .06, .7), (F_(2.90), .40, F_(2.30), .10, .9), (F_(2.92), .06, F_(2.20), -.16, .9), (F_(2.70), .24, F_(2.10), -.02, .6), (F_(4.10), .40, F_(4.50), .12, .8), (F_(5.90), .40, F_(5.50), .12, .8), (F_(2.70), -.42, F_(1.98), -.86, 1.0), (F_(1.30), -.42, F_(1.66), -.66, .8), (F_(4.40), -.42, F_(4.86), -.72, .9), (F_(5.62), -.42, F_(5.24), -.68, .8)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .08, 4.4, 1.5 * a[4])
    for t, y0, y1, d in ((1.22, -.46, -1.34, -2), (2.80, -.50, -1.34, 2), (1.70, -.75, -1.34, -1), (4.22, -.46, -1.34, -2), (5.78, -.46, -1.34, 2), (5.10, -.75, -1.34, 1)): soft(c, (F_(t), V(y0)), (F_(t) + d, V(y1)), .02, 4.6, 1.3)
    for x, d, a in ((60, -4, .9), (92, 3, .8), (120, -3, .8), (148, 5, .9), (248, -4, .9), (276, 3, .7), (304, -3, .7), (330, 4, .9)): soft(c, (x, V(-.24)), (x + d, V(.02)), .05, 3.0, a); soft(c, (x + 5, V(-.40)), (x + 5 + d, V(-.60)), .05, 3.0, a)          # drawn in by the cord
    for x in (192, .2): seamline(c, [(x, V(.30)), (x, V(-.50))], (1.6,), .5, .7, .34)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): q = [(x + 3.0 * d, -2), (x + 3.0 * d, V(.34)), (x - d, V(.24))]; ink(c, q, .5, .36); c.seam(q, .6, .5, False); stitches(c, [(x + 1.3 * d, -2), (x + 1.3 * d, V(.33))], (0,))
    for pts in ([(96 + 64 * .40, V(.95)), (96, V(APEX)), (96 - 64 * XV, V(WR))], [(96 - 64 * .40, V(.95)), (96, V(APEX - .04))]): d, _, _ = c.dist(pts); c.D *= 1 - .30 * np.exp(-((np.abs(d) - 6.0) / 1.9) ** 2) * (np.abs(d) > 5.6)          # soft shadow beside the bands
    seam_(c, [(F_(2 - XV - .02), V(-.36)), (F_(2 - XV - .02) - 1, H)], (-1.7,), .5, .9, .46)          # edge of the upper layer below the cord
    w = c.x % 192; w = np.minimum(w, 192 - w); e = w - np.interp(c.y, [V(a) for a, _ in EQ], [(b - .5) * 64 for _, b in EQ]); turned(c, e, 4.4, c.y, sstep(V(-.52), V(-.60), c.y)); turned(c, H - c.y, 6.2, c.x * 382.2 / 384)
    for y in YC: c.D *= 1 - .36 * np.exp(-((c.y - V(y) - 3.0) / 3.2) ** 2)          # shade of the cord
    calm(c, .12); fine(J, 1.03, .98, celshade=.20, dirt=.01, wear=.30)
    T, c = pnt('should', S, 660, 1560, 42, 60, 3.4, 29002, smooth=2); c.ripple(.08, 7, 6); ink(c, [(36.4, 0), (36.4, 60)], .45, .36); stitches(c, [(38.4, 0), (38.4, 60)], (0,)); calm(c, .12); fine(T, 1.04, 1.04, celshade=.16, dirt=.01); lining(S, 1060, 1560, 29003, '#7d7974')
    L, c = pnt('lap', S, 18, 1800, 300, 12, 5.2, 29004, smooth=1.3); c.ripple(.14, 3, 9); c.H += .6 * np.sin(np.pi * S01(c.y / 12)) ** .5; [stitches(c, [(0, y_), (300, y_)], (0,)) for y_ in (2.1, 9.9)]; calm(c, .12); fine(L, 1.06, 1.02, celshade=.12, dirt=.01, wear=.35)
    C, c = pnt('crd', S, 18, 1920, 60, 16, 6, 29005, True, .8, CORD, 0); c.Cl = 1 + 0 * c.H; q = (c.y / 16 * 5 + c.x / 5.0) % 1; c.H += .30 * np.sin(np.pi * q) ** .7; c.D *= 1 - .22 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); C.done(rough=.86, dirt=.03)
def paint_jacket():
    H = V(JH); J, c = split('jkt', S, [(18, 730), (1044, 730)], 384, H, KJ, 29011); c.ripple(.06, 9, 6); y_ = TOP - c.y / 64
    for a in ((F_(1.05), .46, F_(1.32), .18, .9), (F_(2.95), .46, F_(2.68), .18, .9), (F_(4.08), .50, F_(4.44), .14, 1.0), (F_(5.92), .50, F_(5.56), .14, 1.0), (F_(4.10), .12, F_(4.42), -.12, .7), (F_(5.90), .12, F_(5.58), -.12, .7)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .08, 4.0, 1.1 * a[4])
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .36)
    seam_(c, [(288, 0), (288, H)], (1.7,), .5, .8, .40); f = c.x < 192; edge_(c, np.where(f, np.abs(c.x - 96) - XE(y_) * 64, 99), c.y, f * 1.); edge_(c, H - c.y, c.x * 382.2 / 384)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.6 * d, -2), (x + 2.6 * d, V(.34)), (x - d, V(.24))], .5, .38)          # seam of the sleeve
    calm2(c); fine(J, 1.04, .98, celshade=.13, dirt=.01, wear=.18)
    L, c = pnt('collar', S, 660, 1310, 200, 27, 4.2, 29012, smooth=1.6); c.ripple(.08, 4, 9); c.H += .7 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); edge_(c, e, np.where(e >= c.y - .01, c.x, c.y)); seamline(c, [(0, 24.2), (200, 24.2)], (-1.8,), .6); calm2(c); fine(L, 1.06, .98, celshade=.14, dirt=.01, wear=.35)
    I, c = pnt('collarin', S, 660, 1450, 200, 20, 3.4, 29013, smooth=2, col='#c9c6c0'); c.ripple(.2, 3, 7); calm(c); fine(I, 1., .74, twill=.01, celshade=.1)
    T, c = pnt('jsh', S, 860, 1560, 42, 60, 3.4, 29014, smooth=2); c.ripple(.08, 7, 6); ink(c, [(39.0, -2), (39.0, 62)], .5, .36); calm2(c); fine(T, 1.05, 1.05, celshade=.14, dirt=.01)
    Q, c = pnt('jlin', S, 1200, 1560, 30, 30, 3, 29015, smooth=2, col='#a9a6a0'); c.ripple(.2, 5, 5); clean(Q, 1, 1, dirt=0, pad=10)
    h = (1.036 - SH) * 64; A, c = pnt('slv', S, 18, 1310, 128, h, KJ, 29016, smooth=2.4); c.ripple(.08, 9, 6)
    for a in ((24, 12, 48, 24, 1.1), (104, 10, 84, 24, 1.0), (40, 22, 46, 46, 1.0), (86, 22, 82, 46, 1.0), (112, 22, 114, 46, .8)): soft(c, (a[0], a[1]), (a[2], a[3]), .08, 3.8, 1.0 * a[4])
    seam_(c, [(127.6, 0), (127.6, h)], ()); edge_(c, h - c.y, c.x); calm2(c); fine(A, 1.05, .98, celshade=.13, dirt=.01, wear=.18)
# ---------------------------------------------------------------- tunic
DP = [(1.02, .064, .066), (.72, .074, .070), (.40, .082, .076), (.10, .088, .082), (-.10, .092, .088), (-.20, .088, .084), (YC[0], .064, .062), (-.32, .076, .074), (YJ, .070, .070)]; SQ = [(1.0, .016), (.40, .024), (.0, .034), (-.20, .036), (YC[0], .024), (YJ, .030)]
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y))
OF = lambda y: pk([(YJ, .070), (-.46, .098), (-.62, .118), (-1.0, .160), (YB, .200)], y); OS = lambda y: pk([(YJ, .030), (-.46, .056), (-.62, .078), (-1.0, .126), (YB, .165)], y)
def shoulders(M, s_, x0, f_, b_, up=0.):
    """tops of the shoulders (cloud_26hd.py); up = how much higher"""
    X = np.array([x0, x0 + .016, .50, .62, .75, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .007, .010, .008, .002, -.008, -.036]); W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): a = .5 + f_(min(x, .97)); z = .5 + b_(min(x, .97)); G.append([((x - .09 * (x < x0 + .02) * (i > 3)) * q, y + (h + up if 0 < i < 6 else min(h, 0) * .4), v) for i, (y, v) in enumerate(((.975, -a + .050), (1.016, -a + .020), (1.030, -a + .075), (1.038, 0), (1.030, z - .075), (1.016, z - .020), (.975, z - .050)))])
        u, v = s_.uv(np.repeat(((X - x0) / (1.014 - x0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), u, v, (0, 1, 0))
FX = lambda y, x1, y1: lerp(.40, x1, np.clip((.95 - y) / (.95 - y1), 0, 1) ** .96)
def bands(M):
    """collar: one strip from the crossing over the wearer's right shoulder, behind the neck, down over the left one and across to the right hip; close to the neck, the jacket goes over it"""
    f = lambda y: -float(FX(y, -XV, WR)); dn = np.linspace(.86, WR, 10); up = np.linspace(APEX - .07, .86, 5)
    a = [on(bs, float(FX(y, 0., APEX - .08)), y, -.006) for y in up]; n = [(0, .06, -1)] * 5; o = [(.440, .985, -.590), (.505, 1.050, -.430), (.560, 1.070, -.13), (.560, 1.066, .17), (.440, 1.058, .440), (.225, 1.052, .575)]; m = [(.10, .35, -.93), (.45, .66, -.62), (.82, .50, -.35), (.95, .28, .1), (.72, .10, .66), (.35, .08, .93)]; K = lambda q: [(-x, y, z) for x, y, z in q[::-1]]
    strip3(M, 'lap', a + o + [(0, 1.052, .600)] + K(o) + [on(bs, f(y), y, .003) for y in dn], n + m + [(0, .08, 1)] + K(m) + [(0, .06, -1)] * 10, [.185], .024)
TF = np.array([.5, .97, 1.03, 1.15, 1.31, 1.48, 1.66, 1.84, 1.9999])
def cordring(M):
    T = [.02, .5, .96, 1.04, 1.3, 1.6, 2.0, 2.4, 2.7, 2.96, 3.04, 3.5, 3.96, 4.0, 4.04, 4.4, 4.8, 5.2, 5.6, 5.96, 6.02]; k = np.array([1, .72, 0, -.72, -1.])
    for y, o in zip(YC, (.064, .070)):
        sheet(M, P['crd'], 1, .5, T, list(y + RC * k), lambda t, q, y=y, o=o: np.where(side6(np.asarray(t, float) % 6), .024, o) + .004 + .050 * np.sqrt(max(1 - ((np.mean(q) - y) / RC) ** 2, 0)), y + RC, gain=0, med=0., uf=lambda t: 60 - np.abs(np.asarray(t, float) * 30 % 120 - 60), v0=.2, kv=15.6 / (2 * RC * 64))
KX = -.56          # knot, on the wearer's left
def knot(M):
    z = -.5 - .070; Z = lambda u: z - u
    for d in (.034, -.030): tube(M, [(KX + d - .012, YC[0] + .062, Z(.030)), (KX + d - .006, YC[0] + .030, Z(.088)), (KX + d, (YC[0] + YC[1]) / 2, Z(.106)), (KX + d + .008, YC[1] - .024, Z(.092)), (KX + d + .012, YC[1] - .060, Z(.030))], .036, 5, 1)
    tube(M, [(KX - .078, -.290, Z(.05)), (KX - .040, -.306, Z(.120)), (KX + .030, -.334, Z(.128)), (KX + .076, -.350, Z(.05))], .036, 5, 1)
def ends(M):
    """the two hanging ends, on the front panel: they move with it"""
    zf = lambda y, u=.034: -.5 - OF(y) - u
    for a, l in ((.050, .80), (-.052, .735)):
        p = [(KX + a * .3, YJ - .012, zf(YJ, .058)), (KX + a * .75, YJ - .10, zf(YJ - .10, .044)), (KX + a, -.60, zf(-.60)), (KX + a * 1.05, -l, zf(-l))]; tube(M, p, .031, 5, 1); tube(M, [(KX + a * 1.05, -l + .058, zf(-l + .058)), (KX + a * 1.06, -l - .012, zf(-l - .012))], .041, 6, 1)
def tunic():
    M = Mesh('CloudCrossTunic', 'Torso'); p = P['tun']; ys = [1.02, .90, .76, APEX, .42, .24, .06, -.10, -.20, YC[0], -.32, YJ, -.45]; vn = vneck(APEX, WIDE); lip = lambda t, y: np.maximum(bs(t, max(np.mean(y), YJ)) - (.040 if np.mean(y) < YJ - .01 else 0), .014)
    for at, w in ((lambda T: T, vn), (lambda T: 4 - T, vn), (lambda T: 3 + T, None), (lambda T: 7 - T, None)): sheet(M, p, 1, .5, TF, ys, lip, TOP, lambda T_, y, at=at, w=w: at(w(T_, y) if w else T_), lambda y: .8 if y > -.22 else .3, .034, tuck=(1, 0), uf=uf_, med=MED(p), mod=neckmod(1.0, 1.0, .36))
    shoulders(M, P['should'], .36, lambda x: float(bs(np.array([2 - x]), 1.0)[0]), lambda x: float(bs(np.array([5 + x]), 1.0)[0])); bands(M); cordring(M); knot(M); return M.finish(56)
TP = np.array([.44, .72, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.28, 3.56])
def panel_(name, back):
    """front or back, 12 columns by 9 rows, one closed skin: outside, turned edges, lining (cloud_27hd.py)"""
    M = Mesh(name, 'Torso'); p = P['tun']; r = lambda T, y: np.where(T < .97, .97 - (.97 - T) / (.97 - TP[0]) * (.97 - E_(y)), T); wp = lambda T, y: np.where(T <= 2, r(T, y), 4 - r(4 - T, y)) + 3 * back
    off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), OS(y) - .014 * back * float(S01((YJ - np.mean(y)) / .1)), OF(y)); sheet(M, p, 1, .5, TP, [YJ, -.44, -.54, -.66, -.79, -.93, -1.07, -1.215, YB], off, TOP, wp, lambda y: .60 * float(S01((YJ - np.mean(y)) / .40)), .028, 9, ends=(1, 1), uf=uf_, med=MED(p), lp=P['lin']); None if back else ends(M); return M.finish(56)
# ---------------------------------------------------------------- jacket
JP = [(1.02, .128, .128), (.72, .140, .132), (.40, .148, .140), (.10, .160, .152), (JH, .182, .172)]; JQ = [(1.0, .046), (.40, .058), (.0, .092), (JH, .128)]; jf0 = surf(JP, .040); jf = lambda t, y: np.maximum(jf0(t, y), full(t, y) + .036); jb = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(JQ, y), jf(t, y))
def jacket():
    M = Mesh('CloudShortJacket', 'Torso'); p = P['jkt']; ys = [1.045, .955, .84, .70, .52, .34, .16, .0, JH + .012, JH]; T = np.array([.5, .97, 1.03, 1.18, 1.34, 1.48, 1.62]); w = lambda T, y: np.where(T > 1.03, 1.03 + (T - 1.03) / .59 * (.97 - float(XE(np.mean(y)))), T); k = dict(uf=uf_, med=MED(p), lp=P['jlin'], tuck=(1, 0))
    L = 4 - T[::-1]; L[-1] = 3.4999
    sheet(M, p, 1, .5, T, ys, jb, TOP, w, .8, .036, 9, ends=(0, 1), **k); sheet(M, p, 1, .5, L, ys, jb, TOP, lambda T_, y: 4 - w(4 - T_, y), .8, .036, 9, ends=(1, 0), **k)
    sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.27, 4.51, 4.75, 5.0, 5.25, 5.49, 5.73, 5.97, 6.03, 6.4999], ys, jb, TOP, None, .8, .036, 4, mod=neckmod(1.045, 1.045, .36), **k)
    x = np.linspace(-.33, .33, 7); z = np.array([.5 + float(jb(np.array([5 + v]), 1.0)[0]) for v in x]); N_ = np.stack([np.stack([x, 0 * x + y, q], 1) for y, q in ((1.066, z - .30), (1.066, z - .075), (1.054, z - .016), (1.020, z - .004))]); a, b = P['jsh'].uv(np.repeat(np.linspace(6, 32, 7)[None], 4, 0), np.repeat(np.array([[36.], [50], [54], [57]]), 7, 1)); face(M, N_, a, b, (0, 1, .4))          # closes the back of the neck under the collar
    shoulders(M, P['jsh'], .372, lambda x: float(jb(np.array([2 - x]), 1.0)[0]), lambda x: float(jb(np.array([5 + x]), 1.0)[0]), .034); stand(M, 1.360, 1.300, (.625, .612), (.700, .725), 144, 21, .985, .036); return M.finish(56)
TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def sleeve(M):
    p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [1.036, .95, .82, .66, .50, .37, SH + .02, SH], limb_off([(1.036, .040), (.90, .066), (.65, .116), (.45, .164), (SH, .205)], .16), 1.036, gain=lambda y: .8 * float(S01((1.036 - y) / .14)), line=5, th=.034, lp=P['jlin']); r = G[0]; flat(M, [r, r * [.95, 1, .95] + [0, .022, 0], r * [.80, 1, .80] + [0, .034, 0], r * [.45, 1, .45] + [0, .040, 0], r * [0, 1, 0] + [0, .041, 0]], p, (0, 1, 0))
SPEC = dict(CloudCrossTunicFront=dict(pre='XTF', x=(.5, 0., -.5), hinge=YJ, step=.33, rows=3, hem=YB, back=0), CloudCrossTunicBack=dict(pre='XTB', x=(.5, 0., -.5), hinge=YJ, step=.33, rows=3, hem=YB, back=1)); TUNE = dict(CloudCrossTunicFront=dict(Edge=.05), CloudCrossTunicBack=dict(Edge=.05, Air=.95))
B29 = dict(CloudShortJacket=(jacket, S), **two(S, 'CloudShortSleeve', 'Arm', sleeve), CloudCrossTunic=(tunic, S), CloudCrossTunicFront=(lambda: panel_('CloudCrossTunicFront', 0), S), CloudCrossTunicBack=(lambda: panel_('CloudCrossTunicBack', 1), S))
def shirt29(t, l): m = t.rect(-9, -9, 400, 140) * (1 - t.poly([(128 - 25, -9), (128 + 25, -9), (128 + 22, 4), (128, (1 - APEX) * 64), (128 - 22, 4)], .3)); t.layer(m, '#e4e4e4', 0); t.ripple(.3, 9, 6, m)
def files(ms, nr, SPEC, off, size):
    """json, skinned panels, still parts, points for the poses (cloud_26hd.py)"""
    import json, geo, moving_4344 as M4; at = np.array(size, float); s = f'v{nr}'; D = [M4.skinned(ms[n], q, off[n], f'{R}/models/hq_{s}_{n.lower()}.glb', atlas=at) for n, q in SPEC.items()]
    for d in D: d['prefix'] = d['pre']
    json.dump(D, open(f'{R}/models/cloud{nr}_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{s}.glb', atlas=at); np.savez(f'{R}/models/cloud{nr}_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print('sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('cloud29', shirt29)
    ms = run('cloud29', {S: (2048, 2048)}, [paint_tunic, paint_jacket], B29, []); 'paint' in sys.argv and white(S); files(ms, 29, SPEC, {n: OF for n in SPEC}, (2048, 2048))
