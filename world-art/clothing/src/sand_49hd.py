"""Sand 49 in HD (49-hd.png): black sleeveless wrap top with a small collar, wound wine red sash, very wide long trousers. Everything for everyone. Sheet v49.
Parts: DuskTop (torso), DuskSash (torso), DuskHip (torso), DuskLegR/L: one skinned part per leg, joined to the LEG: the upper part is still, from leg y +.20 down it moves (bones: skirt_49.py).
Drawn: sand49_shirt (wine red under-top). Reused: LongWrapR/L (7, v07), SandOpenSandalR/L + SandFootR/L (sandshared), drawn trousers of 43.
Names: WrapTop, WideHip and WideShort are old parts. Leg and hip meet as in Sand 7: the hip runs on as a round shell about the axis of the legs, the top of the leg lies just inside it. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
import hd; from hd import *
S, KT = 'v49', 5.0; TOP = 1.02; V = lambda y: (TOP - y) * 64
TH = 1
def thr(c, g, col=None, a=.065):
    """thread a little lighter than the black: that is what makes the seams readable. It lets a trace of the dye go (6%); more turns it into white stitching on a dark dye"""
    g = np.clip(g, 0, 1); c.T = c.T * (1 - a * g); c.C = c.C * (1 - g[..., None] * A3(0, .05, .12))
hd.thread = thr
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
CUT = -.46          # lower edge of the top, under the sash
APEX, WIDE = .39, .40; XV, WR = .53, -.27          # neck opening; where the upper band disappears under the sash
SA, SZ = -.17, -.60          # sash
HT, OH = -.50, .092; RH = .5 + OH; HA = np.radians([8, 20, 34, 50])          # hip: top (under the sash), distance at the hip joint, round shell
YH, HEM = .20, -.455          # leg: hinge of the moving part, hem
# ---------------------------------------------------------------- paint
def calm(c, k=.45):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def soft(c, x, y0, y1, d, a, w=3.0):
    """long hanging fold, y in units"""
    q = S01((c.y - y0) / (y1 - y0)); g = np.sin(np.pi * q ** .75).clip(0) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def pleat(c, x, d, y0, y1, a, dx=0., end=.25):
    """pressed pleat: soft on one side (d), a sharp step on the other; fades out over the last part"""
    q = S01((c.y - y0) / (y1 - y0)); m = (c.y >= y0 - 1) * sstep(1.0, 1 - end, q); z = (c.x - x - dx * q) * d; c.H += a * m * np.where(z > 0, np.exp(-(z / 6.5) ** 2), np.exp(-(z / .9) ** 2)); c.D *= 1 - .42 * m * np.exp(-((z + 1.0) / .8) ** 2)
def dash(c, d, q, m):
    s = sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; g = np.exp(-(d / .36) ** 2) * s; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= 1 - .20 * z * (1 - g); thr(c, g)
def turned(c, e, w, q, m=1., st=1.6):
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.0, keep=.6, shadow=.55, sr=1.7); c.D *= 1 - .42 * np.exp(-((e - w - .1) / .5) ** 2) * m; dash(c, e - w + st, q, m)
def seam(c, pts, off=1.7, a=.55): seamline(c, pts, None, .55, .9, a); stitches(c, pts, (off,), col=TH)
FIN = dict(celshade=.26, dirt=.0, wear=.35)
def paint_top():
    """across: u = 64 * (t - .5); 32 / 160 = front corners, 96 = middle of the front, 288 = middle of the back; x to the wearer's right: front u = 96 - 64 x"""
    H = V(CUT); J, c = split('top', S, [(18, 8), (1004, 8)], 384, H, KT, 4901); c.ripple(.10, 9, 6); r = np.random.default_rng(49); ys = V(SA)
    for q in ((37, V(.40), 58, V(.26), 1.5), (155, V(.42), 128, V(.27), 1.5), (156, V(.12), 126, V(-.02), 1.4), (36, V(.10), 56, V(.0), 1.2), (229, V(.44), 258, V(.28), 1.5), (347, V(.44), 318, V(.28), 1.5), (230, V(.10), 262, V(-.02), 1.3), (346, V(.08), 314, V(-.04), 1.3)): crease(c, *q, 2.9, .11)
    for x in np.linspace(6, 384, 22, endpoint=False) + r.uniform(-4, 4, 22): c.fold((x, ys + 5), (x + r.uniform(-4, 4), ys - r.uniform(7, 17)), w=2.2, amp=1.2 * r.uniform(.5, 1.2), taper=(.45, .04))          # held in by the sash
    a, b = [(96 + 64 * .40, V(.95)), (96, V(.38)), (96 - 64 * XV, V(WR))], [(96 - 64 * .40, V(.95)), (96, V(APEX - .04))]          # soft shadow beside the bands
    for pts in (a, b): d, _, _ = c.dist(pts); c.D *= 1 - .30 * np.exp(-((np.abs(d) - 6.5) / 2.0) ** 2) * (np.abs(d) > 6)
    seam(c, [(288, 0), (288, H)])
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)):          # bound armholes, as far as the arm hides the side
        m = c.poly([(x - d, -4), (x + 3.6 * d, -4), (x + 3.6 * d, V(.34)), (x - d, V(.26))], .25); c.layer(m, CLO, .8, keep=.7, shadow=.5); c.hem(m, 1., .6); ink(c, [(x + 3.6 * d, 0), (x + 3.6 * d, V(.34)), (x - d, V(.26))], .45, .45); stitches(c, [(x + 2.2 * d, 0), (x + 2.2 * d, V(.36))], (0,), col=TH)
    calm(c); fine(J, 1.0, .90, **FIN)
    L, c = pnt('lap', S, 18, 1690, 200, 14, 6.2, 4902, smooth=1.3); c.ripple(.2, 3, 8); c.H += .7 * np.sin(np.pi * S01(c.y / 14)) ** .5; [stitches(c, [(0, y), (200, y)], (0,), col=TH) for y in (2.2, 11.8)]; calm(c); fine(L, 1.14, 1.08, celshade=.1, dirt=0, wear=.35)          # the band a touch lighter than the body
    T, c = pnt('should', S, 1700, 1180, 42, 60, 3.0, 4903, smooth=2); c.ripple(.2, 7, 6); stitches(c, [(39.2, 0), (39.2, 60)], (0,), col=TH); ink(c, [(37.4, 0), (37.4, 60)], .45, .4); calm(c); fine(T, 1.06, 1.06, **FIN); lining(S, 1880, 1180, 4904, '#8a8684')
def paint_sash():
    h = (SA - SZ) * 64; U_, c = pnt('sash', S, 18, 1480, 384, h, 5.1, 4905, True, 1.7); c.ripple(.16, 3, 12); w = c.x / 384 * 2 * np.pi; r = np.random.default_rng(7)
    for i, (y0, a, ph) in enumerate(((20.4, 1.1, .4), (13.2, 1.9, 2.0), (6.4, 1.3, 3.9), (-9, 0, 0))):          # three wide turns, each over the one below it
        yy = y0 + a * np.sin(w + ph) + .5 * np.sin(3 * w + ph * 2); m = sstep(-.25, .25, c.y - yy) * sstep(10.2, 9.8, c.y - yy) if i < 3 else sstep(6.6, 6.2, c.y - 1.6 * np.sin(w + 3.9)); c.layer(m, CLO, 1.1, keep=.35, shadow=.6, sr=1.7); c.hem(m, 1.1, .7); c.D *= 1 - .42 * np.exp(-((c.y - yy) / .42) ** 2) * (i < 3)
    for x0, y0, x1, y1, wd in ((64, 27, 214, 3, 4.6), (262, 1, 368, 27, 4.2)):          # one turn crosses in front, one at the back
        m = c.poly([(x0, y0 - wd), (x1, y1 - wd), (x1 + 5, y1 + wd), (x0 - 5, y0 + wd)], .3); c.layer(m, CLO, 1.9, keep=.2, shadow=.72, sr=2.1); c.hem(m, 1.3, .8); [ink(c, q, .45, .45) for q in ([(x0, y0 - wd), (x1, y1 - wd)], [(x0 - 5, y0 + wd), (x1 + 5, y1 + wd)])]
    for x in np.linspace(0, 384, 9, endpoint=False) + r.uniform(-9, 9, 9): y = r.uniform(4, h - 4); c.fold((x, y), (x + r.uniform(22, 42), y + r.uniform(-2.5, 2.5)), w=1.6, amp=.75, taper=(.2, .1))
    for y in (2.0, h - 2.0): stitches(c, [(-2, y), (386, y)], (0,), h=.2)
    calm(c, .3); fine(U_, 1.10, .92, celshade=.28, dirt=0, wear=.35)
PX = ((.32, 1.9), (.66, 1.7))          # pleats, x from the middle; they run on from the hip into the leg
def paint_hip():
    """u = 64 t: front u = 128 - 64 x, back u = 320 + 64 x"""
    h = (HT + 1 + RH * np.sin(HA[-1])) * 64; X, c = pnt('hip', S, 18, 1180, 384, h, 4.3, 4906, True, 2.2); c.ripple(.14, 9, 6)
    for x, a in PX:
        for s_ in (1, -1): pleat(c, 128 - 64 * x * s_, -s_, 0, h + 30, a); pleat(c, 320 + 64 * x * s_, s_, 0, h + 30, a)
    for x in (128, 320): seam(c, [(x, 0), (x, h + 3)])
    for x, o in ((128 - 57.6, 1.7), (128 + 57.6, -1.7), (320 - 57.6, 1.7), (320 + 57.6, -1.7)): seam(c, [(x, 0), (x, h + 3)], o)
    calm(c); fine(X, 1.13, 1.13, **FIN)
def paint_leg():
    """u = 64 t: 0-64 outside, 64-128 front (64 = outer corner), 128-192 inside, 192-256 back"""
    H = (1 - HEM) * 64; A, c = split('leg', S, [(18, 530), (850, 530)], 256, H, 6.2, 4907, 2.6); c.ripple(.12, 9, 6)
    for x, a in PX: pleat(c, 128 - 64 * x, -1, -2, H * .72, a, 1.5, .6); pleat(c, 192 + 64 * x, 1, -2, H * .72, a, -1.5, .6)
    for x, y0, d, a, w in ((16, 26, -3, 2.0, 4.2), (43, 38, 3, 2.1, 4.0), (74, 46, -4, 2.4, 4.2), (95, 34, 2, 2.5, 4.4), (117, 50, 3, 2.0, 3.8), (160, 40, 0, 1.4, 4.0), (204, 50, -3, 2.0, 3.8), (226, 32, -2, 2.5, 4.4), (246, 46, 3, 2.3, 4.2)): soft(c, x, y0, H + 22, d, a, w)          # broad folds, deepest at the hem
    for x, y0, d in ((84, 62, 1), (107, 48, -1), (214, 54, 1), (238, 66, -1), (30, 60, 1)): m = c.poly([(x, y0), (x + 7 * d, H + 4), (x - 2.5 * d, H + 4)], .5); c.shade(m, .74)          # long flat shadow, as drawn
    for q in ((122, 6, 100, 20, 1.3), (198, 6, 222, 20, 1.3)): crease(c, *q, 2.5, .1)
    seam(c, [(70.4, 0), (70.4, H)]); seam(c, [(249.6, 0), (249.6, H)], -1.7); seam(c, [(160, 0), (160, H)])
    e = np.minimum(np.abs(c.x - 126), np.abs(c.x - 194)); on_ = (c.x < 160) * sstep(128 + 24, 128, c.x) + (c.x >= 160) * sstep(192 - 24, 192, c.x); on_ = np.clip(on_, 0, 1) * sstep(12, 40, c.y); c.D *= 1 - .30 * on_ * np.exp(-(e / 5.0) ** 2); [c.shade(c.poly(q, .35), .55) for q in ([(129, 14), (129, H + 4), (112, H + 4), (121, 48)], [(191, 14), (191, H + 4), (208, H + 4), (199, 48)])]; c.D *= 1 - .45 * sstep(127, 130, c.x) * sstep(193, 190, c.x) * sstep(8, 30, c.y)          # the inside of the legs lies in shadow: two legs, not a skirt
    turned(c, H - c.y, 6.4, c.x); calm(c); fine(A, 1.13, 1.08, **FIN)
def paint_v49(): paint_top(); paint_sash(); paint_hip(); paint_leg()
# ---------------------------------------------------------------- top
DP = [(1.02, .112, .134), (.72, .124, .124), (.42, .130, .110), (.10, .124, .106), (-.05, .124, .108), (-.15, .090, .084), (-.24, .056, .056), (CUT, .044, .044)]
full = surf(DP, .042); bs = arm_side(full)
TF = np.array([.5, .97, 1.03, 1.15, 1.31, 1.48, 1.66, 1.84, 1.9999])
def shoulders(M, s_, x0, f_, b_, dy=0.):
    X = np.array([x0, x0 + .016, .50, .62, .75, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .007, .010, .008, .002, -.008, -.036]); W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): a = .5 + f_(min(x, .97)); z = .5 + b_(min(x, .97)); G.append([((x - .09 * (x < x0 + .02) * (i > 3)) * q, y + dy + (h if 0 < i < 6 else min(h, 0) * .4), v) for i, (y, v) in enumerate(((.975, -a + .050), (1.016, -a + .020), (1.030, -a + .075), (1.038, 0), (1.030, z - .075), (1.016, z - .020), (.975, z - .050)))])
        u, v = s_.uv(np.repeat(((X - x0) / (1.014 - x0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), u, v, (0, 1, 0))
def band(M, s_, x1, y1, wd, up, th):
    """collar band: stands behind the neck, lies down over the shoulder and runs across the front. s_ +1 = the wearer's right"""
    f = lambda y: lerp(s_ * .40, x1, np.clip((.95 - y) / (.95 - y1), 0, 1) ** .96); ys = np.linspace(.86, y1, 8)
    pts = [(-s_ * .05, 1.075, .645), (s_ * .24, 1.075, .620), (s_ * .470, 1.075, .475), (s_ * .620, 1.075, .17), (s_ * .620, 1.070, -.13), (s_ * .53, 1.050, -.40), (s_ * .455, .975, -.610)] + [on(bs, f(y), y, up) for y in ys]
    nr = [(0, .08, 1), (s_ * .35, .08, .93), (s_ * .72, .10, .66), (s_ * .95, .26, .1), (s_ * .82, .48, -.35), (s_ * .45, .60, -.68), (s_ * .10, .28, -.95)] + [(0, .06, -1)] * len(ys); return strip3(M, 'lap', pts, nr, [wd * .95, wd, wd], th)
def dusktop():
    M = Mesh('DuskTop', 'Torso'); p = P['top']; ys = [1.02, .90, .75, .60, APEX, .28, .08, -.05, -.13, -.20, -.32, CUT]; vn = vneck(APEX, WIDE)
    for at, w in ((lambda T: T, vn), (lambda T: 4 - T, vn), (lambda T: 3 + T, None), (lambda T: 7 - T, None)): sheet(M, p, 1, .5, TF, ys, bs, TOP, lambda T_, y, at=at, w=w: at(w(T_, y) if w else T_), .85, .034, tuck=(1, 0), uf=lambda t: 64 * (np.asarray(t, float) - .5), med=MED(p), mod=neckmod(1.0, 1.0, .36))
    shoulders(M, P['should'], .36, lambda x: float(bs(np.array([2 - x]), 1.0)[0]), lambda x: float(bs(np.array([5 + x]), 1.0)[0])); band(M, 1, 0., APEX - .05, .20, -.004, .034); band(M, -1, XV, WR, .20, .004, .030); return M.finish(56)
WPR = [(SA, .076), (SA - .02, .112), (-.28, .130), (-.42, .134), (-.52, .128), (SZ + .02, .114), (SZ, .080)]
def dusksash():
    M = Mesh('DuskSash', 'Torso'); p = P['sash']; T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [SA, SA - .02, -.25, -.32, -.39, -.46, -.53, SZ + .02, SZ], lambda t, y: pk(WPR, y) - .018 * side6(np.asarray(t, float) % 6) + .014 * np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2), SA, gain=1., tuck=(1, 1)); return M.finish(56)
# ---------------------------------------------------------------- trousers
def duskhip():
    """hips of the trousers, with a round shell under the hip joint: no square edge and no gap in a step (as SandHip of 7, wider)"""
    M = Mesh('DuskHip', 'Torso'); p = P['hip']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]; an = lambda y: max(0., (-1.0 - y) / RH)
    off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk([(HT, .044), (-.75, .062), (-1.0, .066)], y) - .044 * min(1., an(y) / .35), pk([(HT, .050), (-.62, .066), (-.80, .082), (-1.0, OH)], y))
    def mod(Q, y, t):
        a = an(y)
        if a: Q = Q.copy(); Q[:, 1] = -1.0 - RH * np.sin(a); Q[:, 2] *= np.cos(a)
        return Q
    sheet(M, p, 1, .5, T, [HT, HT - .012, -.66, -.84, -1.0] + [-1.0 - RH * a for a in HA], off, HT, gain=lambda y: .8 * float(S01((y + 1.02) / .30)), tuck=(1, 0), yf=lambda t, y: np.full(len(t), -1.0 - RH * np.sin(an(y)) if y < -1 else y, float), mod=mod)
    x, z = outline(np.array(T), 1, .5, np.full(len(T), .020)); e = np.stack([x, 0 * x - 1.016, z], 1); flat(M, [e, e * [.5, 1, .5], e * [.02, 1, .02]], p, (0, -1, 0)); return M.finish(56)
LO = [(1.0, .048), (.86, .066), (.60, .104), (.30, .160), (0, .225), (HEM, .350)]          # distance from the leg: outside
LF = [(1.0, .085), (.86, .097), (.60, .122), (.30, .154), (0, .208), (HEM, .305)]          # front and back
LI = [(1.0, .012), (.60, .026), (0, .044), (HEM, .064)]          # inside
def legoff(t, y):
    """round in section: fuller in the middle of every side; in front and at the back it falls in towards the other leg, so two legs are seen and not one skirt"""
    t = np.asarray(t, float) % 4; f = np.floor(t).astype(int); q = t - f; e = np.abs(q - .5) * 2; r = 1 - .46 * e ** 2.6 * float(S01((1.0 - np.mean(y)) / .7)) - .10 * e ** 2.6
    k = np.where(f == 1, q, np.where(f == 3, 1 - q, 0.)); n = 1 - .80 * float(S01((.90 - np.mean(y)) / .8)) * S01((k - .35) / .65) ** 1.5; return np.choose(f, [pk(LO, y), pk(LF, y), pk(LI, y), pk(LF, y)]) * r * n
TLG = [.02, .26, .5, .74, .97, 1.03, 1.26, 1.5, 1.74, 1.97, 2.03, 2.5, 2.97, 3.03, 3.26, 3.5, 3.74, 3.97]
YL = [1.0, .86, .66, .43, YH, .085, -.03, -.15, -.265, -.38, HEM + .02, HEM]
def lift(t, y):
    """the hem rises a little towards the other leg: two bells instead of one straight edge"""
    t = np.asarray(t, float) % 4; f = np.floor(t).astype(int); q = t - f; k = np.choose(f, [0 * q, q, 0 * q + 1, 1 - q]); return y + .075 * S01((k - .35) / .65) ** 1.4 * float(S01((YH - np.mean(y)) / (YH - HEM)))
def leg(M):
    p = P['leg']; G = limb2(M, p, TLG, YL, legoff, 1.0, yf=lift, gain=lambda y: .35 + .75 * float(S01((.9 - y) / 1.0)) if y < .99 else 0., line=len(YL) - 4, th=.032, lp=P['lin']); capring(M, p, G[0])
    T = np.r_[np.array(TLG), 4.02]; x, z = outline(T % 4, .5, .5, np.maximum(legoff(T, YH) - .03, .012)); e = np.stack([x, 0 * x + YH + .004, z], 1); r = outline_in(e, .5, .5) * [.96, 1, .96]; L = P['lin']; face(M, [e, r], L.uv(np.linspace(3, 27, len(T)), 0)[0], L.uv(0, np.array([4, 12]))[1], (0, -1, 0))          # dark floor inside, at the hinge: nobody looks up into the leg
B49 = dict(DuskTop=(dusktop, S), DuskSash=(dusksash, S), DuskHip=(duskhip, S), **two(S, 'DuskLeg', 'Leg', leg))
def shirt49(t, l):
    """wine red under-top without sleeves; only its upper edge shows in the neck opening"""
    y = (1 - .78) * 64; f = t.rect(-9, y, 400, 140); s = t.rect(64, -9, 80, 140) + t.rect(176, -9, 192, 140) + t.rect(192, 6, 400, 140) + t.rect(-9, y, 64, 140); m = np.clip(f + s, 0, 1); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m); k = t.rect(80, y, 176, y + 3.4); t.layer(k, '#d6d6d6', 1, shadow=.35); t.hem(k, 1, .6)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('sand49', shirt49)
    ms = run('sand49', {S: (2048, 2048)}, [paint_v49], B49, [])
    import skirt_49; skirt_49.write(ms, S)
