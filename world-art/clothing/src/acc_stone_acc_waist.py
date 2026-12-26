"""stone_acc_waist 2026-12-26: waist, back, leg and carried accessories of Stone 19 to 24 and 60 to 65 (<nr>-hd-accessories.png). One new sheet, stone_acc_waist: painted at 2048, 1024 in the game.
build_stw.ps1 [-Paint] [-Looks 19,23_big ..]      tools: acc_mist_acc_waist.py (cords, belts, straps). Follows CLOTHING-STANDARD.md, not the drawing, where they differ.
All on the torso; + x = wearer's right, + z = behind. Distances off the body: python clear_stw.py. Below y -.40 to -.50 most of these outfits have moving cloth: nothing hangs lower there.
Leather straps ('nar', 'wst'), pouches, blanket and sack take the dye; 'lfx', rope, wood, bamboo, clay, iron have their own colour."""
import acc_mist_acc_waist as W
from acc_mist_acc_waist import *
A = W.A; C4 = W.C4; Q = A.Q = 'stone_acc_waist'; SETS.clear()
A.SPEC = SPEC = dict(nar=(150, 8, 6.4), lfx=(150, 8, 6.4), wst=(150, 11, 6), crd=(96, 8, 6.2), rop=(128, 10, 6.2), dcd=(64, 8, 6.4), irn=(48, 8, 6.4), peg=(40, 14, 7), hrn=(24, 14, 7), pch=(33, 26, 11), pfl=(34, 19, 11), hfl=(30, 24, 11),
                     sck=(92, 44, 6.2), cly=(80, 46, 6), tub=(48, 74, 6.4), cap=(54, 16, 6.4), blk=(84, 84, 5.4), spi=(64, 14, 6.2), cnt=(24, 24, 9), crm=(96, 14, 6.4), plt=(128, 17, 6.4), shd=(80, 80, 6), srm=(160, 9, 6), flp=(26, 50, 7.6),
                     wkr=(128, 64, 5.4), brm=(128, 8, 6.2), stf=(150, 10, 6), lac=(46, 20, 7.6), bam=(48, 82, 6.4))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
DARK, CRD, HEMP, PEG, OAK, OAKD, IRN, BAMB, BONE = '#35261e', '#3b2c22', '#6e5e45', '#6b5844', '#5c4229', '#3a2919', '#6a6e72', '#7a6a40', '#b9b09b'
S_ = lambda c, y: np.sin(np.pi * S01(c.y / c.h)) ** .5
def tone(c, a=.06, sx=6, sy=6): c.C = np.clip(c.C * (1 + (a * c.noise(sx, sy))[..., None]), 0, 1)
# ---------------------------------------------------------------- paint
def paint_straps():
    for n, sd, col, t in (('nar', 7101, HIDE, 1), ('lfx', 7102, DARK, 0), ('wst', 7103, HIDE, 1)):
        p, c = new(n, sd, False, 1.1, col, t); c.Cl = 1 - t; calm(c, .7); w, h = c.w, c.h; c.H += .8 * S_(c, h); [row(c, [(-2, y), (w + 2, y)]) for y in (1.6, h - 1.6)]; lea(p, 1.04, .95)
    for n, sd, col, m in (('crd', 7104, CRD, 21), ('dcd', 7106, CLO, 14)): p, c = new(n, sd, True, 1.0, col, int(n == 'dcd')); c.Cl = 1; q = (c.x * m / c.w + c.y / 9) % 1; c.H += 1.2 * np.sin(np.pi * q) ** .6 + 1. * np.sin(np.pi * S01(c.y / c.h)); c.D *= 1 - .36 * np.exp(-(np.minimum(q, 1 - q) / .11) ** 2); p.done(weave=.03, dirt=.08, wear=.4, rough=.85, pad=14)
    p, c = new('rop', 7105, True, 1.0, HEMP, 0); c.Cl = 1; q = (c.x * 32 / c.w + c.y / 10) % 1; c.H += .8 * np.sin(np.pi * q) ** .7 + .9 * np.sin(np.pi * S01(c.y / c.h)); c.D *= 1 - .26 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); tone(c, .05, 5, 5); p.done(weave=.03, dirt=.08, wear=.4, rough=.85, pad=14)
    p, c = new('irn', 7107, False, .8, IRN, 0); c.M[:] = 1; c.H += .05 * c.noise(3, 3); tone(c, .05, 3, 3); p.done(dirt=.10, wear=.3, pad=14)
def paint_pouches():
    p, c = new('pch', 7110, False, 1.5, HIDE); calm(c, 1.); w, h = c.w, c.h; row(c, [(1.9, -2), (1.9, h - 3.4), (3.6, h - 1.9), (w - 3.6, h - 1.9), (w - 1.9, h - 3.4), (w - 1.9, -2)]); [crease(c, *q) for q in ((5, 21, 12, 18, .6, 1.8), (28, 22, 21, 19, .5, 1.7))]; c.D *= 1 - .28 * sstep(20.5, 16, c.y); lea(p, 1.04, .92)
    p, c = new('pfl', 7111, False, 1.3, HIDE); calm(c, .9); w, h = c.w, c.h; row(c, [(1.8, -2), (1.8, h * .62), (4.4, h - 3.4), (10, h - 2.), (w / 2, h - 1.8), (w - 10, h - 2.), (w - 4.4, h - 3.4), (w - 1.8, h * .62), (w - 1.8, -2)]); [crease(c, *q) for q in ((7, 5, 13, 8, .5, 1.8), (27, 4, 23, 8, .45, 1.7))]; lea(p, 1.08, 1.0)
    p, c = new('hfl', 7112, False, 1.3, HIDE); calm(c, .9); w, h = c.w, c.h; row(c, [(1.8, -2), (1.8, h * .50), (w * .5, h - 2.4), (w - 1.8, h * .50), (w - 1.8, -2)]); [crease(c, *q) for q in ((6, 6, 12, 10, .5, 1.8), (24, 5, 20, 10, .45, 1.7))]; lea(p, 1.08, 1.0)
def paint_bits():
    p, c = fib('peg', 7120, PEG, 12, .55); fin(p, .68); p, c = fib('stf', 7122, OAK, .7, 14); [ink(c, [(x, y), (x + 24, y + d)], .22, .3) for x, y, d in ((6, 3, .8), (52, 7, -.7), (98, 4, .5))]; fin(p, .72)
    p, c = new('hrn', 7121, True, .8, BONE, 0); tone(c, .06, 2, 8); c.C = lerp(c.C, c.C * .62, sstep(9, 14, c.y)[..., None]); fin(p, .55)
def paint_cloths():
    p, c = new('sck', 7130, True, 1.7); c.Cl = 1; y = at(SCK, 4, c.h); q = c.x / c.w * 2 * np.pi; e = np.where(c.y < y, np.exp(-((c.y - y) / 5) ** 2), np.exp(-(c.y - y) / (8 + 3 * np.sin(3 * q + 1)))); g = np.sin(14 * q + .9 * np.sin(4 * q)); c.H += 1.5 * e * g; c.D *= 1 - .28 * e * sstep(.1, -.8, g); ringline(c, y, 1.6, .35); [crease(c, *k) for k in ((14, y + 24, 26, y + 18, .45, 2.6), (60, y + 25, 48, y + 19, .45, 2.6))]
    seamline(c, [(30, y + 3), (30, c.h + 2)], (1.5,), .5, .5, .35); fine(p, 1.08, .90)
    p, c = new('blk', 7131, True, 2.0); c.Cl = 1; w, h = c.w, c.h; c.ripple(.35, 10, 9)
    for s in (1, -1):          # the bands pull the cloth in: soft folds away from them
        y0 = h * (.5 + s * .26)
        for x, d, L in ((8, 1, 15), (27, -1, 13), (46, 1, 16), (66, -1, 14)): crease(c, x, y0 + d * 2, x + 5, y0 + d * L, .7, 2.6)
    seamline(c, [(70, -2), (70, h + 2)], (1.6,), .6, .7, .45); fine(p, 1.05, .98)
    p, c = new('spi', 7132, True, .9); c.Cl = 1; [ink(c, [(-2, y), (66, y + 2.6)], .34, .50) for y in (-1.2, 1.4, 4.0, 6.6, 9.2)]; c.D *= 1 - .3 * sstep(10, 14, c.y); fine(p, .98, .92, celshade=0)
def paint_woods():
    p, c = fib('tub', 7140, OAK); [ink(c, [(x, -2), (x, c.h + 2)], .28, .30) for x in (7, 19, 28, 41)]; fin(p, .72)
    p, c = new('cap', 7141, True, 1.0, HIDE); calm(c, .7); [row(c, [(-2, y), (c.w + 2, y)]) for y in (c.h * .36, c.h * .92)]; lea(p, 1.05, .93)
    p, c = fib('cnt', 7142, OAK, 2.2, 12); [(ink(c, [(x, -2), (x, 26)], .22, .55)) for x in (4.6, 9.4, 14.6, 19.4)]; r = np.random.default_rng(3).uniform(-.10, .10, 5); c.C = np.clip(c.C * (1 + r[np.digitize(c.x, (4.6, 9.4, 14.6, 19.4))])[..., None], 0, 1); q = np.hypot(c.x - 12, c.y - 12); c.D *= 1 - .35 * sstep(9.2, 11.2, q); fin(p, .72)
    p, c = fib('crm', 7143, OAKD, .7, 12); [ink(c, [(-2, y), (98, y)], .3, .4) for y in (2.6, 11.4)]; fin(p, .7)
    p, c = fib('shd', 7144, OAK, 2.4, 22, 1.1); E = (12, 25, 37, 48, 59, 70); [ink(c, [(x, -2), (x, 82)], .35, .62) for x in E]; r = np.random.default_rng(8).uniform(-.11, .11, 7); c.C = np.clip(c.C * (1 + r[np.digitize(c.x, E)])[..., None], 0, 1); c.H -= sum(.9 * np.exp(-((c.x - x) / .5) ** 2) for x in E); q = np.hypot(c.x - 40, c.y - 40); c.D *= 1 - .38 * sstep(32, 38, q); fin(p, .74)
    p, c = new('srm', 7145, True, .9, IRN, 0); c.M[:] = 1; tone(c, .08, 4, 3); c.H += .06 * c.noise(2, 2)
    for i in range(10): d = np.hypot(c.x - 8 - 16 * i, c.y - 4.6); c.D *= 1 - .45 * np.exp(-((d - 1.55) / .4) ** 2); c.H += 1.3 * np.clip(1 - (d / 1.45) ** 2, 0, 1) ** .5; c.C = np.clip(c.C * (1 + .22 * sstep(1.4, 1.1, d))[..., None], 0, 1)
    p.done(dirt=.12, wear=.4, pad=14)
    p, c = fib('lac', 7146, '#231a1b', 14, .5, .6); w, h = c.w, c.h; d = np.minimum(np.minimum(c.x, w - c.x), np.minimum(c.y, h - c.y)); tone(c, .06, 9, 2); k = sstep(.9, .3, d + .35 * c.noise(2.5, 2.5)); c.C = lerp(c.C, rgb('#4a3626'), (.75 * k)[..., None]); fin(p, .52)
    p, c = fib('bam', 7147, BAMB); [ringline(c, at(BAM, i, c.h), .6, .5) for i in (3, 6)]; k = sstep(.6, 1.6, c.noise(16, 4)); c.C = np.clip(c.C * (1 - .16 * k)[..., None], 0, 1); fin(p, .7, 1.05, .96)
def paint_rest():
    p, c = new('cly', 7150, True, 1.6, '#4f3026', 0); m = c.noise(6, 5); c.C = np.clip(c.C * (1 + (.09 * m + .05 * c.noise(1.4, 1.4))[..., None]), 0, 1); c.H += .06 * c.noise(2, 2); [ringline(c, y, .5, .12) for y in (16, 24, 33)]; fin(p, .72, 1.08, .88)
    p, c = new('plt', 7151, True, .9, HEMP, 0); c.Cl = 1; h = c.h / 3; y = c.y % h; j = np.floor(c.y / h); u = c.x / 8 + .5 * j          # three plaits side by side
    s = y / h; a = (u + .55 * np.abs(s - .5)) % 1; b = (u + .5 + .55 * np.abs(s - .5)) % 1; q = np.where(s < .5, a, b); c.H += 1.7 * np.sin(np.pi * S01(s)) ** .7 + 1.2 * np.sin(np.pi * q) ** .6; c.D *= 1 - .40 * np.exp(-(np.minimum(q, 1 - q) / .09) ** 2); c.D *= 1 - .45 * np.exp(-(np.minimum(y, h - y) / .5) ** 2); c.D *= 1 - .22 * np.exp(-((s - .5) / .05) ** 2); f = (q * 5) % 1; c.D *= 1 - .10 * np.exp(-(np.minimum(f, 1 - f) / .15) ** 2); tone(c, .06, 5, 4); p.done(weave=.03, dirt=.08, wear=.4, rough=.85, pad=14)
    p, c = new('flp', 7152, False, 1.6, HIDE); calm(c, 1.1); w, h = c.w, c.h; o = [(1.8, 6), (4, 1.8), (w - 4, 1.8), (w - 1.8, 6), (w - 1.8, h * .84), (w / 2, h - 2.2), (1.8, h * .84), (1.8, 6)]; row(c, o); [crease(c, *q) for q in ((5, 18, 13, 14, .6, 2.), (21, 30, 12, 26, .5, 2.))]; lea(p, 1.08, .92)
    # basket: flat strips, over and under standing splints
    p, c = new('wkr', 7153, True, .8, BAMB, 0); a, b = 128 / 26, 3.4; i, j = np.floor(c.x / a), np.floor(c.y / b); u, v = c.x / a % 1, c.y / b % 1; over = (i + j) % 2 < 1; c.H += np.where(over, 1.1 * np.sin(np.pi * v) ** .5 * (.5 + .5 * np.sin(np.pi * u)), .5 * np.sin(np.pi * u) ** .6); c.D *= np.where(over, 1 - .42 * np.exp(-(np.minimum(v, 1 - v) / .13) ** 2) - .20 * np.exp(-(np.minimum(u, 1 - u) / .10) ** 2), .72 - .22 * np.exp(-(np.minimum(u, 1 - u) / .14) ** 2))
    r = np.random.default_rng(62).uniform(-.10, .10, 64); c.C = np.clip(c.C * (1 + r[(j % 64).astype(int)] + .5 * r[(i * 7 % 64).astype(int)])[..., None], 0, 1); clean(p, 1.05, .92, dirt=.05, rough=.80, pad=14, weave=0)
    p, c = new('brm', 7154, True, .9, '#87784f', 0); g = c.noise(.6, 14); c.H += .12 * g; tone(c, .06, 14, .8); m = sstep(1.7, 1.4, np.abs((c.x + 8) % 16 - 8)); c.layer(m, '#6a5b40', .7, tint=0, shadow=.5); clean(p, 1.05, .95, dirt=.05, rough=.78, pad=14, weave=0)
PAINTERS = [paint_straps, paint_pouches, paint_bits, paint_cloths, paint_woods, paint_rest]
SCK = [(.150, .004), (.175, .060), (.188, .092), (.155, .078), (.128, .048), (.098, .080), (.045, .150), (-.030, .192), (-.100, .188), (-.150, .140), (-.172, .06), (-.175, .004)]
BAM = [(.62, .100), (.614, .108), (.225, .105), (.210, .116), (.195, .105), (-.195, .105), (-.210, .116), (-.225, .105), (-.614, .108), (-.62, .100)]
CLY = [(.198, .034), (.186, .066), (.165, .068), (.150, .050), (.120, .098), (.062, .150), (-.010, .168), (-.080, .150), (-.135, .100), (-.160, .045), (-.162, .004)]
# ---------------------------------------------------------------- mesh
VERT = [(.098, .010), (.090, .024), (.0, .028), (-.090, .023), (-.098, .009)]          # wooden toggle
def pouch(M, c, size, side=1, fh=.62, pc='pch', fc='pfl', ed=(.60, .82, .97, 1., .97, .82, .60)):
    """leather pouch with a curved flap; c = middle of its back, side 1 = hangs behind, -1 = in front. Gives the map from its own (across, up, out) to the torso"""
    Wd, H, D = size; Rz = E3 if side > 0 else rot_y(180); at_ = lambda x, y, d: A3(*c) + Rz @ A3(x, y, d); pillow(M, P[pc], A3(*c), size, R180 if side > 0 else E3, (5, 5), .5, edge=.88)
    p = P[fc]; fu = np.array([0, .06, .22, .5, .78, .94, 1.]); e = np.array(ed); L = fh * H; v = [(0, .012), (.07, D + .004), (.35, D + .022), (.75, D + .024), (1., D + .018)]
    G = np.array([[at_((a - .5) * (Wd + .024), H / 2 + .012 - max(0, k - .05) * q * L, d - .018 * (abs(a - .5) == .5)) for a, q in zip(fu, e)] for k, d in v]); n = np.broadcast_to(Rz @ A3(0, .15, 1.), G.shape); A.shell(M, fc, G, np.repeat((fu * (p.w - .6) + .3)[None], len(v), 0), np.array([k for k, _ in v])[:, None] * e[None] * (p.h - .8) + .4, n, .020)
    return at_, Rz
def peg(M, at_, Rz, y, D, tall=True, k=.8):
    """wooden toggle, standing or lying, in a leather loop"""
    t = at_(0, y, D + .048); a = Rz @ A3(.06, 1, 0) if tall else Rz @ A3(1, .08, 0); lathe(M, 'peg', t, [(h * k, r * k) for h, r in VERT], axis=a, n=6); w = Rz @ (A3(1, 0, 0) if tall else A3(0, 1, 0)); o = Rz @ A3(0, 0, 1)
    st_(M, 'nar', [t - w * .060 - o * .034, t - w * .032 + o * .008, t + o * .030, t + w * .032 + o * .008, t + w * .060 - o * .034], [o - w * .3, o - w, o, o + w, o + w * .3], .042, .010)
def ringcoil():
    """19: coil of rope in a leather loop, bound at the side, with an iron ring; on its own leather belt"""
    M = Mesh('RingCoil', 'Torso'); girdle(M, 'nar', -.130, .110, .152, .165, .125, 0., 0); c = A3(-.50, -.355, ZB + .105); R = rot_y(184)
    for k, (dx, dy, dz, ra, rb) in enumerate(((0, 0, .058, .130, .128), (.006, -.004, -.012, .165, .160), (-.006, .004, -.076, .140, .138), (.004, -.008, .026, .196, .190))): t = np.linspace(0, 2 * np.pi, 13); hose(M, 'rop', [c + R @ A3(dx + np.cos(q) * ra * (1 + .02 * np.sin(3 * q + k)), dy + np.sin(q) * rb, dz + .010 * np.sin(2 * q + k)) for q in t], .036, 5 if k != 2 else 4, closed=True, sub=0)
    x, z = c[0], c[2]; st_(M, 'nar', [(x, -.110, ZB - .035), (x, -.060, ZB - .012), (x, -.075, ZB + .024), (x, -.140, z + .045), (x, -.200, z + .118), (x, -.262, z + .100), (x, -.285, z + .040)], [(0, .6, -.8), (0, 1, .3), (0, .7, .7), (0, .7, .8), (0, .1, 1), (0, -.6, 1), (0, -1, .3)], .105, .018)
    a = np.radians(-52); u = A3(np.cos(a), np.sin(a), 0); q = c + u * .168; s = A3(-u[1], u[0], 0)          # binding on the lower outer side, with the ring under it
    for d in (-.045, 0, .045): t = np.linspace(0, 2 * np.pi, 8); cord(M, 'rop', [q + s * d + u * np.cos(f) * .078 + A3(0, 0, np.sin(f) * .120 - .008) for f in t], [u * np.cos(f) + A3(0, 0, np.sin(f)) for f in t], .052, .024)
    A.ring3(M, 'irn', q + u * .110 + A3(0, -.030, .060), (.9, .44, 0), (-.35, .72, .60), .072, .072, .0165, 11, 5); return M.finish(54)
def hornpouch():
    """21: tall pouch with a pointed flap, closed with a piece of horn; one broad loop over the belt"""
    M = Mesh('HornPouch', 'Torso'); z = .5 + .150; c = A3(.52, -.205, z); D = .135; at_, Rz = pouch(M, c, (.40, .345, D), 1, .74, 'pch', 'hfl', (.46, .55, .76, 1., .76, .55, .46))
    st_(M, 'nar', [at_(0, .13, .018), at_(0, .20, .014), at_(0, .262, -.006), at_(0, .272, -.030), at_(0, .240, -.075)], [(0, 0, 1), (0, .1, 1), (0, .7, .7), (0, 1, .1), (0, .8, -.6)], .125, .016)
    t = at_(0, -.055, D + .050); lathe(M, 'hrn', t, [(.072, .030), (.066, .035), (.02, .031), (-.040, .021), (-.082, .008), (-.086, .002)], axis=(.28, 1, .05), n=7, bend=lambda h: (.9 * h * h * 4, 0, 0))
    for y in (-.012, .012): A.ring3(M, 'crd', t + A3(0, y - .005, 0), (1, 0, 0), (0, 0, 1), .036, .036, .011, 8, 4)
    hs(M, 'crd', [t + A3(0, -.02, .034), t + A3(.004, -.075, .012), t + A3(-.004, -.125, -.010)], .012); return M.finish(54)
def ropesack():
    """20: small sack on a rope, hangs from the sash under the hem of the cape"""
    M = Mesh('RopeSack', 'Torso'); x = .48; c = A3(x, -.322, .5 + .160 + .172); lathe(M, 'sck', c, SCK, sq=(1, .88), n=14)
    for y in (.118, .140): A.ring3(M, 'rop', c + A3(0, y, 0), (1, 0, 0), (0, 0, 1), .060, .054, .017, 8, 4)
    hs(M, 'rop', [c + A3(-.03, .13, -.03), (x - .06, -.110, .5 + .175), (x - .06, -.045, .5 + .150), (x - .06, -.055, .5 + .07)], .019)          # up into the sash
    hs(M, 'rop', [c + A3(.05, .135, .02), c + A3(.110, .175, .03), c + A3(.200, .130, .04), c + A3(.245, .0, .05), c + A3(.225, -.115, .06), c + A3(.150, -.155, .07)], .019)          # the carrying rope, down to the bottom corner
    knot(M, c + A3(.0, .128, .072), [[(.01, 0, .01), (.030, -.06, .055), (.034, -.130, .094)], [(-.01, 0, .01), (-.030, -.07, .060), (-.044, -.160, .102)]], .034, pc='rop'); return M.finish(54)
def netflask():
    """20: round clay flask in a net of rope, cork; hangs from the sash"""
    M = Mesh('NetFlask', 'Torso'); x = -.48; c = A3(x, -.330, .5 + .160 + .165); lathe(M, 'cly', c, CLY, sq=(1, .95), n=13); lathe(M, 'crm', c, [(.262, .004), (.260, .046), (.190, .040)], n=8)
    rad = lambda y: np.interp(y, [q[0] for q in CLY[::-1]], [q[1] for q in CLY[::-1]]); P3 = lambda a, y: c + A3(np.sin(a) * rad(y), y, np.cos(a) * rad(y) * .95); n = 6
    for lo, hi, ph in ((-.004, .130, 0), (-.138, -.004, 1)):          # two zigzag rounds make the diamonds
        f = [(k / 2, y) for k in range(2 * n) for y in ((hi, (hi + lo) / 2, lo, (hi + lo) / 2)[(2 * k) % 4], (hi, (hi + lo) / 2, lo, (hi + lo) / 2)[(2 * k + 1) % 4])]; a = [(i / 2 + (0 if ph == 0 else 1)) * np.pi / n + .26 for i in range(len(f))]; q = [P3(b, y) for b, (_, y) in zip(a, f)]; q.append(q[0]); cord(M, 'rop', q, [v - c * A3(1, 0, 1) - A3(0, c[1] + .0, 0) for v in q], .040, .020)
    A.ring3(M, 'rop', c + A3(0, .142, 0), (1, 0, 0), (0, 0, 1), .062, .060, .017, 9, 4)
    for s in (1, -1): hs(M, 'rop', [c + A3(s * .062, .140, 0), c + A3(s * .078, .225, -.06), (x + s * .070, -.045, .5 + .150), (x + s * .070, -.055, .5 + .07)], .018)
    return M.finish(54)
def woodcase():
    """22: wooden scroll case with leather ends, slanting over the sash behind, in two leather loops; its carrying strap hangs under it"""
    M = Mesh('WoodCase', 'Torso'); ax = vg.un(A3(1, .20, 0)); r = .108; c = A3(0, -.225, .5 + .158 + r + .012); lathe(M, 'tub', c, [(.60, r), (-.60, r)], axis=ax, n=12)
    for s in (1, -1): lathe(M, 'cap', c, [(.640, .004), (.640, r * .86), (.628, r + .010), (.440, r + .013), (.432, r - .002)], axis=ax * s, n=12); lathe(M, 'peg', c, [(.690, .004), (.688, .046), (.640, .050)], axis=ax * s, n=8); [wind(M, c, ax, s * (.285 + d), r, .042, .020, 10) for d in (-.022, .022)]
    for s in (1, -1): x = s * .17; k = c + ax * x; st_(M, 'nar', [k + A3(0, np.sin(f) * (r + .004), np.cos(f) * (r + .004)) for f in np.linspace(-2.5, 1.35, 7)] + [(k[0], .010, .5 + .155), (k[0], .028, .5 + .120), (k[0], .0, .5 + .06)], [(0, np.sin(f), np.cos(f)) for f in np.linspace(-2.5, 1.35, 7)] + [(0, .5, .8), (0, 1, 0), (0, .8, -.6)], .085, .014)
    e = [c + ax * s * .535 + A3(0, -.055, r + .010) for s in (1, -1)]; [A.ring3(M, 'irn', q + A3(0, -.010, .012), (1, 0, 0), (0, .8, .6), .036, .036, .010, 8, 4) for q in e]
    st_(M, 'nar', [e[0] + A3(0, -.035, .010), c + A3(.36, -.105, r - .01), c + A3(.14, -.215, .040), c + A3(-.12, -.250, .035), c + A3(-.38, -.225, .060), e[1] + A3(0, -.035, .010)], [(0, 0, 1)] * 6, .062, .012); return M.finish(50)
def pack(M, pc, wd, lo, hi, zf, zb, sides=(1, -1), x=.775, top=1.105, y1=-.10, th=.022):
    """carrying straps: from hi (behind, high) over the shoulder beside the collar, down the front, under the arm to lo (behind, low); points for the wearer's right, mirrored for the left. zf, zb = distance off the body in front and behind"""
    f, b = -(.5 + zf), .5 + zb
    for s in sides:
        q = [hi, (x - .13, .900, b + .005), (x - .035, top - .025, .575), (x, top, .30), (x, top, -.30), (x - .02, top - .030, -.590), (x - .03, .880, f), (x - .02, .480, f), (x + .05, y1 + .24, f), (.960, y1 + .03, f + .05), (1.095, y1 - .07, -.48), (1.105, y1 - .09, 0), (1.095, y1 - .09, .44), (.950, y1 - .07, b - .035), lo]
        n = [(0, 0, 1), (0, .3, 1), (0, .75, .65), (0, 1, .1), (0, 1, -.1), (0, .75, -.65), (0, .2, -1), (0, 0, -1), (.1, 0, -1), (.45, 0, -.9), (.9, 0, -.4), (1, 0, 0), (.9, 0, .4), (.35, 0, .9), (0, 0, 1)]; m = A3(s, 1, 1); st_(M, pc, np.array(q) * m, np.array(n) * m, wd, th)
def blanketroll():
    """23: rolled blanket high on the back in two leather bands, on two shoulder straps"""
    M = Mesh('BlanketRoll', 'Torso'); r, L = .205, .66; c = A3(0, .43, .5 + .150 + r); ax = A3(1, 0, 0); lathe(M, 'blk', c, [(L - .015, r * .84), (L, r * .95), (.42, r), (.34, r * .94), (.26, r), (-.26, r), (-.34, r * .94), (-.42, r), (-L, r * .95), (-L + .015, r * .84)], axis=ax, n=14); rollends(M, 'spi', c, ax, L - .012, r * .86, 12)
    pack(M, 'lfx', .125, (.40, .20, .5 + .135), (.36, .60, .5 + .140), .170, .150)
    for s in (1, -1):
        k = c + A3(s * .34, 0, 0); q = np.linspace(0, 2 * np.pi, 13) + 2.6; st_(M, 'lfx', [k + A3(0, np.sin(f), np.cos(f)) * (r * .97) for f in q], [(0, np.sin(f), np.cos(f)) for f in q], .105, .020)
        w = k + A3(0, -.055, r + .020); knot(M, w, [[(0, -.01, 0), (.030, -.060, -.004), (.045, -.130, -.050)], [(0, -.01, 0), (-.034, -.055, -.004), (-.050, -.115, -.044)]], .032)
    return M.finish(50)
def hiproll():
    """63: small blanket roll at the back on the wearer's left, clear of the cloak; two leather bands over the sash"""
    M = Mesh('HipRoll', 'Torso'); r, L = .155, .44; c = A3(-.43, -.330, .5 + .158 + r); ax = A3(1, 0, 0); lathe(M, 'blk', c, [(L - .012, r * .84), (L, r * .95), (.31, r), (.24, r * .93), (.17, r), (-.17, r), (-.24, r * .93), (-.31, r), (-L, r * .95), (-L + .012, r * .84)], axis=ax, n=13, v0=14, v1=70); rollends(M, 'spi', c, ax, L - .010, r * .86, 11)
    for s in (1, -1):
        k = c + A3(s * .24, 0, 0); q = np.linspace(-2.6, 1.45, 10); st_(M, 'lfx', [k + A3(0, np.sin(f), np.cos(f)) * (r * .97) for f in q] + [(k[0], -.050, .5 + .160), (k[0], -.030, .5 + .125), (k[0], -.055, .5 + .06)], [(0, np.sin(f), np.cos(f)) for f in q] + [(0, .5, .8), (0, 1, 0), (0, .8, -.6)], .085, .016)
        knot(M, k + A3(0, -.030, r + .018), [[(0, -.01, 0), (.026, -.050, -.004), (.040, -.105, -.040)], [(0, -.01, 0), (-.030, -.045, -.004), (-.044, -.095, -.034)]], .028)
    return M.finish(50)
def woodcanteen():
    """23: round flat canteen of wood, hangs from the sash by a leather strap"""
    M = Mesh('WoodCanteen', 'Torso'); x = -.50; r = .172; c = A3(x, -.292, .5 + .168 + .062); lathe(M, 'crm', c, [(.050, r - .032), (.064, r - .022), (.064, r - .004), (.050, r), (-.050, r), (-.062, r - .010)], axis=(0, 0, 1), n=16)
    p = P['cnt']; t = np.linspace(0, 2 * np.pi, 17); K = (.004, r - .030); face(M, [c + np.stack([np.cos(t) * k, np.sin(t) * k, 0 * t + z], 1) for k, z in zip(K, (.056, .050))], *p.uv(np.array([12 - np.cos(t) * k / r * 13.4 for k in K]), np.array([12 - np.sin(t) * k / r * 13.4 for k in K])), (0, 0, 1))
    lathe(M, 'peg', c, [(.262, .004), (.260, .038), (.205, .034), (.160, .040)], n=8); [A.ring3(M, 'rop', c + A3(0, y, 0), (1, 0, 0), (0, 0, 1), .042, .042, .012, 8, 4) for y in (.182, .202)]
    for s in (1, -1): st_(M, 'lfx', [c + A3(s * (r + .006), -.03, 0), c + A3(s * (r + .002), .075, 0), c + A3(s * .120, .170, -.030), (x + s * .085, -.045, .5 + .160), (x + s * .080, -.030, .5 + .130), (x + s * .080, -.055, .5 + .07)], [(s, 0, .2), (s, .3, .2), (s, .6, .6), (0, .4, 1), (0, 1, 0), (0, .8, -.6)], .058, .012); A.ring3(M, 'rop', c + A3(s * (r + .012), .022, 0), (1, 0, 0), (0, 0, 1), .022, .042, .011, 7, 4)
    return M.finish(50)
def plaitbelt():
    """24: belt of three plaits, a ring bound in leather in the middle in front"""
    M = Mesh('PlaitBelt', 'Torso'); y, h = -.250, .215; p = P['plt']; uf = lambda t: (np.asarray(t, float) * 64 + 8) % 192 * 0 + np.abs((np.asarray(t, float) * 64 / 126 + 1) % 2 - 1) * 126 + 1
    ys = [y + h / 2, y + h / 2 - .02, y + h / 3, y + h / 6 + .015, y + h / 6 - .015, y, y - h / 6 + .015, y - h / 6 - .015, y - h / 3, y - h / 2 + .02, y - h / 2]
    def off(t, yy): t = np.asarray(t, float) % 6; q = abs((np.mean(yy) - y) * 6 / h); d = .030 * (min(abs(q - 1), abs(q + 1)) < .2) + .022 * (abs(np.mean(yy) - y) > h * .47); return np.where((t < 1) | ((t > 3) & (t < 4)), .128, np.where(t < 3, .205, .195)) - d
    sheet(M, p, 1, .5, TS, ys, off, y + h / 2, gain=.25, tuck=(1, 1), kv=(p.h - 1) / (h * 64), uf=uf); c = A3(0, y - .01, -(.5 + .205 + .050)); A.ring3(M, 'stf', c, (1, 0, 0), (0, 1, 0), .128, .128, .026, 14, 5)
    for s in (1, -1):          # where the plaits are bound round the ring
        for f in (-.20, .20): u = A3(s * np.cos(f), np.sin(f), 0); k = c + u * .132; cord(M, 'rop', [k - u * .046 + A3(0, 0, .040), k - u * .040 - A3(0, 0, .022), k - A3(0, 0, .036), k + u * .060 - A3(0, 0, .018), k + u * .080 + A3(0, 0, .034)], [(-u[0], -u[1], -.3), (-u[0], -u[1], -1), (0, 0, -1), (u[0] * .4, u[1] * .4, -1), (u[0], u[1], -.6)], .052, .020)
    for f in (-1.95, -1.57, -1.19): u = A3(np.cos(f), np.sin(f), 0); t = np.linspace(0, 2 * np.pi, 7); cord(M, 'rop', [c + u * (.128 + np.cos(q) * .033) + A3(0, 0, np.sin(q) * .033) for q in t], [u * np.cos(q) + A3(0, 0, np.sin(q)) for q in t], .044, .014)
    return M.finish(50)
def beltkeep(M, pc, x, y, h, z, w):
    """loop round a belt in front"""
    st_(M, pc, [(x, y + h / 2 + .002, -(z - .045)), (x, y + h / 2 + .008, -(z + .004)), (x, y, -(z + .014)), (x, y - h / 2 - .008, -(z + .004)), (x, y - h / 2 - .002, -(z - .045))], [(0, 1, .3), (0, .7, -.7), (0, 0, -1), (0, -.7, -.7), (0, -1, .3)], w, .012)
def pouchbelt():
    """60: belt with two toggled pouches in front, over the sash"""
    M = Mesh('PouchBelt', 'Torso'); y, h = -.215, .165; of = .165; girdle(M, 'wst', y, h, of, .165, .145, 0., 1); beltkeep(M, 'nar', 0, y, h, .5 + of, .150)
    for s in (1, -1):
        c = A3(s * .60, -.385, -(.5 + of + .006)); at_, Rz = pouch(M, c, (.35, .310, .135), -1, .56); peg(M, at_, Rz, -.045, .135)
        for d in (1, -1): x = s * .60 + d * .095; st_(M, 'nar', [(x, -.265, -(.5 + of + .030)), (x, y + h / 2 - .02, -(.5 + of + .014)), (x, y + h / 2 + .010, -(.5 + of - .006)), (x, y + h / 2 - .005, -(.5 + of - .06))], [(0, 0, -1), (0, .3, -1), (0, 1, -.2), (0, .8, .6)], .062, .012)
    return M.finish(52)
def roundshield():
    """60: round wooden shield with an iron rim on the back, on one strap over the left shoulder"""
    M = Mesh('RoundShield', 'Torso'); R = .60; c = A3(0, .285, .5 + .150); n = 20; t = np.linspace(0, 2 * np.pi, n + 1); p = P['shd']; ring = lambda r, z: c + np.stack([np.cos(t) * r, np.sin(t) * r, 0 * t + z], 1); rs = np.array([.002, .30, R - .05]); X = np.array([40 - np.cos(t) * r / R * 40 for r in rs]); Y = np.array([40 - np.sin(t) * r / R * 40 for r in rs])
    face(M, [ring(r, z) for r, z in zip(rs, (.118, .108, .072))], *p.uv(X, Y), (0, 0, 1)); face(M, [ring(r, .010) for r in (R - .04, .002)], *p.uv(X[[2, 0]], Y[[2, 0]]), (0, 0, -1)); lathe(M, 'srm', c, [(.070, R - .072), (.094, R - .066), (.090, R - .012), (.070, R), (.012, R), (.004, R - .05)], axis=(0, 0, 1), n=n)
    pack(M, 'lfx', .125, (.45, .02, .5 + .145), (.45, .62, .5 + .148), .160, .150, (-1,)); return M.finish(48)
def hipflaps():
    """61: narrow belt with a cord over it, a leather flap at each side of the hip on two loops. The flaps hang straight, also when a leg swings"""
    M = Mesh('HipFlaps', 'Torso'); y = -.340; girdle(M, 'nar', y, .115, .135, .135, .112, 0., 0); girdle(M, 'rop', y - .080, .048, .138, .138, .116, 0., 0); k = A3(0, y - .080, -(.5 + .160)); knot(M, k, [[(.01, 0, 0), (.040, -.070, .004), (.050, -.170, .012)], [(-.01, 0, 0), (-.036, -.080, .004), (-.040, -.200, .012)]], .036, pc='rop')
    for s in (1, -1):
        a = np.radians(18); u = A3(-s * np.sin(a), 0, -np.cos(a)) * -1; o = A3(s * np.cos(a), 0, -np.sin(a)); c = A3(s * FX, -.560, -.170); G = []; p = P['flp']; V = [(0, .150), (.03, .195), (.28, .205), (.62, .205), (.80, .195), (.90, .110), (.96, .012)]; H = .84
        for v, w in V: G.append([c + u * k_ * w + A3(0, -v * H, 0) + o * (.018 * np.sin(np.pi * min(1, v * 1.1)) + .012 * (1 - k_ * k_)) + A3(s * .10 * v, 0, 0) for k_ in (-1, -.45, .45, 1)])
        X = np.array([[13 + k_ * w / .205 * 12.6 for k_ in (-1, -.45, .45, 1)] for _, w in V]); Y = np.repeat(np.array([v for v, _ in V])[:, None] / .96 * 49.2 + .4, 4, 1); n = np.broadcast_to(o, (len(V), 4, 3)); G = np.array(G); A.shell(M, 'flp', G, X, Y, n, .028); face(M, G - .028 * o, *p.uv(X, Y), -o)
        for d in (1, -1): q = c + u * d * .095; st_(M, 'nar', [A3(s * (1.112 - .03), y + .060, q[2]), A3(s * 1.122, y + .064, q[2]), A3(s * 1.138, y, q[2]), A3(s * 1.140, y - .10, q[2]), q + o * .036 + A3(0, -.035, 0), q + o * .030 + A3(0, -.085, 0), q - o * .02 + A3(0, -.095, 0)], [(0, 1, 0), (s, .8, 0), (s, 0, 0), (s, 0, 0), o, o - A3(0, .6, 0), (0, -1, 0)], .066, .012)
    return M.finish(46)
FX = 1.175
def wickerbasket():
    """62: high carrying basket of split bamboo on two cloth straps"""
    M = Mesh('WickerBasket', 'Torso'); Bz = .84; c = A3(0, 0, .5 + .135 + .405 * Bz); sq = (1, Bz); lathe(M, 'wkr', c, [(.985, .395), (.62, .368), (.28, .335), (-.02, .305)], sq=sq, n=16); lathe(M, 'wkr', c, [(-.02, .305), (-.02, .004)], sq=sq, n=16, v0=60, v1=63)
    p = P['wkr']; t = np.linspace(0, 2 * np.pi, 17); I = lambda r, y: c + np.stack([np.cos(t) * r, 0 * t + y, np.sin(t) * r * Bz], 1); X = t / 2 / np.pi * 128; G = [I(.375, .985), I(.345, .62)]; k = 4; M.grid(G, p.uv(np.clip(X, .1, 127.9), 0)[0], p.uv(0, np.array([1., 22.]))[1], flip=False); M.grid(G, p.uv(np.clip(X, .1, 127.9), 0)[0], p.uv(0, np.array([1., 22.]))[1], flip=True) if False else None; face(M, [I(.345, .62), I(.004, .62)], np.repeat(p.uv(np.clip(X, .1, 127.9), 0)[0][None], 2, 0), np.repeat(p.uv(0, np.array([40., 62.]))[1][:, None], 17, 1), (0, 1, 0))
    for r, y, w in ((.388, .985, .034), (.308, .0, .030)): A.ring3(M, 'brm', c + A3(0, y, 0), (1, 0, 0), (0, 0, Bz), r, r, w, 16, 5)
    for a in np.radians((15, 65, 115, 165)): u = A3(np.cos(a), 0, np.sin(a) * Bz); hs(M, 'brm', [c + u * .398 + A3(0, .96, 0), c + u * .345 + A3(0, .40, 0), c + u * .313 + A3(0, .02, 0)], .022, 4)
    pack(M, 'wst', .165, (.20, .02, .5 + .160), (.30, .800, .5 + .150), .160, .135, y1=-.06); return M.finish(50)
def walkstaff():
    """63: walking staff across the back, over the cloak, on a rope round the left shoulder; the grip is wound with dark cord"""
    M = Mesh('WalkStaff', 'Torso'); a, b = A3(-.98, -.06, .5 + .285), A3(1.13, 2.14, .5 + .330); d = b - a; q = lambda k: a + d * k; hs(M, 'stf', [q(k) for k in (0, .012, .26, .5, .75, .988, 1)], .036, 7)
    for k, s in ((0, -1), (1, 1)): lathe(M, 'stf', q(k), [(.004, .004), (.0, .036)], axis=vg.un(d) * s, n=7)
    hs(M, 'crd', [q(k) for k in (.745, .75, .885, .89)], .045, 7); [wind(M, q(.36), vg.un(d), s, .036, .036, .018, 7) for s in (-.035, 0, .035)]; [wind(M, q(.10), vg.un(d), s, .036, .036, .018, 7) for s in (-.02, .02)]
    pack(M, 'lfx', .085, -q(.10) * A3(1, 0, 0) + q(.10) * A3(0, 1, 0) + A3(0, 0, .5 + .245), -q(.36) * A3(1, 0, 0) + q(.36) * A3(0, 1, 0) + A3(0, 0, .5 + .250), .150, .215, (-1,), top=1.125, y1=.10); return M.finish(50)
def cube(M, pc, c, size, bevel=.012, v=(0, 1), skipb=False):
    """box with a small bevel along the upper edges; every side has the whole painting"""
    p = P[pc]; w, h, d = np.array(size) / 2; c = A3(*c); F = [((1, 0, 0), (0, 0, 1), w, d), ((-1, 0, 0), (0, 0, -1), w, d), ((0, 0, -1), (1, 0, 0), d, w), ((0, 0, 1), (-1, 0, 0), d, w)]
    for u, n, a, b in F: u, n = A3(*u), A3(*n); G = [[c + u * s * (a - k * bevel) + n * (b - k * bevel) + A3(0, y, 0) for s in (-1, 1)] for y, k in ((h, 1), (h - bevel, 0), (-h, 0))]; face(M, G, p.uv(np.array([.4, p.w - .4]), 0)[0], p.uv(0, lerp(v[0], v[1], np.array([.02, .10, .98])) * p.h)[1], n)
    for y, n in ((h, 1), (-h, -1)): k = bevel * (n > 0); face(M, [[c + A3(x, y, z) for x in (-w + k, w - k)] for z in (-d + k, d - k)], p.uv(np.array([.4, p.w - .4]), 0)[0], p.uv(0, np.array([.4, p.h - .4]))[1], (0, n, 0))
def scrollbox():
    """64: dark lacquered box for scrolls on the sash behind, tied with a dyed cord, on two cords"""
    M = Mesh('ScrollBox', 'Torso'); c = A3(.05, -.325, .5 + .165 + .118); Wd, H, D = .66, .270, .225; cube(M, 'lac', c - A3(0, .045, 0), (Wd, H - .09, D)); cube(M, 'lac', c + A3(0, H / 2 - .040, 0), (Wd + .022, .084, D + .022), .016, (.0, .45)); t, b, f, k = H / 2 + .006, -H / 2 - .004, D / 2 + .015, -D / 2 - .012
    for s in (.022, -.022): cord(M, 'dcd', [c + A3(s, *q) for q in ((t - .02, k), (t, k + .02), (t, f - .02), (t - .02, f), (.02, f), (b + .02, f - .010), (b, f - .03), (b, k + .02))], [(0, 1, -1), (0, 1, -.3), (0, 1, .3), (0, .6, 1), (0, 0, 1), (0, -.4, 1), (0, -1, .3), (0, -1, 0)], .046, .018)
    w = c + A3(0, .075, f + .022); knot(M, w, [[(.01, 0, 0), (.070, .040, .010), (.110, .0, .004), (.060, -.022, .010), (.01, -.01, 0)], [(-.01, 0, 0), (-.070, .044, .010), (-.108, .004, .004), (-.056, -.020, .010), (-.01, -.01, 0)], [(.01, -.02, 0), (.034, -.090, .010), (.044, -.175, -.002)], [(-.01, -.02, 0), (-.022, -.100, .010), (-.020, -.150, -.002)]], .036, pc='dcd')
    for x in (-.22, .22): cord(M, 'crd', [c + A3(x, *q) for q in ((b, k + .02), (b, f - .03), (b + .02, f - .012), (.02, f), (t - .02, f), (t, f - .02), (t, k + .05))] + [A3(c[0] + x, -.030, .5 + .155), A3(c[0] + x, -.045, .5 + .07)], [(0, -1, 0), (0, -1, .3), (0, -.4, 1), (0, 0, 1), (0, .6, 1), (0, 1, .3), (0, 1, 0), (0, 1, 0), (0, .8, -.6)], .040, .016)
    return M.finish(50)
def mapcase():
    """64: bamboo tube for maps across the back, leather end with a wooden peg; broad strap round the left shoulder, clear of the pegs of the jacket"""
    M = Mesh('MapCase', 'Torso'); ax = vg.un(A3(-.42, .90, 0)); c = A3(.02, .46, .5 + .150 + .112); lathe(M, 'bam', c, BAM, axis=ax, n=12); lathe(M, 'cap', c, [(.665, .004), (.665, .100), (.650, .122), (.520, .124), (.512, .108)], axis=ax, n=12); lathe(M, 'peg', c, [(.628, .004), (.626, .100)], axis=-ax, n=10)
    for y in (.455, -.500): [wind(M, c, ax, y + d, .107, .036, .018, 10) for d in (-.034, 0, .034)]
    k = c + ax * .54 + A3(0, 0, .135); lathe(M, 'peg', k, [(.052, .010), (.045, .018), (-.045, .018), (-.052, .010)], axis=ax, n=6); a, b = c + ax * .455, c - ax * .50; pack(M, 'wst', .150, (-b[0], b[1], .5 + .160), (-a[0], a[1], .5 + .160), .158, .150, (-1,)); return M.finish(52)
def malletbelt():
    """65: tool belt over the apron: iron ring in front, mallet in a loop on the right, pouch on the left"""
    M = Mesh('MalletBelt', 'Torso'); y, h = -.235, .165; of = .188; z = -(.5 + of); girdle(M, 'wst', y, h, of, .215, .175, 0., 1); A.ring3(M, 'irn', (0, y, z - .024), (1, 0, 0), (0, 1, 0), .088, .088, .016, 14, 5); [beltkeep(M, 'nar', s * .088, y, .07, .5 + of + .030, .060) for s in (1, -1)]
    for s in (1, -1): st_(M, 'nar', [(s * .014, y - .060, z - .036), (s * .016, y - .095, z - .046), (s * .030, y - .17, z - .032), (s * .044, y - .255, z - .022)], [(0, .5, -1), (0, 0, -1), (0, 0, -1), (0, 0, -1)], .036, .010)
    c = A3(-.62, -.360, z - .006); at_, Rz = pouch(M, c, (.33, .270, .125), -1, .58); peg(M, at_, Rz, -.040, .125, k=.72); st_(M, 'nar', [(-.62, -.260, z - .030), (-.62, y + h / 2 - .02, z - .016), (-.62, y + h / 2 + .010, z + .006), (-.62, y + h / 2 - .005, z + .06)], [(0, 0, -1), (0, .3, -1), (0, 1, -.2), (0, .8, .6)], .120, .013)
    m = A3(.60, 0, z - .068); hs(M, 'stf', [m + A3(0, k, 0) for k in (-.055, -.25, -.455)], .034, 7); lathe(M, 'stf', m + A3(0, -.455, 0), [(.006, .004), (.0, .034)], axis=(0, -1, 0), n=7); C4.bar(M, m + A3(-.135, .010, 0), m + A3(.135, .010, 0), .130, .125, (0, 0, -1), 'stf')          # head lies on the edge of the loop
    q = np.linspace(-1.9, 1.9, 7); st_(M, 'nar', [(m[0] - .100, y, z + .02), (m[0] - .085, y, z - .016)] + [m + A3(np.sin(f) * .050, y, -np.cos(f) * .050) for f in q[1:-1]] + [(m[0] + .085, y, z - .016), (m[0] + .100, y, z + .02)], [(-.7, 0, -.7), (-.3, 0, -1)] + [(np.sin(f), 0, -np.cos(f)) for f in q[1:-1]] + [(.3, 0, -1), (.7, 0, -.7)], .120, .012); return M.finish(50)
BB = {k: (f, Q) for k, f in dict(RingCoil=ringcoil, HornPouch=hornpouch, RopeSack=ropesack, NetFlask=netflask, WoodCase=woodcase, BlanketRoll=blanketroll, HipRoll=hiproll, WoodCanteen=woodcanteen, PlaitBelt=plaitbelt, PouchBelt=pouchbelt, RoundShield=roundshield, HipFlaps=hipflaps, WickerBasket=wickerbasket, WalkStaff=walkstaff, ScrollBox=scrollbox, MapCase=mapcase, MalletBelt=malletbelt).items()}
if __name__ == '__main__': run('stone_acc_waist', {Q: (2048, 2048)}, PAINTERS, BB, [])