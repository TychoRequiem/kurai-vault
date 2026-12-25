"""KuraiAccessories 2026-12-23: accessories in the style of each village, for men and women. Set 'va' 2048x2048.
Leaf: Leaf Mantle, Herb Bundle. Sand: Sun Cloth, Water Skin. Mist: Scale Collar, Storm Lantern. Stone: Slab Guard, Rope Coil. Cloud: Fleece Mantle, Slit Goggles.
python villagegear.py [paint] [glb] [look numbers]"""
from hq6 import *
GLD, BON, RED, PAP = '#b08a48', '#d9d0bb', '#6e231c', '#d8c79c'
un = lambda v: np.asarray(v, float) / np.linalg.norm(v)
def P_(n, *a, **k): return paint(n, 'va', *a, **k)
# ---------------------------------------------------------------- paint
def paint_leaf():
    L, c = P_('leafs', 0, 0, 30, 44, 11, 801, False, 1.6); x, y = c.x - 15, c.y; full = np.ones_like(c.H)
    c.ripple(.5, 6, 2.4); c.H += 1.5 * np.exp(-(x / 1.2) ** 2) - .5 * np.exp(-((np.abs(x) - 2.0) / .5) ** 2); c.D *= 1 - .35 * np.exp(-((np.abs(x) - 1.9) / .6) ** 2)      # middle vein
    for i in range(9):                                     # side veins, stitched into the cloth
        q = y - 3 - i * 4.6 + np.abs(x) * .75; e = np.exp(-(q / .42) ** 2) * sstep(1.4, 2.4, np.abs(x)); c.H += .75 * e; c.D *= 1 - .22 * np.exp(-((q - .9) / .5) ** 2) * sstep(1.4, 2.4, np.abs(x))
    hw = np.interp(y / 44, LV, LW) * 14.4; rim = sstep(2.0, 1.3, hw - np.abs(x)) + sstep(42.0, 42.6, y); rim = np.clip(rim, 0, 1); c.layer(rim, D2, .9, tint=1, shadow=.6); c.hem(rim, 1., .7); c.D *= 1 - .22 * np.exp(-((hw - np.abs(x) - 2.6) / .4) ** 2) * (np.sin(y * 3.2) > -.1)
    L.done(weave=.05, dirt=.25, wear=1.1, sun=.22, shade=lerp(.80, 1.16, np.clip(c.y / c.h * 1.5, 0, 1)))
    B, c = P_('under', 350, 0, 256, 70, 3, 802, True, 2.2); c.ripple(.8, 9, 4); c.layer(full[:1, :1] * np.ones_like(c.H), D2, 0); [c.seam([(-2, y), (258, y)], .6, .5, True, 1.3, True) for y in (4, 62)]; hemband(c, 63, 9, LEA, 0, 1); B.done(weave=.05, dirt=.3, shade=.72)
    S, c = P_('strap', 350, 230, 128, 9, 6, 803, True, 1.0); leather(c, LEA); c.H += .9 * np.sin(np.pi * np.clip(c.y / 9, 0, 1)) ** .5; [c.seam([(-2, y), (130, y)], .45, .45, True, 0) for y in (1.8, 7.2)]; S.done(grain=.12, dirt=.2, wear=1.)
def paint_bits():
    C, c = P_('cord', 350, 300, 96, 8, 6, 810, True, 1., '#9a8f7c'); q = (c.x / 4 + c.y / 8) % 1; c.layer(np.ones_like(c.H), '#a99b80', 0, tint=0); c.H += 1.5 * np.sin(np.pi * q) ** .7 + .9 * np.sin(np.pi * np.clip(c.y / 8, 0, 1)); c.D *= 1 - .5 * np.exp(-(np.minimum(q, 1 - q) / .09) ** 2); C.done(weave=.05, dirt=.25)
    C, c = P_('dcord', 350, 356, 96, 8, 6, 811, True, 1.); q = (c.x / 4 + c.y / 8) % 1; c.H += 1.5 * np.sin(np.pi * q) ** .7 + .9 * np.sin(np.pi * np.clip(c.y / 8, 0, 1)); c.D *= 1 - .5 * np.exp(-(np.minimum(q, 1 - q) / .09) ** 2); C.done(weave=.05, dirt=.15)
    for n, x, col, me, rg in (('iron', 940, '#77777a', 1, None), ('gold', 1070, GLD, 1, None), ('wood', 1200, WOOD, 0, .62), ('horn', 1330, BON, 0, .5), ('dark', 1460, '#2a2624', 0, .8)):
        Q, c = P_(n, x, 230, 20, 20, 6, 812 + x, False, 1.); c.layer(np.ones_like(c.H), col, 0, tint=0, metal=me); c.H += .10 * c.noise(.8, 2.2) + (.25 * c.noise(5, .5) if n == 'wood' else 0); Q.done(dirt=.18, wear=.8, **({'rough': rg} if rg else {}))
    K, c = P_('knot', 1590, 230, 32, 32, 4, 820, False, 1.5); c.ripple(1.3, 2.2, 7); c.H += 2.2 * np.sin(np.pi * np.clip(c.x / 32, 0, 1)) + 1.2 * np.sin(np.pi * np.clip(c.y / 32, 0, 1)); [c.fold((q, 16), (16 + (q - 16) * .2, 16 + s_ * 11), w=2.6, amp=1.6, taper=(.3, .1)) for q in (2, 30) for s_ in (1, -1)]; K.done(weave=.05, dirt=.1)
    H, c = P_('hang', 1730, 230, 22, 60, 4, 821, False, 1.6); c.ripple(1.4, 14, 2.4); c.ripple(.4, 4, 1.4); trimline(c, -2, 54, 24, 64); H.done(weave=.06, dirt=.25)
    G, c = P_('herb', 1130, 0, 14, 26, 8, 822, False, 1.); x = c.x - 7; c.layer(np.ones_like(c.H), '#41582a', 0, tint=0); c.H += 1.1 * np.exp(-(x / .6) ** 2); [c.H.__iadd__(.5 * np.exp(-((c.y - 2 - i * 3 + np.abs(x) * .8) / .35) ** 2)) for i in range(9)]; c.ripple(.5, 3, 2); c.paint(sstep(.2, 1.4, c.noise(3, 3)), '#6a7034', .25); G.done(dirt=.2, wear=.9, shade=lerp(.8, 1.15, c.y / c.h))
    G, c = P_('dry', 1330, 0, 14, 26, 8, 824, False, 1.); x = c.x - 7; c.layer(np.ones_like(c.H), '#7d6a3e', 0, tint=0); c.H += .9 * np.exp(-(x / .6) ** 2) + .5 * c.noise(1.2, 5); c.paint(sstep(.2, 1.4, c.noise(3, 3)), '#5c4a2a', .6); G.done(dirt=.25, wear=.9, shade=lerp(.8, 1.12, c.y / c.h))
    T, c = P_('stem', 1250, 0, 8, 26, 8, 823, False, .8); c.layer(np.ones_like(c.H), '#8b7a52', 0, tint=0); c.H += .4 * c.noise(4, .5); T.done(dirt=.2)
def paint_sand():
    V, c = P_('veil', 0, 500, 200, 92, 4.4, 830, False, 2.4); drapes(c, 7, 6, 13, 2.6, 5, 2.0, .34, 200); r = np.random.default_rng(5); [c.fold((x, 92), (x + r.uniform(-7, 7), r.uniform(18, 50)), w=5, amp=2.4, taper=(.5, .05)) for x in np.linspace(8, 192, 13)]
    for y, h in ((76, 3.0), (81, 1.4)): m = c.rect(-9, y, 209, y + h); c.layer(m, RED, .8, tint=0, shadow=.4)
    for i in range(28): x = i * 7.4; m = c.poly([(x, 73.5), (x + 3.7, 70), (x + 7.4, 73.5), (x + 3.7, 75)], .15); c.layer(m, INK, .5, tint=0, shadow=.2)
    fr = np.abs((c.x / 2.1) % 1 - .5); m = sstep(85, 85.6, c.y); c.H += m * (1.7 * np.cos(np.pi * fr * 1.6) - .6); c.D *= 1 - .6 * m * sstep(.3, .46, fr); trimline(c, -9, 83.4, 209, 86); V.done(weave=.06, dirt=.2, wear=.8, sun=.24, shade=lerp(1.12, .88, c.y / c.h))
    R_, c = P_('roll', 900, 500, 128, 12, 6, 831, True, 1.4); q = (c.x / 9 + c.y / 14) % 1; c.H += 2.2 * np.sin(np.pi * q) ** .6 + 1.2 * np.sin(np.pi * np.clip(c.y / 12, 0, 1)); c.D *= 1 - .45 * np.exp(-(np.minimum(q, 1 - q) / .08) ** 2); c.layer(sstep(.36, .30, np.abs(((c.x / 27 + c.y / 42) % 1) - .5)) * 0, RED, 0); R_.done(weave=.06, dirt=.15, sun=.2)
    W, c = P_('skin', 900, 600, 128, 64, 6, 832, True, 2.0); leather(c, '#7a5a3c'); c.H += .6 * c.noise(6, 9); r = np.random.default_rng(7); [c.fold((x, 6), (x + r.uniform(-6, 6), r.uniform(16, 26)), w=2.2, amp=1.5, taper=(.5, .05)) for x in np.linspace(4, 124, 14)]; [c.fold((x, 60), (x + r.uniform(-5, 5), r.uniform(44, 52)), w=2.4, amp=1.2, taper=(.4, .05)) for x in np.linspace(9, 119, 11)]
    for x in (32, 96): m = c.rect(x - 2.6, -3, x + 2.6, 70); c.layer(m, LEAD, 1.3, tint=0, shadow=.7); c.hem(m, .9, .6); [c.layer(c.poly([(x - 4.4, y), (x + 4.4, y + 2.6), (x + 4.4, y + 4.0), (x - 4.4, y + 1.4)], .15), BON, .8, tint=0, shadow=.5) for y in np.arange(3, 62, 5.2)]
    m = c.rect(-9, 27, 140, 37); c.layer(m, GREY, 1.5, tint=1, shadow=.7); c.hem(m, 1.1, .7); [c.seam([(-2, y), (130, y)], .4, .4, True, 0) for y in (28.8, 35.2)]; [c.layer(c.poly([(i * 8, 32), (i * 8 + 4, 29.8), (i * 8 + 8, 32), (i * 8 + 4, 34.2)], .15), INK, .5, tint=0, shadow=.2) for i in range(16)]
    W.done(grain=.16, dirt=.3, wear=1.)
def paint_mist():
    S, c = P_('scale', 700, 0, 20, 22, 10, 840, False, 1.2); x, y = c.x - 10, c.y; d = np.hypot(x / 10, np.clip(y - 11, 0, 99) / 11); c.H += 2.6 * np.clip(1 - d * d, 0, 1) ** .5; [c.H.__iadd__(-.22 * np.exp(-((d * 10 - k) / .3) ** 2)) for k in (4.5, 6, 7.5)]; rim = sstep(.86, .92, d); c.layer(rim, D2, .5, shadow=.4); c.D *= lerp(.55, 1.1, np.clip(y / 13, 0, 1)); S.done(rough=.36, dirt=.15, wear=1.3, sun=.3)
    N, c = P_('neck', 0, 920, 160, 34, 5, 841, True, 1.8); c.layer(np.ones_like(c.H), INK, 0, tint=0); c.ripple(.6, 5, 5); [c.seam([(-2, y), (162, y)], .5, .5, True, 1.2, True) for y in (4, 30)]; N.done(weave=.06, dirt=.2)
    L, c = P_('paper', 0, 1110, 96, 44, 7, 842, True, 1.2, PAP); c.layer(np.ones_like(c.H), PAP, 0, tint=0); u = (c.y / 5.5) % 1; c.H += 1.5 * np.sin(np.pi * u) ** .5; c.D *= 1 - .38 * np.exp(-(np.minimum(u, 1 - u) / .10) ** 2); c.ripple(.25, 2, 3); c.paint(np.exp(-((c.y - 24) / 13) ** 2), '#e9b765', .75)
    [c.layer(c.poly([(x, 9), (x + 3.4, 9.6), (x + 2.6, 36), (x + .8, 35)], .5), RED, .1, tint=0, shadow=0, keep=1) for x in (22, 28, 70, 76)]; L.done(rough=.75, dirt=.25, wear=.5)
    R_, c = P_('reed', 700, 260, 32, 14, 7, 843, True, .9, LEA); c.layer(np.ones_like(c.H), '#4a3425', 0, tint=0); u = (c.x / 4) % 1; c.H += 1.2 * np.sin(np.pi * u) ** .5 + .2 * c.noise(4, .5); c.D *= 1 - .4 * np.exp(-(np.minimum(u, 1 - u) / .12) ** 2); m = c.rect(-9, 4.6, 40, 9.4); c.layer(m, GREY, .8, tint=1, shadow=.5); c.hem(m, .8, .5); R_.done(rough=.6, dirt=.2)
def paint_stone():
    S, c = P_('slab', 700, 1110, 96, 38, 8, 850, False, 1.5); c.layer(np.ones_like(c.H), '#666a6e', 0, tint=0); st = np.floor(1.5 * c.noise(11, 5) + c.y / 6.5); c.H += .9 * np.mod(st * .618, 1) + .30 * c.noise(3, 3.4) + .16 * c.noise(.9, 1.1); c.D *= np.clip(1 + .13 * np.sin(st * 2.3) + .09 * c.noise(5, 6) + .06 * c.noise(.7), .6, 1.3); r = np.random.default_rng(9)
    for i in range(14): x, y = r.uniform(4, 92), r.uniform(3, 35); a = r.uniform(0, 6); b = a + r.uniform(-.8, .8); q = (x + 6 * np.cos(a), y + 5 * np.sin(a)); [c.fold(u, v, w=.45, amp=-1.0, taper=(.1, .1)) for u, v in (((x, y), q), (q, (q[0] + 5 * np.cos(b), q[1] + 5 * np.sin(b))))]
    c.paint(sstep(1.0, 1.8, c.noise(6, 5)), '#59604a', .45); S.done(rough=.88, dirt=.25, wear=.9, sun=.15)
    J, c = P_('jerkin', 1070, 1680, 128, 56, 6, 853, True, 1.8); leather(c, '#5a3f2b'); c.H += .4 * c.noise(6, 7); [c.seam([(-2, y), (130, y)], .5, .5, True, 0) for y in (4, 51)]; m = c.rect(-9, 48.5, 140, 53.5); c.layer(m, GREY, .8, tint=1, shadow=.5); c.hem(m, .9, .6); J.done(grain=.16, dirt=.3, wear=1., shade=.85)
    B, c = P_('belt', 1070, 1650, 128, 4.6, 6, 854, True, 1.0); c.H += .5 * np.sin(np.pi * np.clip(c.y / 4.6, 0, 1)) ** .5 + .12 * c.noise(1, 1.2); [c.seam([(-2, y), (130, y)], .3, .3, True, 0) for y in (.9, 3.7)]; B.done(rough=.6, grain=.12, dirt=.2, wear=1.)
    R_, c = P_('rope', 0, 1430, 128, 12, 6, 851, True, 1.2, '#a8946c'); c.layer(np.ones_like(c.H), '#a8946c', 0, tint=0); q = (c.x / 6.4 + c.y / 12) % 1; c.H += 2.4 * np.sin(np.pi * q) ** .6 + .5 * np.sin(q * 2 * np.pi * 4 + c.y); c.D *= 1 - .55 * np.exp(-(np.minimum(q, 1 - q) / .09) ** 2); c.H += .3 * c.noise(.4, .8); R_.done(weave=.10, dirt=.35, wear=1.)
    W, c = P_('wrap', 800, 1430, 48, 40, 5, 852, True, 1.4); [c.H.__iadd__(1.6 * np.sin(np.pi * np.clip((c.y - i * 6.6) / 6.6, 0, 1)) ** .5 * (c.y >= i * 6.6) * (c.y < i * 6.6 + 6.6)) for i in range(7)]; u = (c.y / 6.6) % 1; c.D *= 1 - .45 * np.exp(-(np.minimum(u, 1 - u) / .08) ** 2); c.ripple(.4, 1, 6); W.done(weave=.06, dirt=.25)
def curls(c, w, h, n, seed, wrap):
    """sheep's wool: every spot belongs to the nearest curl, which winds round its own middle"""
    r = np.random.default_rng(seed); g = np.stack([r.uniform(0, w, n), r.uniform(0, h, n)], 1); best = np.full(c.H.shape, 1e9); H = np.zeros(c.H.shape)
    wx, wy = c.x + .5 * c.noise(3, 3), c.y + .5 * c.noise(3, 4)
    for i, (x, y) in enumerate(g):
        dx = wx - x; dx = (dx + w / 2) % w - w / 2 if wrap else dx; dy = wy - y; d = np.hypot(dx, dy * .85); m = d < best; best = np.where(m, d, best); H = np.where(m, np.sin(d * 2.5 + (1 if i % 2 else -1) * np.arctan2(dy, dx) + i * 1.7), H)
    k = np.clip(best / 3.4, 0, 1); c.H += .30 * H * (1 - .5 * k) + .9 * (1 - k * k); c.D *= np.clip((1.03 - .16 * k ** 2) * (1 + .045 * H), .7, 1.1)
def paint_cloud():
    F, c = P_('fleece', 0, 1540, 200, 56, 5, 860, True, 1.6); curls(c, 200, 56, 330, 7, True); F.done(weave=.0, dirt=.10, wear=.2, sun=.1, shade=.90)
    for n, x0, sd in (('tuft', 1500, 1), ('tuft2', 1680, 5)):                                   # locks of wool: wavy strands that run together at the tip
        W, c = P_(n, x0, 60, 20, 24, 8, 863 + sd, True, 1.3); curls(c, 20, 24, 17, 40 + sd, False); c.H += .7 * np.cos(np.clip((c.x - 10) / 10, -1, 1) * np.pi / 2)
        W.done(weave=.0, dirt=.06, wear=.4, sun=.12, shade=lerp(.76, 1.10, np.clip(c.y / 15, 0, 1)))
    T, c = P_('lining', 1070, 1540, 128, 16, 6, 861, True, 1.4); leather(c, '#6a4a33'); c.H += .8 * np.sin(np.pi * np.clip(c.y / 16, 0, 1)) ** .5; [c.seam([(-2, y), (130, y)], .6, .6, True, 0) for y in (3, 13)]; [c.layer(c.poly([(x, 4.5), (x + 1.4, 4.2), (x + 5.4, 11.5), (x + 4, 11.8)], .2), GREY, .8, tint=1, shadow=.5) for x in np.arange(2, 128, 8)]; T.done(grain=.14, dirt=.2, wear=1.)
    G, c = P_('gog', 0, 1840, 92, 13, 8, 862, False, 1.3, '#c9bb9c'); c.layer(np.ones_like(c.H), '#c9bb9c', 0, tint=0); c.H += .07 * c.noise(14, .5) + .06 * c.noise(3, 3) + .6 * np.sin(np.pi * np.clip(c.y / 13, 0, 1)) ** .5; c.D *= 1 + .05 * c.noise(16, .6) + .04 * c.noise(5, 4)
    s = c.rect(13, 5.1, 79, 7.9, .9); c.layer(s, '#141314', -1.8, tint=0, shadow=0); c.hem(1 - s, .6, .4); [c.layer(c.rect(x, 1.2, x + 1.1, 11.8, .3), GREY, .25, tint=1, shadow=.3) for x in (6, 8.4, 82.5, 84.9)]; [c.fold((x, 1.4), (x + 3, 4.2), w=.3, amp=-.6, taper=(.1, .3)) for x in (30, 58)]
    G.done(rough=.5, dirt=.25, wear=1.0, sun=.15)
# ---------------------------------------------------------------- mesh tools
LV, LW = [0, .15, .38, .58, .76, .90, 1.0], [.62, .90, 1.0, .90, .62, .30, .02]
SV, SW = [0, .15, .5, .72, .88, 1.0], [.86, .96, 1.0, .88, .58, .10]
def flat(M, G, X, Y, out):
    """sheet whose outside looks along out"""
    G = np.asarray(G); i, j = G.shape[0] // 2, G.shape[1] // 2; g = np.cross(G[i, j] - G[i, j - 1], G[i, j] - G[i - 1, j]); M.grid(G, X, Y, flip=bool(g @ np.asarray(out) > 0) != FL)
FL = False
def plume(M, pc, c, out, down, w, L, LV=LV, LW=LW, bulge=.05, lift=.10, curl=.0, nu=5, nv=7, back=True):
    """one leaf or scale: hangs from c along down, stands off along out"""
    p = P[pc]; n = un(out); d = un(np.asarray(down) - n * (np.asarray(down) @ n)); s = np.cross(d, n); u = np.linspace(-1, 1, nu); v = np.linspace(0, 1, nv); hw = np.interp(v, LV, LW)
    G = np.array([[c + d * (q * L) + s * (a * h * w / 2) + n * (lift * np.sin(q * np.pi * .5) + bulge * (1 - a * a) * np.sin(np.pi * min(1, q * .85 + .12)) - curl * q ** 3) for a in u] for q, h in zip(v, hw)])
    X = np.array([[p.uv(p.w * (.5 + a * h * .485), 0)[0] for a in u] for h in hw]); Y = np.repeat(p.uv(0, v * (p.h - .6) + .3)[1][:, None], nu, 1); flat(M, G, X, Y, n); flat(M, G - n * .014, X, Y, -n) if back else None
def lathe(M, pc, c, prof, axis=(0, 1, 0), sq=(1, 1), n=14, v0=None, v1=None, bend=None):
    """turned body: prof = [(height, radius)] from the top down; sq = width and depth"""
    p = P[pc]; a = un(axis); x = un(np.cross(a, (0, 0, 1))) if abs(a[2]) < .9 else A3(1, 0, 0); z = np.cross(x, a); t = np.linspace(0, 2 * np.pi, n + 1); hs = np.array([q[0] for q in prof]); l = np.r_[0, np.cumsum(np.hypot(np.diff(hs), np.diff([q[1] for q in prof])))]; v0 = .4 if v0 is None else v0; v1 = p.h - .4 if v1 is None else v1; vv = v0 + l / l[-1] * (v1 - v0); X = t / 2 / np.pi * p.w; G = []
    for (h, r), v in zip(prof, vv): e = (p.rel(np.clip(X, .1, p.w - .1), np.full(n + 1, v)) - MED(p)) * min(1, r * 8); e[-1] = e[0]; o = np.zeros(3) if bend is None else np.asarray(bend(h)); G.append(c + o + a * h + np.cos(t)[:, None] * x * ((r + e) * sq[0])[:, None] + np.sin(t)[:, None] * z * ((r + e) * sq[1])[:, None])
    G = np.array(G); flat(M, G, p.uv(X, 0)[0], p.uv(0, vv)[1], G[len(G) // 2, (n + 1) // 2] - G[len(G) // 2].mean(0))
def hose(M, pc, pts, r, n=6, rep=1., closed=False, sub=1):
    """round cord along 3D points"""
    p = P[pc]; q = np.asarray(pts, float)
    for _ in range(sub):
        a = np.repeat(q, 2, 0); b = q if closed else q
        q = np.vstack([q[:1], np.concatenate([np.stack([.75 * q[:-1] + .25 * q[1:], .25 * q[:-1] + .75 * q[1:]], 1).reshape(-1, 3)]), q[-1:]]) if not closed else np.stack([.75 * q[:-1] + .25 * q[1:], .25 * q[:-1] + .75 * q[1:]], 1).reshape(-1, 3)
        if closed: q = np.vstack([q, q[:1]])
    d = np.gradient(q, axis=0); d[0] = d[-1] = (d[0] + d[-1]) / 2 if closed else d[0] * 1; d = d / np.linalg.norm(d, axis=1, keepdims=True) if not closed else d / np.linalg.norm(d, axis=1, keepdims=True); d[-1] = d[-1] if closed else un(q[-1] - q[-2]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; ref = A3(.31, .87, .38); G = []; t = np.linspace(0, 2 * np.pi, n + 1); side = None
    for i in range(len(q)): side = np.cross(d[i], ref) if side is None else side - d[i] * (side @ d[i]); side = un(side); up = np.cross(side, d[i]); G.append(q[i] + r * (np.cos(t)[:, None] * side + np.sin(t)[:, None] * up))
    G = np.array(G); m = np.abs((s * U * rep / (p.w - 2) + 1) % 2 - 1) * (p.w - 2) + 1; X = np.repeat(p.uv(m, 0)[0][:, None], n + 1, 1); Y = np.repeat(p.uv(0, np.abs(np.linspace(-1, 1, n + 1)) * (p.h - 1) + .5)[1][None], len(q), 0); k = len(q) // 2; flat(M, G, X, Y, G[k, (n + 1) // 2] - G[k].mean(0))
def around(t, y, o, a=.5, b=.5): x, z = outline(np.atleast_1d(np.asarray(t, float) % (4 * 1 if a == .5 else 6)), a, b, np.atleast_1d(o)); return A3(x[0], y, z[0])
def armn(t):
    """outside direction on an arm at outline place t (rounded corners)"""
    e = .12; p, q = around(t - e, 0, .1), around(t + e, 0, .1); m = (p + q) / 2; return un([m[0] * abs(m[0]) ** 1.2, 0, m[2] * abs(m[2]) ** 1.2])
# ---------------------------------------------------------------- the pieces
def leafmantle():
    M = Mesh('LeafMantle', 'Right Arm'); g = P['under']; Lb = 1.30; K_ = Lb * U / g.h; p = type('q', (), dict(w=g.w, h=g.h, S=g.S, rel=lambda s, x, y: g.rel(x, np.asarray(y) / K_), uv=lambda s, x, y: g.uv(x, np.asarray(y) / K_)))()
    ys = [1.06 - v * K_ / U for v in (.6, 6, 14, 24, 36, 48, 58, 64, 69.4)]; G = skin(M, p, .5, .5, LT, ys, 1.06, lambda t, y: rnd(t, np.interp(y, [-.24, .2, .8, 1.06], [.115, .10, .075, .03]), .45), .5, .02, (0, 1), arc=.05, mid=MED(g)); r = G[0]; M.grid([r, r * [.93, 1, .93] + [0, .025, 0], r * [.55, 1, .55] + [0, .05, 0], r * [.02, 1, .02] + [0, .055, 0]][::-1], p.uv(LT * U, 0)[0], g.uv(0, np.array([24, 14, 5, .6]))[1])
    for k, (y, o, n, L, w) in enumerate(((.14, .120, 6, .60, .66), (.46, .125, 7, .60, .62), (.78, .115, 6, .60, .66), (1.05, .085, 7, .56, .62))):           # rows of leaves, the upper ones lie over the lower ones
        for i in range(n): t = lerp(-1.02, 2.02, (i + .5) / n) if n == 6 else lerp(-1.10, 2.10, (i + .5) / n); nr = armn(t); c = around(t, y, o + .012 * (i % 2)); plume(M, 'leafs', c, nr + A3(0, .10, 0), A3(.05 * np.sin(i * 2.3 + k), -1, .05 * np.cos(i * 1.7 + k)), w, L, lift=.075 + .035 * ((i + k) % 2), bulge=.05, curl=.03, nv=6, back=False)
    for i, x in enumerate((-.22, .05, .32)): plume(M, 'leafs', A3(-.28, 1.135 + .012 * i, x * 1.15), A3(.18, 1, 0), A3(1, -.12, x * .5), .42, .84, lift=.05, bulge=.05, curl=.20)          # on top of the shoulder
    [dome(M, P['gold'], A3(-.24, 1.18, z), .05, .035, (.05, 1, .02)) for z in (-.24, .06, .36)]
    return M.finish(58)
def herbs():
    M = Mesh('HerbBundle', 'Torso'); c = A3(-.72, -1.0, -.80); r = np.random.default_rng(12)
    for i in range(9):
        a = lerp(-1, 1, i / 8); q = c + A3(a * .10, .30 + r.uniform(-.03, .05), r.uniform(-.05, .05)); e = c + A3(a * .24, -.50 - r.uniform(0, .16) + .10 * a * a, -.03 + r.uniform(-.05, .05)); rod(M, P['stem'], q, e, .014, 4, None, 0, 1)
        for k in range(5): f = .42 + k * .13; m = lerp(q, e, f); s = 1 if (k + i) % 2 else -1; plume(M, 'dry' if i % 4 == 1 else 'herb', m, A3(s * .25 + a * .2, .1, -1), A3(s * .75 + a * .3, -1, 0), .10 + .02 * (k % 2), .22 - .018 * k, lift=.03, bulge=.015, nu=3, nv=3)
    lathe(M, 'knot', c + A3(0, .03, 0), [(.10, .085), (.085, .125), (.03, .135), (-.04, .130), (-.085, .115), (-.10, .08)], sq=(1.15, .72), n=12)
    for y in (.055, .015, -.03): hose(M, 'cord', [c + A3(np.cos(t) * .165, y + .008 * np.sin(t), np.sin(t) * .108) for t in np.linspace(0, 2 * np.pi, 9)[:-1]] + [c + A3(.165, y, 0)], .018, 5, closed=False)
    hose(M, 'cord', [c + A3(.05, .02, -.10), c + A3(.07, -.12, -.14), c + A3(.05, -.27, -.13)], .014, 5); hose(M, 'cord', [c + A3(.06, .02, -.10), c + A3(.11, -.10, -.13), c + A3(.12, -.21, -.12)], .014, 5); hose(M, 'strap', [c + A3(-.02, .06, .08), c + A3(-.02, .22, .10), c + A3(-.02, .30, .0), c + A3(-.02, .20, -.07), c + A3(-.02, .06, -.09)], .022, 5)
    return M.finish(56)
def suncloth():
    M = Mesh('SunCloth', 'Head'); p = P['veil']; nx, ny = 33, 14; a = np.linspace(-2.28, 2.28, nx); X = p.uv(np.linspace(1, 199, nx), 0)[0]; G = []; vs = np.r_[.0, np.linspace(.03, 1, ny - 1)]
    for v in vs:                                             # crown first, then down round the head to the shoulders; open at the face
        if v < .30: f = v / .30; r = .70 * np.sin(f * np.pi / 2) ** .8; y = .80 - .34 * (1 - np.cos(f * np.pi / 2)); z0 = 0
        else: f = (v - .30) / .70; r = .70 + .05 * f + .16 * f * f; y = .46 - 1.42 * f; z0 = .05 * f
        e = (p.rel(np.linspace(1, 199, nx), np.full(nx, max(.5, v * 91.5))) - MED(p)) * min(1, v * 4) * 1.4; w = (.045 * np.cos(a * 7 + 1.2 * v) * max(0, v - .30)); rr = r + e + w; fr = np.exp(-((np.abs(a) - 2.28) / .3) ** 2); G.append(np.stack([np.sin(a) * rr, y + 0 * a + .10 * fr * (v > .3) - .05 * np.cos(a) * (v > .9), np.cos(a) * rr + z0 + .02], 1))
    G = np.array(G); Y = p.uv(0, np.clip(vs * 91.5, .4, 91.6))[1]; k = 4; flat(M, G, X, Y, G[8, nx // 2] - [0, G[8, nx // 2][1], 0]); IN = G - .03 * np.stack([G[..., 0], 0 * G[..., 0], G[..., 2]], -1) / .7; flat(M, IN[k:], X, Y[k:], -(G[8, nx // 2] - [0, G[8, nx // 2][1], 0]))
    a2 = np.linspace(2.28, 2 * np.pi - 2.28, 9); F = []                                       # the brow part, closed over the forehead
    for v in vs[vs < .36]: f = v / .30; r = .70 * np.sin(min(f, 1) * np.pi / 2) ** .8; y = .80 - .34 * (1 - np.cos(min(f, 1) * np.pi / 2)) - max(0, v - .30) * 1.6; F.append(np.stack([np.sin(a2) * r, y + 0 * a2, np.cos(a2) * r + .02], 1))
    r = .705; F.append(np.stack([np.sin(a2) * r, .30 + 0 * a2, np.cos(a2) * r + .02], 1)); F.append(np.stack([np.sin(a2) * (r - .05), .295 + 0 * a2, np.cos(a2) * (r - .05) + .02], 1)); F = np.array(F); flat(M, F, p.uv(np.linspace(60, 110, 9), 0)[0], p.uv(0, np.linspace(1, 34, len(F)))[1], A3(0, .3, -1))
    for y, rr, th in ((.40, .725, .062), (.505, .705, .055)): hose(M, 'roll', [A3(np.sin(t) * rr, y + .015 * np.cos(t), np.cos(t) * rr + .02) for t in np.linspace(0, 2 * np.pi, 15)], th, 6, rep=1., sub=1)
    for i, t in enumerate(np.linspace(-.80, .80, 7)): n = A3(np.sin(t), 0, -np.cos(t)); c = n * .745 + A3(0, .315 - .02 * (i % 2), .02); dome(M, P['gold'], c, .048, .022, n); rod(M, P['gold'], c + A3(0, .07, 0), c + A3(0, .03, 0), .010, 4)
    return M.finish(62)
def waterskin():
    M = Mesh('WaterSkin', 'Torso'); c = A3(.80, -1.08, .80); lathe(M, 'skin', c, [(.36, .05), (.34, .075), (.26, .085), (.20, .12), (.10, .225), (-.02, .285), (-.16, .300), (-.30, .262), (-.40, .17), (-.44, .06), (-.445, .005)], axis=(.10, 1, -.06), sq=(1, .66), n=18)
    n = c + A3(.036, .35, -.02); lathe(M, 'horn', n, [(.10, .005), (.098, .050), (.07, .058), (.05, .05), (.03, .062), (-.02, .066), (-.03, .05)], n=10); lathe(M, 'wood', n + A3(0, .09, 0), [(.085, .005), (.08, .034), (.04, .042), (0, .034)], n=8); [hose(M, 'cord', [n + A3(np.cos(t) * .095, -.055 - .03 * k, np.sin(t) * .072) for t in np.linspace(0, 2 * np.pi, 9)], .017, 5, sub=1) for k in range(3)]
    strip3(M, 'strap', [c + A3(-.02, .30, .10), c + A3(-.20, .46, .02), c + A3(-.36, .44, -.02), c + A3(-.38, .24, .04), c + A3(-.25, .02, .12)], [(0, .4, 1)] * 5, [.09], .025); hose(M, 'dcord', [n + A3(.05, .02, -.05), n + A3(.16, -.12, -.10), n + A3(.20, -.34, -.12), n + A3(.18, -.50, -.10)], .016, 5); pillow(M, P['gold'], n + A3(.18, -.53, -.10), (.07, .09, .05), np.eye(3), (3, 3), .1); pillow(M, P['gold'], n + A3(.18, -.53, -.10), (.07, .09, .05), rot_y(180), (3, 3), .1)
    return M.finish(58)
def coll(f, q, lift=0.):
    """surface round the neck and over the shoulders: f 0 front, q 0 at the neck .. 1 at the outer edge"""
    s, k = np.sin(f), np.cos(f); fr = np.abs(k) ** 1.2; return A3(s * (.56 + .46 * q), 1.17 - .06 * q - .50 * max(0, q - .25) ** 1.35 * fr - .10 * q * (1 - fr) + lift, -k * (.53 + .20 * min(1, q * 1.6)))
COLL = coll
def colln(f, q): e = .02; a = coll(f + e, q) - coll(f - e, q); b = coll(f, q + e) - coll(f, max(0, q - e)); n = un(np.cross(a, b)); return n if n @ A3(np.sin(f), .8, -np.cos(f)) > 0 else -n
def scalecollar():
    M = Mesh('ScaleCollar', 'Torso'); p = P['neck']; f = np.linspace(0, 2 * np.pi, 33); X = p.uv(f / 2 / np.pi * 160, 0)[0]; qs = np.linspace(0, 1, 7); G = np.array([[coll(a, q, .012) for a in f] for q in qs]); Y = p.uv(0, np.linspace(1, 33, 7))[1]; flat(M, G, X, Y, colln(np.pi, .5)); flat(M, G - A3(0, .02, 0), X, Y, -colln(np.pi, .5))
    N_ = np.stack([np.sin(f) * .50, 1.30 + .02 * np.cos(f), -np.cos(f) * .47], 1); st = [N_ * [.93, 1, .93], N_ + [0, .022, 0], N_ * [1.05, 1, 1.05], np.stack([np.sin(f) * .565, 1.23 + 0 * f, -np.cos(f) * .535], 1), G[1]]; flat(M, st, X, p.uv(0, np.linspace(2, 32, 5))[1], A3(0, 0, 1))
    for k, (q, n, w, L) in enumerate(((.72, 26, .265, .30), (.46, 24, .245, .30), (.20, 22, .225, .30), (-.02, 20, .205, .28))):
        for i in range(n): a = (i + .5 * (k % 2)) / n * 2 * np.pi; nr = colln(a, max(q, .05) + .1); c = coll(a, max(q, 0), .03) + nr * .015; d = coll(a, q + .3) - coll(a, max(q, 0)); plume(M, 'scale', c, nr, d, w, L, SV, SW, bulge=.030, lift=.030, nu=4, nv=4, back=False)
    c = coll(0, .98) + A3(0, .03, -.055); [(pillow(M, P[m], c + A3(0, y, -z), (s, s, .06), rot_z(45), (4, 4), .1)) for m, y, z, s in (('gold', 0, 0, .19), ('dark', 0, .05, .10))]; hose(M, 'dcord', [c + A3(0, -.08, 0), c + A3(.01, -.20, -.01), c + A3(0, -.30, 0)], .022, 6); [rod(M, P['dcord'], c + A3(x, -.28, 0), c + A3(x * 2.2, -.50, 0), .012, 4, None, 0, 1) for x in (-.03, -.015, 0, .015, .03)]
    return M.finish(60)
def lantern():
    M = Mesh('StormLantern', 'Torso'); c = A3(-.80, -1.24, -.78); lathe(M, 'paper', c, [(.215, .10), (.20, .150), (.12, .205), (0, .222), (-.12, .205), (-.20, .150), (-.215, .10)], n=18)
    for y, s in ((.215, 1), (-.215, -1)): lathe(M, 'reed', c + A3(0, y, 0), [(.055, .005), (.052, .085), (.045, .128), (.0, .140), (-.012, .118)] if s > 0 else [(.012, .118), (0, .140), (-.045, .128), (-.052, .085), (-.055, .005)], n=14)
    for i in range(6): a = i / 6 * 2 * np.pi + .3; hose(M, 'dark', [c + A3(np.cos(a) * r, y, np.sin(a) * r) for y, r in ((.21, .130), (.12, .222), (0, .240), (-.12, .222), (-.21, .130))], .011, 4, sub=1)
    hose(M, 'iron', [c + A3(np.cos(t) * .14, .24 + np.sin(t) * .19, 0) for t in np.linspace(0, np.pi, 9)], .014, 5, sub=1); hose(M, 'iron', [c + A3(0, .42, 0), c + A3(.03, .49, .03), c + A3(0, .55, .08), c + A3(-.03, .51, .13)], .016, 5); hose(M, 'dcord', [c + A3(0, -.26, 0), c + A3(.01, -.34, 0), c + A3(0, -.40, 0)], .018, 5); pillow(M, P['gold'], c + A3(0, -.33, 0), (.06, .06, .035), np.eye(3), (3, 3), .1); pillow(M, P['gold'], c + A3(0, -.33, 0), (.06, .06, .035), rot_y(180), (3, 3), .1)
    [rod(M, P['dcord'], c + A3(np.cos(a) * .012, -.39, np.sin(a) * .012), c + A3(np.cos(a) * .035, -.58, np.sin(a) * .035), .012, 4, None, 0, 1) for a in np.linspace(0, 2 * np.pi, 7)[:-1]]
    return M.finish(56)
def plate(M, c, n, w, h, d, r, tilt=0.):
    """one stone plate with broken corners: w wide, h high, d thick, lying on c and looking along n"""
    p = P['slab']; n = un(n); up = A3(0, 1, 0) if abs(n[1]) < .8 else A3(1, 0, 0); sd = un(np.cross(up, n)); up = np.cross(n, sd); n2 = un(n + up * tilt); o = []
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):                                          # every corner is chipped off by its own amount
        a, b = r.uniform(.05, .16) * w, r.uniform(.08, .28) * h; k = [(sx * (w / 2 - r.uniform(0, .02)), sy * (h / 2 - b)), (sx * (w / 2 - a), sy * (h / 2 - r.uniform(0, .02)))]; o += k if sx * sy > 0 else k[::-1]
        o.append(((sx * r.uniform(-.12, .12) * w), sy * (h / 2 - r.uniform(0, .035)))) if sx * sy > 0 else None
    o = np.array(o + o[:1]); ox, oy = r.uniform(w / 2 + .05, 96 / U - w / 2 - .05), r.uniform(min(h / 2 + .04, 19 / U), max(38 / U - h / 2 - .04, 19 / U)); m = len(o); j = r.uniform(-.012, .012, m); j[-1] = j[0]; e = r.uniform(.02, .055, m); e[-1] = e[0]; G, UV = [], []
    for q, z, g in ((np.ones(m), 0., 1.06), (np.ones(m), d * .68, 1.0), (1 - e / (min(w, h) / 2) * 1.1, d + j, .93), (np.full(m, .45), d + j * .8, .5), (np.full(m, .01), np.full(m, d + .012), .01)):
        P2 = o * np.asarray(q)[:, None]; G.append(c + P2[:, :1] * sd + P2[:, 1:] * up + np.asarray(z)[..., None] * n2 if np.ndim(z) else c + P2[:, :1] * sd + P2[:, 1:] * up + z * n2); UV.append(np.stack(p.uv(np.clip((ox + o[:, 0] * g) * U, .3, 95.7), np.clip((oy - o[:, 1] * g) * U, .3, 37.7)), -1))
    G, UV = np.array(G), np.array(UV); k = m // 2; f = np.cross(G[2, 1] - G[2, 0], G[1, 0] - G[2, 0]); M.grid(G, UV[..., 0], UV[..., 1], flip=bool(f @ n > 0) == PF)
PF = False
def slabs():
    M = Mesh('SlabGuard', 'Right Arm'); g = P['jerkin']; r = np.random.default_rng(21); T = np.array([-1.12, -.98, -.7, -.3, -.02, .02, .3, .7, .98, 1.02, 1.3, 1.7, 1.98, 2.12]); X = g.uv(np.linspace(1, 127, len(T)), 0)[0]; ys = [1.05, .95, .5, .05, -.33, -.37]
    G = np.array([[around(t, y, .125 if 0 < i < 5 else .08) for t in T] for i, y in enumerate(ys)]); flat(M, G, X, g.uv(0, np.array([.5, 5, 20, 38, 54, 55.5]))[1], A3(-1, 0, 0) if G[2, len(T) // 2][0] < 0 else A3(1, 0, 0)); q = np.array([G[0] * [a, 1, a] + A3(0, b, 0) for a, b in ((1, 0), (.8, .035), (.4, .05), (.03, .055))]); flat(M, q, X, g.uv(0, np.array([1, 8, 16, 24]))[1], A3(0, 1, 0))
    for k, y in enumerate((.80, .46, .12, -.18)):                                                # rows of plates, joints never above each other
        for fc in (-.5, .5, 1.5):
            a = .50 + (.12 if (k + int(fc > 0)) % 2 else -.12) + r.uniform(-.03, .03)
            for lo, hi in ((0, a), (a, 1)): w = (hi - lo) * 1.13 - .045; t = fc - .5 + (lo + hi) / 2; n = armn(fc); c = around(fc, y, .115); sd = around(fc + .3, y, .115) - around(fc - .3, y, .115); plate(M, c + sd / .6 * ((lo + hi) / 2 - .5) * 1.13 + A3(0, r.uniform(-.012, .012), 0), n, w, (.305 if k < 3 else .25) * r.uniform(.96, 1.03), r.uniform(.085, .135), r, r.uniform(.04, .16))
    for x, z, w, h in ((-.30, -.27, .50, .40), (-.30, .26, .54, .40), (.12, -.28, .48, .36), (.12, .25, .52, .36)): plate(M, A3(x if G[2, len(T) // 2][0] < 0 else -x, 1.085, z), A3(0, 1, 0), w, h, r.uniform(.07, .10), r)
    for t in (.22, .78):                                                                         # leather straps that hold the plates
        n = armn(.5); pts = [around(t, y, o) for y, o in ((-.38, .13), (-.30, .205), (-.02, .232), (.30, .238), (.62, .238), (.92, .225), (1.10, .16))]; top = [a * [k, 1, 1] + A3(0, dy, 0) for a, k, dy in ((pts[-1], .72, .115), (pts[-1], .15, .12))]; strip3(M, 'belt', pts + top, [n] * 6 + [un(n + A3(0, 1, 0)), A3(0, 1, 0), A3(0, 1, 0)], [.085], .022)
        for y in (.28, -.04): dome(M, P['iron'], around(t, y, .258), .036, .024, n)
    for t in (-.5, 1.5): n = armn(t); strip3(M, 'belt', [around(t, y, o) for y, o in ((-.38, .13), (-.30, .205), (.05, .232), (.45, .238), (.85, .225), (1.06, .13))], [n] * 6, [.085], .022)
    return M.finish(28)
def ropecoil():
    M = Mesh('RopeCoil', 'Torso'); c = A3(.05, .02, .86); R_ = rot_z(-24)
    for k in range(5): a0 = k * .9; w = 1 + .035 * np.sin(k * 2.1); pts = [c + R_ @ A3(np.cos(t) * (.46 + .035 * np.sin(t * 2 + a0)) * w, np.sin(t) * (.66 + .03 * np.cos(t * 3 + a0)) * w, (.055 * (k % 3) - .055) * (1.0) + .025 * np.sin(t * 2 + a0 * 2) + (.05 if k > 2 else 0) * np.cos(t)) for t in np.linspace(0, 2 * np.pi, 12)]; hose(M, 'rope', pts, .058, 6, sub=1)
    for s in (1, -1): lathe(M, 'wrap', c + R_ @ A3(s * .47, 0, 0), [(.17, .10), (.165, .145), (.08, .158), (0, .160), (-.08, .158), (-.165, .145), (-.17, .10)], axis=R_ @ A3(0, 1, 0), sq=(.95, .92), n=12)
    h = c + R_ @ A3(-.46, -.10, .15)                                                             # climbing iron on the coil
    rod(M, P['iron'], h + A3(0, .30, 0), h + A3(0, -.28, 0), .034, 7); hose(M, 'iron', [h + A3(np.cos(t) * .065, .36 + np.sin(t) * .065, 0) for t in np.linspace(0, 2 * np.pi, 9)], .020, 5, sub=1)
    for a in (0, 120, 240): d = rot_y(a) @ A3(1, 0, 0); hose(M, 'iron', [h + A3(0, -.24, 0), h + A3(0, -.33, 0) + d * .08, h + A3(0, -.30, 0) + d * .20, h + A3(0, -.16, 0) + d * .27, h + A3(0, -.08, 0) + d * .28], .024, 5, sub=1)
    bs = surf(PLAIN); f = [A3(-.98, -.62, .30), A3(-1.06, -.60, 0), on(bs, -.95, -.50, .06), on(bs, -.62, -.18, .07), on(bs, -.2, .24, .07), on(bs, .2, .63, .07), on(bs, .44, .88, .07), A3(.56, 1.10, -.36), A3(.60, 1.13, 0), A3(.58, 1.10, .40), A3(.50, .88, .70), A3(.40, .62, .80)]; nn = [(-1, 0, .4), (-1, 0, -.2), (-.4, 0, -1), (0, .05, -1), (0, .05, -1), (0, .05, -1), (0, .3, -1), (0, 1, -.4), (0, 1, 0), (0, 1, .5), (0, .4, 1), (0, 0, 1)]; strip3(M, 'strap', f, nn, [.15], .035); bk = [A3(-.98, -.62, .30), A3(-.90, -.60, .66), A3(-.62, -.45, .76), A3(-.36, -.34, .80)]; strip3(M, 'strap', bk, [(-1, 0, .3), (-.5, 0, 1), (0, 0, 1), (0, 0, 1)], [.15], .035)
    q = on(bs, -.2, .24, .12); frame(M, P['iron'], q, .26, .24, .045, .05, rot_z(45)); return M.finish(56)
def fleece():
    def coll(f, q, lift=0.): fr = max(0, np.cos(f)); return COLL(f, q, lift) - A3(0, .20 * fr ** .8 + .03, .10 * fr ** .8 * max(0, 1 - q))
    def colln(f, q): e = .02; a = coll(f + e, q) - coll(f - e, q); b = coll(f, q + e) - coll(f, max(0, q - e)); n = un(np.cross(a, b)); return n if n @ A3(np.sin(f), .8, -np.cos(f)) > 0 else -n
    M = Mesh('FleeceMantle', 'Torso'); p = P['fleece']; f = np.linspace(.20, 2 * np.pi - .20, 33); xs = np.abs((f / 2 / np.pi * 400 / 198 + 1) % 2 - 1) * 198 + 1; X = p.uv(xs, 0)[0]; r = np.random.default_rng(3); qs = np.array([0, .3, .65, 1.0]); G = np.array([[coll(a, q, .02) + colln(a, max(q, .05)) * .05 for a in f] for q in qs]); flat(M, G, X, p.uv(0, np.linspace(1, 55, 4))[1], colln(f[16], .5)); s = P['lining']; flat(M, np.array([[coll(a, q, .0) for a in f] for q in (1.0, .5, 0)]), s.uv(np.clip(xs * .63, 1, 127), 0)[0], s.uv(0, np.array([15, 8, 1]))[1], -colln(f[16], .5))
    N_ = np.array([[coll(a, 0) * [.93, 1, .93] + A3(0, h, 0) + un(coll(a, 0) * [1, 0, 1]) * (w + .012 * np.sin(a * 13 + h * 30)) for a in f] for h, w in ((.0, .09), (.06, .13), (.11, .10), (.13, .03), (.0, -.03))]); flat(M, N_, X, p.uv(0, np.linspace(6, 44, 5))[1], A3(0, .5, 1))
    for k, (q, n, w, L) in enumerate(((.80, 25, .31, .29), (.57, 23, .30, .29), (.34, 21, .29, .28), (.12, 19, .28, .27))):          # locks of wool, row over row
        for i in range(n):
            a = lerp(.27, 2 * np.pi - .27, (i + .5 * (k % 2) + .25) / n) + r.uniform(-.03, .03); nr = colln(a, max(q, .05) + .1); c = coll(a, max(q, 0), .05) + nr * (.03 + r.uniform(0, .03)); d = coll(a, q + .3) - coll(a, max(q, 0)) if q >= 0 else coll(a, .3) - coll(a, 0); sw = un(np.cross(nr, d)) * r.uniform(-.22, .22) * np.linalg.norm(d)
            plume(M, 'tuft' if (i * 7 + k) % 3 else 'tuft2', c + (A3(0, .10, 0) if q < 0 else 0), nr, d + sw, w * r.uniform(.9, 1.15), L * r.uniform(.85, 1.2), SV, [.75, .98, 1.0, .95, .74, .34], bulge=.05, lift=.05, curl=.02, nu=4, nv=4, back=False)
    for y0, q in ((0, .34), (1, .74)):                                                                        # horn toggles with cord loops
        a, b = coll(.30, q) + A3(0, 0, -.17), coll(-.30, q) + A3(0, 0, -.17); hose(M, 'dcord', [a, (a + b) / 2 + A3(0, .035, -.05), b + A3(.04, .02, -.03)], .020, 5); hose(M, 'dcord', [a, (a + b) / 2 + A3(0, -.035, -.05), b + A3(.04, -.02, -.03)], .020, 5); m = b + A3(.05, 0, -.03); lathe(M, 'horn', m, [(.11, .004), (.095, .020), (.04, .032), (0, .034), (-.04, .032), (-.095, .020), (-.11, .004)], axis=(.15, 1, 0), n=8); pillow(M, P['lining'], a + A3(0, 0, .01), (.14, .15, .06), np.eye(3), (4, 4), .3)
    return M.finish(64)
def slits():
    M = Mesh('SlitGoggles', 'Head'); p = P['gog']; nx = 25; a = np.radians(np.linspace(-68, 68, nx)); x = np.linspace(91.4, .6, nx); vv = [0, .5, 2, 4, 5.2, 6.5, 7.8, 9, 11, 12.5, 13]; G = []; y0 = .075
    for v in vv:
        f = v / 13; s = a / np.radians(68); nose = np.exp(-(s / .13) ** 2) * sstep(7.5, 13, v) * .022; o = np.where(np.abs(s) > .985, .0, .050) * (0 if v in (0, 13) else 1); rel = (p.rel(x, np.full(nx, v)) - MED(p)) * (0 if v in (0, 13) else 1); taper = lerp(1, .70, np.abs(s) ** 3); r = .625 + o + rel * .9; G.append(np.stack([np.sin(a) * r, y0 + (.5 - f) * .135 * taper + nose, -np.cos(a) * r], 1))
    G = np.array(G); X = p.uv(x, 0)[0]; Y = p.uv(0, np.clip(vv, .2, 12.8))[1]; flat(M, G, X, Y, A3(0, 0, -1)); IN = G * [.95, 1, .95]; flat(M, IN, X, Y, A3(0, 0, 1)); [flat(M, np.stack([G[j], IN[j]]), X, Y[[j, j]], A3(0, s, 0)) for j, s in ((0, 1), (-1, -1))]
    s = P['lining']; t = np.linspace(np.radians(62), 2 * np.pi - np.radians(62), 19)                       # laced leather strap round the back
    S = np.array([np.stack([np.sin(t) * (.632 + o), y0 + 0 * t + y, -np.cos(t) * (.632 + o)], 1) for y, o in ((.046, -.02), (.042, .020), (0, .030), (-.042, .020), (-.046, -.02))]); flat(M, S, s.uv(np.linspace(1, 127, 19), 0)[0], s.uv(0, np.array([.5, 1.5, 8, 14.5, 15.5]))[1], A3(0, 0, 1))
    for q in (1, -1): c = A3(q * np.sin(np.radians(63)) * .672, y0, -np.cos(np.radians(63)) * .672); n = un([c[0], 0, c[2]]); dome(M, P['iron'], c + A3(0, .022, 0), .018, .014, n); dome(M, P['iron'], c - A3(0, .022, 0), .018, .014, n)
    return M.finish(56)
ALL = dict(LeafMantle=(leafmantle, paint_leaf), HerbBundle=(herbs, None), SunCloth=(suncloth, paint_sand), WaterSkin=(waterskin, None), ScaleCollar=(scalecollar, paint_mist), StormLantern=(lantern, None), SlabGuard=(slabs, paint_stone), RopeCoil=(ropecoil, None), FleeceMantle=(fleece, paint_cloud), SlitGoggles=(slits, None))
ONLY = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else list(ALL)
BV = {n: (f, 'va') for n, (f, _) in ALL.items() if n in ONLY}
W1, W2 = '#d9cdb0', '#4d5a4a'
BASE = [(('training', 'guard'), dict(SleeveLong='#8d8a7c', ArmWrap=W1, LongLeg='#5b5f5a', Boots=W1, Sash='#4a4038')), (('fighter_leaf', 'guard'), dict(Vest='#7c8a63', Sleeve='#60645f', Trouser='#646a68', Boots=W1, ArmGuard='#66724f', Belt='#ffffff'))]
COL = dict(LeafMantle='#6d7a4e', HerbBundle='#8a5140', SunCloth='#c9b48c', WaterSkin='#8a4a36', ScaleCollar='#6f93a8', StormLantern='#3f5f74', SlabGuard='#7a5638', RopeCoil='#7a5a44', FleeceMantle='#c7c4bf', SlitGoggles='#6a5238')
PAIR = [('LeafMantle', 'HerbBundle'), ('SunCloth', 'WaterSkin'), ('ScaleCollar', 'StormLantern'), ('SlabGuard', 'RopeCoil'), ('FleeceMantle', 'SlitGoggles')]
LOOKS = [(o, {k: v for k, v in w.items() if not ('ScaleCollar' in pr or 'FleeceMantle' in pr) or k != 'TieTunic'} | {n: COL[n] for n in pr if n in ONLY}) for pr, (o, w) in zip(PAIR, [BASE[0], BASE[0], BASE[0], BASE[1], BASE[0]])]
if __name__ == '__main__': run('va', dict(va=(2048, 2048)), [paint_bits, paint_leaf, paint_sand, paint_mist, paint_stone, paint_cloud], BV, LOOKS)
