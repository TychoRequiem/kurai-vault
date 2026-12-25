"""Kurai clothing at the detailed level, part 2: coat + tails, cloak, collar, scarf, sash, plate armour, arm wraps, short and long sleeve.
Two sets: x cloth 2048x2048, y armour, wraps, sleeves 2048x1536. python hq2.py [x y] [geo] [glb]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hq; from hq import *
SETS.clear(); SETS.update({k: (int(a * SC), int(b * SC)) for k, (a, b) in dict(x=(2048, 2048), y=(2048, 1536)).items()})
def base(c, col=GREY): c.layer(np.ones_like(c.H), col, 0)
def trimline(c, x0, y0, x1, y1, col=TRIM): m = c.rect(x0, y0, x1, y1); c.layer(m, col, 1.6, shadow=.6); c.hem(m, 1.5, .9); return m
def paint_x():
    for n, y, sd in (('coat', 0, 61), ('cloak', 700, 62)):
        B = P[n] = Piece('x', 0, y, 384, 129, K6, sd, True, 2.6); c = B.c; base(c); r = np.random.default_rng(sd); folds.add(c, 'toB', 0, 1.5, None, 0, 129); c.ripple(.7, 8, 3)
        for i in range(16): x = i * 24 + r.uniform(-7, 7); c.fold((x, 129), (x + r.uniform(-8, 8), r.uniform(72, 100)), bend=.08, w=4.2, amp=1.9, taper=(.45, .1))
        c.seam([(-2, 24), (386, 24)], .8, .5, True, 1.5, True); pucker(c, 24, .5)
        if n == 'coat': [trimline(c, x0, -3, x1, 133) for x0, x1 in ((105, 116), (140, 151))]; [c.seam([(x, 0), (x, 129)], .45, .4, True, 0) for x in (107, 149)]
        else:
            ov = c.poly([(64, -4), (134, -4), (112, 60), (104, 133), (64, 133)], .3); c.layer(ov, GREY, 2.4, keep=1, shadow=.85, sr=3); e = [(134, -2), (112, 60), (104, 131)]; d, _, _ = c.dist(e); b = sstep(5.4, 4.6, np.abs(d + 2.2)); c.layer(b, TRIM, 1.3); c.hem(b, 1.2, .6)
        trimline(c, -9, 121, 393, 133); c.seam([(-2, 123), (386, 123)], .4, .4, True, 0); B.done(weave=.05, dirt=.3, wear=.8, sun=.2, shade=lerp(1.12, .82, c.y / c.h))
    T = P['tail'] = Piece('x', 0, 1400, 176, 86, K6, 63, smooth=2.6); c = T.c; base(c); r = np.random.default_rng(3); c.ripple(.8, 3, 9)
    for i in range(9): x = 8 + i * 19 + r.uniform(-5, 5); c.fold((x, 86), (x + r.uniform(-7, 7), r.uniform(4, 34)), bend=.08, w=4.6, amp=2.2, taper=(.45, .1))
    trimline(c, -9, 78, 190, 90); trimline(c, -3, -3, 9, 90); c.seam([(0, 80), (176, 80)], .4, .4, True, 0); T.done(weave=.05, dirt=.4, wear=.8, sun=.2, shade=lerp(1.0, .80, c.y / c.h))
    L = P['collar'] = Piece('x', 960, 1400, 200, 27, K6, 64, smooth=1.8); c = L.c; base(c); c.ripple(.7, 3, 5); c.H += 1.6 * np.sin(np.pi * np.clip(c.y / 27, 0, 1)); trimline(c, -3, -3, 210, 5); c.seam([(0, 15), (200, 15)], .6, .5, True, 1.3, True); L.done(weave=.045, dirt=.08, sun=.2)
    I = P['collarin'] = Piece('x', 960, 1560, 200, 20, K6, 65, smooth=2); c = I.c; base(c, '#7a7a7a'); c.ripple(.9, 3, 5); I.done(weave=.04, dirt=0, shade=lerp(1., .6, c.y / c.h))
    S = P['scarf'] = Piece('x', 0, 1880, 256, 24, K6, 66, True, 1.6); c = S.c; base(c); ph = c.x / 256 * 2 * np.pi
    for i in range(5): e = 1 + i * 5 + 2.4 * np.sin(ph * (1 + i % 3) + i * 2.1); d = c.y - e; c.H += 2.0 * np.where(d > 0, np.exp(-(d / 3.0) ** 2), np.exp(-(d / .8) ** 2)); c.D *= 1 - .5 * np.exp(-((d + 1) / .9) ** 2)
    S.done(weave=.06, dirt=.05, sun=.2)
    H = P['hang'] = Piece('x', 1400, 1680, 22, 66, K6, 67, smooth=1.6); c = H.c; base(c); c.ripple(1.5, 14, 2.2); c.ripple(.5, 4, 1.4); trimline(c, -2, 60, 24, 70); H.done(weave=.06, dirt=.3, sun=.2)
    N = P['knot'] = Piece('x', 1560, 1680, 16, 16, 8, 68, smooth=1.4); c = N.c; base(c); c.ripple(1.6, 1.4, 4); c.H += 1.6 * np.sin(np.pi * np.clip(c.x / 16, 0, 1)); N.done(weave=.05, dirt=.1)
    J = P['should'] = Piece('x', 1720, 1680, 42, 60, K6, 69, smooth=2); c = J.c; base(c); c.ripple(.8, 5, 4); c.seam([(-2, 30), (44, 30)], .6, .5, True, 1.4, True); J.done(weave=.05, dirt=.05, sun=.15)
def paint_y():
    for n, x in (('plateF', 0), ('plateB', 740)):
        A = P[n] = Piece('y', x, 0, 122, 106, 6, 71 + (n == 'plateB'), smooth=1.0); c = A.c; c.layer(np.ones_like(c.H), '#2b292b', 0, tint=0); cx = 61
        for i, (y0, y1) in enumerate(((86, 104), (71, 89), (56, 74))):
            m = c.poly([(3 + i, y0), (cx, y0 + 4), (119 - i, y0), (119 - i, y1), (cx, y1 + 4), (3 + i, y1)], .15); c.layer(m, '#b4b6b8', 3.0, shadow=.9, sr=2.6, metal=.35); c.hem(m, 1.4, .8); c.D *= 1 - .35 * m * sstep(y0 + 9, y1 + 3, c.y)
            for xx in (14, 37, 85, 108): c.layer(c.rect(xx - 2.8, y0 + 4, xx + 2.8, y1 + 2, .8), LEA, 1.0, tint=0, shadow=.6); rivet2d(c, xx, (y0 + y1) / 2 + 1.5, 1.5)
        m = c.poly([(2, 2), (32, -3), (90, -3), (120, 2), (118, 42), (104, 54), (cx, 63), (18, 54), (4, 42)], .15); c.layer(m, '#d2d4d6', 3.6, shadow=.95, sr=3, metal=.35); c.hem(m, 2.4, 1.4); inn = c.poly([(9, 7), (113, 7), (111, 40), (100, 49), (cx, 57), (22, 49), (11, 40)], .3); c.H -= .8 * inn
        if n == 'plateB': q = c.rect(30, 11, 92, 47, 3); c.layer(q, '#dcdee0', 1.4, metal=.35); c.hem(q, 1.4, .7)
        else: c.H += 3.0 * np.exp(-np.abs(c.x - cx) / 8) * inn; [c.fold((cx + s * 8, 45), (cx + s * 46, 38), bend=.14 * s, w=3.2, amp=1.8, mask=inn) for s in (1, -1)]
        [rivet2d(c, xx, yy, 2.1) for xx in (9.5, 112.5) for yy in (10, 38)]; c.H += .04 * c.noise(.8, .8); A.done(rough=.52, dirt=.2, wear=1.0, sun=.2)
    S = P['astrap'] = Piece('y', 1480, 0, 74, 44, 6, 73, smooth=1.4); c = S.c; c.layer(np.ones_like(c.H), '#c4c6c8', 0, metal=.35); [(c.layer(m, '#d6d8da', 1.6, metal=.35), c.hem(m, 1.4, .8)) for m in (c.rect(-3, -3, 80, 5), c.rect(-3, 39, 80, 48))]; c.H += 1.2 * np.sin(np.pi * np.clip(c.y / 44, 0, 1)); [rivet2d(c, x, 22, 2) for x in (12, 62)]; S.done(rough=.52, dirt=.1, wear=1.)
    B = P['aside'] = Piece('y', 1480, 300, 64, 9, 6, 74, smooth=1); c = B.c; leather(c, LEA); [c.seam([(-2, y), (66, y)], .4, .4, True, 0) for y in (1.8, 7.2)]; buckle2d(c, 32, 4.5, 9, 7.6); B.done(grain=.1)
    W = P['wrap'] = Piece('y', 0, 660, 256, 50, K6, 75, True, 1.5); c = W.c; c.layer(np.ones_like(c.H), WRAP, 0); r = np.random.default_rng(5); ph = c.x / 256 * 2 * np.pi; Hh = np.zeros_like(c.H); sh = np.ones_like(c.H)
    for i in range(-1, 7): top = i * 7.6 + 2.4 * np.sin(ph + r.uniform(0, 6)) + .7 * np.sin(2 * ph + r.uniform(0, 6)); q = sstep(-.14, .14, c.y - top); f = np.clip((c.y - top) / 12, 0, 1); e = np.exp(-((c.y - top + 1.2) / 1.5) ** 2) * (c.y < top); sh *= 1 - .65 * e; Hh = lerp(Hh, 2.2 * np.sin(np.clip(f * 1.05 + .13, 0, 1) * np.pi) ** .55, q); sh = lerp(sh, 1, q)
    c.H += Hh + .35 * c.noise(1.0, 4); c.D *= sh; W.done(weave=.05, dirt=.3, wear=.8, sun=.2)
    S = P['sleeve'] = Piece('y', 0, 950, 256, 76, K6, 76, True, 2.4); c = S.c; base(c); folds.add(c, 'slA', 0, 1.8, None, 0, 76); r = np.random.default_rng(9)
    for i in range(13): x = i * 19.7 + r.uniform(-5, 5); c.fold((x, 70), (x + r.uniform(-7, 7), r.uniform(38, 54)), bend=.1, w=3.4, amp=1.8, taper=(.4, .1))
    c.seam([(-2, 7), (258, 7)], .9, .55, True, 1.6, True); pucker(c, 7, .6); trimline(c, -9, 67, 265, 80); c.seam([(-2, 69), (258, 69)], .4, .4, True, 0); S.done(weave=.05, dirt=.15, wear=.8, sun=.2, shade=lerp(1.12, .84, c.y / c.h))
MED = lambda p: float(np.median(p.S)) / U
def collar_(M, back, front, r0, r1, half, n=21):
    c, ci = P['collar'], P['collarin']; ph = np.radians(np.linspace(-half, half, n)); f = (1 - np.cos(ph)) / 2; top = back - (back - front) * f ** 1.6; el = lambda rx, rz, y: np.stack([np.sin(ph) * rx, y + 0 * ph, np.cos(ph) * rz], 1); cu = np.linspace(2, 198, n); G, vv = [], [0, 5, 9, 15, 21, 27]
    for y in vv: q = y / 27; rr = lerp(r1, r0, q ** .8) + c.rel(cu, np.full(n, y)) * .8; G.append(el(rr, rr - .045, lerp(top, .985, q)))
    M.grid(G, c.uv(cu, 0)[0], c.uv(0, np.array(vv))[1]); lip = el(r1 + 0, r1 - .045, top + .018); inn = [el(r1 - .045, r1 - .09, top - .004), el((r0 + r1) / 2 - .05, (r0 + r1) / 2 - .095, (top + .985) / 2), el(r0 - .05, r0 - .1, .985)]
    M.grid([G[0], lip, inn[0]], c.uv(cu, 0)[0], c.uv(0, np.array([0, 1.8, 3.6]))[1], flip=True); M.grid(inn, ci.uv(cu, 0)[0], ci.uv(0, np.array([1, 10, 19]))[1], flip=True)
    for a in (0, -1): e = [G[j][a] for j in (0, 2, 3, 5)]; i = [lip[a], (inn[0][a] + inn[1][a]) / 2, inn[1][a], inn[2][a]]; M.grid([np.stack([x, y]) for x, y in zip(e, i)], c.uv(np.array([2., 6.]) if a == 0 else np.array([198., 194.]), 0)[0], c.uv(0, np.array([2, 10, 18, 26]))[1], flip=a == 0)
def shell(name, n, gap, col, py=None, puff=1.):
    M = Mesh(name, 'Torso'); p = P[n]; a, b = gap or (2.0, 2.0); T = np.array(sorted({.02, .5, .97, 1.03, 1.2, 1.4, 1.62, a, b, 2.38, 2.6, 2.8, 2.97, 3.03, 3.5, 3.97, 4.03, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 5.97, 6.02})); g = int(np.where(T == a)[0][0]); vt = 1.02; py = py or [0, 5, 12, 22, 24.5, 32, 44, 58, 72, 86, 98, 110, 120.5, 122, 128.5]; ys = [vt - y / U for y in py]
    def bs(t, y):
        q = t % 6; fr = np.sin(np.pi * np.clip(q - 1, 0, 2) / 2).clip(0) ** .5; bk = np.sin(np.pi * np.clip(q - 4, 0, 2) / 2).clip(0) ** .5; return np.where(side6(t), .040, np.where(q < 3.5, .056 + .055 * fr * puff, .056 + .045 * bk * puff)) + .012 * np.clip((.2 - np.mean(y)) / 1.2, 0, 1)
    def mod(Q, y, t): k = np.abs(Q[:, 0]) < .42; Q[k, 1] = np.minimum(Q[k, 1], np.where(Q[k, 2] < 0, .93, .985)); return Q
    G = skin(M, p, 1, .5, T, ys, vt, bs, .9, .025, (0, 1), mid=MED(p), mod=mod, skip=lambda j, i: (ys[min(j + 1, len(ys) - 1)] > vt - 31 / U and side6(T[i]) and side6(T[i + 1])) or (gap is not None and i == g))
    if gap:
        for k, fl in ((g, True), (g + 1, False)): e = G[:len(ys), k]; i = e.copy(); i[:, 2] = -.503; x = T[k] * U; M.grid(np.stack([e, i], 1), p.uv(np.array([x, x + (-5 if fl else 5)]), 0)[0], p.uv(0, np.array(py))[1], flip=fl)
    s = P['should']
    for q in (1, -1): X = np.array([.385, .41, .55, .75, .95, 1.03, 1.045]) * q; E = np.array([0, .03, .045, .048, .045, .025, -.02]); Z = np.array([-.60, -.54, -.3, 0, .3, .54, .60]); B = np.array([.965, 1.01, 1.015, 1.015, 1.015, 1.01, .965]); K = np.zeros((7, 7, 3)); K[..., 0] = X[:, None]; K[..., 2] = Z; K[..., 1] = B + E[:, None] * (np.abs(Z) < .58); x_, y_ = s.uv((np.abs(X) - .385) / .66 * 42, (Z + .6) / 1.2 * 60); M.grid(K.transpose(1, 0, 2), x_, y_, flip=q < 0)
    collar_(M, *col); return M.finish(56)
def tail(s):
    M = Mesh('CoatTail' + 'LR'[s > 0], 'Right Leg' if s > 0 else 'Left Leg'); p = P['tail']; pts = lambda o: np.array([(-.12, -.5 - o * .9), (.02, -.5 - o), (.15, -.5 - o), (.31, -.5 - o), (.47, -.505 - o * .9), (.505 + o * .6, -.47), (.5 + o * .75, -.24), (.5 + o * .8, 0), (.5 + o * .75, .24), (.505 + o * .6, .47), (.47, .505 + o * .9), (.24, .5 + o * 1.1), (0, .5 + o * 1.15), (-.19, .5 + o * 1.12), (-.38, .5 + o * 1.1), (-.51, .5 + o * 1.02)])
    q = pts(.06); L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; L = L / L[-1] * 174 + 1; yy = np.array([0, 10, 22, 34, 46, 58, 68, 77, 78.5, 85.5]); G = []
    for v in yy: o = np.interp(v, [0, 30, 60, 86], [.062, .088, .125, .165]); q = pts(o); d = q / np.linalg.norm(q, axis=1, keepdims=True); q = q + d * (.75 * (p.rel(L, np.full(len(L), v)) - MED(p)))[:, None] * min(1, v / 20) * np.clip(np.minimum(np.arange(len(L)), np.arange(len(L))[::-1]) / 3, 0, 1)[:, None]; G.append(np.stack([q[:, 0] * s, 0 * L + .99 - v / U, q[:, 1]], 1))
    G = np.array(G); X, Y = p.uv(L, 0)[0], p.uv(0, yy)[1]; M.grid(G, X, Y, flip=s > 0); IN = G.copy(); d = np.stack([G[..., 0], 0 * G[..., 0], G[..., 2]], -1); IN -= d / np.linalg.norm(d, axis=-1, keepdims=True) * .028; M.grid(IN[3:], X, Y[3:], flip=s < 0); M.grid([G[-1], IN[-1]], X, Y[[-1, -2]], flip=s > 0); return M.finish(56)
def scarf():
    M = Mesh('Scarf', 'Torso'); p = P['scarf']; n = 27; a = np.linspace(0, 2 * np.pi, n); f = (1 - np.cos(a)) / 2; x = a / 2 / np.pi * 256; G = []; vv = np.linspace(0, 24, 8)
    for v, q in zip(vv, np.radians([160, 125, 90, 55, 20, -20, -55, -90])): e = p.rel(x, np.full(n, v)) * 1.3; r = .655 + (.115 + e) * np.cos(q) + .012 * np.sin(3 * a); y = 1.15 - .05 * f + (.165 + e) * np.sin(q) + .02 * np.sin(2 * a); G.append(np.stack([np.sin(a) * r * 1.04, y, np.cos(a) * r - .01], 1))
    M.grid(G, p.uv(x, 0)[0], p.uv(0, vv)[1]); hang(M, .20, 1.06, 1.20, .30, .705); hang(M, .43, 1.06, .92, .28, .665); return M.finish(56)
def hang(M, x0, y0, L, w, z0, sg=1, lean=.05):
    h = P['hang']; k = 8; q = np.linspace(0, 1, k); y = y0 - L * q; z = sg * (z0 + .05 * np.sin(q * 3) + .05 * q); w_ = w * (1 + .16 * q); u = np.array([0, 5, 11, 17, 22.]); G = np.stack([np.stack([x0 + (i - 2) / 4 * w_ + lean * q, y, z + sg * h.rel(np.full(k, u[i]), q * 66) * 1.6], 1) for i in range(5)], 1); X, Y = h.uv(u, 0)[0], h.uv(0, q * 66)[1]; M.grid(G, X, Y, flip=sg > 0); M.grid(G - [0, 0, sg * .022], X, Y, flip=sg < 0)
def sash():
    M = Mesh('Sash', 'Torso'); p = P['scarf']; T = np.array([.02, .5, .97, 1.03, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]); vt = -.625; q = type('q', (), dict(w=384, h=24, S=p.S, rel=lambda s, x, y: p.rel(x / 1.5, y), uv=lambda s, x, y: p.uv(x / 1.5, y)))()
    skin(M, q, 1, .5, T, [vt - y / U for y in (.2, 3, 6.5, 10, 13.5, 17, 20.5, 23.6)], vt, lambda t, y: np.where(side6(t), .100, .160 + .045 * np.sin(np.pi * ((t % 6) - np.where(t % 6 < 3, 1, 4)) / 2).clip(0) ** .5), 1.3, .03, (1, 1), mid=MED(p)); pillow(M, P['knot'], A3(-.58, -.80, -.675), (.27, .26, .13), rot_z(12), (5, 5), 1.)
    hang(M, -.67, -.84, .40, .17, .705, -1, -.05); hang(M, -.50, -.84, .32, .16, .725, -1, .05); return M.finish(56)
def armor():
    M = Mesh('ChestArmor', 'Torso')
    for sg, n in ((-1, 'plateF'), (1, 'plateB')):
        p = P[n]; X = np.array([-.955, -.94, -.80, -.55, -.27, 0, .27, .55, .80, .94, .955]); u = (.95 - X) / 1.9 * 122 if sg < 0 else (X + .95) / 1.9 * 122; vv = np.array([0, 2, 8, 24, 40, 52, 58, 64, 70, 76, 82, 88, 94, 100, 105]); R_ = []
        for v in vv: y = .985 - v / U; tp = np.where(np.abs(X) < .4, .90 if sg < 0 else .97, .99); z = .5 + .040 + .055 * np.cos(X * 1.45) + p.rel(np.clip(u, 0, 122), np.full(len(X), v)) * .95; z = np.where(np.abs(X) > .95, .5, z); R_.append(np.stack([X * (1 - .05 * (v > 60)), np.minimum(y, tp), sg * z], 1))
        X_, Y_ = p.uv(np.clip(u, .5, 121.5), 0)[0], p.uv(0, vv)[1]; M.grid(R_, X_, Y_, flip=sg < 0); e = R_[-1].copy(); e[:, 2] = sg * .5; M.grid([R_[-1], e], X_, Y_[[-1, -2]], flip=sg < 0); e = R_[0].copy(); e[:, 2] = sg * .5; M.grid([e, R_[0]], X_, Y_[[1, 0]], flip=sg < 0)
    s = P['astrap']
    for q in (1, -1):
        X = np.array([.40, .41, .48, .62, .80, .90, .91]) * q; E = np.array([-.03, .035, .062, .070, .062, .035, -.03]); Z = np.array([-.60, -.56, -.42, 0, .42, .56, .60]); K = np.zeros((7, 7, 3)); K[..., 0] = X[:, None]; K[..., 2] = Z; K[..., 1] = np.array([.93, 1.0, 1.015, 1.02, 1.015, 1.0, .93]) + E[:, None]; x_, y_ = s.uv((Z + .6) / 1.2 * 74, (np.abs(X) - .40) / .51 * 44); M.grid(K, x_, y_, flip=q > 0)
        for y in (.18, -.25): b = P['aside']; pillow(M, b, A3(q * .995, y, 0), (1.0, .14, .040), rot_y(-90 * q), (4, 3), 1.)
    return M.finish(50)
def armwrap(): M = Mesh('ArmWrap', 'Arm'); p = P['wrap']; t0 = .10; skin(M, p, .5, .5, LT, [t0 - y / U for y in (.4, 4, 8.5, 13, 17.5, 22, 26.5, 31, 35.5, 40, 44.5, 49.5)], t0, lambda t, y: rnd(t, .022, .6), 1.5, .010, (1, 1), arc=.04, mid=float(np.percentile(p.S, 20)) / U); return M.finish(56)
def sleeve2(name, K_, prof):
    M = Mesh(name, 'Arm'); g = P['sleeve']; p = type('q', (), dict(w=g.w, h=g.h, S=g.S, rel=lambda s, x, y: g.rel(x, y / K_), uv=lambda s, x, y: g.uv(x, y / K_)))(); G = skin(M, p, .5, .5, LT, [1.0 - y * K_ / U for y in (.6, 7, 14, 22, 30, 38, 46, 54, 61, 66, 67.5, 75.5)], 1.0, lambda t, y: rnd(t, np.interp((1 - y) / K_ * U, [0, 8, 30, 60, 76], prof), .5), .65, .014, (0, 1), arc=.04, mid=MED(g))
    ring = G[0]; cap = [ring, ring * [.93, 1, .93] + [0, .022, 0], ring * [.62, 1, .62] + [0, .034, 0], ring * [0.02, 1, 0.02] + [0, .036, 0]]; M.grid(cap[::-1], p.uv(LT * U, 0)[0], g.uv(0, np.array([24, 14, 5, .6]))[1]); return M.finish(66)
BUILD.clear(); BUILD.update(Collar=(lambda: (lambda M: (collar_(M, 1.36, 1.13, .56, .73, 162), M.finish(56))[1])(Mesh('Collar', 'Torso')), 'x'), Coat=(lambda: shell('Coat', 'coat', (1.80, 2.20), (1.33, 1.07, .56, .73, 140)), 'x'), Cloak=(lambda: shell('Cloak', 'cloak', None, (1.55, 1.27, .575, .80, 158)), 'x'), CoatTailR=(lambda: tail(1), 'x'), CoatTailL=(lambda: tail(-1), 'x'), Scarf=(scarf, 'x'), Sash=(sash, 'x'), ChestArmor=(armor, 'y'), ArmWrap=(armwrap, 'y'),
    SleeveShort=(lambda: sleeve2('SleeveShort', .56, [.020, .036, .044, .072, .080]), 'y'), SleeveLong=(lambda: sleeve2('SleeveLong', 1.36, [.020, .034, .036, .048, .056]), 'y'))
if __name__ == '__main__':
    which = [a for a in sys.argv[1:] if a in SETS] or ([] if 'geo' in sys.argv else list(SETS))
    for k, (w, h) in SETS.items(): PAINT[k] = k in which; ST[k] = Set(k, w, h); None if PAINT[k] else ST[k].load()
    paint_x(); paint_y(); [ST[k].save() for k in which if SC == 1]; ms = {n: f() for n, (f, s) in BUILD.items()}; print({k: len(m.F) for k, m in ms.items()}, flush=True)
    from preview import render, body, head_mesh; sk = A3(.80, .62, .49); C_ = '#%02x%02x%02x'; im = Image.new('RGB', (6 * 400, 2 * 620))
    W = dict(student=(dict(Collar='#7d7a75', SleeveShort='#a89a80')), guard=dict(ChestArmor='#bac2cc'), desert=dict(Coat='#b3a187', CoatTailR='#b3a187', CoatTailL='#b3a187', Scarf='#9c7d6b', Sash='#7a6957', SleeveLong='#d8d0bd'), wanderer=dict(Cloak='#78757a', CoatTailR='#78757a', CoatTailL='#78757a', SleeveLong='#6a6560'), medic=dict(Coat='#f0ede6', CoatTailR='#f0ede6', CoatTailL='#f0ede6', SleeveLong='#f0ede6'), training=dict(Sash='#7a6957', ArmWrap='#dbd4c7', SleeveShort='#c4c2be'))
    for i, (o, w) in enumerate(W.items()):
        S, PT = (np.asarray(Image.open(f'{R}/templates/{o}_{q}.png').convert('RGBA')) for q in ('shirt', 'pants')); q = body(S, PT, sk) + head_mesh(sk); t = []
        for n, col in w.items():
            m = ms[n]; tx = np.dstack([ST[BUILD[n][1]].view(col), np.ones(ST[BUILD[n][1]].T.shape)]); v, N, uv, f, _, l = m.preview(tx)
            if l == 'Arm': t += [(v, N, uv, f, tx, 'Right Arm'), (v @ rot_y(180).T, N @ rot_y(180).T, uv, f, tx, 'Left Arm')]
            else: t.append((v, N, uv, f, tx, l))
        for j, a in enumerate((25, 200)): im.paste(render(q, yaw=a, pitch=5, size=(400, 620), tris=t), (i * 400, j * 620))
    im.save(R + '/checks/hq2.jpg', quality=92)
    if 'glb' in sys.argv:
        for k in SETS: glb([m for x, m in ms.items() if BUILD[x][1] == k], f'{R}/models/hq_{k}.glb', atlas=np.array(SETS[k], float))
        import json; json.dump({x: dict(center=m.center.tolist(), size=(m.hi - m.lo).tolist(), limb=m.limb, set=BUILD[x][1], tris=len(m.F)) for x, m in ms.items()}, open(R + '/models/hq2_parts.json', 'w'))