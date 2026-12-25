"""Leaf 42 in HD (42-hd.png): scout with half cape, chunin. Sheets: c42 (cape, ribbed high neck), l42 (shorts, leggings, belt, tall boots, bandage). Toes = l4.
Parts: HalfCape (torso), CapeArmL (goes with the left arm), RibTank; CuffShortR/L, CuffHip, CalfLegR/L, ScoutBelt, HighBootR/L, ForeWrapR. Drawn: leaf42_shirt, leaf42_pants.
The cape is one painting: u = 0 front edge, 64 where the arm starts, 128 / 192 outer corners of the arm, 256 end of the arm, 320 middle of the back. Both parts read shape and painting at the same place, so nothing steps at the shoulder. Made for the right side, then mirrored."""
from hd import *
S, B, K42 = 'c42', 'l42', 5.9; TRM = '#8b8461'
TOP, YH = 1.06, -.36
VY = lambda y: (TOP - np.asarray(y, float)) * 64
_sm = lambda U_, V_: (lambda u: (lambda i, u: (lambda f: lerp(np.take(V_, i), np.take(V_, i + 1), f * f * (3 - 2 * f)))((u - np.take(U_, i)) / (np.take(U_, i + 1) - np.take(U_, i))))(np.clip(np.searchsorted(U_, np.asarray(u, float), 'right') - 1, 0, len(U_) - 2), np.clip(np.asarray(u, float), U_[0], U_[-1])))
hem_ = _sm([0, 34, 60, 84, 112, 136, 164, 196, 226, 246, 270, 298, 320], [-.055, -.01, .035, -.02, -.075, -.03, .01, -.055, -.005, -.06, .02, -.045, -.02])          # wave of the lower edge
xe = lambda y: float(np.interp(-np.mean(y), [-1.06, -.5, .5], [.175, .215, .285]))          # front edge
FOLDS = [(20, 24, .025, 8), (50, 44, .070, 9), (72, 88, .125, 8), (98, 118, .070, 8), (142, 146, .060, 9), (170, 178, .055, 9), (206, 204, .070, 9), (246, 236, .120, 8), (268, 276, .060, 9), (300, 304, .040, 9)]          # u high up, u at the hem, how far it stands out, width
PT = ([-.5, 0., .35, .80, 1.0, 1.06], [.245, .222, .222, .180, .120, .105]); PB = ([-.5, 0., .35, .80, 1.0, 1.06], [.215, .165, .150, .140, .120, .105]); PA = ([-.5, -.3, .1, .5, .85, 1.0, 1.06], [.330, .300, .195, .125, .082, .048, .040])
def capO(u, y):
    """distance from the box, everywhere on the cape"""
    u = np.asarray(u, float); y = np.mean(y); a = np.interp(y, *PA); mf, mb = sstep(56, 104, u), sstep(264, 216, u); o = lerp(np.interp(y, *PT), a, mf) * (u < 160) + lerp(np.interp(y, *PB), a, mb) * (u >= 160); s = float(S01((.66 - y) / 1.0)) ** 1.15
    f = sum(k * np.exp(-((u - lerp(a0, a1, S01((.7 - y) / 1.05))) / w) ** 2) for a0, a1, k, w in FOLDS) - .034; c = np.exp(-((u - 128) / 7) ** 2) + np.exp(-((u - 192) / 7) ** 2); return (o + s * f) * (1 - .24 * c)
def cape_paint():
    A, c = pnt('cape', S, 40, 14, 322, 99, K42, 4201, smooth=2.4); c.ripple(.35, 10, 6); vh = VY(YH + hem_(c.x)); r = np.random.default_rng(42)
    for a0, a1, k, w in FOLDS:          # painted folds follow the shape
        for d in (1, -1): x0, x1 = a0 + d * 5, a1 + d * 8; c.fold((x0, VY(.80) + r.uniform(-7, 7)), (x1, 97), bend=.03 * d, w=2.6, amp=14 * k * r.uniform(1.3, 2.0), taper=(.0, .42))
    for a0, a1, w in ((76, 92, 11), (52, 48, 7), (100, 121, 8), (148, 151, 8), (176, 182, 7), (201, 198, 8), (241, 229, 12), (272, 281, 8)):          # crisp shadow beside the big folds, as drawn
        d = np.sign(a1 - a0) or 1; m = c.poly([(a0, VY(.50)), (lerp(a0, a1, .55) + 1, VY(.08)), (a1 + 1, 100), (a1 + d * w, 100), (lerp(a0, a1, .55) + d * w * .55, VY(.05))], .35); c.shade(m, .74)
    for x, y, x1, y1, a in ((120, 14, 116, 38, 1.2), (200, 14, 204, 40, 1.2)): crease(c, x, y, x1, y1, a, 2.5, .10)
    e = c.x - 64 * np.interp(-(TOP - c.y / 64), [-1.06, -.5, .5], [.175, .215, .285]); m = sstep(8.8, 8.4, e); c.layer(m, CLO, 1.0, keep=.6, shadow=.75, sr=2.); c.hem(m, 1.1, .6); c.D *= 1 - .42 * np.exp(-((e - 8.9) / .45) ** 2)          # button band
    line = lambda d, q0, w=.34, dep=.38: (lambda g, z: (setattr(c, 'H', c.H + dep * g - .20 * z), setattr(c, 'D', c.D * (1 - .20 * z * (1 - g)) * (1 + .26 * g))))(np.exp(-(d / w) ** 2) * sstep(.36, .28, np.abs(q0 / 3.9 % 1 - .5)), np.exp(-(d / .85) ** 2))
    h = vh - c.y; m = sstep(6.4, 6.0, h); c.layer(m, CLO, 1.0, keep=.6, shadow=.65, sr=1.9); c.D *= 1 - .42 * np.exp(-((h - 6.5) / .45) ** 2)          # turned hem
    line(h - 5.0, c.x); line(e - 7.2, c.y); line(e - 3.4, c.y); q = np.maximum(sstep(1.35, 1.0, h), sstep(1.35, 1.0, e)); c.layer(q, TRM, .8, tint=0, shadow=.5, sr=1.2); c.D *= 1 - .4 * np.exp(-((np.minimum(h, e) - 1.4) / .35) ** 2)
    m = sstep(.4, -.4, np.abs(c.x - 319.2) - 2.2); c.D *= 1 - .3 * np.exp(-((c.x - 316) / .5) ** 2); fine(A, 1.06, .92, celshade=.38)
def paint_c42():
    cape_paint(); J, c = split('tank', S, [(18, 640), (700, 640), (1382, 640)], 384, 112, 5.1, 4202, 2.4); c.ripple(.25, 10, 7); v = lambda y: (1.02 - y) * 64
    for q in ((68, 52, 96, 62, 1.2, 2.5), (72, 44, 100, 50, 1.3, 2.4), (188, 52, 160, 62, 1.2, 2.5), (184, 44, 156, 50, 1.3, 2.4), (70, 82, 98, 76, 1.5, 2.4), (74, 98, 108, 92, 1.4, 2.4), (186, 86, 156, 79, 1.5, 2.4), (182, 100, 150, 95, 1.4, 2.4), (262, 40, 292, 58, 1.6, 2.5), (378, 40, 348, 58, 1.6, 2.5), (262, 86, 300, 78, 1.6, 2.4), (380, 92, 338, 84, 1.6, 2.4), (300, 70, 330, 66, 1.2, 2.4)): crease(c, *q)
    n = 384 / 90; q = (c.x / n) % 1; g = np.exp(-((np.minimum(q, 1 - q)) / .13) ** 2); c.H += .55 * np.sin(np.pi * q) ** .7 - .35 * g; c.D *= 1 - .36 * g
    b = np.exp(-((c.y - v(.20) - 3 * np.cos((c.x - 128) / 26 * np.pi) * (np.abs(c.x - 128) < 56)) / 5.0) ** 2) * sstep(60, 40, np.abs(c.x - 128)); c.D *= 1 - .20 * b          # shade under the chest
    for x, d in ((64, 1), (192, -1), (256, 1), (384, -1)): z = c.poly([(x - 1 * d, -4), (x + 5.5 * d, -4), (x + 5.5 * d, 26), (x + 3.5 * d, 38), (x - 1 * d, 46)], .2); c.layer(z, CLO, .7, keep=.55, shadow=.55); c.hem(z, 1., .6); stitches(c, [(x + 4 * d, 0), (x + 4 * d, 26), (x + 2 * d, 37)], (0,))
    y = v(-.60); m = c.rect(-9, y, 393, 130); c.layer(m, CLO, .8, keep=.8, shadow=.55, sr=1.7); ink(c, [(-2, y), (386, y)], .5, .45); stitches(c, [(-2, y), (386, y)], (1.6,)); [seamline(c, [(x, 0), (x, 112)], (), .5, .6, .35) for x in (32, 224)]; fine(J, 1.05, .92, twill=0)
    C, c = pnt('cstand', S, 18, 1262, 170, 21, 5.6, 4203, smooth=1.8); c.ripple(.35, 3, 6); c.H += .9 * np.sin(np.pi * S01(c.y / 21)); [crease(c, x, 18, x + d, 7, 1.0, 2.2) for x, d in ((40, 6), (80, -7), (118, 7))]; m = c.rect(-5, -3, 175, 1.5); c.layer(m, TRM, .8, tint=0, shadow=.5); stitches(c, [(-2, 4.6), (172, 4.6)], (0,)); stitches(c, [(-2, 17.6), (172, 17.6)], (0,)); fine(C, 1.06, .90, celshade=.2)
    N, c = pnt('nek', S, 1000, 1262, 128, 16, 5.2, 4204, smooth=1.6); q = (c.x / 4.27) % 1; g = np.exp(-((np.minimum(q, 1 - q)) / .14) ** 2); c.H += .5 * np.sin(np.pi * q) ** .7 - .3 * g; c.D *= 1 - .34 * g; c.H += 1.0 * np.sin(np.pi * S01(c.y / 16)) ** .6; fine(N, 1.06, .84, twill=0)
    D, c = pnt('should', S, 18, 1420, 42, 60, 6.0, 4205, smooth=2); q = (c.x / 4.2) % 1; g = np.exp(-((np.minimum(q, 1 - q)) / .13) ** 2); c.H += .4 * np.sin(np.pi * q) ** .7 - .3 * g; c.D *= 1 - .34 * g; fine(D, 1.05, 1.05, twill=0)
    D, c = pnt('ctop', S, 310, 1420, 42, 70, 6.0, 4206, smooth=2.2); c.ripple(.35, 8, 6); fine(D, 1.06, 1.06)
    L, c = pnt('clin', S, 640, 1420, 60, 60, 4, 4207, smooth=2., col='#a9a9a2'); c.ripple(.4, 5, 5); fine(L, .95, .62, twill=.02, dirt=0)
    Q = P['stud'] = Piece(S, 940, 1420, 20, 20, 5, 4208, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), '#55565a', 0, tint=0, metal=1); Q.done(dirt=.05, wear=.45, rough=.45, pad=10); lining(S, 1100, 1420, 4209, '#6b6b6e')
YS = [1.03, .97, .86, .72, .56, .38, .20, .03, -.12, -.24, -.325, YH]
CAPH = ([0, .4, .78, .94, 1], [1.084, 1.084, 1.080, 1.068, 1.03])
def clean_wall(M, x, z_, ys, yb, sg, cap=None):
    """closes the cape between body and arm; sg = the way it looks along x"""
    p = P['clin']; zz = np.array([1, .94, .78, .4, -.4, -.78, -.94, -1.]); G = np.array([[(x(y) if abs(k) < .99 else (.982 if sg > 0 else -.482), yb(y, k), k * (z_(y, k) - .010)) for k in zz] for y in ys]); G = G if cap is None else np.concatenate([[[(cap, np.interp(abs(k), *CAPH), k * z_(ys[0], k)) for k in zz]], G]); face(M, G, p.uv(30 + zz * 26, 0)[0], p.uv(0, np.linspace(2, 56, len(G)))[1], (sg, 0, 0))
yb_ = lambda u: (lambda y: y + hem_(u) * float(S01((.30 - y) / .6)))
# acc42 2026-12-25: the shoulder. The body part runs on over the arm (flap, x 1 to 1.33) and ends softly under the arm's cloth; the arm part ends in a closed round shoulder that sits inside the body part and shows when the arm swings away
FS = [0, .07, .14, .23, .33]; feps = lambda s: np.interp(s, FS, [0, 0, 0, -.003, -.050]); aeps = lambda s: np.interp(s, FS, [-.026, -.026, -.023, -.012, 0])          # s = distance outwards from the joint
def flap(M):
    p, l = P['cape'], P['clin']; md = MED(p); n = len(YS); S_ = np.array(FS); E = feps(S_); X = 1 + S_
    for sg, U_ in ((-1, X * 64), (1, 320 - X * 64)):
        G, I, Y = [], [], []
        for y in YS: yy = y + hem_(U_) * float(S01((.30 - y) / .6)); v = (TOP - yy) * U; o = np.maximum(capO(U_, y) + .8 * (p.rel(U_, v) - md) + E, .012); G.append(np.stack([X, yy, sg * (.5 + o)], 1)); I.append(np.stack([X, yy, sg * (.5 + np.maximum(o - .035, .01))], 1)); Y.append(p.uv(U_, v)[1])
        G, I, Y = map(np.array, (G, I, Y)); ux = p.uv(U_, 0)[0]; face(M, G, ux, Y, (0, 0, sg)); face(M, I, l.uv(4 + S_ * 60, 0)[0], l.uv(0, np.linspace(3, 57, n))[1], (0, 0, -sg)); face(M, [G[-1], I[-1]], ux, np.array([Y[-1], Y[-1] - 3 * p.c.k]), (0, -1, 0)); face(M, np.stack([G[:, -1], I[:, -1]], 1), np.stack([ux[-1:], ux[-1:] - 2 * p.c.k], 1) * np.ones((n, 1)), Y[:, [-1, -1]], (1, 0, 0))
    q = P['ctop']; K = np.array([-1, -.94, -.78, -.4, 0, .4, .78, .94, 1.]); H = np.interp(np.abs(K), *CAPH)
    Z = np.array([[(x, h + e - .045 * (abs(k) == 1), k * (.5 - .012 * (abs(k) == 1) + e + float(capO(np.array([x * 64 if k < 0 else 320 - x * 64]), 1.03)[0]))) for x, e in zip(X, E)] for k, h in zip(K, H)]); ux, uy = q.uv(2 + (Z[..., 0] - .36) * 40, 35 + Z[..., 2] * 52); face(M, Z, ux, uy, (0, 1, 0)); L = Z - [0, .035, 0]; face(M, L, *l.uv(30 + L[..., 2] * 38, 6 + (L[..., 0] - 1) * 60), (0, -1, 0)); face(M, np.stack([Z[:, -1], L[:, -1]], 1), ux[:, [-1, -1]], uy[:, [-1, -1]], (1, 0, 0))
def bodyball(M):
    """the same round shoulder on the body part: sits inside the arm, shows when a clip pulls the whole arm away from the body"""
    Y = YS[::-1]; f = lambda u, sg: np.array([(0, y + hem_(np.array([u]))[0] * float(S01((.30 - y) / .6)) + .02, sg * (.44 + float(capO(np.array([u]), y)[0]))) for y in Y] + [(0, np.interp(k, *CAPH) - .055, sg * k * (.44 + float(capO(np.array([u]), 1.03)[0]))) for k in (.94, .78, .4, 0)]); ballend(M, None, None, .48, f(64., -1), f(256., 1), .60, -1.035, -1)
def ballend(M, G, z, d=.60, F=None, B_=None, rad=.69, x0=.5, sd=1):
    """round closed shoulder on the inside of the arm part; the loop at the joint shrinks towards the turning point (y .5)"""
    p, l = P['cape'], P['clin']; F, B_ = (np.concatenate([G[::-1, i], z[1:, i]]) for i in (-1, 0)) if F is None else (F, B_); A = np.radians([0, 14, 32, 52, 72, 89]); c0 = A3(0, .5, 0)
    rnd_ = lambda V: V * (rad / np.linalg.norm(V, axis=-1, keepdims=True)); ring_ = lambda Q, a: (lambda V: lerp(V, rnd_(V), np.sin(a) ** .8))((Q - c0) * [0, 1, 1]) * np.cos(a) + c0 - [x0 + sd * d * np.sin(a), 0, 0]          # from the shape of the cape to a round ball
    for Q, u0, sg in ((F, 64, -1), (B_, 256, 1)): R_ = np.array([ring_(Q, a) for a in A]); u = u0 + sg * np.sin(A) * 30; X = np.repeat(p.uv(u, 0)[0][:, None], len(Q), 1); Y = p.uv(0, np.minimum(np.clip((TOP - Q[:, 1]) * U, 1, 97)[None], lerp(97, 80, S01(np.sin(A) * 5))[:, None]))[1]; face(M, R_, X, Y, (-sd, 0, 0))
    k = np.linspace(0, 1, 5); H = np.array([ring_(np.array([lerp(F[0], B_[0], q) for q in k]), a) for a in A]); t = P['ctop']; face(M, H, *t.uv(4 + np.repeat(np.sin(A)[:, None], 5, 1) * 30, 35 + H[..., 2] * 38), (0, -1, 0))
def halfcape(M):
    p = P['cape']; uf_, ub_ = (lambda t: (8 - np.asarray(t, float)) * 64), (lambda t: 320 - (np.asarray(t, float) - 5) * 64); md = neckmod(1.0, 1.0)
    kw = dict(top=TOP, gain=.8, th=.035, line=9, lp=P['clin'], tuck=(1, 0), med=MED(p), mod=md); yf = lambda f: (lambda t, y: y + hem_(f(t)) * float(S01((.30 - y) / .6)))
    wp = lambda T, y: 7 + (T - 7) * (1 - xe(y)); sheet(M, p, 1, .5, 7 + np.array([0, .08, .17, .27, .38, .50, .62, .74, .86, .96, 1.]), YS, lambda t, y: capO(uf_(t), y), warp=wp, yf=yf(uf_), uf=uf_, ends=(0, 1), **kw)
    sheet(M, p, 1, .5, 5 + np.array([0, .08, .17, .27, .38, .5, .62, .72, .81, .90, .9999]), YS, lambda t, y: capO(ub_(t), y), yf=yf(ub_), uf=ub_, ends=(1, 0), **kw)
    bodyball(M); flap(M)
    X = np.array([.36, .50, .68, .86, 1.0]); K = np.array([-1, -.94, -.78, -.4, 0, .4, .78, .94, 1.]); H = np.interp(np.abs(K), *CAPH); q = P['ctop']
    G = np.array([[(x, h + .035 * S01((1 - x) / .6) * (abs(k) < 1) - (.045 if abs(k) == 1 else 0), k * (.5 - .012 * (abs(k) == 1) + float(capO(np.array([x * 64 if k < 0 else 320 - x * 64]), 1.03)[0]))) for x in X] for k, h in zip(K, H)]); face(M, G, *q.uv(2 + (G[..., 0] - .36) * 60, 35 + G[..., 2] * 52), (0, 1, 0)); capcollar(M)
    for y, x in ((.835, xe(.835) + .062),): dome(M, P['stud'], A3(x, y, -(.5 + float(capO(np.array([x * 64]), y)[0]) + .012)), .042, .030, (0, .1, -1))
def capcollar(M, n=17):
    """raised collar round one side of the neck: from the middle of the back to the front edge"""
    c, i = P['cstand'], P['clin']; ph = np.radians(np.linspace(-1, 165.5, n)); f = (1 - np.cos(ph)) / 2; top = lerp(1.335, 1.225, f ** 1.3); base = lerp(1.0, .945, f ** 2); q = np.array([0, .06, .30, .65, 1.]); cu = np.linspace(2, 168, n)
    R = lambda k, d, dy=0: np.stack([np.sin(ph) * (lerp(.725, .665, k) - d), lerp(top + dy, base, k), np.cos(ph) * (lerp(.700, .655, k) - d)], 1); rl = lambda k: (c.rel(cu, np.full(n, k * 21)) - MED(c)) * .7
    O = [R(k, -rl(k)) for k in q]; I = [R(k, .045) for k in q]; X = c.uv(cu, 0)[0]; Y = c.uv(0, .4 + q * 20)[1]; face(M, O, X, Y, 'c'); face(M, [O[0], R(0, .022, .014), I[0]], X, c.uv(0, np.array([.4, 1.2, 2.]))[1], (0, 1, 0)); G = np.array(I); m = G.mean((0, 1)); M.grid(G, i.uv(2 + np.linspace(0, 56, n), 0)[0], i.uv(0, 2 + q * 30)[1], flip=True)
    for a, d in ((0, -1), (-1, 1)): face(M, np.stack([[o[a] for o in O], [j[a] for j in I]], 1), c.uv(np.array([2., 4.6]) if a == 0 else np.array([168., 165.4]), 0)[0], Y, A3(np.cos(ph[a]) * d, 0, -np.sin(ph[a]) * d))
    for y in (1.145, 1.03): k = (lerp(1.225, .945, .5) - y) / .28 + .5; a = np.radians(159.5); r = lerp(.725, .665, k), lerp(.700, .655, k); nr = A3(np.sin(a), 0, np.cos(a)); dome(M, P['stud'], A3(np.sin(a) * r[0], y, np.cos(a) * r[1]) + nr * .010, .042, .030, nr)
def capearm(M):
    p = P['cape']; uf_ = lambda t: 192 - np.asarray(t, float) * 64; ys = [1.03] + YS[1:]; T = np.array([-.9999, -.90, -.80, -.70, -.58, -.45, -.33, -.21, -.10, -.02, .02, .10, .22, .36, .5, .64, .78, .90, .98, 1.02, 1.10, 1.20, 1.32, 1.44, 1.56, 1.67, 1.77, 1.86, 1.93, 1.9999])
    G = sheet(M, p, .5, .5, T, ys, lambda t, y: capO(uf_(t), y) + aeps(np.minimum(np.abs(uf_(t) - 64), np.abs(256 - uf_(t))) / 64), TOP, gain=.8, th=.035, line=9, lp=P['clin'], med=MED(p), yf=lambda t, y: y + hem_(uf_(t)) * float(S01((.30 - y) / .6)), uf=uf_)
    e = G[0]; mid_ = A3(-.02, 0, 0); r = lambda k, h: (e - mid_) * [k, 1, k] + mid_ + [0, h, 0]; fix = lambda Q: np.where((np.arange(3) == 0) & np.isin(np.arange(len(Q)), (0, len(Q) - 1))[:, None], -.5, np.where(np.arange(3) == 0, np.maximum(Q, -.5), Q)); q = P['ctop']; z = np.array([e, fix(r(.94, .038)), fix(r(.78, .050)), fix(r(.4, .054)), fix((e - mid_) * [0, 1, 0] + mid_ + [0, .054, 0])]); z[1:, [0, -1], 1] -= .026
    face(M, z, *q.uv(21 + z[..., 0] * 30, 35 + z[..., 2] * 46), (0, 1, 0)); ballend(M, G, z)
TKP = [(1.02, .070, .070), (.72, .112, .085), (.40, .146, .088), (.18, .118, .078), (-.18, .078, .062), (-.45, .092, .088), (-.66, .118, .118), (-.70, .112, .112)]
def ribtank():
    M = Mesh('RibTank', 'Torso'); p = P['tank']; full = surf(TKP, .040); bs = arm_side(full); ys = [1.02, .92, .80, .66, .52, .40, .28, .14, -.04, -.22, -.40, -.56, -.66, -.70]; kw = dict(top=1.02, gain=.8, th=.035, line=2, tuck=(1, 0), mod=neckmod(1., .985)); L = [4 - x for x in RT[:1:-1]] + [3.5, 3.97, 4.0]; L[0] = 2.0001
    for T in (RT, L, [4.0] + BT): sheet(M, p, 1, .5, T, ys, bs, **kw)
    tops(M, x0=.36, x1=1.010, lift=-.014, z=.562); q = P['nek']; n = 25; a = np.linspace(0, 2 * np.pi, n); u = 1 + np.abs((np.linspace(0, 6, n) + 1) % 2 - 1) * 126; R = lambda y, rx, rz: np.stack([np.sin(a) * rx, 0 * a + y, np.cos(a) * rz], 1)
    G = [R(1.08, .570, .555), R(1.135, .600, .585), R(1.150, .630, .614), R(1.120, .650, .632), R(1.02, .640, .622), R(.955, .625, .608), R(.915, .600, .590)]; X = q.uv(u, 0)[0]; face(M, G[2:], X, q.uv(0, np.array([1., 3, 8, 13, 15.5]))[1], 'c'); face(M, G[:3], X, q.uv(0, np.array([6., 3, 1]))[1], (0, 1, 0)); return M.finish(56)
def half_cape():
    M = Mesh('HalfCape', 'Torso'); halfcape(M); return mirror(M, 'HalfCape', 'Torso').finish(56)
BC = dict(HalfCape=(half_cape, S), CapeArmL=two(S, 'CapeArm', 'Arm', capearm, cr=56)['CapeArmL'], RibTank=(ribtank, S))
def shirt42(t, l):
    """navy ribbed top without sleeves"""
    m = t.rect(-9, -9, 400, 124); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m); q = (t.x / 4.27) % 1; g = np.exp(-((q - .5) / .18) ** 2) * m; t.H -= .5 * g; t.D *= 1 - .28 * g
# ---------------------------------------------------------------- shorts, leggings, belt, boots, bandage
import leaf_5hd as L5
def paint_l42():
    A, c = split('sho', B, [(18, 8), (1042, 8)], 256, 43, 7.6, 4301, 2.5); c.ripple(.35, 10, 5)
    for u, w, d, q in ((124, 9, -20, 6), (194, 34, 18, -3), (194, 5, 12, 3), (86, 26, 14, 5), (228, 36, -14, 2), (150, 24, 14, 8), (20, 22, 16, 6)): crease(c, u, w, u + d, w + q, 1.25, 2.3, .08)
    seamline(c, [(160, -2), (160, 45)], (1.6,)); seamline(c, [(32, -2), (32, 45)], (1.6, 3.1)); e = [(98, -4), (95, 3), (88, 9), (76, 12.5), (63, 13.5), (31, 14)]; q = c.poly(e + [(31, -4)], .2); c.layer(1 - q, CLO, .9, keep=1, shadow=.75, sr=1.9); ink(c, e, .6, .6); stitches(c, e, (-1.5, -2.8))          # front pocket
    k = [(203, 5), (245, 5), (245, 25), (224, 32), (203, 25)]; panel(c, k, 1.5, (1.5, 2.9), shadow=.8); ink(c, [(203, 9.2), (245, 9.2)], .45, .5); [c.shade(sstep(1.1, .6, np.hypot(c.x - x, c.y - 6)), .5) for x in (204.6, 243.4)]          # back pocket
    y = 31.5; m = c.rect(-9, y, 270, 60); c.layer(m, CLO, 1.5, keep=.35, shadow=.85, sr=2.2); c.hem(m, 1.4, .9); ink(c, [(-2, y), (258, y)], .65, .6); stitches(c, [(-2, y), (258, y)], (1.6,)); [ink(c, [(x, y), (x, 43)], .5, .5) for x in (32, 160)]; fine(A, 1.05, .95)
    X, c = pnt('chp', B, 18, 372, 256, 28, 7.6, 4302, True, 2.2); c.ripple(.35, 9, 6); xs = 256 / 384; m = c.rect(-9, -3, 270, 13); c.layer(m, CLO, 1.2, keep=.6, shadow=.7); c.hem(m, 1.1, .6); ink(c, [(-2, 13), (258, 13)], .5, .5); stitches(c, [(-2, 13), (258, 13)], (-1.6,)); seamline(c, [(128 * xs, 13), (128 * xs, 30)], (1.6,)); stitches(c, [(140 * xs, 13), (140 * xs, 30)], (0,)); seamline(c, [(320 * xs, 13), (320 * xs, 30)], (1.6,))
    for d in (1, -1): seamline(c, [((128 + 30 * d) * xs, 13), ((128 + 30 * d) * xs, 30)], (1.5, 2.9)); seamline(c, [(320 * xs, 21), ((320 + 62 * d) * xs, 15)], (1.6,)); crease(c, (128 + 4 * d) * xs, 27, (128 + 24 * d) * xs, 18, 1.4, 2.2)
    fine(X, 1.04, .98)
    H, c = pnt('sha', B, 18, 622, 256, 30, 7.6, 4303, True, 1.9); c.ripple(.3, 6, 7); [seamline(c, [(x, -2), (x, 32)], (1.5, -1.5), .5, .8, .45) for x in (96, 32, 224)]
    for x, y, x1, y1, a in ((58, 21, 92, 17, 2.1), (68, 26, 104, 23, 2.0), (134, 21, 100, 18, 2.0), (126, 27, 96, 25, 1.7), (20, 20, 48, 17, 1.8), (10, 26, 44, 24, 1.8), (196, 20, 222, 17, 1.9), (252, 21, 226, 18, 1.9), (200, 26, 236, 24, 1.8), (150, 20, 184, 23, 1.6), (74, 13, 88, 10, 1.1), (206, 13, 220, 10, 1.1)): crease(c, x, y, x1, y1, a, 2.1, .16)
    m = c.rect(-9, -3, 270, 4.6); c.layer(m, CLO, 1.1, keep=.5, shadow=.65); c.hem(m, 1., .6); ink(c, [(-2, 4.6), (258, 4.6)], .5, .5); stitches(c, [(-2, 3.0), (258, 3.0)], (0,)); fine(H, 1.06, .90, twill=.012, rough=.72)
    shoe_paint(B, 18, 880, 4304); tread(B, 18, 1746, 4309, 2.6)
    G, c = pnt('lgg', B, 18, 1350, 128, 54, 6.9, 4305, smooth=1.9); c.ripple(.25, 6, 9)
    for x, y, x1, y1, a in ((66, 34, 92, 31, 1.5), (70, 38, 98, 40, 1.3), (30, 35, 52, 32, 1.3), (22, 40, 48, 42, 1.2), (74, 20, 100, 15, 1.0), (16, 18, 40, 14, 1.0), (84, 46, 104, 44, .9)): crease(c, x, y, x1, y1, a, 2.3, .14)
    [seamline(c, [(x, -2), (x, 56)], (1.5,), .5, .7, .5) for x in (64, 20)]; y = 46.6; m = c.rect(-9, y, 140, 70); c.layer(m, CLO, .8, keep=.7, shadow=.55); ink(c, [(-2, y), (130, y)], .5, .5); stitches(c, [(-2, y), (130, y)], (1.5,)); fine(G, 1.08, .92, twill=.012, rough=.8)
    W, c = pnt('bdg', B, 960, 1350, 128, 46, 7.4, 4306, False, 1.0, BONE, 0); bandage(c, 8, 11, 4.6); q = np.random.default_rng(8)
    for y in (0.6, 45.2): [ink(c, [(x, y - 1.2), (x + q.uniform(-.5, .5), y + 1.4)], .22, .4) for x in np.arange(1, 128, 1.7)]
    clean(W, 1.0, .94, dirt=.12, rough=.9, pad=14)
    Q, c = pnt('blt', B, 960, 1722, 128, 12, 7.4, 4307, False, 1.1, '#d8d4d0'); L5.leatherish(c, 2); c.hem(c.rect(-5, .5, 140, 11.5), 1.1, .8); [stitches(c, [(0, y), (128, y)], (0,)) for y in (1.8, 10.2)]; [c.shade(sstep(.9, .6, np.hypot(c.x - x, c.y - 6)), .2) for x in np.arange(16, 48, 6.5)]; fine(Q, 1.05, .95, twill=0, rough=.55, wear=1., dirt=.08)
    L5.metal(B, 300, 1760, 4308, '#a7a7a8'); Q, c = pnt('lop', B, 480, 1760, 8, 16, 9, 4310, smooth=1.); c.ripple(.2, 5, 5); [stitches(c, [(x, 0), (x, 16)], (0,)) for x in (1.6, 6.4)]; fine(Q, 1.05, 1.0, twill=0); lining(B, 640, 1760, 4311, '#8a8a88')
def cuffshort(M):
    f = limb_off([(1.0, .024), (.972, .028), (.945, .048), (.80, .062), (.53, .088), (.515, .106), (.42, .112), (.375, .100)], .55); G = limb2(M, P['sho'], LT2, [1.0, .972, .945, .80, .68, .58, .524, .510, .46, .39, .375], f, 1.0, gain=lambda y: .95 * float(S01((1.0 - y) / .16)), line=4, lp=P['lin'], th=.04, kv=1.03); capring(M, P['sho'], G[0])
def cuffhip():
    M = Mesh('CuffHip', 'Torso'); p = P['chp']; T = [.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]; G = sheet(M, p, 1, .5, T, [-.60, -.612, -.80, -.90, -1.0, -1.022], lambda t, y: 0 * t + .036, -.60, gain=lambda y: .5 * float(S01((y + 1.0) / .12)), tuck=(1, 0), ku=p.w / 384); e = G[-1]; flat(M, [e, e * [.5, 1, .5] - [0, .006, 0], e * [.02, 1, .02] - [0, .008, 0]], p, (0, -1, 0))
    for x, z in ((.56, -1), (-.56, -1), (.56, 1), (-.56, 1), (0, 1)): pillow(M, P['lop'], A3(x, -.765, z * .60), (.095, .235, .058), np.eye(3) if z < 0 else rot_y(180), (3, 3), .3, edge=.8)
    return M.finish(56)
def calfleg(M):
    q = Half(P['lgg']); sheet(M, q, .5, .5, LQ, [.62, .50, .36, .22, .10, .02, -.05, -.105, -.112, -.145, -.165], limb_off([(.62, .030), (.36, .034), (.10, .044), (.0, .038), (-.105, .034), (-.112, .044), (-.165, .038)], .6), .62, gain=.8, line=2, th=.022, tuck=(1, 0))
def scoutbelt():
    M = Mesh('ScoutBelt', 'Torso'); p = P['blt']; T = [.02, .5, .97, 1.03, 1.35, 1.7, 2.0, 2.3, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]; y0, h = -.680, .170; m = lambda t: 1 + np.abs((np.asarray(t, float) * 64 / 126 + .98) % 2 - 1) * 126
    sheet(M, p, 1, .5, T, [y0, y0 - .012, y0 - h / 2, y0 - h + .012, y0 - h], lambda t, y: .080 - .014 * (abs(np.mean(y) - y0 + h / 2) > h * .47) + 0 * np.asarray(t, float), y0, gain=.5, uf=m, kv=12 / (h * 64), tuck=(1, 1)); z = -.5 - .092
    L5.buckle(M, (-.02, y0 - h / 2, z), .25, .235, d=.045); pillow(M, p, A3(.19, y0 - h / 2, z + .012), (.055, h + .045, .036), np.eye(3), (3, 3), 0); return M.finish(56)
def highboot(M):
    p = P['sha']; T = LT; sheet(M, p, .5, .5, T, [-.285, -.298, -.350, -.362, -.44, -.51, -.555, -.590, -.625, -.660, -.70], limb_off([(-.285, .066), (-.350, .070), (-.362, .066), (-.44, .060), (-.51, .064), (-.555, .092), (-.590, .070), (-.625, .100), (-.660, .076), (-.70, .080)],   .68), -.285, gain=.9, line=2, lp=P['lin'], th=.028, kv=30 / (.415 * 64))
    n0 = len(M.v); up, sole, trd = P['upp'], P['sol'], P['trd']; y0 = -.655; fr = lambda t: np.where((t % 4 > 1) & (t % 4 < 2), np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)), 0.); yb = lambda t: -.878 + .150 * fr(t) ** .45; q = np.array([0, .25, .5, .72, .9, 1.]); yf = lambda t, y: y0 + (yb(t) - y0) * (y0 - y) / (y0 + .878)
    def off(t, y): yy = yf(t, y); return rnd(t % 4, .072, .7) + fr(t) ** .42 * np.interp(yy, [-.878, -.79, -.73, -.67], [.235, .21, .15, .02])
    sheet(M, up, .5, .5, LT, [y0 - k * (y0 + .878) for k in q], off, y0, gain=.7, line=2, yf=yf, th=.04, kv=27 / ((y0 + .878) * 64)); so = lambda t, o: rnd(t, o, .8) + .335 * fr(t) ** .30 * (o > .02); G = []
    for y, o in ((-.862, .080), (-.872, .096), (-.925, .100), (-.934, .086), (-.990, .092), (-1.010, .074)): x, z = outline(LT, .5, .5, so(LT, o)); G.append(np.stack([x, 0 * x + y, z], 1))
    v = np.array([.3, .9, 4.0, 4.6, 10.0, 10.8]); face(M, G, sole.uv(LT * U, 0)[0], sole.uv(0, v)[1], 'c'); soleflat(M, G[-1], trd, -1); e = G[0]; c_ = e.mean(0) * [0, 1, 0]; X, Y = sole.uv(np.stack([LT * U, LT * U]), np.stack([0 * LT + .4, 0 * LT + .7])); face(M, [e, np.repeat(c_[None], len(e), 0)], X, Y, (0, 1, 0))
forewrap = lambda M: wrapped(M, P['bdg'], [(.02, .050), (-.35, .044), (-.72, .050)], .02, -.70, 13)
BL = dict(CuffHip=(cuffhip, B), **two(B, 'CuffShort', 'Leg', cuffshort), **two(B, 'CalfLeg', 'Leg', calfleg), ScoutBelt=(scoutbelt, B), **two(B, 'HighBoot', 'Leg', highboot), ForeWrapR=two(B, 'ForeWrap', 'Arm', forewrap)['ForeWrapR'])
def pants42(t, l):
    """shorts take the dye; the leggings below them are dark with every dye"""
    k = t.rect(-9, 84, 400, 140); t.layer(k, '#dcdcdc', 0); k = l.rect(-9, 36, 270, 75); l.layer(k, '#48484c', 0); k = l.rect(-9, -9, 270, 38); l.layer(k, '#dcdcdc', 0); l.ripple(.4, 9, 6, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf42', shirt42, pants42)
    if 'low' not in sys.argv: run('leaf42hd', {S: (2048, 2048)}, [paint_c42], BC, [])
    SETS.clear()
    if 'top' not in sys.argv: run('leaf42low', {B: (2048, 2048)}, [paint_l42], BL, [])
