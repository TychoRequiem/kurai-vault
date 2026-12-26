"""Mist 14 in HD (14-hd.png): short teal kimono jacket with a broad linen collar band and wide sleeves to just below the elbow; broad dark waist band with a thin linen cord; grey wrap skirt to above the knee, split in front (overlapping) and behind; dark tight shorts. Everything for everyone. One sheet: v14 (free: the strip below y 1870, for the accessories).
Parts: TealWrap (jacket with its linen band), TealSleeveR/L, KnotBand (waist band with cord, knot and two short ends; belongs to the jacket, it covers the place where jacket and skirt end), FogWrapTop (still top of the skirt), FogWrapFront and FogWrapBack (each two loose halves, moved by bones: skirt_14.py, the grid of Sand 9), TightHip, TightShortR/L.
Drawn: mist14_pants (shorts, skin from the knee down), sand49_shirt in linen under the neck opening. Reused: SandShinWrapR/L.
Linen is painted in its own colour (not dyed), so the light collar stays in every dye. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from scipy.interpolate import PchipInterpolator
S, KT = 'v14', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
LIN = '#c6c9cf'          # linen, measured in the light of the game
CUT = -.32          # lower edge of the jacket, under the waist band
APEX, WIDE = .50, .40; XV, WR = .80, -.14          # neck opening; where the upper collar band disappears under the waist band
BA, BZ = .02, -.47          # waist band
TS, YJ, YB = -.37, -.62, -1.66; VS = lambda y: (TS - y) * 64          # skirt: top (under the waist band), hinge, hem
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(TS, .046), (-.47, .066), (YJ, .098), (-.82, .114), (-1.0, .134), (-1.35, .184), (YB, .232)]; O_ = lambda y: pk(OQ, y)          # distance of the skirt from the body
OS = OQ[:3] + [(-.82, .126), (-1.0, .158), (-1.35, .232), (YB, .305)]; OT = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(OS, y), O_(y))          # wider at the sides
XE = PchipInterpolator([-2.0, YB, -1.30, -1.0, -.62, TS], [.44, .34, .19, 0., -.36, -.58])          # edge of the upper layer in front, x to the wearer's right: one line from the left hip over the slit to the hem
WL = [(YJ, 0.), (-.72, -.035), (-.96, -.035), (-1.02, 0.), (-1.08, .035), (-1.35, .165), (YB, .29)]; WK = [(YJ, .003), (-1.06, .003), (-1.14, .022), (YB, .215)]          # half openings: lower layer in front, back
W_ = lambda y, k: (max(0., float(XE(np.mean(y)))), pk(WL, y), pk(WK, y))[k]
HT, RH = -.42, .545; HA = np.radians([8, 20, 34, 50]); YL = .19          # shorts: top, round shell under the hip joint, hem on the leg
# ---------------------------------------------------------------- paint
def calm(c, k=.3):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def dash(c, d, q, m):
    """row of stitches where d = 0, along q"""
    g = np.exp(-(d / .36) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def dash_l(c, d, q):
    """stitches on light cloth: a little darker than the cloth"""
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)); c.H += .3 * g; c.D *= (1 - .20 * g) * (1 - .10 * np.exp(-(d / .8) ** 2))
def turned(c, e, w, q, m=1., st=1.6):
    """turned edge: e = distance from the edge, w = its width"""
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.0, keep=.6, shadow=.56, sr=1.8); c.D *= 1 - .40 * np.exp(-((e - w - .1) / .48) ** 2) * m; dash(c, e - w + st, q, m)
def soft(c, x, y0, y1, d, a, w=3.0):
    """long hanging fold, y in units"""
    q = S01((c.y - y0) / (y1 - y0)); g = np.sin(np.pi * q ** .75).clip(0) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def seam(c, pts, off=1.7, a=.46): seamline(c, pts, (off,) if off else None, .55, .85, a)
FIN = dict(celshade=.32, dirt=.015, wear=.45)
def linen(c): calm(c, .12)
def paint_jacket():
    """across: u = 64 * (t - .5); 32 / 160 = front corners, 96 = middle of the front, 288 = middle of the back; front u = 96 - 64 x"""
    H = V(CUT); J, c = split('top', S, [(18, 446), (1004, 446)], 384, H, KT, 1401); c.ripple(.10, 9, 6); r = np.random.default_rng(14); ys = V(BA)
    for q in ((37, V(.42), 60, V(.25), 1.5), (155, V(.44), 128, V(.27), 1.5), (156, V(.18), 128, V(.06), 1.2), (229, V(.46), 260, V(.29), 1.5), (347, V(.46), 316, V(.29), 1.5), (230, V(.18), 262, V(.09), .8), (346, V(.17), 314, V(.08), .8)): crease(c, *q, 3.0, .11)
    for x in np.linspace(6, 384, 20, endpoint=False) + r.uniform(-5, 5, 20): c.fold((x, ys + 4), (x + r.uniform(-4, 4), ys - r.uniform(6, 15)), w=2.4, amp=1.2 * r.uniform(.5, 1.2), taper=(.45, .04))          # held in by the waist band
    for x, d, l in ((52, 5, 16), (132, -5, 18), (246, 5, 20), (330, -5, 18)): m = c.poly([(x, ys + 3), (x + d - 2, ys - l), (x + d + 3, ys + 3)], .6); c.shade(m, .84)          # flat pointed shadow, as drawn
    for pts in ([(96 + 64 * .62, V(1.25)), (96 + 64 * .40, V(.95)), (96, V(APEX - .02)), (96 - 64 * XV, V(WR))], [(96 - 64 * .62, V(1.25)), (96 - 64 * .40, V(.95)), (96 - 64 * .16, V(.66))]): d, _, _ = c.dist(pts); c.D *= 1 - .30 * np.exp(-((np.abs(d) - 7.6) / 2.0) ** 2) * (np.abs(d) > 7)          # soft shadow beside the linen
    calm(c); fine(J, 1.05, .95, **FIN)
    L, c = pnt('lap', S, 18, 1516, 200, 15, 6.2, 1402, smooth=1.3, col=LIN, tint=0); c.ripple(.12, 4, 9); c.H += .7 * np.sin(np.pi * S01(c.y / 15)) ** .5; [dash_l(c, c.y - y, c.x) for y in (2.3, 12.7)]; [crease(c, x, 5, x + d, 10, .5, 1.5, .05) for x, d in ((38, 5), (92, -5), (140, 6), (176, -5))]; linen(c); fine(L, 1.02, .98, twill=.020, celshade=.12, dirt=.015, wear=.15)
    T, c = pnt('should', S, 1320, 936, 42, 60, 3.6, 1403, smooth=2); c.ripple(.2, 7, 6); calm(c); fine(T, 1.07, 1.07, **FIN); lining(S, 1320, 1180, 1404, '#77797a')
def dip14(t):
    """the hem of the sleeve hangs a little lower on the outside: 1 there, 0 towards the body"""
    t = np.asarray(t, float) % 4; return np.where(t < 1, 1., np.where(t < 2, 2 - t, np.where(t < 3, 0., t - 3)))
def paint_sleeve():
    """u = 64 t: 0-64 outside, 64-128 front, 128-192 inside, 192-256 back"""
    H = (1 - YS) * 64 + 3.4; A, c = split('slv', S, [(18, 936), (664, 936)], 256, H, KT, 1405, 2.4); c.ripple(.14, 9, 6)
    for q in ((72, 12, 94, 30, 1.4), (120, 12, 102, 32, 1.4), (200, 12, 220, 32, 1.4), (248, 12, 228, 30, 1.4), (14, 20, 34, 30, 1.0), (118, 40, 98, 52, 1.1), (202, 40, 222, 52, 1.1)): crease(c, *q, 2.8, .09)
    for x, y0, d, a in ((20, 30, -3, 1.7), (44, 38, 3, 1.6), (78, 34, -4, 1.8), (104, 42, 3, 1.6), (212, 42, -3, 1.6), (238, 34, 4, 1.8)): soft(c, x, y0, H + 16, d, a, 3.8)          # broad folds that open towards the hem
    for x, y0, d in ((88, 42, 1), (228, 42, -1), (32, 46, 1)): m = c.poly([(x, y0), (x + 6 * d, H + 4), (x - 2 * d, H + 4)], .6); c.shade(m, .82)
    seam(c, [(160, 0), (160, H)]); turned(c, (1 - YS + .05 * dip14(c.x / 64)) * 64 - c.y, 6.2, c.x); calm(c); fine(A, 1.06, .97, **FIN)
def paint_band():
    h = (BA - BZ) * 64; B, c = pnt('obi', S, 18, 1336, 384, h, KT, 1406, True, 1.9); c.ripple(.12, 4, 12); w = c.x / 384 * 2 * np.pi; r = np.random.default_rng(41)
    for x, y, d, e, a in ((70, 5, 34, 3, 1.0), (150, 8, -32, 2, .9), (64, 24, 30, -3, 1.0), (152, 25, -36, -2, .9), (238, 6, 40, 3, 1.0), (346, 9, -38, 2, .9), (250, 25, 36, -3, .9), (340, 24, -30, -3, 1.0), (8, 8, 20, 1, .8), (190, 23, 22, 2, .8)): crease(c, x, y, x + d, y + e, a, 1.9, .06)
    for y in (2.4, h - 2.4): dash(c, c.y - y, c.x * 382.2 / 384, 1.)
    c.D *= 1 - .26 * np.exp(-((np.abs(c.y - h * .5) - 2.3) / 1.0) ** 2) * (np.abs(c.y - h * .5) > 1.8); calm(c); fine(B, 1.10, .98, celshade=.26, dirt=.0, wear=.40)
    C, c = pnt('cord', S, 1490, 1110, 100, 8, 5, 1407, smooth=1., col=LIN, tint=0); c.H += 1.0 * np.sin(np.pi * S01(c.y / 8)) ** .7; q = ((c.x + c.y * .8) / 5.0) % 1; c.D *= 1 - .16 * np.exp(-((q - .5) / .16) ** 2); linen(c); fine(C, 1.02, .98, twill=0, celshade=0, wear=.15, dirt=.02)
    N, c = pnt('knot', S, 1490, 936, 24, 24, 6, 1408, smooth=1.4, col=LIN, tint=0); c.H += 1.4 * np.sin(np.pi * S01(c.x / 24)) + 1.0 * np.sin(np.pi * S01(c.y / 24))
    for x0, x1 in ((3, 17), (9, 23)): d, _, _ = c.dist([(x0, 25), (x1, -1)]); c.H -= .8 * np.exp(-(d / .7) ** 2); c.D *= 1 - .40 * np.exp(-(d / .8) ** 2)
    linen(c); fine(N, 1.02, .94, twill=0, celshade=.2, wear=.15, dirt=.02)
def paint_skirt():
    """front strip 0..192 (u = 96 - 64 x), back strip 192..384, middles 96 and 288"""
    H = VS(YB); J, c = split('skr', S, [(18, 8), (1004, 8)], 384, H, KT, 1411); c.ripple(.10, 9, 6); y_ = TS - c.y / 64; fr = (c.x < 192) * 1.
    for x, y0, y1, d, a in ((18, -.60, -1.6, -3, 1.3), (44, -.55, -1.75, -5, 1.6), (150, -.60, -1.75, 5, 1.5), (174, -.62, -1.7, 3, 1.3), (212, -.60, -1.7, -3, 1.3), (242, -.55, -1.75, -5, 1.6), (266, -.7, -1.6, -2, 1.1), (310, -.7, -1.6, 2, 1.1), (334, -.55, -1.75, 5, 1.6), (364, -.60, -1.7, 3, 1.3)): soft(c, x, VS(y0), VS(y1), d, a, 3.3)
    for x, y0, d in ((34, -.95, -1), (160, -1.0, 1), (250, -1.0, -1), (326, -1.0, 1)): m = c.poly([(x, VS(y0)), (x + 7 * d, H + 4), (x - 2 * d, H + 4)], .6); c.shade(m, .85)
    # front: the wearer's right side lies on top. Its edge is one line: painted on the left half down to the slit, then the real edge
    ex = 96 - 64 * XE(y_); sl = np.gradient(ex, axis=0) / np.gradient(c.y, axis=0); n = np.sqrt(1 + sl ** 2); e = (ex - c.x) / n; on_ = fr * sstep(-.25, .25, e); c.layer(on_ * sstep(24, 40, c.x), CLO, 1.4, keep=.35, shadow=.72, sr=2.4); turned(c, e, 5.6, c.y * 1.15, on_); c.D *= 1 - .50 * np.exp(-((e + .3) / .55) ** 2) * fr * sstep(VS(-1.02), VS(-.98), c.y)
    for k, a, y0 in ((12, 1.2, -.47), (21, .9, -.47)):          # folds that run along the edge, from the tie at the hip
        z = e - k - 5 * S01((c.y - VS(y0)) / 60); g = np.sin(np.pi * S01((c.y - VS(y0)) / (H - VS(y0) - 8)) ** .7) ** 1.2; c.H += a * g * fr * np.exp(-(z / 2.4) ** 2); c.D *= 1 - .20 * g * fr * np.exp(-((z + 2.6) / 1.3) ** 2)
    x = c.x - 96 - 64 * np.interp(-y_, [-a for a, _ in WL], [b for _, b in WL]); on2 = fr * sstep(-.2, .2, x) * sstep(VS(-.98), VS(-1.02), c.y); turned(c, x, 5.2, c.y, on2)          # edge of the lower layer
    x = np.abs(c.x - 288) - 64 * np.interp(-y_, [-a for a, _ in WK], [b for _, b in WK]); lo = sstep(VS(-1.03), VS(-1.09), c.y) * (1 - fr); turned(c, x, 5.2, c.y, lo); up = (1 - fr) * (1 - lo); c.D *= 1 - .46 * np.exp(-((c.x - 288) / .55) ** 2) * up; c.H -= .8 * np.exp(-((c.x - 288) / .6) ** 2) * up; dash(c, c.x - 289.8, c.y, up)
    q = c.x % 192; s = np.minimum(q, 192 - q); dash(c, s - 4.0, c.y, sstep(VS(YJ) + 1, VS(YJ) + 5, c.y)); turned(c, H - c.y, 6.2, c.x); calm(c); fine(J, 1.04, .97, celshade=.30, dirt=.015, wear=.42)
def paint_short():
    """close cloth: hardly a fold. Hip u = 64 t: front u = 128 - 64 x"""
    h = (HT + 1 + RH * np.sin(HA[-1])) * 64; X, c = pnt('hip', S, 1060, 1640, 384, h, 2.5, 1412, True, 2.0); c.ripple(.12, 9, 6); m = c.rect(-9, -3, 393, 6.4); c.layer(m, CLO, 1.0, keep=.6, shadow=.6); c.hem(m, 1.0, .6); dash(c, c.y - 4.8, c.x * 382.2 / 384, 1.); [seam(c, [(x, 7), (x, h + 3)]) for x in (128, 320)]; [crease(c, *q, 1.0, 2.6, .1) for q in ((122, 34, 96, 44), (134, 34, 160, 44), (314, 34, 288, 44), (326, 34, 352, 44))]; calm(c); fine(X, 1.08, 1.04, celshade=.22, dirt=0, wear=.35)
    H = (1 - YL) * 64; A, c = pnt('sho', S, 18, 1640, 256, H, 4.0, 1413, True, 2.2); c.ripple(.12, 9, 6)
    for q in ((122, 6, 100, 16, 1.0), (198, 6, 220, 16, 1.0), (74, 34, 96, 40, .8), (120, 28, 104, 36, .8), (206, 30, 226, 38, .8), (20, 26, 40, 33, .7)): crease(c, *q, 2.4, .08)
    seam(c, [(32, 0), (32, H)]); seam(c, [(160, 0), (160, H)]); turned(c, H - c.y, 5.0, c.x * 253.5 / 256); calm(c); fine(A, 1.04, 1.0, celshade=.22, dirt=0, wear=.35)
def paint_v14(): paint_skirt(); paint_jacket(); paint_sleeve(); paint_band(); paint_short()
# ---------------------------------------------------------------- jacket
DP = [(1.02, .112, .140), (.72, .126, .122), (.42, .130, .108), (.22, .134, .118), (.12, .128, .116), (.05, .098, .092), (-.02, .056, .056), (CUT, .044, .044)]          # it hangs over the waist band a little
full = surf(DP, .042); bs = arm_side(full); TF = np.array([.5, .97, 1.03, 1.15, 1.31, 1.48, 1.66, 1.84, 1.9999])
def shoulders(M, s_, x0, f_, b_):
    X = np.array([x0, x0 + .016, .50, .62, .75, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .007, .010, .008, .002, -.008, -.036]); W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): a = .5 + f_(min(x, .97)); z = .5 + b_(min(x, .97)); G.append([((x - .09 * (x < x0 + .02) * (i > 3)) * q, y + (h if 0 < i < 6 else min(h, 0) * .4), v) for i, (y, v) in enumerate(((.975, -a + .050), (1.016, -a + .020), (1.030, -a + .075), (1.038, 0), (1.030, z - .075), (1.016, z - .020), (.975, z - .050)))])
        u, v = s_.uv(np.repeat(((X - x0) / (1.014 - x0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), u, v, (0, 1, 0))
def collarband(M, s_, x1, y1, wd, up, th):
    """linen band (that of Sand 49, broader): stands behind the neck, lies down over the shoulder and runs across the front. s_ +1 = the wearer's right"""
    f = lambda y: lerp(s_ * .40, x1, np.clip((.95 - y) / (.95 - y1), 0, 1) ** .96); ys = np.linspace(.86, y1, 9)
    pts = [(-s_ * .05, 1.105, .604), (s_ * .24, 1.105, .588), (s_ * .470, 1.100, .450), (s_ * .628, 1.095, .15), (s_ * .628, 1.095, -.14), (s_ * .565, 1.130, -.40), (s_ * .510, 1.135, -.665), (s_ * .460, .970, -.690)] + [on(bs, f(y), y, up(y)) for y in ys]
    nr = [(0, .08, 1), (s_ * .35, .08, .93), (s_ * .72, .10, .66), (s_ * .95, .26, .1), (s_ * .75, .60, -.28), (s_ * .25, .82, -.52), (s_ * .10, .55, -.83), (0, .16, -.98)] + [(0, .06, -1)] * len(ys); return strip3(M, 'lap', pts, nr, [wd * .92, wd, wd, wd], th)
def tealwrap():
    # the halves of the back overlap .002 in the middle (mist-set9): ending at 1.9999 left a hairline, the linen shirt showed from straight behind
    M = Mesh('TealWrap', 'Torso'); p = P['top']; ys = [1.02, .90, .76, .63, APEX, .36, .22, .12, .05, -.02, -.14, CUT]; vn = vneck(APEX, WIDE)
    for at, w in ((lambda T: T, vn), (lambda T: 4 - T, vn), (lambda T: 3 + np.where(T > 1.99, 2.001, T), None), (lambda T: 7 - np.where(T > 1.99, 2.001, T), None)): sheet(M, p, 1, .5, TF, ys, bs, TOP, lambda T_, y, at=at, w=w: at(w(T_, y) if w else T_), .85, .034, tuck=(1, 0), uf=lambda t: 64 * (np.asarray(t, float) - .5), med=MED(p), mod=neckmod(1.0, 1.03, .36))
    shoulders(M, P['should'], .36, lambda x: float(bs(np.array([2 - x]), 1.0)[0]), lambda x: float(bs(np.array([5 + x]), 1.0)[0])); collarband(M, 1, .075, APEX + .02, .235, lambda y: .016, .026); collarband(M, -1, XV, WR, .235, lambda y: float(np.interp(y, [WR, -.015, .045, .12], [-.01, -.022, .016, .036])), .030); return M.finish(52)
def closed(M, p, r): flat(M, [r, r * [.90, 1, .90] + [0, .030, 0], r * [0, 1, 0] + [0, .042, 0]], p, (0, 1, 0))          # to the very middle
YS = -.18; LO = [(1.0, .034), (.86, .056), (.55, .090), (.20, .146), (YS, .240)]; LF = [(1.0, .034), (.86, .058), (.55, .084), (.20, .128), (YS, .196)]; LI = [(1.0, .012), (.55, .024), (YS, .046)]          # distance from the arm: outside, front and back, inside
def slvoff(t, y):
    t = np.asarray(t, float) % 4; f = np.floor(t).astype(int); e = np.abs(t - f - .5) * 2; r = 1.04 - .26 * e ** 3; k = np.where(f == 1, t - f, np.where(f == 3, 1 - t + f, 0.)); return np.choose(f, [pk(LO, y), pk(LF, y), pk(LI, y), pk(LF, y)]) * r * (1 - .45 * S01((k - .45) / .55) ** 1.5 * float(S01((.75 - np.mean(y)) / .6))) + .012 * (f == 2) * float(S01((np.mean(y) - .2) / .3))          # narrower towards the body, so it passes the hip
TLS = [.02, .33, .66, .97, 1.03, 1.35, 1.68, 1.97, 2.03, 2.5, 2.97, 3.03, 3.32, 3.65, 3.97]
def tealsleeve(M):
    p = P['slv']; dip = lambda t, y: y - .050 * dip14(t) * float(S01((.3 - np.mean(y)) / .45))          # hem a little lower on the outside
    G = limb2(M, p, TLS, [1.0, .92, .78, .56, .36, .18, .02, -.10, YS + .012, YS], slvoff, 1.0, yf=dip, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=7, th=.034, lp=P['lin']); closed(M, p, G[0])
# ---------------------------------------------------------------- waist band
WPR = [(BA, .080), (BA - .018, .108), (-.10, .120), (-.225, .118), (-.36, .124), (BZ + .018, .120), (BZ, .092)]
WO = lambda t, y: pk(WPR, y) - .050 * side6(np.asarray(t, float) % 6) + .014 * np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2)
def knotband():
    M = Mesh('KnotBand', 'Torso'); p = P['obi']; T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [BA, BA - .018, -.10, -.225, -.36, BZ + .018, BZ], WO, BA, gain=.9, tuck=(1, 1), med=MED(p)); yc = -.225
    sheet(M, P['cord'], 1, .5, T, [yc + .031, yc + .025, yc, yc - .025, yc - .031], lambda t, y: WO(t, yc) + float(np.interp(abs(y - yc), [0, .025, .031], [.044, .036, .010])), yc + .031, gain=0, kv=8 / (.062 * 64), uf=lambda t: np.abs((64 * np.asarray(t, float) / 100 + 1) % 2 - 1) * 98 + 1)          # the cord: on the columns of the band, so it lies on it round the corners
    at = lambda x, y, u: (x, y, -.5 - float(WO(np.array([2 - x]), max(y, BZ + .02))[0]) - u); xk = -.66
    for dx, x1, y1, w in ((-.030, -.055, -.565, .062), (.030, .045, -.590, .062)): strip3(M, 'cord', [at(xk + dx + (x1 - dx) * q, yc - .02 + (y1 - yc) * q, .012) for q in np.linspace(0, 1, 4)], [(0, 0, -1)] * 4, w, .022, sub=0)          # two short ends, above the hinge of the skirt
    strip3(M, 'cord', [at(xk - .02, yc + .01, .02), at(xk - .10, yc + .060, .034), at(xk - .165, yc + .035, .030), at(xk - .15, yc - .030, .020)], [(0, 0, -1)] * 4, .055, .022, sub=0)          # small loop beside the knot
    pillow(M, P['knot'], A3(*at(xk, yc, .012)), (.145, .125, .062), n=(4, 4), gain=.5, edge=.72); return M.finish(56)
# ---------------------------------------------------------------- skirt (as sand_09hd.py, shorter, the slit in front runs aslant)
uf9 = lambda t: 64 * (np.asarray(t, float) - .5)
def join(M):
    """top and panels meet in one line at y YJ: same points, same normals"""
    k, ks = ((pk(q, YJ - .12) - pk(q, YJ + .06)) / .18 for q in (OQ, OS)); o = O_(YJ) - .012
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004: continue
        if n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + o: q = np.array([0, k, np.sign(v[2])]); M.N[i] = q / np.linalg.norm(q)
        elif n[0] * v[0] > 0 and abs(n[0]) > .5 and abs(v[0]) > 1 + o: q = np.array([np.sign(v[0]), ks, 0]); M.N[i] = q / np.linalg.norm(q)
    return M
def fogwraptop():
    M = Mesh('FogWrapTop', 'Torso'); p = P['skr']; F = np.array([.5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5])
    for b in (0, 3):
        sheet(M, p, 1, .5, F + b, [TS, -.44, -.50, -.56, YJ], lambda t, y: 0 * np.asarray(t, float) + O_(y), TS, gain=lambda y: .5 * float(S01((np.mean(y) - YJ) / .06)), tuck=(1, 0), uf=uf9, med=MED(p))
        sheet(M, p, 1, .5, F + b, [YJ + .03, YJ - .02, YJ - .07, YJ - .12], lambda t, y: 0 * np.asarray(t, float) + O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .07, -YJ + .12], [.030, .018, .036, .050])), TS, gain=0, uf=uf9)          # a lip of the same cloth behind the hinge
    return join(M.finish(56))
PY = [YJ, -.70, -.79, -.88, -.98, -1.08, -1.20, -1.32, -1.44, -1.55, YB]; TH = np.array([.42, .70, .97, 1.03, 1.28, 1.53, 1.78, 2.0])          # rows; columns of one half, from its outer edge to the slit
def panel14(name, back):
    """front or back of the skirt: two loose halves, each closed all round. At the sides the front lies over the back"""
    M = Mesh(name, 'Torso'); p = P['skr']; b = 3 * back
    warp = lambda T, y, k: np.where(T > 1.031, 1.03 + (T - 1.03) * (2 - W_(y, k) - 1.03) / .97, T); off = lambda t, y: OT(t, y) - back * (.012 + .040 * float(S01((YJ - np.mean(y)) / .18))) * S01((.80 - np.minimum(np.asarray(t, float) - b, 4 - (np.asarray(t, float) - b))) / .2)
    def uf(t): s = np.asarray(t, float) - b; e = np.minimum(s, 4 - s); u = np.where(e < 1, np.interp(e, [.42, 1], [.4, 32]), 64 * (e - .5)); return 192 * back + np.where(s <= 2, u, 192 - u)
    kw = dict(gain=lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), th=.030, line=len(PY), ends=(1, 1), uf=uf, med=MED(p), lp=P['lin']); sheet(M, p, 1, .5, TH + b, PY, off, TS, lambda T, y: b + warp(T - b, y, 2 * back), **kw)
    sheet(M, p, 1, .5, b + 4 - TH[::-1], PY, off if back else lambda t, y: off(t, y) - .028 * S01((2.18 - np.asarray(t, float)) / .16) * float(S01((YJ - np.mean(y)) / .08)) * float(S01((np.mean(y) + 1.12) / .10)), TS, lambda T, y: b + 4 - warp(4 - (T - b), y, 1 + back), **kw); return join(M.finish(56))
# ---------------------------------------------------------------- shorts
def tighthip():
    """hips of the shorts, with a round shell under the hip joint (SandHip of 7, closer to the body)"""
    M = Mesh('TightHip', 'Torso'); p = P['hip']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]; an = lambda y: max(0., (-1.0 - y) / RH)
    off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), .032 - .018 * min(1., an(y) / .35), pk([(HT, .030), (-.70, .038), (-1.0, RH - .5)], y))
    def mod(Q, y, t):
        a = an(y)
        if a: Q = Q.copy(); Q[:, 1] = -1.0 - RH * np.sin(a); Q[:, 2] *= np.cos(a)
        return Q
    sheet(M, p, 1, .5, T, [HT, HT - .012, -.72, -1.0] + [-1.0 - RH * a for a in HA], off, HT, gain=lambda y: .35 * float(S01((y + 1.02) / .25)), tuck=(1, 0), yf=lambda t, y: np.full(len(t), -1.0 - RH * np.sin(an(y)) if y < -1 else y, float), mod=mod)
    x, z = outline(np.array(T), 1, .5, np.full(len(T), .016)); e = np.stack([x, 0 * x - 1.016, z], 1); flat(M, [e, e * [.5, 1, .5], e * [.02, 1, .02]], p, (0, -1, 0)); return M.finish(56)
def tightshort(M):
    p = P['sho']; T = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]; G = sheet(M, p, .5, .5, T, [1.0, .88, .66, .44, .28, YL + .010, YL], limb_off([(1.0, .024), (.86, .032), (.50, .044), (YL + .010, .054), (YL, .046)], .5), 1.0, gain=lambda y: .5 * float(S01((.95 - y) / .2)), line=3, th=.030, lp=P['lin']); closed(M, p, G[0])
B14 = dict(TealWrap=(tealwrap, S), **two(S, 'TealSleeve', 'Arm', tealsleeve), KnotBand=(knotband, S), FogWrapTop=(fogwraptop, S), FogWrapFront=(lambda: panel14('FogWrapFront', 0), S), FogWrapBack=(lambda: panel14('FogWrapBack', 1), S), TightHip=(tighthip, S), **two(S, 'TightShort', 'Leg', tightshort))
def pants14(t, l):
    """drawn shorts: they end above the edge of the 3D ones, below that skin"""
    k = t.rect(-9, 84, 400, 140); t.layer(k, '#dcdcdc', 0); k = l.rect(-9, -9, 270, (1 - YL - .05) * 64); l.layer(k, '#dcdcdc', 0); l.ripple(.3, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('mist14', None, pants14)
    ms = run('mist14', {S: (2048, 2048)}, [paint_v14], B14, [])
    import skirt_14; skirt_14.write(ms, S)
