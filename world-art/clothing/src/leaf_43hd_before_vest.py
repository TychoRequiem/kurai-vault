"""Leaf 43 in HD (43-hd.png): senior, closed vest with long split skirt, jonin. Sheets: v43 (vest, collar, pockets, sleeves), l43 (skirt, sash, trousers, gloves, forearm guards). Feet = the Wrap Sandals of l4.
Parts: SeniorVest, SeniorSleeveR/L; WaistWrap, LongSkirt (hips), SkirtVeil (dark layer of the hips), SkirtTailR/L (go with the legs), BaggyLegR/L, BaggyHip, HalfGloveR/L, PlateGuardR/L. Drawn: leaf43_shirt, leaf43_pants.
The zip of the drawing is a covered flap with cord loops. Skirt body and tails read one painting, so nothing steps at the hip."""
from hd import *
import leaf_5hd as L5
S, B, K43 = 'v43', 'l43', 6.2; CORD = '#8a7454'
VC = lambda y: (1.02 - y) * 64; UX = lambda x: 128 - 64 * x
APEX, WIDE, YF, YK, HEMV = .60, .27, .63, .63, -.395
FLAP = [(64, -4), (106, -4), (105.4, 13), (102.5, 19.5), (97, 23.4), (90, VC(YF)), (64, VC(YF))]          # shoulder flap on the wearer's right: top, inner corner, lower edge
def rivet(c, x, y, r=1.9, col='#b9b8b4'):
    d = np.hypot(c.x - x, c.y - y); c.D *= 1 - .5 * np.exp(-((d - r - .4) / .55) ** 2); c.layer(sstep(r + .2, r - .15, d), col, 1.0, tint=0, metal=1, shadow=.6, sr=.9)
def paint_v43():
    V, c = split('vst', S, [(18, 8), (850, 8), (18, 640)], 384, 97, K43, 4401); c.ripple(.36, 8, 6)
    for x, d in ((64, 1), (192, -1)):          # folds from the armhole and over the waistband
        for q in ((3, 44, 23, 57, 1.9), (3, 55, 15, 74, 1.5), (6, 70, 28, 82, 1.7), (30, 82, 50, 76, 1.5), (12, 84, 26, 74, 1.3)): crease(c, x + q[0] * d, q[1], x + q[2] * d, q[3], q[4], 2.3, .12 * d)
    for x, d in ((256, 1), (384, -1)):
        for q in ((4, 42, 34, 58, 2.0), (4, 56, 22, 76, 1.7), (12, 84, 42, 74, 1.8), (36, 58, 58, 62, 1.2)): crease(c, x + q[0] * d, q[1], x + q[2] * d, q[3], q[4], 2.4, .1 * d)
    y = VC(-.155)
    for a, b in ((-2, 111), (145, 386)): seamline(c, [(a, y), (b, y)], (1.6,), .55, .8, .42)          # padded cloth: one row stitched off above the waist
    c.H += .8 * np.sin(np.pi * S01((c.y - y) / 15.5)) * (c.y > y); gather(c, VC(HEMV) + 1, 13, 46, 4, 1.35)
    for x in (32, 224): seamline(c, [(x, 0), (x, 97)], (1.6, 3.1))
    for x, d in ((76, 1), (180, -1)): seamline(c, [(x, 76), (x - 2 * d, 91)], (1.5 * d,), .45, .6, .36)
    seamline(c, [(320, VC(YK)), (320, 97)], (1.6, -1.6), .5, .8, .42)
    for x, d in ((64, 1), (192, -1), (256, 1), (384, -1)):          # bound armholes
        a = c.poly([(x - d, -4), (x + 4.8 * d, -4), (x + 4.8 * d, 28), (x + 3 * d, 40), (x - d, 50)], .2); c.layer(a, CLO, .8, keep=.6, shadow=.55); c.hem(a, 1., .6); stitches(c, [(x + 3.4 * d, 0), (x + 3.4 * d, 28), (x + 1.8 * d, 39)], (0,))
    for m_ in (lambda q: q, lambda q: [(256 - x, y_) for x, y_ in q]): panel(c, m_(FLAP), 1.4, (1.6, 3.1), shadow=.8)
    b = c.rect(253, -4, 387, VC(YK)); c.layer(b, CLO, 1.3, keep=1, shadow=.8, sr=2.2); c.hem(b, 1.1, .7); ink(c, [(254, VC(YK)), (386, VC(YK))], .6, .5); stitches(c, [(254, VC(YK)), (386, VC(YK))], (-1.7, -3.2))
    for d, x0 in ((1, 256), (-1, 384)): seamline(c, [(x0 + 25 * d, -2), (x0 + 13 * d, 9), (x0 + 5 * d, 21)], (1.5,), .5, .6, .36)          # curved seam in the yoke, as drawn
    y = VC(HEMV); m = c.rect(-9, y, 393, 110); c.layer(m, CLO, 1.0, keep=.35, shadow=.6, sr=1.8); c.hem(m, 1.2, .7); ink(c, [(-2, y), (386, y)], .5, .5); stitches(c, [(-2, y), (386, y)], (1.5,)); fine(V, wear=.85, celshade=.36)
    A, c = split('slv', S, [(850, 640), (850, 1308)], 256, 104, K43, 4402, 2.2); c.ripple(.32, 8, 6)
    for q in ((20, 14, 42, 32, 1.7), (76, 10, 94, 30, 1.7), (106, 12, 118, 36, 1.7), (130, 14, 152, 34, 1.6), (166, 18, 188, 32, 1.6), (202, 10, 214, 34, 1.6), (236, 14, 248, 38, 1.7), (60, 34, 84, 45, 1.7), (108, 40, 130, 50, 1.4), (18, 42, 44, 52, 1.7), (142, 44, 164, 52, 1.5), (206, 38, 230, 50, 1.6)): crease(c, *q, 2.4, .12)
    r = np.random.default_rng(43)
    for x in np.arange(4, 256, 21) + r.uniform(-4, 4, 12): d = r.choice([-1, 1]); crease(c, x, 48 + r.uniform(-3, 2), x + d * r.uniform(14, 22), 54 + r.uniform(-1, 3), 1.9, 2.2, .18 * d)          # cloth bunched above the guard
    for x in np.arange(10, 256, 30) + r.uniform(-4, 4, 9): crease(c, x, 72 + r.uniform(-4, 6), x + r.uniform(10, 18), 76 + r.uniform(-4, 8), .9, 2.0, .1)
    seamline(c, [(-2, 5), (258, 5)], (1.6,)); seamline(c, [(160, 0), (160, 104)], (1.6,)); y = 97; m = c.rect(-9, y, 270, 120); c.layer(m, CLO, .9, keep=.5, shadow=.6); c.hem(m, 1.1, .7); ink(c, [(-2, y), (258, y)], .5, .5); stitches(c, [(-2, y), (258, y)], (1.6,)); fine(A, 1.05, .95)
    L, c = pnt('collar', S, 18, 1272, 200, 27, 3.95, 4403, smooth=1.7); c.ripple(.35, 4, 9); c.H += 1.6 * np.sin(np.pi * S01(c.y / 27)) ** .8; [crease(c, x, 22, x + d, 11, 1.3, 2.2) for x, d in ((44, 20), (152, -20), (84, 12), (120, -12))]; seamline(c, [(0, 23.4), (200, 23.4)], (-1.6,), .6); m = c.rect(-3, -3, 210, 3.0); c.hem(m, 1.2, .9); stitches(c, [(0, 4.6), (200, 4.6)], (0,)); [stitches(c, [(x, 4.6), (x, 23)], (0,)) for x in (4.6, 195.4)]; fine(L, 1.07, .95)
    I, c = pnt('collarin', S, 18, 1400, 200, 20, 3.2, 4404, smooth=2, col='#a9a9a9'); c.ripple(.5, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); fine(I, 1., .58, twill=0, celshade=.15)
    T, c = pnt('should', S, 694, 1400, 42, 60, 3.0, 4405, smooth=2); c.ripple(.3, 7, 6); stitches(c, [(38.6, 0), (38.6, 60)], (0,)); stitches(c, [(36.6, 0), (36.6, 60)], (0,)); fine(T, 1.06, 1.06)
    K_, c = pnt('pkt', S, 1712, 20, 32, 38, 8, 4406, smooth=1.7); c.ripple(.4, 6, 4)
    for x, d in ((11.5, -1), (20.5, 1)): seamline(c, [(x, 0), (x, 38)], (), .7, 1.0, .5); stitches(c, [(x + 1.4 * d, 0), (x + 1.4 * d, 38)], (0,))          # box pleat
    stitches(c, [(1.8, 0), (1.8, 36), (30.2, 36), (30.2, 0)], (0,)); crease(c, 4, 33, 10, 22, 1.0, 1.9); crease(c, 28, 33, 23, 23, 1.0, 1.9); c.D *= 1 - .42 * sstep(17, 12, c.y - 3 * (1 - np.abs(c.x - 16) / 16)); fine(K_, 1.03, .93, twill=.02)
    F, c = pnt('pfl', S, 1712, 345, 34, 19, 8, 4407, smooth=1.4); c.ripple(.3, 6, 4); e = [(1.8, 0), (1.8, 11.6), (17, 17.2), (32.2, 11.6), (32.2, 0)]; stitches(c, e, (0,)); stitches(c, [(3.4, 0), (3.4, 10.6), (17, 15.5), (30.6, 10.6), (30.6, 0)], (0,)); ink(c, [(0, 13.4), (17, 19), (34, 13.4)], .4, .3); fine(F, 1.07, 1.02, twill=.02)
    Q, c = pnt('plk', S, 1712, 520, 66, 16, 4.8, 4408, smooth=1.5); c.ripple(.35, 5, 7); stitches(c, [(0, 2.2), (66, 2.2)], (0,)); stitches(c, [(0, 13.8), (66, 13.8)], (0,)); stitches(c, [(0, 3.7), (66, 3.7)], (0,)); [crease(c, x, 13, x + 5, 4, .9, 1.9) for x in (12, 30, 49)]; fine(Q, 1.07, 1.02, twill=.02)
    C, c = pnt('crd', S, 1712, 620, 30, 6, 8, 4409, smooth=.8, col=CORD, tint=0); q = (c.x / 2.1 + c.y / 6) % 1; c.H += .5 * np.sin(np.pi * q); c.D *= 1 - .45 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); fine(C, 1.08, 1.0, twill=0, celshade=0)
    L5.metal(S, 1712, 700, 4410, '#8d9298'); G, c = pnt('tog', S, 1850, 700, 14, 14, 7, 4411, smooth=.8, col='#6b4f35', tint=0); c.H += .3 * np.sin(c.x * 2.2); fine(G, 1.1, .95, twill=0, celshade=0, rough=.5); lining(S, 1712, 850, 4412, '#6b6b6e')
VP = [(1.02, .080, .080), (.62, .132, .108), (.12, .138, .112), (-.16, .126, .118), (-.31, .172, .160), (-.40, .172, .160), (-.455, .130, .125), (-.475, .090, .090)]
def pointed(M, p, c_, w, h0, h1, d):
    """pocket flap with a point: w wide, h0 at the sides, h1 in the middle"""
    u = np.array([0, .03, .26, .5, .74, .97, 1.]); hy = h0 + (h1 - h0) * (1 - np.abs(u - .5) * 2); G, V = [], []
    for k, z in ((0, .3), (.10, 1), (.55, 1), (.90, .95), (1., 0)): zz = d * z * np.where((u == 0) | (u == 1), 0, 1) + .55 * (p.rel(u * p.w, k * hy / h1 * p.h) - MED(p)); G.append(np.stack([c_[0] + (.5 - u) * w, c_[1] - k * hy, c_[2] - np.maximum(zz, 0)], 1)); V.append(p.uv(0, np.clip(k * hy / h1 * p.h, .4, p.h - .3))[1])
    face(M, G, p.uv(.4 + u * (p.w - .8), 0)[0], np.array(V), (0, 0, -1))
def seniorvest():
    M = Mesh('SeniorVest', 'Torso'); p = P['vst']; ys = [1.02, .92, .78, APEX, .42, .20, -.02, -.20, -.32, -.40, -.455, -.475]
    full = open_body(M, p, VP, ys, vneck(APEX, WIDE), line=2, back=dict(ys=[1.02, .90, .76, YK + .010, YK - .010] + ys[4:], step=(YK, .046)))
    for left in (0, 1):          # flap over the shoulder: a layer of its own with a thickness
        t = np.array([1.0001, 1.03, 1.18, 1.34, 1.48, 1.57, 1.635]); y_ = [1.02, .90, .76, YF + .015, YF]; k = lambda t: 1 - .30 * S01((np.where(np.asarray(t) > 2, 4 - np.asarray(t), t) - 1.46) / .175) ** 2
        T = 4 - t[::-1] if left else t; sheet(M, p, 1, .5, T, y_, lambda t, y: np.maximum(full(t, y), .066) + .046, 1.02, None, .85, .05, 3, tuck=(1, 0), ends=(1, 1), mod=neckmod(1.0, .985), yf=lambda t, y: 1.02 + (y - 1.02) * k(t))
        s = -1 if left else 1
        for x, y in ((.88, .715), (.50, .735)): dome(M, P['metal'], A3(*on(full, s * x, y, .056)), .040, .030, (0, .1, -1))
        dome(M, P['metal'], A3(*on(full, s * .88, .715, .056, back=True)), .040, .030, (0, .1, 1))
    tops(M, x0=.36, x1=1.048, lift=.012, z=.600); stand(M, 1.44, 1.235, (.655, .665), (.735, .725), 151, 14)
    pl = np.linspace(.555, -.445, 7); strip3(M, 'plk', [on(full, 0, y, .010) for y in pl], [(0, 0, -1)] * 7, .235, .036, sub=0)
    for y in (.40, .10, -.20):          # cord loops round small wooden pegs
        z = lambda x, u: on(full, x, y, u); a = .040; q = [(x, y + h, z(x, u)[2]) for x, h, u in ((-.085, a, .056), (-.165, a * 1.05, .034), (-.228, 0, .046), (-.165, -a * 1.05, .034), (-.085, -a, .056))]; strip3(M, 'crd', q, [(0, 0, -1)] * 5, .042, .026, sub=0, ends=False); w = z(-.205, .030)[2]; rod(M, P['tog'], (-.198, y + .078, w), (-.198, y - .078, w), .032, 5)
    for s in (1, -1):
        x, y = s * .535, .205; o = on(full, x, y + .05, -.006)[2]; pillow(M, P['pkt'], A3(x, y, o), (.44, .57, .070), np.eye(3), (5, 5), .8); pointed(M, P['pfl'], A3(x, y + .300, o - .050), .475, .175, .245, .042); dome(M, P['metal'], A3(x, y + .112, o - .094), .038, .026, (0, 0, -1))
    return M.finish(54)
TL = [.02, .5, .97, 1.03, 1.35, 1.68, 1.97, 2.03, 2.5, 2.97, 3.03, 3.35, 3.7, 3.97]
seniorsleeve = lambda M: sleeve2(M, P['slv'], [(1.0, .024), (.90, .050), (.60, .066), (.38, .078), (.27, .112), (.20, .118), (.14, .080), (.09, .042), (-.30, .030), (-.52, .032), (-.545, .042), (-.60, .042), (-.615, .034)], [1.0, .93, .78, .58, .39, .27, .20, .14, .09, -.25, -.53, -.615], T=TL)
# ---------------------------------------------------------------- skirt, sash, trousers, gloves, guards
YS0, HEMY = -.655, -.10
SKP = [(-.655, .098), (-.82, .108), (-1.0, .135), (-1.40, .205), (-2.10, .330)]; SPLIT = [(-.655, .0), (-.80, .0), (-1.0, .060), (-1.5, .245), (-2.10, .47)]          # distance from the body; half the opening in front (height on the torso, legs: y - 2)
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q])); O_ = lambda y: pk(SKP, y); W_ = lambda y: pk(SPLIT, y); VS = lambda y: (YS0 - y) * 64
def paint_l43():
    H = VS(-2.10); J, c = split('skt', B, [(18, 8), (700, 8), (1382, 8)], 384, H, 5.1, 4501); c.ripple(.34, 9, 6); r = np.random.default_rng(5)
    for x in np.linspace(5, 384, 25, endpoint=False) + r.uniform(-4, 4, 25): c.fold((x, 6), (x + r.uniform(-3, 3), 10 + r.uniform(8, 26)), w=2.2, amp=1.0 * r.uniform(.5, 1.2), taper=(.42, .05))          # held in by the sash
    for x, y0, y1, d, a in ((16, 22, 84, -4, 1.6), (47, 30, 88, 4, 1.5), (62, 16, 90, 1, 1.7), (78, 34, 86, 5, 1.5), (180, 34, 86, -5, 1.5), (194, 16, 90, -1, 1.7), (211, 30, 88, -4, 1.5), (240, 22, 84, 4, 1.6), (264, 20, 88, 2, 1.7), (290, 34, 90, -3, 1.4), (350, 34, 90, 3, 1.4), (376, 20, 88, -2, 1.7)): c.fold((x, y0), (x + d, y1), bend=.03, w=2.8, amp=a, taper=(.10, .10))
    for x, d in ((70, 1), (186, -1), (262, 1), (378, -1)): m = c.poly([(x, 40), (x + 9 * d, H + 4), (x - 2 * d, H + 4)], .5); c.shade(m, .80)          # long flat shadow, as drawn
    c.D *= 1 - .30 * np.exp(-((c.y - 9) / 6) ** 2); w = np.interp(c.y, [VS(a) for a, _ in SPLIT], [b * 64 for _, b in SPLIT]); e = np.abs(c.x - 128) - w; f = (np.abs(c.x - 128) < 60) * 1.
    m = sstep(6.6, 6.2, e) * f; c.layer(m, CLO, .9, keep=.7, shadow=.6, sr=1.8); c.hem(m, 1., .5); c.D *= 1 - .36 * np.exp(-((e - 6.7) / .45) ** 2) * f          # turned front edge
    dash = lambda d, q, k=1.: (lambda g, z: (setattr(c, 'H', c.H + .38 * g - .20 * z), setattr(c, 'D', c.D * (1 - .20 * z * (1 - g)) * (1 + .26 * g))))(np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * k, np.exp(-(d / .85) ** 2) * k)
    dash(e - 5.2, c.y, f); h = H - c.y; m = sstep(6.6, 6.2, h); c.layer(m, CLO, 1.0, keep=.6, shadow=.6, sr=1.8); c.D *= 1 - .40 * np.exp(-((h - 6.7) / .45) ** 2); dash(h - 5.2, c.x); dash(h - 3.7, c.x)
    for x in (32, 224): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    c.D *= 1 - .62 * np.exp(-((c.x - 320) / .7) ** 2); c.H -= .8 * np.exp(-((c.x - 320) / .8) ** 2); [dash(c.x - 320 - d, c.y) for d in (2.2, -2.2)]; fine(J, 1.06, .93)
    A, c = split('bag', B, [(18, 520), (850, 520)], 256, 86, K43, 4502, 2.6); c.ripple(.34, 10, 5)
    for q in ((118, 8, 92, 24), (122, 16, 98, 44), (198, 8, 226, 22), (194, 18, 216, 44), (74, 34, 92, 46), (232, 36, 216, 52), (20, 36, 36, 50), (44, 50, 28, 64), (108, 52, 86, 60), (150, 54, 172, 48)): crease(c, *q, 1.7, 2.5, .10)
    for x, y, d in ((14, 80, 9), (40, 81, -8), (70, 80, 8), (92, 81, -9), (118, 80, -7), (146, 81, 9), (176, 80, -8), (204, 81, 8), (232, 80, -7)): c.fold((x, y), (x + d, y - r.uniform(14, 24)), w=2.7, amp=1.9, bend=.05 * np.sign(d), taper=(.42, .04))
    gather(c, 86, 9, 40, 43, 1.3); [seamline(c, [(x, 0), (x, 86)], (1.6, 3.1)) for x in (32, 160)]; fine(A, 1.05, .93)
    U_, c = pnt('sash', B, 18, 1085, 384, 28, 5.1, 4503, True, 1.7); c.ripple(.35, 3, 11)          # wound sash: each turn lies over the one below it, two cross
    for i, (y0, a, ph) in enumerate(((22.5, .8, 0.), (16.2, 1.5, 1.2), (10.4, 1.2, 2.6), (4.6, 1.6, 4.2), (-6, 0, 0))): yy = y0 - 1.8 + a * np.sin(c.x / 384 * 2 * np.pi + ph) + .5 * np.sin(c.x / 384 * 6 * np.pi + ph * 2); m = sstep(-.25, .25, c.y - yy) * sstep(9.6, 9.2, c.y - yy) if i < 4 else sstep(6.6, 6.2, c.y); c.layer(m, CLO, 1.0, keep=.35, shadow=.62, sr=1.6); c.hem(m, 1.0, .7); c.D *= 1 - .40 * np.exp(-((c.y - yy) / .40) ** 2) * (i < 4)
    for x0, y0, x1, y1 in ((58, 33, 196, -5), (262, -5, 372, 33)): m = c.poly([(x0, y0 - 3), (x1, y1 - 3), (x1 + 4, y1 + 4.2), (x0 - 4, y0 + 4.2)], .3); c.layer(m, CLO, 1.0, keep=.3, shadow=.65, sr=1.6); c.hem(m, 1., .7); ink(c, [(x0, y0 - 3), (x1, y1 - 3)], .45, .45); ink(c, [(x0 - 4, y0 + 4.2), (x1 + 4, y1 + 4.2)], .45, .45)
    for x in r.uniform(0, 384, 26): y = r.uniform(4, 24); c.fold((x, y), (x + r.uniform(16, 34), y + r.uniform(-2, 2)), w=1.2, amp=.65, taper=(.2, .1))
    fine(U_, 1.07, .90, celshade=.30)
    C, c = pnt('bgc', B, 18, 1262, 256, 9, 7.6, 4504, True, 1.2); q = np.random.default_rng(3); c.H += .7 * np.sin(np.pi * S01(c.y / 9)) ** .5
    for x in np.arange(0, 256, 5.2): c.fold((x + q.uniform(-1, 1), -1), (x + q.uniform(-1.4, 1.4), 10), w=1.3, amp=1.1 * q.uniform(.6, 1.2), taper=(.3, .3))
    [stitches(c, [(-2, y), (258, y)], (0,)) for y in (2.6, 6.4)]; fine(C, 1.04, .9, twill=.012)
    X, c = pnt('bhp', B, 18, 1365, 256, 36, 4.0, 4505, True, 2.2); c.ripple(.35, 9, 6); m = c.rect(-9, -3, 270, 8); c.layer(m, CLO, 1.2, keep=.6, shadow=.7); gather(c, 8, -9, 28, 53, .8); [seamline(c, [(x, 8), (x, 40)], (1.6,)) for x in (85.3, 213.3)]; fine(X, 1.04, .96)
    G, c = pnt('glv', B, 1080, 1365, 128, 29, 7.2, 4506, smooth=1.7); c.ripple(.3, 6, 6); [crease(c, *a, 1.2, 2.1, .1) for a in ((12, 10, 30, 15), (72, 9, 92, 14), (104, 13, 120, 9), (36, 17, 52, 13), (80, 20, 98, 17))]
    m = c.rect(-9, -3, 140, 5); c.layer(m, CLO, 1.1, keep=.5, shadow=.65); c.hem(m, 1., .6); ink(c, [(-2, 5), (130, 5)], .5, .5); stitches(c, [(-2, 3.4), (130, 3.4)], (0,)); panel(c, [(-6, 9.5), (46, 9.5), (50, 13), (50, 21), (46, 24), (-6, 24)], 1.2, (1.4,), shadow=.65)          # doubled cloth on the back of the hand
    [ink(c, [(x, 24.8), (x, 30)], .55, .6) for x in (74, 88, 102, 116)]; m = c.rect(-9, 25.6, 140, 40); c.layer(m, CLO, .8, keep=.7, shadow=.5); ink(c, [(-2, 25.6), (130, 25.6)], .45, .45); stitches(c, [(-2, 27.2), (130, 27.2)], (0,)); fine(G, 1.06, .93, twill=.012, rough=.78)
    Z, c = pnt('stl', B, 1712, 520, 106, 42, 3.1, 4507, smooth=1.6, col='#6c737b', tint=0); c.M[:] = 1; e = np.minimum(np.minimum(c.x, 106 - c.x), np.minimum(c.y, 42 - c.y)); c.D *= 1 - .34 * np.exp(-((e - 3.0) / .5) ** 2); c.D *= 1 + .16 * sstep(2.6, 1.4, e); c.D *= 1 + .12 * np.exp(-((c.x - 53) / 9) ** 2) - .10 * np.exp(-((c.x - 53 - 16) / 7) ** 2); c.H += .10 * c.noise(6, 9)
    q = np.random.default_rng(9); [ink(c, [(x, y), (x + q.uniform(-9, 9), y + q.uniform(3, 9))], .22, .3) for x, y in zip(q.uniform(8, 98, 12), q.uniform(5, 32, 12))]; c.M[:] = .8; Z.done(dirt=.0, wear=.45, rough=.44, pad=8)
    T, c = pnt('stp', B, 18, 1540, 128, 9, 7.6, 4508, False, 1.1, '#5b4634', 0); L5.leatherish(c, 2); c.hem(c.rect(-5, .4, 140, 8.6), 1., .7); [stitches(c, [(0, y), (128, y)], (0,)) for y in (1.5, 7.5)]; [c.shade(sstep(.75, .5, np.hypot(c.x - x, c.y - 4.5)), .25) for x in np.arange(80, 116, 6)]; fine(T, 1.08, .95, twill=0, rough=.6, wear=1., dirt=.1); L5.metal(B, 1100, 1650, 4509, '#8d9298'); lining(B, 1300, 1650, 4510, '#85858c')
KT = lambda T_, y: np.where((T_ > 1.03) & (T_ <= 2), 1.03 + (T_ - 1.03) * (2 - W_(y) - 1.03) / .97, np.where((T_ > 2) & (T_ < 2.97), 2.97 - (2.97 - T_) * (2.97 - 2 - W_(y)) / .97, T_))
def longskirt():
    M = Mesh('LongSkirt', 'Torso'); p = P['skt']; ys = [YS0, -.78, -.90, -1.0]; A = [4 - x for x in RT[:1:-1]] + [3.5, 3.97, 4.0]; A[0] = 2.0001; kw = dict(top=YS0, gain=.425, th=.034, line=3, lp=P['lin'])
    for T, e in ((RT, (0, 1)), (A, (1, 0)), ([4.0, 4.03, 4.33, 4.67, 5.0, 5.33, 5.67, 5.97, 6.02], (0, 0))): sheet(M, p, 1, .5, T, ys, lambda t, y: 0 * np.asarray(t, float) + O_(y), warp=KT, tuck=(1, 0), ends=e, **kw)
    return M.finish(54)
def skirtveil():
    M = Mesh('SkirtVeil', 'Torso'); T2 = [2.16, 2.55, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.03, 6.5, 6.97, 7.03, 7.45, 7.84]; sheet(M, P['lin'], 1, .5, T2, [-.90, -1.12, -1.30], lambda t, y: 0 * t + O_(y) - .056, -.90, gain=0, uf=lambda t: 15 + 12 * np.sin(np.asarray(t) * 2), kv=.8); return M.finish(54)
def tail_(M, left=False):
    """half of the skirt: from the middle of the back round the outside to the opening in front; moves with its own leg, so no leg can come through"""
    T = np.array([-.9999, -.67, -.33, -.03, .03, .34, .66, .97, 1.03, 1.18, 1.34, 1.5]); off = lambda t, y: 0 * np.asarray(t, float) + (O_(y - 2) if y <= 1.0 else .035)
    warp = lambda T_, y: np.where(T_ > 1.04, 1.03 + (T_ - 1.03) * (2 - W_(y - 2) - 1.03) / .47, T_); ys = [1.012, 1.0, .78, .54, .30, .08, HEMY + .02, HEMY]; uf = (lambda t: 256 - np.asarray(t, float) * 64) if left else (lambda t: np.asarray(t, float) * 64 + (384 if np.min(t) < 0 else 0)); p = P['skt']; k = int((T < 0).sum())
    for T_, wp, en in ((T[:k + 1], None, (1, 0)), (T[k:], warp, (0, 1))): sheet(M, p, .5, .5, T_, ys, off, 1.0, wp, lambda y: .425 + .25 * float(S01((1.0 - y) / .5)), .036, 8, lp=P['lin'], ends=en, uf=uf, v0=VS(-1.0), med=MED(p))
WPR = [(-.385, .085), (-.41, .122), (-.52, .136), (-.70, .138), (-.79, .128), (-.815, .095)]
def waistwrap():
    M = Mesh('WaistWrap', 'Torso'); p = P['sash']; T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [-.385, -.405, -.48, -.56, -.64, -.72, -.795, -.815], lambda t, y: pk(WPR, y) + .018 * np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2), -.385, gain=1., kv=28 / (.43 * 64), tuck=(1, 1)); return M.finish(56)
def baggyhip():
    M = Mesh('BaggyHip', 'Torso'); p = P['bhp']; G = sheet(M, p, 1, .5, [.02, .97, 1.03, 1.6, 2.4, 2.97, 3.03, 3.97, 4.03, 4.65, 5.35, 5.97, 6.02], [-.44, -.452, -.72, -1.0, -1.022], lambda t, y: 0 * t + .034, -.44, gain=lambda y: .4 * float(S01((y + 1.0) / .12)), tuck=(1, 0), ku=p.w / 384)
    e = G[-1]; flat(M, [e, e * [.5, 1, .5] - [0, .006, 0], e * [.02, 1, .02] - [0, .008, 0]], p, (0, -1, 0)); return M.finish(56)
BGO = [(1.0, .030), (.80, .048), (.50, .066), (.20, .084), (.0, .104), (-.10, .132), (-.20, .138), (-.265, .108), (-.30, .066)]
def baggy(M):
    G = limb2(M, P['bag'], TL, [1.0, .84, .58, .32, .10, -.05, -.15, -.215, -.265, -.30], limb_off(BGO, .5), 1.0, gain=.95, tuck=(0, 1), kv=1.03); capring(M, P['bag'], G[0]); sheet(M, P['bgc'], .5, .5, TL + [4.02], [-.275, -.29, -.335, -.375, -.39], limb_off([(-.275, .058), (-.29, .080), (-.335, .086), (-.375, .078), (-.39, .058)], .6), -.275, gain=.8, tuck=(1, 1), kv=9 / (.115 * 64))
halfglove = lambda M: sheet(M, Half(P['glv']), .5, .5, TL + [4.02], [-.415, -.427, -.475, -.485, -.65, -.842, -.855], limb_off([(-.415, .052), (-.427, .062), (-.475, .064), (-.485, .054), (-.70, .046), (-.842, .050), (-.855, .042)], .62), -.415, gain=.8, line=2, th=.028, tuck=(1, 0), kv=29 / (.44 * 64))
def plateguard(M):
    p = P['stl']; T = np.array([-.34, -.30, -.06, .05, .28, .5, .72, .95, 1.06, 1.30, 1.34]); Y = [.125, .10, -.08, -.28, -.475, -.50]; po = lambda y: float(np.interp(-np.mean(y), [-.125, .06, .50], [.146, .112, .098])); cut = lambda t: S01((.36 - np.minimum(np.asarray(t) + .34, 1.34 - np.asarray(t)) * 4) / .36)
    sheet(M, p, .5, .5, T, Y, lambda t, y: rnd(np.asarray(t, float) % 4, po(y), None) * 1.03 - .012 * (np.minimum(np.asarray(t) + .34, 1.34 - np.asarray(t)) < .01) - .010 * (np.mean(y) > .11 or np.mean(y) < -.49), .125, gain=.0, th=.034, line=2, ends=(1, 1), tuck=(1, 0), uf=lambda t: (np.asarray(t, float) + .34) * 63, kv=42 / 40., yf=lambda t, y: y - cut(t) * .035 * np.sign(y + .19))
    for t, y in ((-.24, .055), (1.24, .055), (-.24, -.43), (1.24, -.43)): x, z = outline(np.array([t % 4]), .5, .5, np.array([po(y) * .92 + .004])); dome(M, P['metal'], A3(x[0], y, z[0]), .034, .026, (.15, 0, -1 if t > 1 else 1))
    q = Half(P['stp']); T2 = [1.2, 1.6, 1.97, 2.03, 2.5, 2.97, 3.03, 3.4, 3.8]          # the rest lies under the plate
    for y, o in ((-.015, .088), (-.345, .076)): h = .095; sheet(M, q, .5, .5, T2, [y, y - .010, y - h + .010, y - h], lambda t, yy, o=o, y=y, h=h: rnd(np.asarray(t, float) % 4, o - .016 * (abs(np.mean(yy) - y + h / 2) > h * .42), .75), y, gain=.4, tuck=(1, 1), kv=9 / (h * 64)); L5.buckle(M, (-.12, y - h / 2, -(.5 + o + .006)), .14, .15, d=.030)
BV = dict(SeniorVest=(seniorvest, S), **two(S, 'SeniorSleeve', 'Arm', seniorsleeve))
BB = dict(WaistWrap=(waistwrap, B), LongSkirt=(longskirt, B), SkirtVeil=(skirtveil, B), **two(B, 'SkirtTail', 'Leg', tail_, lambda M: tail_(M, True)), BaggyHip=(baggyhip, B), **two(B, 'BaggyLeg', 'Leg', baggy), **two(B, 'HalfGlove', 'Arm', halfglove), **two(B, 'PlateGuard', 'Arm', plateguard))
def shirt43(t, l):
    """navy high neck, long sleeves to the wrist"""
    m = t.rect(-9, -9, 400, 124); t.layer(m, '#e2e2e2', 0); t.ripple(.5, 9, 6, m); [crease(t, *q) for q in ((68, 44, 92, 62, 1.6, 2.4), (188, 44, 164, 62, 1.6, 2.4), (76, 100, 104, 92, 1.4, 2.3), (180, 98, 152, 106, 1.4, 2.3), (262, 50, 290, 66, 1.6, 2.4), (378, 50, 350, 66, 1.6, 2.4), (100, 8, 128, 12, 1.0, 2.2), (156, 8, 128, 12, 1.0, 2.2))]
    m = l.rect(-9, -9, 270, 103); l.layer(m, '#e2e2e2', 0); l.ripple(.5, 9, 6, m); l.seam([(-2, 99), (258, 99)], .5, .5, True, 1.4)
def pants43(t, l):
    k = t.rect(-9, 84, 400, 140); t.layer(k, '#dcdcdc', 0); k = l.rect(-9, -9, 270, 89); l.layer(k, '#dcdcdc', 0); l.ripple(.5, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf43', shirt43, pants43)
    if 'low' not in sys.argv: run('leaf43hd', {S: (2048, 2048)}, [paint_v43], BV, [])
    SETS.clear()
    if 'top' not in sys.argv: run('leaf43low', {B: (2048, 2048)}, [paint_l43], BB, [])
