"""Leaf 47 in HD (47-hd.png): townsperson, everything for everyone. Sheets: v47 (work jacket with linen band, belly wrap), s47 (work trousers; the lower part is free for the accessories).
Parts: WorkJacket, BellyWrap; WorkHip, WorkLegR/L. Reused: DressSleeveR/L of 44 (sleeves of the jacket), NightBootR/L of 45, drawn sleeveless shirt of 3. Drawn: leaf47_pants.
Hip and legs of the trousers read ONE painting (as the dress of 44), so there is no edge at the hip. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
S, B = 'v47', 's47'; TOP = 1.02; V = lambda y: (TOP - y) * 64
HEM = -.36; YW, HW = .10, .53; YT, YL = -.38, -.14          # hem of the jacket; top and height of the wrap; top of the trousers (torso) and their end (leg)
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
W_ = lambda y: float(np.interp(np.mean(y), [HEM, .5, 1.0], [.42, .42, .40]))          # half the opening, under the band
# ---------------------------------------------------------------- jacket, wrap
def paint_v47():
    J, c = split('jac', S, [(18, 8), (850, 8), (18, 580)], 384, V(HEM), 5.9, 4701); c.ripple(.34, 9, 6); yh = V(HEM) - 7
    for q in ((68, 40, 84, 54, 1.4), (188, 40, 172, 54, 1.4), (67, 70, 82, 80, 1.2), (190, 72, 176, 82, 1.3), (260, 44, 288, 58, 1.4), (380, 44, 352, 58, 1.4), (264, 70, 294, 78, 1.1), (376, 70, 346, 78, 1.2)): crease(c, *q, 2.7, .11)
    for x, y0, d, a in ((14, 46, -2, 1.3), (46, 50, 3, 1.2), (72, 52, -2, 1.4), (184, 50, 2, 1.4), (212, 48, -3, 1.2), (242, 50, 2, 1.2), (278, 46, -3, 1.4), (306, 56, 2, 1.1), (334, 58, -2, 1.1), (362, 46, 3, 1.4)): c.fold((x, y0), (x + d, yh - 1), bend=.03, w=2.8, amp=a, taper=(.12, .08))
    seamline(c, [(320, 0), (320, 100)], (1.8,), .5, .8, .45)
    for x in (32, 224): seamline(c, [(x, 0), (x, 100)], (1.6,), .5, .7, .4)
    m = c.rect(-9, yh, 393, 120); c.layer(m, CLO, 1.0, keep=.6, shadow=.58, sr=1.8); c.hem(m, 1.1, .7); ink(c, [(-2, yh), (386, yh)], .5, .45); stitches(c, [(-2, yh), (386, yh)], (1.6,))
    e = np.abs(c.x - 128); c.D *= 1 - .22 * np.exp(-((e - 40) / 3.0) ** 2) * (e < 60); fine(J, 1.04, .94)          # shade beside the band
    L, c = pnt('band', S, 18, 1420, 320, 15, 6.2, 4702, smooth=1.4, col='#c3c0b8', tint=0); c.ripple(.28, 3, 9); c.H += .7 * np.sin(np.pi * S01(c.y / 15)) ** .5; [stitches(c, [(0, y), (320, y)], (0,)) for y in (2.2, 12.8)]; [seamline(c, [(x, 0), (x, 15)], (1.5,), .5, .6, .4) for x in (118, 202)]; fine(L, 1.05, 1.0, celshade=.2)
    U_, c = pnt('wrp', S, 18, 1190, 384, HW * 64, 5.1, 4703, True, 1.7); c.ripple(.35, 3, 11); r = np.random.default_rng(47); h = HW * 64; w = 2 * np.pi / 384
    for i, (y0, a, ph) in enumerate(((h - 9, .7, .6), (h - 17, 1.0, 2.2), (h - 25, .8, 4.0), (-9, .8, 4.0))):          # four calm turns, each over the one below
        yy = y0 + a * np.sin(c.x * w + ph); lo = yy + 10.2 if i < 3 else (h - 24) + .8 * np.sin(c.x * w + 5.0); m = sstep(-.25, .25, c.y - yy) * sstep(.4, 0, c.y - lo); c.layer(m, CLO, 1.0, keep=.35, shadow=.55, sr=1.6); c.hem(m, 1.0, .7); c.D *= 1 - .32 * np.exp(-((c.y - lo) / .40) ** 2)
    for x0, y0, x1, y1 in ((58, h - 3, 206, 5),): m = c.poly([(x0, y0 - 5), (x1, y1 - 5), (x1 + 3, y1 + 5), (x0 - 3, y0 + 5)], .3); c.layer(m, CLO, 1.0, keep=.3, shadow=.6, sr=1.6); c.hem(m, 1., .7); ink(c, [(x0, y0 - 5), (x1, y1 - 5)], .45, .42); ink(c, [(x0 - 3, y0 + 5), (x1 + 3, y1 + 5)], .45, .42)
    for x in r.uniform(0, 384, 12): y = r.uniform(4, h - 4); c.fold((x, y), (x + r.uniform(20, 38), y + r.uniform(-1.6, 1.6)), w=1.5, amp=.6, taper=(.2, .1))
    fine(U_, 1.05, .95, celshade=.22)
    T, c = pnt('should', S, 850, 600, 42, 60, 3.0, 4704, smooth=2); c.ripple(.3, 7, 6); fine(T, 1.05, 1.05); lining(S, 1010, 600, 4705, '#7c7c80')
JP = [(1.02, .058, .060), (.72, .125, .100), (.42, .145, .106), (.05, .142, .112), (-.25, .150, .130), (HEM, .158, .142)]; JE = [(1.02, .050), (.55, .056), (.15, .090), (HEM, .108)]
def jsurf(t, y):
    """front and back full, corners closer; under the arm thin, so it stays inside the arm"""
    t = np.asarray(t, float); q = t % 6; y = np.mean(y); g = lambda k: float(np.interp(-y, [-a[0] for a in JP], [a[k] for a in JP])); fr, bk, e = g(1), g(2), pk(JE, y); b = np.sin(np.pi * np.clip(q - 1, 0, 2) / 2).clip(0) ** .5; d = np.sin(np.pi * np.clip(q - 4, 0, 2) / 2).clip(0) ** .5
    return np.where(side6(t), .016 if y > .42 else pk([(.42, .050), (.10, .092), (HEM, .108)], y), np.where(q < 3.5, lerp(e, fr, b), lerp(e, bk, d)))
def workjacket():
    M = Mesh('WorkJacket', 'Torso'); p = P['jac']; ys = [1.02, .90, .76, .58, .43, .41, .22, .02, -.16, -.25, -.348, HEM]; A = [4 - x for x in RT[:1:-1]] + [3.5, 3.97, 4.0]; A[0] = 2.0001
    def warp(T, y): w = W_(y); r = (T > 1.03) & (T <= 2); l = (T > 2) & (T < 2.97); return np.where(r, 1.03 + (T - 1.03) * (2 - w - 1.03) / .97, np.where(l, 2.97 - (2.97 - T) * (2.97 - 2 - w) / .97, T))
    for T, w, e in ((RT, warp, (0, 1)), (A, warp, (1, 0)), ([4.0] + BT, None, (0, 0))): sheet(M, p, 1, .5, T, ys, jsurf, TOP, w, lambda y: .80 * float(S01((1.0 - y) / .2)), .045, 4, tuck=(1, 0), ends=e, lp=P['lin'], mod=neckmod(1.0, .985))
    tops(M, x0=.47, x1=1.015, lift=-.004, z=.568)
    X = lambda y: float(np.interp(y, [HEM, .5, .95], [.475, .475, .455])); yy = np.linspace(HEM - .004, .88, 9)          # one band: up the right front, round the neck, down the left front
    nk = [(.470, 1.100, -.56), (.485, 1.100, -.36), (.500, 1.090, -.14), (.500, 1.085, .18), (.420, 1.075, .46), (.220, 1.065, .600), (0, 1.060, .640)]; nn = [(.1, .8, -.6), (.2, 1, -.1), (.4, .9, 0), (.7, .7, 0), (.6, .55, .6), (.2, .3, .95), (0, .25, 1)]
    q = [on(jsurf, X(y), y, .006) for y in yy] + [(.462, 1.03, -.665)] + nk; n = [(0, .06, -1)] * 9 + [(.05, .4, -.9)] + nn; f = lambda L: [(-a, b, c) for a, b, c in L[-2::-1]]
    strip3(M, 'band', q + f(q), n + f(n), [.235, .235, .22, .235, .235], .036); return M.finish(56)
WP = [(YW, .052), (YW - .014, .072), (-.10, .078), (-.30, .076), (YW - HW + .014, .070), (YW - HW, .050)]
def bellywrap():
    M = Mesh('BellyWrap', 'Torso'); T = [.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.65, 5.35, 5.97, 6.02]; o = lambda t: np.where(side6(np.asarray(t, float) % 6), .70, .78 + .22 * np.abs(np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2)) ** .5)
    sheet(M, P['wrp'], 1, .5, T, [YW, YW - .014, -.03, -.165, -.30, YW - HW + .014, YW - HW], lambda t, y: pk(WP, y) * o(t), YW, gain=.7, tuck=(1, 1)); return M.finish(56)
BV = dict(WorkJacket=(workjacket, S), BellyWrap=(bellywrap, S))
# ---------------------------------------------------------------- trousers
VT = lambda y: (YT + 2 - y) * 64          # height on the leg -> painting; torso: VT(y + 2)
def paint_s47():
    h = VT(YL); A, c = split('wtr', B, [(18, 8), (960, 8)], 256, h, 6.9, 4721, 2.5); c.ripple(.32, 10, 7); vk, ve = VT(1.0), VT(.06)
    for q in ((124, vk + 4, 102, vk + 13, 1.2), (196, vk + 5, 220, vk + 14, 1.2), (22, vk + 40, 44, vk + 47, 1.2), (246, vk + 44, 222, vk + 50, 1.3), (200, vk + 40, 226, vk + 46, 1.3), (216, vk - 8, 234, vk - 14, .9)): crease(c, *q, 2.6, .11)
    for x, y0, y1, d, a in ((78, vk + 6, vk + 28, -2, 1.2), (12, vk + 8, vk + 44, 2, 1.2), (52, vk + 10, vk + 40, -2, 1.2), (238, vk + 10, vk + 36, 3, 1.3)): c.fold((x, y0), (x + d, y1), bend=.03, w=2.8, amp=a, taper=(.12, .08))
    seamline(c, [(32, 10), (32, h + 3)], (1.6, 3.1)); seamline(c, [(160, vk), (160, h + 3)], (1.6,)); c.seam([(128, -2), (128, vk + 4)], .7, .5, False); ink(c, [(127.6, -2), (127.6, vk + 2)], .5, .5); ink(c, [(.4, -2), (.4, vk + 2)], .5, .5); ink(c, [(255.6, -2), (255.6, vk + 2)], .5, .5)
    k0 = VT(.36); seamline(c, [(-2, k0), (258, k0)], (1.6, 3.1), .6, .8, .42); crease(c, 82, k0 + 14, 104, k0 + 8, 1.1, 2.4, -.16); crease(c, 116, k0 + 7, 98, k0 + 13, .9, 2.4, .12)          # one seam at the knee, all round (sewn-on knee patches looked like pockets)
    m = c.rect(-9, -3, 270, 10); c.layer(m, CLO, 1.2, keep=.6, shadow=.62); c.hem(m, 1.1, .6); ink(c, [(-2, 10), (258, 10)], .5, .48); stitches(c, [(-2, 8.2), (258, 8.2)], (0,))          # plain waistband, a belt covers it
    gather(c, h - 3, 9, 16, 47, 1.2); fine(A, 1.03, .97, celshade=.24); lining(B, 1880, 8, 4722, '#d2d2d2')          # as light as the cloth: tops of the legs and floor of the hips show in every step
HO = [(YT, .036), (-.60, .040), (-.80, .046), (-1.0, .052)]
LO = [(1.0, .052), (.80, .060), (.50, .068), (.30, .072), (.10, .082), (.0, .101), (-.045, .100), (-.09, .072), (YL, .042)]
def workhip():
    M = Mesh('WorkHip', 'Torso'); p = P['wtr']; ys = [YT, YT - .012, -.54, -.76, -1.0]; e = []
    for T, uf in (([.02, .5, .97, 1.03, 1.35, 1.68, 2.0], lambda t: t * 64), ([2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.0], lambda t: (4 - t) * 64), ([4.0, 4.03, 4.5, 5.0], lambda t: 256 - (t - 4) * 64), ([5.0, 5.5, 5.97, 6.02], lambda t: (t - 2) * 64)):
        G = sheet(M, p, 1, .5, T, ys, lambda t, y: pk(HO, y) + 0 * np.asarray(t, float), YT, gain=.40, tuck=(1, 0), uf=lambda t, f=uf: f(np.asarray(t, float))); e.append(G[-1] if not e else G[-1][1:])
    e = np.concatenate(e); flat(M, [e, e * [.97, 1, .97] - [0, .020, 0], e * [.5, 1, .5] - [0, .024, 0], e * [.02, 1, .02] - [0, .026, 0]], P['lin'], (0, -1, 0)); return M.finish(56)          # floor clear of the body's own underside (y -1)
def workleg(M):
    def off(t, y): y = np.mean(y); o = pk(LO, y); k = float(S01((1.0 - y) / .35)); r = rnd(np.asarray(t, float) % 4, o, .5); q = np.where((np.asarray(t, float) % 4 > 2) & (np.asarray(t, float) % 4 < 3), o * .4, o); return lerp(q, r, k) - (.020 if y > 1.0 else 0)
    G = limb2(M, P['wtr'], [t for t in LT2 if t not in (.25, .75, 2.3, 3.25, 3.75)], [1.012, 1.0, .80, .56, .34, .16, .06, -.01, -.05, -.09, YL], off, YT + 2, gain=lambda y: .40 + .45 * float(S01((1.0 - y) / .5)), tuck=(0, 1)); flat(M, [G[0], G[0] * [.9, 1, .9] + [0, .020, 0], G[0] * [.02, 1, .02] + [0, .030, 0]], P['lin'], (0, 1, 0))
BS = dict(WorkHip=(workhip, B), **two(B, 'WorkLeg', 'Leg', workleg))
def pants47(t, l):
    """plain trousers under the shells, down to the shin; feet stay bare"""
    k = t.rect(-9, 86, 400, 140); t.layer(k, '#dcdcdc', 0); k = l.rect(-9, -9, 270, 76); l.layer(k, '#dcdcdc', 0); l.ripple(.4, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf47', None, pants47)
    if 'low' not in sys.argv: run('leaf47hd', {S: (2048, 2048)}, [paint_v47], BV, [])
    SETS.clear()
    if 'top' not in sys.argv: run('leaf47low', {B: (2048, 2048)}, [paint_s47], BS, [])
