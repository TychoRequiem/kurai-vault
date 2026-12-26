"""Stone 65 in HD (65-hd.png), townsman, stonecutter: linen sleeveless work shirt with a round neck, hem on the hip; heavy brown leather apron from the chest to below the knee in one piece, wide straps crossed on the back, tied behind with a thong; laced leather boots with a flat sole. Everything for everyone. Sheet v65.
Parts: StoneWorkShirt; StoneCutterBib (bib to y -.50, straps, thong with knot and ends), StoneCutterSkirt (moving, one panel from side to side); StoneLaceBootR/L.
Not here: maroon trousers are shared pieces (SandGatherHip, SandGatherLegShort); gloves, tool belt and head cloth are accessories.
Shirt body, straps and leather finish after sand_53hd.py. Bib and skirt read one painting and meet in one line (same points, same normals): no band in front, as drawn."""
from hd import *
from mist_17hd import soft
from stone_19hd import same
import sand_53hd as S53
from sand_53hd import toff, TF, leather, worn, dash, turned, softfold, at_, bul_, tfull
S = 'v65'; TOP = 1.02; V = S53.V; HT_ = S53.HT_; KT, KA, KB = 4.4, 5.0, 5.2
AT, YJ, HEM, T0 = .60, -.50, -1.90, .04; WA = 64 * (4 - 2 * T0); UA = lambda t: 64 * (np.asarray(t, float) - T0); VA = lambda y: (AT - np.asarray(y, float)) * 64; HA = float(VA(HEM))
EQ = [(AT, 1.27), (.36, 1.21), (.14, 1.13), (-.02, 1.02), (-.13, .78), (-.23, .46), (-.32, .18), (-.38, T0), (-.60, T0)]; E_ = lambda y: at_(EQ, y)          # side edge of the bib along the outline: 1 = corner
def calm(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
# ---------------------------------------------------------------- paint
def paint_shirt():
    """across: u = 64 * (t - .5); 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(HT_); J, c = split('shr', S, [(18, 8), (936, 8)], 384, H, KT, 6501); c.ripple(.10, 9, 6)
    for a in ((37, V(.44), 62, V(.26), 1.2), (155, V(.44), 130, V(.26), 1.2), (229, V(.46), 262, V(.28), 1.3), (347, V(.46), 314, V(.28), 1.3), (230, V(.02), 262, V(-.14), 1.2), (346, V(-.02), 312, V(-.18), 1.2)): soft(c, a[:2], a[2:4], .11 * np.sign(a[2] - a[0]), 4.4, a[4])
    for x, y0, d, a in ((52, -.40, -2, 1.1), (142, -.42, 2, 1.1), (244, -.42, -2, 1.3), (268, -.46, -1, 1.0), (310, -.44, 1, 1.1), (334, -.42, 2, 1.3)): softfold(c, x, V(y0), V(HT_ - .06), d, a, 3.0)
    for x, d, l in ((252, 3, 10), (278, 2, 8), (298, -2, 8), (324, -3, 10)): softfold(c, x, V(-.26), V(-.26) - l, d, .9, 3.0)          # drawn in by the thong
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): a = c.poly([(x - d, -4), (x + 3.8 * d, -4), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .25); c.layer(a, CLO, .8, keep=.7, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.8 * d, 0), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .4, .36); stitches(c, [(x + 2.4 * d, 0), (x + 2.4 * d, V(.36))], (0,))
    turned(c, H - c.y, 6.0, c.x); calm(c, .25); fine(J, 1.03, .96, celshade=.24, dirt=.015, wear=.35)
    N, c = pnt('nek', S, 1400, 600, 128, 14, 4.4, 6502, smooth=1.6); c.ripple(.10, 3, 9); c.H += .9 * np.sin(np.pi * S01(c.y / 14)) ** .7; dash(c, c.y - 11.2, c.x, 1.); calm(c); fine(N, 1.07, .94, celshade=.15)
    T, c = pnt('should', S, 1400, 700, 42, 60, 3.8, 6503, smooth=2); c.ripple(.2, 7, 6); calm(c, .2); fine(T, 1.03, 1.03, celshade=.15); lining(S, 1600, 700, 6504, '#8a8582')
LACE = same('#6e5a48')
def paint_apron():
    A, c = pnt('apr', S, 18, 590, WA, HA, KA, 6511, smooth=2.6); c.ripple(.10, 11, 6); m_ = WA / 2; va = lambda y: float(VA(y)); ys = np.array([q for q, _ in EQ[:-1]]); yy = np.linspace(AT, -.38, 40); tt = np.interp(-yy, -ys, [q for _, q in EQ[:-1]])
    # heavy hide: few broad folds; drawn in at the waist on both sides, then long falls to the hem
    for q in ((-100, -.34, -44, -.24, 1.4), (100, -.34, 44, -.24, 1.4), (-104, -.44, -50, -.52, 1.3), (104, -.44, 50, -.52, 1.3), (-38, .30, -10, .12, .9), (40, .06, 12, -.08, .9)): soft(c, (m_ + q[0], va(q[1])), (m_ + q[2], va(q[3])), .09 * np.sign(q[2] - q[0]), 4.6, q[4])
    for x, y0, y1, d, a in ((-92, -.6, -1.9, -4, 1.4), (-56, -.7, -1.95, -5, 1.6), (-20, -1.0, -1.9, -2, 1.1), (24, -.8, -1.9, 3, 1.3), (60, -.65, -1.95, 5, 1.6), (96, -.6, -1.9, 4, 1.4)): softfold(c, m_ + x, va(y0), va(y1), d, a, 4.0)
    for x, y0, d in ((-46, -1.15, -1), (52, -1.0, 1)): m = c.poly([(m_ + x, va(y0)), (m_ + x + 9 * d, HA + 4), (m_ + x - 2 * d, HA + 4)], .7); c.shade(m, .88)
    R_ = [(float(a), float(b)) for a, b in zip(UA(tt), VA(yy))]; L_ = [(WA - x, y) for x, y in R_]; edge = [(0, HA), (0, va(-.38))] + R_[::-1] + L_ + [(WA, va(-.38)), (WA, HA), (0, HA)]
    e, t, l = c.dist(edge); e = np.abs(e); turned(c, e, 4.0, t * l, 1., 1.6)          # turned edge all round, one row of stitches
    for s_ in (1, -1): x = m_ + s_ * 41; m = c.rect(x - 7, 1.6, x + 7, 9.4, .5); c.D *= 1 - .20 * c.blur(m, 1.2)          # under the ends of the straps
    n = c.noise(3.2, 3.6); calm(c, .45); c.D *= 1 + .035 * n; worn(c, e, 1); leather(A, 1.05, .95)
    B, c = pnt('str', S, 18, 1850, 236, 11.5, 4.8, 6513, smooth=1.2); c.ripple(.2, 2, 11); c.H += .6 * np.sin(np.pi * S01(c.y / 11.5)) ** .5; [stitches(c, [(8.4, y), (236, y)], (0,)) for y in (2.0, 9.5)]          # begins on the bib: sewn on
    stitches(c, [(8.4, 2.0), (1.8, 2.0), (1.8, 9.5), (8.4, 9.5), (8.4, 2.0)], (0,)); calm(c, .45); worn(c, np.minimum(c.y, 11.5 - c.y), 3); leather(B, 1.05, 1.05)
    B, c = pnt('tie', S, 18, 1945, 192, 7, 4.8, 6512, smooth=1.2); c.ripple(.25, 2, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 7)) ** .5; [ink(c, [(-2, y), (194, y)], .5, .3) for y in (.4, 6.6)]; calm(c, .45); leather(B, 1.06, .98)
    Q, c = pnt('knot', S, 1400, 960, 32, 32, 4.6, 6514, smooth=1.5); c.ripple(.4, 3, 8); c.H += 1.5 * np.sin(np.pi * S01(c.x / 32)) + 1.0 * np.sin(np.pi * S01(c.y / 32)); [c.fold((q, 16), (16 + (q - 16) * .1, 16 + s_ * 9), w=2.3, amp=1.1, taper=(.3, .1)) for q in (2, 30) for s_ in (1, -1)]; calm(c, .45); leather(Q, 1.08, .96)
VB = lambda y: (YT - np.asarray(y, float)) * 64; YT, YS_ = -.04, -.935          # top of the boot (inside the trouser hem), top of the sole
def paint_boot():
    """round the leg: 0-64 outside, 64-128 front (96 = middle), 128-192 inside, 192-256 back (224 = middle)"""
    H = float(VB(YS_)); A, c = pnt('bot', S, 18, 1455, 256, H, KB, 6521, True, 2.0); c.ripple(.16, 7, 6); v = lambda y: float(VB(y))
    for x, y, x1, y1, a in ((20, -.44, 58, -.50, 1.5), (30, -.56, 62, -.60, 1.3), (172, -.44, 134, -.50, 1.5), (164, -.56, 130, -.60, 1.3), (206, -.42, 236, -.46, 1.3), (246, -.52, 212, -.57, 1.4), (14, -.32, 44, -.36, .9), (180, -.32, 148, -.36, .9)): soft(c, (x, v(y)), (x1, v(y1)), .12 * np.sign(x1 - x), 3.2, a)          # the shaft sags at the ankle
    for x, y, x1, y1 in ((78, -.70, 114, -.70), (82, -.745, 110, -.742)): crease(c, x, v(y), x1, v(y1), .9, 1.8, .06)          # bends over the toes
    toe = [(60, H + 2), (62, v(-.80)), (72, v(-.68)), (84, v(-.635)), (96, v(-.625)), (108, v(-.635)), (120, v(-.68)), (130, v(-.80)), (132, H + 2)]; m = c.poly(toe, .3); c.layer(1 - m, CLO, .9, keep=1, shadow=.6, sr=1.6); ink(c, toe, .5, .5); stitches(c, toe, (-1.6,)); stitches(c, toe, (1.6,)) if 0 else None          # the front piece under the two flaps
    m = c.poly([(91.6, -4), (100.4, -4), (99.2, v(-.62)), (92.8, v(-.62))], .3); c.layer(m, '#b9b4ae', -.8, tint=1, shadow=.5); c.D *= 1 - .40 * m          # tongue, deeper and darker
    for d in (1, -1):
        L = [(96 + d * 4.6, -2), (96 + d * 3.4, v(-.62))]; ink(c, L, .5, .5); stitches(c, [(96 + d * 13, -2), (96 + d * 12, v(-.56)), (96 + d * 6, v(-.625))], (0,)); ink(c, [(96 + d * 14.4, -2), (96 + d * 13.4, v(-.55)), (96 + d * 7, v(-.63))], .45, .34)
        for y in LY: h = np.hypot(c.x - (96 + d * 8.2), c.y - v(y)); c.shade(sstep(1.25, .8, h), .3); c.H -= .5 * sstep(1.2, .7, h)          # holes of the lace
    seam = [(224, -2), (224, v(-.60))]; seamline(c, seam, (1.6, -1.6), .5, .8, .45); back = [(184, H + 2), (188, v(-.74)), (204, v(-.62)), (224, v(-.585)), (244, v(-.62)), (260, v(-.74)), (264, H + 2)]; m = np.maximum(c.poly(back, .3), c.poly([(x - 256, y) for x, y in back], .3)); c.layer(m, CLO, .9, keep=1, shadow=.6, sr=1.6); [(ink(c, [(x - o, y) for x, y in back], .5, .45), stitches(c, [(x - o, y) for x, y in back], (1.6,))) for o in (0, 256)]          # heel patch
    stitches(c, [(-2, 3), (258, 3)], (0,)); c.D *= 1 - .30 * sstep(H - 5, H, c.y); calm(c, .4); leather(A, 1.05, .93)
    B, c = pnt('sol', S, 18, 1785, 256, 6, KB, 6522, True, .8, '#a59a90'); ink(c, [(-2, .7), (258, .7)], .5, .5); stitches(c, [(-2, 1.8), (258, 1.8)], (0,)); c.C = np.clip(c.C * (1 + .05 * np.sin(c.y * 3.2 + .3 * np.sin(c.x * .2)))[..., None], 0, 1); calm(c, .4); leather(B, 1.0, .85)
    T, c = pnt('trd', S, 1700, 960, 80, 104, 3.2, 6523, False, 1.0, '#8d837b'); [ink(c, [(8, q), (72, q)], .6, .5) for q in (62, 63)]; c.ripple(.12, 6, 6); calm(c, .4); leather(T, 1., 1.)          # flat sole with a low heel
    R_, c = pnt('lace', S, 1600, 960, 10, 30, 5, 6524, smooth=.8, col=LACE, tint=0); q = ((c.x + c.y * 1.4) / 5.0) % 1; c.H += .5 * np.sin(np.pi * q) ** .7; c.D *= 1 - .24 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); c.Cl = 1; R_.done(rough=.85, dirt=.05)
# ---------------------------------------------------------------- shirt
def neckring(M, n=25):
    q = P['nek']; a = np.linspace(0, 2 * np.pi, n); u = 1 + np.abs((np.linspace(0, 6, n) + 1) % 2 - 1) * 126; f = (1 - np.cos(a)) / 2; R_ = lambda y, rx, rz: np.stack([np.sin(a) * rx, y - .014 * f, np.cos(a) * rz], 1)
    G = [R_(1.045, .585, .545), R_(1.072, .598, .554), R_(1.076, .616, .566), R_(1.058, .630, .575), R_(1.028, .634, .577), R_(1.004, .620, .566)]; X = q.uv(u, 0)[0]; face(M, G[2:], X, q.uv(0, np.array([.6, 4, 9.5, 13.4]))[1], 'c'); face(M, G[:3], X, q.uv(0, np.array([5., 3, .6]))[1], (0, 1, 0))
def workshirt():
    M = Mesh('StoneWorkShirt', 'Torso'); p = P['shr']; ys = [1.02, .93, .80, .62, .44, .18, -.08, -.32, -.48, -.60, -.72, HT_ + .02, HT_]
    for at in (lambda T: T, lambda T: 4 - T, lambda T: 3 + T, lambda T: 7 - T): sheet(M, p, 1, .5, TF, ys, toff, TOP, lambda T_, y, at=at: at(T_), lambda y: .8 * float(S01((1.0 - y) / .2)), .030, 4, tuck=(1, 0), uf=S53.UT, med=MED(p), lp=P['lin'])
    X = np.array([-1.004, -.990, -.93, -.80, -.55, -.27, 0, .27, .55, .80, .93, .990, 1.004]); H_ = np.interp(np.abs(X), [0, .60, .80, .93, .99, 1.004], [0, .008, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.]); G = []
    for x, h in zip(X, H_): v = min(abs(x), .97) * np.sign(x); o = lambda b: float(tfull(np.array([(5 + v) if b else (2 - v)]), 1.0)[0]) + .5; f, b = o(0), o(1); G.append([(x, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .004), (1.016, -f + .014), (1.028, -f + .065), (1.034, 0), (1.028, b - .065), (1.016, b - .014), (.975, b - .004)))])
    G = np.array(G); face(M, G, *s_.uv(np.repeat((np.abs(X) / 1.004 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)), (0, 1, 0)); neckring(M); return M.finish(56)
# ---------------------------------------------------------------- apron
AF = lambda y: at_([(AT, .140), (.1, .152), (YJ, .152), (-.66, .160), (-.90, .178), (-1.1, .196), (-1.2, .212), (-1.4, .250), (HEM, .300)], y); AR = lambda y: at_([(AT, .112), (YJ, .112), (-.66, .140), (-.90, .172), (-1.2, .200), (-1.4, .234), (HEM, .290)], y)
fr = lambda t: np.minimum(np.asarray(t, float), 4 - np.asarray(t, float))
def AO(t, y):
    """distance of bib and skirt from the body: a flat curve in front of the chest, close round the side at the waist"""
    q = fr(t); k = float(S01((-.02 - np.mean(y)) / .40)); f = AF(y); return np.where(q < 1, AR(y), lerp(lerp(.122, f + .006, bul_(q - 1)), f, k))
CN = 9
def bcol(y):
    """columns of the right half at height y, from the side edge to the middle: edge, half way, corner twice, then the front"""
    e = E_(y); a, b = max(.97, e + .03), max(1.03, e + .075); m = np.linspace(0, 1, CN - 3) ** .92; return np.r_[e, (e + a) / 2, a, b + m * (1.9999 - b)][:CN]
def joinN(M):
    """bib and skirt meet in one line: same points, same normals"""
    from scipy.spatial import cKDTree
    T = bcol(YJ); T = np.r_[T, (4 - T)[::-1]]; pt_ = lambda y: (lambda r: np.stack([r[0], np.full(len(T), y), r[1]], 1))(outline(T % 6, 1, .5, AO(T, y))); A, B, C = pt_(YJ + .05), pt_(YJ), pt_(YJ - .05); n = np.cross(np.gradient(B, axis=0), C - A); n /= np.linalg.norm(n, axis=1, keepdims=True); n *= np.sign((n * [1, 0, 1] * B).sum(1, keepdims=True)); D, i = cKDTree(B).query(M.V)
    for j in np.where(D < .004)[0]:
        if M.N[j] @ n[i[j]] > .4: M.N[j] = n[i[j]]
    return M
def bib():
    M = Mesh('StoneCutterBib', 'Torso'); p = P['apr']; th = .026; ys = [AT, AT - .02, .42, .22, .06, -.06, -.15, -.24, -.32, -.38, -.44, YJ]
    for at in (lambda T: T, lambda T: 4 - T):
        G = sheet(M, p, 1, .5, np.arange(CN), ys, AO, AT, lambda T, y, at=at: at(bcol(y)), lambda y: .5 * float(S01((AT - y) / .1)) * float(S01((y - YJ) / .15)), th, len(ys), ends=(1, 0), uf=UA, med=MED(p), lp=P['lin']); e = G[0]; X, Y = p.uv(np.linspace(20, 70, len(e)), 0)[0], p.uv(0, np.array([2., .5]))[1]; face(M, [e + [0, 0, th], e], X, Y, (0, 1, 0))
    # thong from side to side over the back
    TY = np.array([3.42, 3.7, 3.97, 4.03, 4.35, 4.7, 5.0, 5.3, 5.65, 5.97, 6.03, 6.3, 6.58]); yb = -.30; hb = .11; b0 = lambda t: np.where(side6(np.asarray(t, float) % 6), .140, .120); BP = [(yb, -.020), (yb - .012, 0), (yb - hb / 2, .008), (yb - hb + .012, 0), (yb - hb, -.020)]
    G = sheet(M, P['tie'], 1, .5, TY, [y for y, _ in BP], lambda t, y: b0(t) + at_(BP, y), yb, gain=.4, uf=lambda t: (np.asarray(t, float) - 3.42) * 60, kv=7 / (hb * 64), tuck=(1, 1), ends=(1, 1))
    k = P['knot']; z = .5 + .142; y0 = yb - hb / 2; pillow(M, k, A3(0, y0, z), (.135, .165, .052), rot_y(180), (4, 4), .5, edge=.6)
    for s in (1, -1): a = A3(s * .022, y0 - .05, z - .010); b = A3(s * .085, -.70 - .03 * s, .5 + float(toff([5.], -.70)[0]) + .018); m = (a + b) / 2 + [s * .012, 0, .012]; strip3(M, 'tie', [a, m, b], [(0, 0, 1)] * 3, [.090], .020, sub=1)
    for s, up in ((1, 0.), (-1, .030)):          # straps: from the bib over the shoulder, crossed on the back, under the thong. The second lies over the first
        x = .63; z = lambda y: -(.5 + float(AO(np.array([2 - x]), y)[0]) + .014); bk = lambda y, x_: .5 + float(toff([5 + x_], y)[0]) + .016
        pts = [(x, .47, z(.47)), (x, .54, z(.54)), (x, .62, z(.59) + .004), (.64, .76, -.645), (.655, .93, -.634), (.665, 1.045, -.628), (.67, 1.104, -.55), (.67, 1.094, -.40), (.67, 1.086, -.05), (.67, 1.092, .38), (.665, 1.104, .54), (.655, 1.055, .632), (.64, .98, .634)]
        nr = [(0, 0, -1)] * 4 + [(0, .1, -1), (0, .3, -1), (0, .8, -.6), (0, 1, 0), (0, 1, 0), (0, 1, 0), (0, .8, .6), (0, .3, 1), (0, 0, 1)]
        for q in np.linspace(.12, 1, 8): xx, yy = lerp(.635, -.60, q), lerp(1.04, -.335, q); pts.append((xx, yy, bk(yy, xx) + up * float(S01((.42 - abs(xx)) / .20)))); nr.append((0, 0, 1))
        strip3(M, 'str', [(a * s, b, c) for a, b, c in pts], nr, [.205], .024, sub=1)
    return joinN(M.finish(56))
YK = [YJ, -.60, -.72, -.88, -1.06, -1.24, -1.42, -1.60, -1.76, HEM + .015, HEM]
def skirt():
    from moving_4344 import cloth
    M = Mesh('StoneCutterSkirt', 'Torso'); p = P['apr']; md = MED(p); T = bcol(YJ); T = np.r_[T[:-1], 2., (4 - T[:-1])[::-1]]
    off = lambda t, y: AO(t, y) + .45 * float(S01((YJ - y) / .2)) * (p.rel(UA(t), np.full(len(t), VA(y))) - md); cloth(M, p, [T], YK, off, lambda y: float(VA(y)), 0, .028, P['lin'], uf=UA); return joinN(M.finish(56))
# ---------------------------------------------------------------- boots
LY = (-.205, -.285, -.365, -.445, -.525, -.600)          # heights of the lace holes
fr1 = lambda t: np.where((t % 4 > 1) & (t % 4 < 2), np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)), 0.)
def bshape(t, y):
    t = np.asarray(t, float); y = np.mean(y); b = np.interp(-y, [.04, .30, .40, .47, .53, .60, .68, .80, .935], [.052, .048, .060, .050, .064, .056, .064, .074, .070]); toe = np.interp(-y, [.50, .57, .63, .69, .75, .81, .87, .935], [0, .035, .115, .215, .305, .365, .395, .390]); hl = np.interp(-y, [.60, .72, .85, .935], [0, .012, .020, .014]) * ((t % 4 > 3) | (t % 4 < .001)); return rnd(t % 4, b, .75) + fr1(t) ** .36 * toe + hl
TB = np.array([.02, .25, .5, .75, .97, 1.03, 1.10, 1.22, 1.36, 1.5, 1.64, 1.78, 1.90, 1.97, 2.03, 2.35, 2.65, 2.97, 3.03, 3.25, 3.5, 3.75, 3.97, 4.02])
def rope4(M, pts, r=.016, m=4):
    p = P['lace']; A = np.array(pts, float); t = np.gradient(A, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); o = np.cross(t, [.1, .3, 1.]); o /= np.linalg.norm(o, axis=1, keepdims=True); w = np.cross(t, o); a = np.linspace(0, 2 * np.pi, m + 1); G = np.stack([A + (np.cos(b) * o + np.sin(b) * w) * r for b in a], 1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))] * 64
    f = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]) @ (G[0, 0] - A[0]); M.grid(G, p.uv(np.linspace(0, 10, m + 1), 0)[0][None] + 0 * L[:, None], np.repeat(p.uv(0, 1 + np.minimum(L, 28))[1][:, None], m + 1, 1), flip=f < 0)
def boot(M):
    p, s, g = P['bot'], P['sol'], P['trd']; ys = [YT, -.18, -.30, -.40, -.47, -.53, -.60, -.655, -.71, -.77, -.83, -.89, YS_]; sheet(M, p, .5, .5, TB, ys, bshape, YT, gain=lambda y: .5 * float(S01((y + .95) / .1)), tuck=(1, 0), uf=lambda t: np.asarray(t, float) * 64)
    G = []
    for y, o in ((YS_, .0), (YS_ - .006, .022), (-1.000, .024), (-1.010, .008)): x, z = outline(TB, .5, .5, bshape(TB, YS_) + o); G.append(np.stack([x, 0 * x + y, z], 1))
    face(M, G, s.uv(TB * 64, 0)[0], s.uv(0, np.array([.2, .8, 5.2, 5.8]))[1], 'c'); e = G[-1]; face(M, [e, e * [.4, 1, .4], e * [0, 1, 0]], *(lambda q: g.uv(q[..., 0] * 64 + 40, q[..., 2] * 64 + 64))(np.stack([e, e * [.4, 1, .4], e * [0, 1, 0]])), (0, -1, 0))
    F = lambda x, y, u=0.: (x, y, -(.5 + float(bshape(np.array([1.5 - x]), y)[0]) + u)); w = .128
    for i in range(len(LY) - 1):          # crossed lace: every piece dips into its hole
        for k in (1, -1): a, b = LY[i], LY[i + 1]; rope4(M, [F(k * w, a, -.004), F(k * w * .45, lerp(a, b, .28), .016), F(-k * w * .45, lerp(a, b, .72), .018 if k > 0 else .012), F(-k * w, b, -.004)])
    y = LY[0] + .012; pillow(M, P['lace'], A3(*F(0, y, .012)), (.055, .050, .040), np.eye(3), (3, 3), 0)
    for k in (1, -1): rope4(M, [F(0, y, .026), F(k * .10, y + .030, .034), F(k * .175, y - .015, .030), F(k * .120, y - .055, .026), F(k * .015, y - .008, .024)]); rope4(M, [F(0, y, .024), F(k * .055, y - .08, .030), F(k * .085, y - .165, .022)])
SPEC = dict(StoneCutterSkirt=dict(pre='CS', x=(.55, 0., -.55), hinge=YJ, step=.38, rows=4, hem=HEM, back=0)); O_ = AF
TUNE = dict(StoneCutterSkirt=dict(Margin=.22, Stiff=20., Damp=1., Air=.55, Swing=.4, Sway=.006, Flutter=.015))          # heavy leather, as Sand 53; for ClothMotion.Garments, Follow = 1
B65 = dict(StoneWorkShirt=(workshirt, S), StoneCutterBib=(bib, S), StoneCutterSkirt=(skirt, S), **two(S, 'StoneLaceBoot', 'Leg', boot, cr=52))
if __name__ == '__main__':
    ms = run('stone65', {S: (2048, 2048)}, [paint_shirt, paint_apron, paint_boot], B65, []); from stone_63hd import write60; write60(65, ms, S, (2048, 2048), SPEC, {n: O_ for n in SPEC})
