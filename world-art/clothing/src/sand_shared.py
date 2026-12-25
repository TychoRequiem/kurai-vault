"""Shared Sand pieces, sheet 'sandshared' (2048 source, 1024 in the game): SandOpenSandalR/L, SandCrossSandalR/L, SandFootR/L (toes and bare instep, skin), SandShinWrapR/L, SandGatherLegR/L (gathered, ends y -.312), SandGatherLegShortR/L (ends y -.162), SandGatherHip.
All names start with Sand: OpenSandal, BareToes and ShinWrap are parts of Leaf 4 that are in the game.
Reused, not here: BaggyLegR/L (43, l43) for trousers gathered at the ankle, LongWrapR/L (Sand 7, v07) for the forearms."""
from hd import *
from scipy.interpolate import PchipInterpolator
import sand_07hd as s7
S, NAME = 'sandshared', 'sandshared'
BASE = -.872          # top of the sole
# ---------------------------------------------------------------- shape of the foot: one surface, the bare instep lies on it and every strap a little above it
FZ = np.array([.503, .512, .545, .610, .690, .765]); FY = PchipInterpolator(FZ, [-.600, -.655, -.705, -.748, -.778, -.800]); FW = PchipInterpolator(FZ, [.500, .499, .490, .470, .446, .420])
def foot(a, d, up=0.):
    """a = 0 .. pi from the outer side over the top to the inner side; d = distance in front of the middle of the leg. The outer side is shorter, as the toes are"""
    a, d = np.broadcast_arrays(np.asarray(a, float), np.asarray(d, float)); q = np.clip(d, FZ[0], FZ[-1]); c, s = np.cos(a), np.clip(np.sin(a), 0, 1); w, h = FW(q) + up, FY(q) - BASE + up; x = np.sign(c) * np.abs(c) ** .50 * w
    return np.stack([x, BASE + s ** .42 * h, -(.5 + (d - .5) * (1 - .26 * S01((x + .15) / .6)))], -1)
def strap(M, p, A, D, wd, up, v=(.4, 1.6, 6.4, 7.6), th=.024, rows=3):
    """flat leather strap lying on the foot. A, D = path (angle, distance in front); wd = width"""
    A, D = np.asarray(A, float), np.asarray(D, float); c = foot(A, D, up); e = 1e-3; g = np.gradient(c, axis=0); n = np.cross(foot(A + e, D, up) - foot(A - e, D, up), foot(A, D + e, up) - foot(A, D - e, up)); n *= np.sign(n[:, 1:2] + 1e-9 + 0 * n[:, 1:2]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    k = np.cross(g, n); k /= np.linalg.norm(k, axis=1, keepdims=True); k *= np.sign(-k[:, 2:3]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))] * 64
    G = [c - k * wd * .5 - n * (th + .012), c - k * wd * .46, c + k * wd * .46, c + k * wd * .5 - n * (th + .012)]; X = p.uv(1 + L, 0)[0]; Y = p.uv(0, np.array(v) * p.h / 8)[1]; face(M, G, X, Y, (0, 1, 0))
# ---------------------------------------------------------------- the sole
ST_ = np.array([3.5, 3.97, 4.03, 4.5, 4.965, 5.022, 5.14, 5.32, 5.5, 5.68, 5.84, 5.978, 6.035, 6.5, 6.97, 7.03, 7.5])
def bulge(t): q = np.asarray(t, float) % 4 - 1; s = np.where((q > 0) & (q < 1), np.sin(np.pi * np.clip(q, 0, 1)), 0.); return .335 * s ** lerp(.46, .30, S01(q))
def solering(o, y): x, z = outline(ST_, .5, .5, rnd(ST_ % 4, o, .45) + bulge(ST_)); return np.stack([x, 0 * x + y, z], 1)
def sole(M):
    p = Half(P['sol']); G = [solering(o, y) for y, o in ((-.866, .078), (-.876, .092), (-.994, .090), (-1.010, .074))]; face(M, G, p.uv(ST_ * U, 0)[0], p.uv(0, np.array([.3, 1.0, 8.6, 9.7]))[1], 'c')
    for e, q, d in ((G[0], P['bed'], 1), (G[-1], P['trd'], -1)):          # both ends as a ladder from side to side: 14 triangles, no fan
        r = np.stack([e[:9], e[16:7:-1] if len(e) == 17 else e], 1); r[8, 1] = r[8, 0]; r[0, 1] = r[0, 0]; face(M, r, *q.uv((r[..., 0] + .625) * 64, (r[..., 2] + 1.0) * 64), (0, d, 0))
# ---------------------------------------------------------------- open sandal
CT = np.array([2.08, 2.42, 2.74, 2.97, 3.03, 3.26, 3.5, 3.74, 3.97, 4.03, 4.26, 4.58, 4.92]); CTOP = -.570
def cuptop(t): return np.interp(np.abs(np.asarray(t, float) - 3.5), [0, .24, .47, .53, .76, 1.08, 1.42], [CTOP, CTOP, -.640, -.660, -.735, -.815, -.868])
def heelcup(M):
    B_ = -.880; k = lambda y: (CTOP - np.mean(y)) / (CTOP - B_); sheet(M, P['hcu'], .5, .5, CT, [CTOP, -.72, B_], lambda t, y: rnd(np.asarray(t, float) % 4, lerp(.044, .066, k(y)), .6), CTOP, gain=.4, tuck=(1, 0), yf=lambda t, y: lerp(cuptop(t), B_, k(y)), uf=lambda t: (np.asarray(t, float) - 2.0) * 64)
def anklestrap(M, y=-.490, h=.092): sheet(M, Half(P['ast']), .5, .5, [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02], [y, y - h], limb_off([(y, .064), (y - h, .066)], .55), y, gain=0, tuck=(1, 1), kv=9 / (h * 64))
def opensandal(M):
    sole(M); heelcup(M); anklestrap(M); p = P['tbd']; a = np.radians([-2, 9, 26, 55, 90, 125, 154, 171, 182]); G = []
    for d, up in ((.594, .004), (.600, .028), (.665, .032), (.728, .028), (.735, .004)): G.append(foot(a, d, up) - np.outer(np.sin(a) < .05, [0, .012, 0]))
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G[2], axis=0), axis=1))] * 64; face(M, G, p.uv(1 + L, 0)[0], p.uv(0, np.array([.5, 1.6, 8.5, 15.4, 16.5]))[1], (0, 1, 0))
# ---------------------------------------------------------------- townspeople: crossed straps
def crosssandal(M):
    sole(M); p = P['cst']; a = np.radians([-2, 12, 34, 62, 90, 118, 146, 168, 182]); strap(M, p, a, 0 * a + .705, .110, .024)
    for q, up in ((1, .020), (-1, .036)):          # over the instep, from the sole in front up to the ankle on the other side; the second one lies on top
        X = np.array([.500, .455, .33, .16, 0, -.16, -.33, -.455]); Y = np.array([-.838, -.800, -.768, -.736, -.706, -.676, -.644, -.620]); C_ = np.array([onfoot(x * q, y) for x, y in zip(X, Y)]); n = np.array([normal(x * q, y) for x, y in zip(X, Y)])
        C_ = np.concatenate([[[.468 * q, -.900, C_[0, 2] + .012]], C_ + n * up, [[-.520 * q, -.606, -.505], [-.541 * q, -.604, -.42]]]); n = np.concatenate([[[.80 * q, .2, -.55]], n, [[-.75 * q, .1, -.65], [-q, 0, 0]]]); ribbon2(M, p, C_, n, np.r_[.060, .085, np.full(len(C_) - 2, .100)][:, None])
    t = np.array([2.07, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 4.93]); h = .084; yt = lambda t: np.interp(np.abs(np.asarray(t, float) - 3.5), [0, .5, 1.43], [-.625, -.615, -.562]); G = []; hp = P['hst']
    for k, o in ((-.006, .003), (0, .042), (h, .046), (h + .006, .003)): x, z = outline(t % 4, .5, .5, rnd(t % 4, o, .7)); G.append(np.stack([x, yt(t) - k, z], 1))
    face(M, G, hp.uv((t - 2) * 64, 0)[0], hp.uv(0, np.array([.3, .8, 7.2, 7.7]))[1], 'c')
def onfoot(x, y):
    """the point of the foot seen from the front at (x, y)"""
    lo, hi = FZ[0], FZ[-1]; top = lambda d: BASE + max(1e-6, 1 - min(1., abs(x) / float(FW(d))) ** 4) ** .21 * (float(FY(d)) - BASE)
    for _ in range(30): m = (lo + hi) / 2; lo, hi = (m, hi) if top(m) > y else (lo, m)
    return np.array([x, y, -(.5 + (lo - .5) * (1 - .26 * S01((x + .15) / .6)))])
def normal(x, y, e=.012): n = np.cross(onfoot(x + e, y) - onfoot(x - e, y), onfoot(x, y + e) - onfoot(x, y - e)); n *= -np.sign(n[2]); n += [0, 0, -1e-6]; return n / np.linalg.norm(n)
def ribbon2(M, p, C_, n, wd, th=.022):
    g = np.gradient(C_, axis=0); n = n / np.linalg.norm(n, axis=1, keepdims=True); k = np.cross(g, n); k /= np.linalg.norm(k, axis=1, keepdims=True); k *= np.sign(k[:, 1:2].sum()); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C_, axis=0), axis=1))] * 64
    G = [C_ + k * wd * .5 - n * (th + .012), C_ + k * wd * .46, C_ - k * wd * .46, C_ - k * wd * .5 - n * (th + .012)]; face(M, G, p.uv(1 + L, 0)[0], p.uv(0, np.array([.4, 1.1, 6.9, 7.6]))[1], n[4])
# ---------------------------------------------------------------- the foot itself, in the skin colour of the player
def barefoot(M):
    p = P['foot']; a = np.radians([0, 7, 22, 50, 90, 130, 158, 173, 180]); G = [foot(a, d) for d in (.503, .512, .545, .610, .700, .765)]; e = G[-1].copy(); e[:, 1] = BASE; e[:, 2] -= .006; G.append(e); X = 24 + np.array(G)[..., 0] * 44; face(M, G, p.x + X * p.c.k, p.uv(0, np.array([1, 5, 10, 17, 26, 34, 38]))[1], (0, 1, -.4))
    p, x = P['toe'], -.408; b = np.radians([-20, 26, 66, 114, 154, 200])
    for w, l, r in ((.232, .352, .082), (.160, .362, .070), (.150, .330, .065), (.138, .288, .060), (.128, .240, .056)):
        c_ = x + w / 2; x += w * .985; G = [np.stack([c_ - np.cos(b) * w / 2 * k, BASE + .008 + np.sin(b) * r * q, 0 * b + z], 1) for z, k, q in ((-.5 - l * .35, .90, .86), (-.5 - l * .72, 1.02, 1.0), (-.5 - l * .92, .88, .86), (-.5 - l, .50, .40))]; G.append(np.repeat((G[-1].mean(0) - [0, .012, .004])[None], 6, 0)); face(M, G, p.uv(np.array([1.2, 3.2, 5.6, 8.4, 10.8, 12.8]), 0)[0], p.uv(0, np.array([2, 11, 15, 18, 19.4]))[1], (0, 1, 0))
# ---------------------------------------------------------------- wraps and trousers
WT = [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02]
shinwrap = lambda M: wrapped(M, P['shw'], [(.06, .042), (-.10, .048), (-.30, .046), (-.535, .038)], .06, -.535, 8, inner=.72, gain=.6, T=WT)
TL = [.02, .5, .97, 1.03, 1.35, 1.68, 1.97, 2.03, 2.5, 2.97, 3.03, 3.35, 3.7, 3.97]
KNEE = [(1.0, .030), (.80, .048), (.45, .070), (.12, .100), (-.05, .136), (-.15, .142), (-.22, .112), (-.25, .070)]          # .15 longer than the first version, asked for by Sand 9
def gatherleg(M):
    """the leg of 43, but gathered just below the knee"""
    G = limb2(M, P['gat'], TL, [1.0, .84, .58, .31, .06, -.09, -.19, -.235, -.25], limb_off(KNEE, .5), 1.0, gain=.95, tuck=(0, 1), kv=1.03); capring(M, P['gat'], G[0]); sheet(M, P['gcf'], .5, .5, TL + [4.02], [-.230, -.242, -.300, -.312], limb_off([(-.230, .062), (-.242, .082), (-.300, .080), (-.312, .062)], .6), -.230, gain=.7, tuck=(1, 1), kv=7 / (.082 * 64))
SHORT = [(1.0, .030), (.80, .050), (.50, .076), (.25, .104), (.10, .136), (.0, .142), (-.07, .112), (-.10, .070)]
def gathershort(M):
    """the first version again, lower end y -.162: for 11 and 48, so more of the shin wrap shows"""
    G = limb2(M, P['gsh'], TL, [1.0, .84, .60, .36, .16, .04, -.04, -.085, -.10], limb_off(SHORT, .5), 1.0, gain=.95, tuck=(0, 1), kv=1.03); capring(M, P['gsh'], G[0]); sheet(M, P['gcf'], .5, .5, TL + [4.02], [-.080, -.092, -.150, -.162], limb_off([(-.080, .062), (-.092, .082), (-.150, .080), (-.162, .062)], .6), -.080, gain=.7, tuck=(1, 1), kv=7 / (.082 * 64))
def gatherhip(): M = s7.sandhip(); M.name = 'SandGatherHip'; return M
# ---------------------------------------------------------------- paint
def hide(p, a=1.03, b=.92, **k): fine(p, a, b, twill=.012, celshade=.18, dirt=.10, wear=.40, rough=.74, **k)
def paint_shared():
    r = np.random.default_rng(45); A, c = split('gat', S, [(18, 8), (850, 8)], 256, 82, 6.2, 8101, 2.6); c.ripple(.34, 10, 5)
    for q in ((118, 8, 92, 22), (122, 16, 98, 38), (198, 8, 226, 20), (194, 18, 216, 38), (74, 28, 92, 38), (232, 30, 216, 44), (20, 34, 36, 48), (108, 50, 86, 58), (150, 52, 172, 46)): crease(c, *q, 1.7, 2.5, .10)
    for x, y, d in ((14, 77, 9), (40, 78, -8), (70, 77, 8), (92, 78, -9), (118, 77, -7), (146, 78, 9), (176, 77, -8), (204, 78, 8), (232, 77, -7)): c.fold((x, y), (x + d, y - r.uniform(13, 22)), w=2.7, amp=1.9, bend=.05 * np.sign(d), taper=(.42, .04))
    gather(c, 82, 9, 40, 43, 1.3); [seamline(c, [(x, 0), (x, 82)], (1.6, 3.1)) for x in (32, 160)]; s7.calm(c, .35); fine(A, 1.05, .93)
    T, c = pnt('trd', S, 1690, 24, 80, 104, 3.8, 8102, False, .8); ring_ = lambda f: [((x * f + .625) * 64, (z * f + (1 - f) * -.13 + 1.0) * 64) for x, _, z in solering(.074, 0)]; yh = (.02 + 1.0) * 64; m = sstep(yh - .4, yh + .4, c.y); c.layer(m, CLO, 1.4, keep=1, shadow=.7, sr=1.6); ink(c, [(-2, yh), (82, yh)], .6, .5); ink(c, ring_(.90), .7, .45); stitches(c, ring_(.90), (0,), long=3.2, gap=1.8, h=.5); c.D *= .74 * (1 - .10 * sstep(.2, 1., np.exp(-((c.x - 40) / 18) ** 2 - ((c.y - 34) / 16) ** 2))); hide(T, 1., 1.)
    E, c = pnt('bed', S, 1690, 440, 80, 104, 1.9, 8103, False, .8); c.D *= .86; hide(E, 1., 1., pad=8)
    s7.S, old = S, s7.S; h = (s7.HT + 1 + s7.RH * np.sin(s7.HA[-1])) * 64; X, c = pnt('shp', S, 18, 540, 384, h, 4.2, 7007, True, 2.4); s7.S = old; c.ripple(.28, 9, 6); m = c.rect(-9, -3, 393, 8); c.layer(m, CLO, 1.1, keep=.6, shadow=.65); c.hem(m, 1.1, .6); stitches(c, [(-2, 6.4), (386, 6.4)], (0,)); gather(c, 8, -12, 24, 71, .9)
    [seamline(c, [(x, 8), (x, h + 3)], (1.6,), .5, .7, .42) for x in (32, 128, 224, 320)]; [crease(c, *q, 1.3, 2.8, .10) for q in ((120, 30, 92, 44), (136, 30, 164, 44), (312, 30, 284, 44), (328, 30, 356, 44))]; s7.calm(c, .35); fine(X, 1.02, 1.05, celshade=.24)
    W, c = pnt('shw', S, 18, 850, 128, 38.1, 7.2, 8104, False, 1.0, CLO, 1); bandage(c, 9, 23, 5.0); fine(W, 1.04, .98, twill=.018, celshade=.10, wear=.30, dirt=.03)
    # leather
    H, c = pnt('hcu', S, 985, 850, 192, 20, 5.2, 8105, smooth=1.6); t = np.linspace(2.02, 4.98, 60); q = list(zip((t - 2.0) * 64, (CTOP - cuptop(t)) * 64)); c.ripple(.2, 5, 6); d, _, _ = c.dist(q); stitches(c, q, (2.0,)); c.D *= 1 - .35 * np.exp(-(d / .7) ** 2); seamline(c, [(96, 0), (96, 20)], (1.7, -1.7), .5, .8, .42); hide(H, 1.04, .88)
    A, c = pnt('ast', S, 985, 980, 128, 9, 7.8, 8106, smooth=1.2); c.H += 1.0 * np.sin(np.pi * S01(c.y / 9)) ** .5; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (1.7, 7.3)]; m = c.rect(121.5, -3, 131, 12); c.layer(m, CLO, 1.2, keep=.4, shadow=.7, sr=1.4); ink(c, [(121.5, -1), (121.5, 10)], .5, .5); hide(A, 1.05, .95)          # a plain leather loop on the outer side holds the end: no buckle
    L, c = pnt('sol', S, 985, 1072, 128, 10, 7.8, 8107, smooth=.8); ink(c, [(-2, 4.6), (130, 4.6)], .5, .55); c.seam([(-2, 4.6), (130, 4.6)], .6, .4, False); stitches(c, [(-2, 2.7), (130, 2.7)], (0,)); c.D *= .86 - .10 * sstep(4.4, 4.9, c.y); hide(L, 1., .92)
    B, c = pnt('tbd', S, 18, 1170, 92, 17, 7.6, 8108, smooth=1.4); c.ripple(.2, 6, 4); c.H += .9 * np.sin(np.pi * S01(c.y / 17)) ** .5; [stitches(c, [(-2, y), (94, y)], (0,)) for y in (3.2, 13.8)]; [ink(c, [(-2, y), (94, y)], .4, .28) for y in (1.6, 15.4)]; hide(B, 1.05, .96)
    C_, c = pnt('cst', S, 750, 1170, 96, 8, 7.6, 8109, smooth=1.2); c.H += .8 * np.sin(np.pi * S01(c.y / 8)) ** .5; [stitches(c, [(-2, y), (98, y)], (0,)) for y in (2.3, 5.7)]; hide(C_, 1.05, .96)
    Z, c = pnt('hst', S, 750, 1260, 192, 8, 6.4, 8110, smooth=1.2); c.H += .8 * np.sin(np.pi * S01(c.y / 8)) ** .5; [stitches(c, [(-2, y), (194, y)], (0,)) for y in (1.7, 6.3)]; hide(Z, 1.05, .96)
    F, c = pnt('gcf', S, 18, 1350, 256, 7, 7.6, 8111, True, 1.2); q = np.random.default_rng(3); c.H += .7 * np.sin(np.pi * S01(c.y / 7)) ** .5; [c.fold((x + q.uniform(-1, 1), -1), (x + q.uniform(-1.4, 1.4), 8), w=1.3, amp=1.1 * q.uniform(.6, 1.2), taper=(.3, .3)) for x in np.arange(0, 256, 5.2)]; stitches(c, [(-2, 5.2), (258, 5.2)], (0,)); fine(F, 1.04, .9, twill=.012)
    # skin: white, so the colour of the player stays true (one patch, see hq_sandshared_neutral.json)
    N, c = pnt('foot', S, 1862, 440, 48, 40, 3.4, 8112, False, 1.6, '#ffffff'); c.D *= 1 - .10 * np.exp(-((c.y - 8) / 3) ** 2); N.done(weave=0, dirt=0, wear=0, sun=.05, rough=.62); toe_paint(S, 1862, 590, 8113)
    r = np.random.default_rng(45); A, c = split('gsh', S, [(18, 1440), (850, 1440)], 256, 72, 6.2, 8101, 2.6); c.ripple(.34, 10, 5)          # SandGatherLegShort; its cuff reads 'gcf'
    for q in ((118, 8, 92, 22), (122, 16, 98, 38), (198, 8, 226, 20), (194, 18, 216, 38), (74, 28, 92, 38), (232, 30, 216, 44), (20, 30, 36, 42), (108, 42, 88, 50), (150, 44, 172, 40)): crease(c, *q, 1.7, 2.5, .10)
    for x, y, d in ((14, 67, 9), (40, 68, -8), (70, 67, 8), (92, 68, -9), (118, 67, -7), (146, 68, 9), (176, 67, -8), (204, 68, 8), (232, 67, -7)): c.fold((x, y), (x + d, y - r.uniform(13, 22)), w=2.7, amp=1.9, bend=.05 * np.sign(d), taper=(.42, .04))
    gather(c, 72, 9, 40, 43, 1.3); [seamline(c, [(x, 0), (x, 72)], (1.6, 3.1)) for x in (32, 160)]; s7.calm(c, .35); fine(A, 1.05, .93)
    import json; json.dump([1856, 434, 178, 262], open(f'{R}/models/hq_{S}_neutral.json', 'w'))
B = dict(**two(S, 'SandOpenSandal', 'Leg', opensandal, cr=50), **two(S, 'SandCrossSandal', 'Leg', crosssandal, cr=50), **two(S, 'SandFoot', 'Leg', barefoot, cr=62), **two(S, 'SandShinWrap', 'Leg', shinwrap), **two(S, 'SandGatherLeg', 'Leg', gatherleg), SandGatherHip=(gatherhip, S), **two(S, 'SandGatherLegShort', 'Leg', gathershort))
if __name__ == '__main__': run('sandshared', {S: (2048, 2048)}, [paint_shared], B, [])
