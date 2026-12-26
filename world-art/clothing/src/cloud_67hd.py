"""Cloud 67 in HD (67-hd.png): long light grey sleeveless tabard, the wearer's LEFT front crossed over the right one with one broad stitched band round the neck; below the sash one whole cloth in front and one behind, to mid-shin, open at the sides. Everything for everyone. Sheet v67 (2048 x 1024).
Parts: CloudTabard (still, ends flat under the sash at y -.40), CloudTabardFront and CloudTabardBack (whole panels with bones, SPEC below).
Not here: StoneHighNeck of Stone 21 and NightSleeve of Sand 9 (the black shirt), CloudArmGuard, MistWaistWrap, SandGatherHip, StoneBalloonLong, SandOpenSandal (shared).
After cloud_26hd.py (crossover, files) and stone_24hd.py (long cloth over balloon trousers). Front and back panel read one painting. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash
from mist_18hd import turned, seam_
from mist_17hd import soft
from stone_19hd import uf_, pk
from cloud_25hd import white
from cloud_26hd import files
from cloud_29hd import shoulders
S, KV = 'v67', 4.7; SIZE = (2048, 1024); TOP, HEM = 1.02, -.40; V = lambda y: (TOP - y) * 64; F_ = lambda t: float(uf_(t))
APEX, WIDE, XV, WR = .58, .40, .80, -.16          # neck opening; where the band goes under the sash
YU, YJ, YB = -.36, -.45, -2.14          # panel: still top edge under the sash, hinge, hem
BW = 16.          # width of the band on the painting
# ---------------------------------------------------------------- paint
def paint_top():
    H = V(HEM); J, c = split('top', S, [(18, 8), (1000, 8)], 384, H, KV, 67001); c.ripple(.06, 9, 6)
    for a in ((F_(1.06), .42, F_(1.42), .20, .9), (F_(2.94), .44, F_(2.46), .22, .9), (F_(2.94), .12, F_(2.40), -.02, .8), (F_(4.10), .46, F_(4.50), .14, 1.0), (F_(5.90), .46, F_(5.50), .14, 1.0), (F_(4.10), .10, F_(4.46), -.04, .8), (F_(5.90), .10, F_(5.54), -.04, .8)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .08, 4.8, 1.3 * a[4])
    for x, d, l, a in ((52, 5, .26, .7), (118, 8, .30, .8), (144, -6, .24, .7), (246, 6, .28, .7), (286, -3, .24, .6), (328, -7, .28, .7)): soft(c, (x, V(-.06)), (x + d, V(-.06 + l)), .05, 4.0, 1.1 * a)          # held in by the sash
    a, b = [(96 + 64 * .40, V(.95)), (96, V(APEX)), (96 - 64 * XV, V(WR))], [(96 - 64 * .40, V(.95)), (96, V(APEX - .04))]
    for pts in (a, b): d, _, _ = c.dist(pts); c.D *= 1 - .28 * np.exp(-((np.abs(d) - 8.0) / 1.9) ** 2) * (np.abs(d) > 7.5)          # soft shadow beside the band
    for x in (192, .2): seamline(c, [(x, V(.40)), (x, H)], (1.6,), .5, .7, .36)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): q = [(x + 5.4 * d, -2), (x + 5.4 * d, V(.36)), (x + 1.0 * d, V(.25)), (x - 5 * d, V(.20))]; ink(c, q, .5, .42); c.seam(q, .6, .5, False); stitches(c, [(x + 3.5 * d, -2), (x + 3.5 * d, V(.35)), (x - .6 * d, V(.26))], (0,))          # broad turned armholes
    calm(c, .12); fine(J, 1.03, .97, celshade=.18, dirt=.01, wear=.30)
    L, c = pnt('lap', S, 600, 462, 288, BW, 4.85, 67002, smooth=1.3); c.ripple(.12, 3, 9); c.H += .7 * np.sin(np.pi * S01(c.y / BW)) ** .4; [stitches(c, [(0, y_), (288, y_)], (0,)) for y_ in (2.3, BW - 2.3)]; calm(c, .12); fine(L, 1.08, 1.04, celshade=.12, dirt=.01, wear=.35)
    T, c = pnt('should', S, 600, 570, 42, 60, 3.6, 67003, smooth=2); c.ripple(.08, 7, 6); ink(c, [(34.8, 0), (34.8, 60)], .45, .40); stitches(c, [(36.8, 0), (36.8, 60)], (0,)); calm(c, .12); fine(T, 1.04, 1.04, celshade=.16, dirt=.01); lining(S, 790, 570, 67004, '#6f7072')
WP = 118.; HW = lambda y: np.interp(-np.asarray(y, float), [-YU, -YB], [.77, .895]); VP = lambda y: (YU + .02 - np.asarray(y, float)) * 64
def paint_cloth():
    H = float(VP(YB)); A, c = pnt('lng', S, 18, 456, WP, H, 4.7, 67011, smooth=2.6); c.ripple(.08, 11, 6); y = YU + .02 - c.y / 64; m = WP / 2; e = HW(y) * 64 - np.abs(c.x - m)
    turned(c, e, 5.4, c.y); turned(c, H - c.y, 6.4, c.x)
    for x, y0, y1, d, a, w in ((-30, -.46, -1.40, 5, 1.4, 3.6), (-12, -.46, -1.05, 3, .9, 3.2), (15, -.46, -1.20, -3, 1.0, 3.2), (32, -.46, -1.65, -3, 1.4, 3.6), (-22, -1.30, -2.05, -3, 1.0, 3.8), (22, -1.45, -2.05, 3, 1.0, 3.8)):
        q = S01((c.y - VP(y0)) / (VP(y1) - VP(y0))); z = c.x - m - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * np.sin(np.pi * q ** .7) ** 1.2 * np.exp(-(z / w) ** 2)
    k = c.poly([(m - 41, VP(-.46)), (m - 38, VP(-.46)), (m - 13, VP(-1.52)), (m - 16, VP(-1.50))], .8); c.shade(k, .90)          # the long flat fold of the drawing
    for x, y0, d in ((30, -.46, -5),): k = c.poly([(m + x - .5, VP(y0)), (m + x + .5, VP(y0)), (m + x + d + 2.6, H * .55), (m + x + d - 2.6, H * .55)], .8); c.shade(k * sstep(H * .55, H * .30, c.y), .90)
    c.D *= 1 - .36 * sstep(VP(-.62), VP(-.50), c.y); c.H = c.blur(c.H, .12); calm(c, .12); fine(A, 1.04, .97, celshade=.20, dirt=.01, wear=.35)
# ---------------------------------------------------------------- top
DP = [(1.02, .112, .114), (.72, .120, .114), (.42, .126, .112), (.14, .138, .122), (.02, .146, .130), (-.05, .134, .122), (-.11, .094, .088), (-.17, .070, .068), (HEM, .062, .062)]          # bags over the sash a little, flat under it
SQ = [(1.0, .046), (.60, .052), (.08, .058), (-.05, .046), (-.12, .036), (HEM, .034)]; full = surf(DP, .042); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y))
TF = np.array([.5, .97, 1.03, 1.15, 1.31, 1.48, 1.66, 1.84, 1.9999]); FX = lambda y, x1, y1: lerp(.42, x1, np.clip((.95 - y) / (.95 - y1), 0, 1) ** .96); UPS = .010
def band(M):
    """one broad band: from the crossing over the wearer's right shoulder, behind the neck, over the left shoulder and down across the chest to the right hip"""
    lift = lambda y: .026 * float(S01((y - .50) / .3)); f = lambda y: -float(FX(y, -XV, WR)); dn = np.linspace(.86, WR, 11); up = np.linspace(APEX - .035, .86, 6)
    a = [on(bs, float(FX(y, .02, APEX - .035)), y, -.004 + lift(y)) for y in up]; n = [(0, .06, -1)] * 6; o = [(.440, .935, -.668), (.468, 1.000, -.690), (.530, 1.106, -.630), (.592, 1.122, -.430), (.655, 1.118, -.13), (.655, 1.114, .17), (.515, 1.100, .515), (.262, 1.088, .672)]; m = [(0, .06, -1), (.02, .16, -.98), (.14, .62, -.76), (.30, .86, -.40), (.70, .66, -.30), (.80, .55, .1), (.62, .40, .60), (.30, .34, .88)]; K = lambda q: [(-x, y, z) for x, y, z in q[::-1]]
    strip3(M, 'lap', a + o + [(0, 1.086, .706)] + K(o) + [on(bs, f(y), y, .006 + lift(y) - .030 * float(S01((.03 - y) / .10))) for y in dn], n + m + [(0, .32, .94)] + K(m) + [(0, .06, -1)] * 11, [.235], .030)
def tabard():
    M = Mesh('CloudTabard', 'Torso'); p = P['top']; ys = [1.02, .90, .75, .66, APEX, .42, .26, .12, .02, -.05, -.11, -.17, HEM]; vn = vneck(APEX, WIDE)
    for at, w in ((lambda T: T, vn), (lambda T: 4 - T, vn), (lambda T: 3 + T, None), (lambda T: 7 - T, None)): sheet(M, p, 1, .5, TF, ys, bs, TOP, lambda T_, y, at=at, w=w: at(w(T_, y) if w else T_), lambda y: .85 if y > -.09 else .3, .034, tuck=(1, 0), uf=uf_, med=MED(p), mod=neckmod(1.0, 1.0, .36))
    shoulders(M, P['should'], .36, lambda x: float(bs(np.array([2 - x]), 1.0)[0]), lambda x: float(bs(np.array([5 + x]), 1.0)[0]), UPS); band(M); return M.finish(56)
# ---------------------------------------------------------------- panels
OQ = [(YU, .070), (YJ, .082), (-.56, .100), (-.80, .130), (-1.0, .155), (-1.2, .180), (-1.5, .216), (-1.8, .254), (-2.0, .280), (YB, .294)]; O_ = lambda y: pk(OQ, y)          # distance from the body: .03 clear of the balloon trousers
YP = [YU, YJ] + list(np.linspace(YJ, YB, 14)[1:])
def longcloth(name, back):
    """one whole flat panel, 9 columns by 14 rows, one closed skin: outside, turned edges, lining"""
    M = Mesh(name, 'Torso'); p = P['lng']; c_ = 5 if back else 2; sheet(M, p, 1, .5, np.linspace(-1, 1, 10), YP, lambda t, y: 0 * np.asarray(t, float) + O_(y), YU + .02, lambda T, y: c_ + np.asarray(T) * float(HW(np.mean(y))), lambda y: .60 * float(S01((YJ - np.mean(y)) / .30)), .026, 15, ends=(1, 1), uf=lambda t: WP / 2 + 64 * (np.asarray(t, float) - c_), med=MED(p), lp=P['lin']); return M.finish(56)
SPEC = dict(CloudTabardFront=dict(pre='TBF', x=(.55, 0., -.55), hinge=YJ, step=.42, rows=4, hem=YB, back=0), CloudTabardBack=dict(pre='TBB', x=(.55, 0., -.55), hinge=YJ, step=.42, rows=4, hem=YB, back=1)); TUNE = dict(CloudTabardFront=dict(Margin=.24), CloudTabardBack=dict(Margin=.24, Air=.95))
B67 = dict(CloudTabard=(tabard, S), CloudTabardFront=(lambda: longcloth('CloudTabardFront', 0), S), CloudTabardBack=(lambda: longcloth('CloudTabardBack', 1), S))
if __name__ == '__main__':
    ms = run('cloud67', {S: SIZE}, [paint_top, paint_cloth], B67, []); 'paint' in sys.argv and white(S); files(ms, 67, SPEC, {n: O_ for n in SPEC}, SIZE)
