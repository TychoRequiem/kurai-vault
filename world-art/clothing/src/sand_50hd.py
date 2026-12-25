"""Sand 50 in HD (50-hd.png), townsperson: long linen dress with wide long sleeves; long open sleeveless vest in greyed ochre with a dark edge; dark wound sash. Everything for everyone. Sheet v50.
Dress: TownDress (body to the hinge), TownDressFront / TownDressBack (moved by bones: skirt_50.py), TownDressVeil (still, round the hips), TownDressSleeveR/L.
Vest, a separate item: TownVest (body to the hinge), TownVestFront (both halves in one part) / TownVestBack: same rows, columns and bone places as the dress panels, further out, so they make the same turns (Like in ClothMotion).
Sash, a separate item: TownSash. In front it lies under the vest, behind over it, as drawn; it goes through the slits at the sides, under the arms.
Drawn: sand50_shirt, sand50_pants (linen, to below the knee). Shared: SandCrossSandalR/L, SandFootR/L (sheet sandshared).
Order of the layers at the side, from the body: veil, dress back, dress front, vest back, vest front."""
from hd import *
S = 'v50'; TOP = 1.02; V = lambda y: (TOP - y) * 64
YJ, YD, YV = -.62, -2.48, -1.80          # hinge, hem of the dress, hem of the vest (torso space)
EDGE = '#2f2826'          # painted, not dyed: the game version of the sheet lifts painted darks; this one comes out as the sash in #463c38
at_ = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
KD, KV = 3.9, 4.6
UDF = lambda t: 64 * (np.asarray(t, float) - .06); UDB = lambda t: 64 * (np.asarray(t, float) - 3.06); UVF = lambda t: 64 * (np.asarray(t, float) - .32); UVB = lambda t: 64 * (np.asarray(t, float) - 3.32)
XO = lambda y: at_([(1.02, .355), (.60, .375), (0, .41), (YJ, .48), (YV, .48)], y)          # half of the opening of the vest
NW = lambda y: at_([(1.02, .36), (.97, .345), (.93, .305), (.89, .215), (.86, .045), (.58, 0)], y)          # half of the neck opening of the dress, with its short slit
# distance from the body
FD = lambda y: at_([(YJ, .086), (-1.0, .130), (-1.5, .172), (YV, .200), (YD, .262)], y); BD = lambda y: at_([(YJ, .080), (-1.0, .122), (-1.5, .165), (YV, .192), (YD, .250)], y)
SA = lambda y: at_([(YJ, .034), (-1.0, .055), (-1.5, .090), (YV, .112), (YD, .165)], y); G1, G2, G3 = .040, .085, .125          # side of the dress back; the other layers lie so much further out
FV = lambda y: at_([(YJ, .152), (-1.0, .188), (-1.5, .230), (YV, .258)], y); BV = lambda y: at_([(YJ, .134), (-1.0, .178), (-1.5, .222), (YV, .250)], y)
# ---------------------------------------------------------------- paint
def calm(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def softfold(c, x, y0, y1, d, a, w=3.0):
    q = S01((c.y - V(y0)) / (V(y1) - V(y0))); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def dash(c, d, q, m=1.):
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def turned(c, e, w, q, m=1., st=1.6):
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.0, keep=.6, shadow=.55, sr=1.7); c.D *= 1 - .38 * np.exp(-((e - w - .1) / .45) ** 2) * m; dash(c, e - w + st, q, m)
def edged(c, k, col=EDGE):
    """band of dark cloth on the vest, not dyed with it"""
    c.layer(np.clip(k, 0, 1), col, 1.2, tint=0, keep=.35, shadow=.6, sr=1.8)
FIN = dict(celshade=.22, dirt=.015, wear=.30)
def paint_dress():
    H = V(YD); W = UDF(3.94)
    for n, x0, seed in (('df', 18, 5001), ('db', 1018, 5002)):
        F, c = pnt(n, S, x0, 8, W, H, KD, seed, smooth=2.6); c.ripple(.03, 11, 6); mid = W / 2; X = lambda x: mid - 64 * x if n == 'df' else mid + 64 * x          # x to the wearer's right
        for s_ in (1, -1):
            for a, y0, b, y1, k in ((.90, .42, .55, .22, 1.2), (.92, .06, .58, -.06, 1.0)): crease(c, X(s_ * a), V(y0), X(s_ * b), V(y1), k, 3.0, .10 * -s_)
        L = ((-.80, -.50, -2.44, 4, 1.5), (-.36, -.46, -2.2, 3, 1.4), (.12, -.62, -2.5, -5, 1.6), (.47, -.46, -2.0, -2, 1.2), (.82, -.55, -2.44, -4, 1.5)) if n == 'df' else ((-.82, -.50, -2.44, 4, 1.5), (-.42, -.62, -2.5, 2, 1.4), (.06, -.46, -2.1, 3, 1.2), (.44, -.60, -2.5, -4, 1.6), (.84, -.50, -2.44, -4, 1.4))
        for x, y0, y1, d, a in L: softfold(c, X(x), y0, y1, d, a, 3.4)
        for x, y0, d in (((-.60, -1.25, 1), (.30, -1.0, -1), (.72, -1.5, 1)) if n == 'df' else ((-.24, -1.35, 1), (.62, -1.1, -1), (-.76, -1.6, -1))): m = c.poly([(X(x), V(y0)), (X(x) + 8 * d, H + 4), (X(x) - 4 * d, H + 4)], .6); c.shade(m, .87)
        for x, k in ((-.62, .8), (-.2, .7), (.24, .8), (.66, .7)): c.fold((X(x), V(-.47)), (X(x * 1.08), V(-.72)), w=2.0, amp=k, taper=(.4, .05))          # small gathers under the sash
        if n == 'df':
            q = [(mid - 64 * NW(y), V(y)) for y in (1.04, .97, .93, .89, .86, .72, .58)]; q = q + [(2 * mid - a, b) for a, b in q[::-1][1:]]; d = np.abs(c.dist(q)[0]); f = (c.y < V(.50)) * 1.; m = sstep(5.2, 4.8, d) * f; c.layer(m, CLO, .8, keep=.6, shadow=.40, sr=1.5); c.D *= 1 - .28 * np.exp(-((d - 5.2) / .45) ** 2) * f; dash(c, d - 3.6, c.x + c.y, f)
        for x in (UDF(3.90), UDF(.10)): ink(c, [(x, 0), (x, H)], .5, .35)
        for x in (UDF(3.90), UDF(.10)): c.D *= 1 - .30 * np.exp(-((c.x - x) / 3.) ** 2)
        turned(c, H - c.y, 7.2, c.x); calm(c, .05); fine(F, 1.03, .97, **FIN)
    h = (1 + .60) * 64; A, c = pnt('slv', S, 1438, 912, 128, h, KV, 5003, smooth=2.4); c.ripple(.12, 9, 6)          # half way round: 0 = inside, 32-96 front (and back), 128 = outside
    for q in ((92, 10, 76, 30, 1.4), (36, 12, 50, 30, 1.2), (118, 20, 106, 38, 1.0)): crease(c, *q, 2.8, .08)
    for x, d, a in ((52, -4, 1.3), (82, 3, 1.4), (108, 5, 1.1)): q = S01((c.y - 34) / (h - 34)); c.H += a * np.sin(np.pi * q ** .8 * .8) * np.exp(-((c.x - x - d * q) / 3.2) ** 2)
    seamline(c, [(-2, 3.4), (130, 3.4)], (1.6,), .5, .7, .36); turned(c, h - c.y, 6.6, c.x); calm(c); fine(A, 1.05, .96, **FIN)
    N, c = pnt('neckb', S, 1438, 1600, 200, 14, 2.9, 5004, smooth=1.4); c.H += .6 * np.sin(np.pi * S01(c.y / 14)); stitches(c, [(0, 4), (200, 4)], (0,)); ink(c, [(0, 13), (200, 13)], .5, .4); calm(c); fine(N, 1.04, .98, **FIN)
    T, c = pnt('should', S, 1438, 1668, 42, 60, 3.2, 5005, smooth=2); c.ripple(.2, 7, 6); seamline(c, [(38.6, 0), (38.6, 60)], (-1.6,), .5, .7, .30); calm(c); fine(T, 1.04, 1.04, **FIN)
    L, c = pnt('lin', S, 1790, 1668, 30, 30, 3, 5006, False, 2, '#aea89e'); c.ripple(.2, 5, 5); clean(L, 1, 1, dirt=0, pad=10)
def paint_vest():
    H = V(YV)
    F, c = pnt('vf', S, 18, 912, UVF(1.65), H, KV, 5011, smooth=2.4); c.ripple(.08, 9, 6); X = lambda x: UVF(2 - x)          # the wearer's right half; the left one is mirrored
    for q in ((.88, .20, .56, .02, 1.4), (.90, -.10, .58, -.28, 1.2), (.86, .62, .60, .50, .9)): crease(c, X(q[0]), V(q[1]), X(q[2]), V(q[3]), q[4], 2.8, .11)
    for x, y0, y1, d, a in ((.86, -.40, -1.76, -3, 1.5), (.66, -.55, -1.80, -1, 1.2), (1.3, -.6, -1.8, -2, 1.0)): softfold(c, X(x), y0, y1, d, a)
    m = c.poly([(X(.80), V(-1.0)), (X(.80) + 3, H + 4), (X(.80) - 8, H + 4)], .8); c.shade(m, .90)
    ys = (1.02, .60, 0, YJ, YV); ue = np.interp(c.y, [V(y) for y in ys], [X(XO(y)) for y in ys]); e = ue - c.x; h = H - c.y
    arm = [(UVF(1.095), V(1.06)), (UVF(1.095), V(.55)), (UVF(1.05), V(.30)), (UVF(.90), V(.12)), (UVF(.62), V(.02)), (UVF(.2), V(0))]; da = np.abs(c.dist(arm)[0])
    edged(c, sstep(4.2, 3.8, da)); dash(c, da - 2.6, c.y - c.x); edged(c, sstep(8.2, 7.8, h)); dash(c, h - 6.4, c.x); edged(c, sstep(10.7, 10.3, e)); dash(c, e - 8.9, c.y); dash(c, e - 1.8, c.y); c.D *= 1 - .10 * sstep(.8, 0, e)
    calm(c, .45); fine(F, 1.04, .97, celshade=.26, dirt=.015, wear=.35)
    B_, c = pnt('vb', S, 440, 912, UVB(6.68), H, 4.5, 5012, smooth=2.4); c.ripple(.08, 9, 6); X = lambda x: UVB(5 + x)
    for s_ in (1, -1):
        for a, y0, b, y1, k in ((.90, .34, .56, .16, 1.4), (.90, .10, .46, -.02, 1.3), (.60, .02, .30, -.06, .9)): crease(c, X(s_ * a), V(y0), X(s_ * b), V(y1), k, 2.8, .11 * -s_)
        for x, k in ((.70, 1.3), (.40, 1.0), (.16, .7)): c.fold((X(s_ * x), V(-.47)), (X(s_ * x * 1.1), V(-.84)), w=2.2, amp=k, taper=(.4, .04))
    for x, y0, y1, d, a in ((-.80, -.60, -1.78, -4, 1.5), (-.34, -.8, -1.8, -2, 1.1), (.30, -.7, -1.8, 2, 1.2), (.78, -.60, -1.78, 4, 1.5)): softfold(c, X(x), y0, y1, d, a)
    for x, y0, d in ((-.58, -1.0, 1), (.62, -.85, -1)): m = c.poly([(X(x), V(y0)), (X(x) + 7 * d, H + 4), (X(x) - 3 * d, H + 4)], .8); c.shade(m, .90)
    ink(c, [(X(0), V(1.0)), (X(0), V(-.05))], .5, .22); h = H - c.y
    for s_ in (1, -1):
        q = lambda t: UVB(5 + s_ * (2 - t)); arm = [(q(1.095), V(1.06)), (q(1.095), V(.55)), (q(1.05), V(.30)), (q(.90), V(.12)), (q(.62), V(.02)), (q(.4), V(0))]; da = np.abs(c.dist(arm)[0]); edged(c, sstep(4.2, 3.8, da)); dash(c, da - 2.6, c.y + s_ * c.x)
    edged(c, sstep(8.2, 7.8, h)); dash(c, h - 6.4, c.x); calm(c, .45); fine(B_, 1.04, .97, celshade=.26, dirt=.015, wear=.35)
    L, c = pnt('collar', S, 1438, 1412, 200, 27, 2.9, 5013, smooth=1.6, col=EDGE, tint=0); c.ripple(.2, 4, 9); c.H += .9 * np.sin(np.pi * S01(c.y / 27)) ** .8; [stitches(c, [(0, q), (200, q)], (0,)) for q in (4., 22.)]; ink(c, [(0, 26), (200, 26)], .6, .4); calm(c, .45); fine(L, 1.05, .98, celshade=.2, wear=.3, dirt=0)
    I, c = pnt('collarin', S, 1438, 1516, 200, 20, 2.9, 5014, smooth=2, col='#8d877b', tint=0); c.ripple(.4, 3, 7); fine(I, .95, .70, twill=0, celshade=.15)
    T, c = pnt('shouldv', S, 1608, 1668, 42, 60, 3.2, 5015, smooth=2); c.ripple(.2, 7, 6); edged(c, sstep(33.6, 34.0, c.x)); dash(c, c.x - 35.4, c.y); calm(c, .45); fine(T, 1.04, 1.04, dirt=.015, wear=.35)
    L, c = pnt('linv', S, 1910, 1668, 30, 30, 3, 5016, False, 2, '#8d877b', 0); c.ripple(.2, 5, 5); clean(L, 1, 1, dirt=0, pad=10)
def paint_sash():
    W, c = pnt('wrp', S, 18, 1888, 384, 25, 5.0, 5021, True, 1.5); t = c.x / 64; c.ripple(.10, 4, 14); w_ = np.where((t >= 1) & (t <= 3), np.cos(np.pi * (t - 1) / 2), -np.cos(np.pi * ((t - 3) % 6) / 4))
    for v0, sl in ((18.5, 2.6), (12.0, -3.0), (6.4, 2.0)):          # from below: each turn lies over the one under it
        d = c.y - (v0 + sl * w_ + .5 * np.sin(t * np.pi + v0)); m = sstep(.25, -.25, d); c.layer(m, CLO, .85, keep=.55, shadow=.35, sr=1.6); c.H += .45 * np.exp(-((d + 1.1) / .8) ** 2); c.D *= 1 - .34 * np.exp(-((d - .25) / .42) ** 2)
    for u, v, du, dv, a in ((92, 14, 40, 3, .8), (150, 9, -34, 3, .7), (128, 20, 40, -2, .7), (270, 6, 44, 2, .7), (350, 14, -42, 2, .8), (290, 19, 46, -2, .7)): crease(c, u, v, u + du, v + dv, a, 1.4, .06)
    stitches(c, [(0, 22.6), (384, 22.6)], (0,)); calm(c, .3); fine(W, 1.05, .95, twill=.020, celshade=.22, wear=.25, dirt=.0)
def paint_v50(): paint_dress(); paint_vest(); paint_sash()
# ---------------------------------------------------------------- shared shapes
bul_ = lambda q: np.sin(np.pi * np.clip(q, 0, 2) / 2).clip(0) ** .5
FRT = [1.03, 1.27, 1.52, 1.76, 2.0, 2.24, 2.48, 2.73, 2.97]; TF = np.array([.10, .36, .64, .97] + FRT + [3.03, 3.36, 3.64, 3.90]); TB = np.array([3.10, 3.36, 3.64, 3.97] + [t + 3 for t in FRT] + [6.03, 6.36, 6.64, 6.90])
YS = [YJ, -.74, -.87, -1.02, -1.18, -1.34, -1.50, -1.65, YV, -2.02, -2.25, -2.44, YD]; NV = YS.index(YV) + 1          # rows; the vest has the first NV of them
low = lambda y, a=.32: float(S01((.32 - np.mean(y)) / a))
REL = lambda y: .55 * float(S01((YJ - np.mean(y)) / .45))
def rl(p, uf, t, y): return np.where(side6(np.asarray(t, float) % 6), 0, p.rel(uf(t), np.full(np.shape(t), V(np.mean(y)))) - MED(p))
def offDF(t, y): return np.where(side6(np.asarray(t, float) % 6), SA(y) + G1, FD(y) + REL(y) * rl(P['df'], UDF, t, y))
def offDB(t, y): return np.where(side6(np.asarray(t, float) % 6), SA(y), BD(y) + REL(y) * rl(P['db'], UDB, t, y))
mir = lambda t: np.where(np.asarray(t) > 2, 4 - np.asarray(t, float), t)
def offVF(t, y): return np.where(side6(np.asarray(t, float) % 6), SA(y) + G3, np.maximum(FV(y) + REL(y) * rl(P['vf'], UVF, mir(t), y), offDF(t, y) + .050))
def offVB(t, y): return np.where(side6(np.asarray(t, float) % 6), SA(y) + G2, np.maximum(BV(y) + REL(y) * rl(P['vb'], UVB, t, y), offDB(t, y) + .048))
def flip_(M, a):
    for i in range(a, len(M.v)): v, u, f = M.v[i] * [-1, 1, 1], M.uv[i], M.f[i]; k = f.min(); M.add(v, u, (f - k)[:, ::-1])
def weld(A, B):
    """body and panel meet in one line at the hinge: same points get the same normal"""
    n = 0; ib = np.where(np.abs(B.V[:, 1] - YJ) < .003)[0]
    for i in np.where(np.abs(A.V[:, 1] - YJ) < .003)[0]:
        for j in ib:
            if np.abs(A.V[i] - B.V[j]).max() < .003 and A.N[i] @ B.N[j] > .6 and abs(A.N[i][1]) < .6: q = A.N[i] + B.N[j]; q[1] *= .5; A.N[i] = B.N[j] = q / np.linalg.norm(q); n += 1
    return n
LY = [YJ + .03, YJ - .02, YJ - .06, YJ - .09]
def lip(M, p, T, uf, off, d): sheet(M, p, 1, .5, T, LY, lambda t, y: off(t, YJ) - float(np.interp(-y, [-q for q in LY], d)), TOP, gain=0, uf=uf)
def shoulders(M, s_, x0, f_, b_, dy=0., kx=1.):
    X = np.array([x0, x0 + .016, .46, .60, .75, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .006, .009, .010, .008, .002, -.008, -.036]); W = np.array([0, .10, .28, .5, .72, .90, 1.]); G = []
    for x, h in zip(X, H_): a = .5 + f_(min(x, .97)); z = .5 + b_(min(x, .97)); G.append([(x * kx, y + dy + (h if 0 < i < 6 else min(h, 0) * .4), q) for i, (y, q) in enumerate(((.975, -a + .050), (1.016, -a + .020), (1.030, -a + .070), (1.038, 0), (1.030, z - .070), (1.016, z - .020), (.975, z - .050)))])
    u, v = s_.uv(np.repeat(((X - x0) / (1.014 - x0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), u, v, (0, 1, 0))
# ---------------------------------------------------------------- dress
SDD = lambda t, y: at_([(1.02, .010), (.42, .012), (.10, .024), (-.44, .030), (YJ, SA(YJ))], y) + G1 * float(S01((-.46 - np.mean(y)) / .16)) * np.clip(np.minimum(np.asarray(t, float) % 6, np.abs(4 - np.asarray(t, float) % 6)) / .10, 0, 1)
def offbF(t, y):
    t = np.asarray(t, float); e = at_([(1.02, .030), (.4, .032), (0, .036), (-.44, .042), (YJ, FD(YJ))], y); m = at_([(1.02, .060), (.7, .076), (.4, .080), (.05, .060), (-.12, .044), (-.44, .044), (YJ, FD(YJ))], y); return np.where(side6(t % 6), SDD(t, y), lerp(e, m, bul_(t - 1)))
def offbB(t, y):
    t = np.asarray(t, float); e = at_([(1.02, .030), (0, .032), (-.44, .038), (YJ, BD(YJ))], y); m = at_([(1.02, .052), (.4, .050), (0, .040), (-.44, .040), (YJ, BD(YJ))], y); return np.where(side6(t % 6), SDD(t, y), lerp(e, m, bul_(t % 6 - 4)))
def towndress():
    M = Mesh('TownDress', 'Torso'); f, b = P['df'], P['db']; ys = [1.02, .97, .93, .89, .86, .58, .40, .20, 0, -.20, -.44, -.53, YJ]; g = lambda y: .45 * float(S01((1.0 - np.mean(y)) / .2)) * float(S01(abs(np.mean(y) - YJ) / .2)) * (.4 if -.5 < np.mean(y) < 0 else 1)
    w = lambda T, y: np.where(T > 1.03, 1.03 + (T - 1.03) * (2 - NW(y) - 1.03) / .97, T); nm = neckmod(1.0, 1.0, .37)
    for at in (lambda T: T, lambda T: 4 - T): sheet(M, f, 1, .5, np.r_[TF[:8], 2.0], ys, offbF, TOP, lambda T_, y, at=at: at(w(T_, y)), g, .024, 0, tuck=(1, 0), uf=UDF, med=MED(f), mod=nm)
    X = [ys.index(q) for q in (1.02, .97, .93, .89, .86, .58)]; Q = np.array([(NW(ys[i]), ys[i]) for i in X])          # edge of the neck opening, turned in
    for s_ in (1, -1): x = s_ * Q[:, 0]; z = -.5 - np.array([float(offbF([2 - s_ * a], y)[0]) for a, y in Q]) - .002; o = np.stack([x, np.minimum(Q[:, 1], 1.0), z], 1); i = np.stack([x, np.minimum(Q[:, 1], 1.0), 0 * x - .504], 1); u = 64 * (1.94 - x); face(M, np.stack([o, i], 1), *f.uv(np.stack([u, u + s_ * 2], 1), np.stack([V(Q[:, 1])] * 2, 1)), (-s_, .6, 0))
    sheet(M, b, 1, .5, np.r_[3.90, 3.97, TB[4:13], 6.03, 6.10], [1.02, .93, .72, .48, .22, 0, -.20, -.44, -.53, YJ], offbB, TOP, None, g, .024, 0, tuck=(1, 0), uf=UDB, med=MED(b), mod=nm)
    D = [.030, .030, .040, .052]; lip(M, f, TF[1:-1], UDF, offbF, D); lip(M, b, TB[3:14], UDB, offbB, D)
    a = len(M.v); shoulders(M, P['should'], .335, lambda x: float(offbF([2 - x], 1.0)[0]), lambda x: float(offbB([5 + x], 1.0)[0]), 0., .990); flip_(M, a)
    c = P['neckb']; n = 15; w_ = np.radians(np.linspace(-146, 146, n)); q = (1 - np.cos(w_)) / 2; cu = np.linspace(2, 198, n)          # low band round the neck
    R_ = lambda r, y0, y1: np.stack([np.sin(w_) * r, lerp(y0, y1, q ** 1.6), np.cos(w_) * r], 1); O = [R_(.606, 1.085, 1.045), R_(.604, 1.045, 1.00), R_(.592, .99, .955)]; I = [R_(.584, 1.083, 1.043), R_(.576, .99, .95)]; Xu = c.uv(cu, 0)[0]; M.grid(O, Xu, c.uv(0, np.array([.5, 6, 13]))[1]); M.grid([O[0], I[0]], Xu, c.uv(0, np.array([.5, 2.4]))[1], flip=True); M.grid(I, Xu, c.uv(0, np.array([2, 12]))[1], flip=True)
    return M.finish(56)
def panelsheet(M, p, T, ys, off, uf, th, lp, ends=(1, 1)): return sheet(M, p, 1, .5, T, ys, off, TOP, None, 0, th, len(ys), ends=ends, uf=uf, med=MED(p), lp=lp)
def dressfront(): M = Mesh('TownDressFront', 'Torso'); panelsheet(M, P['df'], TF, YS, offDF, UDF, .024, P['lin']); return M.finish(56)
def dressback(): M = Mesh('TownDressBack', 'Torso'); panelsheet(M, P['db'], TB, YS, offDB, UDB, .024, P['lin']); return M.finish(56)
def veil(rh=.560):
    """still layer round the hips (as DressVeil of Leaf 44, thinner at the side): straight to the hip joint, then a round shell about the axis of the legs, closed underneath"""
    M = Mesh('TownDressVeil', 'Torso'); p = P['lin']; T = np.array([.02, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]); an = lambda y: max(0., (-1.0 - y) / rh)
    def mod(Q, y, t):
        a = an(y)
        if a: Q = Q.copy(); Q[:, 1] = -1.0 - rh * np.sin(a); Q[:, 2] *= np.cos(a)
        return Q
    ys = [-.60, -1.0] + [-1.0 - rh * a for a in np.radians([12, 30, 50])]; sheet(M, p, 1, .5, T, ys, lambda t, y: np.where(side6(np.asarray(t, float) % 6), .016, rh - .5 if y <= -1 else .044), -.60, gain=0, uf=lambda t: np.asarray(t, float) * 5, v0=3, kv=.5, mod=mod, yf=lambda t, y: np.full(len(t), -1.0 - rh * np.sin(an(y)) if y < -1 else y, float))
    x, z = outline(T % 6, 1, .5, np.full(len(T), .012)); e = np.stack([x, 0 * x - 1.03, z], 1); face(M, [e, e * [.02, 1, .02]], p.uv(15 + 12 * np.sin(np.linspace(0, 6, len(T))), 0)[0], p.uv(0, np.array([4, 26]))[1], (0, -1, 0)); return M.finish(54)
TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def dresssleeve(M):
    p = P['slv']; ys = [1.0, .92, .74, .50, .26, .02, -.22, -.42, -.555, -.60]; G = sheet(M, Half(p), .5, .5, TS, ys, limb_off([(1.0, .030), (.85, .052), (.40, .076), (0, .125), (-.30, .190), (-.60, .275)], .22), 1.0, gain=lambda y: .7 * float(S01((1.0 - y) / .14)), line=6, th=.028, lp=P['lin']); r = G[0]; h = .036; flat(M, [r, r * [.95, 1, .95] + [0, h * .62, 0], r * [.80, 1, .80] + [0, h * .95, 0], r * [.45, 1, .45] + [0, h * 1.1, 0], r * [.001, 1, .001] + [0, h * 1.12, 0]], Half(p), (0, 1, 0))          # as capend, closed in the middle
# ---------------------------------------------------------------- vest
SVF = lambda y: at_([(1.02, .024), (.42, .030), (.20, .060), (0, .100), (-.46, .100), (YJ, SA(YJ) + G3)], y); SVB = lambda y: at_([(1.02, .022), (.42, .024), (.20, .036), (-.06, .060), (-.46, .060), (YJ, SA(YJ) + G2)], y)
def offvF(t, y):
    t = np.asarray(t, float); return np.where(side6(t % 6), SVF(y), lerp(lerp(.066, .128, bul_(t - 1)), at_([(.3, .128), (0, .130), (-.46, .132), (YJ, FV(YJ))], y), low(y)))
def offvB(t, y):
    t = np.asarray(t, float); m = at_([(1.02, .104), (.72, .106), (.42, .100), (.05, .084), (-.10, .078), (-.46, .078), (YJ, BV(YJ))], y); return np.where(side6(t % 6), SVB(y), lerp(lerp(.062, m, bul_(t % 6 - 4)), m, low(y)))
QV = np.array([.36, .64, .97, 1.03, 1.27, 1.35, 1.52]); SFy = lambda y: at_([(.02, .36), (-.06, .40), (-.44, .40), (-.50, .36), (YJ, .36)], y); SBy = lambda y: at_([(1.02, .46), (.02, .46), (-.06, .27), (-.44, .27), (-.50, .52), (YJ, .64)], y)          # side edges: the slit where the sash goes through
def wV(T, y): e = 2 - XO(y); s = SFy(y); return np.interp(T, QV, [s, lerp(s, .97, .28 / .61), .97, 1.03, 1.03 + (e - 1.20) * .75, e - .17, e])
TVB = np.array([3.36, 3.64, 3.97] + [t + 3 for t in FRT] + [6.03, 6.36, 6.64])
def wB(T, y): s = SBy(y); return np.interp(T, [3.36, 3.64, 3.97, 6.03, 6.36, 6.64], [4 - s, 4 - s * .5625, 3.97, 6.03, 6 + s * .5625, 6 + s])
GV = lambda y: .6 * float(S01(abs(np.mean(y) - YJ) / .3)) * (.35 if -.5 < np.mean(y) < -.05 else 1)
def townvest():
    M = Mesh('TownVest', 'Torso'); f, b, L = P['vf'], P['vb'], P['linv']; ys = [1.045, .93, .78, .60, .40, .20, 0, -.08, -.28, -.44, -.50, YJ]
    sheet(M, f, 1, .5, QV, ys, offvF, TOP, wV, GV, .024, len(ys), ends=(1, 1), uf=UVF, med=MED(f), lp=L); D = [.026, .026, .032, .040]; lip(M, f, np.r_[QV[1:-1], 1.50], UVF, offvF, D)
    shoulders(M, P['shouldv'], .340, lambda x: float(offvF([2 - x], 1.0)[0]), lambda x: float(offvB([5 + x], 1.0)[0]), .030); flip_(M, 0)
    sheet(M, b, 1, .5, TVB, [1.040, .80, .58, .38, .18, .02, -.06, -.28, -.44, -.50, YJ], offvB, TOP, wB, GV, .024, 4, ends=(1, 1), uf=UVB, med=MED(b), lp=L); lip(M, b, TVB[1:-1], UVB, offvB, D)
    collar(M); return M.finish(56)
def collar(M, back=1.150, front=1.070, n=17, base=.965, th=.030):
    """low band round the neck; in front its foot lies on the vest, where the painted band goes on"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .12, .55, 1.]); cu = np.linspace(2, 198, n)
    def pt(k, d, dy=0):
        a = np.radians(np.linspace(-1, 1, n) * lerp(147., 146., k)); g = (1 - np.cos(a)) / 2; top = back - (back - front) * g ** 1.6; j = k ** .8; rx = lerp(lerp(.678, .648, g), .690, j); rz = lerp(lerp(.668, .700, g), lerp(.600, .757, g), j); return np.stack([np.sin(a) * (rx - d), lerp(top + dy, base, k), np.cos(a) * (rz - d)], 1)
    O = [pt(k, 0) for k in q]; I = [pt(k, th) for k in q[[0, 2, 3]]]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], pt(0, th * .5, .010), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, np.array([1, 10, 19]))[1], flip=True); I = [pt(k, th) for k in q]
    for a, d in ((0, -1), (-1, 1)): w = np.radians(146.5) * d; face(M, np.stack([[o[a] for o in O], [i[a] for i in I]], 1), c.uv(np.array([2., 5.]) if a == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
def vestfront():
    """both halves in one part: they hang from the same bones as the front of the dress"""
    M = Mesh('TownVestFront', 'Torso'); panelsheet(M, P['vf'], QV, YS[:NV], offVF, UVF, .024, P['linv']); flip_(M, 0); return M.finish(56)
def vestback(): M = Mesh('TownVestBack', 'Torso'); panelsheet(M, P['vb'], TVB, YS[:NV], offVB, UVB, .024, P['linv']); return M.finish(56)
# ---------------------------------------------------------------- sash
WY, WH = -.10, .37
WO = lambda t: np.interp(np.asarray(t, float) % 6, [0, .24, .37, .97, 1.03, 2.0, 2.97, 3.03, 3.63, 3.76, 4.0, 5.0, 6.0], [.100, .100, .058, .058, .072, .088, .072, .058, .058, .100, .114, .130, .114])
def townsash():
    M = Mesh('TownSash', 'Torso'); p = P['wrp']; k = p.h / (WH * 64); f = lambda y: (np.asarray(y, float) + WY * 64) * k; r, u = p.rel, p.uv; p.rel = lambda x, y: r(x, f(y)); p.uv = lambda x, y: u(x, f(y))          # painting starts at the top of the sash
    T = [.02, .24, .37, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.63, 3.76, 3.97, 4.03, 4.36, 4.68, 5.0, 5.32, 5.64, 5.97, 6.02]; Q = [0, .04, .22, .40, .58, .78, .96, 1.]
    sheet(M, p, 1, .5, T, Q, lambda t, y: WO(t) - .012 * (y in (0, 1.)), 0, gain=.8, tuck=(1, 1), yf=lambda t, q: WY - q * WH + 0 * np.asarray(t, float), uf=lambda t: 64 * np.asarray(t, float), med=MED(p)); return M.finish(56)
B50 = dict(TownDress=(towndress, S), TownDressFront=(dressfront, S), TownDressBack=(dressback, S), TownDressVeil=(veil, S), **two(S, 'TownDressSleeve', 'Arm', dresssleeve), TownVest=(townvest, S), TownVestFront=(vestfront, S), TownVestBack=(vestback, S), TownSash=(townsash, S))
def shirt50(t, l):
    """the dress, drawn, under the shapes; neck opening as in the shape"""
    y_ = (1.1, .97, .93, .89, .86, .58); nk = [(128 + 64 * (NW(y) + .01), (1 - y) * 64) for y in y_] + [(128 - 64 * (NW(y) + .01), (1 - y) * 64) for y in y_[::-1]]
    m = t.rect(-9, -9, 400, 140) * (1 - t.poly(nk, .3)); t.layer(m, '#e2e2e2', 0); t.ripple(.3, 9, 6, m); h = (1 + .56) * 64; m = l.rect(-9, -9, 270, h); l.layer(m, '#d6d6d6', 0); l.ripple(.3, 9, 6, m)
def pants50(t, l):
    """linen under the dress, to just below the knee"""
    m = t.rect(-9, 90, 400, 140); t.layer(m, '#dad6ce', 0); h = (1 + .34) * 64; m = l.rect(-9, -9, 270, h); l.layer(m, '#dad6ce', 0); l.ripple(.5, 9, 6, m); m = l.rect(-9, h - 5, 270, h); l.hem(m, .8, .5)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('sand50', shirt50, pants50)
    ms = run('sand50', {S: (2048, 2048)}, [paint_v50], B50, []); print('joined', weld(ms['TownDress'], ms['TownDressFront']), weld(ms['TownDress'], ms['TownDressBack']), weld(ms['TownVest'], ms['TownVestFront']), weld(ms['TownVest'], ms['TownVestBack']))
    import skirt_50; skirt_50.write(ms)
