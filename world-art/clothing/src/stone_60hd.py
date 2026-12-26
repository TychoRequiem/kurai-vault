"""Stone 60 in HD (60-hd.png): plain maroon fitted top, stand-up collar with a small notch, closed with a slanting edge from the neck to the wearer's right, three small knotted cord loops on the edge; bags a little over the brown wound sash (shared). Everything for everyone. Sheet v60 (2048 x 1024).
Part: StoneKnotTop (nothing moves, hem y -.40 under the sash).
Not here: the one long sleeve (right arm, PlainSleeve), long black glove (left), sash, balloon trousers, shin wraps and sandals are shared pieces.
After stone_22hd.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash, edgeband, collar13
from mist_18hd import line_
from stone_19hd import same, pk, uf_
S, KV = 'v60', 4.9; SIZE = (2048, 1024); TOP = 1.02; V = lambda y: (TOP - y) * 64
HEM = -.40; TY = (.775, .52, .255)                                 # hem, heights of the three knots
EQ = [(1.02, -.085), (.985, -.070), (.91, .0), (.87, .115), (.775, .235), (.52, .400), (.255, .530), (0, .620), (HEM, .710)]
XE = lambda y: pk(EQ, y)                                          # x of the slanting front edge (+ = wearer's right)
KNOT = same('#3e2f2a')                                            # painted, not dyed
U = lambda x: 96 - 64 * x
# ---------------------------------------------------------------- paint
def paint_top():
    H = V(HEM); J, c = split('jkt', S, [(18, 8), (1004, 8)], 384, H, KV, 60001); c.ripple(.08, 9, 6)
    for q in ((37, V(.36), 62, V(.18), 1.0), (155, V(.36), 126, V(.16), 1.1), (150, V(.60), 128, V(.50), .8), (229, V(.40), 264, V(.20), 1.0), (347, V(.40), 312, V(.20), 1.0)): crease(c, *q, 3.6, .11)
    for x, y, d, e, a in ((70, -.03, -22, .13, 1.3), (118, -.03, 26, .14, 1.4), (150, -.02, -16, .20, 1.1), (40, -.02, 10, .20, 1.0), (92, -.04, 4, .20, .9), (236, -.03, 24, .14, 1.3), (340, -.03, -24, .14, 1.3), (270, -.03, -8, .22, 1.0), (308, -.03, 9, .22, 1.0), (12, -.03, 5, .20, 1.0), (204, -.03, -5, .20, 1.0)): c.fold((x, V(y)), (x + d, V(y + e)), bend=.08, w=3.4, amp=a, taper=(.03, .03))
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    seamline(c, [(288, 0), (288, H)], (1.7,), .55, .8, .5)          # seam down the middle of the back, as drawn
    for x, d, open_ in ((32, 1, 0), (160, -1, 1), (224, 1, 1), (352, -1, 0)):          # right: a sewn sleeve seam, left: the turned edge of the armhole
        ink(c, [(x + 2.4 * d, -2), (x + 2.4 * d, V(.36)), (x - d, V(.26))], .5, .46)
        if open_: stitches(c, [(x + 4.2 * d, -2), (x + 4.2 * d, V(.34)), (x + 1.2 * d, V(.25))], (0,))
    edgeband(c, H - c.y, 5.0); dash(c, H - c.y - 3.8, c.x * 382.2 / 384)
    y = TOP - c.y / 64; xe = np.interp(-y, [-a for a, _ in EQ], [b for _, b in EQ]); f = c.x < 192; ys = np.linspace(TOP, HEM - .05, 70); d, s = line_(c, [(U(XE(q)), V(q)) for q in ys], c.x > U(xe)); up = (f & (d > 0)) * 1.
    edgeband(c, np.where(f & (d > -.3), d, 99), 4.2, f * 1., .9); dash(c, d - 3.0, s, up)
    c.D *= 1 - .80 * np.exp(-(d / .55) ** 2) * f; c.D *= 1 - .34 * np.exp(-np.maximum(-d, 0) / 2.0) * f * (d < 0)
    c.D *= 1 - .25 * np.exp(-((c.x - 96) / 5) ** 2) * sstep(V(.90), V(.96), c.y) * f
    for q in TY: u, v = U(XE(q)), V(q); c.D *= 1 - .44 * np.exp(-((np.hypot((c.x - u - .5) / 12.5, (c.y - v - 1.4) / 4.2)) ** 4)) * f          # shade under the knots; those are shapes
    calm(c); fine(J, 1.03, .97, celshade=.24, dirt=.015, wear=.35)
    L, c = pnt('collar', S, 18, 520, 200, 27, 3.6, 60007, smooth=1.6); c.ripple(.08, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); edgeband(c, e, 4.4, 1., .8); dash(c, e - 3.2, np.where(e >= c.y - .01, c.x, c.y)); seamline(c, [(0, 24.2), (200, 24.2)], (-1.8,), .6); calm(c); fine(L, 1.05, .97, dirt=.015, wear=.35)
    I, c = pnt('collarin', S, 18, 650, 200, 20, 3.4, 60008, smooth=2, col='#b4b0a8'); c.ripple(.2, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); calm(c); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 800, 520, 42, 60, 3.6, 60009, smooth=2); c.ripple(.08, 7, 6); ink(c, [(37.4, -2), (37.4, 62)], .5, .40); stitches(c, [(35.6, -2), (35.6, 62)], (0,)); calm(c); fine(T, 1.02, 1.02); lining(S, 1000, 520, 60010, '#7d7974')
    B, c = pnt('knt', S, 1130, 520, 20, 20, 6, 60012, smooth=1.0, col=KNOT, tint=0); c.Cl = 1; c.ripple(.12, 5, 3); q = ((c.x + c.y * .5) / 4.6) % 1; c.H += .4 * np.sin(np.pi * q) ** .7; c.D *= 1 - .20 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); B.done(rough=.88, dirt=.06)
    C, c = pnt('crd', S, 1290, 520, 10, 34, 6, 60014, smooth=.8, col=KNOT, tint=0); c.Cl = 1; q = (c.y / 4.6 + c.x / 10) % 1; c.H += .5 * np.sin(np.pi * q) ** .7; c.D *= 1 - .16 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); C.done(rough=.88, dirt=.06)
# ---------------------------------------------------------------- shape
DP = [(1.02, .098, .098), (.72, .108, .102), (.40, .112, .104), (.14, .120, .112), (.02, .136, .126), (-.05, .124, .116), (-.10, .078, .076), (HEM, .064, .064)]          # fitted; bags over the sash (outside .108 at y -.08), flat under it
SQ = [(1.0, .050), (.62, .056), (.20, .060), (.02, .078), (-.05, .074), (-.10, .052), (HEM, .050)]
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y)); GN = lambda y: .80 if np.mean(y) > -.06 else .45
YS = [1.02, .985, .945, .91, .87, .82, .77, .68, .54, .38, .22, .10, .02, -.05, -.10, -.25, HEM + .012, HEM]
over = lambda t, y: bs(t, y) + .030 * S01(1 - (np.asarray(t, float) - (2 - XE(y)) - .10) / .34) * float(S01((np.mean(y) + .16) / .14) * .75 + .25)
def top():
    M = Mesh('StoneKnotTop', 'Torso'); p = P['jkt']; k = dict(tuck=(1, 0), uf=uf_, med=MED(p), lp=P['lin'])
    wo = lambda T, y: np.where(np.asarray(T, float) < 2.97, 2.97 - (2.97 - np.asarray(T, float)) * (.97 + XE(y)), T)
    sheet(M, p, 1, .5, [3.5, 3.03, 2.97, 2.80, 2.62, 2.43, 2.24, 2.09, 1.97], YS, over, TOP, wo, GN, .034, 4, ends=(0, 1), **k)
    under = lambda y: XE(y) - .13 if np.mean(y) < .90 else -XE(y)
    wu = lambda T, y: np.where(np.asarray(T, float) > 1.03, 1.03 + (np.asarray(T, float) - 1.03) * (.97 - under(y)), T)
    sheet(M, p, 1, .5, [.5, .97, 1.03, 1.28, 1.53, 1.78, 2.03], YS, lambda t, y: bs(t, y) - .004, TOP, wu, GN, .034, 4, ends=(0, 1), **k)
    sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.27, 4.51, 4.75, 5.0, 5.25, 5.49, 5.73, 5.97, 6.03, 6.4999], YS, bs, TOP, None, GN, .034, 4, **k)
    X = np.array([.075, .10, .30, .54, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat((X / 1.014 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    B_ = float(full(np.array([5.0]), 1.0)[0]) + .5; O = np.stack([np.stack([np.linspace(.10, -.10, 5), np.full(5, y), np.full(5, z)], 1) for y, z in ((.975, B_ - .050), (1.016, B_ - .020), (1.030, B_ - .075), (1.036, .30))]); a_, b_ = s_.uv(np.linspace(4, 12, 5), 0)[0], s_.uv(0, np.array([50., 47., 40., 30.]))[1]; face(M, O, a_, b_, (0, 1, .3))
    collar13(M, back=1.340, front=1.215, r0=(.595, .574), r1=(.670, .670), half=(165., 172.))
    for y in TY:          # knotted loops: a knot on the edge, on both sides a flat loop of cord that ends in a smaller knot
        e = XE(y); z = min(on(over, e - .02, y, .030)[2], on(over, e - .10, y, .030)[2]); zl = on(bs, e + .12, y, .024)[2]
        for s_, z1 in ((-1, on(over, e - .13, y, .024)[2]), (1, zl)):
            for d in (1, -1): rod(M, P['crd'], (e + s_ * .025, y + d * .008, z - .004), (e + s_ * .135, y + d * .036, z1), .022, 4, None, .15, 1)
            dome(M, P['knt'], A3(e + s_ * .148, y, z1 + .028), .044, .072, (0, 0, -1))
        dome(M, P['knt'], A3(e, y, z + .030), .056, .094, (0, 0, -1))
    return M.finish(56)
B60 = dict(StoneKnotTop=(top, S))
if __name__ == '__main__':
    ms = run('stone60', {S: SIZE}, [paint_top], B60, [])
    import geo; geo.glb(list(ms.values()), f'{R}/models/hq_{S}.glb', atlas=np.array(SIZE, float)); print({n: len(m.F) for n, m in ms.items()})