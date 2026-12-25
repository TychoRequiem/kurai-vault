"""Sand 51 in HD (51-hd.png): short sand jacket with a high stand-up collar, short wide sleeves and three cords with wooden pegs; dark brown shirt with sleeves to the elbow; wide knee-length shorts in grey brown with a wine red stripe down the outer side; cloth tie belt. One sheet, v51. Nothing moves: no bones.
Parts: CordJacket, CordSleeveR/L; ElbowSleeveR/L (shirt); TieBelt (belt, knot, two short ends); StripeHip, StripeShortR/L.
Worn with SandOpenSandalR/L + SandFootR/L + SandShinWrapR/L (sand_shared.py). Built after sand_10hd.py (jacket, collar) and sand_08hd.py (shorts). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from draft import _limb
S, KV = 'v51', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
HEM = -.26; APEX, WIDE = .74, .19; TY = (.60, .27, -.06)          # hem of the jacket, neck opening, cords
JT, JS = 1.03, .22; SV = lambda y: (JT - y) * 64                   # jacket sleeve: top, end
ES = -.24                                                          # end of the shirt sleeve
WT, WB = -.365, -.545                                              # belt
HT, RH = -.42, .552; HEML, RISE = -.08, .030                       # trousers: top, round shell under the hip joint; hem, how much higher it is between the legs
WINE = '#52292d'; STR = 7   # set 8: run stripe_v51.py after painting, it brings the stripe to a dye of #5f3944; without it, it shows as #664548: the export takes saturation out of painted colours, not out of dyes                                        # stripe: covers the outer side and 7 units (.11) of front and back
HA = np.radians([8, 20, 34, 50])
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
FX = lambda x: 96 - 64 * x; BX = lambda x: 288 + 64 * x; uf_ = lambda t: 64 * (np.asarray(t, float) - .5)          # x on the body -> across the painting
EDGE = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (.98 - APEX)) ** .95 + .050 * S01((.0 - np.asarray(y, float)) / .26)          # half the opening in front: neck, and a little at the hem
inner = lambda t: 1 - sstep(0, .50, np.where(np.asarray(t, float) % 4 < 1, 9., np.maximum(np.maximum(2 - np.asarray(t, float) % 4, np.asarray(t, float) % 4 - 3), 0)))          # 1 between the legs, 0 further out
# ---------------------------------------------------------------- paint
def calm(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def dash(c, d, q, m=1.):
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def edgeband(c, d, w=5.6, m=1., th=1.0):
    k = sstep(w + .2, w - .2, d) * m; c.layer(k, CLO, th, keep=.7, shadow=.58, sr=1.8); c.D *= 1 - .38 * np.exp(-((d - w - .1) / .45) ** 2) * m
def stripe(c, d):
    """wine red band; d = distance inside its edge (minus = outside)"""
    m = sstep(-.25, .25, d); c.layer(m, WINE, .9, tint=0, keep=1, shadow=.5, sr=1.6); tw = np.sin((c.x * round(c.w * .62) / c.w + c.y * .62) * 2 * np.pi); c.H += .03 * tw * m; c.C = np.clip(c.C * (1 + .05 * tw * m)[..., None], 0, 1); c.D *= 1 - .42 * np.exp(-((d + .1) / .45) ** 2); dash(c, d - 1.7, c.y)
def paint_v51():
    H = V(HEM); J, c = split('jkt', S, [(18, 8), (1004, 8)], 384, H, KV, 51001); c.ripple(.08, 9, 6)
    for q in ((37, V(.40), 60, V(.24), 1.3), (155, V(.40), 132, V(.24), 1.3), (60, V(.62), 84, V(.60), .8), (132, V(.62), 108, V(.60), .8), (62, V(.24), 84, V(.27), .9), (130, V(.24), 108, V(.27), .9), (40, V(.06), 62, V(-.06), 1.1), (152, V(.06), 130, V(-.06), 1.1), (229, V(.42), 258, V(.26), 1.3), (347, V(.42), 318, V(.26), 1.3), (232, V(.10), 264, V(-.02), 1.2), (344, V(.10), 312, V(-.02), 1.2)): crease(c, *q, 2.8, .11)
    for x, y0, d in ((58, -.02, 1), (134, .02, -1), (246, .02, 1), (330, -.02, -1)): c.fold((x, V(y0)), (x + d, H - 2), bend=.03, w=2.9, amp=1.0, taper=(.12, .10))
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    seamline(c, [(288, 0), (288, H)], (1.6,), .5, .7, .42)          # seam down the middle of the back
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.2 * d, -2), (x + 2.2 * d, V(.36)), (x - d, V(.28))], .5, .40); stitches(c, [(x + 3.9 * d, -2), (x + 3.9 * d, V(.35))], (0,))          # armhole
    edgeband(c, H - c.y, 5.8); dash(c, H - c.y - 4.4, c.x * 382.2 / 384)
    ed = EDGE(TOP - c.y / 64) * 64; d = np.abs(c.x - 96) - ed; m = c.x < 192; edgeband(c, np.where(m, d, 99), 5.2, m * 1., .9); dash(c, d - 3.9, c.y, m * 1.)
    c.D *= 1 - .80 * np.exp(-(d / .55) ** 2) * m; c.D *= 1 - .22 * np.exp(-np.maximum(d, 0) / 1.6) * m
    for y in TY:          # knots of the cords and the shade under them; the cord and the peg are shapes
        v = V(y); c.D *= 1 - .42 * np.exp(-((c.y - v - 2.2) / 1.7) ** 2) * sstep(14.5, 11.5, np.abs(c.x - 95)) * m; c.D *= 1 - .30 * np.exp(-((np.hypot((c.x - 104.5) / 3.2, (c.y - v - 1.5) / 6.6)) ** 4)) * m
    calm(c); fine(J, 1.03, .97, celshade=.24, dirt=.015, wear=.35)
    h = SV(JS); A, c = split('jsl', S, [(18, 435), (680, 435)], 256, h, KV, 51002, 2.3); c.ripple(.08, 9, 6)
    for q in ((14, 14, 42, 28, 1.4), (76, 12, 98, 28, 1.5), (136, 16, 156, 32, 1.3), (166, 14, 192, 26, 1.3), (206, 13, 220, 32, 1.4), (238, 18, 250, 36, 1.3)): crease(c, *q, 2.6, .10)
    for x, y0, d, a in ((14, 28, 4, 1.4), (50, 24, -4, 1.4), (84, 32, 3, 1.5), (114, 26, -4, 1.5), (148, 30, 4, 1.3), (184, 26, -4, 1.4), (216, 30, 4, 1.5), (242, 26, -3, 1.3)): c.fold((x, y0), (x + d, h - 5), bend=.03, w=2.9, amp=a, taper=(.12, .08))
    seamline(c, [(-2, 5), (258, 5)], (1.6,)); seamline(c, [(160, 0), (160, h)], (1.6,)); edgeband(c, h - c.y, 6.0); dash(c, h - c.y - 4.6, c.x * 257.4 / 256); calm(c); fine(A, 1.04, .96, celshade=.26, dirt=.015, wear=.35)
    # sleeve of the shirt
    h = (1 - ES) * 64; A, c = split('esl', S, [(18, 1055), (640, 1055)], 256, h, 4.5, 51003, 2.2); c.ripple(.32, 8, 6)
    for q in ((20, 52, 44, 62, 1.4), (74, 58, 98, 50, 1.4), (108, 66, 126, 58, 1.2), (140, 52, 160, 62, 1.2), (178, 62, 204, 54, 1.3), (214, 51, 240, 61, 1.4), (78, 14, 96, 30, 1.2), (214, 14, 200, 30, 1.2)): crease(c, *q, 2.5, .11)
    seamline(c, [(160, 0), (160, h)], (1.6,), .5, .7, .4); edgeband(c, h - c.y, 5.2, 1., .9); dash(c, h - c.y - 3.8, c.x * 257.4 / 256); fine(A, 1.05, .96)
    # shorts
    h = (1 - HEML) * 64; A, c = split('sho', S, [(18, 710), (680, 710)], 256, h, KV, 51004, 2.5); c.ripple(.20, 10, 6); I_ = inner(c.x / 64); e = h - RISE * 64 * I_ - c.y
    for x, y0, y1, d, a in ((92, 2, 50, -4, 1.7), (110, 4, 46, 4, 1.5), (84, 34, 60, -2, 1.3), (212, 4, 50, 5, 1.6), (230, 24, 60, 3, 1.3), (192, 28, 60, -3, 1.2), (18, 16, 60, 3, 1.1), (46, 20, 60, -3, 1.1)): c.fold((x, y0), (x + d, y1), bend=.03, w=2.9, amp=a, taper=(.10, .06))
    for q in ((123, 8, 102, 19, 1.0), (197, 8, 218, 18, .9)): crease(c, *q, 2.5, .10)
    stripe(c, np.maximum(64 + STR - c.x, c.x - (256 - STR))); seamline(c, [(32, -2), (32, h)], (1.6,), .5, .7, .4); seamline(c, [(160, -2), (160, h)], (1.6,))
    edgeband(c, e, 6.2, 1., 1.1) if 0 else None; c.D *= 1 - .42 * np.exp(-((e - 6.3) / .45) ** 2); c.H += .8 * sstep(6.5, 6.0, e); dash(c, e - 4.8, c.x * 257.4 / 256)          # hem without a new layer: the stripe runs on
    q = np.maximum(np.maximum(128 - c.x, c.x - 192), 0); w = lerp(.8, 6.6, S01(c.y / h) ** 1.2); c.D *= 1 - .74 * sstep(w + 1.1, w - 1.1, q); c.D *= 1 - .26 * np.exp(-(q / 9.) ** 2)          # deep shade between the legs, wider towards the hem: two legs, not a skirt
    calm(c, .4); fine(A, 1.05, .95, celshade=.28, dirt=.03, wear=.4)
    h = (HT + 1 + RH * np.sin(HA[-1])) * 64; X, c = pnt('shp', S, 18, 1440, 384, h, 3.9, 51005, True, 2.4); c.ripple(.22, 9, 6); gather(c, 9, -11, 26, 81, 1.0)
    stripe(c, np.where(np.abs(c.x - 224) < 80, 32 + STR - np.abs(c.x - 224), np.maximum(64 + STR - c.x, c.x - (384 - STR))))
    for x in (128, 320): seamline(c, [(x, 0), (x, h + 3)], (1.6,), .5, .8, .5); c.D *= 1 - .45 * np.exp(-((c.x - x) / lerp(1.2, 5.0, S01((c.y - 18) / 24))) ** 2) * sstep(14, 40, c.y)
    [crease(c, *q, 1.2, 2.8, .10) for q in ((121, 26, 96, 38), (135, 26, 160, 38), (313, 26, 288, 38), (327, 26, 352, 38))]; calm(c, .4); fine(X, 1.03, .97, celshade=.24, dirt=.03, wear=.4)
    # belt: wound twice
    h = (WT - WB) * 64; U_, c = pnt('blt', S, 18, 1722, 384, h, 4.4, 51006, True, 1.6); c.ripple(.28, 3, 11); r = np.random.default_rng(51)
    yy = h * .46 + .9 * np.sin(c.x / 384 * 4 * np.pi + .6); m = sstep(.25, -.25, c.y - yy); c.layer(m, CLO, 1.0, keep=.4, shadow=.62, sr=1.6); c.hem(m, 1.0, .7); c.D *= 1 - .38 * np.exp(-((c.y - yy) / .42) ** 2)
    for x in r.uniform(0, 384, 15): y = r.uniform(2, h - 2); c.fold((x, y), (x + r.uniform(20, 38), y + r.uniform(-1.2, 1.2)), w=1.4, amp=.6, taper=(.2, .1))
    for d in (1, -1): [c.fold((96 + 4 * d, h * .5 + k), (96 + 26 * d, h * .5 + 2.2 * k), w=1.3, amp=1.0, taper=(.3, .05)) for k in (-2, 0, 2)]
    calm(c, .4); fine(U_, 1.06, .95, celshade=.24, dirt=.03, wear=.4)
    # right-hand column: collar, shoulders, small pieces
    L, c = pnt('collar', S, 1345, 435, 200, 27, 3.2, 51007, smooth=1.6); c.ripple(.08, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); edgeband(c, e, 4.4, 1., .8); dash(c, e - 3.2, np.where(e >= c.y - .01, c.x, c.y)); seamline(c, [(0, 24.4), (200, 24.4)], (-1.8,), .6); calm(c); fine(L, 1.05, .97, dirt=.015, wear=.35)
    I, c = pnt('collarin', S, 1345, 545, 200, 20, 3.2, 51008, smooth=2, col='#b4b0a8'); c.ripple(.2, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); calm(c); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 1345, 640, 42, 60, 3.0, 51009, smooth=2); c.ripple(.08, 7, 6); calm(c); fine(T, 1.02, 1.02); lining(S, 1510, 640, 51010, '#8f8b84')
    N, c = pnt('knot', S, 1640, 640, 34, 34, KV, 51011, smooth=1.7); c.ripple(.12, 6, 5); [crease(c, *q, 1.5, 2.0, .14) for q in ((5, 5, 8, 29), (13, 4, 15, 31), (22, 4, 21, 31), (29, 6, 27, 28))]; calm(c, .4); fine(N, 1.05, .92, celshade=.28, dirt=.02)
    B, c = pnt('bnd', S, 1345, 860, 30, 9, 7, 51012, smooth=1.3); c.ripple(.10, 8, 3); [c.fold((0, y), (r.uniform(12, 26), y + d), w=1.2, amp=.8, taper=(.3, .05)) for y, d in ((3, .4), (6, -.3))]; e = np.minimum(np.minimum(c.y, 9 - c.y), 30 - c.x); dash(c, e - 1.3, c.x, sstep(4, 7, c.x)); calm(c, .4); fine(B, 1.04, 1.0, celshade=.24, dirt=.02)
    W, c = pnt('wod', S, 1850, 640, 7, 18, 8, 51013, smooth=.8, col='#8a6c4c', tint=0); c.H += .3 * c.noise(4, .5); c.C = np.clip(c.C * (1 + .10 * np.sin(c.x * 2.1 + .6 * np.sin(c.y * .5)))[..., None], 0, 1); m = c.rect(-1, 7.2, 9, 10.8); c.layer(m, '#463c38', .6, tint=0); W.done(rough=.68, dirt=.1)
    C, c = pnt('crd', S, 1600, 860, 10, 34, 6, 51014, smooth=.8, col='#4a3f3a', tint=0); q = (c.y / 4.2 + c.x / 10) % 1; c.H += .6 * np.sin(np.pi * q) ** .7; c.D *= 1 - .26 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); C.done(rough=.8, dirt=.1)
# ---------------------------------------------------------------- jacket
DP = [(1.02, .112, .112), (.72, .132, .118), (.40, .140, .122), (.05, .138, .122), (HEM, .140, .134)]; SQ = [(1.0, .052), (.62, .060), (.0, .060), (HEM, .082)]
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y)); GN = .85
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def warp(T, y): v = float(EDGE(y)); T = np.asarray(T, float); return np.where(T > 1.03, 1.03 + (T - 1.03) * (2 - v - 1.03) / .97, T)
def cordjacket():
    M = Mesh('CordJacket', 'Torso'); p = P['jkt']; ys = [1.02, .945, .86, APEX, .60, .42, .24, .06, -.08, -.18, HEM + .012, HEM]
    for at, w, e in ((lambda T: T, 1, 1), (lambda T: 4 - T, 1, 1), (lambda T: 3 + T, 0, 0), (lambda T: 7 - T, 0, 0)): sheet(M, p, 1, .5, TF, ys, bs, TOP, lambda T_, y, at=at, w=w: at(warp(T_, y) if w else T_), GN, .032, 3, tuck=(1, 0), ends=(0, e), uf=uf_, med=MED(p), lp=P['lin'])
    X = np.array([.190, .215, .38, .54, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat(((X - .19) / .824 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    collar51(M)
    for y in TY:
        z = lambda x, u: on(bs, x, y, u)[2]; rod(M, P['crd'], (.205, y - .004, z(.2, .022)), (-.185, y + .004, z(-.185, .022)), .030, 6, None, 0, 3); rod(M, P['wod'], (-.120, y + .108, z(-.12, .062)), (-.126, y - .108, z(-.12, .062)), .040, 6, None, .28, 2)
    return M.finish(56)
def collar51(M, back=1.365, front=1.185, r0=(.590, .580), r1=(.690, .680), n=19, base=.97, th=.040, half=(149., 161.)):
    """collar10 of sand_10hd.py, higher; the front edges lean back, so the chin stays free"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .10, .35, .65, 1.]); cu = np.linspace(2, 198, n); rl = lambda k: c.rel(cu, np.full(n, k * 27)) * .7 - MED(c) * .7; pa = lambda k: np.radians(np.linspace(-1, 1, n) * lerp(half[0], half[1], k))
    def ring_(k, d, dy=0): a = pa(k); top = back - (back - front) * ((1 - np.cos(a)) / 2) ** 1.8; return np.stack([np.sin(a) * (lerp(r1[0], r0[0], k ** .8) - d), lerp(top + dy, base - .07 * (1 + np.cos(a)) / 2, k), np.cos(a) * (lerp(r1[1], r0[1], k ** .8) - d)], 1)
    O = [ring_(k, -rl(k)) for k in q]; I = [ring_(k, th) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], ring_(0, th * .5, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
    for a, d in ((0, -1), (-1, 1)): w = pa(.5)[a]; face(M, np.stack([[o[a] for o in O], [i[a] for i in I]], 1), c.uv(np.array([2., 5.]) if a == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
# ---------------------------------------------------------------- sleeves
def closing(M, T, y, off, k=.045):
    """dark ring between the lining and the limb: from below nobody looks up into it"""
    T = np.array(T, float); o = np.maximum(off(T, y) - k, .012); a, b = outline(T, .5, .5, o), outline(T, .5, .5, 0 * T + .004); R_ = [np.stack([q[0], 0 * T + y + d, q[1]], 1) for q, d in ((a, 0), (b, .02))]; p = P['lin']; face(M, R_, p.uv(15 + 12 * np.sin(np.linspace(0, 6, len(T))), 0)[0], p.uv(0, np.array([6, 24]))[1], (0, -1, 0))
def cap(M, p, r, at, h=.030, s=12): flat(M, [r, r * [.90, 1, .90] + [0, h * .75, 0], r * [.002, 1, .002] + [0, h, 0]], p, (0, 1, 0), s, at)
SLP = [(JT, .056), (.90, .072), (.70, .092), (.48, .128), (.32, .166), (.245, .190), (JS + .012, .196), (JS, .182)]
def cordsleeve(M):
    p, off = P['jsl'], limb_off(SLP, .42); G = limb2(M, p, LT2, [JT, .93, .78, .62, .46, .34, JS + .012, JS], off, JT, gain=lambda y: .85 * float(S01((JT - y) / .14)), line=4, lp=P['lin'], th=.036); cap(M, p, G[0], (34, 28), s=21); closing(M, LT2 + [4.02], .40, off)
ESP = [(1.0, .022), (.80, .034), (.50, .046), (.20, .054), (-.06, .062), (-.18, .066), (ES + .012, .064), (ES, .052)]
TL = [.02, .5, .97, 1.03, 1.35, 1.68, 1.97, 2.03, 2.5, 2.97, 3.03, 3.35, 3.7, 3.97]
def elbowsleeve(M): p = P['esl']; G = limb2(M, p, TL, [1.0, .84, .60, .36, .18, .04, -.10, ES + .012, ES], limb_off(ESP, .45), 1.0, gain=lambda y: .75 * float(S01((1.0 - y) / .14)), line=2, th=.034); cap(M, p, G[0], (50, 17), .012)
# ---------------------------------------------------------------- belt
bl_ = lambda t: np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2)
BQ = [(WT, .076), (WT - .014, .098), (-.455, .106), (WB + .014, .098), (WB, .078)]
bo = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(BQ, y) - .022, pk(BQ, y) + .014 * bl_(t))
def tiebelt():
    M = Mesh('TieBelt', 'Torso'); sheet(M, P['blt'], 1, .5, [.02, .5, .97, 1.03, 1.4, 1.7, 2.0, 2.3, 2.6, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02], [WT, WT - .014, -.42, -.455, -.50, WB + .014, WB], bo, WT, gain=1., tuck=(1, 1))
    for pts, w in ((((.030, -.450, -.655), (.052, -.52, -.668), (.095, -.64, -.652), (.125, -.76, -.640), (.140, -.865, -.640)), (.085, .115, .125)), (((-.025, -.450, -.650), (-.040, -.52, -.660), (-.068, -.63, -.645), (-.088, -.73, -.634), (-.100, -.815, -.634)), (.085, .110, .120))): strip3(M, 'bnd', pts, [(0, .1, -1)] * 5, w, .024, sub=2, ends=True)
    pillow(M, P['knot'], A3(.002, -.452, -.592), (.175, .185, .115), rot_z(5), (5, 5), .7, edge=.5); return M.finish(56)
# ---------------------------------------------------------------- shorts
def stripehip():
    """hips that run on under the hip joint as a round shell about the axis of the legs (SandHip of 7); the tops of the legs lie just inside it"""
    M = Mesh('StripeHip', 'Torso'); p = P['shp']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]; an = lambda y: max(0., (-1.0 - y) / RH)
    off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), .040 - .024 * min(1., an(y) / .35), pk([(HT, .032), (-.70, .044), (-1.0, RH - .5)], y))
    def mod(Q, y, t):
        a = an(y)
        if a: Q = Q.copy(); Q[:, 1] = -1.0 - RH * np.sin(a); Q[:, 2] *= np.cos(a)
        return Q
    sheet(M, p, 1, .5, T, [HT, HT - .012, -.56, -.78, -1.0] + [-1.0 - RH * a for a in HA], off, HT, gain=lambda y: .35 * float(S01((y + 1.02) / .25)), tuck=(1, 0), yf=lambda t, y: np.full(len(t), -1.0 - RH * np.sin(an(y)) if y < -1 else y, float), mod=mod)
    x, z = outline(np.array(T), 1, .5, np.full(len(T), .020)); e = np.stack([x, 0 * x - 1.016, z], 1); flat(M, [e, e * [.5, 1, .5], e * [.02, 1, .02]], p, (0, -1, 0)); return M.finish(56)
SHO = [(1.0, .026), (.92, .042), (.80, .058), (.55, .098), (.30, .142), (.05, .186), (HEML + .012, .206), (HEML, .192)]
def stripeshort(M):
    p, o_ = P['sho'], limb_off(SHO, .42); off = lambda t, y: o_(t, y) * np.interp(np.asarray(t, float) % 4, [0, 1.40, 1.80, 1.97, 2.0, 2.03, 2.3, 2.97, 3.03, 3.20, 3.60, 4], [1, 1, .66, .26, .30, .8, 1, .9, .34, .66, 1, 1])
    G = limb2(M, p, LT2, [1.0, .92, .76, .56, .38, .20, .08, .06, HEML + .012, HEML], off, 1.0, gain=lambda y: .95 * float(S01((.84 - y) / .22)), line=4, lp=P['lin'], th=.04, yf=lambda t, y: y + RISE * inner(t) * float(S01((.40 - y) / .47))); capring(M, p, G[0]); closing(M, LT2 + [4.02], .09, off)
B51 = dict(CordJacket=(cordjacket, S), **two(S, 'CordSleeve', 'Arm', cordsleeve), **two(S, 'ElbowSleeve', 'Arm', elbowsleeve), TieBelt=(tiebelt, S), StripeHip=(stripehip, S), **two(S, 'StripeShort', 'Leg', stripeshort))
if __name__ == '__main__': run('sand51', {S: (2048, 2048)}, [paint_v51], B51, [])