"""Stone 64 in HD (64-hd.png), elder: brown sleeveless jacket that closes off-centre on the wearer's right, three wooden pegs held by crossed rope loops, stand-up collar; it ends at the waist under the black wound sash (shared). From the sash one wide maroon cloth in front and one behind, to the shin, and a narrower side tail at each side that belongs to the back panel. Everything for everyone. Sheet v64 (2048 x 1024).
Parts: StonePegJacket (nothing moves, hem y -.40), StoneElderClothFront and StoneElderClothBack (whole panels with bones, SPEC below; still top edge under the sash).
Not here: maroon sleeve right, dark sleeve left, sash, balloon trousers and sandals are shared pieces.
Jacket after stone_22hd.py (its mesh is copied), panels after stone_24hd.py. Front and back panel read one painting."""
from hd import *
from scipy.interpolate import PchipInterpolator
from mist_13hd import calm, dash, edgeband, collar13
from mist_17hd import soft
from mist_18hd import turned, line_
from stone_19hd import same, pk, uf_
S, KV = 'v64', 4.7; SIZE = (2048, 1024); TOP = 1.02; V = lambda y: (TOP - y) * 64
HEM = -.40; TY = (.70, .41, .12)                                  # hem of the jacket, heights of the three pegs
EQ = [(1.02, -.085), (.985, -.070), (.90, .0), (.855, .13), (.80, .235), (.70, .330), (.55, .415), (.40, .495), (.25, .570), (.10, .630), (.0, .650), (HEM, .650)]
XE = lambda y: pk(EQ, y)                                          # x of the front edge (+ = wearer's right)
YU, YJ, YB, YT_ = -.42, -.49, -2.22, -2.06                        # panel: still top edge, hinge just inside the lower edge of the sash, hem, hem of the side tails
ROPE, WOOD = same('#3e2f2a'), same('#7d6a55')                     # painted, not dyed
U = lambda x: 96 - 64 * x                                         # x on the front -> across the painting
# ---------------------------------------------------------------- paint
def paint_jacket():
    H = V(HEM); J, c = split('jkt', S, [(18, 8), (1004, 8)], 384, H, KV, 64001); c.ripple(.08, 9, 6)
    for a in ((37, V(.44), 64, V(.26), 1.1), (155, V(.46), 124, V(.26), 1.2), (150, V(.22), 112, V(.10), 1.1), (229, V(.44), 262, V(.26), 1.0), (347, V(.44), 314, V(.26), 1.0), (346, V(.20), 306, V(.08), 1.0)): soft(c, a[:2], a[2:4], .11 * np.sign(a[2] - a[0]), 4.6, a[4])
    for x, y, d, e, a in ((70, -.03, -22, .13, 1.3), (118, -.03, 26, .14, 1.4), (150, -.02, -16, .20, 1.1), (40, -.02, 10, .20, 1.0), (92, -.04, 4, .20, .9), (236, -.03, 24, .14, 1.3), (340, -.03, -24, .14, 1.3), (270, -.03, -8, .22, 1.0), (308, -.03, 9, .22, 1.0), (12, -.03, 5, .20, 1.0), (204, -.03, -5, .20, 1.0)): c.fold((x, V(y)), (x + d, V(y + e)), bend=.08, w=3.4, amp=a, taper=(.03, .03))          # bags over the sash
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    for x, d in ((39, 1), (230, 1), (346, -1), (153, -1)): seamline(c, [(x, V(.31)), (x + 2.5 * d, V(.10)), (x + 2.5 * d, H)], (1.7 * d,), .5, .55, .30)          # long side seams, as on the garment drawing
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): a = c.poly([(x - d, -4), (x + 3.8 * d, -4), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .25); c.layer(a, CLO, .8, keep=.7, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.8 * d, 0), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .4, .40); stitches(c, [(x + 2.4 * d, 0), (x + 2.4 * d, V(.36))], (0,))          # armhole
    edgeband(c, H - c.y, 5.0); dash(c, H - c.y - 3.8, c.x * 382.2 / 384)
    y = TOP - c.y / 64; xe = np.interp(-y, [-a for a, _ in EQ], [b for _, b in EQ]); f = c.x < 192; ys = np.linspace(TOP, HEM - .05, 70); d, s = line_(c, [(U(XE(q)), V(q)) for q in ys], c.x > U(xe)); up = (f & (d > 0)) * 1.          # front edge: a turned band on the upper layer, shade on the lower
    edgeband(c, np.where(f & (d > -.3), d, 99), 5.0, f * 1., 1.0); dash(c, d - 3.7, s, up); c.D *= 1 - .80 * np.exp(-(d / .55) ** 2) * f; c.D *= 1 - .34 * np.exp(-np.maximum(-d, 0) / 2.0) * f * (d < 0); c.D *= 1 - .25 * np.exp(-((c.x - 96) / 5) ** 2) * sstep(V(.90), V(.96), c.y) * f
    for q in TY: u, v = U(XE(q)), V(q); w = ((c.x - u) + (c.y - v) * -.2, (c.y - v - 1.4) + (c.x - u) * .2); c.D *= 1 - .40 * np.exp(-((np.hypot(w[0] / 11.5, w[1] / 3.6)) ** 4)) * f; c.D *= 1 - .30 * np.exp(-((np.hypot((c.x - u) / 6.0, (c.y - v - 1) / 8.0)) ** 4)) * f          # shade under pegs and rope
    calm(c); fine(J, 1.03, .97, celshade=.22, dirt=.015, wear=.35)
    L, c = pnt('collar', S, 830, 470, 200, 27, 3.6, 64007, smooth=1.6); c.ripple(.08, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); edgeband(c, e, 4.4, 1., .8); dash(c, e - 3.2, np.where(e >= c.y - .01, c.x, c.y)); seamline(c, [(0, 24.2), (200, 24.2)], (-1.8,), .6); calm(c); fine(L, 1.05, .97, dirt=.015, wear=.35)
    I, c = pnt('collarin', S, 830, 596, 200, 20, 3.4, 64008, smooth=2, col='#b4b0a8'); c.ripple(.2, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); calm(c); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 830, 700, 42, 60, 3.6, 64009, smooth=2); c.ripple(.08, 7, 6); ink(c, [(39.2, -2), (39.2, 62)], .5, .40); calm(c); fine(T, 1.02, 1.02); lining(S, 1030, 700, 64010, '#7d7974')
    R_, c = pnt('cord', S, 1330, 700, 20, 30, 5, 64014, smooth=.8, col=ROPE, tint=0); q = ((c.x + c.y * 1.8) / 10.0) % 1; c.H += .8 * np.sin(np.pi * q) ** .7; c.D *= 1 - .3 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); c.Cl = 1; R_.done(rough=.85, dirt=.05)
    W, c = pnt('wod', S, 1480, 700, 12, 26, 7, 64013, smooth=.8, col=WOOD, tint=0); c.H += .3 * c.noise(4, .5); c.C = np.clip(c.C * (1 + .12 * np.sin(c.x * 1.7 + .7 * np.sin(c.y * .4)))[..., None], 0, 1); c.D *= 1 - .30 * np.exp(-((c.y - 2.6) / .5) ** 2) - .30 * np.exp(-((c.y - 23.4) / .5) ** 2); W.done(rough=.70, dirt=.1)
WP = 130.; HW = lambda y: np.interp(-np.asarray(y, float), [-YU, -YB], [.90, 1.0]); VP = lambda y: (YU + .02 - np.asarray(y, float)) * 64; KP = 4.4
def paint_cloth():
    H = float(VP(YB)); A, c = pnt('lng', S, 18, 460, WP, H, KP, 64031, smooth=2.6); c.ripple(.08, 11, 6); y = YU + .02 - c.y / 64; m = WP / 2; e = HW(y) * 64 - np.abs(c.x - m); turned(c, e, 4.6, c.y); turned(c, H - c.y, 6.6, c.x); fo = lambda x, y0, y1, d, a, w: (lambda q: (lambda z: setattr(c, 'H', c.H + a * np.sin(np.pi * q ** .7) ** 1.2 * np.exp(-(z / w) ** 2)))(c.x - m - x - d * q - .8 * np.sin(q * 5 + x)))(S01((c.y - VP(y0)) / (VP(y1) - VP(y0))))
    for x, y0, y1, d, a, w in ((-44, -.50, -1.55, -5, 1.5, 3.4), (-22, -.50, -1.10, -2, 1.0, 3.0), (6, -.50, -1.35, 2, 1.1, 3.2), (30, -.50, -1.20, 3, 1.1, 3.2), (48, -.50, -1.80, 4, 1.5, 3.4), (-32, -1.40, -2.15, -3, 1.0, 3.8), (24, -1.45, -2.15, 3, 1.0, 3.8)): fo(x, y0, y1, d, a, w)
    for x, d in ((-40, -4), (43, 4)): k = c.poly([(m + x - .5, VP(-.50)), (m + x + .5, VP(-.50)), (m + x + d + 2.8, H * .50), (m + x + d - 2.8, H * .50)], .8); c.shade(k * sstep(H * .50, H * .26, c.y), .88)          # flat folds from the sash
    for x, d in ((-26, -5), (22, 5)): k = c.poly([(m + x, H * .58), (m + x + d + 3.6, H + 4), (m + x + d - 3.6, H + 4)], .8); c.shade(k * sstep(H * .56, H * .78, c.y), .90)
    c.D *= 1 - .36 * sstep(VP(-.62), VP(-.51), c.y); c.H = c.blur(c.H, .12); calm(c, .2); fine(A, 1.04, .97, celshade=.24, dirt=.015, wear=.40)
    HT = float(VP(YT_)); A, c = pnt('tai', S, 614, 460, WT, HT, 4.0, 64032, smooth=2.4); c.ripple(.08, 9, 6); y = YU + .02 - c.y / 64; a, b = ZA(y) * 64 + WT / 2, ZB(y) * 64 + WT / 2; turned(c, np.minimum(c.x - a, b - c.x), 4.2, c.y); turned(c, HT - c.y, 6.2, c.x)
    k = c.poly([(WT / 2 + 2, VP(-.6)), (WT / 2 + 8, HT + 3), (WT / 2 + 1, HT + 3)], .8); c.shade(k * sstep(VP(-.7), VP(-1.2), c.y), .86); c.D *= 1 - .36 * sstep(VP(-.62), VP(-.51), c.y); calm(c, .2); fine(A, 1.0, .95, celshade=.24, dirt=.015, wear=.40)
# ---------------------------------------------------------------- jacket
DP = [(1.02, .112, .112), (.72, .130, .118), (.40, .136, .120), (.14, .134, .120), (.02, .138, .128), (-.05, .124, .116), (-.10, .078, .076), (HEM, .064, .064)]          # bags over the sash (outside .108 at y -.08) and is flat under it
SQ = [(1.0, .052), (.62, .060), (.20, .062), (.02, .078), (-.05, .074), (-.10, .052), (HEM, .050)]
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y)); GN = lambda y: .80 if np.mean(y) > -.06 else .45
YS = [1.02, .985, .945, .90, .855, .815, .77, .70, .54, .38, .22, .10, .02, -.05, -.10, -.25, HEM + .012, HEM]
over = lambda t, y: bs(t, y) + .036 * S01(1 - (np.asarray(t, float) - (2 - XE(y)) - .10) / .34) * float(S01((np.mean(y) + .16) / .14) * .75 + .25)          # the upper layer lies on the lower along the edge
def jacket():
    M = Mesh('StonePegJacket', 'Torso'); p = P['jkt']; k = dict(tuck=(1, 0), uf=uf_, med=MED(p), lp=P['lin'])
    wo = lambda T, y: np.where(np.asarray(T, float) < 2.97, 2.97 - (2.97 - np.asarray(T, float)) * (.97 + XE(y)), T)          # T 2.97 .. 1.97 -> from the left corner to the slanting edge
    sheet(M, p, 1, .5, [3.5, 3.03, 2.97, 2.80, 2.62, 2.43, 2.24, 2.09, 1.97], YS, over, TOP, wo, GN, .034, 4, ends=(0, 1), **k)
    under = lambda y: XE(y) - .13 if np.mean(y) < .89 else -XE(y)          # above the crossing both edges make the small opening at the neck
    wu = lambda T, y: np.where(np.asarray(T, float) > 1.03, 1.03 + (np.asarray(T, float) - 1.03) * (.97 - under(y)), T)
    sheet(M, p, 1, .5, [.5, .97, 1.03, 1.28, 1.53, 1.78, 2.03], YS, lambda t, y: bs(t, y) - .004, TOP, wu, GN, .034, 4, ends=(0, 1), **k)
    sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.27, 4.51, 4.75, 5.0, 5.25, 5.49, 5.73, 5.97, 6.03, 6.4999], YS, bs, TOP, None, GN, .034, 4, **k)
    X = np.array([.075, .10, .30, .54, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat((X / 1.014 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    O = np.stack([np.stack([np.linspace(.10, -.10, 5), np.full(5, y), np.full(5, z)], 1) for y, z in ((.975, float(full(np.array([5.0]), 1.0)[0]) + .45), (1.03, .54), (1.036, .30))]); a_, b_ = s_.uv(np.linspace(4, 12, 5), 0)[0], s_.uv(0, np.array([50., 40., 30.]))[1]; face(M, O, a_, b_, (0, 1, .3))
    collar13(M, back=1.375, front=1.230, r0=(.595, .600), r1=(.690, .690), half=(165., 172.))
    for y in TY:          # a peg over the edge, held by two crossed cords with a knot at each end, wound once round the middle
        e = XE(y); z = min(on(over, e - .10, y, .0)[2], on(over, e + .02, y, .0)[2]); zp = z - .037; a = np.array([-.165, .040, 0.]); c = np.array([e - .005, y, zp]); rod(M, P['wod'], tuple(c - a), tuple(c + a), .037, 6, None, .06, 2)
        for s in (1, -1):
            p0, p1 = (e - s * .075, y + .108), (e + s * .075, y - .108); q0, q1 = on(over, *p0, .012)[2], on(over, *p1, .012)[2]
            rope(M, [(p0[0], p0[1], q0), (e - s * .036, y + .046, zp - .029), (e, y, zp - .046 - .006 * s), (e + s * .036, y - .046, zp - .029), (p1[0], p1[1], q1)], .0145, 4)
            for p, q in ((p0, q0), (p1, q1)): dome(M, P['cord'], A3(p[0], p[1], q + .012), .024, .036, (0, 0, -1))
    return M.finish(56)
def rope(M, pts, r=.030, m=5):
    """cord through points"""
    p = P['cord']; A = np.array(pts, float); t = np.gradient(A, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); o = np.cross(t, [.3, .2, 1.]); o /= np.linalg.norm(o, axis=1, keepdims=True); w = np.cross(t, o); a = np.linspace(0, 2 * np.pi, m + 1); G = np.stack([A + (np.cos(b) * o + np.sin(b) * w) * r for b in a], 1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))] * 64
    f = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]) @ (G[0, 0] - A[0]); M.grid(G, p.uv(np.linspace(0, 20, m + 1), 0)[0][None] + 0 * L[:, None], np.repeat(p.uv(0, 1 + np.minimum(L, 28))[1][:, None], m + 1, 1), flip=f < 0)
# ---------------------------------------------------------------- panels
OQ = [(YU, .074), (YJ, .080), (-.56, .096), (-.80, .130), (-1.0, .155), (-1.2, .178), (-1.5, .212), (-1.8, .248), (-2.0, .276), (-2.17, .294), (YB, .300)]; O_ = lambda y: pk(OQ, y)          # distance from the body: .03 clear of the balloon trousers
YP = [YU, YJ] + list(np.linspace(YJ, YB, 14)[1:]); WT = 60
SQ_ = [(YU, .052), (YJ, .066), (-.62, .100), (-1.0, .165), (-1.5, .240), (-1.9, .290), (YB, .310)]; ZA = lambda y: np.interp(-np.asarray(y, float), [-YU, -YT_], [-.10, -.34]); ZB = lambda y: np.interp(-np.asarray(y, float), [-YU, -YT_], [.20, .40])          # side tail: distance from the body, front and back edge
def tail(M, sg, th=.026):
    """side tail: a strip beside the leg with one soft pleat outwards, so it shows from in front and behind; one closed skin; goes with the outer column of the back panel"""
    p, l = P['tai'], P['lin']; ys = [YU, YJ] + list(np.linspace(YJ, YT_, 9)[1:]); K = np.array([0, .30, .5, .70, 1.]); G = np.array([[(sg * (1 + pk(SQ_, y) + float(np.interp(-y, [-YJ, -1.0, -YT_], [.006, .05, .17])) * np.sin(np.pi * k) ** .8), y, lerp(ZA(y), ZB(y), k)) for k in K] for y in ys]); I = G - [sg * th, 0, 0]; X, Y = p.uv(G[..., 2] * 64 + WT / 2, VP(G[..., 1])); face(M, G, X, Y, (sg, 0, 0)); face(M, I, l.uv(np.linspace(4, 26, 5), 0)[0], l.uv(0, np.linspace(3, 27, len(ys)))[1], (-sg, 0, 0)); face(M, [G[-1], I[-1]], X[[-1, -1]], np.array([Y[-1], Y[-1] - 3 * p.c.k]), (0, -1, 0))
    for c, d in ((0, -1), (-1, 1)): face(M, np.stack([G[:, c], I[:, c]], 1), np.stack([X[:, c], X[:, c] - d * 3 * p.c.k], 1), Y[:, [c, c]], (0, 0, d))
def longcloth(name, back):
    """one whole flat panel, 8 columns by 14 rows, one closed skin: outside, turned edges, lining; behind also the two side tails"""
    M = Mesh(name, 'Torso'); p = P['lng']; c_ = 5 if back else 2; sheet(M, p, 1, .5, np.linspace(-1, 1, 9) * .9999, YP, lambda t, y: 0 * np.asarray(t, float) + O_(y), YU + .02, lambda T, y: c_ + np.asarray(T) * min(float(HW(np.mean(y))), .9999), lambda y: .60 * float(S01((YJ - np.mean(y)) / .30)), .026, len(YP), ends=(1, 1), uf=lambda t: WP / 2 + 64 * (np.asarray(t, float) - c_), med=MED(p), lp=P['lin'])
    if back: [tail(M, s) for s in (1, -1)]
    return M.finish(56)
SPEC = dict(StoneElderClothFront=dict(pre='ELF', x=(.60, 0., -.60), hinge=YJ, step=.43, rows=4, hem=YB, back=0), StoneElderClothBack=dict(pre='ELB', x=(.60, 0., -.60), hinge=YJ, step=.43, rows=4, hem=YB, back=1))
TUNE = dict(StoneElderClothFront=dict(Margin=.24), StoneElderClothBack=dict(Margin=.24, Air=.95))          # for ClothMotion.Garments, Follow = 1
B64 = dict(StonePegJacket=(jacket, S), StoneElderClothFront=(lambda: longcloth('StoneElderClothFront', 0), S), StoneElderClothBack=(lambda: longcloth('StoneElderClothBack', 1), S))
if __name__ == '__main__':
    ms = run('stone64', {S: SIZE}, [paint_jacket, paint_cloth], B64, []); from stone_63hd import write60; write60(64, ms, S, SIZE, SPEC, {n: O_ for n in SPEC})
