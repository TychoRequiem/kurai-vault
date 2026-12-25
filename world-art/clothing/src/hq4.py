"""Kurai clothing at the detailed level, part 4: different cuts. Sets w (open coat, lapel vest, high coat), k (half wrap, shawl, hood, panels, skirt, apron, wide sash), l (long trousers, taped shins, sandals).
python hq4.py [w k l] [geo] [glb]"""
import hq2; from hq2 import *
SETS.clear(); SETS.update({k: (int(a * SC), int(b * SC)) for k, (a, b) in dict(w=(2048, 2048), k=(2048, 2048), l=(2048, 1536)).items()})
D2 = '#a2a2a2'; HEM = '#6a6a6a'
def hemfolds(c, y, up, n, seed, amp=1.8, w=4.0):
    r = np.random.default_rng(seed); wd = float(c.x.max())
    for i in range(n): x = (i + .5) * wd / n + r.uniform(-7, 7); c.fold((x, y), (x + r.uniform(-8, 8), y - r.uniform(.5, 1) * up), bend=.1, w=w, amp=amp, taper=(.45, .1))
def band(c, e, w, off, col, lines=1):
    d, _, _ = c.dist(e); b = sstep(w / 2 + .5, w / 2 - .3, np.abs(d + off)); c.layer(b, col, 1.8, shadow=.8, sr=2.2); c.hem(b, 1.3, .7)
    for i in range(lines): q = (i + 1) / (lines + 1) * w - w / 2; m = np.exp(-((d + off - q) / .45) ** 2); c.H -= .7 * m; c.D *= 1 - .35 * m
def patch(c, x, y, w, h, col, sl=.6):
    m = c.poly([(x, y + sl), (x + w, y), (x + w - sl, y + h), (x + sl, y + h - sl)], .3); c.layer(m, col, 1.2, shadow=.6); c.hem(m, 1, .5); c.seam([(x + 2, y + 2), (x + w - 2, y + 2), (x + w - 2, y + h - 2), (x + 2, y + h - 2), (x + 2, y + 2)], .5, .5, True, 0)
def quilt(c, ys, amp):
    for a, b in zip(ys[:-1], ys[1:]): f = np.clip((c.y - a) / (b - a), 0, 1); c.H += amp * np.sin(np.pi * f) ** .6 * (c.y >= a) * (c.y < b)
    for y in ys[1:-1]: c.D *= 1 - .5 * np.exp(-((c.y - y) / 1.8) ** 2); c.seam([(-2, y), (386, y)], .7, .5, True, 1.5, True); pucker(c, y, .5)
def drapes(c, n, y0, dy, wob, w, amp, dark, per):
    ph = c.x / per * 2 * np.pi
    for i in range(n): e = y0 + i * dy + wob * np.sin(ph * (1 + i % 3) + i * 2.0); d = c.y - e; c.H += amp * np.where(d > 0, np.exp(-(d / w) ** 2), np.exp(-(d / .9) ** 2)); c.D *= 1 - dark * np.exp(-((d + 1.1) / 1.1) ** 2)
def neckset(s, y, seed):
    L = P['collar'] = Piece(s, 0, y, 200, 27, K6, seed, smooth=1.8); c = L.c; base(c, D2)
    for a, b in ((4, 15), (15, 28)): f = np.clip((c.y - a) / (b - a), 0, 1); c.H += 2.0 * np.sin(np.pi * f) ** .6 * (c.y >= a) * (c.y < b)
    c.seam([(0, 15), (200, 15)], .6, .5, True, 1.2, True); trimline(c, -3, -3, 210, 4.6); L.done(weave=.045, dirt=.08, sun=.2)
    I = P['collarin'] = Piece(s, 0, y + 150, 200, 20, K6, seed + 1, smooth=2); c = I.c; base(c, '#7a7a7a'); c.ripple(.9, 3, 5); I.done(weave=.04, dirt=0, shade=lerp(1., .6, c.y / c.h))
def shoulderpiece(s, x, y, seed):
    J = P['should'] = Piece(s, x, y, 42, 60, K6, seed, smooth=2); c = J.c; base(c); c.ripple(.8, 5, 4); [c.seam([(q, -2), (q, 62)], .6, .5, True, 1.4, True) for q in (14, 28)]; J.done(weave=.05, dirt=.05, sun=.15)
def paint_w():
    B = P['open'] = Piece('w', 0, 0, 384, 100, K6, 91, True, 2.6); c = B.c; base(c); folds.add(c, 'toB', 0, 1.5, None, 0, 100); c.ripple(.7, 7, 3); hemfolds(c, 100, 44, 16, 91)
    yo = c.rect(-9, -4, 393, 20); c.layer(yo, D2, 1.2, keep=1, shadow=.6); c.hem(yo, 1.2, .6); c.seam([(-2, 17.4), (386, 17.4)], .5, .5, True, 1.2, True); [c.seam([(x, 20), (x, 100)], .7, .5, True, 1.3, True) for x in (32, 224, 288, 352)]
    for x0, x1 in ((90, 105), (151, 166)): trimline(c, x0, -3, x1, 104, '#8a8a8a'); [c.seam([(x0 + q, 0), (x0 + q, 100)], .4, .4, True, 0) for q in (4, 11)]
    for x in (66, 172): patch(c, x, 58, 20, 24, '#b4b4b4'); m = c.rect(x - 1, 56, x + 21, 62.5, .6); c.layer(m, D2, 1.3, shadow=.7); c.hem(m, 1, .5)
    patch(c, 300, 44, 26, 18, '#9a9a9a', 1.5); trimline(c, -9, 92, 393, 104, HEM); c.seam([(-2, 93.6), (386, 93.6)], .4, .4, True, 0); B.done(weave=.05, dirt=.35, wear=1., sun=.2, shade=lerp(1.12, .82, c.y / c.h))
    B = P['lapel'] = Piece('w', 0, 536, 384, 108, K6, 92, True, 2.6); c = B.c; base(c); folds.add(c, 'toA', 0, 1.3, None, 0, 108); c.ripple(.7, 6, 3); hemfolds(c, 96, 40, 16, 92); [c.seam([(x, 0), (x, 108)], .7, .5, True, 1.3, True) for x in (32, 224)]; c.seam([(256, 22), (320, 26), (384, 22)], .7, .5, True, 1.4, True)
    band(c, [(98, -6), (112, 26), (134, 60)], 15, 0, '#8c8c8c', 2); ov = c.poly([(60, -4), (158, -4), (144, 26), (122, 62), (106, 112), (60, 112)], .3); c.layer(ov * c.rect(64, -4, 200, 112), GREY, 1.8, keep=1, shadow=.75, sr=2.6); band(c, [(158, -8), (144, 26), (122, 62), (104, 114)], 17, 0, '#8c8c8c', 2)
    trimline(c, -9, 98, 393, 112, HEM); [c.seam([(-2, y), (386, y)], .4, .4, True, 0) for y in (100, 105)]; B.done(weave=.055, dirt=.2, wear=.9, sun=.2, shade=lerp(1.1, .84, c.y / c.h))
    B = P['high'] = Piece('w', 0, 1114, 384, 112, K6, 93, True, 2.4); c = B.c; base(c); folds.add(c, 'toB', 0, .9, None, 40, 112); c.ripple(.5, 6, 3); quilt(c, (-3, 11, 25, 39), 2.6); c.seam([(-2, 39), (386, 39)], .7, .5, True, 1.5, True)
    hemfolds(c, 104, 40, 14, 93, 1.5); [c.seam([(x, 39), (x, 112)], .7, .5, True, 1.3, True) for x in (84, 172, 280, 360, 32, 224)]
    pl = c.rect(119, -4, 137, 116); c.layer(pl, D2, 1.8, shadow=.8, sr=2); c.hem(pl, 1.3, .7); [c.seam([(x, 0), (x, 112)], .4, .4, True, 0) for x in (121.6, 134.4)]; [rivet2d(c, 128, y, 1.9) for y in (8, 24, 40, 56, 72, 88)]
    for x, q in ((94, 1), (150, -1)): m = c.poly([(x, 66 - 3 * q), (x + 14, 66 + 3 * q), (x + 14, 72 + 3 * q), (x, 72 - 3 * q)], .3); c.layer(m, TRIM, 1.4, shadow=.7); c.hem(m, 1, .5)
    trimline(c, -9, 104, 393, 116, HEM); c.seam([(-2, 105.6), (386, 105.6)], .4, .4, True, 0); B.done(weave=.045, dirt=.15, wear=.9, sun=.2, shade=lerp(1.1, .84, c.y / c.h)); neckset('w', 1720, 94); shoulderpiece('w', 1090, 1720, 96)
def paint_k():
    B = P['one'] = Piece('k', 0, 0, 384, 98, K6, 101, True, 2.4); c = B.c; base(c); c.ripple(.6, 6, 2.6); quilt(c, (8, 24, 40, 56, 72, 88), 2.6)
    trimline(c, -9, -4, 393, 8, '#8c8c8c'); trimline(c, -9, 88, 393, 102, HEM); [c.seam([(-2, y), (386, y)], .4, .4, True, 0) for y in (6, 90)]; B.done(weave=.05, dirt=.2, wear=.9, sun=.2, shade=lerp(1.1, .84, c.y / c.h))
    B = P['shawl'] = Piece('k', 0, 536, 384, 62, K6, 102, True, 2.4); c = B.c; base(c); drapes(c, 7, 2, 8, 3, 4.6, 2.6, .45, 384)
    hemfolds(c, 62, 22, 22, 102, 1.2, 3); trimline(c, -9, 57, 393, 66, '#8a8a8a'); fr = np.abs((c.x / 1.7) % 1 - .5) < .22; c.D *= 1 - .4 * fr * (c.y > 59.5); B.done(weave=.07, dirt=.2, wear=.9, sun=.2, shade=lerp(1.12, .86, c.y / c.h))
    B = P['hood'] = Piece('k', 0, 876, 256, 34, K6, 103, True, 2.2); c = B.c; base(c); c.ripple(.8, 7, 2.6); drapes(c, 3, 9, 8, 2.2, 4, 1.7, .35, 256)
    trimline(c, -9, -3, 265, 5.5, '#9a9a9a'); c.seam([(-2, 4.2), (258, 4.2)], .4, .4, True, 0); B.done(weave=.05, dirt=.1, sun=.2)
    B = P['panel'] = Piece('k', 1400, 876, 44, 80, K6, 104, smooth=2.2); c = B.c; base(c); c.ripple(.8, 14, 3); hemfolds(c, 78, 60, 5, 5, 1.6, 3)
    for q in ((-3, -3, 4, 84), (40, -3, 48, 84), (-3, 73, 48, 84)): trimline(c, *q, '#8a8a8a')
    B.done(weave=.05, dirt=.35, wear=.9, sun=.2, shade=lerp(1.05, .82, c.y / c.h))
    B = P['skirt'] = Piece('k', 0, 1066, 176, 108, K6, 105, smooth=2.4); c = B.c; base(c); c.ripple(.8, 14, 5); hemfolds(c, 108, 104, 12, 6, 2.2, 4.4)
    trimline(c, -9, 98, 190, 112, HEM); c.seam([(0, 99.6), (176, 99.6)], .4, .4, True, 0); B.done(weave=.05, dirt=.3, wear=.8, sun=.2, shade=lerp(1.05, .82, c.y / c.h))
    B = P['bib'] = Piece('k', 950, 1066, 84, 108, K6, 106, smooth=2.4); c = B.c; base(c); c.ripple(.7, 6, 4); hemfolds(c, 108, 40, 6, 9, 1.5); m = c.rect(20, 58, 64, 88, 2); c.layer(m, GREY, 1.4, shadow=.7); c.hem(m, 1.2, .6); m = c.rect(19, 56, 65, 62, .6); c.layer(m, D2, 1.2); c.seam([(42, 62), (42, 88)], .5, .4, True, 0)
    for q in ((-3, -3, 3.6, 112), (80.4, -3, 88, 112), (-3, -3, 88, 6)): trimline(c, *q, '#8a8a8a')
    B.done(weave=.055, dirt=.35, wear=.9, sun=.2)
    S = P['sashw'] = Piece('k', 0, 1660, 256, 34, K6, 107, True, 1.6); c = S.c; base(c); drapes(c, 6, 1, 6, 2.6, 3.4, 2.1, .5, 256); S.done(weave=.06, dirt=.08, sun=.2); shoulderpiece('k', 1420, 1320, 108)
    H = P['hang'] = Piece('k', 1660, 1320, 22, 66, K6, 109, smooth=1.6); c = H.c; base(c); c.ripple(1.5, 14, 2.2); c.ripple(.5, 4, 1.4); trimline(c, -2, 60, 24, 70); H.done(weave=.06, dirt=.3, sun=.2)
    N = P['knot'] = Piece('k', 1800, 1320, 16, 16, 8, 110, smooth=1.4); c = N.c; base(c); c.ripple(1.6, 1.4, 4); c.H += 1.6 * np.sin(np.pi * np.clip(c.x / 16, 0, 1)); N.done(weave=.05, dirt=.1)
def sandalpaint(c):
    s = c.rect(-9, 42, 265, 74); c.layer(s, '#312f31', 2.2, tint=0, shadow=.6); c.hem(c.rect(-9, 42, 265, 47), 1.4, 1.0); c.H += .22 * c.noise(2, 4) * s; c.seam([(-2, 48.6), (258, 48.6)], .5, .5, True, 1.4, True); c.seam([(224, 43), (224, 72)], .8, .55, True, 1.5, True)
    k = c.poly([(-9, 51.5), (265, 51.5), (265, 58), (-9, 58)]); c.layer(k, '#242225', 1.5, tint=0, shadow=.6); c.hem(k, 1, .6); buckle2d(c, 30, 54.8, 10, 9); toe = c.rect(71, 58.5, 121, 72, 4); c.hem(1 - toe, 1.8, 1.2); c.D *= lerp(1, .5, toe)
def paint_l():
    L = P['lleg'] = Piece('l', 0, 0, 256, 106, 6.5, 121, True, 2.8); c = L.c; base(c); folds.add(c, 'lgA', 0, 1.5, None, 0, 100); r = np.random.default_rng(4)
    for i in range(8): x = 60 + i * 9 + r.uniform(-3, 3); y = 58 + r.uniform(-8, 8); c.fold((x, y), (x + r.uniform(16, 26), y + r.uniform(-7, 7)), bend=r.uniform(-.3, .3), w=3.2, amp=1.3)
    hemfolds(c, 99, 25, 16, 4, 1.9, 3); [c.seam([(x, 0), (x, 99)], .8, .5, True, 1.5, True) for x in (32, 160)]; m = c.rect(8, 40, 56, 72, 2); c.layer(m, GREY, 1.5, shadow=.7); c.hem(m, 1.3, .7); m = c.rect(7, 38, 57, 47, 1); c.layer(m, D2, 1.4, shadow=.7); c.hem(m, 1, .5); rivet2d(c, 32, 43.5, 1.7)
    trimline(c, -9, 99, 265, 110, HEM); c.seam([(-2, 100.6), (258, 100.6)], .4, .4, True, 0); L.done(weave=.045, dirt=.3, wear=.8, sun=.18, shade=lerp(1.1, .82, c.y / c.h))
    B = P['shin'] = Piece('l', 0, 695, 256, 70, 5.7, 122, True, 1.7); c = B.c; base(c); c.ripple(.6, 7, 2); quilt(c, (-2, 20, 42), 1.6); ph = c.x / 256 * 2 * np.pi
    for i, (y, a) in enumerate(((7, 3.2), (11, -3.4), (29, 2.6))): d = c.y - y - a * np.sin(ph + i); m = sstep(2.7, 2.3, np.abs(d)); c.layer(m, '#77726a', 1.3, tint=0, shadow=.7); c.hem(m, .7, .4); c.H += .3 * c.noise(3, .5) * m; e = c.rect(38 + i * 9, y - 4, 46 + i * 9, y + 5, .4) * m; c.layer(e, '#6a655d', .6, tint=0)
    c.seam([(32, 0), (32, 42)], .6, .5, True, 1.3); sandalpaint(c); B.done(weave=.05, grain=.08, dirt=.4)
    B = P['sock'] = Piece('l', 0, 1100, 256, 70, 5.7, 123, True, 1.7); c = B.c; base(c, '#9a9a9a'); c.ripple(.8, 12, .9); c.H += .5 * np.sin(c.x * 1.7); sandalpaint(c); B.done(weave=.05, grain=.08, dirt=.4)
    S = P['sole'] = Piece('l', 0, 1501, 256, 8, 4, 19, True, .9); c = S.c; c.layer(np.ones_like(c.H), '#3b3431', 0, tint=0); c.seam([(-2, 2.2), (258, 2.2)], .6, .5, True, 0); c.H -= 1.4 * (np.abs((c.x / 4.6) % 1 - .5) < .17) * (c.y > 5.2); S.done(rough=.82, dirt=.5)
    Q = P['metal'] = Piece('l', 1700, 0, 20, 20, 8, 15, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), MET, 0, tint=0, metal=1); Q.done(dirt=.1)
XT = lambda t: np.where(t % 6 < 1, 1., np.where(t % 6 < 3, 2 - t % 6, np.where(t % 6 < 4, -1., t % 6 - 5)))
DT = np.array([.02, .5, .97, 1.03, 1.2, 1.45, 1.7, 1.95, 2.2, 2.45, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.3, 4.6, 4.9, 5.2, 5.5, 5.75, 5.97, 6.02])
bul = lambda t: np.where(side6(t), 0, np.sin(np.pi * ((t % 6) - np.where(t % 6 < 3, 1, 4)) / 2).clip(0) ** .5)
def drape(M, p, py, top, bot, off, gain=.9):
    G, h = [], p.h; X = XT(DT); tp, bt = top(X), bot(X); med = MED(p); pv = [py[0]] + list(py) + [py[-1]]
    for i, v in enumerate(pv): f = v / h; o = np.maximum(off(DT, f) + gain * (p.rel(DT * U, np.full(len(DT), v)) - med), .02); o = np.full_like(o, .004) if i in (0, len(pv) - 1) else o; x, z = outline(DT, 1, .5, o); G.append(np.stack([x, tp + (bt - tp) * f, z], 1))
    M.grid(G, p.uv(DT * U, 0)[0], p.uv(0, np.array(pv))[1])
def caps(M, qs, x0=.40, lift=0., out=0.):
    s = P['should']
    for q in qs: X = np.array([x0, x0 + .02, .55, .75, .95, 1.03 + out, 1.045 + out]) * q; E = np.array([0, .03, .045, .048, .045, .025, -.02]) + lift; Z = np.array([-.60, -.54, -.3, 0, .3, .54, .60]) * (1 + lift); B = np.array([.965, 1.01, 1.015, 1.015, 1.015, 1.01, .965]); K = np.zeros((7, 7, 3)); K[..., 0] = X[:, None]; K[..., 2] = Z; K[..., 1] = B + E[:, None] * (np.abs(Z) < .59 * (1 + lift)); x_, y_ = s.uv((np.abs(X) - x0) / .70 * 42, np.linspace(0, 60, 7)); M.grid(K.transpose(1, 0, 2), x_, y_, flip=q < 0)
def onesh(): M = Mesh('HalfWrap', 'Torso'); drape(M, P['one'], [.4, 4, 8.5, 16, 24, 32, 40, 48, 56, 64, 72, 80, 87, 90, 97.5], lambda X: np.where(X > .30, .995, lerp(.02, .995, (np.clip(X, -1, .30) + 1) / 1.30)), lambda X: -.50 + 0 * X, lambda t, f: np.where(side6(t), .045, .062 + .055 * bul(t)) + .012 * f); caps(M, (1,)); return M.finish(56)
def shawl(): M = Mesh('Shawl', 'Torso'); drape(M, P['shawl'], [.4, 5, 11, 18, 25, 32, 39, 46, 53, 57.5, 61.6], lambda X: .995 + 0 * X, lambda X: .30 - .42 * (1 - np.abs(X + .15) / 1.15).clip(0) ** 1.1, lambda t, f: np.where(side6(t), .050, .075 + .060 * bul(t)) + .05 * f, 1.2); caps(M, (1, -1), .36, .025, .02); return M.finish(56)
def hood():
    M = Mesh('Hood', 'Torso'); p = P['hood']; n = 29; a = np.linspace(0, 2 * np.pi, n); x = a / 2 / np.pi * 256; Bk = (np.cos(a / 2) ** 2) ** 1.4; G = []; qs = [168, 140, 112, 92, 70, 42, 12, -20, -52, -82]; vv = np.linspace(.4, 33.6, len(qs))
    for v, q in zip(vv, qs):
        w = np.radians(q); e = p.rel(x, np.full(n, v)) * 1.1; tr = (.080 + .150 * Bk) * (1 - .42 * np.exp(-((q - 100) / 24) ** 2) * Bk) + e; r = .625 + .115 * Bk + tr * np.cos(w); y = 1.085 + .055 * Bk - .05 * (1 - Bk) + tr * 1.05 * np.sin(w) - .13 * Bk * max(np.cos(w), 0); G.append(np.stack([np.sin(a) * r * 1.05, y, np.cos(a) * r], 1))
    M.grid(G, p.uv(x, 0)[0], p.uv(0, vv)[1]); return M.finish(56)
def strip(M, p, X, s, sg, vv, o0, o1, y0=.99):
    h = p.h; u = np.linspace(.4, p.w - .4, len(X)); G = []
    for v in vv: G.append(np.stack([X * s, 0 * X + y0 - v / U, sg * (.5 + lerp(o0, o1, v / h) + p.rel(u, np.full(len(X), v)) * .9 * min(1, v / 14) + .012 * np.sin(X * 9) * v / h)], 1))
    G = np.array(G); x_, y_ = p.uv(u, 0)[0], p.uv(0, np.array(vv))[1]; f = (sg < 0) == (s > 0); M.grid(G, x_, y_, flip=f); I = G - [0, 0, sg * .024]; M.grid(I[2:], x_, y_[2:], flip=not f); M.grid([G[-1], I[-1]], x_, y_[[-1, -2]], flip=f)
    for k_, fl in ((0, f), (-1, not f)): M.grid(np.stack([G[:, k_], I[:, k_]], 1), x_[[k_, k_]], y_, flip=not fl)
def panel(s, back=True):
    M = Mesh(('Panel' if back else 'ApronLeg') + 'LR'[s > 0], 'Right Leg' if s > 0 else 'Left Leg'); X = np.linspace(-.5, .16 if back else .30, 6)
    for sg in ((-1, 1) if back else (-1,)): strip(M, P['panel'], X, s, sg, [.4, 8, 18, 30, 42, 54, 64, 72, 79.6], .085, .165)
    return M.finish(56)
def skirt(s):
    M = Mesh('Skirt' + 'LR'[s > 0], 'Right Leg' if s > 0 else 'Left Leg'); p = P['skirt']; pts = lambda o: np.array([(-.505, -.5 - o * .9), (-.3, -.5 - o), (-.08, -.5 - o * 1.05), (.15, -.5 - o), (.31, -.5 - o), (.46, -.505 - o * .85), (.505 + o * .6, -.45), (.5 + o * .8, -.2), (.5 + o * .8, .1), (.505 + o * .7, .42), (.46, .505 + o * .85), (.24, .5 + o * 1.05), (0, .5 + o * 1.1), (-.25, .5 + o * 1.05), (-.505, .5 + o * .95)]); q = pts(.06); L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; L = L / L[-1] * 174 + 1; yy = np.array([.4, 10, 22, 36, 50, 64, 78, 90, 98, 100, 107.5]); G = []
    for v in yy: o = np.interp(v, [0, 30, 70, 108], [.060, .085, .115, .150]); q = pts(o); d = q / np.linalg.norm(q, axis=1, keepdims=True); q = q + d * (.75 * (p.rel(L, np.full(len(L), v)) - MED(p)))[:, None] * min(1, v / 20) * np.clip(np.minimum(np.arange(len(L)), np.arange(len(L))[::-1]) / 2, 0, 1)[:, None]; G.append(np.stack([q[:, 0] * s, 0 * L + .99 - v / U, q[:, 1]], 1))
    G = np.array(G); X, Y = p.uv(L, 0)[0], p.uv(0, yy)[1]; M.grid(G, X, Y, flip=s > 0); d = np.stack([G[..., 0], 0 * G[..., 0], G[..., 2]], -1); IN = G - d / np.linalg.norm(d, axis=-1, keepdims=True) * .028; M.grid(IN[4:], X, Y[4:], flip=s < 0); M.grid([G[-1], IN[-1]], X, Y[[-1, -2]], flip=s > 0); return M.finish(56)
def apron():
    M = Mesh('ApronTop', 'Torso'); p = P['bib']; X = np.array([-.64, -.62, -.42, -.2, 0, .2, .42, .62, .64]); u = (.65 - X) / 1.3 * 84; vv = [.4, 3, 7, 18, 30, 44, 56, 63, 74, 87, 98, 107.6]; G = []
    for v in vv: wd = np.interp(v, [0, 55, 75, 108], [.80, .92, 1.25, 1.35]); z = .5 + .062 + .045 * np.cos(X * 1.7) + (p.rel(np.clip(u, 0, 84), np.full(len(X), v)) - MED(p)) * .9; G.append(np.stack([X * wd, 0 * X + .72 - v / U, -z], 1))
    x_, y_ = p.uv(np.clip(u, .4, 83.6), 0)[0], p.uv(0, np.array(vv))[1]; M.grid(G, x_, y_, flip=True); e = [g * [1, 1, 0] + [0, 0, -.503] for g in G]
    for k_, f in ((0, True), (-1, False)): M.grid(np.stack([[g[k_] for g in G], [g[k_] for g in e]], 1), x_[[k_, k_]], y_, flip=f)
    M.grid([e[0], G[0]], x_, y_[[1, 0]], flip=True); h = P['hang']; T = np.array([.02, .5, .97, 1.03, 1.4, 1.75, 2.25, 2.6, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5., 5.5, 5.97, 6.02]); ring = []
    for y, o in ((-.300, .004), (-.306, .055), (-.35, .070), (-.415, .070), (-.455, .055), (-.460, .004)): x, z = outline(T, 1, .5, np.where(side6(T), o, o * 2.05)); ring.append(np.stack([x, 0 * x + y, z], 1))
    uu = np.abs((T * U / 60 + 1) % 2 - 1) * 50 + 5; M.grid(np.array(ring).transpose(1, 0, 2), h.uv(np.linspace(3, 19, 6), 0)[0], h.uv(0, uu)[1], flip=True)
    for sx in (1, -1): b = np.array([(sx * .46, .70, -.565), (sx * .48, .90, -.555), (sx * .50, 1.0, -.53), (sx * .50, 1.035, -.40), (sx * .50, 1.04, 0), (sx * .50, 1.035, .40), (sx * .50, 1.0, .53), (sx * .44, .6, .565), (sx * .30, .1, .575), (sx * .20, -.33, .60)]); w = np.array([[.075, 0, 0]]); K = np.stack([b + w, b, b - w], 1); M.grid(K, h.uv(np.array([4, 11, 18.]), 0)[0], h.uv(0, np.linspace(4, 56, 10))[1], flip=True)
    pillow(M, P['knot'], A3(.08, -.38, .66), (.24, .20, .10), rot_y(180) @ rot_z(8), (4, 4), 1.); hang(M, .02, -.42, .44, .13, .655); hang(M, .16, -.42, .36, .13, .665); return M.finish(56)
def wsash():
    M = Mesh('WideSash', 'Torso'); p = P['sashw']; T = np.array([.02, .5, .97, 1.03, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]); vt = -.50; q = type('q', (), dict(w=384, h=34, S=p.S, rel=lambda s, x, y: p.rel(x / 1.5, y), uv=lambda s, x, y: p.uv(x / 1.5, y)))()
    skin(M, q, 1, .5, T, [vt - y / U for y in (.2, 3, 7, 11, 15, 19, 23, 27, 31, 33.6)], vt, lambda t, y: np.where(side6(t), .085, .135 + .04 * bul(t)), 1.2, .03, (1, 1), mid=MED(p)); pillow(M, P['knot'], A3(.56, -.76, -.655), (.29, .30, .13), rot_z(-10), (5, 5), 1.); hang(M, .50, -.82, .56, .19, .69, -1, .05); hang(M, .66, -.82, .44, .18, .71, -1, -.04); return M.finish(56)
def lleg():
    M = Mesh('LongLeg', 'Leg'); p = P['lleg']; b = lambda t, y: rnd(t, np.interp(y, [-.655, -.55, -.47, -.32, 0, .5, .85, 1.0], [.070, .078, .100, .075, .040, .036, .032, .018]), .5); skin(M, p, .5, .5, LT, [1.0 - y / U for y in (.6, 10, 22, 34, 44, 54, 64, 74, 83, 90, 95, 99, 100.5, 105.6)], 1.0, b, .60, .012, (1, 1), arc=.045, mid=MED(p)); return M.finish(70)
def feet(name, pc, start):
    M = Mesh(name, 'Leg'); p = P[pc]; t0 = .085; py = [y for y in (0, 4, 8, 12.5, 17, 22, 27, 32, 37, 42, 43.2, 51, 52.6, 57, 58.6, 64, 69.5) if y >= start]; toe = lambda j, i: j < len(py) and py[j] >= 58.5 and 1.12 < (LT[i] + LT[i + 1]) / 2 < 1.9; skin(M, p, .5, .5, LT, [t0 - y / U for y in py], t0, lambda t, y: rnd(t, .014, .6), 1.2, .008, (0, 0), skip=toe); S_ = LT[[0, 2, 3, 5, 6, 8, 10, 11, 12, 14, 16, 17, 19, 21, 22, 23]]
    for y0, y1, o in ((42.2, 47.2, .085), (50.6, 57.4, .098)): skin(M, p, .5, .5, S_, [t0 - y / U for y in (y0, y0 + .8, y1 - .8, y1)], t0, lambda t, y, o=o: rnd(t, o, .7), .5, .03, (1, 1))
    frame(M, P['metal'], A3(.605, t0 - 54.8 / U, .02), .19, .15, .034, .035, rot_y(-90)); s = P['sole']; so = lambda t, o: rnd(t, o, .55) + np.where((t % 4 > 1) & (t % 4 < 2), .135 * np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)) ** .4, 0) * (o > .02); G = []
    for y, o in ((-.884, .008), (-.890, .100), (-.904, .116), (-.950, .108), (-.957, .090), (-.992, .094), (-.997, .070)): x, z = outline(LT, .5, .5, so(LT, o)); G.append(np.stack([x, 0 * x + y, z], 1))
    M.grid(G, s.uv(LT * U, 0)[0], s.uv(0, np.array([0, .8, 2.2, 3.9, 4.4, 6.8, 7.8]))[1]); e = G[-1][:-1]; n = len(e); X, Y = s.uv(np.r_[LT[:-1] * U, 100], np.r_[np.full(n, 7.4), 7.9]); M.add(np.vstack([e, [[0, -.997, 0]]]), np.stack([X, Y], 1), [((i + 1) % n, i, n) for i in range(n)]); return M.finish(52)
B4 = dict(OpenCoat=(lambda: shell('OpenCoat', 'open', (1.62, 2.38), (1.24, 1.03, .585, .74, 128), [0, 5, 12, 20.5, 24.5, 34, 45, 56, 68, 80, 90, 92.5, 99.5], 1.25), 'w'), LapelVest=(lambda: shell('LapelVest', 'lapel', None, (1.15, 1.02, .59, .71, 150), [0, 5, 12, 22, 24.5, 34, 45, 56, 68, 80, 90, 98, 99.5, 107.5], 1.25), 'w'), HighCoat=(lambda: shell('HighCoat', 'high', None, (1.44, 1.19, .60, .76, 170), [0, 5, 11, 18, 24.5, 32, 39, 50, 62, 76, 90, 104, 105.5, 111.5], 1.1), 'w'),
    HalfWrap=(onesh, 'k'), Shawl=(shawl, 'k'), Hood=(hood, 'k'), PanelR=(lambda: panel(1), 'k'), PanelL=(lambda: panel(-1), 'k'), SkirtR=(lambda: skirt(1), 'k'), SkirtL=(lambda: skirt(-1), 'k'), ApronTop=(apron, 'k'), ApronLegR=(lambda: panel(1, False), 'k'), ApronLegL=(lambda: panel(-1, False), 'k'), WideSash=(wsash, 'k'), LongLeg=(lleg, 'l'), ShinTape=(lambda: feet('ShinTape', 'shin', 0), 'l'), Sandal=(lambda: feet('Sandal', 'sock', 32), 'l'))
if __name__ == '__main__':
    which = [a for a in sys.argv[1:] if a in SETS] or ([] if 'geo' in sys.argv else list(SETS)); hq.PAINT.clear()
    for k, (w, h) in SETS.items(): PAINT[k] = k in which; ST[k] = Set(k, w, h); None if PAINT[k] else ST[k].load()
    paint_w(); W_P = {k: P[k] for k in ('collar', 'collarin', 'should')}; paint_k(); K_P = {k: P[k] for k in ('should', 'hang', 'knot')}; paint_l(); [ST[k].save() for k in which if SC == 1]; ms = {}
    for n, (f, s) in B4.items(): P.update(W_P if s == 'w' else K_P); ms[n] = f()
    print({k: len(m.F) for k, m in ms.items()}, flush=True)
    from preview import render, body, head_mesh; sk = A3(.80, .62, .49); NV, CH, BR = '#4a5468', '#4c4c50', '#6b5d4c'
    W = [('wanderer', dict(OpenCoat='#4a474c', WideSash='#5a4a3c', LongLeg=CH, Sandal='#4a4a4a')), ('fighter_stone', dict(LapelVest='#7d6656', LongLeg=NV, Sandal='#4a4a4a')), ('fighter_mist', dict(HighCoat='#6d86a0', LongLeg=CH, ShinTape='#50545c')), ('fighter_storm', dict(HalfWrap='#8a919c', ShinTape='#3c3e46')), ('fighter_sand', dict(Shawl='#b09a78', PanelR='#8a7455', PanelL='#8a7455')), ('fighter_leaf', dict(Hood='#5a6650', ShinTape='#50584c')), ('villager_a', dict(ApronTop='#8a9098', ApronLegR='#8a9098', ApronLegL='#8a9098', LongLeg=BR, Sandal='#8a8478')), ('villager_b', dict(LapelVest='#8d7f92', SkirtR='#6e6274', SkirtL='#6e6274', WideSash='#a08c68'))]
    im = Image.new('RGB', (len(W) * 300, 2 * 560))
    for i, (o, w) in enumerate(W):
        S, PT = (np.asarray(Image.open(f'{R}/templates/{o}_{q}.png').convert('RGBA')) for q in ('shirt', 'pants')); q = body(S, PT, sk) + head_mesh(sk); t = []
        for n, col in w.items():
            m = ms[n]; tx = np.dstack([ST[B4[n][1]].view(col), np.ones(ST[B4[n][1]].T.shape)]); v, N, uv, f, _, l = m.preview(tx)
            if l == 'Leg': d = rot_y(180 if n == 'LongLeg' else 0).T; t += [(v, N, uv, f, tx, 'Right Leg'), (v @ d, N @ d, uv, f, tx, 'Left Leg')]
            else: t.append((v, N, uv, f, tx, l))
        for j, a in enumerate((22, 200)): im.paste(render(q, yaw=a, pitch=5, size=(300, 560), tris=t), (i * 300, j * 560))
    im.save(R + '/checks/hq4.jpg', quality=92)
    if 'glb' in sys.argv:
        for k in SETS: glb([m for x, m in ms.items() if B4[x][1] == k], f'{R}/models/hq_{k}.glb', atlas=np.array(SETS[k], float))
        import json; json.dump({x: dict(center=m.center.tolist(), size=(m.hi - m.lo).tolist(), limb=m.limb, set=B4[x][1], tris=len(m.F)) for x, m in ms.items()}, open(R + '/models/hq4_parts.json', 'w'))