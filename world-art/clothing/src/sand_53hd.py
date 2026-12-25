"""Sand 53 in HD (53-hd.png): townsperson, everything for everyone. Sheet v53.
Parts, shirt: SplitShirt (round neck with a small split, ends on the hip), SplitShirtSleeveR/L (loose, rolled up to the elbow). Apron, a separate item: WorkBib (bib, crossed straps, band round the waist), WorkBibSkirt (one panel from side to side, moved by bones), WorkBibBow.
Drawn: sand53_shirt. Shared: BaggyLegR/L (43, l43), SandGatherHip, SandCrossSandalR/L, SandFootR/L (sandshared).
Shirt after the tunic of Sand 48. The skirt is built with the tools of moving_4344.py. LeatherApron is an old part: not that name."""
from hd import *
S, KA = 'v53', 5.2; TOP = 1.02; V = lambda y: (TOP - y) * 64
OCHRE, LEATHER = '#8f7a55', '#463c38'
at_ = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
# shirt
HT_ = -.84; KT = 4.6; APEX, WIDE = .67, .105; UT = lambda t: 64 * (np.asarray(t, float) - .5); YS = .12          # hem; split at the neck; end of the sleeve (inside the roll)
# apron: one painting for bib and skirt
AT, HEM = .56, -2.06; T0 = .08; WA = 64 * (4 - 2 * T0); UA = lambda t: 64 * (np.asarray(t, float) - T0); VA = lambda y: (AT - np.asarray(y, float)) * 64; HA = float(VA(HEM)); YW = (-.42, -.60)          # YW: the band
EQ = [(AT, 1.27), (.30, 1.25), (.05, 1.20), (-.12, 1.10), (-.24, .93), (-.33, .62), (-.40, .26), (-.45, T0), (-.60, T0)]; E_ = lambda y: at_(EQ, y)          # side edge of the bib along the outline: 1 = corner
# ---------------------------------------------------------------- paint
def calm(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def softfold(c, x, v0, v1, d, a, w=3.0):
    q = S01((c.y - v0) / (v1 - v0)); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def dash(c, d, q, m):
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def turned(c, e, w, q, m=1., st=1.6):
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.0, keep=.6, shadow=.55, sr=1.7); c.D *= 1 - .38 * np.exp(-((e - w - .1) / .45) ** 2) * m; dash(c, e - w + st, q, m)
FIN = dict(celshade=.24, dirt=.015, wear=.35)
def paint_shirt():
    """across: u = 64 * (t - .5); 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(HT_); J, c = split('shr', S, [(18, 8), (936, 8)], 384, H, KT, 5301); c.ripple(.10, 9, 6)
    for q in ((37, V(.44), 58, V(.28), 1.3), (155, V(.44), 134, V(.28), 1.3), (229, V(.46), 256, V(.30), 1.4), (347, V(.46), 320, V(.30), 1.4), (230, V(-.02), 258, V(-.16), 1.3), (346, V(-.06), 316, V(-.20), 1.3), (252, V(-.22), 276, V(-.34), 1.0)): crease(c, *q, 2.8, .11)
    for x, y0, d, a in ((52, -.40, -2, 1.1), (142, -.42, 2, 1.1), (244, -.44, -2, 1.3), (266, -.52, -1, 1.0), (312, -.50, 1, 1.1), (334, -.44, 2, 1.3)): softfold(c, x, V(y0), V(HT_ - .06), d, a, 2.8)
    for x in np.linspace(230, 346, 9): c.fold((x, V(-.40)), (x + (x - 288) * .03, V(-.27)), w=2.0, amp=.7, taper=(.42, .05), bend=.03)          # held in by the band
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.6 * d, 0), (x + 2.6 * d, V(.36))], .4, .30)
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    seamline(c, [(288, V(1.0)), (288, V(-.62))], (1.7,), .5, .7, .36); m = c.poly([(287.6, V(-.62)), (288.4, V(-.62)), (290.2, H + 2), (285.8, H + 2)], .3); c.shade(m, .34); [stitches(c, [(288 + d * 2.2, V(-.60)), (288 + d * 3.8, H - 1)], (0,)) for d in (1, -1)]          # short split in the middle of the back, as drawn
    ed = lambda s_: [(96 + s_ * 64 * WIDE * float(S01((y - APEX) / (.98 - APEX))) ** .95, V(y)) for y in (1.06, .98, .9, .8, .72, APEX)]; a, b = ed(1), ed(-1)          # bound split
    d = np.minimum(np.abs(c.dist(a)[0]), np.abs(c.dist(b)[0])); f = (np.abs(c.x - 96) < 24) * (c.y < V(APEX) + 6.4) * 1.; m = sstep(4.2, 3.8, d) * f; c.layer(m, CLO, 1.0, keep=.5, shadow=.55, sr=1.7); c.D *= 1 - .38 * np.exp(-((d - 4.2) / .45) ** 2) * f; dash(c, d - 2.8, c.y, f); ink(c, [(96, V(APEX) - 1), (96, V(APEX) + 4.6)], .5, .55)
    turned(c, H - c.y, 6.0, c.x); calm(c, .30); fine(J, 1.03, .96, **FIN)
    h = (1 - YS) * 64; A, c = pnt('slv', S, 1345, 600, 128, h, 5.0, 5302, smooth=2.3); c.ripple(.18, 9, 6)          # half way round: 0 = inside, 32-96 front (and back), 128 = outside
    for q in ((92, 8, 74, 24, 1.4), (36, 10, 50, 26, 1.3), (122, 24, 104, 36, 1.2), (84, 30, 68, 42, 1.2), (28, 28, 44, 40, 1.1)): crease(c, *q, 2.7, .09)
    for x, a, l in ((10, 1.1, 14), (24, .9, 11), (40, 1.3, 18), (56, 1.0, 12), (70, 1.3, 17), (86, 1.0, 13), (101, 1.3, 19), (116, 1.0, 12)): c.fold((x, h - 3), (x + (x % 7) - 3, h - 4 - l), w=2.3, amp=a, taper=(.45, .05), bend=.05)          # bunches over the roll
    c.D *= 1 - .30 * np.exp(-((h - 5 - c.y) / 3.0) ** 2); seamline(c, [(-2, 3.4), (130, 3.4)], (1.6,), .5, .7, .40); calm(c, .30); fine(A, 1.05, .97, **FIN)
    A, c = pnt('cuf', S, 1345, 925, 128, 20, 5.0, 5303, smooth=1.8); c.ripple(.35, 3, 8); c.H += 1.3 * np.sin(np.pi * S01(c.y / 20)) ** .6; y = 8.2 + 1.0 * np.sin(c.x / 21 + 1); c.D *= 1 - .50 * np.exp(-((c.y - y) / .5) ** 2) - .14 * np.exp(-((c.y - y - 1.4) / 1.3) ** 2) * (c.y > y); c.H += .8 * sstep(.4, -.4, c.y - y)          # two turns of the roll
    for q in ((18, 5, 34, 3, .7), (70, 4, 88, 6, .7), (44, 14, 62, 16, .9), (100, 15, 118, 12, .9)): crease(c, *q, 1.9, .06)
    stitches(c, [(-1, 17.0), (129, 17.0)], (0,)); calm(c, .30); fine(A, 1.07, .94, **FIN)
    L, c = pnt('collar', S, 1345, 1060, 200, 27, 3.1, 5304, smooth=1.6); c.ripple(.2, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; stitches(c, [(0, 7), (200, 7)], (0,)); ink(c, [(0, 25), (200, 25)], .6, .5); calm(c, .30); fine(L, 1.04, .96, **FIN)
    I, c = pnt('collarin', S, 1345, 1180, 200, 20, 3.1, 5305, smooth=2, col='#a8a4a2'); c.ripple(.4, 3, 7); fine(I, .95, .62, twill=0, celshade=.15)
    T, c = pnt('should', S, 1345, 1280, 42, 60, 3.6, 5306, smooth=2); c.ripple(.2, 7, 6); seamline(c, [(38.6, 0), (38.6, 60)], (-1.6,), .5, .7, .36); calm(c, .30); fine(T, 1.03, 1.03, **FIN); lining(S, 1540, 1280, 5307, '#8a8582')
def leather(p, a, b):
    """finish of the leather: as fine(), but without weave and twill; a fine grain, dull"""
    c = p.c; cel(c, .22); c.H += .02 * c.noise(.6, .6); c.C = np.clip(c.C * (1 + (.03 * c.noise(2.2, 2.6))[..., None]), 0, 1); p.done(weave=.003, dirt=.03, wear=.75, sun=.16, relief=1.5, shade=lerp(a, b, c.y / c.h), rough=.74, pad=14)
def worn(c, e, seed):
    """edges a little rubbed: lighter, uneven, no spots"""
    n = c.noise(1.4, 7.); c.D *= 1 + .13 * np.exp(-(e / 1.1) ** 2) * np.clip(.7 + .5 * n, 0, 1.3)
def paint_apron():
    A, c = pnt('apr', S, 18, 600, WA, HA, KA, 5311, smooth=2.5); c.ripple(.10, 11, 6); m_ = WA / 2; va = lambda y: float(VA(y)); ys = np.array([q for q, _ in EQ[:-1]]); yy = np.linspace(AT, -.45, 40); tt = np.interp(-yy, -ys, [q for _, q in EQ[:-1]])
    for x, l, a in ((-88, 20, 1.2), (-70, 30, 1.3), (-50, 22, 1.1), (-30, 34, 1.4), (-10, 20, 1.0), (12, 26, 1.2), (33, 32, 1.4), (52, 20, 1.0), (72, 30, 1.3), (90, 20, 1.2)): c.fold((m_ + x, va(-.55)), (m_ + x * 1.05, va(-.60) + l), w=2.6, amp=a, taper=(.42, .05), bend=.03)          # gathered under the band
    for x, l, a in ((-46, 14, .9), (-24, 20, 1.0), (-4, 13, .8), (20, 20, 1.0), (43, 14, .9)): c.fold((m_ + x, va(-.46)), (m_ + x * .95, va(-.42) - l), w=2.5, amp=a, taper=(.42, .05), bend=.03)
    for x, y0, y1, d, a in ((-96, -.8, -2.0, -2, 1.2), (-52, -.75, -2.05, -4, 1.7), (-18, -1.0, -2.0, -2, 1.2), (24, -.75, -1.95, 3, 1.5), (60, -.8, -2.05, 4, 1.6), (100, -.8, -2.0, 2, 1.2)): softfold(c, m_ + x, va(y0), va(y1), d, a, 3.6)
    for q in ((-34, .34, -14, .22, .9), (38, .10, 14, -.04, 1.0)): crease(c, m_ + q[0], va(q[1]), m_ + q[2], va(q[3]), q[4], 3.0, .10)
    for x, y0, d in ((-40, -1.2, 1), (46, -1.05, -1)): m = c.poly([(m_ + x, va(y0)), (m_ + x + 9 * d, HA + 4), (m_ + x - 3 * d, HA + 4)], .6); c.shade(m, .88)
    R_ = [(float(a), float(b)) for a, b in zip(UA(tt), VA(yy))]; L_ = [(WA - x, y) for x, y in R_]; edge = [(0, HA), (0, va(-.45))] + R_[::-1] + L_ + [(WA, va(-.45)), (WA, HA), (0, HA)]
    e, t, l = c.dist(edge); e = np.abs(e); turned(c, e, 3.4, t * l, 1., 1.3)          # narrow turned edge all round, one row of stitches
    for s_ in (1, -1): x = m_ + s_ * 41; m = c.rect(x - 6.4, 1.6, x + 6.4, 9.4, .5); c.D *= 1 - .20 * c.blur(m, 1.2)          # under the ends of the straps
    c.D *= 1 - .20 * np.exp(-((c.y - va(-.62)) / 5) ** 2); calm(c, .45); worn(c, e, 1); leather(A, 1.05, .95)
    B, c = pnt('bnd', S, 18, 1520, 384, 12.4, 4.6, 5312, True, 1.4); c.ripple(.25, 2, 11); c.H += .8 * np.sin(np.pi * S01(c.y / 12.4)) ** .5
    for x, y, d in ((74, 5, 22), (120, 8, 24), (250, 5, 24), (322, 8, -24), (20, 6, 20)): c.fold((x, y), (x + d, y + 1), w=1.6, amp=.5, taper=(.2, .1))
    [stitches(c, [(-2, y), (386, y)], (0,)) for y in (2.0, 10.4)]; calm(c, .45); worn(c, np.minimum(c.y, 12.4 - c.y), 2); leather(B, 1.08, .96)
    B, c = pnt('str', S, 18, 1612, 236, 10, 5.0, 5313, smooth=1.2); c.ripple(.2, 2, 11); c.H += .6 * np.sin(np.pi * S01(c.y / 10)) ** .5; [stitches(c, [(8.4, y), (236, y)], (0,)) for y in (1.9, 8.1)]          # begins on the bib: sewn on, one small dull stud
    stitches(c, [(8.4, 1.9), (1.7, 1.9), (1.7, 8.1), (8.4, 8.1), (8.4, 1.9)], (0,)); d = np.hypot(c.x - 5, c.y - 5); m = sstep(1.55, 1.25, d); c.layer(m, '#7d7a74', 1.0, tint=0, shadow=.6, sr=.9, metal=1); calm(c, .45); worn(c, np.minimum(c.y, 10 - c.y), 3); leather(B, 1.05, 1.05)
    Q, c = pnt('knot', S, 1680, 1280, 32, 32, 5.0, 5314, smooth=1.5); c.ripple(.4, 3, 8); c.H += 1.5 * np.sin(np.pi * S01(c.x / 32)) + 1.0 * np.sin(np.pi * S01(c.y / 32)); [c.fold((q, 16), (16 + (q - 16) * .1, 16 + s_ * 9), w=2.3, amp=1.1, taper=(.3, .1)) for q in (2, 30) for s_ in (1, -1)]; e = np.minimum(c.y, 32 - c.y); dash(c, e - 3.2, c.x, 1.); calm(c, .45); leather(Q, 1.08, .96)
    G, c = pnt('hang', S, 1880, 1280, 22, 60, 5.0, 5315, smooth=1.5); c.ripple(.3, 14, 5); [c.fold((x, -4), (x + d, y), w=2.3, amp=1.1, taper=(.45, .02), bend=.03) for x, d, y in ((8, -1, 34), (14, 1, 44))]; e = np.minimum(np.minimum(c.x, 22 - c.x), 60 - c.y); [stitches(c, [(x, 0), (x, 57)], (0,)) for x in (2.6, 19.4)]; stitches(c, [(2.6, 57.2), (19.4, 57.2)], (0,)); calm(c, .45); worn(c, e, 5); leather(G, 1.05, .97)
def paint_v53(): paint_shirt(); paint_apron()
# ---------------------------------------------------------------- shirt
bul_ = lambda q: np.sin(np.pi * np.clip(q, 0, 2) / 2).clip(0) ** .5; LP = lambda: P['lin']
TP = [(1.02, .070, .070), (.72, .094, .084), (.40, .100, .084), (.05, .086, .078), (-.25, .074, .072), (-.50, .070, .076), (-.60, .076, .086), (HT_, .098, .130)]
tfull = surf(TP, .040); TSD = lambda y: at_([(1.0, .010), (.42, .012), (.10, .036), (-.34, .060), (-.60, .066), (HT_, .092)], y); lw = lambda y: float(S01((-.45 - np.mean(y)) / .25)); TB_, TF_ = lambda y: at_([(a, d) for a, _, d in TP], y), lambda y: at_([(a, d) for a, d, _ in TP], y)
def toff(t, y):
    q = np.asarray(t, float) % 6; return np.where(side6(q), TSD(y), lerp(tfull(t, y), np.where(q < 3.5, TF_(y), TB_(y)), lw(y)))          # below the band the hem stands off evenly, clear of a leg that swings back
def flip_(M, a):
    for i in range(a, len(M.v)): v, u, f = M.v[i] * [-1, 1, 1], M.uv[i], M.f[i]; k = f.min(); M.add(v, u, (f - k)[:, ::-1])
def shoulders(M, s_, x0, f_, b_, kx=1.):
    X = np.array([x0, x0 + .016, .46, .60, .75, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .006, .009, .010, .008, .002, -.008, -.036]); W = np.array([0, .10, .28, .5, .72, .90, 1.]); G = []
    for x, h in zip(X, H_): a = .5 + f_(min(x, .97)); z = .5 + b_(min(x, .97)); G.append([(x * kx, y + (h if 0 < i < 6 else min(h, 0) * .4), q) for i, (y, q) in enumerate(((.975, -a + .050), (1.016, -a + .020), (1.030, -a + .075), (1.038, 0), (1.030, z - .075), (1.016, z - .020), (.975, z - .050)))])
    u, v = s_.uv(np.repeat(((X - x0) / (1.014 - x0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), u, v, (0, 1, 0))
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def splitshirt():
    M = Mesh('SplitShirt', 'Torso'); p = P['shr']; ys = [1.02, .93, .82, APEX, .44, .18, -.08, -.32, -.48, -.60, -.72, HT_ + .02, HT_]; vn = vneck(APEX, WIDE, .98)
    for at, w, e in ((lambda T: T, vn, 1), (lambda T: 4 - T, vn, 1), (lambda T: 3 + T, None, 0), (lambda T: 7 - T, None, 0)): sheet(M, p, 1, .5, TF, ys, toff, TOP, lambda T_, y, at=at, w=w: at(w(T_, y) if w else T_), lambda y: .8 * float(S01((1.0 - y) / .2)), .030, 4, tuck=(1, 0), ends=(0, e), uf=UT, med=MED(p), lp=LP(), mod=neckmod(1.0, 1.0, .34))
    shoulders(M, P['should'], .215, lambda x: float(tfull(np.array([2 - x]), 1.0)[0]), lambda x: float(tfull(np.array([5 + x]), 1.0)[0]), .990); flip_(M, len(M.v) - 1)
    c, ci = P['collar'], P['collarin']; n = 19; q = np.array([0, .12, .5, 1.]); cu = np.linspace(2, 198, n)          # narrow band round the neck
    def ring(k, d, dy=0): w = np.radians(np.linspace(-1, 1, n) * lerp(168.5, 170.5, k)); g = (1 - np.cos(w)) / 2; return np.stack([np.sin(w) * (lerp(.640, .604, k) - d), lerp(1.090 - .055 * g ** 1.6 + dy, .990 - .035 * g, k), np.cos(w) * (lerp(.640, .600, k) - d)], 1)
    O = [ring(k, 0) for k in q]; I = [ring(k, .030) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], ring(0, .015, .010), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
    for j, d in ((0, -1), (-1, 1)): w = np.radians(169) * d; face(M, np.stack([[o[j] for o in O], [i[j] for i in I]], 1), c.uv(np.array([2., 5.]) if j == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
    return M.finish(56)
TS = [.02, .26, .5, .74, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
CUF = [(.215, .080), (.205, .118), (.165, .146), (.085, .156), (.000, .150), (-.055, .124), (-.066, .086)]
def rolledsleeve(M):
    """loose sleeve that bunches over a thick roll at the elbow"""
    G = sheet(M, Half(P['slv']), .5, .5, TS, [1.0, .92, .78, .60, .42, .30, .21, YS], limb_off([(1.0, .028), (.85, .052), (.55, .078), (.36, .112), (.27, .112), (.20, .084), (YS, .070)], .45), 1.0, gain=lambda y: .9 * float(S01((1.0 - y) / .14)), line=0); capend(M, Half(P['slv']), G[0], h=.040)
    sheet(M, Half(P['cuf']), .5, .5, TS, [y for y, _ in CUF], limb_off(CUF, .45), CUF[0][0], gain=.6, tuck=(1, 0), kv=18.6 / ((CUF[0][0] - CUF[-1][0]) * 64))
    x, z = outline(np.array(TS), .5, .5, limb_off(CUF, .45)(np.array(TS), CUF[-1][0])); e = np.stack([x, 0 * x + CUF[-1][0], z], 1); r = e + (outline_in(e, .5, .5) - e) * .94; r[:, 1] += .014; X, Y = LP().uv(15 + 12 * np.sin(np.linspace(0, 6, len(TS))), 0)[0], LP().uv(0, np.array([8., 20.]))[1]; face(M, [e, r], X, Y, (0, -1, 0))          # under side of the roll: plain and darker
# ---------------------------------------------------------------- apron
def boff(t, y):
    """bib: a flat curve in front of the chest, close round the side at the waist"""
    q = np.asarray(t, float); f = lerp(.122, .160, bul_(q - 1)); k = float(S01((-.10 - np.mean(y)) / .32)); return np.where((q < 1) | (q > 3), .112, lerp(f, .150, k))
TBQ = np.array([0, 1, 2, 3, 4, 5, 6, 7.])
def bcol(T, y): e = E_(y); a, b = max(.97, e + .03), max(1.03, e + .075); m = np.interp(T, TBQ[2:], np.linspace(0, 1, 6) ** .92); return np.where(T == 0, e, np.where(T == 1, a, b + m * (1.9999 - b)))
def workbib():
    M = Mesh('WorkBib', 'Torso'); p = P['apr']; ys = [AT, AT - .02, .34, .12, -.04, -.15, -.24, -.31, -.37, -.43, -.52]; th = .024
    for at in (lambda T: T, lambda T: 4 - T):
        G = sheet(M, p, 1, .5, TBQ, ys, boff, AT, lambda T, y, at=at: at(bcol(T, y)), lambda y: .5 * float(S01((AT - y) / .1)), th, len(ys), ends=(1, 0), uf=UA, med=MED(p), lp=LP()); e = G[0]; X, Y = p.uv(np.linspace(20, 70, len(e)), 0)[0], p.uv(0, np.array([2., .5]))[1]; face(M, [e + [0, 0, th], e], X, Y, (0, 1, 0))
    TW = [.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]; b0 = lambda t: np.where(side6(np.asarray(t, float) % 6), .152, np.where(np.asarray(t, float) % 6 < 3.5, .178, .134)); BP = [(YW[0], -.030), (YW[0] - .010, 0), ((YW[0] + YW[1]) / 2, .008), (YW[1] + .010, 0), (YW[1], -.030)]
    sheet(M, P['bnd'], 1, .5, TW, [y for y, _ in BP], lambda t, y: b0(t) + at_(BP, y), YW[0], gain=.4, kv=12.4 / ((YW[0] - YW[1]) * 64), tuck=(1, 1))
    for s, up in ((1, 0.), (-1, .030)):          # straps: from the bib over the shoulder, crossed on the back, under the band. The second lies over the first
        x = .64; z = lambda y: -(.5 + float(boff([2 - x], y)[0]) + .012); bk = lambda y, x_: .5 + float(toff([5 + x_], y)[0]) + .016
        pts = [(x, .43, z(.43)), (x, .50, z(.50)), (x, .58, z(.55) + .004), (.65, .74, -.645), (.665, .93, -.634), (.675, 1.045, -.628), (.68, 1.104, -.55), (.68, 1.094, -.40), (.68, 1.086, -.05), (.68, 1.092, .38), (.675, 1.104, .54), (.665, 1.055, .632), (.65, .98, .634)]
        nr = [(0, 0, -1)] * 4 + [(0, .1, -1), (0, .3, -1), (0, .8, -.6), (0, 1, 0), (0, 1, 0), (0, 1, 0), (0, .8, .6), (0, .3, 1), (0, 0, 1)]
        for k in np.linspace(.12, 1, 8): xx, yy = lerp(.645, -.56, k), lerp(1.04, -.47, k); pts.append((xx, yy, bk(yy, xx) + up * float(S01((.42 - abs(xx)) / .20)))); nr.append((0, 0, 1))
        strip3(M, 'str', [(a * s, b, c) for a, b, c in pts], nr, [.175], .024, sub=1)
    return M.finish(56)
AF = lambda y: float(np.interp(-np.mean(y), [.50, .56, .62, .66, .76, 1.0, 1.1, 1.2, 1.4, 1.92, 2.06], [.105, .118, .143, .150, .164, .186, .195, .212, .256, .308, .318]))          # as LinenApron of 44, a hair further out: it clears that dress too
AR = lambda y: float(np.interp(-np.mean(y), [.50, .56, .62, .66, .76, 1.0, 1.2, 1.4, 1.92, 2.06], [.100, .112, .132, .146, .162, .186, .200, .236, .296, .306]))
TK = [T0, .32, .62, .97, 1.03, 1.27, 1.52, 1.76, 2.0]; TK = TK + [4 - t for t in TK[-2::-1]]; YK = [-.50, -.58, -.66, -.76, -.90, -1.11, -1.345, -1.58, -1.80, -1.96, HEM + .015, HEM]
def workskirt():
    from moving_4344 import cloth
    M = Mesh('WorkBibSkirt', 'Torso'); p = P['apr']; md = MED(p); fr = lambda t: np.minimum(np.asarray(t, float), 4 - np.asarray(t, float))
    off = lambda t, y: np.where(fr(t) < 1, AR(y), AF(y)) + .45 * float(S01((-.60 - y) / .2)) * (p.rel(UA(t), np.full(len(t), VA(y))) - md)
    cloth(M, p, [TK], YK, off, lambda y: float(VA(y)), 2, .028, LP(), uf=UA); return M.finish(56)
def workbow():
    """flat bow on the band, two short ends: above the reach of a leg that swings back"""
    M = Mesh('WorkBibBow', 'Torso'); k = P['knot']; z = .5 + .150; y0 = -.505
    for s in (1, -1): pillow(M, k, A3(s * .200, y0 + .012, z), (.370, .225, .056), rot_y(180) @ rot_z(-10 * s), (5, 5), .5, edge=.55)
    pillow(M, k, A3(0, y0, z + .012), (.105, .135, .074), rot_y(180), (4, 4), .4); h = P['hang']; q = np.linspace(0, 1, 5); u = np.array([0, 5, 11, 17, 22.])
    for x0, L, w, lean, dz in ((-.05, .315, .110, -.070, .0), (.05, .265, .105, .075, .008)):
        y = y0 - .03 - L * q; w_ = w * (1 + .15 * q); G = np.stack([np.stack([x0 + (i - 2) / 4 * w_ + lean * q, y, z + .012 + dz + .018 * q + h.rel(np.full(5, u[i]), q * 60) * .5], 1) for i in range(5)], 1); X, Y = h.uv(u, 0)[0], h.uv(0, q * 60)[1]; K = G - [0, 0, .018]; M.grid(G, X, Y, flip=True); M.grid(K, X, Y, flip=False); face(M, [G[-1], K[-1]], X, np.array([Y[-1], Y[-1] - 3]), (0, -1, 0)); [face(M, np.stack([G[:, j], K[:, j]], 1), np.array([X[j], X[j] - d * 3]), Y, (d, 0, 0)) for j, d in ((0, -1), (-1, 1))]
    return M.finish(56)
B53 = dict(SplitShirt=(splitshirt, S), **two(S, 'SplitShirtSleeve', 'Arm', rolledsleeve), WorkBib=(workbib, S), WorkBibSkirt=(workskirt, S), WorkBibBow=(workbow, S))
def shirt53(t, l):
    """the shirt, drawn: under the shapes. Neck and split as in the shape, sleeves to the elbow"""
    nk = [(128 + s_ * 64 * (WIDE + .02) * float(S01((y - APEX) / (.98 - APEX))) ** .95, (1 - y) * 64) for s_, ys in ((1, (1.1, .98, .9, .8, .72, APEX)), (-1, (.72, .8, .9, .98, 1.1))) for y in ys]
    m = t.rect(-9, -9, 400, 140) * (1 - t.poly(nk, .3)); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m); h = 62; m = l.rect(-9, -9, 270, h); l.layer(m, '#e2e2e2', 0); l.ripple(.4, 9, 6, m); m = l.rect(-9, h - 5, 270, h); l.hem(m, .8, .5)
# ---------------------------------------------------------------- bones: as LinenApron (44), but the hinge .12 higher, behind the band (a thigh in a slide rises above -.66), and a little further out: more room to the thick trousers
SPEC = dict(WorkBibSkirt=dict(pre='WS', x=(.5, 0., -.5), hinge=-.54, step=.56, rows=3, hem=HEM, back=0)); OB = lambda y: max(AF(y) + .003, .157)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('sand53', shirt53)
    ms = run('sand53', {S: (2048, 2048)}, [paint_v53], B53, [])
    import json, geo, moving_4344 as M4; D = [M4.skinned(ms[n], s, OB, f'{R}/models/hq_{S}_{n.lower()}.glb') for n, s in SPEC.items()]; json.dump(D, open(f'{R}/models/sand53_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=np.array((2048, 2048), float)); np.savez(f'{R}/models/sand53_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print('sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
