"""Mist 56 in HD (56-hd.png): townsperson, fish seller. Everything for everyone. Sheet v56.
Parts, top: CrossTop (crossed front, low collar behind the neck, ends on the hip), TieSleevePuffR/L (puffed, tied above the elbow with a linen cord).
Apron, a separate item: LongBib (straight bib, linen straps crossed on the back, linen band behind), LongBibSkirt (one panel from side to side round the front, moved by bones), LongBibBow (linen bow behind).
PlainBootR/L: soft leather boot, closed toe, flat sole, a cord wrapped round the ankle.
Shared: SandGatherLegR/L, SandGatherHip (sandshared). Drawn: mist56_shirt; trousers of 43.
Built with the parts of Sand 53 (shirt, bib, straps), Mist 18 (crossed neck, collar band, join of still and moving cloth) and moving_4344.py (panel, bones). Bib and skirt read ONE painting: no band in front.
Linen is painted, not dyed: top and apron can change colour without it."""
from hd import *
import cloth as CL
from scipy.interpolate import PchipInterpolator
S = 'v56'; TOP = 1.02; V = lambda y: (TOP - y) * 64
TOPC, APR, LEATHER = '#5b6b80', '#2c3d50', '#463c38'
def asdye(h):
    """painted colour that ends up the same in the game as white cloth with dye h (of mist_54hd.py)"""
    li = lambda v: np.where(v > .04045, ((v + .055) / 1.055) ** 2.4, v / 12.92); f = np.array([1.0, .985, .945]); q = np.clip(li(CL.pre(rgb(CLO))) * li(rgb(h)), 0, 1); q = np.where(q > .0031308, 1.055 * q ** (1 / 2.4) - .055, 12.92 * q); q = (q / f) ** (1 / CL.GAM); l = (q * [.30, .59, .11]).sum(); q = np.clip(l + (q - l) / CL.SAT, 0, 1); return '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in q)
LINEN, CORD = asdye('#c6c9cf'), asdye('#685d55')          # CORD: round the ankle of the boot, a step lighter than the leather
at_ = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
# top
HT_, KT = -.84, 4.6; TA, TB = .40, 3.40; WS = 3.2 * 64          # hem; each strip runs .1 past the middle of both sides
APEX, WIDE = .56, .335; NK = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (.98 - APEX)) ** .95
FX = lambda x: 64 * (2 - np.asarray(x, float) - TA); BX = lambda x: 64 * (5 + np.asarray(x, float) - TB)          # x on the body -> across the painting
CX_ = PchipInterpolator([-1.3, HT_, -.45, -.22, .0, .22, .40, APEX], [.80, .80, .80, .785, .67, .46, .225, 0.])          # edge of the upper front; the wearer's left lies on top
BU = .205 * 64; YS, YC = -.10, .150; HS = (1 - YS) * 64; VC = (1 - YC) * 64          # band; sleeve: end and height of the cord
# apron
AT, HEM, YJ = .52, -2.09, -.50; T0 = .08; WA = 64 * (4 - 2 * T0); UA = lambda t: 64 * (np.asarray(t, float) - T0); VA = lambda y: (AT - np.asarray(y, float)) * 64; HA = float(VA(HEM)); YW = (-.400, -.565)
EQ = [(AT, 1.27), (.02, 1.26), (-.08, 1.21), (-.16, 1.08), (-.23, .86), (-.29, .56), (-.34, .28), (-.39, T0), (-.60, T0)]; E_ = lambda y: at_(EQ, y)          # side edge of the bib along the outline: 1 = corner. Straight down, then round the side at the waist
# boot: (height, distance all round, how far it sticks out in front)
BR = [(-.292, .072, 0), (-.302, .104, 0), (-.378, .108, 0), (-.391, .088, 0), (-.52, .074, 0), (-.585, .084, 0), (-.655, .068, .015), (-.705, .072, .100), (-.750, .077, .200), (-.810, .081, .275), (-.945, .082, .312)]
_a = np.array(BR); BV = np.r_[0, np.cumsum(np.hypot(np.diff(_a[:, 0]), np.diff(_a[:, 1] + .62 * _a[:, 2])))] * 64; HB = float(BV[-1]); vb = lambda y: float(np.interp(-y, -_a[:, 0], BV))
# ---------------------------------------------------------------- paint
def calm(c, k=.40):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def softfold(c, x, v0, v1, d, a, w=3.0):
    q = S01((c.y - v0) / (v1 - v0)); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def dash(c, d, q, m):
    g = np.exp(-(d / .36) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def turned(c, e, w, q, m=1., st=1.6):
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.0, keep=.6, shadow=.58, sr=1.8); c.D *= 1 - .42 * np.exp(-((e - w - .1) / .48) ** 2) * m; dash(c, e - w + st, q, m)
def line_(c, pts, plus):
    from scipy.spatial import cKDTree
    A = np.array(pts, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(A, axis=0).T))]; s = np.arange(0, L[-1], .12); d, i = cKDTree(np.stack([np.interp(s, L, A[:, k]) for k in (0, 1)], 1)).query(np.stack([c.x.ravel(), c.y.ravel()], 1), distance_upper_bound=34); d = np.minimum(d, 34).reshape(c.x.shape); return np.where(plus, d, -d), s[np.minimum(i, len(s) - 1)].reshape(c.x.shape)
def band(c, e, q, m):
    """band along the crossed edge, same cloth"""
    k = sstep(-.25, .25, e) * sstep(BU + .22, BU - .22, e) * m; c.layer(k, CLO, 1.4, keep=.35, shadow=.66, sr=2.2); c.D *= 1 - .50 * np.exp(-((e - BU - .3) / .55) ** 2) * m; [dash(c, e - a, q, k) for a in (1.7, BU - 1.7)]
FIN = dict(celshade=.32, dirt=.015, wear=.42)
def paint_top():
    H = V(HT_); y_ = lambda c: TOP - c.y / 64
    F, c = pnt('cfr', S, 18, 8, WS, H, KT, 5601, smooth=2.4); c.ripple(.10, 9, 6); y = y_(c)          # 38.4 / 166.4 = corners, 102.4 = middle
    turned(c, H - c.y, 6.0, c.x); [seamline(c, [(x, V(.26)), (x, H)], (o,), .5, .8, .42) for x, o in ((6.6, -1.6), (WS - 6.6, 1.6))]
    ed = lambda s_: [(float(FX(s_ * NK(y))), V(y)) for y in np.linspace(1.05, APEX, 11)]
    e, q = line_(c, ed(1) + [(float(FX(-.20)), V(APEX - .24))], c.x < np.where(y > APEX, FX(NK(y)), FX(0) + (APEX - y) * 53)); band(c, e, q, sstep(V(.28), V(.32), c.y) * sstep(FX(0) + 16, FX(0) + 12, c.x))          # lower front
    low = np.linspace(APEX, -1.2, 46); P_ = ed(-1) + [(float(FX(CX_(a))), V(a)) for a in low[1:]]; e, q = line_(c, P_, c.x > np.where(y > APEX, FX(-NK(y)), FX(CX_(np.clip(y, -1.3, APEX))))); on_ = sstep(-.25, .25, e)
    c.layer(on_ * sstep(FX(0) + 60, FX(0) + 30, c.x), CLO, 1.4, keep=0., shadow=.75, sr=2.6)
    for a in ((44, V(.40), 62, V(.26), 1.4), (161, V(.42), 138, V(.28), 1.4), (160, V(.16), 140, V(.08), 1.0), (150, V(-.18), 120, V(-.26), 1.1)): crease(c, *a, 2.8, .11)
    for x, y0, d, a in ((56, -.38, -2, 1.1), (84, -.44, -1, .9), (112, -.40, 2, 1.1), (142, -.38, 3, 1.2)): softfold(c, x, V(y0), V(HT_ - .06), d, a, 2.9)
    c.D *= 1 - .45 * np.exp(-((e + .3) / .55) ** 2); m = sstep(V(-.24), V(-.20), c.y); band(c, e, q, m); dash(c, e - 1.7, q, on_ * (1 - m)); ye = V(-.22); ink(c, [(float(FX(.80)), ye), (float(FX(.80)) + BU + .6, ye)], .5, .55)
    calm(c); fine(F, 1.05, .97, **FIN)
    B, c = pnt('cbk', S, 985, 8, WS, H, KT, 5602, smooth=2.4); c.ripple(.10, 9, 6); x_ = lambda x: float(BX(x))
    turned(c, H - c.y, 6.0, c.x); [seamline(c, [(x, V(.26)), (x, H)], (o,), .5, .8, .42) for x, o in ((6.6, -1.6), (WS - 6.6, 1.6))]
    for s_ in (1, -1): [crease(c, x_(s_ * a), V(y0), x_(s_ * b), V(y1), k, 3.0, .11 * -s_) for a, y0, b, y1, k in ((.92, .46, .52, .30, 1.3), (.90, .02, .56, -.10, 1.1))]
    for x in np.linspace(-.85, .85, 9): c.fold((x_(x), V(-.40)), (x_(x * 1.03), V(-.24)), w=2.4, amp=.5, taper=(.42, .05), bend=.03)          # held in by the band of the apron
    for x, d, a in ((-.80, -3, 1.3), (-.45, -1, 1.0), (.40, 1, 1.1), (.78, 3, 1.3)): softfold(c, x_(x), V(-.46), V(HT_ - .06), d, a, 2.9)
    seamline(c, [(x_(0), 0), (x_(0), H)], (1.7,), .5, .8, .42); calm(c); fine(B, 1.05, .97, **FIN)
    # sleeve, half way round: 0 = inside, 32-96 = front (and back), 128 = outside
    A, c = pnt('slv', S, 1320, 585, 128, HS, 5.0, 5603, smooth=2.2); c.ripple(.14, 9, 6)
    for a in ((24, 14, 48, 28, 1.2), (102, 10, 82, 24, 1.2), (122, 22, 104, 34, 1.0)): crease(c, *a, 2.9, .07)
    for x, l, a in ((6, 17, 1.2), (19, 24, 1.5), (32, 15, 1.2), (45, 27, 1.7), (58, 18, 1.3), (71, 25, 1.6), (84, 16, 1.2), (97, 28, 1.7), (110, 18, 1.3), (122, 23, 1.5)): c.fold((x, VC - .5), (x + (x % 7) - 3, VC - 1 - l), w=2.7, amp=a, taper=(.44, .04), bend=.05)          # puff above the cord
    for x, a in ((3, 1.0), (13, 1.4), (24, 1.1), (36, 1.5), (47, 1.1), (59, 1.5), (71, 1.2), (82, 1.5), (94, 1.1), (105, 1.5), (117, 1.2), (126, 1.3)): c.fold((x, VC + .5), (x + (x % 5) - 2, HS - 1), w=2.2, amp=a, taper=(.46, .10), bend=.03)          # frill under it
    c.D *= 1 - .42 * np.exp(-((c.y - VC) / 2.6) ** 2); seamline(c, [(127.6, 0), (127.6, HS)], (), .5, .7, .4); e = HS - c.y; dash(c, e - 2.4, c.x, 1.); calm(c); fine(A, 1.05, .97, **FIN)
    T, c = pnt('cap', S, 1320, 960, 76, 76, 4.0, 5604, smooth=2.4); c.ripple(.2, 8, 7); calm(c); fine(T, 1.04, 1.04, **FIN)          # top of the sleeve, at the scale of the rest
    T, c = pnt('should', S, 1645, 960, 42, 60, 3.6, 5605, smooth=2); c.ripple(.2, 7, 6); seamline(c, [(38.6, 0), (38.6, 60)], (-1.6,), .5, .7, .36); calm(c); fine(T, 1.05, 1.05, **FIN); lining(S, 1825, 960, 5606, '#8a8582')
    L, c = pnt('collar', S, 1115, 1492, 200, BU, 3.2, 5607, smooth=1.5); c.ripple(.2, 4, 9); c.H += .7 * np.sin(np.pi * S01(c.y / BU)) ** .8; [dash(c, e - 1.7, c.x, 1.) for e in (c.y, BU - c.y)]; seamline(c, [(100, 0), (100, BU)], (), .5, .7, .4); calm(c); fine(L, 1.06, .98, celshade=.2, wear=.4)
    I, c = pnt('collarin', S, 1115, 1562, 200, 20, 3.2, 5608, smooth=2, col='#a8a4a2'); c.ripple(.4, 3, 7); fine(I, .95, .62, twill=0, celshade=.15)
def linen(p, a=1.04, b=.98, **k): p.c.Cl = 1; calm(p.c, .30); fine(p, a, b, twill=.024, celshade=.16, dirt=.01, wear=.2, **k)
def paint_apron():
    A, c = pnt('apr', S, 18, 585, WA, HA, 5.2, 5611, smooth=2.5); c.ripple(.10, 11, 6); m_ = WA / 2; va = lambda y: float(VA(y)); ys = np.array([q for q, _ in EQ[:-1]]); yy = np.linspace(AT, -.39, 40); tt = np.interp(-yy, -ys, [q for _, q in EQ[:-1]])
    for q in ((-84, -.28, -40, -.43, 1.5), (-88, -.50, -54, -.42, 1.0), (86, -.26, 36, -.45, 1.6), (90, -.50, 54, -.56, 1.1)): crease(c, m_ + q[0], va(q[1]), m_ + q[2], va(q[3]), q[4], 4.4, .08)          # pulled in at the waist, as drawn
    for x, y0, y1, d, a in ((-104, -.6, -2.05, -3, 1.4), (-66, -.62, -2.08, -5, 1.7), (-26, -1.0, -2.05, -2, 1.2), (18, -.72, -1.9, 3, 1.3), (54, -.60, -2.08, 5, 1.8), (100, -.6, -2.05, 3, 1.4)): softfold(c, m_ + x, va(y0), va(y1), d, a, 3.8)
    for q in ((-32, .30, -12, .20, .9), (34, .06, 10, -.06, 1.0)): crease(c, m_ + q[0], va(q[1]), m_ + q[2], va(q[3]), q[4], 3.0, .10)
    for x, y0, d in ((-46, -1.15, 1), (52, -.95, -1), (4, -1.45, 1)): m = c.poly([(m_ + x, va(y0)), (m_ + x + 9 * d, HA + 4), (m_ + x - 3 * d, HA + 4)], .6); c.shade(m, .86)          # long flat shadows, as in the drawing
    R_ = [(float(a), float(b)) for a, b in zip(UA(tt), VA(yy))]; L_ = [(WA - x, y) for x, y in R_]; edge = [(0, HA), (0, va(-.42))] + R_[::-1] + L_ + [(WA, va(-.42)), (WA, HA), (0, HA)]
    e, t, l = c.dist(edge); e = np.abs(e); turned(c, e, 3.6, t * l, 1., 1.4); inn = (np.abs(c.x - m_) < 42) * 1.; k = sstep(7.2, 6.8, c.y) * inn; c.layer(k, CLO, .9, keep=.7, shadow=.5); c.D *= 1 - .36 * np.exp(-((c.y - 7.2) / .5) ** 2) * inn; dash(c, c.y - 5.6, c.x, inn)          # broader hem along the top of the bib
    k = sstep(6.8, 6.4, HA - c.y); c.layer(k, CLO, .9, keep=.7, shadow=.5); c.D *= 1 - .36 * np.exp(-((HA - c.y - 6.8) / .5) ** 2); dash(c, HA - c.y - 5.2, c.x, 1.)
    calm(c, .40); fine(A, 1.05, .96, twill=.034, celshade=.30, dirt=.01, wear=.50)
    B, c = pnt('bnd', S, 18, 1912, 206, 10.6, 5.0, 5612, smooth=1.4, col=LINEN, tint=0); c.ripple(.22, 2, 11); c.H += .7 * np.sin(np.pi * S01(c.y / 10.6)) ** .5
    for x, y, d in ((62, 3, 24), (92, 8, -20), (118, 3, 22), (150, 8, -26)): c.fold((x, y), (x + d, y + 1), w=1.6, amp=.55, taper=(.2, .1))
    [dash(c, e - 1.6, c.x, 1.) for e in (c.y, 10.6 - c.y)]; linen(B)
    B, c = pnt('str', S, 18, 1982, 236, 11, 4.6, 5613, smooth=1.2, col=LINEN, tint=0); c.ripple(.16, 2, 11); c.H += .5 * np.sin(np.pi * S01(c.y / 11)) ** .5; [dash(c, e - 1.6, c.x, 1.) for e in (c.y, 11 - c.y)]; linen(B)
    Q, c = pnt('knot', S, 1825, 1080, 32, 32, 5.0, 5614, smooth=1.5, col=LINEN, tint=0); c.ripple(.3, 3, 8); c.H += 1.4 * np.sin(np.pi * S01(c.x / 32)) + .9 * np.sin(np.pi * S01(c.y / 32)); [c.fold((q, 16), (16 + (q - 16) * .1, 16 + s_ * 9), w=2.3, amp=1.1, taper=(.3, .1)) for q in (2, 30) for s_ in (1, -1)]; [dash(c, e - 3.0, c.x, 1.) for e in (c.y, 32 - c.y)]; linen(Q)
    G, c = pnt('hang', S, 1115, 1650, 22, 46, 5.0, 5615, smooth=1.5, col=LINEN, tint=0); c.ripple(.25, 14, 5); [c.fold((x, -4), (x + d, y), w=2.3, amp=1.0, taper=(.45, .02), bend=.03) for x, d, y in ((8, -1, 28), (14, 1, 36))]; [dash(c, e - 2.4, q, 1.) for e, q in ((c.x, c.y), (22 - c.x, c.y), (46 - c.y, c.x))]; linen(G)
    C_, c = pnt('cor', S, 1250, 1800, 128, 6, 6.0, 5616, smooth=.9, col=LINEN, tint=0); c.H += .9 * np.sin(np.pi * S01(c.y / 6)) ** .6; f = np.abs(np.sin(np.pi * (c.x + 1.3 * c.y) / 3.4)); c.H += .5 * f; c.D *= 1 - .22 * np.exp(-(f / .22) ** 2); c.Cl = 1; calm(c, .15); fine(C_, 1.03, .96, twill=0, celshade=.10, wear=.1, dirt=.02)
def leather(p, a, b, w=.6):
    """finish of the leather (Sand 53): a fine grain, dull, no weave"""
    c = p.c; cel(c, .24); c.H += .02 * c.noise(.6, .6); c.C = np.clip(c.C * (1 + (.03 * c.noise(2.2, 2.6))[..., None]), 0, 1); p.done(weave=.003, dirt=.03, wear=w, sun=.16, relief=1.5, shade=lerp(a, b, c.y / c.h), rough=.74, pad=14)
def paint_boot():
    A, c = pnt('bot', S, 18, 1492, 128, HB, 6.4, 5621, smooth=1.7); c.ripple(.18, 8, 8); X = c.x          # half way round: 0 = middle of the front, 32 = corner, 128 = middle of the back
    for q in ((6, -.46, 36, -.49, 1.3), (52, -.51, 88, -.48, 1.4), (124, -.48, 98, -.52, 1.4), (24, -.555, 58, -.545, 1.2), (2, -.70, 24, -.72, 1.0), (44, -.72, 70, -.70, .9)): crease(c, q[0], vb(q[1]), q[2], vb(q[3]), q[4], 2.2, .14)          # soft shaft that sags at the ankle
    y = vb(-.385); m = sstep(y + .2, y - .2, c.y); c.layer(m, CLO, 1.2, keep=.5, shadow=.70, sr=1.8); ink(c, [(-2, y + .2), (130, y + .2)], .6, .6); dash(c, c.y - y + 2.0, X, 1.); seamline(c, [(127.4, y), (127.4, HB)], (), .5, .8, .45)
    v = [(-1, vb(-.735)), (12, vb(-.745)), (30, vb(-.80)), (44, vb(-.88)), (50, HB + 1)]; d, _, _ = c.dist(v); below = c.y > np.interp(X, [q[0] for q in v], [q[1] for q in v]); c.layer(sstep(.2, -.2, np.where(below, -d, d)) if False else below * 1., CLO, .7, keep=.8, shadow=.45); ink(c, v, .5, .5); stitches(c, v, (1.6, -1.6))          # seam of the toe
    m = c.poly([(100, HB + 2), (102, vb(-.80)), (112, vb(-.75)), (131, vb(-.74)), (131, HB + 2)], .25); c.layer(m, CLO, .8, keep=.8, shadow=.5); inset(c, m, 1.6)          # heel piece
    for y in (-.585, -.622, -.659):          # cord: three turns round the ankle
        k = vb(y) + .7 * np.sin(X / 17 + y * 40); d = c.y - k; g = sstep(1.25, 1.0, np.abs(d)); c.layer(g, CORD, 1.2, tint=0, keep=0, shadow=.75, sr=1.4); c.H += .7 * np.sqrt(np.clip(1 - (d / 1.3) ** 2, 0, 1)) * g; f = np.abs(np.sin(np.pi * (X + 1.2 * d) / 2.6)); c.D *= 1 - .25 * np.exp(-(f / .25) ** 2) * g; c.D *= 1 + .16 * g
    leather(A, 1.06, .96)
    L, c = pnt('sol', S, 18, 1852, 128, 6, 6.4, 5622, smooth=.8, col='#9a948e'); ink(c, [(-2, 1.0), (130, 1.0)], .5, .6); [c.H.__iadd__(.12 * np.sin(c.y * 4)) for _ in (0,)]; leather(L, .95, .80, .4)
    T, c = pnt('trd', S, 872, 1492, 80, 104, 2.8, 5623, smooth=.8, col='#a8a29c'); O = lambda k: [(40 + 36 * k * np.sign(np.cos(a)) * abs(np.cos(a)) ** .45, 50 + 46 * k * np.sign(np.sin(a)) * abs(np.sin(a)) ** .5) for a in np.linspace(0, 2 * np.pi, 60)]; stitches(c, O(.86), (0,), long=3.2, gap=1.8, h=.5); ink(c, O(.86), .7, .30)
    yh = 68; m = sstep(yh - .4, yh + .4, c.y); c.layer(m, '#a8a29c', 1.4, keep=1, shadow=.75, sr=1.8); ink(c, [(-2, yh), (82, yh)], .6, .55); c.ripple(.2, 9, 9); leather(T, .86, .86, .5)          # flat leather sole with a low heel: no lugs
    C_, c = pnt('bcd', S, 1250, 1870, 64, 6, 6.0, 5624, smooth=.9, col=CORD, tint=0); c.H += .9 * np.sin(np.pi * S01(c.y / 6)) ** .6; f = np.abs(np.sin(np.pi * (c.x + 1.3 * c.y) / 3.4)); c.H += .4 * f; c.D *= 1.10 * (1 - .22 * np.exp(-(f / .22) ** 2)); leather(C_, 1.08, 1.0, .3)
def paint_v56(): paint_top(); paint_apron(); paint_boot()
# ---------------------------------------------------------------- top
bul_ = lambda q: np.sin(np.pi * np.clip(q, 0, 2) / 2).clip(0) ** .5; LP = lambda: P['lin']
TP = [(1.02, .070, .070), (.72, .094, .084), (.40, .100, .084), (.05, .086, .078), (-.25, .074, .072), (-.50, .070, .076), (-.60, .076, .086), (HT_, .098, .130)]          # as the shirt of 53: the apron fits over it
tfull = surf(TP, .040); TSD = lambda y: at_([(1.0, .010), (.42, .012), (.10, .036), (-.34, .060), (-.60, .066), (HT_, .092)], y); lw = lambda y: float(S01((-.45 - np.mean(y)) / .25)); TB_, TF_ = lambda y: at_([(a, d) for a, _, d in TP], y), lambda y: at_([(a, d) for a, d, _ in TP], y)
def toff(t, y): q = np.asarray(t, float) % 6; return np.where(side6(q), TSD(y), lerp(tfull(t, y), np.where(q < 3.5, TF_(y), TB_(y)), lw(y)))
UF = lambda t: 64 * (np.asarray(t, float) - TA); UBK = lambda t: 64 * (np.asarray(t, float) - TB); TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def shoulders(M, X0=.295):
    X = np.array([X0, X0 + .025, .42, .56, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda b: float(tfull(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), 1.0)[0]) + .5; f_, b_ = o(0), o(1); G.append([(x * q * .992, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f_ + .050), (1.016, -f_ + .020), (1.030, -f_ + .075), (1.038, 0), (1.030, b_ - .075), (1.016, b_ - .020), (.975, b_ - .050)))])
        a_, c_ = s_.uv(np.repeat(((X - X0) / (1.014 - X0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), a_, c_, (0, 1, 0))
IN_ = [(0, 1.195, .690), (.42, 1.190, .556), (.665, 1.165, .20), (.690, 1.130, -.15), (.595, 1.092, -.42), (.46, 1.046, -.575), (.322, .992, -.632), (.246, .880, -.624), (.176, .780, -.594)]          # collar band: inner edge, from the middle of the back to the front
OUT = [(0, 1.005, .625), (.46, 1.020, .605), (.715, 1.046, .33), (.745, 1.052, .0), (.735, 1.046, -.32), (.670, 1.028, -.53), (.578, .990, -.632), (.496, .872, -.624), (.420, .768, -.594)]
def collarband(M, n=14, th=.036):
    """the band stands up behind the neck, lies on the shoulders and meets the painted band in front (collar18 of Mist 18, narrower)"""
    c, ci = P['collar'], P['collarin']; s = np.linspace(0, 1, n)
    def path(Q): Q = np.array(Q); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; return np.stack([PchipInterpolator(L / L[-1], Q[:, i])(s) for i in range(3)], 1)
    two_ = lambda A: np.vstack([A[::-1] * [-1, 1, 1], A[1:]]); a, b = two_(path(IN_)), two_(path(OUT)); m = len(a); u = np.linspace(2, 198, m); t = np.gradient(a + b, axis=0); nr = np.cross(t, b - a); nr /= np.linalg.norm(nr, axis=1, keepdims=True); nr *= np.sign(nr[m // 2] @ np.array([0, .3, 1.]))
    q = np.array([0, .12, .5, .88, 1.]); up = np.array([.0, .014, .020, .012, -.020]); O = np.stack([a + (b - a) * k + nr * h for k, h in zip(q, up)]); d = a * [1, 0, 1]; d /= np.linalg.norm(d, axis=1, keepdims=True); X = c.uv(u, 0)[0]
    face_out = lambda G, x, y, o: M.grid(G, x, y, flip=((np.cross(G[0][m // 2 + 1] - G[0][m // 2], G[1][m // 2] - G[0][m // 2]) @ o) > 0))
    face_out(O, X, c.uv(0, q * BU)[1], nr[m // 2]); I = np.stack([a - d * th + [0, -.010, 0], np.stack([(a - d * th)[:, 0], np.minimum(a[:, 1] - .02, .97), (a - d * th)[:, 2]], 1)])
    face_out(np.stack([O[0], a - d * th * .5 + [0, .008, 0], I[0]]), X, c.uv(0, np.array([0, 1.2, 2.4]))[1], np.array([0, 1., 0])); face_out(I, ci.uv(u, 0)[0], ci.uv(0, np.array([1., 18.]))[1], -d[m // 2])
def crosstop():
    M = Mesh('CrossTop', 'Torso'); f, b = P['cfr'], P['cbk']; ys = [1.02, .94, .84, .72, APEX, .40, .18, -.08, -.32, -.48, -.60, -.72, HT_ + .02, HT_]; vn = vneck(APEX, WIDE, .98); w = lambda T, y: vn(T, y); id_ = lambda T, y: T
    for at, p, uf, wp in ((lambda T: T, f, UF, w), (lambda T: 4 - T, f, UF, w), (lambda T: 3 + T, b, UBK, id_), (lambda T: 7 - T, b, UBK, id_)): sheet(M, p, 1, .5, TF, ys, toff, TOP, lambda T, y, at=at, wp=wp: at(wp(T, y)), lambda y: .8 * float(S01((1.0 - y) / .2)), .030, 3, tuck=(1, 0), ends=(0, 1 if p is f else 0), lp=LP(), uf=uf, med=MED(p))
    shoulders(M); collarband(M); return M.finish(56)
TS = [.02, .26, .5, .74, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
SP = [(1.0, .028), (.88, .052), (.66, .096), (.46, .140), (.32, .150), (.235, .118), (.175, .060), (YC, .046), (.125, .058), (.07, .098), (.0, .122), (-.06, .126), (YS, .118)]
def tube(M, p, pts, nr, r, n=5, arc=230, long=60., v=(.4, 5.6)):
    """cord along 3D points: the outer side of a round section, open towards the cloth (Mist 18); the painting goes to and fro over its length"""
    pts, nr = np.asarray(pts, float), np.asarray(nr, float); t = np.gradient(pts, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nr = nr - t * (nr * t).sum(1, keepdims=True); nr /= np.linalg.norm(nr, axis=1, keepdims=True); a = np.cross(t, nr); an = np.radians(np.linspace(-arc / 2, arc / 2, n)); r = np.broadcast_to(r, len(pts))[:, None]
    G = np.stack([pts + r * (np.cos(k) * nr + np.sin(k) * a) for k in an]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))] * U; u = 1 + np.abs((s / long + 1) % 2 - 1) * (p.w - 2) * min(1, long / 60); j = n // 2; f = np.cross(G[j, 1] - G[j, 0], G[j + 1, 0] - G[j, 0]) @ nr[0]; M.grid(G, p.uv(u, 0)[0], p.uv(0, np.linspace(*v, n))[1], flip=f > 0)
def bowtie(M, p, at, r, k=1., ends=(.24, .20), n=4):
    """small bow of cord on the front of a limb. at(x, y, up) = point on the cloth; x = to the wearer's right"""
    F = [(0, 0, -1.)]
    for s in (1, -1):
        tube(M, p, [at(s * .012, .0, .020), at(s * .060 * k, .044 * k, .034), at(s * .130 * k, .036 * k, .034), at(s * .142 * k, -.018 * k, .026), at(s * .080 * k, -.036 * k, .022), at(s * .012, -.006, .016)], F * 6, r, n, 220)
        L = ends[s < 0]; tube(M, p, [at(s * .010, -.01, .014), at(s * .038, -L * .5, .014), at(s * .052, -L, .012)], F * 3, r, n, 220)
    tube(M, p, [at(-.004, .034, .012), at(0, .020, .046), at(0, -.020, .046), at(.004, -.034, .012)], [(0, .8, -.5), (0, .3, -1), (0, -.3, -1), (0, -.8, -.5)], r * 1.15, n, 240)
def tiesleeve(M):
    """puffed sleeve; a linen cord ties it above the elbow, the rest falls as a frill"""
    of = limb_off(SP, .45); p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [y for y, _ in SP], of, 1.0, gain=lambda y: .9 * float(S01((1.0 - y) / .14)), line=4, th=.030, lp=LP()); r = G[0]; h = .040
    q = np.array([r, r * [.95, 1, .95] + [0, h * .62, 0], r * [.70, 1, .70] + [0, h * 1.0, 0], r * [.02, 1, .02] + [0, h * 1.12, 0]]); k = P['cap']; face(M, q, k.uv(38 + q[..., 0] * 64, 0)[0], k.uv(0, 38 + q[..., 2] * 64)[1], (0, 1, 0))
    T = np.array([.02, .5, .94, 1.06, 1.5, 1.94, 2.06, 2.5, 2.94, 3.06, 3.5, 3.94, 4.02]); x, z = outline(T % 4, .5, .5, of(T, YC) + .012); pts = np.stack([x, 0 * x + YC, z], 1); tube(M, P['cor'], pts, pts * [1, 0, 1], .030, 4, 220)
    at = lambda x, y, up: (.14 + x, YC + y, -(.5 + float(of(np.array([1 + .5 - (.14 + x)]), YC + y)[0]) + up)); bowtie(M, P['cor'], at, .021, 1.05)
# ---------------------------------------------------------------- apron
BSD, BFR = .112, .150          # distance of the apron at the join, side and front
def boff(t, y): q = np.asarray(t, float); f = lerp(.122, .152, bul_(q - 1)); k = float(S01((-.02 - np.mean(y)) / .36)); return np.where((q < 1) | (q > 3), BSD, lerp(f, BFR, k))
AF = lambda y: at_([(YJ, BFR), (-.62, .154), (-.76, .168), (-1.0, .190), (-1.2, .216), (-1.4, .246), (-1.92, .312), (HEM, .334)], y)
AR = lambda y: at_([(YJ, BSD), (-.62, .134), (-.76, .162), (-1.0, .190), (-1.2, .206), (-1.4, .240), (-1.92, .302), (HEM, .324)], y)
TK = [T0, .32, .62, .97, 1.03, 1.27, 1.52, 1.76, 2.0]; TK = TK + [4 - t for t in TK[-2::-1]]; YK = [YJ, -.58, -.68, -.80, -.95, -1.13, -1.34, -1.56, -1.78, -1.98, HEM + .015, HEM]
TBQ = np.array([0, 1, 2, 3, 4, 5, 6, 7.])
def bcol(T, y): e = E_(y); a, b = max(.97, e + .03), max(1.03, e + .075); m = np.interp(T, TBQ[2:], np.linspace(0, 1, 6) ** .92); return np.where(T == 0, e, np.where(T == 1, a, b + m * (1.9999 - b)))
def join(M):
    """bib and skirt meet in one line in front: same points, same normals (Mist 18)"""
    kf, ks = (AF(-.62) - AF(YJ)) / .24, (AR(-.62) - AR(YJ)) / .24
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .55: continue
        if n[2] < -.5 and v[2] < -(.5 + BFR - .012): q = np.array([0, kf, -1.])
        elif abs(v[0]) > 1 + BSD - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([np.sign(v[0]), ks, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
def longbib():
    M = Mesh('LongBib', 'Torso'); p = P['apr']; ys = [AT, AT - .02, .30, .06, -.08, -.17, -.24, -.30, -.36, -.42, YJ]; th = .024
    for at in (lambda T: T, lambda T: 4 - T):
        G = sheet(M, p, 1, .5, TBQ, ys, boff, AT, lambda T, y, at=at: at(bcol(T, y)), lambda y: .5 * float(S01((AT - y) / .1)) * float(S01((y - YJ) / .22)), th, len(ys), ends=(1, 0), uf=UA, med=MED(p), lp=LP()); e = G[0]; X, Y = p.uv(np.linspace(20, 70, len(e)), 0)[0], p.uv(0, np.array([2., .5]))[1]; face(M, [e + [0, 0, th], e], X, Y, (0, 1, 0))
    sheet(M, p, 1, .5, [T0 + .03, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97 - T0], [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: np.where(side6(np.asarray(t, float) % 6), BSD, BFR) - at_([(YJ + .03, .034), (YJ - .02, .032), (YJ - .06, .040), (YJ - .09, .048)], y), AT, gain=0, uf=UA)          # lip behind the top of the panel: no light through the join
    TW = [3.40, 3.68, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.03, 6.32, 6.60]; b0 = lambda t: np.where(side6(np.asarray(t, float) % 6), .128 + .022 * S01((np.abs(np.asarray(t, float) - 5.0) - 1.60) / -.45), .134); YM = (YW[0] + YW[1]) / 2; BP = [(YW[0], -.028), (YW[0] - .010, 0), (YM, .008), (YW[1] + .010, 0), (YW[1], -.028)]
    sheet(M, P['bnd'], 1, .5, TW, [y for y, _ in BP], lambda t, y: b0(t) + at_(BP, y), YW[0], gain=.4, kv=10.6 / ((YW[0] - YW[1]) * 64), tuck=(1, 1), ends=(1, 1), th=.045, uf=lambda t: 64 * (np.asarray(t, float) - 3.39))          # linen band, behind only
    for s, up in ((1, 0.), (-1, .028)):          # linen straps: from behind the top of the bib, over the shoulder beside the collar, crossed on the back, under the band
        bk = lambda y, x_: .5 + float(toff([5 + x_], y)[0]) + .014
        pts = [(.63, .40, -.596), (.635, .52, -.600), (.66, .66, -.616), (.70, .84, -.628), (.745, .97, -.624), (.785, 1.050, -.606), (.800, 1.098, -.53), (.805, 1.090, -.38), (.805, 1.084, -.05), (.805, 1.088, .36), (.800, 1.098, .52), (.790, 1.050, .606), (.765, .97, .622)]
        nr = [(0, 0, -1)] * 3 + [(0, .1, -1), (0, .3, -1), (0, .7, -.7), (0, 1, -.1), (0, 1, 0), (0, 1, 0), (0, 1, 0), (0, .8, .6), (0, .3, 1), (0, .05, 1)]
        for k in np.linspace(.10, 1, 9): xx, yy = lerp(.765, -.66, k), lerp(.97, -.47, k); pts.append((xx, yy, bk(yy, xx) + up * float(S01((.42 - abs(xx - .05)) / .20)))); nr.append((0, 0, 1))
        strip3(M, 'str', [(a * s, b, c) for a, b, c in pts], nr, [.172], .022, sub=1)
    return join(M.finish(56))
def longskirt():
    from moving_4344 import cloth
    M = Mesh('LongBibSkirt', 'Torso'); p = P['apr']; md = MED(p); fr = lambda t: np.minimum(np.asarray(t, float), 4 - np.asarray(t, float))
    off = lambda t, y: np.where(fr(t) < 1, AR(y), AF(y)) + .48 * float(S01((YJ - .02 - y) / .25)) * (p.rel(UA(t), np.full(len(t), VA(y))) - md)
    cloth(M, p, [TK], YK, off, lambda y: float(VA(y)), 1, .026, LP(), uf=UA); return join(M.finish(56))
def longbow():
    """linen bow on the band behind: two broad loops that droop a little, two ends down to the hem of the top"""
    M = Mesh('LongBibBow', 'Torso'); k = P['knot']; z = .5 + .146; y0 = -.482
    for s in (1, -1):
        pillow(M, k, A3(s * .275, y0, z), (.500, .330, .070), rot_y(180), (5, 5), .5, edge=.55); v = M.v[-1]; d = np.abs(v[:, 0]) / .525; v[:, 1] = y0 + .012 - .135 * d ** 1.3 + (v[:, 1] - y0) * (.40 + .62 * d ** .8)          # narrow at the knot, broad and drooping outside
    pillow(M, k, A3(0, y0, z + .014), (.120, .155, .082), rot_y(180), (4, 4), .4); h = P['hang']; q = np.linspace(0, 1, 5); u = np.array([0, 5, 11, 17, 22.])
    for x0, L, w, lean, dz in ((-.055, .345, .140, -.095, .0), (.055, .310, .140, .100, .008)):
        y = y0 - .045 - L * q; w_ = w * (1 + .18 * q); G = np.stack([np.stack([x0 + (i - 2) / 4 * w_ + lean * q, y, z + .016 + dz + .012 * q + h.rel(np.full(5, u[i]), q * 46) * .5], 1) for i in range(5)], 1); X, Y = h.uv(u, 0)[0], h.uv(0, q * 46)[1]; K = G - [0, 0, .020]; M.grid(G, X, Y, flip=True); M.grid(K, X, Y, flip=False); face(M, [G[-1], K[-1]], X, np.array([Y[-1], Y[-1] - 3]), (0, -1, 0)); [face(M, np.stack([G[:, j], K[:, j]], 1), np.array([X[j], X[j] - d * 3]), Y, (d, 0, 0)) for j, d in ((0, -1), (-1, 1))]
    return M.finish(56)
# ---------------------------------------------------------------- boot
TL_ = np.array([.02, .5, .97, 1.03, 1.14, 1.31, 1.5, 1.69, 1.86, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02]); fr_ = lambda t: np.where((t % 4 > 1) & (t % 4 < 2), np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)), 0.)
mid_ = lambda t: np.clip(np.abs((t * 64 - 96 + 128) % 256 - 128), .3, 127.7)
def plainboot(M):
    p, sole, trd = P['bot'], P['sol'], P['trd']; md = MED(p); u = mid_(TL_); ring = lambda y, o, b, k, inn=.66, g=0.: (lambda r: np.stack([r[0], 0 * TL_ + y, r[1]], 1))(outline(TL_, .5, .5, rnd(TL_ % 4, o, inn) + fr_(TL_) ** k * b + g))
    G = [ring(y, o, b, .40, g=.75 * (p.rel(u, np.full(len(u), v)) - md) * (0 if i in (0, len(BR) - 1) else 1)) for i, ((y, o, b), v) in enumerate(zip(BR, BV))]; X = p.uv(u, 0)[0]; Y = p.uv(0, BV)[1]; face(M, G, X, Y, 'c')
    e = G[0]; r = e * [.86, 1, .86] - [0, .05, 0]; face(M, [r, e], X, np.array([Y[0] + 14, Y[0]]), (0, 1, 0))
    Q = [ring(y, o, b, .32, .80) for y, o, b in ((-.930, .084, .312), (-.938, .104, .338), (-1.000, .100, .334), (-1.010, .082, .318))]; sv = sole.uv(0, np.array([.2, .8, 5.0, 5.8]))[1]; su = sole.uv(u, 0)[0]; face(M, Q, su, sv, 'c'); eb = Q[-1]; face(M, [eb, eb * [1e-4, 1, 1e-4]], trd.uv((np.stack([eb[:, 0], eb[:, 0] * 0]) + .625) * 64, 0)[0], trd.uv(0, (np.stack([eb[:, 2], eb[:, 2] * 0]) + 1.0) * 64)[1], (0, -1, 0)); i = Q[0]; face(M, [i, i * [.80, 1, .80]], su, sole.uv(0, np.array([.2, 1.2]))[1], (0, 1, 0))
    yb = -.618; zf = lambda y: float(np.interp(-y, -_a[:, 0], _a[:, 1] * 1.03 + _a[:, 2])); at = lambda x, y, up: (x, yb + y * .95, -(.5 + zf(yb + y) + up)); bowtie(M, P['bcd'], at, .019, .95, (.15, .13), 3)
B56 = dict(CrossTop=(crosstop, S), **two(S, 'TieSleevePuff', 'Arm', tiesleeve), LongBib=(longbib, S), LongBibSkirt=(longskirt, S), LongBibBow=(longbow, S), **two(S, 'PlainBoot', 'Leg', plainboot))
def shirt56(t, l):
    """the top, drawn: under the shapes. Neck as in the shape, sleeves to the elbow"""
    nk = [(128 + s_ * 64 * (WIDE + .02) * float(S01((y - APEX) / (.98 - APEX))) ** .95, (1 - y) * 64) for s_, ys in ((1, (1.1, .98, .9, .8, .7, APEX)), (-1, (.7, .8, .9, .98, 1.1))) for y in ys]
    m = t.rect(-9, -9, 400, 140) * (1 - t.poly(nk, .3)); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m); h = 62; m = l.rect(-9, -9, 270, h); l.layer(m, '#e2e2e2', 0); l.ripple(.4, 9, 6, m); m = l.rect(-9, h - 5, 270, h); l.hem(m, .8, .5)
# ---------------------------------------------------------------- bones: chains of 4 from the waist, hinge at y -.50 as Mist 18
SPEC = dict(LongBibSkirt=dict(pre='LB', x=(.5, 0., -.5), hinge=YJ, step=.41, rows=4, hem=HEM, back=0))
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('mist56', shirt56)
    ms = run('mist56', {S: (2048, 2048)}, [paint_v56], B56, [])
    import json, geo, moving_4344 as M4; D = [M4.skinned(ms[n], s, AF, f'{R}/models/hq_{S}_{n.lower()}.glb') for n, s in SPEC.items()]; json.dump(D, open(f'{R}/models/mist56_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=np.array((2048, 2048), float)); np.savez(f'{R}/models/mist56_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print('sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
