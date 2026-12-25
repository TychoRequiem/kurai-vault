"""Leaf 4, hooded jacket (draft 4). Parts: HoodJacket (torso with the hood, down), HoodSleeveR/L, CargoShortR/L, KneeWrapR/L. Feet: WrapSandal and Toes of leaf_1. Drawn: leaf4_shirt (net sleeves), leaf4_pants."""
from draft import *
S = 'd4'; GOLD = '#c59434'
def paint_4():
    v = lambda y: (1.02 - y) * 64; J, c = pnt('jkt', S, 0, 0, 384, 134, K6, 1401, True, 2.4); c.ripple(.35, 9, 6)
    for x, d in ((64, 1), (192, -1)): crease(c, x + 4 * d, 36, x + 26 * d, 54, 1.8, 2.4, .12 * d); crease(c, x + 2 * d, 44, x + 18 * d, 70, 1.4, 2.3, .14 * d)
    for x, d in ((256, 1), (384, -1)): crease(c, x + 4 * d, 38, x + 30 * d, 58, 1.8, 2.5, .12 * d); crease(c, x + 2 * d, 48, x + 18 * d, 74, 1.4, 2.2, .1 * d)
    crease(c, 78, 104, 116, 98, 1.6, 2.4, .12); crease(c, 142, 98, 180, 106, 1.5, 2.4, .12); crease(c, 290, 96, 348, 100, 1.8, 2.5, .14); crease(c, 300, 106, 330, 108, 1.1, 2.)
    for d, x in ((1, 80), (-1, 176)): c.seam([(x + 9 * d, 78), (x - 1 * d, 108)], .9, .6, True, 1.8, True); c.seam([(x + 9 * d, 78), (x + 5 * d, 76.5)], .8, .55, True, 1)          # slanted pockets
    [c.seam([(x, 0), (x, 113)], .55, .5, True, 1.4) for x in (32, 224)]
    yb = v(-.77); b = c.rect(-9, yb, 393, 150); c.layer(b, GOLD, 1.3, tint=0, shadow=.6); c.hem(b, 1.3, .7); r = np.random.default_rng(4)
    [c.fold((x, yb - 1), (x + r.uniform(-3, 3), yb - r.uniform(7, 14)), w=2.1, amp=1.0, taper=(.45, .1)) for x in np.arange(6, 384, 17) + r.uniform(-4, 4, 23)]; [c.fold((x, yb + 1), (x + r.uniform(-1, 1), yb + r.uniform(6, 12)), w=1.8, amp=.5, taper=(.45, .1)) for x in np.arange(4, 384, 13) + r.uniform(-3, 3, 30)]
    c.seam([(-2, yb + 2.2), (386, yb + 2.2)], .45, .42, True, 0); c.seam([(-2, 129.5), (386, 129.5)], .5, .45, True, 0); clean(J, 1.05, .95)
    A, c = pnt('slv', S, 0, 730, 256, 66, 4.0, 1402, True, 2.3); c.ripple(.35, 8, 5)
    for x, y, x1, y1 in ((20, 24, 42, 42), (76, 12, 92, 32), (108, 14, 118, 38), (128, 16, 150, 38), (166, 22, 186, 36), (200, 12, 214, 34), (236, 16, 246, 40), (52, 40, 74, 52), (140, 46, 160, 54), (214, 44, 234, 54)): crease(c, x, y, x1, y1, 1.6, 2.4, .12)
    c.seam([(-2, 5), (258, 5)], .6, .5, True, 1.5, True); c.seam([(160, 0), (160, 66)], .5, .5, True, 1.4); hemline(c, 59, 6); clean(A)
    capri_paint('cap', S, 1040, 730, 3.9, 1403)
    H, c = pnt('hood', S, 16, 1060, 300, 62, 4.4, 1404, smooth=2.4); c.ripple(.4, 8, 6); c.seam([(150, -2), (150, 64)], .9, .6, True, 1.6, True); c.seam([(0, 4), (300, 4)], .5, .5, True, 1.6)
    for d in (1, -1): crease(c, 150 + 6 * d, 30, 150 + 46 * d, 22, 1.7, 2.6, -.12 * d); crease(c, 150 + 8 * d, 44, 150 + 62 * d, 34, 1.9, 2.8, -.14 * d); crease(c, 150 + 70 * d, 40, 150 + 104 * d, 28, 1.4, 2.4, -.1 * d); crease(c, 150 + 96 * d, 48, 150 + 130 * d, 34, 1.3, 2.3, -.1 * d)
    clean(H, 1.08, .84)
    I, c = pnt('hoodin', S, 16, 1360, 300, 26, 2.8, 1405, smooth=2, col=GOLD, tint=0); c.ripple(.5, 4, 7); [crease(c, x, 22, x + 12, 8, 1.2, 2.4) for x in (50, 95, 140, 185, 235)]; clean(I, 1.04, .74)
    T, c = pnt('should', S, 1360, 1060, 42, 60, 4.4, 1406, smooth=2); c.ripple(.35, 7, 6); c.seam([(21, -2), (21, 62)], .5, .5, True, 1.4); clean(T, 1.05, 1.05)
    B, c = pnt('pok', S, 1580, 1060, 27, 28, 7, 1407, smooth=1.8); c.ripple(.4, 6, 4); c.seam([(13.5, 0), (13.5, 28)], .8, .5, True, 1.2); c.seam([(1.8, 0), (1.8, 26), (25.2, 26), (25.2, 0)], .5, .42, True, 0); crease(c, 5, 20, 11, 12, .9, 1.8); clean(B, 1.02, .93)
    F, c = pnt('pof', S, 1580, 1275, 29, 10, 7, 1408, smooth=1.4); e = np.minimum(np.minimum(c.x, 29 - c.x), 10 - c.y); m = sstep(1.8, 1.4, e); c.layer(m, CLO, .7, shadow=.3); c.seam([(2.4, 0), (2.4, 7.8), (26.6, 7.8), (26.6, 0)], .35, .4, True, 0); clean(F, 1.06, 1.0)
    N, c = pnt('kband', S, 0, 1470, 256, 17, 3.9, 1409, True, 1.4); c.ripple(.35, 4, 7); [c.seam([(-2, y), (258, y)], .4, .42, True, 0) for y in (2, 14.6)]; clean(N, 1.04, .95)
    W, c = pnt('kwrap', S, 16, 1550, 128, 13, 7, 1410, False, 1.0, BONE, 0); bandage(c, 3, 9, 1.4); clean(W, 1.0, .95, dirt=.06, rough=.88)
    Z, c = pnt('zip', S, 1060, 1470, 100, 7, 8, 1411, False, .8, GOLD, 0); tp = c.rect(-3, 2.2, 104, 4.8); c.layer(tp, '#d9b765', 1.0, tint=0, shadow=.6); q = np.abs((c.x / 1.9) % 1 - .5); c.H -= .7 * tp * sstep(.30, .42, q); c.D *= 1 - .35 * tp * sstep(.30, .42, q); Z.done(dirt=0, wear=.2, rough=.5)
    C, c = pnt('cord', S, 1060, 1560, 60, 6, 7, 1412, False, .8, '#2f3033', 0); c.H += .9 * np.sin(np.pi * S01(c.y / 6)); C.done(weave=.03, dirt=.05)
    Q = P['metal'] = Piece(S, 1930, 1470, 12, 12, 7, 1413, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), '#b9b3a4', 0, tint=0, metal=1); Q.done(dirt=.05, wear=.3)
APEX = .78
JK4 = [(1.02, .080, .080), (.62, .128, .108), (.1, .134, .112), (-.45, .134, .124), (-.70, .158, .150), (-.77, .150, .142), (-.82, .128, .124), (-1.07, .120, .118)]
# the hood lies down: sections from the middle of the back round the right side to the top of the zip. A-D inside (gold), D-H outside
HD = np.array([
    [(0, .97, .52), (0, 1.05, .60), (0, 1.11, .72), (0, 1.14, .81), (0, 1.06, .93), (0, .80, 1.00), (0, .50, .90), (0, .37, .60)],
    [(.30, .97, .50), (.33, 1.07, .57), (.42, 1.19, .69), (.46, 1.24, .76), (.58, 1.17, .885), (.64, .92, .93), (.50, .63, .83), (.36, .50, .60)],
    [(.50, .98, .30), (.55, 1.09, .34), (.66, 1.22, .40), (.71, 1.27, .435), (.84, 1.21, .51), (.90, 1.08, .54), (.86, 1.03, .52), (.76, 1.01, .46)],
    [(.54, .98, -.02), (.57, 1.08, -.02), (.655, 1.19, -.03), (.70, 1.23, -.03), (.81, 1.18, -.03), (.86, 1.09, -.03), (.83, 1.04, -.03), (.74, 1.01, -.03)],
    [(.50, .98, -.34), (.52, 1.05, -.39), (.58, 1.13, -.46), (.615, 1.155, -.51), (.71, 1.10, -.60), (.73, 1.01, -.66), (.67, .94, -.67), (.57, .92, -.60)],
    [(.30, .96, -.53), (.30, .98, -.58), (.32, 1.00, -.65), (.345, 1.00, -.70), (.42, .945, -.755), (.45, .86, -.755), (.42, .79, -.71), (.34, .78, -.61)],
    [(.03, .82, -.575), (.03, .82, -.61), (.035, .81, -.66), (.045, .80, -.70), (.075, .765, -.722), (.09, .725, -.712), (.085, .69, -.68), (.05, .69, -.61)]], float)
def hood(M):
    from scipy.interpolate import CubicSpline, PchipInterpolator
    K = np.concatenate([HD[:0:-1] * [-1, 1, 1], HD]); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K[:, 3:5].mean(1), axis=0), axis=1))]; l /= l[-1]; q = np.unique(np.r_[np.linspace(0, 1, 25), .5]); G = PchipInterpolator(l, K, axis=0)(q)
    rows = np.array([0, 1, 2, 3, 3.5, 4, 4.5, 5, 5.5, 6, 7]); G = CubicSpline(np.arange(8), G, axis=1)(rows).transpose(1, 0, 2); G[-1] = K[:, 7][0] * 0 + PchipInterpolator(l, K[:, 7], axis=0)(q)
    p, i = P['hood'], P['hoodin']; u = 2 + q * 296; vo = np.array([1, 7, 14, 21, 30, 39, 49, 61]); O = G[3:].copy(); mid = MED(p)
    n = np.cross(np.gradient(O, axis=1), np.gradient(O, axis=0)); n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9; n *= np.sign((n[2, 12] * [0, 0, 1]).sum())
    r = np.array([p.rel(u, np.full(len(u), y)) - mid for y in vo]); r[0] = r[-1] = 0; O += n * (r * .8)[..., None]
    face(M, O[:3], p.uv(u, 0)[0], p.uv(0, vo[:3])[1], 'c'); grid_out(M, O[2:], p.uv(u, 0)[0], p.uv(0, vo[2:])[1])
    a = G[:4]; X, Y = i.uv(u, 0)[0], i.uv(0, np.array([25, 17, 8, 1]))[1]; a[3] = O[0]; grid_out(M, a, X, Y, -1)
def grid_out(M, G, X, Y, s=1):
    m = len(G[0]) // 2; a, b, d = G[1][m], G[1][m + 1], G[2][m] if len(G) > 2 else G[0][m]; n = np.cross(d - a, b - a); M.grid(G, X, Y, flip=(n[2] * s) < 0)          # at the middle of the back: +z = outside
def hoodjacket():
    M = Mesh('HoodJacket', 'Torso'); ys = [1.02, .90, APEX, .62, .46, .28, .08, -.14, -.36, -.56, -.70, -.765, -.80, -.92, -1.04, -1.07]
    bs = open_body(M, P['jkt'], JK4, ys, vneck(APEX, .24), line=2); tops(M, x0=.36, x1=1.045, lift=0, z=.565); hood(M)
    strip3(M, 'zip', [on(bs, 0, y, .004) for y in np.linspace(-1.065, .70, 11)], [(0, 0, -1)] * 11, .085, .016, sub=0, rep=100)
    z = on(bs, 0, .66, .02)[2]; pillow(M, P['metal'], A3(0, .655, z - .01), (.06, .13, .03), n=(3, 3), gain=0)
    for s in (1, -1): strip3(M, 'cord', [on(bs, s * .30, y, .012) for y in (.80, .72, .64, .56)], [(0, 0, -1)] * 4, .042, .03, sub=0)
    return M.finish(56)
hoodsleeve = lambda M: sleeve_(M, P['slv'], [(1.0, .030), (.90, .062), (.60, .088), (.25, .128), (.02, .152), (-.02, .150)], [1.0, .93, .80, .64, .48, .32, .16, .05, .0, -.02], T=LT)
def cargo(M):
    G = sheet(M, P['cap'], .5, .5, LT, [1.0, .84, .66, .48, .30, .16, .05, -.02, -.06, -.08], limb_off([(1.0, .040), (.7, .058), (.3, .078), (.05, .098), (-.03, .104), (-.08, .096)], .55), 1.0, gain=.7, line=2, kv=1.128); legtop(M, P['cap'], G[0])
    x = .5 + .082; pillow(M, P['pok'], A3(x + .035, .43, .02), (.44, .44, .13), rot_y(-90), (4, 4), 1.); pillow(M, P['pof'], A3(x + .085, .605, .02), (.47, .16, .08), rot_y(-90), (4, 3), .8, edge=.6)
def kneewrap(M): sheet(M, P['kband'], .5, .5, LQ, [.02, .01, -.11, -.23, -.24], limb_off([(.02, .040), (-.24, .044)], .6), .02, gain=.6, tuck=(1, 1)); wrapped(M, P['kwrap'], [(-.22, .030), (-.34, .033)], -.22, -.34, 5)
B4 = dict(HoodJacket=(hoodjacket, S), **two(S, 'HoodSleeve', 'Arm', hoodsleeve), **two(S, 'CargoShort', 'Leg', cargo), **two(S, 'KneeWrap', 'Leg', kneewrap), CargoHip=(lambda: hipshell('CargoHip', P['cap'], o=.036), S))
def shirt4(t, l):
    """dark shirt with net sleeves that end in a band under the elbow"""
    k = 1 - t.poly([(98, -6), (158, -6), (150, 9), (128, 14), (106, 9)], .4); t.layer(k, '#7c7c80', 1, shadow=.2); t.ripple(.5, 8, 6, k); t.seam([(98, 0), (106, 10), (128, 15.5), (150, 10), (158, 0)], .6, .5, True, 1.4); [crease(t, *q) for q in ((292, 70, 326, 82, 1.5, 2.3), (90, 80, 120, 66, 1.4, 2.3), (166, 84, 146, 72, 1.3, 2.3))]
    m = l.rect(-9, -9, 270, 101); net(l, m); k = l.rect(-9, 97, 270, 104); l.layer(k, '#7c7c80', 1, shadow=.3); l.hem(k, 1, .6)
def pants4(t, l):
    k = t.rect(-9, 90, 400, 140); t.layer(k, '#d8d8d8', 0); k = l.rect(-9, -9, 270, 63); l.layer(k, '#d8d8d8', 0); l.ripple(.5, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf4', shirt4, pants4)
    run('leaf4', {S: (2048, 2048)}, [paint_4], B4, [])
