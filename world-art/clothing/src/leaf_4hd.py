"""Leaf 4 in HD (4-hd.png): hooded jacket. Sheets: h4 (jacket, sleeves, hood), l4 (cargo shorts, legging, shin wraps, sandals, toes: shoes are shared with other outfits).
Parts: HoodJacket, HoodSleeveR/L, CargoShortR/L, CargoHip, LeggingR/L, ShinWrapR/L, OpenSandalR/L, BareToesR/L. Drawn: leaf4_shirt (net), leaf4_pants."""
from hd import *
import leaf_4 as L4
S, B, K4 = 'h4', 'l4', 6.2; GOLD, THREAD = '#c08a22', '#8f8d88'
V4 = lambda y: (1.02 - y) * 64
def paint_h4():
    J, c = split('jkt', S, [(18, 8), (850, 8), (18, 858)], 384, 134, K4, 4101); c.ripple(.35, 9, 6); th = dict(col=THREAD)
    for x, d in ((64, 1), (192, -1)): crease(c, x + 4 * d, 36, x + 28 * d, 54, 2.1, 2.4, .12 * d); crease(c, x + 2 * d, 46, x + 18 * d, 74, 1.7, 2.2, .14 * d); crease(c, x + 34 * d, 58, x + 50 * d, 54, 1.0, 1.9)
    for x, d in ((256, 1), (384, -1)): crease(c, x + 4 * d, 40, x + 32 * d, 58, 2.0, 2.5, .12 * d); crease(c, x + 2 * d, 50, x + 20 * d, 78, 1.7, 2.2, .1 * d)
    crease(c, 74, 108, 104, 102, 1.8, 2.3, .12); crease(c, 152, 102, 184, 110, 1.8, 2.3, .12); crease(c, 284, 100, 340, 104, 2.0, 2.5, .14); crease(c, 300, 92, 322, 88, 1.2, 2.0); crease(c, 262, 96, 278, 106, 1.5, 2.1); gather(c, V4(-.77) - 1, 12, 34, 41, 1.0)
    for x in (32, 224): seamline(c, [(x, 0), (x, 115)], ()); stitches(c, [(x, 0), (x, 115)], (1.6,), **th)
    yk = V4(YK); m = c.rect(253, -4, 387, yk); c.layer(m, CLO, 1.1, keep=1, shadow=.75, sr=2.2); c.hem(m, 1.1, .6); ink(c, [(254, yk), (386, yk)], .6, .55); stitches(c, [(254, yk), (386, yk)], (-1.8,), **th)
    for x in (122.4, 133.6): stitches(c, [(x, 14), (x, 115)], (0,), **th)
    ink(c, [(128, 14), (128, 115)], 3.6, .28)
    for d, x in ((1, 84), (-1, 172)): q = [(x + 5 * d, 78), (x + 11 * d, 80.5), (x + 1 * d, 110), (x - 5 * d, 107.5)]; panel(c, q, .9, (), shadow=.7); inset(c, c.poly(q, .2), 1.0, **th); ink(c, [q[0], q[3]], .7, .65)
    yb = V4(-.77); b = c.rect(-9, yb, 393, 150); c.layer(b, GOLD, 1.4, tint=0, shadow=.8, sr=2.2); c.hem(b, 1.3, .8); ink(c, [(-2, yb), (386, yb)], .7, .65); gather(c, 127, 8, 40, 42, .6); stitches(c, [(-2, yb), (386, yb)], (1.7,), h=.3); stitches(c, [(-2, 129.6), (386, 129.6)], (0,), h=.3); [ink(c, [(x, yb), (x, 134)], .5, .5) for x in (32, 224)]; fine(J)
    A, c = split('slv', S, [(850, 858), (850, 1284)], 256, 66, K4, 4102, 2.1); c.ripple(.35, 8, 5)
    for x, y, x1, y1 in ((20, 24, 42, 42), (76, 12, 92, 34), (106, 14, 117, 40), (128, 16, 152, 38), (166, 22, 188, 36), (200, 12, 214, 36), (236, 16, 247, 42), (50, 42, 74, 54), (92, 46, 114, 53), (138, 46, 160, 55), (212, 46, 234, 55)): crease(c, x, y, x1, y1, 1.9, 2.3, .12)
    seamline(c, [(-2, 5), (258, 5)], ()); stitches(c, [(-2, 5), (258, 5)], (1.6,), **th); seamline(c, [(160, 0), (160, 66)], ()); y = 56.5; m = c.rect(-9, y, 270, 80); c.layer(m, CLO, 1.1, keep=.15, shadow=.7, sr=2); c.hem(m, 1.3, .8); ink(c, [(-2, y), (258, y)], .6, .55); stitches(c, [(-2, y), (258, y)], (1.6,), **th); fine(A)
    H, c = pnt('hood', S, 18, 1712, 300, 62, 5.2, 4103, smooth=2.3); c.ripple(.4, 8, 6)
    for d in (1, -1): crease(c, 150 + 26 * d, 40, 150 + 66 * d, 26, 2.2, 2.6, -.14 * d); crease(c, 150 + 24 * d, 50, 150 + 84 * d, 38, 2.0, 2.6, -.12 * d); crease(c, 150 + 74 * d, 44, 150 + 108 * d, 28, 1.6, 2.4, -.1 * d); crease(c, 150 + 100 * d, 50, 150 + 134 * d, 34, 1.4, 2.3, -.1 * d); crease(c, 150 + 6 * d, 46, 150 + 17 * d, 38, 1.2, 2.0)
    for x, s in ((130, -1), (170, 1)): seamline(c, [(x, -2), (x - 2 * s, 64)], ()); stitches(c, [(x, -2), (x - 2 * s, 64)], (1.6, -1.6), **th)
    seamline(c, [(0, 5.5), (300, 5.5)], (), .5, .5, .3); stitches(c, [(0, 5.5), (300, 5.5)], (0,), **th); fine(H, 1.08, .76)
    I, c = pnt('hoodin', S, 1700, 20, 150, 26, 2.05, 4104, smooth=2, col=GOLD, tint=0); c.ripple(.5, 4, 7); [crease(c, x, 22, x + 12, 8, 1.4, 2.3) for x in (30, 70, 105)]; seamline(c, [(0, 3.4), (150, 3.4)], (), .5, .5, .4); seamline(c, [(20, 0), (20, 26)], (), .5, .5, .4); fine(I, 1.05, .66, twill=0)
    T, c = pnt('should', S, 1712, 110, 42, 60, 6.0, 4105, smooth=2); c.ripple(.3, 7, 6); seamline(c, [(21, -2), (21, 62)], ()); stitches(c, [(21, -2), (21, 62)], (1.6,), **th); fine(T, 1.05, 1.05)
    Z, c = pnt('zip', S, 1712, 510, 46, 7, 6.6, 4106, False, .7, GOLD, 0); tp = c.rect(-3, 2., 50, 5.); c.layer(tp, '#dcae45', 1.1, tint=0, metal=1, shadow=.7); q = np.abs((c.x / 1.84) % 1 - .5); g = tp * sstep(.28, .38, q); c.H -= .9 * g; c.D *= 1 - .5 * g; e = np.exp(-((c.y - 3.5) / .32) ** 2); c.H -= .5 * e; c.D *= 1 - .35 * e; [ink(c, [(-2, y), (48, y)], .4, .45) for y in (1.9, 5.1)]; Z.done(dirt=0, wear=.3, rough=.45, pad=8)
    W, c = pnt('welt', S, 1712, 600, 34, 7, 8, 4107, False, 1.); c.H += .8 * np.sin(np.pi * S01(c.y / 7)); stitches(c, [(0, 1.6), (34, 1.6)], (0,), **th); stitches(c, [(0, 5.4), (34, 5.4)], (0,), **th); fine(W, 1.08, .95, twill=.015)
    Q = P['metal'] = Piece(S, 1712, 700, 12, 14, 8, 4108, smooth=.8); c = Q.c; c.layer(np.ones_like(c.H), '#cfa445', 0, tint=0, metal=1); m = c.rect(3.6, 8, 8.4, 12, 1); c.layer(m, '#4b3f24', -.6, tint=0, metal=0, shadow=0); c.hem(1 - m, 1, .5); Q.done(dirt=.05, wear=.4, pad=8)
    lining(S, 1880, 700, 4109)
def paint_l4():
    A, c = split('cap', B, [(18, 8), (1042, 8)], 256, 70, 7.8, 4201, 2.5); c.ripple(.35, 10, 5)
    for u, w, d, q in ((118, 8, -30, 14), (122, 14, -24, 26), (126, 24, -14, 26), (198, 8, 30, 12), (194, 16, 22, 24), (190, 28, 12, 22), (84, 30, 12, 12), (232, 28, -12, 13), (150, 30, 12, 11)): crease(c, u, w, u + d, w + q, 1.7, 2.3, .08)
    gather(c, 63, 9, 30, 43, 1.0); y = 45.5; seamline(c, [(-2, y), (258, y)], (1.6,), .5, .8, .45)
    for x in (32, 160): seamline(c, [(x, 0), (x, 70)], (1.6, 3.1))
    m = c.rect(-9, 63.4, 270, 80); c.layer(m, CLO, 1., keep=.45, shadow=.65, sr=2); ink(c, [(-2, 63.4), (258, 63.4)], .6, .5); stitches(c, [(-2, 63.4), (258, 63.4)], (1.6,)); fine(A)
    G, c = pnt('pok', B, 1010, 580, 30, 28, 10, 4202, smooth=1.7); c.ripple(.4, 6, 4)
    for x, s in ((10, 1), (20, -1)): f = c.rect(x - 2.2, -4, x + 2.2, 40); c.H -= .9 * f; ink(c, [(x - 2.2, 0), (x - 2.2, 28)], .5, .5); ink(c, [(x + 2.2, 0), (x + 2.2, 28)], .5, .45)
    c.D *= 1 - .4 * sstep(13, 9, c.y); crease(c, 3, 22, 8, 13, 1.1, 1.8); crease(c, 27, 23, 22, 14, 1.1, 1.8); stitches(c, [(1.7, 0), (1.7, 26), (28.3, 26), (28.3, 0)], (0,)); fine(G, 1.02, .9, twill=.02)
    F, c = pnt('pof', B, 1340, 580, 32, 12.5, 10, 4203, smooth=1.4); c.ripple(.3, 6, 4); e = np.minimum(np.minimum(c.x, 32 - c.x), 12.5 - c.y); m = sstep(1.5, 1.2, e); c.H -= .4 * m; stitches(c, [(2.2, 0), (2.2, 10.3), (29.8, 10.3), (29.8, 0)], (0,)); button(c, 16, 7.4); fine(F, 1.06, 1.0, twill=.02)
    N, c = pnt('leg', B, 18, 980, 128, 18, 7.2, 4204, False, 1.6); c.ripple(.35, 5, 7); [crease(c, x, 6, x + 13, 12, 1.0, 2.0) for x in (12, 44, 82, 108)]; ink(c, [(32, 0), (32, 18)], .5, .35); c.D *= 1 - .3 * sstep(7, 1, c.y); fine(N, 1.05, .92, twill=.015)
    W, c = pnt('wrp', B, 18, 580, 128, 28, 7.2, 4205, False, 1.0, BONE, 0); bandage(c, 6, 9, 3.4); r = np.random.default_rng(5)
    for y in (0.6, 27.2): [ink(c, [(x, y - 1.2), (x + r.uniform(-.5, .5), y + 1.4)], .22, .4) for x in np.arange(1, 128, 1.7)]
    [ink(c, [(x, y), (x + r.uniform(5, 13), y + r.uniform(-1, 1))], .16, .22) for x, y in zip(r.uniform(0, 128, 26), r.uniform(0, 28, 26))]; clean(W, 1.0, .92, dirt=.12, rough=.9, pad=14)
    shoe_paint(B, 18, 1140, 4206); tread(B, 1490, 725, 4209); toe_paint(B, 1880, 800, 4211); import json; json.dump([1874, 794, 82, 112], open(f'{R}/models/hq_{B}_neutral.json', 'w'))
    X, c = pnt('hip', B, 18, 1640, 256, 40, 7.6, 4210, True, 2.2); c.ripple(.35, 9, 6); m = c.rect(-9, -3, 270, 9); c.layer(m, CLO, 1.3, keep=.6, shadow=.7); c.hem(m, 1.1, .6); ink(c, [(-2, 9), (258, 9)], .5, .5); stitches(c, [(-2, 9), (258, 9)], (-1.6,)); stitches(c, [(-2, 1.6), (258, 1.6)], (0,)); xs = 256 / 384
    for x in (90, 166, 260, 320, 380): panel(c, [((x - 3) * xs, -3), ((x + 3) * xs, -3), ((x + 3) * xs, 11), ((x - 3) * xs, 11)], 1.0, (), shadow=.7)
    seamline(c, [(128 * xs, 9), (128 * xs, 40)], (1.6,)); stitches(c, [(140 * xs, 9), (140 * xs, 26), (130 * xs, 34)], (0,)); button(c, 131 * xs, 4.6, 1.9)
    for d in (1, -1): seamline(c, [((128 + 34 * d) * xs, 9), ((128 + 58 * d) * xs, 34)], (1.5,)); crease(c, (128 + 4 * d) * xs, 36, (128 + 26 * d) * xs, 24, 1.6, 2.2)
    for x in (288, 352): panel(c, [((x - 16) * xs, 14), ((x + 16) * xs, 14), ((x + 15) * xs, 40), ((x - 15) * xs, 40)], 1.0, (1.5,))
    fine(X, 1.04, .98)
def hood(M):
    """as in leaf_4, on the new painting; lining mirrored in the middle of the back"""
    from scipy.interpolate import CubicSpline, PchipInterpolator
    HD = L4.HD; K = np.concatenate([HD[:0:-1] * [-1, 1, 1], HD]); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K[:, 3:5].mean(1), axis=0), axis=1))]; l /= l[-1]; q = np.unique(np.r_[np.linspace(0, 1, 27), .5]); G = PchipInterpolator(l, K, axis=0)(q); mid_ = len(q) // 2
    rows = np.array([0, 1, 2, 2.7, 3.1, 3.5, 4, 4.5, 5, 5.5, 6, 7]); G = CubicSpline(np.arange(8), G, axis=1)(rows).transpose(1, 0, 2); G[-1] = PchipInterpolator(l, K[:, 7], axis=0)(q); p, i = P['hood'], P['hoodin']; u = 2 + q * 296; vo = np.array([1, 5.5, 10, 16, 23, 31, 40, 49, 61]); O = G[3:].copy(); mid = MED(p)
    n = np.cross(np.gradient(O, axis=1), np.gradient(O, axis=0)); n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9; n *= np.sign((n[4, mid_] * [0, 0, 1]).sum()); r = np.array([p.rel(u, np.full(len(u), y)) - mid for y in vo]); r[0] = r[-1] = 0; O += n * (r * 1.0)[..., None]; O[1:3] += n[1:3] * .022          # rolled edge
    face(M, O[:4], p.uv(u, 0)[0], p.uv(0, vo[:4])[1], 'c'); L4.grid_out(M, O[3:], p.uv(u, 0)[0], p.uv(0, vo[3:])[1]); a = G[:4]; a[3] = O[0]; L4.grid_out(M, a, i.uv(149 - np.abs(q - .5) * 2 * 146, 0)[0], i.uv(0, np.array([25, 17, 8, 1]))[1], -1)
YK = .60; JH = [(1.02, .080, .080), (.62, .128, .108), (.1, .134, .112), (-.45, .134, .124), (-.68, .150, .142), (-.755, .140, .132), (-.765, .156, .150), (-.80, .158, .152), (-.99, .136, .132), (-1.015, .140, .136), (-1.035, .115, .112)]
def hoodjacket():
    M = Mesh('HoodJacket', 'Torso'); ys = [1.02, .90, L4.APEX, .62, .44, .24, .02, -.20, -.42, -.60, -.70, -.755, -.765, -.82, -.94, -1.015, -1.035]
    bs = open_body(M, P['jkt'], JH, ys, vneck(L4.APEX, .24), line=2, back=dict(ys=[1.02, .90, .75, YK + .012, YK - .012] + ys[4:], step=(YK, .026))); tops(M, x0=.36, x1=1.045, lift=0, z=.565); strip3(M, 'zip', [on(bs, 0, y, .004) for y in np.linspace(-1.02, .70, 11)], [(0, 0, -1)] * 11, .095, .022, sub=0, rep=46)
    z = on(bs, 0, .66, .02)[2]; pillow(M, P['metal'], A3(0, .69, z - .010), (.080, .10, .05), n=(3, 3), gain=0); pillow(M, P['metal'], A3(0, .565, z - .016), (.062, .19, .032), n=(3, 3), gain=0)
    for s in (1, -1): c_ = A3(*on(bs, s * .625, -.445, .012)); pillow(M, P['welt'], c_, (.50, .095, .05), rot_y(-4 * s) @ rot_z(-71 * s), (4, 2), .4, edge=.5)
    return M.finish(54)
def hooddown():
    M = Mesh('HoodDown', 'Torso'); hood(M); return M.finish(54)          # a part of its own: hidden under a raised hood or a cowl
hoodsleeve = lambda M: sleeve2(M, P['slv'], [(1.0, .030), (.90, .062), (.60, .088), (.25, .124), (.142, .130), (.135, .152), (.04, .164), (.01, .158), (-.005, .142)], [1.0, .93, .80, .64, .48, .32, .20, .142, .130, .07, .01, -.005])
def cargo(M):
    G = limb2(M, P['cap'], LT2, [1.0, .84, .66, .48, .30, .16, .06, .012, .0, -.04, -.07], limb_off([(1.0, .040), (.7, .058), (.3, .080), (.06, .116), (.012, .100), (.0, .088), (-.04, .092), (-.07, .078)], .55), 1.0, gain=.95, line=2, kv=1.018); capring(M, P['cap'], G[0])
def cargopocket(M):
    x = .5 + .085; pillow(M, P['pok'], A3(x - .045, .42, .0), (.58, .56, .185), rot_y(-90) @ rot_x(-2), (6, 5), 1.2); pillow(M, P['pof'], A3(x - .02, .665, .0), (.64, .22, .205), rot_y(-90) @ rot_x(-3), (5, 3), .9, edge=.7)
def legging(M): sheet(M, Half(P['leg']), .5, .5, LQ, [.03, .02, -.10, -.24, -.25], limb_off([(.03, .030), (-.25, .032)], .6), .03, gain=.5, tuck=(1, 1))
def shinwrap(M):
    p = Half(P['wrp']); rag = lambda t, y: y + (.014 * np.sin(t * 9.1) + .010 * np.sin(t * 17.3)) * (y > -.21); ys = [-.195, -.205, -.25, -.30, -.35, -.40, -.45, -.50, -.55, -.60, -.61]; T = sorted(set(LQ) | {.35, .65, 1.1, 2.2, 2.5, 2.8, 3.4, 3.6}); sheet(M, p, .5, .5, T, ys, limb_off([(-.19, .040), (-.61, .036)], .62), -.195, gain=1.4, tuck=(1, 0), yf=rag, med=float(np.percentile(p.S, 25)) / U)
opensandal = lambda M: sandal2(M, P['upp'], P['cuf'], P['sol'], P['trd'])
B4H = dict(HoodJacket=(hoodjacket, S), HoodDown=(hooddown, S), **two(S, 'HoodSleeve', 'Arm', hoodsleeve))
B4L = dict(CargoHip=(lambda: hipshell('CargoHip', P['hip'], y0=-.44, o=.036), B), **two(B, 'CargoShort', 'Leg', cargo), **two(B, 'CargoPocket', 'Leg', cargopocket), **two(B, 'Legging', 'Leg', legging), **two(B, 'ShinWrap', 'Leg', shinwrap), **two(B, 'OpenSandal', 'Leg', opensandal), **two(B, 'BareToes', 'Leg', lambda M: toes(M, P['toe'])))
def shirt4(t, l):
    """fishnet shirt with a round neck and long sleeves, bands at the edges"""
    nk = [(94, -6), (162, -6), (152, 11), (128, 17), (104, 11)]; m = t.rect(-9, -9, 400, 122) * (1 - t.poly(nk, .3)); net(t, m, 8., 1.4, '#6f6f74'); k = t.poly([(90, -6), (166, -6), (155, 14), (128, 21), (101, 14)], .3) * (1 - t.poly(nk, .3)) + t.rect(192, -9, 400, 3); k = np.clip(k + t.rect(-9, 118, 400, 124), 0, 1); t.layer(k, '#7c7c80', 1, shadow=.3); t.hem(k, 1, .6)
    m = l.rect(-9, -9, 270, 92); net(l, m, 8., 1.4, '#6f6f74'); k = l.rect(-9, 88, 270, 95); l.layer(k, '#7c7c80', 1, shadow=.3); l.hem(k, 1, .6)
def pants4(t, l):
    k = t.rect(-9, 88, 400, 140); t.layer(k, '#d8d8d8', 0); k = l.rect(-9, 60, 270, 82); l.layer(k, '#3a5190', 0); k = l.rect(-9, -9, 270, 67); l.layer(k, '#d8d8d8', 0); l.ripple(.5, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf4', shirt4, pants4)
    if 'low' not in sys.argv: run('leaf4hd', {S: (2048, 2048)}, [paint_h4], B4H, [])
    SETS.clear()
    if 'top' not in sys.argv: run('leaf4low', {B: (2048, 2048)}, [paint_l4], B4L, [])
