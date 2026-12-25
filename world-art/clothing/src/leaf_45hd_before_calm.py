"""Leaf 45 in HD (45-hd.png): night guard with hood. Sheets: c45 (cape, hood, ribbed high neck), l45 (plates, gloves, trousers, boots). Toes = l4.
Parts: NightHood (goes with the head), NightCape (torso), NightCapeArmR/L (go with the arms), NightTank; NightPlates, NightGloveR/L, NightHip, NightLegR/L, NightBootR/L. Drawn: leaf42_shirt, leaf5_pants (reused).
Head and cape: the hood ends in a ball round the neck joint (head space 0, -.5, 0) that sits inside the roll collar of the cape, so the head can turn and nod and nothing opens.
Cape painting: u = 0 middle of the front, 64 where the arm starts, 128 / 192 outer corners of the arm, 256 end of the arm, 320 middle of the back (as leaf_42hd)."""
from hd import *
from scipy.interpolate import PchipInterpolator
import leaf_42hd as C2, leaf_5hd as L5
S, B, K45 = 'c45', 'l45', 5.9
WOOD, STEEL, IRON, BLK = '#8a5f3c', '#a8b1c1', '#5e6370', '#2b2b2e'
TOP, YH = 1.06, .47
VY = lambda y: (TOP - np.asarray(y, float)) * 64
hem_ = C2._sm([0, 18, 40, 62, 90, 112, 136, 164, 196, 226, 246, 262, 290, 320], [.250, .215, .130, .050, .000, -.035, .000, .012, -.022, .014, -.012, .030, .070, .080])
bl = lambda y: float(S01((1.0 - y) / (1.0 - YH)))          # how far a row follows the hem
xe = lambda y: float(np.interp(np.mean(y), [YH, .75, 1.0], [.165, .110, .012]))          # the front opens a little below the tab
FOLDS = [(24, 21, .026, 7), (50, 45, .044, 8), (74, 86, .062, 8), (100, 115, .042, 7), (143, 146, .038, 8), (172, 178, .036, 8), (205, 203, .044, 8), (246, 236, .060, 8), (270, 275, .038, 8), (301, 304, .030, 8)]
PT = ([.4, .60, .72, .85, .97, 1.06], [.262, .240, .225, .190, .150, .110]); PB = ([.4, .60, .72, .85, .97, 1.06], [.255, .235, .215, .180, .145, .110]); PA = ([.4, .60, .80, .95, 1.03, 1.06], [.235, .160, .102, .066, .046, .040])
def capO(u, y):
    """distance from the box, everywhere on the cape"""
    u = np.asarray(u, float); y = np.mean(y); a = np.interp(y, *PA); mf, mb = sstep(56, 104, u), sstep(264, 216, u); o = lerp(np.interp(y, *PT), a, mf) * (u < 160) + lerp(np.interp(y, *PB), a, mb) * (u >= 160); s = float(S01((1.0 - y) / .52)) ** 1.1
    f = sum(k * np.exp(-((u - lerp(a0, a1, S01((1.0 - y) / .55))) / w) ** 2) for a0, a1, k, w in FOLDS) - .020; c = np.exp(-((u - 128) / 7) ** 2) + np.exp(-((u - 192) / 7) ** 2); return (o + s * f) * (1 - .24 * c)
# ---------------------------------------------------------------- paint
def cape_paint():
    A, c = pnt('cape', S, 18, 12, 322, 44, K45, 4501, smooth=2.4); c.ripple(.38, 9, 6); vh = VY(YH + hem_(c.x)); r = np.random.default_rng(45)
    for a0, a1, k, w in FOLDS:
        for d in (1, -1): c.fold((a0 + d * 4, VY(.97) + r.uniform(-3, 3)), (a1 + d * 7, 46), bend=.03 * d, w=2.4, amp=26 * k * r.uniform(1.2, 1.9), taper=(.0, .42))
    for a0, a1, w in ((76, 91, 9), (52, 48, 6), (100, 118, 7), (146, 150, 7), (174, 181, 6), (204, 200, 7), (243, 231, 10), (272, 279, 7)):          # crisp shadow beside the big folds, as drawn
        d = np.sign(a1 - a0) or 1; m = c.poly([(a0, VY(.86)), (lerp(a0, a1, .55) + 1, VY(.66)), (a1 + 1, 46), (a1 + d * w, 46), (lerp(a0, a1, .55) + d * w * .55, VY(.62))], .35); c.shade(m, .74)
    for q in ([(34, 0), (52, VY(.80)), (70, 46)], [(292, 0), (270, VY(.80)), (250, 46)]): seamline(c, q, (1.6, -1.6), .5, .8, .42)          # seams from the neck to the hem
    line = lambda d, q0, w=.34, dep=.38: (lambda g, z: (setattr(c, 'H', c.H + dep * g - .20 * z), setattr(c, 'D', c.D * (1 - .20 * z * (1 - g)) * (1 + .26 * g))))(np.exp(-(d / w) ** 2) * sstep(.36, .28, np.abs(q0 / 3.9 % 1 - .5)), np.exp(-(d / .85) ** 2))
    e = c.x - 64 * np.interp(TOP - c.y / 64, [YH, .75, 1.0], [.165, .110, .012]); m = sstep(5.2, 4.8, e); c.layer(m, CLO, .9, keep=.6, shadow=.65, sr=1.8); c.hem(m, 1.1, .7); c.D *= 1 - .42 * np.exp(-((e - 5.3) / .45) ** 2)          # turned front edge
    h = vh - c.y; m = sstep(5.2, 4.8, h); c.layer(m, CLO, 1.0, keep=.6, shadow=.65, sr=1.9); c.hem(m, 1.1, .7); c.D *= 1 - .42 * np.exp(-((h - 5.3) / .45) ** 2); line(h - 3.9, c.x); line(h - 1.6, c.x); line(e - 3.9, c.y); line(e - 1.5, c.y)
    seamline(c, [(320, -2), (320, 46)], (-1.8, -3.4), .6, .9, .45); fine(A, 1.07, .92, celshade=.38)
def hood_paint():
    """half of the hood: u 0 = front edge (above the face: middle seam on top), 150 = middle of the back; v 0 = tip, 118 = in the collar"""
    A, c = pnt('hood', S, 18, 826, 150, 112, 6.4, 4520, smooth=2.6); c.ripple(.42, 11, 8)
    for q in ((8, 74, 40, 92, 2.3, 2.9, .12), (10, 88, 46, 100, 2.0, 2.6, .10), (14, 58, 36, 76, 1.6, 2.6, .10), (148, 84, 96, 96, 2.5, 3.0, -.10), (148, 92, 110, 104, 2.1, 2.7, -.08), (60, 94, 104, 88, 1.8, 2.6, .10), (44, 40, 60, 70, 1.3, 3.0, .06), (100, 38, 112, 74, 1.3, 3.2, -.05), (72, 22, 84, 56, 1.1, 3.0, .04), (30, 98, 74, 103, 1.7, 2.3, .06)): crease(c, *q)
    for p_ in ([(148, 82), (122, 88), (100, 97), (124, 95)], [(10, 70), (28, 82), (46, 98), (24, 88)], [(66, 99), (90, 92), (112, 90), (92, 97)]): c.shade(c.poly(p_, .5), .76)
    m = c.rect(-5, -5, 8.5, 101); c.layer(m, CLO, 1.1, keep=.6, shadow=.7, sr=2.); c.hem(m, 1.2, .8); ink(c, [(8.5, -2), (8.5, 101)], .5, .45); stitches(c, [(7.0, -2), (7.0, 101)], (0,)); stitches(c, [(2.6, -2), (2.6, 101)], (0,))          # turned edge round the face
    seamline(c, [(149.4, -2), (149.4, 114)], (-1.8, -3.5), .7, .9, .45); c.D *= 1 - .35 * sstep(96, 106, c.y); fine(A, 1.10, .86, celshade=.36)
    I, c = pnt('hlin', S, 1000, 826, 60, 60, 4, 4521, smooth=2.2, col='#8d8d8b'); c.ripple(.5, 8, 5); [crease(c, *q) for q in ((10, 30, 30, 48, 1.6, 2.8), (16, 12, 34, 30, 1.2, 2.8), (44, 20, 50, 50, 1.2, 2.8))]; seamline(c, [(6, -1), (6, 61)], (1.4,), .5, .6, .3); I.done(weave=.02, dirt=0, wear=0, sun=.06, shade=lerp(.92, .50, sstep(4, 34, c.x)), pad=12)
def paint_c45():
    cape_paint(); hood_paint(); J, c = split('tank', S, [(18, 306), (700, 306), (1382, 306)], 384, 98, 5.1, 4502, 2.4); c.ripple(.25, 10, 7)
    for q in ((68, 52, 96, 62, 1.2, 2.5), (72, 40, 100, 46, 1.1, 2.4), (188, 52, 160, 62, 1.2, 2.5), (184, 40, 156, 46, 1.1, 2.4), (70, 76, 102, 70, 1.7, 2.4), (74, 88, 112, 82, 1.7, 2.4), (186, 80, 152, 73, 1.7, 2.4), (182, 90, 146, 86, 1.6, 2.4), (262, 40, 292, 58, 1.5, 2.5), (378, 40, 348, 58, 1.5, 2.5), (262, 82, 304, 74, 1.8, 2.4), (380, 86, 336, 79, 1.8, 2.4), (300, 68, 330, 64, 1.2, 2.4)): crease(c, *q)
    n = 384 / 90; q = (c.x / n) % 1; g = np.exp(-((np.minimum(q, 1 - q)) / .13) ** 2); c.H += .55 * np.sin(np.pi * q) ** .7 - .35 * g; c.D *= 1 - .36 * g
    for x, d in ((64, 1), (192, -1), (256, 1), (384, -1)): z = c.poly([(x - 1 * d, -4), (x + 5.5 * d, -4), (x + 5.5 * d, 26), (x + 3.5 * d, 38), (x - 1 * d, 46)], .2); c.layer(z, CLO, .7, keep=.55, shadow=.55); c.hem(z, 1., .6); stitches(c, [(x + 4 * d, 0), (x + 4 * d, 26), (x + 2 * d, 37)], (0,))
    [seamline(c, [(x, 0), (x, 98)], (), .5, .6, .35) for x in (32, 224)]; fine(J, 1.05, .92, twill=0)
    X0 = 1290; N, c = pnt('nek', S, X0, 826, 128, 16, 5.2, 4504, smooth=1.6); q = (c.x / 4.27) % 1; g = np.exp(-((np.minimum(q, 1 - q)) / .14) ** 2); c.H += .5 * np.sin(np.pi * q) ** .7 - .3 * g; c.D *= 1 - .34 * g; c.H += 1.0 * np.sin(np.pi * S01(c.y / 16)) ** .6; fine(N, 1.06, .84, twill=0)
    N, c = pnt('roll', S, X0, 940, 128, 20, 5.2, 4503, smooth=1.7); c.ripple(.4, 3, 7); c.H += 1.0 * np.sin(np.pi * S01(c.y / 20)) ** .7; [crease(c, x, 17, x + d, 6, 1.6, 2.2) for x, d in ((20, 14), (52, -10), (84, 13), (112, -9))]; [c.fold((x, 4 + r_), (x + 26, 7 + r_), w=1.6, amp=1.2, taper=(.2, .2)) for x, r_ in ((8, 1), (60, 4), (92, 0))]; fine(N, 1.08, .80, celshade=.3)
    D, c = pnt('should', S, X0, 1080, 42, 60, 5.0, 4505, smooth=2); q = (c.x / 4.2) % 1; g = np.exp(-((np.minimum(q, 1 - q)) / .13) ** 2); c.H += .4 * np.sin(np.pi * q) ** .7 - .3 * g; c.D *= 1 - .34 * g; fine(D, 1.05, 1.05, twill=0)
    D, c = pnt('ctop', S, X0 + 240, 1080, 42, 70, 5.9, 4506, smooth=2.2); c.ripple(.5, 8, 6); [crease(c, *q) for q in ((4, 20, 38, 26, 1.0, 2.6), (6, 48, 36, 42, 1.0, 2.6))]; fine(D, .97, .97)
    L, c = pnt('clin', S, 1000, 1100, 60, 60, 4, 4507, smooth=2., col='#a9a9a2'); c.ripple(.4, 5, 5); fine(L, .90, .55, twill=.02, dirt=0)
    T, c = pnt('tab', S, X0, 1530, 40, 16, 9, 4508, smooth=1.4); c.ripple(.3, 5, 6); m = 1 - c.rect(1.9, 1.9, 38.1, 14.1, .8); inset(c, 1 - c.rect(-5, -5, .2, 20) * 1., 1.6); c.hem(1 - m, .9, .5); crease(c, 10, 8, 30, 9.5, 1.0, 2.0); fine(T, 1.10, .98)
    W, c = pnt('wood', S, X0 + 400, 1530, 20, 28, 8, 4509, True, .8, WOOD, 0); g = c.noise(9, .5); c.C = np.clip(c.C * (1 + (.14 * g + .05 * c.noise(12, 1.4))[..., None]), 0, 1); c.H += .16 * g; [ink(c, [(-2, y), (22, y)], .5, .5) for y in (12.4, 15.6)]; m = c.rect(-3, 12.6, 25, 15.4); c.layer(m, '#26262a', .8, tint=0, shadow=.4); clean(W, 1.08, .92, dirt=.08, rough=.6, pad=12, weave=0)
# ---------------------------------------------------------------- cape
YS = [1.03, .96, .86, .74, .62, .53, YH]
CAPH = ([0, .4, .78, .94, 1], [1.105, 1.104, 1.095, 1.074, 1.03])
FS = [0, .07, .14, .22]; feps = lambda s: np.interp(s, FS, [0, 0, -.003, -.050]); aeps = lambda s: np.interp(s, [0, .05, .10, .16, .22], [-.026, -.026, -.023, -.012, 0])
yf_ = lambda f: (lambda t, y: y + hem_(f(t)) * bl(y))
def flap(M):
    """the body part runs on over the arm and ends softly under the arm's cloth"""
    p, l = P['cape'], P['clin']; md = MED(p); n = len(YS); S_ = np.array(FS); E = feps(S_); X = 1 + S_
    for sg, U_ in ((-1, X * 64), (1, 320 - X * 64)):
        G, I, Y = [], [], []
        for y in YS: yy = y + hem_(U_) * bl(y); v = (TOP - yy) * U; o = np.maximum(capO(U_, y) + .8 * (p.rel(U_, v) - md) + E, .012); G.append(np.stack([X, yy, sg * (.5 + o)], 1)); I.append(np.stack([X, yy, sg * (.5 + np.maximum(o - .035, .01))], 1)); Y.append(p.uv(U_, v)[1])
        G, I, Y = map(np.array, (G, I, Y)); ux = p.uv(U_, 0)[0]; k = n - 4; face(M, G, ux, Y, (0, 0, sg)); face(M, I[k:], l.uv(4 + S_ * 60, 0)[0], l.uv(0, np.linspace(3, 57, 4))[1], (0, 0, -sg)); face(M, [G[-1], I[-1]], ux, np.array([Y[-1], Y[-1] - 3 * p.c.k]), (0, -1, 0)); face(M, np.stack([G[:, -1], I[:, -1]], 1), np.stack([ux[-1:], ux[-1:] - 2 * p.c.k], 1) * np.ones((n, 1)), Y[:, [-1, -1]], (1, 0, 0))
    q = P['ctop']; K = np.array([-1, -.94, -.78, 0, .78, .94, 1.]); H = np.interp(np.abs(K), *CAPH)
    Z = np.array([[(x, h + e - .045 * (abs(k) == 1), k * (.5 - .012 * (abs(k) == 1) + e + float(capO(np.array([x * 64 if k < 0 else 320 - x * 64]), 1.03)[0]))) for x, e in zip(X, E)] for k, h in zip(K, H)]); ux, uy = q.uv(2 + (Z[..., 0] - .36) * 40, 35 + Z[..., 2] * 52); face(M, Z, ux, uy, (0, 1, 0)); L = Z - [0, .035, 0]; face(M, np.stack([Z[:, -1], L[:, -1]], 1), ux[:, [-1, -1]], uy[:, [-1, -1]], (1, 0, 0))
def ballend(M, G, z, d=.60, F=None, B_=None, rad=.69, x0=.5, sd=1):
    """round closed shoulder at the joint; shrinks towards the turning point (y .5)"""
    p = P['cape']; F, B_ = (np.concatenate([G[::-1, i], z[1:, i]]) for i in (-1, 0)) if F is None else (F, B_); A = np.radians([0, 22, 55, 89]); c0 = A3(0, .5, 0)
    rnd_ = lambda V: V * (rad / np.linalg.norm(V, axis=-1, keepdims=True)); ring_ = lambda Q, a: (lambda V: lerp(V, rnd_(V), np.sin(a) ** .8))((Q - c0) * [0, 1, 1]) * np.cos(a) + c0 - [x0 + sd * d * np.sin(a), 0, 0]
    for Q, u0, sg in ((F, 64, -1), (B_, 256, 1)): R_ = np.array([ring_(Q, a) for a in A]); u = u0 + sg * np.sin(A) * 30; X = np.repeat(p.uv(u, 0)[0][:, None], len(Q), 1); Y = p.uv(0, np.minimum(np.clip((TOP - Q[:, 1]) * U, 1, 34)[None], lerp(34, 28, S01(np.sin(A) * 5))[:, None]))[1]; face(M, R_, X, Y, (-sd, 0, 0))
    k = np.linspace(0, 1, 4); H = np.array([ring_(np.array([lerp(F[0], B_[0], q) for q in k]), a) for a in A]); t = P['ctop']; face(M, H, *t.uv(4 + np.repeat(np.sin(A)[:, None], 4, 1) * 30, 35 + H[..., 2] * 38), (0, -1, 0))
def bodyball(M):
    """the same round shoulder on the body part: sits inside the arm, shows when a clip pulls the arm away"""
    Y = YS[::-1]; f = lambda u, sg: np.array([(0, y + hem_(np.array([u]))[0] * bl(y) + .02, sg * (.44 + float(capO(np.array([u]), y)[0]))) for y in Y] + [(0, np.interp(k, *CAPH) - .055, sg * k * (.44 + float(capO(np.array([u]), 1.03)[0]))) for k in (.94, .78, 0)]); ballend(M, None, None, .48, f(64., -1), f(256., 1), .60, -1.035, -1)
def halfcape(M):
    p = P['cape']; uf_, ub_ = (lambda t: (8 - np.asarray(t, float)) * 64), (lambda t: 320 - (np.asarray(t, float) - 5) * 64); md = neckmod(1.0, 1.0); kw = dict(top=TOP, gain=.8, th=.035, line=4, lp=P['clin'], tuck=(1, 0), med=MED(p), mod=md)
    wp = lambda T, y: 7 + (T - 7) * (1 - xe(y)); sheet(M, p, 1, .5, 7 + np.array([0, .10, .22, .34, .48, .62, .76, .90, 1.]), YS, lambda t, y: capO(uf_(t), y), warp=wp, yf=yf_(uf_), uf=uf_, ends=(0, 1), **kw)
    sheet(M, p, 1, .5, 5 + np.array([0, .10, .22, .36, .50, .62, .74, .87, .9999]), YS, lambda t, y: capO(ub_(t), y), yf=yf_(ub_), uf=ub_, **kw); bodyball(M); flap(M)
    X = np.array([.36, .66, .84, .93, 1.0]); K = np.array([-1, -.94, -.78, 0, .78, .94, 1.]); H = np.interp(np.abs(K), *CAPH); q = P['ctop']
    G = np.array([[(x, h + float(np.interp(x, [.36, .66, .84, .93, 1.], [-.05, -.05, .055, .028, 0])) * (abs(k) < 1) - (.045 if abs(k) == 1 else 0), k * (.5 - .012 * (abs(k) == 1) + float(capO(np.array([x * 64 if k < 0 else 320 - x * 64]), 1.03)[0]))) for x in X] for k, h in zip(K, H)]); face(M, G, *q.uv(2 + (G[..., 0] - .36) * 60, 35 + G[..., 2] * 52), (0, 1, 0)); roll(M)
def roll(M, n=11):
    """rolled neck of the cape, half way round: the hood stands in it"""
    p, i = P['roll'], P['clin']; ph = np.radians(np.linspace(0, 180, n)); f = (1 - np.cos(ph)) / 2; cu = np.linspace(1, 127, n); s2 = np.sin(ph) ** 2          # 0 = back, 1 = front
    base = lerp(.955, .865, f) + .125 * s2; top = lerp(1.115, 1.010, f); R = lambda k, d: np.stack([np.sin(ph) * (.730 + d), lerp(base, top, k), np.cos(ph) * (.690 + d)], 1); q = [(-.02, -.030), (.10, .040), (.45, .085), (.82, .070), (1.0, .030), (.90, -.004), (.45, -.020)]; rl = lambda v: (p.rel(cu, np.full(n, v)) - MED(p)) * .8
    vv = np.array([19.6, 17, 11, 6, 2.5, .8, .2]); G = [R(k, d + (rl(v) if 0 < j < 5 else 0)) for j, ((k, d), v) in enumerate(zip(q, vv))]; X = p.uv(cu, 0)[0]; face(M, G[:5], X, p.uv(0, vv[:5])[1], 'c'); face(M, G[4:], i.uv(cu * .46, 0)[0], i.uv(0, np.array([4, 16, 40.]))[1], (0, 1, 0))
def nightcape():
    M = Mesh('NightCape', 'Torso'); halfcape(M); Q = mirror(M, 'NightCape', 'Torso'); M.v += Q.v; M.uv += Q.uv; M.f += [f + M.n for f in Q.f]; M.n *= 2; r = rot_x(-14)          # cloth tab over the throat with two wooden pegs
    pillow(M, P['tab'], A3(0, .895, -.750), (.560, .195, .062), r, (6, 4), .5, edge=.7, bend=.050)
    for s in (1, -1): a = A3(s * .185, .895, -.808); d = r @ A3(s * .016, .108, 0); rod(M, P['wood'], tuple(a - d), tuple(a + d), .027, 6, None, .25, 2)
    return M.finish(56)
def capearm(M):
    p = P['cape']; uf_ = lambda t: 192 - np.asarray(t, float) * 64; T = np.array([-.9999, -.86, -.72, -.58, -.42, -.25, -.10, -.02, .02, .12, .30, .5, .70, .88, .98, 1.02, 1.10, 1.25, 1.42, 1.58, 1.72, 1.86, 1.9999])
    G = sheet(M, p, .5, .5, T, YS, lambda t, y: capO(uf_(t), y) + aeps(np.minimum(np.abs(uf_(t) - 64), np.abs(256 - uf_(t))) / 64), TOP, gain=.8, th=.035, line=4, lp=P['clin'], med=MED(p), yf=yf_(uf_), uf=uf_)
    e = G[0]; mid_ = A3(-.02, 0, 0); r = lambda k, h: (e - mid_) * [k, 1, k] + mid_ + [0, h, 0]; fix = lambda Q: np.where((np.arange(3) == 0) & np.isin(np.arange(len(Q)), (0, len(Q) - 1))[:, None], -.5, np.where(np.arange(3) == 0, np.maximum(Q, -.5), Q)); q = P['ctop']; z = np.array([e, fix(r(.94, .044)), fix(r(.78, .065)), fix((e - mid_) * [0, 1, 0] + mid_ + [0, .075, 0])]); z[1:, [0, -1], 1] -= .026
    face(M, z, *q.uv(21 + z[..., 0] * 30, 35 + z[..., 2] * 46), (0, 1, 0)); ballend(M, G, z)
# ---------------------------------------------------------------- hood (head space: the head is a round body, radius .6, y -.6 to .6)
#        y     side  back  edge x  edge z
KH = [(-.460, .690, .690, .000, -.690), (-.380, .800, .765, .240, -.725), (-.270, .890, .880, .455, -.710), (-.130, .915, .945, .560, -.690), (.050, .875, .935, .575, -.690), (.230, .805, .900, .530, -.710), (.390, .725, .845, .440, -.740), (.530, .625, .760, .320, -.765), (.660, .515, .650, .165, -.785), (.770, .400, .545, .000, -.790), (.880, .262, .415, .000, -.640), (.985, .120, .260, .000, -.450), (1.045, .000, .090, .000, -.270)]
HS = np.array([0, .045, .16, .29, .42, .54, .66, .78, .90, 1.]); Z0 = .03
def section(k, s, d=0.):
    """one level of the hood from the front edge round the side to the middle of the back"""
    y, rx, rb, xr, zr = k; rx, rb, zr = max(rx - d, 0), rb - d, zr + d * .6; a = np.minimum(s / .5, 1) * np.pi / 2; b = np.clip((s - .5) / .5, 0, 1) * np.pi / 2; f = s <= .5
    return np.stack([np.where(f, xr + (rx - xr) * np.sin(a) ** .92, rx * np.cos(b) ** .92), np.full(len(s), y), np.where(f, Z0 + (zr - Z0) * np.cos(a) ** .92, Z0 + (rb - Z0) * np.sin(b) ** .92)], 1)
def nighthood():
    M = Mesh('NightHood', 'Head'); p, l = P['hood'], P['hlin']; K = np.array(KH); G = np.array([section(k, HS) for k in K]); u = HS * 149.6; v = np.interp(K[:, 0], [-.46, .10, .55, .80, .935], [103, 62, 30, 14, .8]); md = MED(p)
    for j in range(len(K)): n = G[j] * [1, 0, 1] - [0, 0, Z0]; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; w = (p.rel(u, np.full(len(u), v[j])) - md) * .9; w[0] = 0; G[j] += n * w[:, None]; G[j][-1, 0] = 0; G[j][0, 0] = K[j, 3]
    ba = [np.stack([r * np.cos(e) * np.sin(a_), -.5 + r * np.sin(e) + 0 * a_, -r * np.cos(e) * np.cos(a_)], 1) for r, e in ((.665, np.radians(-8)), (.655, np.radians(-30)), (.63, np.radians(-52))) for a_ in [HS * np.pi]]          # ball round the neck joint
    A = np.concatenate([G[::-1], ba]); V = np.r_[v[::-1], 106, 109, 111]; q = K[:, 0]; J = np.nonzero(q <= .78)[0]; e = G[J, 0]; c_ = A3(0, .05, 0); d = (c_ - e) * [1, 1, 0]; d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; lip = e + d * .024 + [0, 0, .020]; inn = e + d * .012 + [0, 0, .062]
    si = np.array([0, .18, .38, .6, .8, 1.]); I = np.array([section(k, si, .045) for k in K[:-1]]); I[J, 0] = inn; n = len(J)
    for sg in (1, -1):
        m = A3(sg, 1, 1); X, Y = p.uv(u, 0)[0], p.uv(0, V)[1]; face(M, A * m, X, Y, 'c'); x3 = p.uv(np.array([.6, 2.4, 4.6]), 0)[0]; R_ = np.stack([e, lip, inn], 1) * m; P0 = np.cross(R_[4, 1] - R_[4, 0], R_[5, 0] - R_[4, 0]) @ A3(-sg, 0, -.6); M.grid(R_, x3, p.uv(0, v[J])[1], flip=P0 > 0)          # the rolled edge looks to the face
        g = I * m; h = np.cross(g[5, 2] - g[5, 1], g[6, 1] - g[5, 1]) @ A3(-sg, 0, 0); M.grid(g, l.uv(1 + si * 57, 0)[0], l.uv(0, np.linspace(58, 2, len(g)))[1], flip=h > 0)
    return M.finish(60)
# ---------------------------------------------------------------- ribbed high neck, tucked into the trousers
TK = [(1.02, .070, .070), (.72, .098, .082), (.40, .108, .088), (.10, .094, .078), (-.15, .088, .078), (-.33, .104, .098), (-.42, .070, .070), (-.50, .034, .034)]
def nighttank():
    M = Mesh('NightTank', 'Torso'); p = P['tank']; bs = arm_side(surf(TK, .036)); ys = [1.02, .88, .66, .42, .14, -.10, -.28, -.40, -.50]; kw = dict(top=1.02, gain=.85, tuck=(1, 0), mod=neckmod(1., .985)); L = [4 - x for x in RT[:1:-1]] + [3.5, 3.97, 4.0]; L[0] = 2.0001
    for T in (RT, L, [4.0] + BT): sheet(M, p, 1, .5, T, ys, bs, **kw)
    tops(M, x0=.36, x1=1.010, lift=-.014, z=.562); q = P['nek']; n = 21; a = np.linspace(0, 2 * np.pi, n); u = 1 + np.abs((np.linspace(0, 6, n) + 1) % 2 - 1) * 126; R = lambda y, rx, rz: np.stack([np.sin(a) * rx, 0 * a + y, np.cos(a) * rz], 1)
    G = [R(1.08, .570, .555), R(1.150, .625, .610), R(1.120, .650, .632), R(1.02, .640, .622), R(.915, .600, .590)]; X = q.uv(u, 0)[0]; face(M, G[1:], X, q.uv(0, np.array([1., 4, 10, 15.5]))[1], 'c'); face(M, G[:2], X, q.uv(0, np.array([5., 1]))[1], (0, 1, 0)); return M.finish(56)
BC = dict(NightHood=(nighthood, S), NightCape=(nightcape, S), **two(S, 'NightCapeArm', 'Arm', capearm, cr=56), NightTank=(nighttank, S))
# ---------------------------------------------------------------- plates
PLT = [(.665, .705), (.755, .52), (.610, -.115), (-.610, -.115), (-.755, .52), (-.665, .705)]; PR = [.075, .16, .10, .10, .16, .075]; PC = A3(0, .30)
def rounded(cs, rs, n=3):
    """corners with a radius -> points round the outline"""
    o = []; N = len(cs)
    for i, (c, r) in enumerate(zip(cs, rs)):
        c = np.array(c); a, b = np.array(cs[i - 1]) - c, np.array(cs[(i + 1) % N]) - c; a, b = c + a / np.linalg.norm(a) * r, c + b / np.linalg.norm(b) * r; t = np.linspace(0, 1, n)[:, None]; o += list((1 - t) ** 2 * a + 2 * t * (1 - t) * c + t * t * b)
    return np.array(o)
PO = rounded(PLT, PR); RIV = [(s * x, y) for x, y in ((.585, .600), (.545, -.015)) for s in (1, -1)]
def steelish(c, seed):
    c.H += .10 * c.noise(5, 6) + .03 * c.noise(1.4, 2.2); c.C = np.clip(c.C * (1 + (.030 * c.noise(9, 12) + .015 * c.noise(2, 3))[..., None]), 0, 1); r = np.random.default_rng(seed)
    for _ in range(int(c.w * c.h / 190)): x, y, a, l = r.uniform(3, c.w - 3), r.uniform(3, c.h - 3), r.uniform(-.7, .7), r.uniform(2, 7); ink(c, [(x, y), (x + l * np.cos(a), y + l * np.sin(a))], .14, .16)
def rivetmark(c, x, y, r=3.1): d = np.hypot(c.x - x, c.y - y); c.D *= 1 - .45 * np.exp(-((d - r) / .7) ** 2); c.shade(sstep(r, r - .5, d), .92)
def rim(c, pts, w):
    """raised edge of a plate: light edge, dark line inside"""
    from scipy.ndimage import distance_transform_edt as edt
    d = edt(c.poly(pts, .05) > .5) / c.k; c.H += .9 * sstep(w + .5, w - .5, d); c.D *= 1 - .50 * np.exp(-((d - w - .3) / .55) ** 2); c.D *= 1 - .16 * np.exp(-((d - w - 1.6) / 1.6) ** 2); c.D *= 1 + .10 * np.exp(-((d - w * .55) / .8) ** 2)
def paint_plates():
    Q, c = pnt('plt', B, 960, 10, 102, 56, 7.6, 4530, False, 1.4, STEEL); steelish(c, 1); uvp = lambda a: (51 - a[0] * 64, (.73 - a[1]) * 64 + 1); rim(c, [uvp(a) for a in PO], 3.0); [rivetmark(c, *uvp(a)) for a in RIV]; c.M[:] = .30; Q.done(weave=0, dirt=.03, wear=.5, sun=.10, relief=1.2, rough=.52, pad=12, shade=lerp(1.06, .95, c.y / c.h))
    Q, c = pnt('grd', B, 1240, 1690, 78, 44, 7, 4531, False, 1.3, '#868d9a', 0); steelish(c, 2); rim(c, [(0, 0), (78, 0), (78, 44), (0, 44)], 2.6); [rivetmark(c, x, y, 2.6) for x in (7, 71) for y in (7, 37)]; c.M[:] = .30; Q.done(weave=0, dirt=.03, wear=.5, sun=.10, relief=1.2, rough=.52, pad=12)
    Q, c = pnt('stp', B, 960, 456, 100, 8, 7.4, 4532, False, 1.0, '#39373a', 0); L5.leatherish(c, 3); c.hem(c.rect(-5, .4, 110, 7.6), 1., .7); [stitches(c, [(0, y), (100, y)], (0,)) for y in (1.5, 6.5)]; fine(Q, 1.08, .95, twill=0, rough=.6, wear=1., dirt=.06)
    Q = P['iron'] = Piece(B, 1840, 10, 20, 20, 5, 4533, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), IRON, 0, tint=0, metal=.5); Q.done(dirt=.08, wear=.4, pad=10, rough=.5)
    Q = P['riv'] = Piece(B, 1840, 140, 20, 20, 5, 4534, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), '#8b8d91', 0, tint=0, metal=.4); c.D *= 1 - .5 * sstep(3., 4.4, np.hypot(c.x - 10, c.y - 10)); Q.done(dirt=.05, wear=.5, pad=10, rough=.48)
def torus(M, p, c, R_, r, n=8, m=3, rot=np.eye(3), sy=1.):
    a, b = np.linspace(0, 2 * np.pi, n + 1), np.linspace(0, 2 * np.pi, m + 1); G = np.array([[((R_ + r * np.cos(j)) * np.cos(i), (R_ + r * np.cos(j)) * np.sin(i) * sy, r * np.sin(j)) for i in a] for j in b]) @ np.asarray(rot).T + np.asarray(c); C_ = np.array([[(R_ * np.cos(i), R_ * np.sin(i) * sy, 0) for i in a]] * (m + 1)) @ np.asarray(rot).T + np.asarray(c)
    k = np.cross(G[1, 1] - G[0, 1], G[0, 2] - G[0, 1]) @ (G[0, 1] - C_[0, 1]); M.grid(G, p.uv(np.linspace(2, 18, n + 1), 0)[0], p.uv(0, np.linspace(2, 18, m + 1))[1], flip=k < 0)
def plate(M, F, pts, cen, rings, uv):
    """a plate with a raised rim: rings = (how far in from the edge, height); F(x, y) = distance of the surface it lies on, looks along -z"""
    p = P['plt']; G, X, Y = [], [], []; pts = np.vstack([pts, pts[:1]]); h_ = np.abs(pts - cen).max(0)
    for d, h in rings: q = cen + (pts - cen) * (1 - np.minimum(d / h_, 1.)); G.append(np.stack([q[:, 0], q[:, 1], -(.5 + F(q[:, 0], q[:, 1]) + h)], 1)); x, y = uv((q[:, 0], q[:, 1])); a, b = p.uv(x, y); X.append(a); Y.append(b)
    face(M, G[:2], np.array(X[:2]), np.array(Y[:2]), 'c'); face(M, G[1:], np.array(X[1:]), np.array(Y[1:]), (0, 0, -1))
PF = lambda x, y: .160 - .055 * (np.abs(x) / .78) ** 2.2 - .018 * S01((.15 - y) / .3)
def halfplate(M):
    uv = lambda a: (51 - a[0] * 64, (.73 - a[1]) * 64 + 1); plate(M, PF, PO, PC, [(.004, -.030), (0, .020), (.012, .038), (.040, .038), (.056, .024), (9, .024)], uv)
    for x, y in RIV: n = A3(.22 * x, .0, -1); dome(M, P['riv'], A3(x, y, -(.5 + float(PF(x, y)) + .020)), .040, .028, n)
SY = (.375, .055)
def nightplates():
    M = Mesh('NightPlates', 'Torso'); halfplate(M); F = [v.copy() for v in M.v]; n0 = M.n
    for v, u_, f in zip(F, list(M.uv), list(M.f)): M.v.append(v * [-1, 1, -1]); M.uv.append(u_); M.f.append(f + n0)          # back plate = front plate turned round
    M.g = M.g * 2; M.n = 2 * n0
    for s in (1, -1):
        for y in SY:
            pt = [(.60, y, -.612), (.80, y, -.606), (.955, y, -.578), (1.040, y, -.44), (1.045, y, 0), (1.040, y, .44), (.955, y, .578), (.80, y, .606), (.60, y, .612)]; nr = [(0, 0, -1), (.05, 0, -1), (.5, 0, -.85), (1, 0, -.2), (1, 0, 0), (1, 0, .2), (.5, 0, .85), (.05, 0, 1), (0, 0, 1)]
            strip3(M, 'stp', [(s * a, b, c) for a, b, c in pt], [(s * a, b, c) for a, b, c in nr], .105, .026, sub=0, rep=95, ends=False)
            for z in (-1, 1): torus(M, P['iron'], A3(s * .845, y, z * .642), .070, .0150, 8, 3, rot_y(s * z * 14))
    return M.finish(50)
# ---------------------------------------------------------------- gloves
def paint_low45():
    paint_plates(); G, c = pnt('glv', B, 18, 10, 128, 70, 7.2, 4540, smooth=1.8); c.ripple(.3, 8, 7)          # 128 = middle of the outside, 0 = middle of the inside
    for x, y, x1, y1, a in ((58, 20, 96, 14, 1.8), (62, 27, 104, 25, 1.8), (22, 17, 54, 24, 1.7), (14, 27, 50, 31, 1.6), (90, 32, 124, 27, 1.4), (30, 52, 66, 47, 1.7), (56, 56, 96, 52, 1.6), (100, 50, 126, 54, 1.3), (12, 46, 34, 52, 1.4), (40, 8, 60, 12, 1.0)): crease(c, x, y, x1, y1, a, 2.2, .14)
    [seamline(c, [(x, -2), (x, 72)], (1.5,), .5, .8, .45) for x in (24, 106)]; m = c.rect(-9, -3, 140, 6.0); c.layer(m, CLO, 1.0, keep=.6, shadow=.6); c.hem(m, 1.1, .7); ink(c, [(-2, 6), (130, 6)], .5, .5); [stitches(c, [(-2, y), (130, y)], (0,)) for y in (2.2, 4.4)]
    y = 54.5; m = c.rect(-9, y, 140, y + 4.4); c.layer(m, CLO, .9, keep=.5, shadow=.6); c.hem(m, 1., .6); [ink(c, [(-2, q), (130, q)], .5, .5) for q in (y, y + 4.4)]; stitches(c, [(-2, y + 2.2), (130, y + 2.2)], (0,)); m = c.rect(-9, 66.4, 140, 80); c.layer(m, CLO, .8, keep=.7, shadow=.5); ink(c, [(-2, 66.4), (130, 66.4)], .5, .5); stitches(c, [(-2, 68), (130, 68)], (0,)); fine(G, 1.08, .92, twill=.018, rough=.8)
    # trousers: sturdy cloth, knee parts sewn in
    A, c = split('leg', B, [(18, 530), (1042, 530)], 256, 76, 6.9, 4541, 2.5); c.ripple(.35, 10, 5)
    for u, w, d, q in ((124, 7, -26, 10), (126, 15, -20, 15), (194, 8, 24, 11), (194, 17, 20, 14), (74, 22, 16, 10), (232, 24, -14, 12), (206, 38, 34, 4), (250, 42, -30, 6), (206, 50, 30, -4), (20, 26, 16, 8), (44, 36, -16, 8), (146, 30, 16, 8), (70, 64, 26, -4), (122, 66, -24, -4), (150, 62, 30, 4), (10, 62, 34, 5), (214, 66, 32, -4)): crease(c, u, w, u + d, w + q, 1.7, 2.4, .10)
    for x in (32, 160): seamline(c, [(x, 0), (x, 78)], (1.6, 3.1))
    k = [(69, 41), (75, 37), (117, 37), (123, 41), (124, 58), (118, 62), (74, 62), (68, 58)]; panel(c, k, 1.4, (1.6, 3.1), shadow=.75); [crease(c, *q) for q in ((76, 55, 96, 60, 1.6, 2.3, -.18), (118, 44, 104, 51, 1.2, 2.), (80, 44, 92, 48, 1.1, 2.), (112, 57, 98, 53, 1.1, 2.))]
    for y in (37.5, 61.5): [seamline(c, q, (1.5 if y < 50 else -1.5,), .5, .7, .42) for q in ([(32, y), (69, y)], [(123, y), (160, y)])]
    c.fold((37, 5), (50, 24), w=1.4, amp=.8); ink(c, [(37, 4), (51, 25)], .7, .6); stitches(c, [(37, 4), (51, 25)], (2.0,)); gather(c, 73, 10, 34, 54, 1.5); fine(A, 1.06, .92)
    X, c = pnt('hip', B, 18, 1072, 256, 42, 7.2, 4542, True, 2.2); c.ripple(.35, 9, 6); xs = 256 / 384; m = c.rect(-9, -3, 270, 11); c.layer(m, CLO, 1.2, keep=.6, shadow=.7); c.hem(m, 1.1, .6); ink(c, [(-2, 11), (258, 11)], .5, .5); [stitches(c, [(-2, y), (258, y)], (0,)) for y in (2.4, 8.8)]; gather(c, 11, -9, 28, 55, .8); seamline(c, [(128 * xs, 11), (128 * xs, 44)], (1.6,)); seamline(c, [(320 * xs, 11), (320 * xs, 44)], (1.6, 3.0))
    for d in (1, -1): crease(c, (128 + 4 * d) * xs, 39, (128 + 30 * d) * xs, 26, 1.6, 2.2); crease(c, (128 + 5 * d) * xs, 33, (128 + 24 * d) * xs, 19, 1.3, 2.2); crease(c, (320 + 6 * d) * xs, 36, (320 + 40 * d) * xs, 28, 1.4, 2.3); seamline(c, [((128 + 44 * d) * xs, 11), ((128 + 60 * d) * xs, 34)], (1.6,)); seamline(c, [(320 * xs, 24), ((320 + 62 * d) * xs, 17)], (1.6,))
    fine(X, 1.04, 1.06); Q, c = pnt('crd', B, 1840, 260, 27, 8, 7, 4543, smooth=1.); c.ripple(.3, 2, 6); c.H += 1.0 * np.sin(np.pi * S01(c.y / 8)) ** .6; [stitches(c, [(0, y), (48, y)], (0,)) for y in (1.6, 6.4)]; fine(Q, 1.12, 1.02, twill=0)
    boot_paint(); lining(B, 1840, 1690, 4550, '#77777a')
def boot_paint():
    F, c = pnt('sha', B, 18, 1390, 256, 42, 7.2, 4544, True, 1.9); c.ripple(.25, 7, 8); [seamline(c, [(x, -2), (x, 44)], (1.5, -1.5), .5, .8, .5) for x in (96, 32, 160, 224)]
    for x, y, x1, y1, a in ((58, 31, 92, 27, 2.1), (68, 37, 104, 33, 2.1), (134, 31, 100, 28, 2.0), (126, 38, 98, 36, 1.8), (20, 30, 50, 27, 1.9), (10, 37, 44, 35, 1.8), (196, 30, 226, 27, 1.9), (252, 31, 228, 28, 1.9), (200, 37, 238, 35, 1.8), (150, 30, 186, 33, 1.6), (72, 20, 88, 14, 1.0), (118, 22, 104, 15, 1.0), (206, 18, 222, 13, 1.0)): crease(c, x, y, x1, y1, a, 2.1, .16)
    m = c.rect(-9, -3, 270, 5.4); c.layer(m, CLO, 1.1, keep=.5, shadow=.65); c.hem(m, 1., .6); ink(c, [(-2, 5.4), (258, 5.4)], .5, .5); stitches(c, [(-2, 3.6), (258, 3.6)], (0,)); fine(F, 1.10, .92, twill=.012, rough=.66)
    U_, c = pnt('upp', B, 18, 1704, 128, 27, 7.4, 4545, smooth=1.7); c.ripple(.3, 5, 6); X = c.x          # half way round: 0 = middle of the front, 128 = middle of the back
    yb = 26.6 - 9.6 * np.where(X < 32, np.cos(np.pi / 2 * X / 32).clip(0) ** .45, 0); d = yb - c.y; e = sstep(7.2, 6.7, d) * sstep(52, 49, X); c.layer(e, CLO, 1.3, shadow=.7, keep=.5); c.hem(e, 1., .8); e2 = sstep(3.2, 2.7, d) * sstep(48, 51, X); c.layer(e2, CLO, .9, shadow=.5, keep=.5); q = (X / 3.9) % 1
    for o in (1.8, 5.4): g = np.exp(-((d - o) / .34) ** 2) * sstep(.36, .28, np.abs(q - .5)) * (e > .5); c.H += .38 * g; c.D *= 1 + .25 * g
    c.D *= 1 - .45 * np.exp(-((d - 7.3) / .5) ** 2) * (X < 50); panel(c, [(100, 30), (100, 12), (107, 6), (134, 6), (134, 30)], 1.2, (1.5,)); [crease(c, x, 5, x + q_, 14, 1.4, 2., .1) for x, q_ in ((14, 10), (40, -9), (66, 9), (88, -7))]; seamline(c, [(.6, -2), (.6, 20)], (1.5,), .5, .8, .45); fine(U_, 1.04, .90, twill=.012, dirt=.12, rough=.66)
    V, c = pnt('sol', B, 18, 1920, 128, 11, 7.4, 4546, smooth=.8, col='#3d3d42', tint=0); ink(c, [(-2, 4.2), (130, 4.2)], .5, .6); c.seam([(-2, 2.2), (130, 2.2)], .5, .4, False); g = sstep(.20, .15, np.abs((c.x / 9.14) % 1 - .5)) * sstep(6.6, 7.2, c.y); c.H -= 1.6 * g; c.D *= 1 - .72 * g; clean(V, 1., .85, dirt=.2, rough=.85); tread(B, 1000, 1704, 4547, 2.6)
class Mid:
    """painting half way round a limb, mirrored at the middle of the front and of the back"""
    def __init__(s, p): s.p, s.w, s.h, s.S, s.c = p, 256, p.h, p.S, p.c
    m = staticmethod(lambda x: np.clip(np.abs((np.asarray(x, float) - 96 + 128) % 256 - 128), .3, 127.7))
    def rel(s, x, y): return s.p.rel(s.m(x), y)
    def uv(s, x, y): return s.p.uv(s.m(x), y)
GT = np.array([.24, .27, .32, .62, .90, .97, 1.03, 1.10, 1.24, 1.38, 1.44, 1.47]); GY = [-.030, -.040, -.062, -.105, -.595, -.638, -.660, -.670]
def nightglove(M):
    q = Half(P['glv']); f = limb_off([(.20, .050), (.18, .058), (.105, .058), (.02, .056), (-.06, .068), (-.20, .058), (-.62, .046), (-.655, .060), (-.72, .054), (-.84, .058), (-.90, .050)], .55); T = np.array([.02, .5, .97, 1.03, 1.35, 1.65, 1.97, 2.03, 2.5, 2.97, 3.03, 3.35, 3.65, 3.97, 4.02])
    sheet(M, q, .5, .5, T, [.20, .188, .09, -.06, -.22, -.42, -.62, -.655, -.72, -.84, -.90], f, .20, gain=.85, line=2, th=.03, tuck=(1, 0)); g = P['grd']; ed = lambda x, a, b: np.minimum(x - a, b - x)
    def off(t, y): y = np.mean(y); e = np.minimum(ed(np.asarray(t, float), .24, 1.47), ed(y, -.670, -.030)); return .060 + .026 * S01(e / .010) + .020 * S01(e / .025) - .016 * S01((e - .050) / .020)
    wp = lambda t, y: .855 + (t - .855) * (1 - .10 * S01((.045 - min(y + .670, -.030 - y)) / .045) ** 2); uf_ = lambda t: (np.asarray(t, float) - .245) * 64
    sheet(M, g, .5, .5, GT, GY, off, -.030, warp=wp, gain=.3, tuck=(1, 1), ends=(1, 1), uf=uf_, kv=44 / (.64 * 64))
    for y in (-.135, -.565): dome(M, P['riv'], A3(.5 + .092, y, .5 - .345), .036, .026, (1, 0, 0)); dome(M, P['riv'], A3(.5 - .365, y, -(.5 + .092)), .036, .026, (0, 0, -1))
LO = [(1.0, .026), (.80, .046), (.50, .058), (.30, .066), (.10, .078), (.0, .100), (-.045, .098), (-.085, .070), (-.12, .040)]
def nightleg(M):
    G = limb2(M, P['leg'], [t for t in LT2 if t not in (.25, .75, 2.3, 3.25, 3.75)], [1.0, .80, .52, .30, .16, .06, -.01, -.05, -.09, -.12], limb_off(LO, .5), 1.0, gain=lambda y: .95 * float(S01((1.0 - y) / .16)), tuck=(0, 1), kv=1.04); capring(M, P['leg'], G[0])
def nighthip():
    M = Mesh('NightHip', 'Torso'); p = P['hip']; o = lambda y: float(np.interp(np.mean(y), [-1.022, -1., -.60, -.565, -.42, -.40], [.030, .034, .050, .078, .086, .078])); T = [.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]
    G = sheet(M, p, 1, .5, T, [-.40, -.412, -.560, -.585, -.76, -1.0, -1.022], lambda t, y: 0 * t + o(y) * np.where(side6(np.asarray(t, float) % 6), .62, 1), -.40, gain=lambda y: .5 * float(S01((y + 1.0) / .12)), tuck=(1, 0), ku=p.w / 384); e = G[-1]; flat(M, [e, e * [.5, 1, .5] - [0, .006, 0], e * [.02, 1, .02] - [0, .008, 0]], p, (0, -1, 0))
    z = -.605; pillow(M, P['crd'], A3(0, -.488, z - .002), (.085, .085, .050), np.eye(3), (3, 3), .4)          # cloth tie: knot, two loops, two ends
    for s in (1, -1):
        strip3(M, 'crd', [(s * .02, -.488, z - .012), (s * .10, -.445, z - .030), (s * .175, -.475, z - .022), (s * .17, -.525, z - .012), (s * .09, -.520, z - .006)], [(0, .1, -1)] * 5, .046, .016, sub=0, rep=60, ends=False)
        strip3(M, 'crd', [(s * .02, -.50, z - .012), (s * .055, -.60, z - .004), (s * .070, -.70, z + .024), (s * (.10 if s > 0 else .08), -.80 + .05 * (s < 0), z + .030)], [(0, .1, -1)] * 4, .052, .016, sub=0, rep=60)
    return M.finish(56)
def nightboot(M):
    p = P['sha']; T = np.array([.02, .25, .5, .75, .97, 1.03, 1.25, 1.5, 1.75, 1.97, 2.03, 2.5, 2.97, 3.03, 3.25, 3.5, 3.75, 3.97, 4.02]); sheet(M, p, .5, .5, T, [-.070, -.082, -.150, -.162, -.34, -.50, -.545, -.580, -.615, -.655, -.70], limb_off([(-.070, .084), (-.150, .090), (-.162, .083), (-.30, .074), (-.42, .064), (-.50, .062), (-.545, .092), (-.580, .070), (-.615, .100), (-.655, .076), (-.70, .080)], .66), -.070, gain=.9, line=2, lp=P['lin'], th=.028, tuck=(1, 0), kv=42 / (.63 * 64))
    up, sole, trd = Mid(P['upp']), Mid(P['sol']), P['trd']; y0 = -.655; T = np.array([.02, .38, .62, .97, 1.03, 1.12, 1.30, 1.5, 1.70, 1.88, 1.97, 2.03, 2.5, 2.97, 3.03, 3.38, 3.62, 3.97, 4.02]); fr = lambda t: np.where((t % 4 > 1) & (t % 4 < 2), np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)), 0.); yb = lambda t: -.878 + .150 * fr(t) ** .45; q = np.array([0, .3, .6, .88, 1.]); yf = lambda t, y: y0 + (yb(t) - y0) * (y0 - y) / (y0 + .878)
    def off(t, y): yy = yf(t, y); return rnd(t % 4, .072, .7) + fr(t) ** .42 * np.interp(yy, [-.878, -.79, -.73, -.67], [.235, .21, .15, .02])
    sheet(M, up, .5, .5, T, [y0 - k * (y0 + .878) for k in q], off, y0, gain=.7, line=2, yf=yf, th=.04, kv=27 / ((y0 + .878) * 64)); so = lambda t, o: rnd(t, o, .8) + .335 * fr(t) ** .30 * (o > .02); G = []
    for y, o in ((-.862, .080), (-.872, .098), (-.930, .100), (-.990, .092), (-1.010, .074)): x, z = outline(T, .5, .5, so(T, o)); G.append(np.stack([x, 0 * x + y, z], 1))
    v = np.array([.3, .9, 4.4, 10.0, 10.8]); face(M, G, sole.uv(T * U, 0)[0], sole.uv(0, v)[1], 'c'); soleflat(M, G[-1], trd, -1); e = G[0]; c_ = e.mean(0) * [0, 1, 0]; X, Y = sole.uv(np.stack([T * U, T * U]), np.stack([0 * T + .4, 0 * T + .7])); face(M, [e, np.repeat(c_[None], len(e), 0)], X, Y, (0, 1, 0))
BL = dict(NightPlates=(nightplates, B), NightHip=(nighthip, B), **two(B, 'NightLeg', 'Leg', nightleg), **two(B, 'NightGlove', 'Arm', nightglove), **two(B, 'NightBoot', 'Leg', nightboot))
if __name__ == '__main__':
    if 'low' not in sys.argv: run('leaf45hd', {S: (2048, 1610)} if 0 else {S: (2048, 2048)}, [paint_c45], BC, [])
    SETS.clear()
    if 'top' not in sys.argv: run('leaf45low', {B: (2048, 2048)}, [paint_low45], BL, [])
