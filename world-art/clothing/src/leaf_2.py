"""Leaf 2, open vest (draft 2). Parts: OpenVest, FitSleeveR/L, CapriR/L, HipPouch (band and back pouch), ThighKit (right leg: bandage, strap, holster). Feet: WrapSandal of leaf_1. Drawn: leaf2_shirt, leaf2_pants."""
from draft import *
S = 'd2'
def paint_2():
    J, c = pnt('ves', S, 0, 0, 384, 106, K6, 1201, True, 2.4); c.ripple(.35, 9, 5); v = lambda y: (1.02 - y) * 64
    for x in (70, 186): d = 1 if x < 128 else -1; crease(c, x, 46, x + 14 * d, 62, 1.4, 2.4, .1 * d); crease(c, x, 72, x + 22 * d, 64, 1.5, 2.3, .12 * d)
    crease(c, 296, 82, 344, 82, 2.2, 2.6, .16); crease(c, 300, 90, 326, 92, 1.1, 2.); [crease(c, x, 44, x + 20 * d, 62, 1.6, 2.4, .12 * d) for x, d in ((260, 1), (380, -1))]; crease(c, 268, 70, 284, 78, 1.1, 2.1)
    yk = c.poly([(192, -4), (388, -4), (388, v(.42)), (320, v(.38)), (192, v(.42))], .25); c.layer(yk, CLO, 1.3, keep=1, shadow=.6, sr=1.8); c.seam([(256, v(.42) - 2.2), (320, v(.38) - 2.2), (384, v(.42) - 2.2)], .5, .45, True, 0)
    for a, b in (((66, 26), (104, 17)), ((190, 26), (152, 17))): c.seam([a, b], .7, .55, True, 1.5, True)
    for e in ([(103, -4), (102.4, 110)], [(153, -4), (153.6, 110)]): d, _, _ = c.dist(e); m = sstep(5.2, 4.6, np.abs(d)); c.layer(m, CLO, 1.0, shadow=.45); c.hem(m, 1.1, .7); s = -1 if e[0][0] < 128 else 1; c.seam([(e[0][0] + s * 3.2, -4), (e[1][0] + s * 3.2, 110)], .45, .42, True, 0)
    m = c.rect(-9, v(-.34), 393, 120); c.layer(m, CLO, 1.4, keep=.6, shadow=.55); c.hem(m, 1.3, .7); c.seam([(-2, v(-.34) + 2.2), (386, v(-.34) + 2.2)], .45, .45, True, 0); c.seam([(-2, 100.5), (386, 100.5)], .5, .45, True, 0); [c.seam([(x, 0), (x, 106)], .6, .5, True, 1.4, True) for x in (32, 224)]; clean(J)
    A, c = pnt('slf', S, 0, 585, 256, 100, 4, 1202, True, 2.4); c.ripple(.35, 9, 5); r = np.random.default_rng(7)
    for i in range(7): x = i * 36 + r.uniform(-9, 9); y = r.uniform(48, 68); crease(c, x, y, x + r.uniform(12, 20), y + r.choice([-1, 1]) * r.uniform(5, 13), 1.2, 2.5, r.uniform(-.08, .08))
    for i in range(6): x = i * 42 + r.uniform(-7, 7); crease(c, x, r.uniform(12, 22), x + r.uniform(8, 16), r.uniform(28, 36), 1.3, 2.3, .1)
    c.seam([(-2, 5), (258, 5)], .5, .5, True, 1.4); c.seam([(160, 0), (160, 100)], .5, .5, True, 1.4); hemline(c, 91, 6); clean(A, 1.04, .92)
    capri_paint('cap', S, 1040, 585, 3.9, 1203)
    W, c = pnt('wst', S, 0, 1005, 384, 10, K6, 1204, True, 1.2); c.H += 1.0 * np.sin(np.pi * S01(c.y / 10)) ** .5; [c.seam([(-2, y), (386, y)], .4, .42, True, 0) for y in (2, 8)]; clean(W, 1.05, .98)
    L, c = pnt('collar', S, 16, 1080, 200, 27, 4.4, 1205, smooth=1.8); c.ripple(.4, 4, 9); c.H += 1.4 * np.sin(np.pi * S01(c.y / 27)); crease(c, 84, 21, 122, 21, 1.4, 2.2); m = c.rect(-3, -3, 210, 3.4); c.hem(m, 1.2, .9); c.seam([(0, 5), (200, 5)], .45, .45, True, 0); c.seam([(0, 23.5), (200, 23.5)], .6, .5, True, 1.4); clean(L, 1.06, .95)
    I, c = pnt('collarin', S, 16, 1215, 200, 20, 2.8, 1206, smooth=2, col='#b8b8b8'); c.ripple(.5, 3, 7); clean(I, 1., .62)
    T, c = pnt('should', S, 910, 1080, 42, 60, 4.0, 1207, smooth=2); c.ripple(.35, 7, 6); c.seam([(33, -2), (33, 62)], .6, .5, True, 1.5, True); clean(T, 1.05, 1.05)
    B, c = pnt('pok', S, 1100, 1080, 30, 36, 7, 1208, smooth=1.6); c.ripple(.3, 5, 3)
    for a, b in ((1.5, 10), (10, 20), (20, 28.5)): f = S01((c.x - a) / (b - a)); q = (c.x >= a) * (c.x < b); c.H += 1.5 * np.sin(np.pi * f) ** .55 * q; c.D *= 1 - .34 * q * np.exp(-(np.minimum(f, 1 - f) * (b - a) / .8) ** 2)
    c.seam([(1.8, 0), (1.8, 34), (28.2, 34), (28.2, 0)], .5, .42, True, 0); clean(B, 1.02, .93)
    F, c = pnt('pof', S, 1330, 1080, 31, 13, 7, 1209, smooth=1.4); e = np.minimum(np.minimum(c.x, 31 - c.x), 13 - c.y); m = sstep(1.9, 1.5, e); c.layer(m, CLO, .7, shadow=.3); [rivet2d(c, x, 9.2, 1.1, '#8c8f8a') for x in (6, 15.5, 25)]; c.seam([(2.6, 0), (2.6, 10.4), (28.4, 10.4), (28.4, 0)], .35, .4, True, 0); clean(F, 1.06, 1.0)
    bag('bag', S, 1330, 1190, 1660, 1080, 44, 26, 7, 1210, '#857973', '#6c615c')
    H, c = pnt('hol', S, 1660, 1210, 22, 34, 7, 1212, False, 1.6, '#30333c', 0); c.H += .6 * np.sin(np.pi * S01(c.x / 22)) ** .5; m = c.rect(-2, -2, 24, 11); c.layer(m, '#363a44', 1.2, tint=0, shadow=.7); c.hem(m, 1, .6); c.seam([(2, 0), (2, 32), (20, 32), (20, 0)], .5, .42, True, 0); m = c.rect(7, 7, 15, 13.5, 1.2); c.layer(m, '#23262d', .9, tint=0, shadow=.5); c.hem(m, .8, .4); clean(H, 1.05, .95, rough=.66)
    W, c = pnt('bin', S, 16, 1290, 128, 27, 7, 1213, False, 1.0, BONE, 0); bandage(c, 5, 9, 1.8); clean(W, 1.0, .97, dirt=.05, rough=.88)
    K, c = pnt('stb', S, 16, 1490, 128, 7, 7, 1214, False, .9, '#2b2e36', 0); c.H += .8 * np.sin(np.pi * S01(c.y / 7)) ** .5; [c.seam([(0, y), (128, y)], .35, .4, True, 0) for y in (1.5, 5.5)]; clean(K, 1, 1, rough=.7)

    N, c = pnt('hpc', S, 0, 1560, 384, 30, K6, 1215, True, 2.2); c.ripple(.35, 10, 6); c.seam([(128, 0), (128, 30)], .7, .55, True, 1.5); [crease(c, *q) for q in ((126, 27, 104, 15, 1.5, 2.4), (130, 27, 152, 16, 1.5, 2.4), (318, 27, 296, 16, 1.3, 2.4), (322, 27, 344, 15, 1.3, 2.4))]; [c.seam([(x, 0), (x, 30)], .55, .5, True, 1.4) for x in (32, 224, 320)]; clean(N, 1.05, 1.02)
W_ = lambda y: float(np.interp(y, [-.60, .2, .75, 1.0], [.43, .42, .40, .36]))
VST = [(1.02, .095, .095), (.72, .140, .112), (.42, .150, .112), (.05, .122, .105), (-.30, .125, .125), (-.60, .150, .150)]
def openvest():
    M = Mesh('OpenVest', 'Torso'); ys = [1.02, .84, .66, .46, .41, .37, .22, .04, -.14, -.31, -.355, -.48, -.57, -.605]
    def warp(T, y): v = W_(y); r = (T > 1.03) & (T <= 2); l = (T > 2) & (T < 2.97); return np.where(r, 1.03 + (T - 1.03) * (2 - v - 1.03) / .97, np.where(l, 2.97 - (2.97 - T) * (2.97 - 2 - v) / .97, T))
    bs = open_body(M, P['ves'], VST, ys, warp, side=.055, line=3, th=.085); tops(M, x0=.36, x1=1.07, lift=.008, z=.57); stand(M, 1.47, 1.26, (.645, .66), (.745, .745), 147, th=.07)
    for q in (1, -1):
        c_ = A3(*on(bs, q * .735, .33, -.02)); r = rot_y(-7 * q); pillow(M, P['pok'], c_, (.47, .52, .15), r, (7, 4), 1.1); pillow(M, P['pof'], c_ + r @ A3(0, .185, -.085), (.50, .20, .10), r @ rot_x(-4), (5, 3), .8, edge=.6)
    return M.finish(54)
def hippouch():
    M = Mesh('HipPouch', 'Torso'); T = [.02, .5, .97, 1.03, 1.35, 1.7, 2.0, 2.3, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]
    sheet(M, P['wst'], 1, .5, T, [-.585, -.597, -.665, -.735, -.747], lambda t, y: 0 * t + .082, -.585, gain=.8, tuck=(1, 1)); r = rot_y(180); c_ = A3(0, -.67, .575); pillow(M, P['bag'], c_, (.72, .43, .25), r, (5, 4)); pillow(M, P['bagf'], c_ + r @ A3(0, .095, -.155), (.755, .26, .13), r @ rot_x(-3), (5, 3), edge=.6)
    return M.finish(54)
def thighkit():
    M = Mesh('ThighKit', 'Right Leg'); T = LQ; wrapped(M, P['bin'], [(.62, .062), (.20, .068)], .62, .20, 12, .62); sheet(M, P['stb'], .5, .5, T, [.465, .455, .41, .365, .355], limb_off([(.5, .096)], .62), .465, gain=.6, tuck=(1, 1), fold=True)
    pillow(M, P['hol'], A3(.555, .41, 0), (.36, .60, .17), rot_y(-90), (4, 5)); return M.finish(54)
def caprihip():
    M = Mesh('CapriHip', 'Torso'); e = None; T = [.02, .5, .97, 1.03, 1.35, 1.7, 2.0, 2.3, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]; sheet(M, P['hpc'], 1, .5, T, [-.54, -.552, -.70, -.85, -1.0], lambda t, y: 0 * t + float(np.interp(np.mean(y), [-1., -.54], [.040, .036])), -.54, gain=lambda y: .6 * float(S01((y + 1.0) / .1)), tuck=(1, 0)); T_ = np.array(T); x, z = outline(T_, 1, .5, 0 * T_ + .040); e = np.stack([x, 0 * x - 1.0, z], 1); p = P['hpc']; face(M, [e, e * [.97, 1, .97] - [0, .022, 0], e * [.02, 1, .02] - [0, .03, 0]], p.uv(T_ * U, 0)[0], p.uv(0, np.array([28., 24., 8.]))[1], (0, -1, 0)); return M.finish(56)
def fitsleeve(M): sleeve_(M, P['slf'], [(1.0, .026), (.86, .042), (.40, .046), (.05, .042), (-.30, .040), (-.50, .044), (-.535, .040)], [1.0, .93, .78, .58, .40, .22, .08, -.06, -.22, -.38, -.47, -.535], inner=.5, line=1, th=.03)
capri = lambda M: legtop(M, P['cap'], sheet(M, P['cap'], .5, .5, LT, [1.0, .84, .62, .40, .20, .08, .00, -.05, -.12, -.17, -.195], limb_off([(1.0, .040), (.6, .042), (.2, .046), (.02, .044), (-.08, .070), (-.195, .090)], .55), 1.0, gain=.7, line=2)[0])
B2 = dict(OpenVest=(openvest, S), HipPouch=(hippouch, S), ThighKit=(thighkit, S), CapriHip=(caprihip, S), **two(S, 'FitSleeve', 'Arm', fitsleeve), **two(S, 'Capri', 'Leg', capri))
def shirt2(t, l):
    for c in (t, l): c.layer(np.ones_like(c.H), '#d8d8d8', 0); c.ripple(.5, 9, 6)
    [crease(t, *q) for q in ((108, 60, 122, 66, 1.4, 2.2), (150, 62, 136, 70, 1.4, 2.2), (112, 92, 126, 96, 1.2, 2.2), (148, 100, 134, 94, 1.2, 2.2))]; t.seam([(100, 5), (156, 5)], .6, .5, True, 1.4); l.cut(l.rect(-9, 96, 270, 140))
def pants2(t, l):
    k = t.rect(-9, 90, 400, 140); t.layer(k, '#d8d8d8', 0); t.seam([(128, 90), (128, 128)], .6, .5, True, 1.4); [crease(t, *q) for q in ((126, 124, 108, 112, 1.5, 2.2), (130, 124, 148, 113, 1.5, 2.2))]; k = l.rect(-9, -9, 270, 74); l.layer(k, '#d8d8d8', 0); l.ripple(.5, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf2', shirt2, pants2)
    run('leaf2', {S: (2048, 2048)}, [paint_2], B2, [])
