"""Leaf 5 in HD (5-hd.png): wrapped vest over a tee, bloused trousers, leather bracers. Sheets: s5 (vest, tee sleeves), l5 (trousers, bracers). Feet = l4.
Parts: StrapVest, TeeSleeveR/L, BloomR/L, BloomHip, BracerR/L. Drawn: leaf5_shirt, leaf5_pants. The strap, the holster and the head cloth are accessories."""
from hd import *
S, B, K5 = 's5', 'l5', 6.2
VY = lambda y: (1.02 - y) * 64; UX = lambda x: 128 - 64 * x
# the wearer's right half lies on top: its edge as (y, x); the slit: edge of the half below
EDGE = [(.83, .42), (.68, .22), (.52, .0), (.32, -.20), (.12, -.31), (-.10, -.375), (-.40, -.41), (-1.10, -.42)]
SLIT = [(1.1, .0), (-.46, .0), (-.60, -.36), (-.70, -.425), (-1.10, -.55)]
ipy = lambda q, y: float(np.interp(-y, [-a for a, _ in q], [b for _, b in q])); xr = lambda y: ipy(EDGE, y); xl = lambda y: ipy(SLIT, y)
def leatherish(c, seed):
    """grained hide that takes a tint"""
    c.ripple(.25, 9, 9); c.H += .035 * c.noise(1.1, 1.3); c.C = np.clip(c.C * (1 + (.05 * c.noise(8, 9) + .015 * c.noise(1.0, 1.2))[..., None]), 0, 1)
def buckle(M, c, w=.17, h=.19, rot=np.eye(3), d=.035):
    frame(M, P['metal'], A3(*c), w, h, .034, d, rot); r = np.asarray(rot); rod(M, P['metal'], tuple(A3(*c) + r @ A3(-w * .5, 0, -d * .8)), tuple(A3(*c) + r @ A3(w * .30, 0, -d * 1.0)), .010, 4, None, 0, 1)
def metal(s, x, y, seed, col='#b9b7b0'):
    Q = P['metal'] = Piece(s, x, y, 20, 20, 5, seed, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), col, 0, tint=0, metal=1); Q.done(dirt=.08, wear=.35, pad=10)
def paint_s5():
    V, c = split('vst', S, [(18, 8), (850, 8), (18, 858)], 384, 136, K5, 5101); c.ripple(.38, 8, 6); PALE = dict(col='#c9c6b2')
    e = [(UX(x), VY(y)) for y, x in EDGE]; e = [(UX(.37), -4)] + e + [(e[-1][0], 142)]
    # half below: shoulder seam, pull folds to the closing
    for x, y, x1, y1, a in ((186, 92, 158, 80, 1.9), (190, 74, 164, 72, 1.5), (188, 40, 170, 60, 1.7), (182, 108, 162, 100, 1.2)): crease(c, x, y, x1, y1, a, 2.4, .12)
    m = c.poly([(-2, -6)] + e + [(-2, 142)], .2); c.layer(m, CLO, 1.7, keep=.35, shadow=.85, sr=2.6); q = np.zeros_like(c.H) + m
    for y in np.arange(VY(.16), 132, 10.4):          # quilted rows on the half that lies on top
        k = m * sstep(31, 34, c.x); c.D *= 1 - .13 * np.exp(-((c.y - y) / 1.5) ** 2) * k; c.H -= .5 * np.exp(-((c.y - y) / 1.0) ** 2) * k; stitches(c, [(33, y), (170, y)], (0,), 2.4, 2.0, .34, k); c.H += .55 * np.sin(np.pi * np.clip((c.y - y) / 10.4, 0, 1)) * (c.y > y) * (c.y < y + 10.4) * k
    for x, y, x1, y1, a in ((68, 96, 92, 82, 1.9), (68, 76, 94, 74, 1.4), (70, 40, 88, 62, 1.8), (74, 50, 86, 78, 1.3), (128, 128, 146, 112, 1.0)): crease(c, x, y, x1, y1, a, 2.4, .12)
    for d, x in ((1, 64), (-1, 192)): seamline(c, [(x + 1 * d, 24), (x + 24 * d, 15), (x + 39 * d, 9)], (1.6,), .5, .7, .45)          # shoulder seams
    for x, d in ((256, 1), (384, -1)): crease(c, x + 4 * d, 84, x + 34 * d, 70, 2.0, 2.5, .1 * d); crease(c, x + 4 * d, 60, x + 24 * d, 66, 1.4, 2.3, .1 * d); crease(c, x + 8 * d, 104, x + 30 * d, 94, 1.5, 2.4)
    yk = VY(.60); b = c.rect(253, -4, 387, yk); c.layer(b, CLO, 1.1, keep=1, shadow=.7, sr=2.1); c.hem(b, 1.1, .6); ink(c, [(254, yk), (386, yk)], .6, .5); stitches(c, [(254, yk), (386, yk)], (-1.8,)); seamline(c, [(320, -2), (320, 140)], (1.6, -1.6), .5, .8, .45)
    for x in (32, 224): seamline(c, [(x, 0), (x, 140)], (1.6,))
    for x, d in ((64, 1), (192, -1), (256, 1), (384, -1)):          # bound armholes
        a = c.poly([(x - 1 * d, -4), (x + 6.5 * d, -4), (x + 6.5 * d, 26), (x + 4.5 * d, 40), (x - 1 * d, 52)], .2); c.layer(a, '#f4f2ea', .8, keep=.6, shadow=.5); c.hem(a, 1., .6); stitches(c, [(x + 5 * d, 0), (x + 5 * d, 26), (x + 3 * d, 40)], (0,))
    y = VY(-1.0); b = c.rect(-9, y, 393, 150); c.layer(b, CLO, .9, keep=.7, shadow=.55, sr=1.8); c.hem(b, 1.1, .6); ink(c, [(-2, y), (386, y)], .5, .5); stitches(c, [(-2, y), (386, y)], (1.6,)); fine(V, wear=.9)
    A, c = split('tee', S, [(850, 858), (850, 1284)], 256, 66, K5, 5102, 2.1); c.ripple(.35, 8, 5)
    for x, y, x1, y1 in ((20, 22, 42, 40), (76, 12, 92, 32), (108, 14, 118, 38), (130, 16, 152, 37), (166, 22, 188, 35), (200, 12, 214, 35), (236, 16, 247, 40), (54, 42, 76, 50), (140, 44, 160, 52), (212, 44, 232, 52)): crease(c, x, y, x1, y1, 1.8, 2.3, .12)
    seamline(c, [(-2, 5), (258, 5)], (1.6,)); y = 43.5; m = c.rect(-9, y, 270, 80); c.layer(m, CLO, .9, keep=.3, shadow=.65, sr=1.9); c.hem(m, 1.1, .7); ink(c, [(-2, y), (258, y)], .5, .5); stitches(c, [(-2, y), (258, y)], (1.6,)); fine(A)
    K_, c = pnt('pkt', S, 1712, 20, 34, 32, 8, 5103, smooth=1.7); c.ripple(.4, 6, 4); seamline(c, [(17, 0), (17, 32)], (1.5,), .5, .7, .4); stitches(c, [(1.8, 0), (1.8, 30), (32.2, 30), (32.2, 0)], (0,)); crease(c, 5, 27, 12, 17, 1.0, 1.9); crease(c, 29, 27, 23, 18, 1.0, 1.9); c.D *= 1 - .35 * sstep(13, 9, c.y); fine(K_, 1.03, .93, twill=.02)
    F, c = pnt('pfl', S, 1712, 300, 36, 13, 8, 5104, smooth=1.4); c.ripple(.3, 6, 4); e_ = np.minimum(np.minimum(c.x, 36 - c.x), 13 - c.y); m = sstep(1.6, 1.3, e_); c.layer(m, '#f4f2ea', .5, keep=1, shadow=.2); stitches(c, [(2.6, 0), (2.6, 10.4), (33.4, 10.4), (33.4, 0)], (0,)); fine(F, 1.07, 1.02, twill=.02)
    G, c = pnt('bnd', S, 18, 1742, 176, 9, 8, 5105, smooth=1., col='#f4f2ea'); c.ripple(.35, 2, 7); c.H += 1.0 * np.sin(np.pi * S01(c.y / 9)) ** .6; stitches(c, [(0, 2), (176, 2)], (0,)); stitches(c, [(0, 7), (176, 7)], (0,)); fine(G, 1.04, 1.0, twill=.015, wear=.9)
    T, c = pnt('should', S, 1712, 430, 42, 60, 6.0, 5106, smooth=2); c.ripple(.3, 7, 6); m = c.rect(35, -3, 46, 64); c.layer(m, '#f4f2ea', .8, shadow=.5); c.hem(m, 1, .6); stitches(c, [(37, 0), (37, 60)], (0,)); fine(T, 1.05, 1.05); metal(S, 1712, 820, 5107); lining(S, 1850, 820, 5108, '#6b6b6e')
VP = [(1.02, .080, .080), (.62, .124, .106), (.1, .128, .108), (-.45, .134, .122), (-.80, .150, .140), (-1.10, .172, .162)]
def strapvest():
    M = Mesh('StrapVest', 'Torso'); p = P['vst']; full = surf(VP, .045); bs = arm_side(full); ys = [1.02, .92, .83, .826, .68, .52, .32, .12, -.10, -.28, -.46, -.60, -.70, -.84, -.96, -1.08, -1.10]; ne = .42
    up = lambda t, y: .030 * S01((np.asarray(t) % 6 - 1.03) / .35) * S01((.86 - np.mean(y)) / .10); br = lambda t, y: bs(t, y) + up(t, y); kw = dict(top=1.02, gain=.85, th=.045, line=2)
    def wa(T, y): r = (T > 1.03) & (T <= 2); e = 2 - max(xr(min(y, .83)), 0.); return np.where(r, 1.03 + (T - 1.03) * (e - 1.03) / .97, T)
    def wb(T, y): e = 2 - min(xr(y), 0.); return 2.0001 + T * (e - 2.0001)
    def wc(T, y): e = 2 - (xl(y) if y < .828 else -ne); return np.where(T < 2.98, e + (T - 2) * (2.97 - e) / .97, T)
    sheet(M, p, 1, .5, RT, ys, br, warp=wa, tuck=(1, 0), mod=neckmod(1., .985), **kw); lo = [y for y in ys if y <= .52]; sheet(M, p, 1, .5, np.linspace(0, 1, 4), lo, br, warp=wb, mod=neckmod(1., .985), ends=(0, -1), **kw)
    sheet(M, p, 1, .5, [2.0001, 2.12, 2.26, 2.42, 2.6, 2.78, 2.97, 3.03, 3.5, 3.97, 4.0], ys, bs, warp=wc, tuck=(1, 0), ends=(-1, 0), mod=neckmod(1., .985), **kw)
    sheet(M, p, 1, .5, [1.55, 1.78, 2.0001], [.83, .68, .52, .30], bs, top=1.02, gain=.85)          # the half below, seen in the neck
    yk = .60; sheet(M, p, 1, .5, [4.0] + BT, [1.02, .90, .75, yk + .012, yk - .012] + ys[6:], lambda t, y: bs(t, y) + .026 * (y > yk), tuck=(1, 0), mod=neckmod(1., .985), **kw); tops(M, x0=.40, x1=1.045, lift=.004, z=.568)
    side = lambda s: [(s * .22, 1.012, .604), (s * .42, 1.05, .49), (s * .490, 1.084, .20), (s * .490, 1.084, -.12), (s * .485, 1.080, -.42), (s * .480, 1.030, -.575)]; ns = lambda s: [(s * .1, .15, .98), (s * .4, .4, .8), (s * .5, .85, 0), (s * .4, .85, -.2), (s * .3, .75, -.6), (s * .1, .3, -.95)]; f = [(.460, .93), (.435, .845), (.405, .815), (0, .812), (-.405, .815), (-.435, .845), (-.460, .93)]
    pts = [(0, 1.006, .606)] + side(1) + [on(full, x, y, .012) for x, y in f] + side(-1)[::-1] + [(0, 1.006, .606)]; nr = [(0, .15, 1)] + ns(1) + [(0, .1, -1)] * 7 + ns(-1)[::-1] + [(0, .15, 1)]; strip3(M, 'bnd', pts, nr, .105, .038, sub=0, rep=170, ends=False)
    y_ = [.83, .72, .60, .46, .30, .12, -.10, -.35, -.62, -.88, -1.10]; strip3(M, 'bnd', [on(full, xr(y) + .035, y, .034) for y in y_], [(0, 0, -1)] * 11, .085, .024, sub=1, rep=170)
    for s in (1, -1):
        x, y = s * (.70 if s > 0 else .765), -.80; o = -(.5 + .135); r = rot_y(-3 * s); pillow(M, P['pkt'], A3(x, y, o), (.50 if s > 0 else .43, .43, .062), r, (5, 4), .8); pillow(M, P['pfl'], A3(x, y + .160, o - .010), (.54 if s > 0 else .47, .17, .078), r, (5, 3), .7, edge=.7); dome(M, P['metal'], A3(x, y + .125, o - .080), .032, .018, (0, 0, -1))
    return M.finish(54)
teesleeve = lambda M: sleeve2(M, P['tee'], [(1.0, .024), (.90, .052), (.60, .070), (.42, .090), (.335, .096), (.330, .112), (.24, .120), (.215, .116), (.20, .102)], [1.0, .93, .80, .66, .54, .43, .335, .330, .27, .215, .20])
# ---------------------------------------------------------------- trousers, bracers
def paint_l5():
    A, c = split('blm', B, [(18, 8), (1042, 8)], 256, 76, 7.6, 5201, 2.6); c.ripple(.35, 10, 5)
    for u, w, d, q in ((118, 6, -26, 14), (122, 12, -22, 26), (126, 22, -12, 28), (198, 6, 28, 13), (194, 14, 22, 26), (190, 26, 12, 26), (74, 30, 16, 10), (232, 32, -14, 14), (212, 46, 20, 10), (20, 34, 14, 12), (44, 48, -14, 12)): crease(c, u, w, u + d, w + q, 1.8, 2.5, .10)
    for u, w, d, q in ((66, 62, 22, -7), (124, 60, -20, -6), (150, 62, 24, -7), (222, 60, -18, -8), (14, 62, 20, -6)): crease(c, u, w, u + d, w + q, 2.0, 2.7, .22)          # cloth hangs over the cuff
    gather(c, 77, 12, 40, 52, 1.5); k = [(76, 41), (81, 37), (111, 37), (116, 41), (117, 62), (112, 65), (80, 65), (75, 62)]; panel(c, k, 1.2, (1.6,), shadow=.6); crease(c, 82, 58, 98, 63, 1.3, 2.2, -.2); crease(c, 110, 47, 98, 53, 1.0, 2.0)          # patch on the knee
    for x in (32, 160): seamline(c, [(x, 0), (x, 76)], (1.6, 3.1))
    panel(c, [(37, 14), (61, 14), (61, 42), (58, 45), (40, 45), (37, 42)], 1.1, (1.5,), shadow=.6); panel(c, [(36, 13), (62, 13), (62, 21), (36, 21)], 1.0, (1.4,), shadow=.65)          # flat pocket on the thigh
    fine(A, 1.05, .93)
    C_, c = pnt('blc', B, 18, 612, 256, 9, 7.6, 5202, True, 1.2); r = np.random.default_rng(3); c.H += .7 * np.sin(np.pi * S01(c.y / 9)) ** .5
    for x in np.arange(0, 256, 5.2): c.fold((x + r.uniform(-1, 1), -1), (x + r.uniform(-1.4, 1.4), 10), w=1.3, amp=1.1 * r.uniform(.6, 1.2), taper=(.3, .3))
    [stitches(c, [(-2, y), (258, y)], (0,)) for y in (2.6, 6.4)]; fine(C_, 1.04, .9, twill=.012)
    X, c = pnt('bhp', B, 18, 700, 256, 40, 7.6, 5203, True, 2.2); c.ripple(.35, 9, 6); xs = 256 / 384; m = c.rect(-9, -3, 270, 10); c.layer(m, CLO, 1.3, keep=.6, shadow=.7); c.hem(m, 1.1, .6); ink(c, [(-2, 10), (258, 10)], .5, .5); [stitches(c, [(-2, y), (258, y)], (0,)) for y in (3, 7)]; gather(c, 10, -10, 26, 53, .8); seamline(c, [(128 * xs, 10), (128 * xs, 40)], (1.6,)); seamline(c, [(320 * xs, 10), (320 * xs, 40)], (1.6,))
    for d in (1, -1): crease(c, (128 + 4 * d) * xs, 36, (128 + 28 * d) * xs, 24, 1.6, 2.2); seamline(c, [((128 + 40 * d) * xs, 10), ((128 + 60 * d) * xs, 32)], (1.5,))
    fine(X, 1.04, .96)
    G, c = split('brc', B, [(18, 1012), (1042, 1012)], 256, 66, 7.2, 5204, 1.6); leatherish(c, 1); h = c.poly([(-3, 50), (259, 50), (259, 70), (-3, 70)]); c.shade(h, .72)
    m = c.poly([(22, -4), (111, -4), (108, 24), (104, 48), (92, 52), (30, 52), (24, 44)], .2); c.layer(m, '#f2f0ee', 1.7, keep=.5, shadow=.85, sr=2.2); c.hem(m, 1.3, .9); inset(c, m, 2.2)          # the hard plate outside and in front
    for x, y, x1, y1 in ((36, 14, 62, 20), (70, 36, 92, 30), (44, 40, 58, 46)): crease(c, x, y, x1, y1, .8, 1.8)
    for i in range(6): y = 8 + i * 7; [ink(c, [(172 + 2 * d, y), (172 - 9 * d, y + 5)], .7, .55) for d in (1, -1)]          # laced inside
    seamline(c, [(172, 0), (172, 50)], ()); m = c.rect(-9, -3, 270, 3.4); c.layer(m, '#d6d2ce', 1.2, keep=.4, shadow=.6); c.hem(m, 1., .7); stitches(c, [(-2, 2), (258, 2)], (0,)); stitches(c, [(-2, 62), (258, 62)], (0,)); fine(G, 1.05, .92, twill=0, rough=.60, wear=1.1, dirt=.15)
    Q, c = pnt('stp', B, 18, 1500, 128, 9, 7.6, 5205, False, 1.1, '#a8a29e'); leatherish(c, 2); c.hem(c.rect(-5, .4, 140, 8.6), 1., .7); stitches(c, [(0, 1.5), (128, 1.5)], (0,)); stitches(c, [(0, 7.5), (128, 7.5)], (0,)); [c.shade(sstep(.75, .5, np.hypot(c.x - x, c.y - 4.5)), .25) for x in np.arange(74, 110, 6)]; fine(Q, 1.05, .95, twill=0, rough=.6, wear=1., dirt=.1)
    metal(B, 1100, 1500, 5206, '#a9a49a')
    # for Leaf 6: shaft of the strapped sandals, its straps, bandage of the left arm
    H, c = pnt('sft', B, 18, 1600, 128, 27, 7.6, 5207, smooth=1.8); c.ripple(.3, 6, 6); [crease(c, x, y, x + d, y + 5, 1.2, 2.1, .1) for x, y, d in ((14, 12, 14), (70, 9, -12), (92, 16, 14), (50, 19, 12))]; seamline(c, [(64, 0), (64, 27)], (1.5, -1.5), .5, .8, .45); m = c.rect(-9, -3, 140, 4.4); c.layer(m, CLO, 1.0, keep=.5, shadow=.6); c.hem(m, 1., .6); stitches(c, [(-2, 2.6), (130, 2.6)], (0,)); fine(H, 1.05, .92, twill=.012, rough=.72)
    Q, c = pnt('sst', B, 18, 1830, 128, 8, 7.6, 5208, smooth=1.1); c.ripple(.3, 2, 8); c.H += 1.0 * np.sin(np.pi * S01(c.y / 8)) ** .5; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (1.6, 6.4)]; m = c.rect(78, -3, 92, 12); c.layer(m, CLO, .9, keep=1, shadow=.6); ink(c, [(78, 0), (78, 8)], .5, .5); fine(Q, 1.06, .95, twill=.012, rough=.72)
    W, c = pnt('bdg', B, 1042, 1600, 128, 46, 7.6, 5209, False, 1.0, BONE, 0); bandage(c, 7, 9, 4.2); r = np.random.default_rng(8)
    for y in (0.6, 45.2): [ink(c, [(x, y - 1.2), (x + r.uniform(-.5, .5), y + 1.4)], .22, .4) for x in np.arange(1, 128, 1.7)]
    clean(W, 1.0, .94, dirt=.12, rough=.9, pad=14)
BLO = [(1.0, .030), (.80, .048), (.55, .074), (.30, .104), (.10, .138), (-.02, .146), (-.09, .120), (-.135, .072)]
def bloom(M):
    G = limb2(M, P['blm'], LT2, [1.0, .84, .66, .48, .32, .18, .06, -.02, -.08, -.115, -.135], limb_off(BLO, .5), 1.0, gain=.95, tuck=(0, 1), kv=1.03); capring(M, P['blm'], G[0]); sheet(M, P['blc'], .5, .5, LQ, [-.115, -.13, -.18, -.235, -.25], limb_off([(-.115, .062), (-.13, .084), (-.18, .090), (-.235, .082), (-.25, .062)], .6), -.115, gain=.8, tuck=(1, 1), kv=1.0)
def bracer(M):
    f = lambda y: -.12 - (.14 - y) * .75; base_ = limb_off([(f(.14), .080), (f(.02), .068), (f(-.30), .056), (f(-.60), .048), (f(-.70), .040), (f(-.885), .046)], .7)
    def off(t, y): q = np.asarray(t, float) % 4; return base_(t, y) + .022 * S01((q - .30) / .08) * S01((1.78 - q) / .08) * S01((np.mean(y) - f(-.67)) / .03)          # the hard plate is a layer of its own
    T = sorted(set(LT2) | {.31, .38, 1.70, 1.78}); limb2(M, P['brc'], T, [f(y) for y in (.14, .12, -.08, -.34, -.60, -.665, -.70, -.87, -.885)], off, f(.14), gain=.8, line=2, th=.03, kv=1 / .75)
    q = Half(P['stp'])
    for y, h, o in ((f(.01), .11, .124), (f(-.49), .10, .108)): g = lambda t, yy, o=o, y=y, h=h: rnd(t % 4, o - .018 * (abs(np.mean(yy) - y + h / 2) > h * .45), .75); sheet(M, q, .5, .5, LQ, [y, y - .008, y - h + .008, y - h], g, y, gain=.4, tuck=(1, 1), kv=9 / (h * 64)); buckle(M, (.17, y - h / 2, -(.5 + o + .010)), .16, .17); pillow(M, P['stp'], A3(-.10, y - h / 2, -(.5 + o + .002)), (.05, h + .025, .028), np.eye(3), (3, 3), 0)
def strapshaft(M):
    sheet(M, Half(P['sft']), .5, .5, LQ, [-.215, -.228, -.275, -.33, -.42, -.52, -.60], limb_off([(-.215, .062), (-.275, .064), (-.29, .046), (-.60, .050)], .65), -.215, gain=.7, line=2, tuck=(1, 0), th=.025)
    for y in (-.405,): h = .080; sheet(M, Half(P['sst']), .5, .5, LQ, [y, y - .008, y - h + .008, y - h], lambda t, yy, y=y, h=h: rnd(t % 4, .082 - .022 * (abs(np.mean(yy) - y + h / 2) > h * .45), .7), y, gain=.4, tuck=(1, 1), kv=8 / (h * 64))
forewrap = lambda M: wrapped(M, P['bdg'], [(-.10, .050), (-.45, .044), (-.80, .050)], -.10, -.80, 13)
B5 = dict(StrapVest=(strapvest, S), **two(S, 'TeeSleeve', 'Arm', teesleeve))
B5L = dict(BloomHip=(lambda: hipshell('BloomHip', P['bhp'], y0=-.44, o=.034), B), **two(B, 'Bloom', 'Leg', bloom), **two(B, 'Bracer', 'Arm', bracer), **two(B, 'StrapShaft', 'Leg', strapshaft), ForeWrapL=two(B, 'ForeWrap', 'Arm', forewrap)['ForeWrapL'])
def shirt5(t, l):
    """plain navy tee: short sleeves"""
    nk = [(94, -6), (162, -6), (152, 11), (128, 17), (104, 11)]; m = t.rect(-9, -9, 400, 122) * (1 - t.poly(nk, .3)); t.layer(m, '#e2e2e2', 0); t.ripple(.5, 9, 6, m); k = t.poly([(90, -6), (166, -6), (155, 14), (128, 21), (101, 14)], .3) * (1 - t.poly(nk, .3)); t.layer(k, '#d4d4d4', 1, shadow=.3); t.hem(k, 1, .6); [crease(t, *q) for q in ((68, 44, 92, 62, 1.6, 2.4), (188, 44, 164, 62, 1.6, 2.4), (76, 100, 104, 92, 1.4, 2.3), (180, 98, 152, 106, 1.4, 2.3), (262, 50, 290, 66, 1.6, 2.4), (378, 50, 350, 66, 1.6, 2.4))]
    m = l.rect(-9, -9, 270, 50); l.layer(m, '#e2e2e2', 0); l.ripple(.5, 9, 6, m); l.seam([(-2, 47), (258, 47)], .5, .5, True, 1.4)
def pants5(t, l):
    k = t.rect(-9, 88, 400, 140); t.layer(k, '#dcdcdc', 0); k = l.rect(-9, -9, 270, 74); l.layer(k, '#dcdcdc', 0); l.ripple(.5, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf5', shirt5, pants5)
    if 'low' not in sys.argv: run('leaf5hd', {S: (2048, 2048)}, [paint_s5], B5, [])
    SETS.clear()
    if 'top' not in sys.argv: run('leaf5low', {B: (2048, 2048)}, [paint_l5], B5L, [])
