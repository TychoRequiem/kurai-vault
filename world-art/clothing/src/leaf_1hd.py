"""Leaf 1 in HD (drawing 1-hd.png). Now only the jacket, for the HD test: ZipJacket, ZipSleeveR/L on a sheet of their own (set h1)."""
from hd import *
import leaf_1 as L1
S = 'h1'; KJ = 7.9
def paint_h1():
    v = lambda y: (1.02 - y) * 64; J, c = split('jkt', S, [(18, 8), (1032, 8), (18, 800)], 384, 98, KJ, 2101); c.ripple(.35, 9, 6)
    # folds: from the armholes and bunched over the waistband
    for x, d in ((64, 1), (192, -1)): crease(c, x + 3 * d, 44, x + 26 * d, 60, 2.0, 2.3, .12 * d); crease(c, x + 2 * d, 52, x + 17 * d, 74, 1.6, 2.1, .14 * d); crease(c, x + 30 * d, 62, x + 46 * d, 58, 1.0, 1.8)
    for x, d in ((256, 1), (384, -1)): crease(c, x + 3 * d, 46, x + 30 * d, 60, 1.9, 2.4, .12 * d); crease(c, x + 2 * d, 54, x + 19 * d, 76, 1.6, 2.2, .1 * d)
    crease(c, 92, 82, 121, 88, 1.9, 2.2, .14); crease(c, 135, 88, 166, 81, 2.0, 2.3, .14); crease(c, 74, 74, 92, 84, 1.4, 2.0); crease(c, 166, 74, 184, 66, 1.2, 2.0); crease(c, 282, 84, 312, 88, 1.9, 2.3, .14); crease(c, 328, 88, 360, 82, 1.9, 2.3, .14); crease(c, 262, 78, 280, 86, 1.4, 2.1)
    gather(c, 94, 15, 44, 3, 1.5)
    # seams: sides, back yoke, box pleat, facing beside the zip
    for x in (32, 224): seamline(c, [(x, 0), (x, 98)], (1.7, 3.2))
    yk = v(.54); m = c.rect(253, -4, 387, yk); c.layer(m, CLO, 1.2, keep=1, shadow=.6, sr=1.7); c.hem(m, 1.1, .6); ink(c, [(254, yk), (386, yk)], .5, .5); stitches(c, [(254, yk), (386, yk)], (-1.7, -3.4))
    for x, s in ((317.4, -1), (322.6, 1)): seamline(c, [(x, yk + .4), (x, 98)], (1.6 * s,), .5, .9)
    for x, s in ((121.6, 1), (134.4, -1)): stitches(c, [(x, 28), (x, 98)], (0,))
    for a, b, d in (((64, 31), (89, 28.5), 1), ((192, 31), (167, 28.5), -1)): panel(c, [(64 if d > 0 else 192, -4), (b[0], -4), (b[0], 24), (b[0] - 5 * d, 29), (a[0] - 6 * d, 32), (a[0] - 6 * d, -4)], 1.4)
    for x, d in ((256, 1), (384, -1)): panel(c, [(x - 5 * d, -4), (x + 24 * d, -4), (x + 24 * d, 17), (x + 18 * d, 23), (x - 5 * d, 24)], 1.4)
    y = 91.4; m = c.rect(-9, y, 400, 110); c.layer(m, CLO, 1.0, keep=.12, shadow=.5); c.hem(m, 1.3, .8); ink(c, [(-2, y), (386, y)], .5, .45); stitches(c, [(-2, y), (386, y)], (1.6,)); fine(J)
    # sleeve: half way round, mirrored front to back; 128 x 50
    A, c = split('slv', S, [(1040, 800), (18, 1592)], 256, 50, KJ, 2102, 2.1); c.ripple(.35, 8, 5)
    for x, y, x1, y1 in ((20, 20, 40, 34), (76, 10, 90, 30), (108, 12, 116, 34), (128, 14, 150, 32), (166, 18, 186, 30), (200, 10, 214, 32), (236, 14, 246, 36), (52, 30, 72, 40), (90, 34, 112, 40), (214, 36, 232, 41)): crease(c, x, y, x1, y1, 1.8, 2.2, .12)
    seamline(c, [(-2, 5), (258, 5)], (1.6,)); seamline(c, [(160, 0), (160, 50)], (1.6,)); y = 42.6; m = c.rect(-9, y, 270, 70); c.layer(m, CLO, 1.1, keep=.8, shadow=.55); c.hem(m, 1.3, .8); ink(c, [(-2, y), (258, y)], .5, .45); stitches(c, [(-2, y), (258, y)], (1.5, 3.0)); fine(A)
    L, c = pnt('collar', S, 1040, 1215, 200, 27, 4.9, 2103, smooth=1.7); c.ripple(.4, 4, 9); c.H += 1.2 * np.sin(np.pi * S01(c.y / 27)); [crease(c, x, 21, x + d, 11, 1.4, 2.1) for x, d in ((52, 26), (146, -24), (92, 18), (112, -16))]; seamline(c, [(0, 23.6), (200, 23.6)], (-1.6,), .6); m = c.rect(-3, -3, 210, 3.0); c.hem(m, 1.2, .9); stitches(c, [(0, 4.6), (200, 4.6)], (0,)); [stitches(c, [(x, 4.6), (x, 23)], (0,)) for x in (5, 195)]; fine(L, 1.06, .95)
    I, c = pnt('collarin', S, 1040, 1370, 200, 20, 3.2, 2104, smooth=2, col='#b0b0b0'); c.ripple(.5, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); fine(I, 1., .60, twill=0, celshade=.15)
    T, c = pnt('should', S, 1720, 1370, 42, 60, 5.0, 2105, smooth=2); c.ripple(.3, 7, 6); m = c.rect(14, -9, 60, 70); c.layer(m, CLO, 1.2, keep=1, shadow=.6); c.hem(m, 1.1, .7); ink(c, [(14, -2), (14, 62)], .5, .45); stitches(c, [(14, -2), (14, 62)], (-1.6, -3.2)); fine(T, 1.05, 1.05)
    Z, c = pnt('zip', S, 1040, 1452, 60, 7, 10, 2106, False, .7, '#7b7d80', 0); tp = c.rect(-3, 1.7, 64, 5.3); c.layer(tp, '#cfd2d4', 1.2, tint=0, metal=1, shadow=.75); q = np.abs((c.x / 1.8) % 1 - .5); g = tp * sstep(.28, .38, q); c.H -= 1.0 * g; c.D *= 1 - .62 * g; e = np.exp(-((c.y - 3.5) / .32) ** 2); c.H -= .6 * e; c.D *= 1 - .4 * e; [ink(c, [(-2, y), (62, y)], .4, .5) for y in (1.6, 5.4)]; Z.done(dirt=0, wear=.3, rough=.40)
    Q = P['metal'] = Piece(S, 1930, 1452, 12, 14, 7, 2107, smooth=.8); c = Q.c; c.layer(np.ones_like(c.H), '#c4c6c8', 0, tint=0, metal=1); m = c.rect(3.6, 8, 8.4, 12, 1); c.layer(m, '#4b4d50', -.6, tint=0, metal=0, shadow=0); c.hem(1 - m, 1, .5); Q.done(dirt=.05, wear=.4)
APEX = .56
JKH = [(1.02, .080, .080), (.72, .130, .098), (.42, .150, .098), (.05, .120, .088), (-.18, .132, .115), (-.36, .176, .168), (-.44, .176, .168), (-.49, .140, .135), (-.505, .100, .100)]
def zipjacket():
    M = Mesh('ZipJacket', 'Torso'); ys = [1.02, .86, .70, .56, .44, .26, .06, -.12, -.26, -.36, -.43, -.485, -.505]; warp = vneck(APEX, .30)
    bs = open_body(M, P['jkt'], JKH, ys, warp, line=2); shoulder(M); ce = stand(M, 1.46, 1.22, (.62, .64), (.72, .72), 151)
    h = lambda y: -.30 * S01((y - APEX) / (.98 - APEX)) ** .95; strip3(M, 'zip', [on(bs, 0, y, .006) for y in np.linspace(-.47, APEX, 8)], [(0, 0, -1)] * 8, .10, .018, sub=0, rep=60)
    for s in (1, -1): yy = np.linspace(APEX - .01, .97, 5); p_ = [on(bs, s * -h(y), y, .008) for y in yy] + [tuple(A3(s, 1, 1) * q - A3(0, 0, .012)) for q in ce[2:]]; strip3(M, 'zip', p_, [(-s * .25, 0, -1)] * len(p_), .062, .014, sub=0, rep=60)
    z = on(bs, 0, APEX - .03, .02)[2]; pillow(M, P['metal'], A3(0, APEX - .01, z), (.09, .11, .05), n=(4, 4), gain=0); pillow(M, P['metal'], A3(0, APEX - .15, z + .002), (.062, .20, .030), n=(3, 3), gain=0); return M.finish(56)
zipsleeve = lambda M: sleeve2(M, P['slv'], [(1.0, .030), (.90, .060), (.62, .082), (.32, .134), (.25, .137)], [1.0, .93, .80, .64, .48, .35, .29, .25])
BH = dict(ZipJacket=(zipjacket, S), **two(S, 'ZipSleeve', 'Arm', zipsleeve))
if __name__ == '__main__': run('leaf1hd', {S: (2048, 2048)}, [paint_h1], BH, [])
