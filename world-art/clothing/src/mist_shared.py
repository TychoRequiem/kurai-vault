"""Shared Mist pieces, sheet 'mistshared' (2048 source, 1024 in the game): MistCuffSandal, MistStripeSleeve, MistStripeShin, MistPinArm, MistPinShin, MistPlainShin, MistMottleLeg (ends y -.312), MistMottleLegShort (-.162), MistMottleHip, MistWaistWrap, MistCordShin (limb parts R and L).
Not here: toes and instep = SandFoot of 'sandshared'. Shapes of sole, toe strap, gathered leg and hip come from sand_shared.py (imported, not changed); they read the paintings below by the same names."""
from hd import *
import sand_shared as ss, sand_07hd as s7
S = 'mistshared'; YT, YW = 1.02, -.72          # striped sleeve: top, wrist
SHT, SHB = .06, -.535          # all shin pieces: top (under the trousers), bottom (inside the sandal cuff)
AT, AB = .20, -.84          # pinstriped arm piece
WY, WB = -.08, -.50          # waist wrap
TA = [.02, .5, .985, 1.015, 1.35, 1.68, 1.985, 2.015, 2.5, 2.985, 3.015, 3.35, 3.7, 3.985, 4.02]
TS = [.02, .5, .985, 1.015, 1.5, 1.985, 2.015, 2.5, 2.985, 3.015, 3.5, 3.985, 4.02]          # shins and cuff: close to the corners, no skin between the legs
# ---------------------------------------------------------------- sandal: closed heel up to a plain cuff, open instep
UT, UB = -.545, -.880; CT = np.array([2.05, 2.24, 2.36, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 4.64, 4.76, 4.95])
def uptop(t): return np.interp(np.abs(np.asarray(t, float) - 3.5), [0, 1.0, 1.14, 1.26, 1.37, 1.45], [UT, UT, -.610, -.700, -.800, -.866])
def upper(M):
    k = lambda y: (UT - np.mean(y)) / (UT - UB); sheet(M, P['hcu'], .5, .5, CT, [UT, -.71, UB], lambda t, y: rnd(np.asarray(t, float) % 4, lerp(.050, .066, k(y)), .6), UT, gain=.5, tuck=(1, 0), ends=(1, 1), yf=lambda t, y: lerp(uptop(t), UB, k(y)), uf=lambda t: (np.asarray(t, float) - 2.0) * 64)
def cuff(M): sheet(M, Half(P['ast']), .5, .5, TS, [-.455, -.468, -.594, -.607], limb_off([(-.455, .070), (-.468, .086), (-.594, .088), (-.607, .070)], .62), -.455, gain=.5, tuck=(1, 1), kv=10 / (.152 * 64))
def sandal_(M):
    ss.sole(M); upper(M); cuff(M); p = P['tbd']; a = np.radians([-2, 9, 26, 55, 90, 125, 154, 171, 182]); G = []
    for d, up in ((.590, .004), (.596, .028), (.665, .033), (.732, .028), (.739, .004)): G.append(ss.foot(a, d, up) - np.outer(np.sin(a) < .05, [0, .012, 0]))
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G[2], axis=0), axis=1))] * 64; face(M, G, p.uv(1 + L, 0)[0], p.uv(0, np.array([.5, 1.6, 8.5, 15.4, 16.5]))[1], (0, 1, 0))
# ---------------------------------------------------------------- sleeve, arm piece, shins
SLV = [(1.02, .022), (.90, .040), (.60, .050), (.35, .054), (.10, .056), (-.25, .044), (-.58, .034), (-.61, .042), (-.70, .042), (YW, .032)]
def sleeve(M):
    p = Half(P['str']); G = sheet(M, p, .5, .5, TA, [1.02, .93, .78, .55, .32, .14, 0, -.20, -.42, -.59, -.612, YW], limb_off(SLV, .5), YT, gain=lambda y: .8 * float(S01((1.0 - np.mean(y)) / .14)), line=2, th=.026)
    r = G[0]; flat(M, [r, r * [.90, 1, .90] + [0, .020, 0], r * [0, 1, 0] + [0, .026, 0]], P['str'], (0, 1, 0), 47, (64, 49))          # the top reads the striped part, nearly true scale
def tube(name, y0, y1, ys, off, v0=0., kv=1., gain=.8): return lambda M: sheet(M, Half(P[name]), .5, .5, TS, [y0, *ys, y1], limb_off(off, .9), y0, gain=gain, tuck=(1, 1), v0=v0, kv=kv)
SH = [(SHT, .036), (-.10, .042), (-.30, .042), (-.44, .040), (SHB, .034)]; SY = [-.06, -.18, -.30, -.42]
stripeshin = tube('str', SHT, SHB, SY, SH, 27., 1.25)
pinshin = tube('pin', SHT, SHB, SY, SH, 12.)
plainshin = tube('pln', SHT, SHB, SY, SH)
cordshin = tube('cor', SHT, SHB, [-.02, -.10, -.18, -.26, -.34, -.42, -.48], [(SHT, .040), (-.10, .046), (-.30, .045), (SHB, .036)], gain=.7)
pinarm = tube('pin', AT, AB, [.186, .08, -.04, -.18, -.36, -.56, -.74, -.826], [(AT, .036), (.186, .044), (0, .046), (-.35, .040), (-.60, .042), (-.826, .046), (AB, .034)])
# ---------------------------------------------------------------- mottled trousers (shapes of Sand), waist wrap
def mottleshort(M):
    """for 17: lower end y -.162, as SandGatherLegShort. Reads the painting of the long one, pressed together a little: no new place on the sheet"""
    p = P['gat']; G = limb2(M, p, ss.TL, [1.0, .84, .60, .36, .16, .04, -.04, -.085, -.10], limb_off(ss.SHORT, .5), 1.0, gain=.95, tuck=(0, 1), kv=1.03 * 1.25 / 1.10); capring(M, p, G[0]); sheet(M, P['gcf'], .5, .5, ss.TL + [4.02], [-.080, -.092, -.150, -.162], limb_off([(-.080, .062), (-.092, .082), (-.150, .080), (-.162, .062)], .6), -.080, gain=.7, tuck=(1, 1), kv=7 / (.082 * 64))
def mottlehip(): M = s7.sandhip(); M.name = 'MistMottleHip'; return M
def waist():
    M = Mesh('MistWaistWrap', 'Torso'); T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]; WP = [(WY, .108), (WY - .02, .122), (-.20, .126), (-.36, .128), (WB + .02, .124), (WB, .104)]
    sheet(M, P['wst'], 1, .5, T, [WY, WY - .02, -.17, -.25, -.33, -.41, WB + .02, WB], lambda t, y: s7.pk(WP, y) + .014 * np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2), WY, gain=.75, tuck=(1, 1)); return M.finish(56)
# ---------------------------------------------------------------- paint
GRD = .79          # cloth between the patches of the mottled trousers
BAND = np.array([.613, .627, .677])          # dark band = this part of the dye: #6a6e82 gives #414558
def blotch(c, L):
    """vague lighter dye patches: L = (x, y, half width, half height). The patches have the usual brightness, the cloth around them is darker, both fully dyed: dye #757a8c gives cloth #666a7c with patches #757a8c"""
    g = np.full_like(c.H, -9.); w = c.w
    for x, y, rx, ry in L: dx = (c.x - x + w / 2) % w - w / 2; g = np.maximum(g, 1.15 - np.hypot(dx / rx, (c.y - y) / ry))
    n = .19 * c.noise(5.0, 6.5) + .05 * c.noise(2.0, 2.6); m = sstep(.30, .52, g + n * sstep(-.5, .2, g)); m = c.blur(m, .6) * (.90 + .10 * np.clip(.5 + .4 * c.noise(7, 9), 0, 1)); c.C = np.clip(c.C * lerp(GRD, .995, m)[..., None], 0, 1)
def paint_shared():
    r = np.random.default_rng(45); A, c = split('gat', S, [(18, 8), (822, 8)], 256, 82, 6.0, 9101, 2.6); c.ripple(.34, 10, 5)
    blotch(c, [(80, 14, 18, 13), (110, 43, 17, 14), (12, 22, 19, 15), (52, 50, 19, 15), (246, 16, 18, 14), (207, 49, 20, 16), (160, 22, 19, 14)])
    for q in ((118, 8, 92, 22), (122, 16, 98, 38), (198, 8, 226, 20), (194, 18, 216, 38), (74, 28, 92, 38), (232, 30, 216, 44), (20, 34, 36, 48), (108, 50, 86, 58), (150, 52, 172, 46)): crease(c, *q, 1.7, 2.5, .10)
    for x, y, d in ((14, 77, 9), (40, 78, -8), (70, 77, 8), (92, 78, -9), (118, 77, -7), (146, 78, 9), (176, 77, -8), (204, 78, 8), (232, 77, -7)): c.fold((x, y), (x + d, y - r.uniform(13, 22)), w=2.7, amp=1.9, bend=.05 * np.sign(d), taper=(.42, .04))
    gather(c, 82, 9, 40, 43, 1.3); [seamline(c, [(x, 0), (x, 82)], (1.6, 3.1)) for x in (32, 160)]; s7.calm(c, .35); fine(A, 1.05, .93)
    h = (s7.HT + 1 + s7.RH * np.sin(s7.HA[-1])) * 64; X, c = pnt('shp', S, 18, 520, 384, h, 4.0, 9102, True, 2.4); c.ripple(.28, 9, 6); blotch(c, [(62, 32, 22, 14), (146, 50, 19, 12), (262, 27, 22, 14), (338, 48, 19, 12), (6, 38, 19, 13)])
    m = c.rect(-9, -3, 393, 8); c.layer(m, CLO, 1.1, keep=.6, shadow=.65); c.C = c.C * lerp(1., GRD + .04, m)[..., None]; c.hem(m, 1.1, .6); stitches(c, [(-2, 6.4), (386, 6.4)], (0,)); gather(c, 8, -12, 24, 71, .9)
    [seamline(c, [(x, 8), (x, h + 3)], (1.6,), .5, .7, .42) for x in (32, 128, 224, 320)]; [crease(c, *q, 1.3, 2.8, .10) for q in ((120, 30, 92, 44), (136, 30, 164, 44), (312, 30, 284, 44), (328, 30, 356, 44))]; s7.calm(c, .35); fine(X, 1.02, 1.05, celshade=.24)
    F, c = pnt('gcf', S, 18, 1985, 256, 7, 7.2, 9103, True, 1.2); q = np.random.default_rng(3); c.H += .7 * np.sin(np.pi * S01(c.y / 7)) ** .5; [c.fold((x + q.uniform(-1, 1), -1), (x + q.uniform(-1.4, 1.4), 8), w=1.3, amp=1.1 * q.uniform(.6, 1.2), taper=(.3, .3)) for x in np.arange(0, 256, 5.2)]; stitches(c, [(-2, 5.2), (258, 5.2)], (0,)); c.C = c.C * (GRD + .04); fine(F, 1.04, .9, twill=.012)
    # stripes: a darker tone of the dye itself, soft edges, a little uneven. Canvas = half way round (front middle 64, outside 128, inside 0)
    B_, c = pnt('str', S, 18, 812, 128, 112, 6.1, 9104, False, 2.2); wv = c.y + .55 * np.sin(c.x / 128 * np.pi * 2 + 1) + .22 * c.noise(6, 9); s_ = np.zeros_like(c.H)
    for i in range(6): y0 = 14.0 + 15.8 * i; s_ = np.maximum(s_, sstep(y0 - .5, y0 + .5, wv) * sstep(y0 + 8.1, y0 + 7.1, wv))
    c.C = c.C * lerp(np.ones(3), BAND, s_[..., None]); c.ripple(.26, 8, 7)
    for q in ((112, 58, 84, 66), (110, 68, 82, 71), (18, 60, 44, 67), (120, 24, 98, 34), (16, 90, 40, 95), (108, 92, 88, 98), (8, 26, 28, 36)): crease(c, *q, 1.3, 2.6, .10)
    v = (YT + .60) * 64; m = c.rect(-3, v, 131, 120); c.layer(m, CLO, .9, keep=.5, shadow=.5); c.hem(m, 1., .6); ink(c, [(-2, v), (130, v)], .45, .36); stitches(c, [(-2, v + 5.6), (130, v + 5.6)], (0,)); fine(B_, 1.04, .94, celshade=.26)
    # pinstripes: thin light threads, faint; not coloured by the dye
    N, c = pnt('pin', S, 850, 812, 128, 67, 6.1, 9105, False, 2.0); c.ripple(.24, 8, 7)
    for q in ((112, 15, 86, 22), (110, 24, 84, 26), (18, 16, 42, 23), (112, 50, 92, 56), (14, 48, 34, 54)): crease(c, *q, 1.2, 2.6, .10)
    u = c.x + .25 * np.sin(c.y / 9 + 1); n = 16; d = (u / 128 * n % 1 - .5) * 128 / n; g = np.exp(-(d / .30) ** 2); c.C = lerp(c.C, rgb('#e4e9ff'), g[..., None]); c.T = c.T * (1 - .07 * g); [stitches(c, [(-2, y), (130, y)], (0,)) for y in (2.4, 64.0)]; fine(N, 1.04, .94, celshade=.26)
    L_, c = pnt('pln', S, 850, 1252, 128, 38.1, 5.2, 9106, False, 2.0); c.ripple(.28, 7, 8)
    for q in ((112, 10, 84, 16), (18, 12, 44, 17), (110, 24, 80, 28), (20, 26, 48, 29), (96, 31, 66, 34)): crease(c, *q, 1.3, 2.6, .10)
    fine(L_, 1.04, .94, celshade=.28)
    # linen with crossed cords
    W, c = pnt('cor', S, 850, 1482, 128, 38.1, 7.0, 9107, False, 1.0, CLO, 1); bandage(c, 5, 31, 3.0); c.D = lerp(1., c.D, .55); s7.calm(c, .3)
    for k in range(-1, 4):
        for q in (1, -1):
            f = 10.2 + 15 * k + q * 7.5 * np.cos(np.pi * c.x / 128); sl = np.sqrt(1 + (7.5 * np.pi / 128 * np.sin(np.pi * c.x / 128)) ** 2); e = np.abs(c.y - f) / sl; m = sstep(1.20, .95, e); c.layer(m, '#2e2f35', .9, tint=0, shadow=.6, sr=1.0); c.H += .5 * np.exp(-(e / .75) ** 2)
    fine(W, 1.04, .98, twill=.018, celshade=.10, wear=.20, dirt=.03)
    # waist wrap: turns that lie over each other, slightly slanting
    U_, c = pnt('wst', S, 18, 1836, 384, (WY - WB) * 64, 4.8, 9108, True, 1.7); c.ripple(.32, 3, 11); r = np.random.default_rng(12)
    for i, (y0, a, ph) in enumerate(((17.6, 1.3, .6), (8.2, 1.7, 2.4), (-6, 0, 0))): yy = y0 + a * np.sin(c.x / 384 * 2 * np.pi + ph) + .4 * np.sin(c.x / 384 * 6 * np.pi + ph * 2); m = sstep(-.25, .25, c.y - yy) * sstep(12.4, 11.8, c.y - yy) if i < 2 else sstep(9.8, 9.2, c.y); c.layer(m, CLO, 1.1, keep=.35, shadow=.50, sr=2.2); c.D *= 1 - .26 * np.exp(-((c.y - yy) / .45) ** 2) * (i < 2)
    m = c.poly([(40, 25), (178, -4), (196, 6.5), (52, 40)], .4); c.layer(m, CLO, 1.0, keep=.3, shadow=.50, sr=2.2); ink(c, [(40, 25), (178, -4)], .45, .26); ink(c, [(52, 40), (196, 6.5)], .45, .30)
    for x, y in ((20, 13), (214, 20), (262, 12), (318, 21), (352, 6), (96, 20)): c.fold((x, y), (x + 38, y + 1.5), w=2.4, amp=.8, taper=(.3, .3))
    s7.calm(c, .3); fine(U_, 1.05, .94, celshade=.22, wear=.30, dirt=.03)
    # leather
    T, c = pnt('trd', S, 1690, 24, 80, 104, 3.8, 9109, False, .8); ring_ = lambda f: [((x * f + .625) * 64, (z * f + (1 - f) * -.13 + 1.0) * 64) for x, _, z in ss.solering(.074, 0)]; yh = (.02 + 1.0) * 64; m = sstep(yh - .4, yh + .4, c.y); c.layer(m, CLO, 1.4, keep=1, shadow=.7, sr=1.6); ink(c, [(-2, yh), (82, yh)], .6, .5); ink(c, ring_(.90), .7, .45); stitches(c, ring_(.90), (0,), long=3.2, gap=1.8, h=.5); c.D *= .74; ss.hide(T, 1., 1.)
    E, c = pnt('bed', S, 1690, 450, 80, 104, 1.9, 9110, False, .8); c.D *= .86; ss.hide(E, 1., 1., pad=8)
    H, c = pnt('hcu', S, 18, 1520, 192, 22, 4.1, 9111, smooth=1.6); t = np.linspace(2.02, 4.98, 80); q = list(zip((t - 2.0) * 64, (UT - uptop(t)) * 64)); c.ripple(.22, 5, 6); d, _, _ = c.dist(q); stitches(c, q, (2.2,)); c.D *= 1 - .35 * np.exp(-(d / .7) ** 2); [seamline(c, [(x, 0), (x - e, 22)], (1.7 * np.sign(e),), .5, .8, .42) for x, e in ((70, 5), (122, -5))]; ss.hide(H, 1.04, .88)
    A, c = pnt('ast', S, 18, 1640, 128, 10, 6.2, 9112, smooth=1.4); c.H += 1.2 * np.sin(np.pi * S01(c.y / 10)) ** .5; c.ripple(.25, 2, 9); stitches(c, [(-2, 7.9), (130, 7.9)], (0,)); ink(c, [(-2, .9), (130, .9)], .4, .25); ss.hide(A, 1.05, .93)
    L, c = pnt('sol', S, 18, 1732, 128, 10, 6.2, 9113, smooth=.8); ink(c, [(-2, 4.6), (130, 4.6)], .5, .55); c.seam([(-2, 4.6), (130, 4.6)], .6, .4, False); stitches(c, [(-2, 2.7), (130, 2.7)], (0,)); c.D *= .86 - .10 * sstep(4.4, 4.9, c.y); ss.hide(L, 1., .92)
    B, c = pnt('tbd', S, 1545, 1266, 92, 17, 5.1, 9114, smooth=1.4); c.ripple(.2, 6, 4); c.H += .9 * np.sin(np.pi * S01(c.y / 17)) ** .5; [stitches(c, [(-2, y), (94, y)], (0,)) for y in (3.2, 13.8)]; [ink(c, [(-2, y), (94, y)], .4, .28) for y in (1.6, 15.4)]; ss.hide(B, 1.05, .96)
B = dict(**two(S, 'MistCuffSandal', 'Leg', sandal_, cr=50), **two(S, 'MistStripeSleeve', 'Arm', sleeve), **two(S, 'MistStripeShin', 'Leg', stripeshin), **two(S, 'MistPinArm', 'Arm', pinarm), **two(S, 'MistPinShin', 'Leg', pinshin), **two(S, 'MistPlainShin', 'Leg', plainshin),
         **two(S, 'MistMottleLeg', 'Leg', ss.gatherleg), MistMottleHip=(mottlehip, S), MistWaistWrap=(waist, S), **two(S, 'MistCordShin', 'Leg', cordshin), **two(S, 'MistMottleLegShort', 'Leg', mottleshort))
if __name__ == '__main__': run('mistshared', {S: (2048, 2048)}, [paint_shared], B, [])
