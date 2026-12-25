"""Sand 10 in HD (10-hd.png): the rank vest of Sand (old id flak): longer sand vest with a small stand-up collar, three wooden toggles, two flap pockets, short flaps over the shoulders; dark brown long sleeves; dark brown trousers, gathered at the ankle, seam at the knee. One sheet, v10.
Parts: ToggleVest (body to the hinge at y -.62, collar, pockets, toggles, shoulder flaps), ToggleFront and ToggleBack (the lower .40 of the vest: moving strips, skirt_10.py), PlainSleeveR/L, SeamHip, SeamLegR/L. Worn with SandOpenSandalR/L + SandFootR/L (sand_shared.py).
Front and back strip meet in the middle of the side, where they stand still, so the vest stays one closed tube. Construction after sand_07hd.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
S, KV = 'v10', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
YJ, HEM = -.62, -1.02          # hinge, hem of the vest
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(-.55, .108), (YJ, .110), (-.82, .126), (HEM, .150)]; O_ = lambda y: pk(OQ, y)          # distance from the body in front and behind, from the waist down
SQ = [(1.0, .052), (.62, .062), (.40, .060), (.0, .046), (-.40, .052), (YJ, .064), (HEM, .092)]; SD = lambda y: pk(SQ, y)          # the same at the sides, beside the arms
DP = [(1.02, .118, .118), (.72, .138, .120), (.40, .146, .126), (.05, .136, .122), (-.25, .122, .116), (-.45, .112, .110), (-.62, .110, .110)]
APEX, WIDE = .58, .185; FX = lambda x: 96 - 64 * x; BX = lambda x: 288 + 64 * x          # neck opening; x on the body -> across the painting, front and back
TY = (.46, .06, -.34)          # toggles
EDGE = .80          # bound edges: the same cloth, a shade darker
# ---------------------------------------------------------------- paint
def calm(c, k=.12):
    """the coarse noise of the shared finish shows as clouds on a light colour: only the fine grain stays"""
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def bind(c, m, line=None):
    c.layer(m, CLO, 1.0, keep=.4, shadow=.6, sr=1.7); c.hem(m, 1.1, .7); c.shade(m, EDGE)
def cord2d(c, pts, w=.75, col='#463c38'):
    d, _, _ = c.dist(pts); m = sstep(w + .2, w - .15, np.abs(d)); c.layer(m, col, 1.0, tint=0, shadow=.7, sr=1.0); c.H += .5 * np.clip(1 - (d / w) ** 2, 0, 1)
def paint_v10():
    """across: u = 64 * (t - .5); 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(HEM); J, c = split('vst', S, [(18, 8), (1004, 8)], 384, H, KV, 10001); c.ripple(.08, 9, 6)
    for q in ((37, V(.34), 60, V(.20), 1.3), (155, V(.34), 132, V(.20), 1.3), (74, V(.44), 91, V(.47), .8), (118, V(.44), 101, V(.47), .8), (74, V(.02), 91, V(.06), .8), (118, V(.02), 101, V(.06), .8), (229, V(.36), 258, V(.20), 1.3), (347, V(.36), 318, V(.20), 1.3), (232, V(.08), 262, V(-.02), 1.2), (344, V(.08), 314, V(-.02), 1.2)): crease(c, *q, 2.8, .11)
    for x, y0, y1, d in ((56, -.66, HEM, 1), (134, -.64, HEM, -1)): c.fold((x, V(y0)), (x + d, V(y1)), bend=.03, w=2.9, amp=1.1, taper=(.12, .10))
    # yoke of the back, side seams
    m = c.rect(224, -4, 352, V(.62)); c.layer(m, CLO, 1.0, keep=1, shadow=.6, sr=2.0); c.hem(m, 1.1, .6); ink(c, [(224, V(.62)), (352, V(.62))], .5, .45); stitches(c, [(224, V(.62)), (352, V(.62))], (-1.7,))
    for x, d in ((192, 1), (.2, 1)): seamline(c, [(x, 0), (x, H)], (1.6 * d,), .5, .7, .4)
    # soft shadow under the shoulder flaps
    for a, b in ((FX(1.0), FX(.44)), (FX(-.44), FX(-1.0)), (BX(-1.0), BX(-.44)), (BX(.44), BX(1.0))): c.D *= 1 - .30 * sstep(a - 3, a + 1, c.x) * sstep(b + 3, b - 1, c.x) * sstep(V(.60), V(.70), c.y)
    for a, b in ((FX(.94), FX(.29)), (FX(-.29), FX(-.94))): c.D *= 1 - .34 * sstep(a - 3.5, a + 1.5, c.x) * sstep(b + 3.5, b - 1.5, c.x) * sstep(V(.02) - 1, V(.02) + 3, c.y) * sstep(V(-.61) + 5, V(-.61) - 1, c.y)          # and round the pockets
    # pockets on the back lie flat: painted only
    for s_ in (1, -1):
        a, b = BX(.32 * s_), BX(.91 * s_); a, b = min(a, b), max(a, b); y0, y1 = V(-.04), V(-.60)
        panel(c, [(a, y0), (b, y0), (b, y1 - 3), (b - 3, y1), (a + 3, y1), (a, y1 - 3)], 1.2, (1.6,)); panel(c, [(a - 1.2, y0 - 2), (b + 1.2, y0 - 2), (b + 1.2, y0 + 9.5), (b - 1.5, y0 + 12), (a + 1.5, y0 + 12), (a - 1.2, y0 + 9.5)], 1.3, (1.6,), shadow=.7); [rivet2d(c, x, y0 + 7.6, 1.0, '#7d7f7a') for x in (a + 9, b - 9)]
    # bound armholes, only as far as the arm hides the side
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): a = c.poly([(x - d, -4), (x + 3.6 * d, -4), (x + 3.6 * d, V(.34)), (x - d, V(.26))], .25); bind(c, a); ink(c, [(x + 3.6 * d, 0), (x + 3.6 * d, V(.34)), (x - d, V(.26))], .4, .34)
    # hem, bound front edges (one half over the other) and neck
    h = H - c.y; m = sstep(5.2, 4.8, h); bind(c, m); c.D *= 1 - .38 * np.exp(-((h - 5.2) / .45) ** 2); stitches(c, [(-2, H - 6.8), (386, H - 6.8)], (0,))
    ya, ed = V(APEX), lambda s_: [(96 + s_ * 64 * WIDE * float(S01((y - APEX) / (.98 - APEX))) ** .95, V(y)) for y in (1.02, .9, .8, .7, .62, APEX)]
    for s_ in (1, -1):
        e = ed(s_); q = e + [(96, H + 4), (96 + 4.4 * s_, H + 4), (96 + 4.4 * s_, ya + 2)] + [(x + 4.4 * s_, y + 1.0) for x, y in e[-2::-1]]; m = c.poly(q, .25); bind(c, m); o = [(x + 4.4 * s_, y + 1.0) for x, y in e[:-1]] + [(96 + 4.4 * s_, ya + 2), (96 + 4.4 * s_, H)]; ink(c, o, .45, .42)
    ink(c, [(96, ya), (96, H)], .55, .72); c.seam([(96, ya), (96, H)], .8, .5, False); m = c.poly([(95.8, V(-.84)), (96.2, V(-.84)), (97.6, H + 2), (94.4, H + 2)], .3); c.shade(m, .42)
    for y in TY:          # loops of cord on both halves, the wooden toggle itself is a shape
        v = V(y); [cord2d(c, [(96 + s_ * 3, v - 1.5), (96 + s_ * 11.5, v - 1.5), (96 + s_ * 13.3, v), (96 + s_ * 11.5, v + 1.5), (96 + s_ * 3, v + 1.5)]) for s_ in (1, -1)]
    calm(c); fine(J, 1.03, .97, celshade=.24, dirt=.015, wear=.35)
    # sleeves
    A, c = split('slv', S, [(18, 680), (690, 680)], 256, SV(YS), KV, 10002, 2.2); c.ripple(.32, 8, 6); e = SV(.02)
    for q in ((20, e - 8, 44, e + 2, 1.5), (74, e - 2, 98, e - 10, 1.5), (106, e + 4, 126, e - 4, 1.3), (140, e - 8, 160, e + 2, 1.3), (176, e + 2, 202, e - 7, 1.4), (214, e - 9, 240, e + 1, 1.5), (30, e + 14, 54, e + 7, 1.2), (190, e + 14, 216, e + 8, 1.2), (78, 14, 96, 30, 1.4), (214, 14, 200, 30, 1.4), (84, SV(-.52), 108, SV(-.58), 1.1), (228, SV(-.50), 206, SV(-.57), 1.1)): crease(c, *q, 2.6, .11)
    seamline(c, [(160, 0), (160, SV(YS))], (1.6,), .5, .7, .4); y = SV(YS) - 7; m = c.rect(-9, y, 270, y + 20); c.layer(m, CLO, .9, keep=.5, shadow=.6); c.hem(m, 1.1, .7); ink(c, [(-2, y), (258, y)], .5, .5); stitches(c, [(-2, y), (258, y)], (1.6,)); fine(A, 1.04, .95)
    # trouser legs: one seam at the knee, all round, no patches
    h = LV(YL); A, c = split('leg', S, [(18, 1262), (700, 1262)], 256, h, 5.0, 10003, 2.6); c.ripple(.32, 10, 7); k0 = LV(.32)
    for q in ((124, 6, 100, 18, 1.2), (196, 6, 222, 18, 1.2), (74, k0 + 15, 98, k0 + 8, 1.2), (118, k0 + 7, 98, k0 + 14, 1.0), (200, k0 - 8, 226, k0 - 3, 1.2), (246, k0 + 8, 222, k0 + 15, 1.2), (20, k0 + 10, 44, k0 + 17, 1.1), (18, k0 - 14, 42, k0 - 8, 1.0)): crease(c, *q, 2.6, .11)
    for x, y0, y1, d, a in ((78, 8, 34, -2, 1.2), (52, 12, 36, -2, 1.1), (238, 10, 34, 3, 1.2), (12, 12, 36, 2, 1.1)): c.fold((x, y0), (x + d, y1), bend=.03, w=2.8, amp=a, taper=(.12, .08))
    [seamline(c, [(x, 0), (x, h)], (1.6,)) for x in (32, 160)]; seamline(c, [(-2, k0), (258, k0)], (1.6, 3.1), .6, .8, .42)
    r = np.random.default_rng(10)
    for x, d in ((14, 9), (42, -8), (72, 8), (96, -9), (122, -7), (150, 9), (180, -8), (208, 8), (236, -7)): c.fold((x, h - 5), (x + d, h - r.uniform(17, 26)), w=2.7, amp=1.8, bend=.05 * np.sign(d), taper=(.42, .04))
    gather(c, h, 9, 38, 11, 1.3); fine(A, 1.04, .94)
    C, c = pnt('cuf', S, 1380, 1490, 128, 8, 5.0, 10004, False, 1.2); c.H += .7 * np.sin(np.pi * S01(c.y / 8)) ** .5; q = np.random.default_rng(3); [c.fold((x + q.uniform(-1, 1), -1), (x + q.uniform(-1.4, 1.4), 9), w=1.3, amp=1.1 * q.uniform(.6, 1.2), taper=(.3, .3)) for x in np.arange(2, 128, 5.2)]; stitches(c, [(-2, 1.8), (130, 1.8)], (0,)); fine(C, 1.03, .92, twill=.012)
    h = (HT + 1 + RH * np.sin(HA[-1])) * 64; X, c = pnt('shp', S, 18, 1745, 384, h, 3.9, 10005, True, 2.4); c.ripple(.28, 9, 6); m = c.rect(-9, -3, 393, 8); c.layer(m, CLO, 1.1, keep=.6, shadow=.65); c.hem(m, 1.1, .6); stitches(c, [(-2, 6.4), (386, 6.4)], (0,)); gather(c, 8, -12, 24, 71, .9)
    [seamline(c, [(x, 8), (x, h + 3)], (1.6,), .5, .7, .42) for x in (32, 128, 224, 320)]; [crease(c, *q, 1.3, 2.8, .10) for q in ((120, 30, 92, 44), (136, 30, 164, 44), (312, 30, 284, 44), (328, 30, 356, 44))]; fine(X, 1.03, .97, celshade=.24)
    # collar, shoulders, shoulder flaps, pockets, wood
    L, c = pnt('collar', S, 1380, 1290, 200, 27, 3.2, 10006, smooth=1.6); c.ripple(.30, 4, 9); c.H += 1.0 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); m = sstep(4.6, 4.2, e); bind(c, m); c.D *= 1 - .36 * np.exp(-((e - 4.6) / .45) ** 2); seamline(c, [(0, 23), (200, 23)], (-1.8,), .6); calm(c); fine(L, 1.06, .96)
    I, c = pnt('collarin', S, 1380, 1400, 200, 20, 3.2, 10007, smooth=2, col='#b4b0a8'); c.ripple(.5, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); calm(c); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 1900, 1070, 42, 60, 3.0, 10008, smooth=2); c.ripple(.3, 7, 6); calm(c); fine(T, 1.02, 1.02); lining(S, 1780, 1090, 10009, '#8f8b84')
    F, c = pnt('flp', S, 1370, 690, FW, FH, 4.2, 10010, smooth=1.8); c.ripple(.15, 8, 7); e = np.minimum(np.minimum(c.x, FW - c.x), np.minimum(c.y, FH - c.y)); m = sstep(4.4, 4.0, e); bind(c, m); c.D *= 1 - .36 * np.exp(-((e - 4.4) / .45) ** 2); inset(c, sstep(4.2, 4.6, e), 1.8); [crease(c, *q, 1.0, 2.8, .1) for q in ((10, 36, 30, 40), (10, 84, 30, 80))]; [rivet2d(c, FW - 11.5, y, 1.25, '#7d7f7a') for y in (11.5, FH - 11.5)]; calm(c); fine(F, 1.05, 1.05, celshade=.2, dirt=.015, wear=.35)
    K_, c = pnt('pkt', S, 1670, 690, 36, 34, 7, 10011, smooth=1.4); c.ripple(.15, 6, 5); c.H += .9 * np.sin(np.pi * S01(c.x / 36)) ** .6; e = np.minimum(np.minimum(c.x, 36 - c.x), 34 - c.y); q = (e > 0) * 1.; inset(c, np.where((c.y > 0) & (e > .2), 1., 0.), 2.4); [crease(c, *a, .9, 2.2, .1) for a in ((4, 29, 11, 23), (32, 29, 25, 23))]; c.D *= (1 - .36 * sstep(15.5, 12, c.y)) * (1 - .34 * sstep(1.9, .7, e)); calm(c); fine(K_, 1.03, .96, celshade=.2, dirt=.015, wear=.35)
    F, c = pnt('pfl', S, 1670, 960, 38, 13, 7, 10012, smooth=1.4); c.ripple(.15, 6, 4); e = np.minimum(np.minimum(c.x, 38 - c.x), 13 - c.y); m = sstep(2.4, 2.0, e); bind(c, m); ink(c, [(2.4, 0), (2.4, 10.6), (35.6, 10.6), (35.6, 0)], .4, .34); [rivet2d(c, x, 7.2, 1.0, '#7d7f7a') for x in (10, 28)]; calm(c); fine(F, 1.05, 1.01, celshade=.2, dirt=.015, wear=.35)
    W, c = pnt('wod', S, 1670, 1090, 7, 18, 8, 10013, smooth=.8, col='#7a6654', tint=0); c.H += .3 * c.noise(4, .5); m = c.rect(-1, 7.4, 9, 10.6); c.layer(m, '#463c38', .6, tint=0); W.done(rough=.68, dirt=.1)
# ---------------------------------------------------------------- vest
full = surf(DP, .040); low = lambda y: float(S01((-.36 - np.mean(y)) / .24)); GN = lambda y: .85 * float(S01((np.mean(y) - YJ) / .5))          # no relief at the join: there both edges are straight lines
bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), lerp(full(t, max(np.mean(y), -.6)), O_(y) + 0 * np.asarray(t, float), low(y)))
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 2.0])
def join(M):
    """vest and strips meet in one line: same points, same normals"""
    k = (O_(YJ - .12) - O_(YJ + .06)) / .18
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) < .004 and n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])]); M.N[i] = q / np.linalg.norm(q)
    return M
uf_ = lambda t: 64 * (np.asarray(t, float) - .5)
def togglevest():
    M = Mesh('ToggleVest', 'Torso'); p = P['vst']; ys = [1.02, .945, .86, .74, APEX, .42, .40, .20, 0, -.20, -.38, -.50, -.57, YJ]; vn = vneck(APEX, WIDE, .98); T = TF.copy(); T[-1] = 1.9999
    for at, w, e in ((lambda T: T, vn, 1), (lambda T: 4 - T, vn, 1), (lambda T: 3 + T, None, 0), (lambda T: 7 - T, None, 0)): sheet(M, p, 1, .5, T, ys, bs, TOP, lambda T_, y, at=at, w=w: at(w(T_, y) if w else T_), GN, .030, 2, tuck=(1, 0), ends=(0, e), uf=uf_, med=MED(p), lp=P['lin'])
    X = np.array([.190, .215, .38, .54, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat(((X - .19) / .824 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    collar10(M)
    for b in (0, 1): sheet(M, p, 1, .5, np.linspace(1.05, 2.95, 9) + 3 * b, [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: 0 * np.asarray(t, float) + O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.030, .016, .034, .050])), TOP, gain=0, uf=uf_)          # lip behind the top of each strip: no light through the join
    for s in (1, -1):
        x, y = s * .615, -.305; c_ = A3(*on(bs, x, y, -.010)); r = rot_y(-3 * s); pillow(M, P['pkt'], c_, (.60, .59, .125), r, (5, 4), 1.); pillow(M, P['pfl'], c_ + r @ A3(0, .195, -.072), (.63, .235, .098), r @ rot_x(-4), (5, 3), .8, edge=.8); shflap(M, s)
    for y in TY: z = on(bs, 0, y, .030)[2]; rod(M, P['wod'], (.120, y - .004, z), (-.120, y + .004, z), .045, 6, None, .22, 2)
    return join(M.finish(56))
def collar10(M, back=1.265, front=1.195, r0=(.590, .580), r1=(.675, .670), n=17, base=.97, th=.040, half=(156., 162.)):
    """collar7 of sand_07hd.py, higher and wider open: half = angle at the top and at the foot"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .10, .35, .65, 1.]); cu = np.linspace(2, 198, n); rl = lambda k: c.rel(cu, np.full(n, k * 27)) * .7 - MED(c) * .7; pa = lambda k: np.radians(np.linspace(-1, 1, n) * lerp(half[0], half[1], k))
    def ring_(k, d, dy=0): a = pa(k); top = back - (back - front) * ((1 - np.cos(a)) / 2) ** 1.6; return np.stack([np.sin(a) * (lerp(r1[0], r0[0], k ** .8) - d), lerp(top + dy, base - .07 * (1 + np.cos(a)) / 2, k), np.cos(a) * (lerp(r1[1], r0[1], k ** .8) - d)], 1)
    O = [ring_(k, -rl(k)) for k in q]; I = [ring_(k, th) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], ring_(0, th * .5, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
    for a, d in ((0, -1), (-1, 1)): w = pa(.5)[a]; face(M, np.stack([[o[a] for o in O], [i[a] for i in I]], 1), c.uv(np.array([2., 5.]) if a == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
FX0, FX1, FW, FH, FR, FA = .45, 1.20, 48, 116, .752, 72.          # shoulder flap: from and to (x), size of its painting, radius round the shoulder joint, half its angle
def shflap(M, s):
    """short flap over the shoulder. Beyond the body it follows a circle round the shoulder joint (y .5, z 0) that is just larger than the corners of the arm, so a swinging arm turns under it"""
    p, l = P['flp'], P['lin']; X = np.array([FX0, FX0 + .014, .60, .76, .90, 1.02, 1.12, FX1 - .014, FX1]); Q = np.r_[-1, -.985, np.linspace(-.84, .84, 9), .985, 1]; th = .036; G = np.zeros((len(X), len(Q), 3)); R_ = np.zeros(G.shape[:2])
    for i, x in enumerate(X):
        a = np.radians(FA - 9 * float(S01((abs(x - (FX0 + FX1) / 2) / ((FX1 - FX0) / 2) - .72) / .28)) ** 2) * Q; box = ((np.abs(np.cos(a)) / .556) ** 16 + (np.abs(np.sin(a)) / .634) ** 16) ** (-1 / 16) + .052; w = float(sstep(.50, 1.02, x)); r = lerp(box, np.maximum(box, FR), w) - .026 * float(sstep(1.04, 1.19, x))
        r = r + .7 * (p.rel(np.full(len(Q), (x - FX0) / (FX1 - FX0) * FW), (Q + 1) / 2 * FH) - MED(p)); r = r - th * ((i in (0, len(X) - 1)) | (np.abs(Q) > .99)) * (1 - .95 * (i == 0) * np.exp(-((np.abs(np.degrees(a)) - 46) / 13) ** 4)) + .022 * (i < 3) * np.exp(-((np.abs(np.degrees(a)) - 47) / 12) ** 2)          # the inner edge stays above the square corner of the vest
        G[i] = np.stack([0 * a + x * s, .5 + r * np.cos(a), r * np.sin(a)], 1); R_[i] = a
    U_, V_ = np.meshgrid((X - FX0) / (FX1 - FX0) * FW, (Q + 1) / 2 * FH, indexing='ij'); face(M, G, *p.uv(U_, V_), (0, 1, 0))
    e = G[-1]; a = R_[-1]; i_ = np.stack([e[:, 0] - .02 * s, .5 + .47 * np.cos(a), .47 * np.sin(a)], 1); u = 15 + 12 * np.sin(np.linspace(0, 5, len(Q))); face(M, [e, i_], l.uv(u, 0)[0], l.uv(0, np.array([4., 26.]))[1], (s, 0, 0))          # closed at the side: under the flap lies cloth, not air
    for j in (0, -1): e = G[4:, j]; a = R_[4:, j]; i_ = np.stack([e[:, 0], .5 + .47 * np.cos(a), .47 * np.sin(a)], 1); face(M, [e, i_], l.uv(np.linspace(4, 26, len(e)), 0)[0], l.uv(0, np.array([4., 26.]))[1], (0, -1, 0))
ST_ = np.array([.5, .75, .97, 1.03, 1.34, 1.70, 2.0, 2.30, 2.66, 2.97, 3.03, 3.25, 3.5]); PY = [YJ, -.67, -.72, -.79, -.86, -.94, HEM]
def strip(name, back):
    """lower edge of the vest, from the middle of one side to the other: 12 columns by 6 rows, closed skin with folded edge and darker inside. Bones: skirt_10.py"""
    M = Mesh(name, 'Torso'); p = P['vst']; off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), O_(y))
    sheet(M, p, 1, .5, ST_ + 3 * back, PY, off, TOP, None, lambda y: .5 * float(S01((YJ - np.mean(y)) / .30)), .030, 7, uf=uf_, med=MED(p), lp=P['lin']); return join(M.finish(56))
# ---------------------------------------------------------------- sleeves, trousers
YS = -.74; SV = lambda y: (1.0 - y) * 64; YL = -.37; LV = SV
TL = [.02, .5, .97, 1.03, 1.35, 1.68, 1.97, 2.03, 2.5, 2.97, 3.03, 3.35, 3.7, 3.97]
def cap10(M, p, r, at): flat(M, [r, r * [.90, 1, .90] + [0, .028, 0], r * [.002, 1, .002] + [0, .038, 0]], p, (0, 1, 0), 12, at)
def plainsleeve(M): G = sleeve2(M, P['slv'], [(1.0, .022), (.90, .040), (.60, .050), (.20, .052), (.0, .060), (-.20, .054), (-.50, .062), (-.66, .070), (-.72, .068), (YS, .058)], [1.006, .93, .78, .55, .32, .12, -.04, -.22, -.46, -.66, -.725, YS], T=TL, cap=False); cap10(M, P['slv'], G[0], (50, 17))
LO = [(1.0, .030), (.80, .046), (.50, .056), (.32, .060), (.10, .070), (-.06, .094), (-.18, .124), (-.27, .126), (-.33, .098), (YL, .060)]
def seamleg(M):
    G = limb2(M, P['leg'], TL, [1.004, .84, .58, .34, .30, .08, -.06, -.17, -.26, -.33, YL], limb_off(LO, .5), 1.0, gain=lambda y: .85 * float(S01((1.0 - y) / .10)), tuck=(0, 1)); cap10(M, P['leg'], G[0], (100, 30))
    q = [(-.345, .052), (-.360, .076), (-.415, .084), (-.465, .076), (-.480, .054)]; sheet(M, Half(P['cuf']), .5, .5, TL + [4.02], [a for a, _ in q], limb_off(q, .6), -.345, gain=.8, tuck=(1, 1), kv=8 / (.135 * 64))
HT, RH = -.42, .552; HA = np.radians([8, 20, 34, 50])          # as SandHip of 7: top of the trousers, radius of the round shell under the hip joint
def seamhip():
    M = Mesh('SeamHip', 'Torso'); p = P['shp']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]; an = lambda y: max(0., (-1.0 - y) / RH)
    off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), .046 - .030 * min(1., an(y) / .35), pk([(HT, .036), (-.70, .046), (-1.0, RH - .5)], y))
    def mod(Q, y, t):
        a = an(y)
        if a: Q = Q.copy(); Q[:, 1] = -1.0 - RH * np.sin(a); Q[:, 2] *= np.cos(a)
        return Q
    sheet(M, p, 1, .5, T, [HT, HT - .012, -.56, -.78, -1.0] + [-1.0 - RH * a for a in HA], off, HT, gain=lambda y: .40 * float(S01((y + 1.02) / .25)), tuck=(1, 0), yf=lambda t, y: np.full(len(t), -1.0 - RH * np.sin(an(y)) if y < -1 else y, float), mod=mod)
    x, z = outline(np.array(T), 1, .5, np.full(len(T), .020)); e = np.stack([x, 0 * x - 1.016, z], 1); flat(M, [e, e * [.5, 1, .5], e * [.02, 1, .02]], p, (0, -1, 0)); return M.finish(56)
B10 = dict(ToggleVest=(togglevest, S), ToggleFront=(lambda: strip('ToggleFront', 0), S), ToggleBack=(lambda: strip('ToggleBack', 1), S), **two(S, 'PlainSleeve', 'Arm', plainsleeve), SeamHip=(seamhip, S), **two(S, 'SeamLeg', 'Leg', seamleg))
if __name__ == '__main__':
    ms = run('sand10', {S: (2048, 2048)}, [paint_v10], B10, [])
    import skirt_10; skirt_10.write(ms, S)
