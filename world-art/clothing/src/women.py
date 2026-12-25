"""For women of every village: Fitted Flak (chunin and up, village dye), Side-Tie Tunic, Drape Shawl, Bow Band (headband), Ribbon, Kanzashi, Earrings, Draw Pouch, Thigh Pack. python women.py [paint] [glb] [look numbers]"""
from hq6 import *
RED, GLD, BON = '#6e231c', '#b08a48', '#d9d0bb'
def pad(c, x0, x1, ys, amp):
    for a, b in zip(ys[:-1], ys[1:]): f, g = np.clip((c.y - a) / (b - a), 0, 1), np.clip((c.x - x0) / (x1 - x0), 0, 1); m = (c.y >= a) * (c.y < b) * (c.x >= x0) * (c.x < x1); c.H += m * amp * (np.sin(np.pi * f) * np.sin(np.pi * g) ** .5) ** .5; c.D *= 1 - .5 * m * np.clip(np.exp(-(np.minimum(f, 1 - f) * (b - a) / 1.5) ** 2) + .6 * np.exp(-(np.minimum(g, 1 - g) * (x1 - x0) / 1.6) ** 2), 0, 1)
def paint_W():
    V, c = paint('fflak', 'fem', 0, 0, 384, 110, K6, 701, True, 2.3); full = np.ones_like(c.H); ys = [8, 27, 45, 63]; c.ripple(.4, 2.2, 2, full, .5)
    for x0, x1 in ((66, 96), (98, 126), (130, 158), (160, 190)): pad(c, x0, x1, ys, 3.4)
    for x0, x1 in ((258, 278), (362, 382)): pad(c, x0, x1, ys + [80], 3.2)
    for x0 in (0, 192): m = c.rect(x0 + 4, 30, x0 + 60, 92); c.layer(m, LEAD, .6, tint=0, shadow=.7); [c.layer(q, LEA, 1.0, tint=0, shadow=.6) for q in (c.poly([(x0 + 10, y), (x0 + 14, y - 2), (x0 + 54, y + 10), (x0 + 50, y + 12)], .2) for y in (36, 50, 64, 78))]; [c.layer(q, LEA, 1.0, tint=0, shadow=.6) for q in (c.poly([(x0 + 54, y), (x0 + 50, y - 2), (x0 + 10, y + 10), (x0 + 14, y + 12)], .2) for y in (36, 50, 64, 78))]; [rivet2d(c, x, y, 1.6, BRS) for x in (x0 + 9, x0 + 55) for y in (36, 50, 64, 78)]
    [c.seam([(x, 8), (x + d, 64), (x, 110)], .9, .6, True, 1.5, True) for x, d in ((97, -3), (159, 3), (280, 3), (360, -3))]
    w = c.rect(66, 63, 190, 92, .5); c.layer(w, '#b4b4b4', 1.4, shadow=.8); [c.seam([(66, y), (190, y)], .5, .45, True, 0) for y in (70.5, 77.5, 84.5)]; pulls(c, 128, 78, 8, -20, 20, 50, 4, 1.0, 3, w); pulls(c, 128, 78, 8, 160, 200, 50, 5, 1.0, 3, w)
    z = c.rect(124.6, 4, 131.4, 104); c.layer(z, TRIM, 1.8, shadow=.8); c.hem(z, 1.1, .6); [c.layer(q, LEAD, 1.7, tint=0, shadow=.8) for q in (c.rect(114, y - 3, 142, y + 3, 1.2) for y in (71, 84))]; [buckle2d(c, 128, y, 8, 8) for y in (71, 84)]; [rivet2d(c, 128, y, 2, BRS) for y in (17, 36, 54)]
    [pad(c, x0, x1, ys + [80], 3.2) for x0, x1 in ((282, 319), (321, 358))]; c.seam([(320, 6), (320, 80)], .6, .5, True, 0); folds.add(c, 'toB', 0, .25, None, 0, 110); [trimline(c, -9, a, 393, b_) for a, b_ in ((-3, 5), (92, 99))]
    for i in range(16): x0 = i * 24; f = np.clip((c.x - x0) / 24, 0, 1); m = (c.x >= x0) * (c.x < x0 + 24) * (c.y > 99); c.H += 2.6 * m * np.sin(np.pi * f) ** .5; c.D *= 1 - .5 * m * np.exp(-(np.minimum(f, 1 - f) * 24 / 1.5) ** 2)
    m = c.rect(-9, 106, 393, 120); c.layer(m, TRIM, 1.2, shadow=.5); c.hem(m, 1, .6); V.done(weave=.035, dirt=.2, wear=1., sun=.2, shade=lerp(1.12, .84, c.y / c.h))
    T, c = paint('tie', 'fem', 0, 1252, 384, 94, K6 * .98, 702, True, 2.5); folds.add(c, 'toB', 0, .7, None, 0, 94); c.ripple(.35, 8, 3); [c.seam([(x, 0), (x, 94)], .7, .5, True, 1.3, True) for x in (32, 224)]; ov = c.poly([(58, -4), (150, -4), (168, 16), (184, 40), (186, 98), (58, 98)], .3); c.layer(ov, GREY, 2., keep=1, shadow=.85, sr=3); trim(c, [(128, -6), (150, 2), (168, 16), (184, 40), (186, 98)], 6, INK, 3, 2., lines=1); pulls(c, 180, 62, 9, 130, 235, 74, 5, 2.1, 5, ov); pulls(c, 78, 4, 4, 50, 110, 34, 6, 1.4, 4, ov); pulls(c, 320, 80, 5, -168, -118, 46, 8, 1.6, 5); pulls(c, 320, 80, 5, -62, -12, 46, 9, 1.6, 5); patchsq(c, 320, 42, 56, 50); hemband(c, 86, 9, INK, 0, 1); finish(T, .18, .3)
    S, c = paint('shw', 'fem', 0, 600, 256, 56, 4, 703, True, 2.); drapes(c, 4, 3, 9, 2.2, 5, 1.8, .3, 256); hemfolds(c, 46, 34, 14, 5, 1.6, 4)
    for y, q in ((34, INK), (39.5, INK)): m = c.rect(-9, y, 265, y + 2.4); c.layer(m, q, .9, tint=0, shadow=.4)
    for i in range(32): m = c.poly([(i * 8, 38.7), (i * 8 + 4, 36.6), (i * 8 + 8, 38.7), (i * 8 + 4, 39.6)], .15); c.layer(m, LIN, .6, tint=0, shadow=.2)
    fr = np.abs((c.x / 2.3) % 1 - .5); m = sstep(46, 46.5, c.y); c.H += m * (1.8 * np.cos(np.pi * fr * 1.6) - .6); c.D *= 1 - .6 * m * sstep(.3, .46, fr); trimline(c, -9, 44, 265, 47.5, D2); finish(S, .15, .8, 1.12, .88, .06)
    H, c = paint('band', 'fem', 0, 840, 250, 14, K6, 704, True, 1.4); c.H += 1.3 * np.sin(np.pi * np.clip(c.y / 14, 0, 1)) ** .6; c.ripple(.9, 1.2, 12); [c.seam([(-2, y), (252, y)], .45, .4, True, 0) for y in (1.8, 12.2)]; H.done(weave=.05, dirt=.1)
    H, c = paint('plate2', 'fem', 1360, 840, 42, 17, 8, 705, smooth=1.2); c.layer(np.ones_like(c.H), '#a6a8a8', 0, tint=0, metal=1); m = c.rect(1.6, 1.6, 40.4, 15.4, 2.4); c.layer(m, '#b4b6b5', .7, tint=0, metal=1); c.hem(1 - m, 1, .6); H.done(dirt=.12, wear=.8)
    B, c = paint('lpk', 'fem', 1720, 600, 28, 30, 8, 706, smooth=1.8); leather(c, LEA); c.H += .8 * np.sin(np.pi * np.clip(c.x / 28, 0, 1)); c.seam([(2, 0), (2, 28), (26, 28), (26, 0)], .6, .45, True, 0); [c.fold((x, 28), (x + 1, 20), w=1.6, amp=.9) for x in (6, 14, 22)]; B.done(grain=.12, dirt=.3)
    F, c = paint('lpf', 'fem', 1720, 850, 29, 15, 8, 707, smooth=1.6); leather(c, LEAD); e = np.minimum(np.minimum(c.x, 29 - c.x), 15 - c.y); rim = sstep(2.4, 1.8, e); c.layer(rim, LEA, .9, tint=0); c.hem(rim, .9, .5); c.layer(c.rect(12, 7, 17, 17, .6), LEA, .9, tint=0, shadow=.6); buckle2d(c, 14.5, 11, 7, 5.6); F.done(grain=.12, dirt=.12)
    S, c = paint('lst', 'fem', 0, 944, 256, 8, 5, 708, True, 1.); leather(c, LEA); c.H += .8 * np.sin(np.pi * np.clip(c.y / 8, 0, 1)) ** .5; [c.seam([(-2, y), (258, y)], .4, .4, True, 0) for y in (1.6, 6.4)]; buckle2d(c, 98, 4, 9, 7.6); S.done(grain=.12, wear=.8)
    for n, x, col, mt in (('lacq', 0, RED, 0), ('gold', 180, GLD, 1), ('bone', 360, BON, 0), ('dyed', 540, GREY, 0)): Q, c = paint(n, 'fem', x, 1010, 20, 20, 8, 709, smooth=1); c.layer(np.ones_like(c.H), col, 0, tint=1 if n == 'dyed' else 0, metal=mt); c.H += .1 * c.noise(2, 2); Q.done(dirt=.12, wear=.4, rough=dict(lacq=.32, gold=.36, bone=.5, dyed=.6)[n])
    B, c = paint('fpk', 'fem', 720, 1010, 30, 22, 7, 713, smooth=1.8, col='#9a9a9a'); c.ripple(.6, 3, 3); c.H += .7 * np.sin(np.pi * np.clip(c.x / 30, 0, 1)); c.seam([(2.2, 0), (2.2, 20), (28, 20), (28, 0)], .6, .45, True, 0); B.done(weave=.035, dirt=.3)
    F, c = paint('fpf', 'fem', 950, 1010, 31, 12, 7, 714, smooth=1.6, col='#e0e0e0'); e = np.minimum(np.minimum(c.x, 31 - c.x), 12 - c.y); rim = sstep(2.4, 1.8, e); c.layer(rim, TRIM, .9); c.hem(rim, .9, .5); c.layer(c.rect(13, 5, 18, 14, .6), LEAD, .9, tint=0, shadow=.6); buckle2d(c, 15.5, 8.2, 7, 5.6); F.done(weave=.035, dirt=.1)
    S, c = paint('fst', 'fem', 1200, 1010, 74, 38, 6, 715, smooth=1.8)
    for a, b in ((0, 12.6), (12.6, 25.3), (25.3, 38)): f = np.clip((c.y - a) / (b - a), 0, 1); c.H += 2.4 * np.sin(np.pi * f) ** .6 * (c.y >= a) * (c.y < b)
    [(c.seam([(-2, y), (76, y)], .7, .5, True, 1.5, True), pucker(c, y, .5)) for y in (12.6, 25.3)]; [(c.layer(m, TRIM, 1.2), c.hem(m, 1.1, .6)) for m in (c.rect(-3, -3, 80, 3.6), c.rect(-3, 34.4, 80, 42))]; S.done(weave=.035, dirt=.05)
    small('fem', 720, INK, LIN)
FIT = [(1.02, .085, .085), (.70, .145, .100), (.40, .165, .100), (.05, .115, .085), (-.30, .060, .062), (-.55, .075, .085), (-.72, .125, .135)]
def fitvest():
    M = Mesh('FitVest', 'Torso'); bs = body3(M, 'fflak', FIT, [0, 5, 8.5, 13, 18, 23, 27, 32, 37, 41, 45, 50, 56, 63, 70, 78, 86, 92, 99, 103, 109.4]); s = P['fst']
    for q in (1, -1):
        X = np.array([.385, .40, .47, .60, .72, .87, 1.02, 1.09, 1.10]) * q; Z = np.array([-.615, -.56, -.44, -.2, .05, .28, .44, .555, .60]); E = np.interp(np.abs(X), [.385, .40, .47, .95, 1.08, 1.10], [0, .055, .092, .098, .070, .010]); B = np.interp(Z, [-.615, -.56, -.44, .44, .555, .60], [.985, 1.008, 1.018, 1.018, 1.008, .985]); u, v = (np.abs(X) - .385) / .715 * 38, (Z + .615) / 1.215 * 74; G = np.zeros((9, 9, 3)); G[..., 0] = X[:, None]; G[..., 2] = Z[None]; G[..., 1] = B[None] + E[:, None] + .8 * s.rel(v[None] * np.ones((9, 1)), u[:, None] * np.ones((1, 9))) * (E[:, None] > .01); G[:, 0, 1] = G[:, -1, 1] = .965; a, b = s.uv(v, u); M.grid(G, a, b, flip=q > 0)
    collar_(M, 1.30, 1.09, .56, .70, 152)
    for q in (1, -1): c_ = A3(q * .60, -.56, -.60); r = rot_z(q * 5) @ rot_y(-5 * q); pillow(M, P['fpk'], c_, (.50, .36, .17), r, (5, 4)); pillow(M, P['fpf'], c_ + r @ A3(0, .10, -.10), (.53, .20, .11), r, (5, 3), edge=.6)
    return M.finish(54)
def tietunic():
    M = Mesh('TieTunic', 'Torso'); bs = body3(M, 'tie', WAIST, [0, 5, 12, 20, 28, 36, 45, 54, 63, 72, 80, 86, 87.5, 93.4]); tops(M); collar_(M, 1.30, 1.12, .655, .73, 166)
    for x, y in ((-.80, .08), (-.84, -.25)): z = abs(on(bs, x, y, .03)[2]); pillow(M, P['knot'], A3(x, y, -z), (.12, .12, .09), np.eye(3), (4, 4), .8); [pillow(M, P['knot'], A3(x + s * .11, y + .02, -z + .02), (.17, .12, .07), rot_z(18 * s), (4, 4), .8) for s in (1, -1)]; hang(M, x - .03, y - .03, .26, .08, z - .03, -1, -.03); hang(M, x + .04, y - .03, .21, .08, z - .02, -1, .04)
    return M.finish(56)
def shawl2():
    M = Mesh('DrapeShawl', 'Torso'); g = P['shw']; p = type('q', (), dict(w=384, h=56, S=g.S, rel=lambda s, x, y: g.rel(np.asarray(x) / 1.5, y), uv=lambda s, x, y: g.uv(np.asarray(x) / 1.5, y)))(); T = DT; X = XT(T); med = MED(g); f_ = (T > 1) & (T < 3); b_ = T > 4; bt = np.where(f_, .52 - .95 * (1 - np.abs(X)).clip(0) ** .9 * 0 - .55 * np.abs(X) ** 1.5 + .10, np.where(b_, .30 - .95 * (1 - np.abs(X)).clip(0), .12)); G = []; py = [.4, 4, 10, 16, 22, 28, 33, 38, 43, 46.5, 55.6]; pv = [py[0]] + py + [py[-1]]
    for i, v in enumerate(pv): f = v / 56; o = np.maximum(np.where(side6(T), .075, .115 + .070 * bul(T)) + .06 * f + .9 * (p.rel(T * U, np.full(len(T), v)) - med), .02); o = np.full_like(o, .004) if i in (0, len(pv) - 1) else o; x, z = outline(T, 1, .5, o); G.append(np.stack([x, .995 + (bt - .995) * f, z], 1))
    M.grid(G, p.uv(T * U, 0)[0], p.uv(0, np.array(pv))[1]); caps(M, (1, -1), .36, .055, .08); pillow(M, P['gold'], A3(0, .60, -.735), (.20, .20, .08), rot_z(45), (4, 4), .1); pillow(M, P['lacq'], A3(0, .60, -.79), (.11, .11, .06), rot_z(45), (4, 4), .1); lapel(M, surf(PLAIN), 'obi', 1, .44, .60, .05, .24, .10, .06, .08); lapel(M, surf(PLAIN), 'obi', -1, .44, .60, -.05, .24, .10, .06, .08); return M.finish(56)
def headring(M, r, y0=0, tilt=0):
    p = P['band']; n = 27; a = np.linspace(0, 2 * np.pi, n); x = a / 2 / np.pi * 250; C = lambda rr, y: np.stack([np.sin(a) * rr, y0 + 0 * a + y, np.cos(a) * (rr + .15 * np.clip(np.cos(a), 0, 1) ** 1.2)], 1); G = [C(r - .03, .108)]; vv = [0, 1.8, 5, 9, 12.2, 14]
    for y, v in zip([.112, .092, .035, -.035, -.092, -.112], vv): G.append(C(r + .010 + (0 if v in (0, 14) else p.rel(x, np.full(n, v)) * .9), y))
    G.append(C(r - .03, -.108)); M.grid(G, p.uv(x, 0)[0], p.uv(0, np.array([0] + vv + [14]))[1])
def bowband(r=.628):
    M = Mesh('BandBow', 'Head'); headring(M, r); h = P['plate2']; q = np.radians(np.array([-28, -27.2, -22, -11, 0, 11, 22, 27.2, 28])); d = np.array([.010, .052, .064, .066, .066, .066, .064, .052, .010]); W = [np.stack([np.sin(q) * (r + d + k), 0 * q + y, -np.cos(q) * (r + d + k)], 1) for y, k in zip([.132, .126, .108, 0, -.108, -.126, -.132], [-.05, -.012, 0, .003, 0, -.012, -.05])]; X, _ = h.uv(np.linspace(0, 42, 9), 0); M.grid(W, X[::-1], h.uv(0, np.array([0, .7, 2, 8.5, 15, 16.3, 17]))[1], flip=True); bow(M, 0, .02, r + .17, .42, .34, 1, 1.05, shut=True); return M.finish(60)
def ribbon2(): M = Mesh('HairRibbon', 'Head'); bow(M, 0, .42, .80, .62, .46, 1, .95, a=18, shut=True); bow(M, 0, .40, .77, .40, .30, 1, .0, 0, a=-10); return M.finish(60)
def kanzashi():
    M = Mesh('Kanzashi', 'Head'); c = A3(-.62, .30, -.52); n = c * [1, 0, 1]; n = n / np.linalg.norm(n); yaw = np.degrees(np.arctan2(-n[0], -n[2])); R_ = rot_y(yaw)
    for i in range(7): a = i / 7 * 2 * np.pi; pillow(M, P['dyed'], c + n * .02 + R_ @ A3(np.cos(a) * .115, np.sin(a) * .115, 0), (.15, .115, .06), R_ @ rot_z(np.degrees(a)), (4, 4), .1, edge=.5)
    for i in range(5): a = i / 5 * 2 * np.pi + .4; pillow(M, P['bone'], c + n * .06 + R_ @ A3(np.cos(a) * .055, np.sin(a) * .055, 0), (.10, .08, .05), R_ @ rot_z(np.degrees(a)), (4, 4), .1, edge=.5)
    dome(M, P['gold'], c + n * .10, .035, .035, n)
    for x, L in ((-.085, 3), (0, 4), (.085, 3)):
        a = c + R_ @ A3(x, -.13, -.01); rod(M, P['gold'], a, a - A3(0, .085 * L + .02, 0), .008, 4)
        for k in range(L): q = a - A3(0, .06 + k * .085, 0); pillow(M, P['lacq' if k % 2 else 'gold'], q + n * .0, (.055, .06, .035), R_, (3, 3), .1, edge=.6); pillow(M, P['lacq' if k % 2 else 'gold'], q, (.055, .06, .03), R_ @ rot_y(180), (3, 3), .1, edge=.6)
    rod(M, P['lacq'], c + A3(.10, .10, .10), c + A3(-.12, .16, .55), .022, 5); return M.finish(50)
def earrings():
    M = Mesh('Earrings', 'Head')
    for s in (1, -1):
        c = A3(s * .655, -.10, .0); R_ = rot_y(-90 * s); [(pillow(M, P[k], c + A3(0, y, 0), z, R_ @ rot_z(w), (4, 4), .1, edge=.5), pillow(M, P[k], c + A3(-s * .0, y, 0), z, R_ @ rot_y(180) @ rot_z(w), (4, 4), .1, edge=.5)) for k, y, z, w in (('gold', 0, (.075, .075, .035), 45), ('lacq', -.12, (.085, .15, .040), 0), ('gold', -.235, (.05, .05, .03), 45))]; rod(M, P['gold'], c, c - A3(0, .24, 0), .009, 4); hang(M, 0, 0, .001, .001, 0) if False else None
    return M.finish(50)
def drawpouch():
    M = Mesh('DrawPouch', 'Torso'); c = A3(.62, -1.16, -.80); g = P['knot']; n = 15; a = np.linspace(0, 2 * np.pi, n); G = []; pr = [(.135, .02), (.10, .09), (.0, .055), (-.02, .07), (-.07, .13), (-.17, .185), (-.29, .21), (-.36, .16), (-.375, .01)]
    for i, (y, r) in enumerate(pr): k = 1 + .16 * np.cos(a * 5) * (r > .05) * (y > -.1); G.append(np.stack([c[0] + np.sin(a) * r * k * 1.1, c[1] + y + 0 * a, c[2] + np.cos(a) * r * k * .85], 1))
    X = np.abs((a / np.pi) % 2 - 1) * 28 + 2; M.grid(G, g.uv(X, 0)[0], g.uv(0, np.linspace(1, 31, len(pr)))[1]); rod(M, P['cord'], c + A3(-.09, -.012, -.03), c + A3(.09, -.012, -.03), .03, 5); [pillow(M, g, c + A3(s * .08, -.02, -.10), (.13, .08, .05), rot_z(-16 * s), (4, 4), .5) for s in (1, -1)]; pillow(M, P['lacq'], c + A3(0, -.02, -.12), (.06, .06, .05), np.eye(3), (4, 4), .1); rod(M, P['cord'], c + A3(0, .10, 0), c + A3(-.01, .36, .02), .018, 5); return M.finish(60)
def thighpack():
    M = Mesh('ThighPack', 'Left Leg'); p = P['lst']; T = LT[[0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 16, 17, 19, 20, 22, 23]]
    for y0 in (.52, .30): skin(M, p, .5, .5, T, [y0 - y / U for y in (.3, 1.6, 6.4, 7.7)], y0, lambda t, y: rnd(t, .115, .30), .8, .05, (1, 1), arc=.10)
    for z, h in ((-.17, .46), (.16, .38)): c = A3(-.575, .36, z); r = rot_y(90); pillow(M, P['lpk'], c, (.30, h, .15), r, (4, 4)); pillow(M, P['lpf'], c + r @ A3(0, h * .30, -.085), (.32, h * .46, .10), r, (4, 3), edge=.6)
    rod(M, p, (-.50, .98, .0), (-.56, .52, .0), .03, 5); return M.finish(55)
BW = dict(FitVest=(fitvest, 'fem'), TieTunic=(tietunic, 'fem'), DrapeShawl=(shawl2, 'fem'), BandBow=(bowband, 'fem'), HairRibbon=(ribbon2, 'fem'), Kanzashi=(kanzashi, 'fem'), Earrings=(earrings, 'fem'), DrawPouch=(drawpouch, 'fem'), ThighPack=(thighpack, 'fem'))
LOOKS = [(('fighter_leaf', 'guard'), dict(FitVest='#7c8a63', Sleeve='#60645f', BandBow='#4d5a4a', Kanzashi='#8a4a58', Earrings='#ffffff', ThighPack='#ffffff', Boots='#d9cdb0', ArmWrap='#d9cdb0', SkirtShort='#60645f') if False else dict(FitVest='#7c8a63', Sleeve='#60645f', BandBow='#4d5a4a', Kanzashi='#8a4a58', Earrings='#ffffff', ThighPack='#ffffff', Boots='#d9cdb0', ArmWrap='#d9cdb0')),
         (('training', 'guard'), dict(TieTunic='#7a4a52', DrapeShawl='#8f8a7a', HairRibbon='#7c3a34', DrawPouch='#4a5a72', Earrings='#ffffff', Sash='#4a4038', ArmWrap='#d9cdb0', Boots='#d9cdb0')),
         (('training', 'guard'), dict(TieTunic='#4f6a68', DrawPouch='#7c3a34', Sash='#4a4038', ArmWrap='#d9cdb0', ShinTape='#50545c', BandBow='#3d4a56'))]
if __name__ == '__main__': run('women', dict(fem=(2048, 2048)), [paint_W], BW, LOOKS)

