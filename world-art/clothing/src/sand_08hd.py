"""Sand 8 in HD (8-hd.png): wrap top with ONE long wide sleeve (wearer's left), wine red cowl, wound waist cloth, hip cloth tied at the left with one hanging end, wide knee-length trousers. Everything for everyone. Sheet v08.
Parts: DuneTop, DuneSleeveL; DuneCowl (a piece of its own, room for the headband at the neck); DuneWaist, DuneDrape (hip cloth and knot, still, on the torso), DuneEnd (hanging end, moved by bones: skirt_08.py); DuneShortHip, DuneShortR/L.
Shared Sand pieces under it (sandshared): SandOpenSandalR/L, SandFootR/L, SandShinWrapR/L. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from scipy.interpolate import PchipInterpolator as Pch
S, K8, K9 = 'v08', 4.9, 4.4; TOP = 1.02; V = lambda y: (TOP - y) * 64
BOT = -.46                                    # lower edge of the top
WT, WB = .0, -.36                             # waist cloth
HC = -.32                                     # upper edge of the hip cloth, under the waist cloth
SLE = -.52; HEML = -.14; HT, RH = -.34, .552  # end of the sleeve (arm), hem of the trousers (leg), their waistband (torso) and the round shell under the hip joint
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
_h = Pch([-1, -.5, 0, .5, 1, 1.5, 2, 2.4, 2.75, 3, 3.5, 4, 4.4, 5, 5.5, 6, 6.5, 7], [-.72, -.90, -1.05, -1.11, -1.03, -.87, -.71, -.60, -.53, -.50, -.49, -.50, -.56, -.72, -.90, -1.05, -1.11, -1.03])
HEM_ = lambda t: _h(np.asarray(t, float))     # hem of the hip cloth: low at the right hip, up to the knot at the left
KN = A3(-.59, -.33, 0)                        # the knot
def calm(c, k=.12):
    """light cloth: only the fine grain of the shared finish stays (Sand 7)"""
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def dash(c, d, q, m=1.):
    """row of stitches where d = 0, along q"""
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def edgeband(c, d, w=5.6, m=1., th=1.0):
    """turned hem with stitches; d = distance to the edge"""
    k = sstep(w + .2, w - .2, d) * m; c.layer(k, CLO, th, keep=.7, shadow=.58, sr=1.8); c.D *= 1 - .38 * np.exp(-((d - w - .1) / .45) ** 2) * m
# ---------------------------------------------------------------- paint
CW, CV, CA = 340, 56., lambda ph: 31 + 9 * np.cos(2 * ph)          # cowl: width, v of the hem, painted length from the lip to the hem
def PHI(w):
    """place round the cowl (0..1, .5 = front) -> angle: columns and painting lie evenly along the hem, which has four rather straight sides"""
    a = (np.asarray(w, float) - .5) * 4; return np.pi / 2 * (a - .75 * np.sin(2 * np.pi * a) / (2 * np.pi))
def paint_v08():
    H = V(BOT); J, c = split('top', S, [(18, 8), (680, 8), (1342, 8)], 384, H, K8, 8001); c.ripple(.30, 9, 6)
    ov = c.poly([(200, -4), (153, 2), (82, V(-.10)), (90, H + 4), (200, H + 4)], .3) * (c.x < 192.5); c.layer(ov, CLO, 1.1, keep=1, shadow=.6, sr=2.0)          # the left half lies over the right one
    for q in ((72, 44, 90, 56, 1.4), (186, 42, 166, 58, 1.4), (188, 62, 160, 70, 1.4), (182, 74, 150, 80, 1.2), (70, 62, 84, 70, 1.2), (260, 44, 288, 58, 1.4), (380, 44, 352, 58, 1.4), (262, 66, 294, 76, 1.2), (378, 68, 346, 78, 1.2)): crease(c, *q, 2.7, .11)
    r = np.random.default_rng(8); yw = V(WT)
    for x in np.linspace(5, 384, 22, endpoint=False) + r.uniform(-4, 4, 22): c.fold((x, yw + 2), (x + r.uniform(-3, 3), yw - r.uniform(7, 15)), w=2.1, amp=.8 * r.uniform(.5, 1.2), taper=(.42, .05))          # held in by the waist cloth
    seamline(c, [(320, 6), (320, H)], (1.8,), .5, .8, .42)
    for x in (32, 224): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .38)
    for x, d in ((64, 1), (384, -1)): a = c.poly([(x - d, -4), (x + 3.6 * d, -4), (x + 3.6 * d, V(.36)), (x - d, V(.28))], .25); c.layer(a, CLO, .8, keep=.7, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.6 * d, 0), (x + 3.6 * d, V(.36)), (x - d, V(.28))], .4, .36); stitches(c, [(x + 2.3 * d, 0), (x + 2.3 * d, V(.38))], (0,))          # bound armhole of the bare arm
    edgeband(c, H - c.y, 5.6); dash(c, H - c.y - 4.2, c.x); fine(J, 1.04, .95, celshade=.28)
    # sleeve
    h = (1 - SLE) * 64; A, c = split('slv', S, [(18, 498), (680, 498)], 256, h, K8, 8002, 2.3); c.ripple(.30, 9, 6)
    for x, y0, x1, y1, a in ((16, 16, 44, 32, 1.4), (76, 12, 98, 32, 1.6), (134, 18, 156, 38, 1.4), (166, 16, 192, 30, 1.4), (204, 14, 218, 38, 1.5), (236, 20, 248, 42, 1.4), (90, 46, 112, 56, 1.2), (222, 48, 200, 58, 1.2)): crease(c, x, y0, x1, y1, a, 2.6, .10)
    for x, y0, d, a in ((12, 44, 4, 1.5), (50, 40, -4, 1.5), (82, 50, 3, 1.6), (112, 42, -5, 1.6), (146, 48, 4, 1.4), (182, 42, -4, 1.5), (214, 48, 5, 1.6), (242, 44, -4, 1.4)): c.fold((x, y0), (x + d, h - 4), bend=.03, w=3.0, amp=a, taper=(.10, .08))
    for x, d in ((70, 1), (122, -1), (198, 1), (250, -1)): m = c.poly([(x, 54), (x + 7 * d, h + 4), (x - 2 * d, h + 4)], .6); c.shade(m, .86)
    seamline(c, [(-2, 5), (258, 5)], (1.6,)); seamline(c, [(160, 0), (160, h)], (1.6,)); edgeband(c, h - c.y, 6.2); dash(c, h - c.y - 4.8, c.x * 257.4 / 256); fine(A, 1.05, .95, celshade=.28)
    L, c = pnt('lap', S, 1345, 1572, 130, 14, 4.9, 8003, smooth=1.3); c.ripple(.28, 3, 8); c.H += .7 * np.sin(np.pi * S01(c.y / 14)) ** .5; [stitches(c, [(0, y), (130, y)], (0,)) for y in (2.0, 12.0)]; fine(L, 1.08, 1.02)
    T, c = pnt('should', S, 1908, 498, 42, 60, 3.0, 8004, smooth=2); c.ripple(.3, 7, 6); stitches(c, [(39.4, 0), (39.4, 60)], (0,)); fine(T, 1.05, 1.05); lining(S, 1730, 720, 8005, '#8c8884')
    # cowl: x = angle (middle of the front 170, back 0), the hem at v 56. Three falls of cloth, each over the one below it, dip in front and behind and gather at the shoulders
    C, c = pnt('cowl', S, 18, 1040, CW, 60, K8, 8006, True, 2.2); c.ripple(.35, 7, 10); ph = PHI(c.x / CW); A_ = CA(ph)
    edgeband(c, CV - c.y, 5.2, 1., .9); dash(c, CV - c.y - 3.9, c.x * 339.3 / 340)
    for fr, a1, p1, a2 in ((.70, 1.6, .5, .8), (.36, 2.2, 2.3, 1.0)):
        yy = CV - A_ * (1 - fr) + a1 * np.sin(ph + p1) + a2 * np.sin(2 * ph + p1 * 2); d = yy - c.y; m = sstep(-.35, .35, d); base_ = c.H.copy(); c.layer(m, CLO, 1.5, keep=.8, shadow=.62, sr=2.3); c.H += 3.8 * np.exp(-((d - 4.8) / 4.2) ** 2) * m - 1.4 * np.exp(-((d + 2.2) / 2.4) ** 2) * (1 - m); c.D *= 1 - .34 * np.exp(-(d / .5) ** 2)
    c.H += 1.6 * np.exp(-((c.y - (CV - A_ + 1)) / 4.5) ** 2)
    for s_ in (0, 170):          # long drawn folds from the shoulders to the middle
        for d in (1, -1):
            for x0, v0, x1, v1, a in ((74, 34, 26, 27, 1.5), (80, 42, 34, 41, 1.6), (76, 47, 22, 49, 1.3), (66, 29, 40, 25, 1.1)): x0_, x1_ = s_ + d * x0 + (4 if d > 0 else 0), s_ + d * x1 * (1.25 if d > 0 else .85); c.fold((x0_, v0), (x1_, v1 + (1.5 if d > 0 else -1)), bend=.05 * d, w=2.2, amp=a, taper=(.18, .04))
    fine(C, 1.04, .98, celshade=.30)
    # wide trousers: two halves of 128 (outside and front, outside and back)
    h = (1 - HEML) * 64; A, c = split('sho', S, [(18, 1360), (680, 1360)], 256, h, K8, 8007, 2.5); c.ripple(.30, 10, 6)
    for x, y0, y1, d, a in ((84, 2, 56, -5, 1.9), (106, 2, 46, 4, 1.7), (72, 30, 64, -2, 1.4), (116, 26, 64, 3, 1.4), (212, 4, 52, 6, 1.6), (234, 22, 64, 3, 1.4), (188, 26, 64, -3, 1.3), (14, 16, 64, 3, 1.3), (50, 20, 64, -3, 1.3)): c.fold((x, y0), (x + d, y1), bend=.03, w=2.9, amp=a, taper=(.10, .06))
    for q in ((120, 9, 100, 20, .7), (200, 9, 218, 18, .7)): crease(c, *q, 2.5, .10)
    seamline(c, [(32, -2), (32, h)], (1.6, 3.1)); seamline(c, [(160, -2), (160, h)], (1.6,)); c.D *= 1 - .50 * np.exp(-(np.maximum(np.maximum(122 - c.x, c.x - 198), 0) / 5.5) ** 2) * sstep(0, 10, c.y); edgeband(c, h - c.y, 6.6, 1., 1.2); dash(c, h - c.y - 5.2, c.x * 257.4 / 256); dash(c, h - c.y - 3.7, c.x * 257.4 / 256); c.D *= 1 - .72 * np.exp(-(np.maximum(np.maximum(126.2 - c.x, c.x - 193.8), 0) / 2.2) ** 2) * sstep(3, 16, c.y); fine(A, 1.05, .94)          # dark between the legs: from the front they read as two
    h = (HT + 1 + RH * np.sin(HA[-1])) * 64; X, c = pnt('shp', S, 1345, 1360, 256, h, 2.6, 8008, True, 2.2); c.ripple(.35, 9, 6); m = c.rect(-9, -3, 270, 8); c.layer(m, CLO, 1.1, keep=.6, shadow=.65); c.hem(m, 1.1, .6); gather(c, 8, -11, 24, 81, .8); [seamline(c, [(x, 8), (x, h + 3)], (1.6,), .5, .7, .4) for x in (85.3, 213.3)]; fine(X, 1.03, .97, celshade=.24)
    # waist cloth: wound three times, one end crosses in front
    h = (WT - WB) * 64; U_, c = pnt('wst', S, 18, 1732, 384, h, K9, 8009, True, 1.7); c.ripple(.35, 3, 11)
    for i, (y0, a, p1) in enumerate(((h - 7.6, .9, .6), (h - 15.4, 1.2, 2.4), (-6, 0, 0))): yy = y0 + a * np.sin(c.x / 384 * 2 * np.pi + p1); m = sstep(-.25, .25, c.y - yy) * sstep(11.2, 10.8, c.y - yy) if i < 2 else sstep(9., 8.6, c.y - 1.2 * np.sin(c.x / 384 * 2 * np.pi + 2.4)); c.layer(m, CLO, 1.0, keep=.35, shadow=.62, sr=1.6); c.hem(m, 1.0, .7); c.D *= 1 - .36 * np.exp(-((c.y - yy) / .40) ** 2) * (i < 2)
    x0, y0, x1, y1 = 56, 2, 182, h + 1; m = c.poly([(x0, y0 - 4.2), (x1, y1 - 7), (x1 + 4, y1 + 5), (x0 - 4, y0 + 5.4)], .3); c.layer(m, CLO, 1.0, keep=.3, shadow=.65, sr=1.6); c.hem(m, 1., .7); ink(c, [(x0, y0 - 4.2), (x1, y1 - 7)], .45, .45); ink(c, [(x0 - 4, y0 + 5.4), (x1 + 4, y1 + 5)], .45, .45); stitches(c, [(x0 - 4, y0 + 5.4), (x1 + 4, y1 + 5)], (-1.5,))
    for x in r.uniform(0, 384, 16): y = r.uniform(3, h - 3); c.fold((x, y), (x + r.uniform(20, 38), y + r.uniform(-1.6, 1.6)), w=1.5, amp=.6, taper=(.2, .1))
    fine(U_, 1.06, .93, celshade=.26)
    # hip cloth: folds run from the knot to the right hip, in front and behind
    h = (HC + 1.125) * 64; D_, c = pnt('hip', S, 18, 1858, 384, h, 3.6, 8010, True, 2.4); c.ripple(.08, 9, 6); e = (HC - HEM_(c.x / 64)) * 64 - c.y; ku, kv = -KN[0] * 64 + 128, (HC - KN[1]) * 64          # e = distance to the hem
    for x1, v1, a in ((60, 12, 1.8), (52, 25, 2.1), (62, 38, 2.0), (100, 31, 1.6), (34, 38, 1.4)): c.fold((ku - 9, kv - 1 + v1 * .10), (x1, v1), bend=-.10, w=2.6, amp=a, taper=(.20, .05))
    for x1, v1, a in ((390, 12, 1.8), (398, 25, 2.1), (388, 38, 2.0), (350, 31, 1.6), (416, 38, 1.4)): c.fold((262, 4 + v1 * .12), (x1, v1), bend=.10, w=2.6, amp=a, taper=(.20, .05))
    [c.fold((ku + 8, 2 + i * 3.2), (262, 1.5 + i * 3.4), w=1.6, amp=1.2, taper=(.1, .1)) for i in range(3)]
    for q in ([(ku - 12, kv + 3), (112, 19), (76, 33), (70, 27), (110, 14)], [(266, 7), (334, 20), (372, 34), (378, 28), (338, 15)]): c.shade(c.poly(q, .7), .88)          # long flat shadow under a fold, as drawn
    edgeband(c, e, 5.4); dash(c, e - 4.0, c.x * 382.2 / 384); calm(c); fine(D_, 1.03, .97, celshade=.26, dirt=.015, wear=.35)
    N, c = pnt('end', S, 1342, 498, 80, 110, K9, 8011, False, 2.4); c.ripple(.08, 9, 6); lo, hi, hv = endedges(c.y); q = (c.x - lo) / np.maximum(hi - lo, 1); at_ = lambda a, v: (float(lerp(endedges(np.array([v]))[0][0], endedges(np.array([v]))[1][0], a)), v)
    ed = [at_(.36, -3), at_(.40, 30), at_(.43, 60), at_(.42, 114)]; m = c.poly(ed + [(90, 114), (90, -4)], .3); c.layer(m, CLO, 1.3, keep=1, shadow=.62, sr=2.6); ink(c, ed, .5, .40)          # the outer half lies over the inner one, as drawn
    for a0, a1, v1, a in ((.14, .10, 72, 1.6), (.26, .24, 84, 1.8), (.50, .49, 96, 1.8), (.64, .66, 104, 2.0), (.76, .81, 108, 1.7), (.88, .92, 86, 1.3)): c.fold(at_(a0, 1), at_(a1, v1), bend=.015, w=3.0, amp=a, taper=(.20, .06))          # few, long
    for x, v in ((.18, 15), (.55, 20), (.72, 13), (.86, 18)): c.fold(at_(x, 1), at_(x, v), w=2.0, amp=1.0, taper=(.42, .05))          # gathered under the knot
    c.shade(c.poly([at_(.68, 24), at_(.76, 112), at_(.66, 112)], .8), .88); dh = (hv(c.x) - c.y) * .89; s_ = np.minimum(c.x - lo, hi - c.x); e = np.minimum(s_, dh); edgeband(c, e, 5.0, sstep(12, 20, c.y)); dash(c, e - 3.7, np.where(dh <= s_, c.x * 1.12, c.y), sstep(14, 22, c.y)); calm(c); fine(N, 1.03, .98, celshade=.26, dirt=.015, wear=.35)
    N, c = pnt('knot', S, 1715, 498, 40, 34, K9, 8012, smooth=1.8); c.ripple(.12, 6, 5); [crease(c, *q, 1.6, 2.0, .16) for q in ((4, 6, 30, 12), (6, 16, 34, 17), (4, 27, 32, 22), (12, 2, 20, 32))]; calm(c); fine(N, 1.03, .92, celshade=.28, dirt=.015, wear=.35)
# ---------------------------------------------------------------- top
TP = [(1.02, .058, .060), (.72, .118, .100), (.42, .126, .098), (.12, .096, .082), (-.03, .072, .070), (-.30, .068, .068), (BOT, .076, .076)]
full = surf(TP, .040); md = neckmod(1.0, .985); GN = lambda y: .85 * float(S01((np.mean(y) + .62) / .3))
FR = [.02, .5, .97, 1.03, 1.14, 1.30, 1.48, 1.66, 1.84, 2.0]; FL = [2.0001, 2.16, 2.34, 2.52, 2.70, 2.86, 2.97, 3.03, 3.5, 3.97, 4.0]; BK = [4.0, 4.03, 4.33, 4.67, 5.0, 5.33, 5.67, 5.97, 6.02]
def dunetop():
    M = Mesh('DuneTop', 'Torso'); p = P['top']; ys = [1.02, .90, .74, .58, .42, .24, .08, -.06, -.26, BOT + .012, BOT]; vn = vneck(.56, .38)
    for T, w in ((FR, vn), (FL, vn), (BK, None)): sheet(M, p, 1, .5, T, ys, arm_side(full), TOP, w, GN, .034, 3, tuck=(1, 0), mod=md, lp=P['lin'])
    tops(M, x0=.36, x1=1.015, lift=-.004, z=.568); neckband(M, full, 'lap', 1, .40, .50, .0, .20, -.004, .036); neckband(M, full, 'lap', -1, .40, -.09, .70, .20, .002, .030); return M.finish(56)
def closing(M, T, y, off, k=.045):
    """dark ring between the lining and the limb: from below nobody looks up into the sleeve or the trouser leg"""
    T = np.array(T, float); o = np.maximum(off(T, y) - k, .012); a, b = outline(T, .5, .5, o), outline(T, .5, .5, 0 * T + .004); R_ = [np.stack([q[0], 0 * T + y + d, q[1]], 1) for q, d in ((a, 0), (b, .02))]; p = P['lin']; face(M, R_, p.uv(15 + 12 * np.sin(np.linspace(0, 6, len(T))), 0)[0], p.uv(0, np.array([6, 24]))[1], (0, -1, 0))
SLP = [(1.012, .052), (.90, .060), (.60, .076), (.25, .108), (-.10, .148), (-.40, .186), (-.425, .196), (SLE + .012, .204), (SLE, .190)]
def dunesleeve(M):
    p, off = P['slv'], limb_off(SLP, .42); G = limb2(M, p, LT2, [1.012, .93, .78, .58, .36, .12, -.12, -.30, -.405, -.43, SLE + .012, SLE], off, 1.0, gain=lambda y: .85 * float(S01((1.0 - y) / .14)), line=5, lp=P['lin'], th=.036); capring(M, p, G[0]); closing(M, LT2 + [4.02], -.32, off)
# ---------------------------------------------------------------- cowl
def dunecowl(n=41):
    """profile round the neck: inside, rolled lip, three falls of cloth, hem; pushed off the shoulders everywhere, so it lies on top of any shirt that keeps to the standard"""
    M = Mesh('DuneCowl', 'Torso'); p = P['cowl']; w_ = np.linspace(0, 1, n); ph = PHI(w_); s, k = np.sin(ph), np.cos(ph); s[[0, -1]] = 0; f = (1 + k) / 2          # ph 0 = front, + = to the wearer's left
    top = 1.30 - .33 * f ** 1.3; ell = lambda rx, rz, e: np.stack([-np.sign(s) * np.abs(s) ** e * rx, -np.sign(k) * np.abs(k) ** e * rz], 1); L, Hm = ell(.800, .795, 1.), ell(1.085, .715, .52); ax = np.abs(Hm[:, 0])
    hy = np.where(k > 0, .27, .33) + .82 * np.clip(ax / 1.04, 0, 1) ** 3.1 - .02 * np.sin(ph) * (k > 0)          # hem: low in the middle, over the arm at the shoulder
    def push(Q, d):
        c_, h = A3(0, 0, 0), A3(.95, 1.0, .55); q = np.abs(Q) - h; o = np.maximum(q, 0); l = np.linalg.norm(o, axis=-1); g = o * np.sign(Q) / np.maximum(l, 1e-6)[..., None]; return Q + g * np.clip(d - l, 0, .3)[..., None] * (l > 1e-6)[..., None]
    def at(q): return push(np.stack([lerp(L[:, 0], Hm[:, 0], q ** .85), lerp(top, hy, q ** 1.12) + .055 * np.sin(np.pi * q) * np.abs(s), lerp(L[:, 1], Hm[:, 1], q ** 1.7) - .035 * np.sign(k) * np.sin(np.pi * q) * np.abs(k)], 1), .090)
    qs = np.array([0, .07, .16, .26, .36, .46, .56, .66, .76, .86, .955, 1.]); B = np.array([at(q) for q in qs]); du = np.gradient(B, axis=1); du[:, 0] = du[:, -1] = (B[:, 1] - B[:, -2]) / 2; N = np.cross(np.gradient(B, axis=0), du); N /= np.linalg.norm(N, axis=2, keepdims=True); N *= np.sign((N * (B - A3(0, .6, 0))).sum(-1).mean())
    u = w_ * (CW - 1e-6); v = CV - CA(ph)[None] * (1 - qs[:, None]); rl = np.array([p.rel(u, w) for w in v]) - MED(p); env = np.interp(qs, [0, .1, .9, 1], [.5, 1, 1, .7])[:, None]; O = B + N * (rl * env)[..., None] * 1.0; O[:, -1] = O[:, 0]
    X = p.uv(u, 0)[0]; Yv = lambda w: p.uv(0, w)[1]; G, W = [], []          # inside of the neck
    for r_, dy, dv in ((.722, -.30, 13), (.728, -.13, 8), (.752, -.030, 3)): q = ell(r_, r_, 1.); G.append(np.stack([q[:, 0], np.minimum(top + dy, 1.02 if dy < -.2 else 9), q[:, 1]], 1)); W.append(np.maximum(v[0] - dv, .4))
    M.grid(np.array(G + list(O)), X, np.array([Yv(w) for w in W] + [Yv(w) for w in v]), flip=False); l = P['lin']; ul = l.uv(15 + 12 * np.sin(np.linspace(0, 4 * np.pi, n)), 0)[0]
    I = O - N * .034; body = np.clip(I[11], [-1.012, -9, -.56], [1.012, 1.0, .56]); M.grid(np.array([O[11], I[11], lerp(I[11], body, .35), lerp(I[11], body, .7), body]), ul, l.uv(0, np.array([2, 4, 10, 18, 27]))[1], flip=False); return fixout(M).finish(62)
def fixout(M):
    """the outside must look away from the neck roll; the closing wall underneath goes on from the hem in the same order, so it turns along with it"""
    V_ = np.vstack(M.v); a, b, c_ = (V_[M.f[0][:, q]] for q in range(3)); m = (a + b + c_) / 3; n = np.cross(b - a, c_ - a); r = np.hypot(m[:, 0], m[:, 2]); out = m - np.stack([m[:, 0] / r * .76, 0 * r + .75, m[:, 2] / r * .76], 1)
    if (n * out).sum() < 0: M.f = [f[:, ::-1] for f in M.f]
    return M
# ---------------------------------------------------------------- waist cloth, hip cloth, hanging end
bl_ = lambda t: np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2)
WSP = [(WT, .080), (WT - .014, .108), (-.10, .120), (-.26, .124), (WB + .014, .118), (WB, .098)]
TW = [.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.65, 5.35, 5.97, 6.02]
def dunewaist():
    M = Mesh('DuneWaist', 'Torso'); sheet(M, P['wst'], 1, .5, TW, [WT, WT - .014, -.09, -.18, -.27, WB + .014, WB], lambda t, y: pk(WSP, y) + .014 * bl_(t), WT, gain=1., tuck=(1, 1)); return M.finish(56)
def drape_off(t, f): return np.interp(f, [0, .2, 1], [.086, .100, .128]) + .010 * bl_(t)
def dunedrape():
    M = Mesh('DuneDrape', 'Torso'); p = P['hip']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.28, 2.52, 2.75, 2.97, 3.03, 3.5, 3.97, 4.03, 4.33, 4.67, 5.0, 5.33, 5.67, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [0, .16, .34, .52, .70, .87, .975, 1.], lambda t, f: drape_off(t, np.mean(f)), HC, gain=lambda f: float(np.interp(f, [0, .1, 1], [.2, 1, 1])), th=.032, line=4, yf=lambda t, f: lerp(HC, HEM_(t), f), lp=P['lin'], tuck=(1, 0))
    T = np.array(T); y = lerp(HC, HEM_(T), .985); a, b = outline(T, 1, .5, drape_off(T, 1.) - .028), outline(T, 1, .5, 0 * T + .012); l = P['lin']; face(M, [np.stack([a[0], y, a[1]], 1), np.stack([b[0], y + .01, b[1]], 1)], l.uv(15 + 12 * np.sin(np.linspace(0, 9, len(T))), 0)[0], l.uv(0, np.array([6, 24]))[1], (0, -1, 0))          # closed behind the hem: no light between hip cloth and trousers
    z = -(.5 + .125); q = P['knot']; pillow(M, q, A3(KN[0], KN[1] + .015, z + .02), (.70, .24, .15), rot_z(-3), (8, 4), .8, edge=.35); pillow(M, q, A3(KN[0] - .02, KN[1] + .005, z - .02), (.27, .29, .22), rot_z(9), (6, 6), .8, edge=.40); return M.finish(56)
YE, Y0E = -.38, -.46          # top of the hanging end (under the knot), its hinge
XO = [(-.38, -.900), (-.52, -.920), (-.80, -.950), (-1.05, -.990), (-1.4, -1.070), (-2.10, -1.130)]; XI = [(-.38, -.270), (-.52, -.250), (-.80, -.170), (-1.3, -.060), (-2.10, .020)]          # outer and inner edge: a third of the hips wide at the top, 1.1 at the hem
EHEM = lambda x: np.interp(x, [-1.13, .02], [-2.08, -1.50])          # slanted hem, the point on the outside just above the hem of the trousers
EO = [(YE, .150), (-.60, .195), (-1.0, .210), (-1.5, .262), (-1.8, .290), (-2.10, .315)]; UX = .08
def endedges(v):
    """edges of the painting (80 wide: u = 64 * (UX - x)) at height v, and the hem"""
    y = YE - v / 64; f = lambda q: (UX - np.interp(-y, [-a for a, _ in q], [b for _, b in q])) * 64; return f(XI), f(XO), lambda u: (YE - EHEM(UX - u / 64)) * 64
def duneend():
    """one broad panel, 8 columns by 12 rows: front, folded edge and back are one closed skin, both sides show the cloth itself"""
    M = Mesh('DuneEnd', 'Torso'); p = P['end']; F = np.r_[0, .055, np.linspace(.13, .985, 10), 1.]; k = np.array([0, .04, .18, .34, .50, .66, .82, .96, 1.]); G, X, Y, N = [], [], [], []
    for f in F:
        xo = lambda y: np.array([lerp(pk(XI, q), pk(XO, q), a) for q, a in zip(y, k)]); x = xo(np.full(len(k), YE)); y = np.full(len(k), YE)
        for _ in range(6): y = lerp(YE, EHEM(x), f); x = xo(y)
        u, v = (UX - x) * 64, (YE - y) * 64; o = np.array([pk(EO, q) for q in y]); fold = .028 * np.sin(k * 3.0 * np.pi + 1.2) * S01(f * 1.8) - .012 * (np.abs(k - .5) > .45); G.append(np.stack([x, y, -(.5 + o + fold + (p.rel(u, v) - MED(p)) * .7 * S01(f * 6))], 1)); a, b = p.uv(u, v); X.append(a); Y.append(b)
    G, X, Y = map(np.array, (G, X, Y)); I = G + [0, 0, .030]; face(M, G, X, Y, (0, 0, -1)); face(M, I, X, Y, (0, 0, 1)); e = 1.2 * p.c.k
    for a, d, w in ((0, 1, 1), (-1, -1, -1)): face(M, np.stack([G[:, a], I[:, a]], 1), np.stack([X[:, a], X[:, a] + e * w], 1), np.stack([Y[:, a], Y[:, a]], 1), (d, 0, 0))
    for a, d in ((0, 1), (-1, -1)): face(M, np.stack([G[a], I[a]]), np.stack([X[a], X[a]]), np.stack([Y[a], Y[a] + d * e]), (0, d, 0))
    return M.finish(56)
# ---------------------------------------------------------------- wide trousers
HA = np.radians([8, 20, 34, 50])
def duneshorthip():
    """as SandHip of 7: hips that run on under the hip joint as a round shell about the axis of the legs; the tops of the trouser legs lie just inside it"""
    M = Mesh('DuneShortHip', 'Torso'); p = P['shp']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]; an = lambda y: max(0., (-1.0 - y) / RH)
    off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), .040 - .024 * min(1., an(y) / .35), pk([(HT, .032), (-.70, .044), (-1.0, RH - .5)], y))
    def mod(Q, y, t):
        a = an(y)
        if a: Q = Q.copy(); Q[:, 1] = -1.0 - RH * np.sin(a); Q[:, 2] *= np.cos(a)
        return Q
    sheet(M, p, 1, .5, T, [HT, HT - .012, -.52, -.76, -1.0] + [-1.0 - RH * a for a in HA], off, HT, gain=lambda y: .35 * float(S01((y + 1.02) / .25)), tuck=(1, 0), yf=lambda t, y: np.full(len(t), -1.0 - RH * np.sin(an(y)) if y < -1 else y, float), mod=mod, ku=256 / 384)
    x, z = outline(np.array(T), 1, .5, np.full(len(T), .020)); e = np.stack([x, 0 * x - 1.016, z], 1); flat(M, [e, e * [.5, 1, .5], e * [.02, 1, .02]], p, (0, -1, 0)); return M.finish(56)
SHO = [(1.0, .026), (.92, .042), (.80, .056), (.55, .092), (.30, .128), (.05, .168), (.012, .182), (HEML + .012, .200), (HEML, .186)]
def duneshort(M):
    p, o_ = P['sho'], limb_off(SHO, .42); off = lambda t, y: o_(t, y) * np.interp(np.asarray(t, float) % 4, [0, 1.45, 1.97, 2.0, 2.03, 2.3, 2.97, 3.03, 3.55, 4], [1, 1, .28, .28, .6, 1, .6, .28, 1, 1]); G = limb2(M, p, LT2, [1.0, .92, .76, .56, .36, .17, .02, .0, HEML + .012, HEML], off, 1.0, gain=lambda y: .95 * float(S01((1.0 - y) / .16)), line=4, lp=P['lin'], th=.04); capring(M, p, G[0]); closing(M, LT2 + [4.02], .0, off)
B8 = dict(DuneTop=(dunetop, S), DuneSleeveL=(lambda: _limb(dunesleeve, 'DuneSleeveL', 'Arm', True, 58), S), DuneCowl=(dunecowl, S), DuneWaist=(dunewaist, S), DuneDrape=(dunedrape, S), DuneEnd=(duneend, S), DuneShortHip=(duneshorthip, S), **two(S, 'DuneShort', 'Leg', duneshort))
from draft import _limb
if __name__ == '__main__':
    ms = run('sand08', {S: (2048, 2048)}, [paint_v08], B8, [])
    import skirt_08; skirt_08.write(ms, S)
