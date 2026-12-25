"""Leaf 46 in HD (46-hd.png): young fighter, everything for everyone. Sheets: v46 (vest, collar, plate sash, shorts), s46 (wide shirt: body, tail, sleeves). Reused: CalfLeg of 42 (leggings), Wrap Sandals of l4 with their shin bandage.
Parts: ShortVest; WideBody, WideTail (shirt below the sash), WideSleeveR/L; PlateSash (attachment Symbol_Plate = the village picture); WideHip, WideShortR/L. Drawn: leaf46_shirt, leaf46_pants.
Vest = the short open brother of the Open Vest (2) and the Closed Flak Vest (43): same collar, padding, folds, stitches. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
S, B, K46 = 'v46', 's46', 6.2; TOP = 1.02; V = lambda y: (TOP - y) * 64
HEM, BAND = -.16, -.045          # vest: lower edge, seam of the hem band
W_ = lambda y: float(np.interp(np.mean(y), [HEM, .30, .80, 1.0], [.42, .39, .36, .335]))          # half the opening
# ---------------------------------------------------------------- vest, sash, shorts
def paint_v46():
    J, c = split('vst', S, [(18, 8), (850, 8), (18, 500)], 384, 76, K46, 4601); c.ripple(.34, 9, 6); v = V
    c.H += 1.0 * np.sin(np.pi * S01(c.y / v(BAND))) ** .7          # padded, as 43
    for x, d in ((64, 1), (192, -1)): crease(c, x + 3 * d, 45, x + 18 * d, 57, 1.1, 2.8, .10 * d); crease(c, x + 4 * d, 64, x + 22 * d, 58, .8, 2.7, .12 * d)
    for x, d in ((256, 1), (384, -1)): crease(c, x + 3 * d, 42, x + 24 * d, 56, 1.3, 2.8, .12 * d); crease(c, x + 5 * d, 64, x + 30 * d, 58, 1.1, 2.7, .12 * d)
    for d, x0 in ((1, 64), (-1, 192)): seamline(c, [(x0 + 2 * d, 27), (x0 + 22 * d, 21), (x0 + 33 * d, 18.5)], (1.6,), .5, .7, .40)          # chest seam of 2 and 43
    seamline(c, [(254, v(.42)), (290, v(.39)), (320, v(.38)), (350, v(.39)), (386, v(.42))], (-1.6,), .5, .7, .40)
    for x in (32, 224): seamline(c, [(x, 0), (x, 80)], (1.6, 3.1))
    for x, d in ((64, 1), (192, -1), (256, 1), (384, -1)):          # bound armholes
        a = c.poly([(x - d, -4), (x + 3.6 * d, -4), (x + 3.6 * d, 90), (x - d, 90)], .2); c.layer(a, CLO, .8, keep=.7, shadow=.45); c.hem(a, 1., .6); stitches(c, [(x + 2.4 * d, 0), (x + 2.4 * d, 76)], (0,))
    y = v(BAND); m = c.rect(-9, y, 393, 90); c.layer(m, CLO, 1.2, keep=.5, shadow=.6, sr=1.8); c.hem(m, 1.2, .7); ink(c, [(-2, y), (386, y)], .5, .45); stitches(c, [(-2, y), (386, y)], (1.7,)); stitches(c, [(-2, v(HEM) - 1.8), (386, v(HEM) - 1.8)], (0,))
    w = 64 * np.interp(-c.y, [-v(q) for q in (HEM, .30, .80, 1.0)], [.42, .39, .36, .335]); f = (np.abs(c.x - 128) < 60) * 1.; e = np.abs(c.x - 128) - w; m = sstep(5.6, 5.2, e) * f; c.layer(m, CLO, 1.0, keep=.6, shadow=.5, sr=1.8); c.hem(m, 1., .6); c.D *= 1 - .36 * np.exp(-((e - 5.6) / .45) ** 2) * f          # turned front edges
    q = (c.y / 3.9) % 1; g = np.exp(-((e - 4.1) / .34) ** 2) * sstep(.36, .28, np.abs(q - .5)) * f; r = np.exp(-((e - 4.1) / .85) ** 2) * f; c.H += .38 * g - .20 * r; c.D *= (1 - .20 * r * (1 - g)) * (1 + .26 * g)
    fine(J, 1.03, .95, wear=.6, celshade=.22)
    L, c = pnt('collar', S, 18, 1500, 200, 27, 3.95, 4603, smooth=1.7); c.ripple(.35, 4, 9); c.H += 1.6 * np.sin(np.pi * S01(c.y / 27)) ** .8; [crease(c, x, 21, x + d, 12, .8, 2.4) for x, d in ((52, 18), (148, -18))]; seamline(c, [(0, 23.4), (200, 23.4)], (-1.6,), .6); m = c.rect(-3, -3, 210, 3.0); c.hem(m, 1.2, .9); stitches(c, [(0, 4.6), (200, 4.6)], (0,)); [stitches(c, [(x, 4.6), (x, 23)], (0,)) for x in (4.6, 195.4)]; fine(L, 1.07, .95)
    I, c = pnt('collarin', S, 18, 1640, 200, 20, 3.2, 4604, smooth=2, col='#a9a9a9'); c.ripple(.5, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); fine(I, 1., .58, twill=0, celshade=.15)
    T, c = pnt('should', S, 850, 1500, 42, 60, 3.0, 4605, smooth=2); c.ripple(.3, 7, 6); stitches(c, [(38.6, 0), (38.6, 60)], (0,)); stitches(c, [(36.6, 0), (36.6, 60)], (0,)); fine(T, 1.06, 1.06)
    # shorts: two halves of 128 (outside and front, outside and back); front and back pleats, side seam, stitched hem
    A, c = split('sho', S, [(850, 500), (850, 936)], 256, 66, K46, 4606, 2.5); c.ripple(.34, 10, 5)
    for x, y0, y1, d, a in ((84, 2, 46, -5, 1.9), (104, 2, 38, 4, 1.7), (74, 28, 58, -2, 1.3), (114, 22, 58, 3, 1.3), (212, 4, 44, 6, 1.6), (232, 20, 58, 3, 1.4), (16, 16, 58, 3, 1.3), (48, 20, 58, -3, 1.2)): c.fold((x, y0), (x + d, y1), bend=.03, w=2.8, amp=a, taper=(.10, .06))          # long calm folds down to the hem
    for q in ((124, 7, 104, 16, 1.2), (196, 7, 214, 15, 1.2)): crease(c, *q, 2.5, .10)
    seamline(c, [(32, -2), (32, 70)], (1.6, 3.1)); seamline(c, [(160, -2), (160, 70)], (1.6,)); c.D *= 1 - .42 * np.exp(-(np.maximum(np.maximum(123 - c.x, c.x - 197), 0) / 3.2) ** 2) * sstep(0, 10, c.y); y = 55.4; m = c.rect(-9, y, 270, 80); c.layer(m, CLO, 1.2, keep=.6, shadow=.6, sr=1.9); c.hem(m, 1.2, .7); ink(c, [(-2, y), (258, y)], .5, .45); stitches(c, [(-2, y), (258, y)], (1.6,)); fine(A, 1.05, .93)
    X, c = pnt('whp', S, 1010, 1500, 256, 36, 4.0, 4607, True, 2.2); c.ripple(.35, 9, 6); m = c.rect(-9, -3, 270, 8); c.layer(m, CLO, 1.2, keep=.6, shadow=.7); c.hem(m, 1.1, .6); ink(c, [(-2, 8), (258, 8)], .5, .5); stitches(c, [(-2, 8), (258, 8)], (-1.6,)); [seamline(c, [(x, 8), (x, 40)], (1.6,)) for x in (85.3, 213.3)]; [c.fold((x, 8), (x + d, 34), w=2.2, amp=1.3, taper=(.42, .05)) for x, d in ((66, -3), (76, 2), (95, -2), (105, 3), (196, -3), (230, 3))]; fine(X, 1.04, .96)
    # sash: three calm turns, one crosses at the back
    U_, c = pnt('psh', S, 18, 1366, 384, 23, 5.1, 4608, True, 1.7); c.ripple(.35, 3, 11); r = np.random.default_rng(46)
    for i, (y0, a, ph) in enumerate(((15.4, .7, .6), (7.4, .9, 2.2), (-6, 0, 0))): yy = y0 + a * np.sin(c.x / 384 * 2 * np.pi + ph); m = sstep(-.25, .25, c.y - yy) * sstep(10.6, 10.2, c.y - yy) if i < 2 else sstep(8.6, 8.2, c.y - .9 * np.sin(c.x / 384 * 2 * np.pi + 2.2)); c.layer(m, CLO, 1.0, keep=.35, shadow=.62, sr=1.6); c.hem(m, 1.0, .7); c.D *= 1 - .36 * np.exp(-((c.y - yy) / .40) ** 2) * (i < 2)
    x0, y0, x1, y1 = 262, -6, 376, 29; m = c.poly([(x0, y0 - 3.6), (x1, y1 - 3.6), (x1 + 4, y1 + 5), (x0 - 4, y0 + 5)], .3); c.layer(m, CLO, 1.0, keep=.3, shadow=.65, sr=1.6); c.hem(m, 1., .7); ink(c, [(x0, y0 - 3.6), (x1, y1 - 3.6)], .45, .45); ink(c, [(x0 - 4, y0 + 5), (x1 + 4, y1 + 5)], .45, .45)
    for x in r.uniform(0, 384, 13): y = r.uniform(3, 20); c.fold((x, y), (x + r.uniform(20, 38), y + r.uniform(-1.6, 1.6)), w=1.5, amp=.6, taper=(.2, .1))
    fine(U_, 1.07, .92, celshade=.26)
    H, c = pnt('plt', S, 18, 1450, 46, 17, 2.3, 4609, smooth=1.) if False else pnt('plt', S, 1200, 1690, 46, 17, 11, 4609, smooth=1.2, col='#a6a8a8', tint=0)          # the plate of the present headbands, with four rivets
    c.layer(np.ones_like(c.H), '#a6a8a8', 0, tint=0, metal=1); m = c.rect(1.5, 1.5, 44.5, 15.5, 2.2); c.layer(m, '#b4b6b5', .7, tint=0, metal=1); c.hem(1 - m, 1, .6); [rivet2d(c, x, y, .95, '#c2c3c0') for x in (4.4, 41.6) for y in (4.1, 12.9)]; [ink(c, [(x, y), (x + 5, y + 1.6)], .16, .22) for x, y in ((9, 12), (30, 3.6), (36, 9.5), (13, 5.2))]; H.done(dirt=.10, wear=.7, rough=.5, pad=8)
    lining(S, 1750, 1690, 4610, '#7c7c80')
VP = [(1.02, .085, .085), (.72, .142, .116), (.40, .156, .124), (.05, .156, .130), (-.03, .152, .132), (-.055, .160, .142), (-.13, .164, .146), (HEM, .150, .134)]
VE = [(1.02, .066), (.85, .086), (HEM, .090)]
def vsurf(t, y):
    t = np.asarray(t, float); q = t % 6; y = np.mean(y); g = lambda A, k: float(np.interp(-y, [-a[0] for a in A], [a[k] for a in A])); fr, bk, e = g(VP, 1), g(VP, 2), g(VE, 1); b = np.sin(np.pi * np.clip(q - 1, 0, 2) / 2).clip(0) ** .5; d = np.sin(np.pi * np.clip(q - 4, 0, 2) / 2).clip(0) ** .5
    return np.where(side6(t), .045 + .4 * ((fr + bk) / 2 - .08), np.where(q < 3.5, lerp(e, fr, b), lerp(e, bk, d)))
side_ = lambda bs, o=.028: lambda t, y: np.where(side6(np.asarray(t, float) % 6) & (np.mean(y) > .42), o, bs(t, y))          # under the arm: just over the shirt, still inside the arm
def shortvest():
    M = Mesh('ShortVest', 'Torso'); p = P['vst']; ys = [1.02, .90, .76, .58, .40, .20, .04, -.03, -.055, -.10, -.148, HEM]; bs = side_(vsurf); A = [4 - x for x in RT[:1:-1]] + [3.5, 3.97, 4.0]; A[0] = 2.0001
    def warp(T, y): w = W_(y); r = (T > 1.03) & (T <= 2); l = (T > 2) & (T < 2.97); return np.where(r, 1.03 + (T - 1.03) * (2 - w - 1.03) / .97, np.where(l, 2.97 - (2.97 - T) * (2.97 - 2 - w) / .97, T))
    for T, w, e in ((RT, warp, (0, 1)), (A, warp, (1, 0)), ([4.0] + BT, None, (0, 0))): sheet(M, p, 1, .5, T, ys, bs, 1.02, w, lambda y: .85 * float(S01((1.0 - y) / .2)), .075, 3, tuck=(1, 0), ends=e, lp=P['lin'], mod=neckmod(1.0, .985))
    X = np.array([.34, .365, .52, .70, .88, .960, 1.000, 1.016]); H_ = np.array([-.03, 0, .010, .012, .010, .004, -.006, -.040]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder of 43
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(vsurf(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(.985), o(.985, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.925, -o(.925) + .006), (.990, -f - .004), (1.026, -f + .030), (1.042, 0), (1.026, b - .030), (.990, b + .004), (.925, o(.925, 1) - .006)))])
        a_, b_ = s_.uv(np.repeat(((X - .34) / .706 * 42)[:, None], 7, 1), np.repeat((W * 60)[None], 8, 0)); face(M, np.array(G), a_, b_, (0, 1, 0))
    stand(M, 1.475, 1.265, (.655, .67), (.750, .750), 147, 17, th=.088); return M.finish(54)
YP, HP = -.30, .345; SP = [(YP, .095), (YP - .014, .118), (YP - .10, .128), (YP - .26, .134), (YP - HP + .014, .128), (YP - HP, .098)]
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
def platesash():
    M = Mesh('PlateSash', 'Torso'); p = P['psh']; T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [YP, YP - .014, YP - .08, YP - .15, YP - .22, YP - .29, YP - HP + .014, YP - HP], lambda t, y: pk(SP, y) + .014 * np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2), YP, gain=1., kv=23 / (HP * 64), tuck=(1, 1))
    h = P['plt']; k = .385 / .36; x = np.array([-.36, -.353, -.29, -.145, 0, .145, .29, .353, .36]) * k; d = np.array([.004, .040, .052, .056, .058, .056, .052, .040, .004]); yy = [.142, .136, .118, 0, -.118, -.136, -.142]; e = [-.05, -.012, 0, .003, 0, -.012, -.05]; W = [np.stack([x, 0 * x + YP - HP / 2 + y, -(.5 + .118 + d + q)], 1) for y, q in zip(yy, e)]; face(M, W, h.uv(np.linspace(46, 0, 9), 0)[0], h.uv(0, np.array([0, .7, 2, 8.5, 15, 16.3, 17]))[1], (0, 0, -1)); return M.finish(56)
def widehip():
    M = Mesh('WideHip', 'Torso'); p = P['whp']; G = sheet(M, p, 1, .5, [.02, .97, 1.03, 1.6, 2.4, 2.97, 3.03, 3.97, 4.03, 4.65, 5.35, 5.97, 6.02], [-.50, -.512, -.74, -1.0, -1.022], lambda t, y: 0 * t + .034, -.50, gain=lambda y: .4 * float(S01((y + 1.0) / .12)), tuck=(1, 0), ku=p.w / 384)
    e = G[-1]; flat(M, [e, e * [.5, 1, .5] - [0, .006, 0], e * [.02, 1, .02] - [0, .008, 0]], p, (0, -1, 0)); return M.finish(56)
SHO = [(1.0, .030), (.93, .046), (.70, .076), (.45, .102), (.16, .132), (.135, .142), (.05, .150), (.035, .136)]
def wideshort(M):
    G = limb2(M, P['sho'], LT2, [1.0, .93, .76, .56, .36, .16, .135, .09, .048, .035], limb_off(SHO, .5), 1.0, gain=lambda y: .95 * float(S01((1.0 - y) / .16)), line=3, lp=P['lin'], th=.04); capring(M, P['sho'], G[0])
BV = dict(ShortVest=(shortvest, S), PlateSash=(platesash, S), WideHip=(widehip, S), **two(S, 'WideShort', 'Leg', wideshort))
# ---------------------------------------------------------------- wide shirt
BOT, TT_ = -.46, -.44
neck = lambda x: .165 * np.sqrt(np.clip(1 - (np.asarray(x, float) / .47) ** 2, 0, 1))          # depth of the round neck in front
def paint_s46():
    J, c = split('shb', B, [(18, 8), (850, 8), (18, 630)], 384, 96, K46, 4621); c.ripple(.34, 9, 6); r = np.random.default_rng(12)
    for x, y0, x1, y1, a in ((72, 42, 96, 58, 1.2), (184, 42, 160, 58, 1.2), (110, 66, 104, 90, 1.2), (142, 62, 150, 90, 1.3), (82, 70, 78, 92, 1.1), (172, 72, 178, 92, 1.1), (264, 46, 288, 62, 1.3), (376, 46, 352, 62, 1.3), (306, 64, 300, 90, 1.2), (336, 60, 342, 90, 1.2), (276, 72, 272, 92, 1.1), (364, 72, 368, 92, 1.1), (24, 60, 28, 90, 1.1), (232, 60, 228, 90, 1.1)): c.fold((x, y0), (x1, y1), bend=.05, w=2.8, amp=a, taper=(.12, .05))
    for x in np.linspace(6, 384, 22, endpoint=False) + r.uniform(-4, 4, 22): c.fold((x, 92), (x + r.uniform(-3, 3), 92 - r.uniform(6, 14)), w=2.2, amp=.9 * r.uniform(.6, 1.2), taper=(.42, .05))          # gathered above the sash
    e = [(128 + x * 64, V(1.0) + float(neck(x)) * 64) for x in np.linspace(-.47, .47, 25)]; d, t, _ = c.dist(e); d = np.abs(d) * (np.abs(c.x - 128) < 40); m = sstep(3.9, 3.6, d) * (np.abs(c.x - 128) < 40); c.layer(m, CLO, 1.0, keep=.5, shadow=.55); c.hem(m, 1., .6); c.D *= 1 - .32 * np.exp(-((d - 3.8) / .45) ** 2) * (np.abs(c.x - 128) < 36)
    for x in (32, 224): seamline(c, [(x, 0), (x, 96)], (1.6,), .5, .7, .4)
    fine(J, 1.05, .95)
    A, c = split('wsl', B, [(850, 630), (850, 1080)], 256, 66, K46, 4622, 2.3); c.ripple(.33, 8, 6)
    for x, y0, x1, y1, a in ((18, 14, 42, 28, 1.4), (76, 12, 96, 30, 1.6), (134, 16, 154, 34, 1.4), (166, 16, 190, 28, 1.4), (204, 12, 216, 34, 1.5), (236, 16, 246, 36, 1.4)): crease(c, x, y0, x1, y1, a, 2.6, .10)
    for x, y0, d, a in ((14, 34, 4, 1.4), (52, 30, -4, 1.4), (84, 34, 3, 1.5), (112, 30, -4, 1.4), (144, 34, 4, 1.3), (180, 32, -3, 1.4), (212, 34, 4, 1.4), (240, 30, -4, 1.3)): c.fold((x, y0), (x + d, 60), bend=.03, w=2.8, amp=a, taper=(.10, .06))
    seamline(c, [(-2, 5), (258, 5)], (1.6,)); seamline(c, [(160, 0), (160, 66)], (1.6,)); y = 59.4; m = c.rect(-9, y, 270, 80); c.layer(m, CLO, .9, keep=.6, shadow=.55); c.hem(m, 1.1, .7); ink(c, [(-2, y), (258, y)], .5, .42); stitches(c, [(-2, y), (258, y)], (1.6,)); fine(A, 1.05, .95)
    Q, c = pnt('wtl', B, 18, 1530, 384, 40, 5.1, 4623, True, 2.2); c.ripple(.34, 9, 6)
    for x in np.linspace(5, 384, 24, endpoint=False) + r.uniform(-4, 4, 24): c.fold((x, 8), (x + r.uniform(-3, 3), 12 + r.uniform(5, 15)), w=2.2, amp=.9 * r.uniform(.6, 1.2), taper=(.42, .05))
    for x, d, a in ((78, -5, 1.5), (104, -4, 1.3), (128, 2, 1.1), (152, 4, 1.4), (178, 5, 1.5), (268, -5, 1.4), (296, -3, 1.3), (330, 3, 1.4), (366, 5, 1.4), (22, 3, 1.2), (44, -3, 1.2), (214, 3, 1.2), (238, -3, 1.2)): c.fold((x, 10), (x + d, 34), bend=.04, w=2.7, amp=a, taper=(.12, .06))
    c.D *= 1 - .26 * np.exp(-((c.y - 11) / 5) ** 2); [seamline(c, [(x, 0), (x, 40)], (1.6,), .5, .7, .4) for x in (32, 224)]; y = 34.2; m = c.rect(-9, y, 393, 60); c.layer(m, CLO, .9, keep=.6, shadow=.55); c.hem(m, 1.1, .7); ink(c, [(-2, y), (386, y)], .5, .42); stitches(c, [(-2, y), (386, y)], (1.6,)); fine(Q, 1.05, .95)
    T, c = pnt('should', B, 850, 1760, 42, 60, 3.0, 4625, smooth=2); c.ripple(.3, 7, 6); seamline(c, [(37.5, -2), (37.5, 62)], (-1.6,), .5, .6, .4); fine(T, 1.05, 1.05); lining(B, 1010, 1760, 4626, '#8c8a86')
SHP = [(1.02, .034, .034), (.72, .056, .050), (.30, .070, .064), (-.05, .082, .078), (-.17, .096, .092), (-.235, .112, .108), (-.29, .100, .096), (-.33, .072, .070), (BOT, .046, .046)]
def widebody():
    M = Mesh('WideBody', 'Torso'); p = P['shb']; full = surf(SHP, .030); bs = side_(full, .010); ys = [1.0, .90, .76, .56, .34, .12, -.05, -.16, -.235, -.29, -.34, BOT]; A = [4 - x for x in RT[:1:-1]] + [3.5, 3.97, 4.0]; A[0] = 2.0001
    dip = lambda t, y: y - neck(2 - np.asarray(t, float)) * (np.asarray(t, float) < 3) * S01((y - .56) / .44)
    for T, f in ((RT, dip), (A, dip), ([4.0] + BT, None)): sheet(M, p, 1, .5, T, ys, bs, 1.02, None, lambda y: .8 * float(S01((1.0 - y) / .2)), .03, 0, tuck=(1, 1), yf=f)
    tops(M, x0=.47, x1=1.008, lift=-.022, z=.535); return M.finish(56)
TLP = [(TT_, .050), (-.58, .072), (-.66, .088), (-.80, .116), (-1.035, .182)]
def widetail():
    M = Mesh('WideTail', 'Torso'); p = P['wtl']; T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [TT_, -.56, -.66, -.76, -.88, -.955, -1.023, -1.035], lambda t, y: pk(TLP, y) + 0 * np.asarray(t, float), TT_, gain=.9, th=.036, line=4, lp=P['lin'], kv=40 / ((TT_ + 1.035) * 64)); return M.finish(56)
WSL = [(1.0, .024), (.90, .050), (.60, .078), (.30, .108), (.10, .136), (.075, .146), (-.005, .156), (-.02, .142)]
widesleeve = lambda M: capring(M, P['wsl'], limb2(M, P['wsl'], LT2, [1.0, .93, .80, .62, .44, .26, .095, .075, .03, -.008, -.02], limb_off(WSL, .45), 1.0, gain=lambda y: .85 * float(S01((1.0 - y) / .14)), line=4, lp=P['lin'], th=.036)[0])
BS = dict(WideBody=(widebody, B), WideTail=(widetail, B), **two(B, 'WideSleeve', 'Arm', widesleeve))
def shirt46(t, l):
    """wide linen shirt with a round neck: shows under other vests and jackets"""
    x = np.linspace(-.47, .47, 25); nk = [(128 + q * 64, float(neck(q)) * 64) for q in x] + [(160, -8), (96, -8)]; hole = t.poly(nk, .3); m = t.rect(-9, -9, 400, 140) * (1 - hole); t.layer(m, '#e2e2e2', 0); t.ripple(.5, 9, 6, m)
    [crease(t, *q) for q in ((68, 44, 92, 62, 1.5, 2.6), (188, 44, 164, 62, 1.5, 2.6), (76, 96, 104, 88, 1.3, 2.5), (180, 94, 152, 102, 1.3, 2.5), (262, 50, 290, 66, 1.5, 2.6), (378, 50, 350, 66, 1.5, 2.6))]
    d = np.abs(t.dist([(128 + q * 64, float(neck(q)) * 64) for q in x])[0]) * (np.abs(t.x - 128) < 32) + 99 * (np.abs(t.x - 128) >= 32); t.D *= 1 - .30 * np.exp(-((d - 3.8) / .5) ** 2) * m; m = l.rect(-9, -9, 270, 61); l.layer(m, '#e2e2e2', 0); l.ripple(.5, 9, 6, m)
def pants46(t, l):
    """shorts take the dye; the leggings below them stay dark"""
    k = t.rect(-9, 84, 400, 140); t.layer(k, '#dcdcdc', 0); k = l.rect(-9, 50, 270, 92); l.layer(k, '#48484c', 0); k = l.rect(-9, -9, 270, 54); l.layer(k, '#dcdcdc', 0); l.ripple(.4, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf46', shirt46, pants46)
    if 'low' not in sys.argv: run('leaf46hd', {S: (2048, 2048)}, [paint_v46], BV, [])
    SETS.clear()
    if 'top' not in sys.argv: run('leaf46low', {B: (2048, 2048)}, [paint_s46], BS, [])
