"""Leaf 3, wrap top (draft 3). Parts: WrapTop (torso, with its short skirt), SideSash, SashTailL (left leg), LongGloveR/L, PuffCapriR/L, TallBootR/L. Toes of leaf_1. Drawn: leaf3_shirt, leaf3_pants (net on the shins)."""
from draft import *
S = 'd3'; NAVY = '#2b3b68'
def paint_3():
    v = lambda y: (1.02 - y) * 64; J, c = pnt('wra', S, 0, 0, 384, 138, K6, 1301, True, 2.4); c.ripple(.35, 9, 6)
    ov = c.poly([(196, -4), (148, -4), (128, 30), (100, 66), (84, 92), (84, 100), (196, 100)], .3); c.layer(ov, CLO, 1.7, keep=1, shadow=.7, sr=2.4)
    pulls(c, 92, 84, 6, -62, 6, 66, 5, 1.6, 2.8, ov); pulls(c, 188, 40, 3, 150, 200, 30, 6, 1.4, 2.4, ov); crease(c, 68, 44, 86, 58, 1.5, 2.4, .1); crease(c, 104, 84, 150, 80, 1.6, 2.5, .1); crease(c, 296, 70, 326, 80, 1.8, 2.5, .1); crease(c, 330, 36, 344, 54, 1.5, 2.3, .05); [crease(c, x, 44, x + 18 * d, 60, 1.5, 2.4, .12 * d) for x, d in ((260, 1), (380, -1))]
    r = np.random.default_rng(2); [c.fold((x, 86), (x + r.uniform(-3, 3), 86 - r.uniform(7, 15)), w=2.1, amp=1., taper=(.45, .1)) for x in np.arange(6, 384, 19) + r.uniform(-4, 4, 20)]
    [c.seam([(x, 0), (x, 100)], .55, .5, True, 1.4) for x in (32, 224)]; c.seam([(320, 2), (320, 84)], .4, .45, False)
    fl = c.poly([(60, 98), (141, 98), (143, 142), (60, 142)], .25); c.layer(fl, CLO, 1.6, keep=.8, shadow=.75, sr=2.2)                       # skirt: the front flap lies over the left side
    [c.fold((x, 142), (x + r.uniform(-3, 3), 142 - r.uniform(14, 30)), w=3.2, amp=1.1, taper=(.45, .02)) for x in np.arange(10, 384, 26)]
    for e in ([(138, 98), (140, 142)], [(70, 98), (68, 142)]): d, _, _ = c.dist(e); m = sstep(4.0, 3.5, np.abs(d)) * c.rect(-9, 98, 400, 150); c.layer(m, NAVY, 1.2, tint=0, shadow=.5); c.hem(m, 1., .6); c.seam([(e[0][0] - 2.6, 98), (e[1][0] - 2.6, 142)], .35, .4, True, 0); c.seam([(e[0][0] + 2.6, 98), (e[1][0] + 2.6, 142)], .35, .4, True, 0)
    hemline(c, 132.5, 6); clean(J, 1.04, .95)
    L, c = pnt('lap', S, 16, 760, 176, 15, K6, 1302, False, 1.2, NAVY, 0); c.H += .8 * np.sin(np.pi * S01(c.y / 15)) ** .5; c.ripple(.25, 3, 9); [c.seam([(0, y), (176, y)], .4, .42, True, 0) for y in (2.2, 12.8)]; clean(L, 1.03, .97)
    O, c = pnt('obi', S, 0, 860, 192, 24, K6, 1303, False, 1.6); drapes(c, 4, 2, 6.2, 1.5, 3.2, 1.8, .42, 192); c.ripple(.4, 4, 16); clean(O, 1.05, .95)
    K, c = pnt('knot', S, 1044, 860, 32, 32, 5, 1304, smooth=1.5); c.ripple(.8, 2.2, 7); c.H += 2.0 * np.sin(np.pi * S01(c.x / 32)) + 1.0 * np.sin(np.pi * S01(c.y / 32)); [c.fold((q, 16), (16 + (q - 16) * .2, 16 + s_ * 11), w=2.4, amp=1.6, taper=(.3, .1)) for q in (2, 30) for s_ in (1, -1)]; clean(K)
    H, c = pnt('hang', S, 1230, 860, 34, 96, 4.4, 1305, smooth=2.0); [c.fold((x, -4), (x + d, y), w=2.6, amp=1.7, taper=(.45, .02), bend=.03) for x, d, y in ((8, -3, 60), (16, 1, 84), (24, 4, 66), (12, 0, 34), (29, 3, 40))]; c.ripple(.4, 14, 5); [c.seam([(x, 0), (x, 96)], .35, .4, True, 0) for x in (1.8, 32.2)]; clean(H, 1.05, .92)
    G, c = pnt('glo', S, 0, 1010, 256, 86, 4, 1306, True, 2.3); c.ripple(.3, 9, 5); r = np.random.default_rng(12)
    for i in range(7): x = i * 36 + r.uniform(-9, 9); y = r.uniform(24, 44); crease(c, x, y, x + r.uniform(12, 20), y + r.choice([-1, 1]) * r.uniform(5, 13), 1.2, 2.5, r.uniform(-.08, .08))
    c.seam([(-2, 5), (258, 5)], .6, .5, True, 1.6); c.seam([(160, 0), (160, 86)], .5, .5, True, 1.4); c.seam([(-2, 66), (258, 66)], .45, .45, False); hemline(c, 80, 6); clean(G, 1.05, .93)
    capri_paint('cap', S, 1040, 1300, 3.9, 1307, True)
    B, c = pnt('sha', S, 0, 1380, 256, 32, 3.9, 1308, True, 1.8); c.ripple(.35, 8, 6); [crease(c, x, y, x + 22, y + d, 1.5, 2.1, .1) for x, y, d in ((70, 24, 3), (100, 28, -3), (196, 25, 3), (226, 28, -4), (20, 25, 3), (150, 27, -2), (84, 14, 5), (230, 12, 4))]; c.seam([(-2, 3), (258, 3)], .5, .5, True, 1.4); c.seam([(32, 0), (32, 32)], .5, .5, True, 1.4); clean(B, 1.04, .95, rough=.72, dirt=.08)
    V, c = pnt('upp', S, 0, 1530, 256, 24, 3.9, 1309, True, 1.8); c.ripple(.3, 5, 6); yb = lambda x: 23.6 - 8.6 * np.where((x > 64) & (x < 128), np.sin(np.pi * np.clip((x - 64) / 64, 0, 1)).clip(0) ** .45, 0); e = sstep(3.4, 2.6, yb(c.x) - c.y); c.layer(e, CLO, .9, shadow=.4); c.hem(e, 1., .6); [crease(c, x, 5, x + d, 13, 1.4, 2., .1) for x, d in ((74, 9), (118, -9), (200, 8), (248, -8))]; clean(V, 1.03, .92, dirt=.12, rough=.72)
    V, c = pnt('sol', S, 0, 1650, 256, 8, 3.9, 1310, True, .9, '#b4b4b4'); c.seam([(-2, 4), (258, 4)], .8, .45, False); c.H -= 1.0 * (np.abs((c.x / 6) % 1 - .5) < .14) * (c.y > 4.8); clean(V, 1., .85, dirt=.2, rough=.85)
    tread(S, 24, 1700, 1312, 3.2)
    T, c = pnt('should', S, 1490, 860, 42, 60, 4.4, 1311, smooth=2); c.ripple(.35, 7, 6); c.seam([(21, -2), (21, 62)], .5, .5, True, 1.4); c.hem(1 - c.rect(-9, -9, 38.6, 70), 1.2, .8); clean(T, 1.05, 1.05)

WTP = [(1.02, .070, .078), (.72, .125, .096), (.42, .145, .096), (.05, .112, .082), (-.22, .105, .095), (-.40, .100, .100), (-.55, .105, .105), (-.80, .165, .165), (-1.12, .225, .225)]
def wraptop():
    M = Mesh('WrapTop', 'Torso'); p = P['wra']; ys = [1.02, .86, .70, .56, .44, .30, .16, .02, -.12, -.26, -.40, -.52, -.62, -.78, -.95, -1.06, -1.115]; bs = surf(WTP, .045); T = [.02, .5, .97, 1.03, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 2.97, 3.03, 3.5, 3.97, 4.03, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 5.97, 6.02]
    open_body(M, p, WTP, ys, vneck(.44, .40), line=3, th=.04, gain=lambda y: .85 * float(np.interp(y, [-1.2, -.55, -.5], [.6, .6, 1]))); tops(M, x0=.36, x1=1.0, lift=-.004, z=.56)
    neckband(M, bs, 'lap', 1, .40, .40, .0, .20, -.002, .04); neckband(M, bs, 'lap', -1, .40, -.32, .56, .20, .020, .045)
    return M.finish(56)
def tail(M, x, y0, y1, w0, w1, z, v0, v1, lean, out, cut=0., close=True):
    """one hanging end in front: x, from y0 to y1, widths, depth; v0-v1 = part of the cloth used; cut = slanted end"""
    h = P['hang']; k = 6; q = np.linspace(0, 1, k); u = np.linspace(.4, h.w - .4, 7); vv = (v0 + (v1 - v0) * q) * h.h; X, Y = h.uv(u, 0)[0], h.uv(0, vv)[1]; G = np.stack([np.stack([x + (.5 - a / h.w) * (w0 + (w1 - w0) * q) + lean * q, y0 + (y1 - y0) * q + cut * q ** 3 * (a / h.w - .5), z + out * q - 2.2 * (h.rel(np.full(k, a), vv) - MED(h)) * (.4 + .6 * q)], 1) for a in u], 1)
    B_ = G + [0, 0, .035]; face(M, G, X, Y, (0, 0, -1)); face(M, B_, X, Y, (0, 0, 1))
    for i, o in ((0, 1), (-1, -1)): face(M, np.stack([G[:, i], B_[:, i]], 1), X[[i, i]], Y, (o, 0, 0))
    if close: face(M, [G[-1], B_[-1]], X, Y[[-1, -1]], (0, -1, 0))
XK, ZK = -.40, -.70                                                                      # the knot sits on the wearer's left
def sidesash():
    M = Mesh('SideSash', 'Torso'); p = P['obi']; T = [.02, .5, .97, 1.03, 1.3, 1.6, 1.9, 2.2, 2.5, 2.75, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]; ys = [-.29, -.30, -.355, -.41, -.465, -.52, -.575, -.625, -.637]
    m = lambda x: 192 - np.abs(np.abs(x) - 192); q = type('q', (), dict(w=192, h=24, S=p.S, c=p.c, rel=lambda s, x, y: p.rel(m(x), np.asarray(y) * 24 / 22.3), uv=lambda s, x, y: p.uv(m(x), np.asarray(y) * 24 / 22.3)))()
    sheet(M, q, 1, .5, T, ys, lambda t, y: np.where(side6(t), .135, .150 + .022 * bul(t)), -.29, gain=1.1, tuck=(1, 1)); K = P['knot']
    pillow(M, K, A3(XK, -.45, ZK), (.27, .34, .17), rot_z(8), (5, 5), 1.2); pillow(M, K, A3(XK + .20, -.40, ZK + .035), (.30, .24, .11), rot_z(-14), (5, 4), 1.1); pillow(M, K, A3(XK - .19, -.42, ZK + .035), (.24, .22, .10), rot_z(16), (4, 4), 1.1)
    # KuraiCloth4: both ends hang from the knot to mid thigh; the piece on the leg starts high under them, so nothing comes loose in a step
    for q in ENDS: end_(M, q, 0., (q[3] - q[5]) / (q[3] - q[4]), 0.)
    return M.finish(58)
# x, width at the top and the bottom, height at the top and the bottom, where the part on the torso stops, lean, forward at the top. The part on the leg goes on under it, up to above the hip joint: no gap in a step, nothing through the thigh in a kick
ENDS = [(XK + .05, .30, .40, -.56, -1.78, -1.28, .04, -.035), (XK - .22, .24, .35, -.54, -1.54, -1.24, -.145, .015)]
def end_(M, q, v0, v1, leg):
    x, w0, w1, y0, y1, _, lean, z = q; L = lambda a, b, v: a + (b - a) * v; tail(M, x + lean * v0 + leg * .5, L(y0, y1, v0) + 2 * leg, L(y0, y1, v1) + 2 * leg, L(w0, w1, v0), L(w0, w1, v1), (-.590 if leg else ZK) + z * .6, v0, v1, lean * (v1 - v0), -.075 if leg else -.012, .20 * leg)          # KuraiCloth5: the end lies on the thigh, so it does not float off it in a slide
def sashtail():                                                                          # swings with the left leg (its middle is at x -.5, so x + .5 here)
    M = Mesh('SashTailL', 'Left Leg'); [end_(M, q, (q[3] + .74) / (q[3] - q[4]), 1., 1.) for q in ENDS]; return M.finish(58)
glove = lambda M: sheet(M, P['glo'], .5, .5, LT, [.50, .488, .40, .24, .10, -.04, -.18, -.34, -.54, -.70, -.79, -.80], limb_off([(.50, .050), (.40, .038), (0, .038), (-.35, .036), (-.55, .040), (-.80, .046)], .55), .50, gain=.7, tuck=(1, 1))
puff = lambda M: legtop(M, P['cap'], sheet(M, P['cap'], .5, .5, LT, [1.0, .84, .62, .40, .20, .08, .01, -.05, -.11, -.17, -.205, -.215], limb_off([(1.0, .024), (.6, .042), (.2, .052), (.03, .050), (-.07, .098), (-.14, .118), (-.19, .095), (-.215, .045)], .6), 1.0, gain=.8, tuck=(0, 1))[0])
def boot(M): sheet(M, P['sha'], .5, .5, LQ, [-.40, -.412, -.50, -.58, -.64, -.69, -.75], limb_off([(-.40, .050), (-.55, .044), (-.66, .050), (-.70, .066), (-.75, .060)], .7), -.40, gain=.8, tuck=(1, 0)); sandal(M, P['upp'], None, P['sol'], top=-.66)
B3 = dict(WrapTop=(wraptop, S), SideSash=(sidesash, S), SashTailL=(sashtail, S), **two(S, 'LongGlove', 'Arm', glove), **two(S, 'PuffCapri', 'Leg', puff), PuffHip=(lambda: hipshell('PuffHip', P['cap'], o=.028), S), **two(S, 'TallBoot', 'Leg', boot))
def shirt3(t, l):
    k = t.poly([(-9, -9), (400, -9), (400, 140), (-9, 140)], .3) * (1 - t.poly([(100, -6), (156, -6), (128, 34)], .4)); t.layer(k, '#dcdcdc', 0); t.ripple(.5, 9, 6, k); [crease(t, *q) for q in ((292, 70, 326, 82, 1.5, 2.3), (90, 80, 120, 60, 1.4, 2.3))]
def pants3(t, l):
    k = t.rect(-9, 90, 400, 140); t.layer(k, '#d8d8d8', 0); k = l.rect(-9, -9, 270, 76); m = l.rect(-9, 74, 270, 98); net(l, m, 8., 1.4, '#55565c'); l.layer(k, '#d8d8d8', 0); l.ripple(.5, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf3', shirt3, pants3)
    run('leaf3', {S: (2048, 2048)}, [paint_3], B3, [])
