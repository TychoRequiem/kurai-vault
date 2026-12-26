"""Mist 13 in HD (13-hd.png): slate blue jacket with a closed stand-up collar, three wooden toggles on linen cord, a yoke on the back, short wide sleeves to above the elbow, and a loose hem below the waist. One sheet, v13 (2048 x 1024). Nothing moves: the hem ends at torso y -.72.
Parts: PegJacket (body, collar, cords, toggles), PegSleeveR/L. Drawn in at the waist (y -.04 to -.48), so a waist wrap fits over it; whole underneath, so it can be worn without.
Worn with SandGatherLegR/L + SandGatherHip (sand_shared.py) and the shared Mist pieces (mist_shared.py). Built after sand_51hd.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from draft import _limb
S, KV = 'v13', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
HEM = -.72; APEX, WIDE = .94, .018; TY = (.765, .465, .165)      # hem, small notch at the neck, toggles
SLIT = -.44; YOKE = .60                                            # front opens below this; seam of the yoke on the back
JT, JS = 1.03, .14; SV = lambda y: (JT - y) * 64                   # sleeve: top, end
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
uf_ = lambda t: 64 * (np.asarray(t, float) - .5)                   # round the body -> across the painting: middle of the front 96, of the back 288
EDGE = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (1.0 - APEX)) + .075 * S01((SLIT - np.asarray(y, float)) / (SLIT - HEM)) ** 1.1          # half the opening in front
# ---------------------------------------------------------------- paint
def calm(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def dash(c, d, q, m=1.):
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def edgeband(c, d, w=5.6, m=1., th=1.0):
    k = sstep(w + .2, w - .2, d) * m; c.layer(k, CLO, th, keep=.7, shadow=.58, sr=1.8); c.D *= 1 - .38 * np.exp(-((d - w - .1) / .45) ** 2) * m
def paint_v13():
    H = V(HEM); J, c = split('jkt', S, [(18, 8), (1004, 8)], 384, H, KV, 13001); c.ripple(.08, 9, 6)
    for q in ((37, V(.40), 60, V(.24), 1.2), (155, V(.40), 132, V(.24), 1.2), (44, V(.12), 68, V(.02), 1.2), (148, V(.12), 124, V(.02), 1.2), (229, V(.40), 258, V(.22), 1.2), (347, V(.40), 318, V(.22), 1.2), (236, V(.10), 270, V(.01), 1.2), (340, V(.10), 306, V(.01), 1.2)): crease(c, *q, 3.0, .11)
    for x, y0, d, a in ((44, -.30, -4, 1.5), (68, -.36, 2, 1.3), (124, -.34, -2, 1.3), (149, -.30, 4, 1.5), (236, -.30, -4, 1.5), (264, -.36, 2, 1.3), (312, -.36, -2, 1.3), (340, -.30, 4, 1.5), (12, -.34, 1, 1.1), (204, -.34, -1, 1.1)): c.fold((x, V(y0)), (x + d, H - 6), bend=.03, w=3.4, amp=a, taper=(.02, .10))          # the loose hem fans out below the wrap
    for x, y, d in ((36, -.13, 30), (156, -.15, -30), (228, -.14, 34), (348, -.12, -34)): c.fold((x, V(y)), (x + d, V(y - .035)), bend=.08, w=2.8, amp=.9, taper=(.03, .03))          # drawn in at the waist
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    m = sstep(V(YOKE) + .2, V(YOKE) - .2, c.y) * (c.x > 224) * (c.x < 352); c.layer(m, CLO, .9, keep=.8, shadow=.55, sr=1.7); c.D *= 1 - .42 * np.exp(-((c.y - V(YOKE) - .1) / .45) ** 2) * (c.x > 224) * (c.x < 352); dash(c, c.y - V(YOKE) + 1.9, c.x, (c.x > 225) * (c.x < 351) * 1.)
    seamline(c, [(288, V(YOKE) + .4), (288, H)], (1.6,), .5, .7, .42)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.2 * d, -2), (x + 2.2 * d, V(.36)), (x - d, V(.28))], .5, .40); stitches(c, [(x + 3.9 * d, -2), (x + 3.9 * d, V(.35))], (0,))          # armhole
    edgeband(c, H - c.y, 5.8); dash(c, H - c.y - 4.4, c.x * 382.2 / 384)
    ed = EDGE(TOP - c.y / 64) * 64; d = np.abs(c.x - 96) - ed; m = c.x < 192; edgeband(c, np.where(m, d, 99), 5.2, m * 1., .9); dash(c, d - 3.9, c.y, m * 1.)
    c.D *= 1 - .80 * np.exp(-(d / .55) ** 2) * m; c.D *= 1 - .22 * np.exp(-np.maximum(d, 0) / 1.6) * m
    for y in TY:          # leather tabs that hold the cords, and the shade under cord and toggle; those two are shapes
        v = V(y)
        for s_ in (-1, 1):
            u = 96 + s_ * 13.6; k = c.rect(u - 3.1, v - 3.3, u + 3.1, v + 3.3, 1.3); c.layer(k, '#463c38', 1.0, tint=0, shadow=.55, sr=1.4); e = np.minimum(3.1 - np.abs(c.x - u), 3.3 - np.abs(c.y - v)); c.H += .35 * np.exp(-((e - .9) / .32) ** 2) * k; c.D *= 1 - .30 * np.exp(-((e - .45) / .3) ** 2) * k
        c.D *= 1 - .40 * np.exp(-((c.y - v - 2.0) / 1.5) ** 2) * sstep(12.6, 10.6, np.abs(c.x - 96)) * m; c.D *= 1 - .38 * np.exp(-((np.hypot((c.x - 97.2) / 4.4, (c.y - v - 1.4) / 7.9)) ** 4)) * m
    calm(c); fine(J, 1.03, .97, celshade=.24, dirt=.015, wear=.35)
    h = SV(JS); A, c = split('jsl', S, [(18, 578), (680, 578)], 256, h, KV, 13002, 2.3); c.ripple(.08, 9, 6)
    for q in ((76, 12, 100, 27, 1.4), (138, 15, 158, 30, 1.2), (206, 13, 222, 31, 1.3), (14, 14, 40, 27, 1.3)): crease(c, *q, 2.8, .10)
    for x, y0, d, a in ((14, 30, 4, 1.4), (50, 27, -4, 1.3), (84, 35, 3, 1.4), (114, 28, -4, 1.4), (148, 33, 4, 1.3), (184, 28, -4, 1.3), (216, 34, 4, 1.4), (242, 29, -3, 1.3)): c.fold((x, y0), (x + d, h - 5), bend=.03, w=3.1, amp=a, taper=(.12, .08))
    seamline(c, [(-2, 5), (258, 5)], (1.6,)); seamline(c, [(160, 0), (160, h)], (1.6,)); edgeband(c, h - c.y, 6.0); dash(c, h - c.y - 4.6, c.x * 257.4 / 256); calm(c); fine(A, 1.04, .96, celshade=.26, dirt=.015, wear=.35)
    # collar, shoulders, small pieces
    L, c = pnt('collar', S, 1345, 578, 200, 27, 3.2, 13007, smooth=1.6); c.ripple(.08, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); edgeband(c, e, 4.4, 1., .8); dash(c, e - 3.2, np.where(e >= c.y - .01, c.x, c.y)); seamline(c, [(0, 24.4), (200, 24.4)], (-1.8,), .6); calm(c); fine(L, 1.05, .97, dirt=.015, wear=.35)
    I, c = pnt('collarin', S, 1345, 688, 200, 20, 3.2, 13008, smooth=2, col='#b4b0a8'); c.ripple(.2, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); calm(c); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 1345, 780, 42, 60, 3.0, 13009, smooth=2); c.ripple(.08, 7, 6); calm(c); fine(T, 1.02, 1.02); lining(S, 1510, 780, 13010, '#8f8b84')
    W, c = pnt('wod', S, 1640, 780, 9, 22, 8, 13013, smooth=.8, col='#7d6a55', tint=0); c.H += .3 * c.noise(4, .5); c.C = np.clip(c.C * (1 + .12 * np.sin(c.x * 1.7 + .7 * np.sin(c.y * .4)))[..., None], 0, 1); c.D *= 1 - .30 * np.exp(-((c.y - 2.0) / .5) ** 2) - .30 * np.exp(-((c.y - 20.0) / .5) ** 2); W.done(rough=.68, dirt=.1)
    C, c = pnt('crd', S, 1760, 780, 10, 34, 6, 13014, smooth=.8, col='#bfbdb7', tint=0); q = (c.y / 4.2 + c.x / 10) % 1; c.H += .6 * np.sin(np.pi * q) ** .7; c.D *= 1 - .34 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); C.done(rough=.85, dirt=.1)
# ---------------------------------------------------------------- jacket
DP = [(1.02, .112, .112), (.72, .132, .118), (.40, .138, .120), (.20, .134, .116), (.06, .108, .098), (-.06, .078, .078), (-.44, .076, .076), (-.56, .098, .098), (HEM, .118, .118)]
SQ = [(1.0, .052), (.62, .060), (.20, .058), (-.06, .038), (-.44, .038), (HEM, .086)]
FL = [(-.44, 0.), (HEM, .046)]                                     # the loose hem stands off at the corners too
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y) + pk(FL, y)); GN = .85
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
YS = [1.02, .945, .84, .70, .54, .36, .18, .06, -.05, -.24, -.43, -.52, -.62, HEM + .012, HEM]
def warp(T, y): v = float(EDGE(y)); T = np.asarray(T, float); return np.where(T > 1.03, 1.03 + (T - 1.03) * (2 - v - 1.03) / .97, T)
def pegjacket():
    M = Mesh('PegJacket', 'Torso'); p = P['jkt']
    for at, w, e in ((lambda T: T, 1, 1), (lambda T: 4 - T, 1, 1), (lambda T: 3 + T, 0, 0), (lambda T: 7 - T, 0, 0)): sheet(M, p, 1, .5, TF, YS, bs, TOP, lambda T_, y, at=at, w=w: at(warp(T_, y) if w else T_), GN, .032, 5, tuck=(1, 0), ends=(0, e), uf=uf_, med=MED(p), lp=P['lin'])
    X = np.array([.02, .20, .38, .54, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat((X / 1.014 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    collar13(M)
    for y in TY:
        z = lambda x, u: on(bs, x, y, u)[2]
        for d in (.018, -.018): rod(M, P['crd'], (.200, y + d * .7, z(.2, .020)), (-.200, y + d * .7, z(-.2, .020)), .020, 5, None, 0, 1)          # two strands
        rod(M, P['wod'], (.010, y + .104, z(0, .060)), (-.010, y - .104, z(0, .060)), .038, 7, None, .30, 3)
    return M.finish(56)
def collar13(M, back=1.360, front=1.225, r0=(.595, .600), r1=(.680, .672), n=21, base=.97, th=.036, half=(174.5, 178.2)):
    """collar51 of sand_51hd.py, closed in front: only a small notch at the top"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .10, .35, .65, 1.]); cu = np.linspace(2, 198, n); rl = lambda k: c.rel(cu, np.full(n, k * 27)) * .7 - MED(c) * .7; pa = lambda k: np.radians(np.linspace(-1, 1, n) * lerp(half[0], half[1], k ** .7))
    def ring_(k, d, dy=0): a = pa(k); top = back - (back - front) * ((1 - np.cos(a)) / 2) ** 1.8; return np.stack([np.sin(a) * (lerp(r1[0], r0[0], k ** .8) - d), lerp(top + dy, base - .07 * (1 + np.cos(a)) / 2, k), np.cos(a) * (lerp(r1[1], r0[1], k ** .8) - d)], 1)
    O = [ring_(k, -rl(k)) for k in q]; I = [ring_(k, th) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], ring_(0, th * .5, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
    for a, d in ((0, -1), (-1, 1)): w = pa(.5)[a]; face(M, np.stack([[o[a] for o in O], [i[a] for i in I]], 1), c.uv(np.array([2., 5.]) if a == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
# ---------------------------------------------------------------- sleeves
def closing(M, T, y, off, k=.045):
    """dark ring between the lining and the limb: from below nobody looks up into it"""
    T = np.array(T, float); o = np.maximum(off(T, y) - k, .012); a, b = outline(T, .5, .5, o), outline(T, .5, .5, 0 * T + .004); R_ = [np.stack([q[0], 0 * T + y + d, q[1]], 1) for q, d in ((a, 0), (b, .02))]; p = P['lin']; face(M, R_, p.uv(15 + 12 * np.sin(np.linspace(0, 6, len(T))), 0)[0], p.uv(0, np.array([6, 24]))[1], (0, -1, 0))
def cap(M, p, r, at, h=.030, s=12): flat(M, [r, r * [.90, 1, .90] + [0, h * .75, 0], r * [.002, 1, .002] + [0, h, 0]], p, (0, 1, 0), s, at)
SLP = [(JT, .056), (.90, .072), (.70, .094), (.48, .130), (.30, .168), (.165, .202), (JS + .012, .208), (JS, .194)]
def pegsleeve(M):
    p, off = P['jsl'], limb_off(SLP, .42); G = limb2(M, p, LT2, [JT, .93, .78, .61, .44, .28, JS + .012, JS], off, JT, gain=lambda y: .85 * float(S01((JT - y) / .14)), line=4, lp=P['lin'], th=.036); cap(M, p, G[0], (34, 28), s=21); closing(M, LT2 + [4.02], .36, off)
B13 = dict(PegJacket=(pegjacket, S), **two(S, 'PegSleeve', 'Arm', pegsleeve))
if __name__ == '__main__': run('mist13', {S: (2048, 1024)}, [paint_v13], B13, [])
