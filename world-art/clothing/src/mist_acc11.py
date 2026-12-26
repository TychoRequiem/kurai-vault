"""mist_acc11 2026-12-26: accessories of Mist 54, 55 and 56 (<nr>-hd-accessories.png). One new sheet, mist_acc11: painted at 2048, 1024 in the game.
build_ma11.ps1 [-Paint] [-Looks ..]      tools: sand_acc_upper.py (plates), acc_46.py, acc_42.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ. Clearances measured with surf_mau.py.
Parts: IronLayers (right arm) + RingStrap (torso), IronShinR/L; PlainMask, CapsuleBelt, SplintGuardR/L; FishTray, StripeTowel.
Leather, cloth and the cord of the belt take the dye; iron, wood, bamboo and the dark cord have their own colour. c.Cl = 1: undyed, but cloth."""
import sand_acc_upper as SU
from sand_acc_upper import *
A = SU.A; Q = A.Q = 'mist_acc11'; SETS.clear()
# name: width, height (1/64 stud), pixels per unit at 2048
A.SPEC = SPEC = dict(pl1=(92, 48, 6.6), pl2=(88, 30, 6.6), stp=(64, 9, 6.6), riv=(20, 20, 5), str=(150, 9, 7), lop=(24, 9, 8), rng=(20, 20, 5), lac=(64, 6, 7), shn=(44, 44, 9), shb=(24, 24, 5), crd=(96, 6, 7), rop=(128, 10, 6.6),
                     msk=(32, 72, 9), brc=(128, 36, 6.6), spl=(30, 7, 9), bam=(32, 20, 9), wea=(80, 80, 8), rim=(128, 10, 7), grp=(96, 8, 7), twl=(26, 36, 11), knt=(24, 24, 6))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
IRON, DULL, NAVY, BAMB, WOOD, LEA = '#40536e', '#8d9298', '#141d2c', '#94845f', '#9c7f58', '#463c38'          # KuraiMistSet11: iron and wood seen in the game light: #59626f came out beige, #ad9f87 cream; NAVY = painted the same as a dye of #2b3444 (asdye in mist_54hd.py)
def quiet(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def iron(c, m=1.):
    """dull dark iron: a few broad hammer marks and thin scratches; only an eighth metal, so it stays the same grey in every light"""
    c.M = np.maximum(c.M, .12 * m); c.H += .10 * c.noise(5, 6) * m; c.C = np.clip(c.C * (1 + ((.045 * c.noise(7, 9) + .02 * c.noise(1.4, 1.4)) * m)[..., None]), 0, 1)
def scratch(c, n, sd, x0, x1, y0, y1):
    r = np.random.default_rng(sd)
    for x, y in zip(r.uniform(x0, x1, n), r.uniform(y0, y1, n)): d, _, _ = c.dist([(x, y), (x + r.uniform(3, 9), y + r.uniform(-4, 2))]); c.D *= 1 + .20 * np.exp(-(d / .22) ** 2)
def done_iron(p, a, b): cel(p.c, .14); p.done(weave=0, dirt=.04, wear=.30, sun=.14, relief=1.4, rough=lerp(.70, .62, np.clip(p.c.M / .12, 0, 1)), pad=14, shade=lerp(a, b, p.c.y / p.c.h))
def leatheredge(c, e, w=3.4):
    """leather binding, e = distance from the edge"""
    m = sstep(w + .2, w - .2, e); c.layer(m, HIDE, 1.2, tint=1, shadow=.6, sr=1.6); c.M *= 1 - m; c.H += .5 * np.sin(np.pi * S01(e / w)) ** .6 * m; c.D *= 1 - .34 * np.exp(-((e - w - .1) / .45) ** 2); return m
def dashes(c, d, q, a=1.): g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * a; z = np.exp(-(d / .85) ** 2) * a; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
# ---------------------------------------------------------------- paint
SHW = [(0, .40), (.03, .60), (.09, .78), (.18, .90), (.36, .96), (.60, .90), (.80, .78), (.91, .64), (.97, .46), (1, .30)]          # shin guard: (down, half width)
def paint_iron():
    for n, sd in (('pl1', 5501), ('pl2', 5502)):          # x 0 = middle of the outside, right edge = front and back edge (mirrored)
        p, c = new(n, sd, False, 1.3, IRON, 0); w, h = c.w, c.h; iron(c); scratch(c, 9, sd, 4, w - 16, 5, h - 7); c.D *= .96 + .08 * np.exp(-((c.x - 20) / 18) ** 2); e = np.minimum(w - c.x, h - c.y); leatheredge(c, e); dashes(c, e - 1.7, np.where(w - c.x < h - c.y, c.y, c.x))
        for x, y in ((w - 7.6, h - 7.4), (w - 7.6, 16.)): q = np.hypot(c.x - x, c.y - y); c.shade(sstep(1.3, 1.0, q), .3); c.D *= 1 - .3 * np.exp(-((q - 1.6) / .4) ** 2)          # holes of the lacing
        done_iron(p, 1.06, .96)
    p, c = new('stp', 5503, False, 1.0, HIDE); A.hide(c, .5); c.H += .8 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (66, y)], (0,), 2.6, 1.4, .4) for y in (1.6, c.h - 1.6)]; lea(p, 1.05, .95)
    p, c = new('str', 5504, False, 1.0, HIDE); c.H += .8 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (152, y)], (0,), 2.6, 1.4, .34) for y in (1.5, c.h - 1.5)]; lea(p, 1.04, .96)
    p, c = new('lop', 5505, False, 1.0, HIDE); w, h = c.w, c.h; c.H += .8 * np.sin(np.pi * S01(c.y / h)) ** .5; stitches(c, [(1.7, 1.6), (9.5, 1.6), (9.5, h - 1.6), (1.7, h - 1.6), (1.7, 1.6)], (0,), 2.2, 1.3, .5); c.D *= 1 - .25 * np.exp(-((c.x - 13.5) / 1.6) ** 2); lea(p, 1.10, 1.02)
    p, c = new('rng', 5506, False, .8, DULL, 0); c.M[:] = 1; c.H += .05 * c.noise(3, 3); p.done(dirt=.10, wear=.3, pad=14)
    p, c = new('riv', 5507, False, .8, DULL, 0); c.M[:] = 1; p.done(dirt=.08, wear=.3, pad=14)
    p, c = new('lac', 5508, True, .8, LEA, 0); c.H += 1.1 * np.sin(np.pi * S01(c.y / 6)); p.done(weave=0, dirt=.05, wear=.3, rough=.72, pad=14)
    p, c = new('shn', 5509, False, 1.4, IRON, 0); w, h = c.w, c.h; iron(c); scratch(c, 10, 9, 10, 30, 5, 38); c.D *= .95 + .11 * np.exp(-((c.x - w * .46) / 5.5) ** 2); o = [(w * (.5 + s * .5 * k), h * v) for s, L in ((1, SHW), (-1, SHW[::-1])) for v, k in L]; e = np.abs(c.dist(o + [o[0]])[0]); leatheredge(c, np.where(c.poly(o, .01) > .5, e, 0), 3.6); d, t, L = c.dist(o + [o[0]]); dashes(c, e - 1.9, t * L); done_iron(p, 1.05, .95)
    p, c = new('shb', 5510, False, 1.2, '#3a322f', 0); A.hide(c, .4); lea(p, .85, .75)
def paint_cords():
    p, c = new('crd', 5511, True, .8, NAVY, 0); c.Cl = 1; q = (c.x / 4.8 + c.y / 7) % 1; c.H += 1.2 * np.sin(np.pi * S01(c.y / 6)) + .7 * np.sin(np.pi * q) ** .6; c.D *= 1 - .36 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); quiet(c); fine(p, 1.12, 1.06, twill=0, celshade=0, wear=.3, dirt=.02)
    p, c = new('knt', 5512, False, 1.2, NAVY, 0); c.Cl = 1; c.H += 1.6 * np.sin(np.pi * S01(c.x / 24)) + 1. * np.sin(np.pi * S01(c.y / 24)); [(c.fold((q, 0), (12 + (q - 12) * .6, 24), w=1.5, amp=1., taper=(.2, .2)), ink(c, [(q + 2, 1), (13 + (q - 12) * .6, 23)], .5, .35)) for q in (4, 12, 20)]; fine(p, 1.12, 1.0, celshade=.12, dirt=0)
    p, c = new('rop', 5513, True, .8); y = c.y % 5; q = (c.x / 4.92 + np.where(c.y < 5, 1, -1) * y / 6) % 1; c.H += 1.4 * np.sin(np.pi * S01(y / 5)) ** .7 + .6 * np.sin(np.pi * q) ** .6; c.D *= 1 - .32 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); c.D *= 1 - .5 * np.exp(-((c.y - 5) / .5) ** 2); quiet(c); fine(p, 1.04, .98, twill=0, celshade=0, wear=.2, dirt=.02)          # two turns of cord
    p, c = new('grp', 5514, True, .9, '#8a7857', 0); c.Cl = 1; q = (c.x / 5.33 + c.y / 9) % 1; c.H += 1.3 * np.sin(np.pi * q) ** .6; c.D *= 1 - .36 * np.exp(-(np.minimum(q, 1 - q) / .11) ** 2); quiet(c); fine(p, 1.02, .98, twill=0, celshade=0, wear=.2, dirt=.03)
EYE = [(5.6, 29.6), (9.5, 26.6), (15.5, 24.8), (20.6, 25.4), (22.6, 26.6), (18.8, 28.8), (13.2, 30.6), (8.6, 30.8)]          # eye slit, units from the nose / from the upper edge
def paint_mask():
    p, c = new('msk', 5520, False, 1.4, WOOD, 0); w, h = c.w, c.h; g = c.noise(26, .9); g2 = c.noise(30, 2.6); c.C = np.clip(c.C * (1 + (.034 * g + .030 * g2)[..., None]), 0, 1); c.H += .06 * g; r = np.random.default_rng(54)
    for x in (2.6, 8.8, 13.7, 19.4, 25.): ink(c, [(x, -2), (x + r.uniform(-.6, .6), h * .30), (x + r.uniform(-.9, .9), h * .62), (x * .86, h + 2)], .20, .17)          # grain
    ink(c, [(.15, -2), (.15, h + 2)], .22, .22); c.C *= (1 - .05 * np.exp(-(((c.x - 14) / 9) ** 2 + ((c.y - 21.5) / 3.2) ** 2)))[..., None]; c.D *= 1 - .10 * np.exp(-(((c.x - 5.2) / 1.8) ** 2 + ((c.y - 37) / 9) ** 2)); c.D *= 1 + .05 * np.exp(-(c.x / 2.4) ** 2)
    m = c.poly(EYE, .22); d, _, _ = c.dist(EYE + [EYE[0]]); c.C = lerp(c.C, c.C * 1.10, (np.exp(-((d - 0) / 1.1) ** 2) * (1 - m))[..., None]); c.layer(m, '#121316', -1.4, tint=0, shadow=0); c.D *= 1 - .30 * np.exp(-(d / .35) ** 2); clean(p, 1.05, .93, dirt=.04, rough=.74, pad=14, weave=0)
def paint_bracer():
    p, c = new('brc', 5530, False, 1.8); w, h = c.w, c.h; c.ripple(.10, 9, 6); r = np.random.default_rng(11)          # x 128 = middle of the outside, 0 = inside
    for x, y, x1, y1, a in ((6, 9, 26, 14, 1.2), (30, 27, 8, 22, 1.2), (48, 7, 60, 14, 1.0), (86, 30, 70, 24, 1.0), (104, 8, 118, 13, .9)): crease(c, x, y, x1, y1, a, 2.2, .08)
    [seamline(c, [(-2, y), (130, y)], (s * 1.5,), .5, .7, .36) for y, s in ((3.4, -1), (h - 3.4, 1))]
    for y in (8.4, h - 8.4): m = c.rect(-9, y - 1.5, 140, y + 1.5); c.layer(m, NAVY, 1.2, tint=0, shadow=.7, sr=1.5); c.Cl = np.maximum(getattr(c, 'Cl', 0), m); q = (c.x / 3.6 + c.y / 5) % 1; c.H += m * (.7 * np.sin(np.pi * S01((c.y - y + 1.5) / 3)) + .4 * np.sin(np.pi * q)); c.D *= 1 - .32 * m * np.exp(-(np.minimum(q, 1 - q) / .14) ** 2)
    quiet(c, .4); fine(p, 1.05, .95, celshade=.24, dirt=.02, wear=.35)
    p, c = new('spl', 5531, False, .9, IRON, 0); w, h = c.w, c.h; iron(c); c.D *= 1 + .12 * np.exp(-((c.y - 2.6) / 1.) ** 2)
    for x in (2.6, w - 2.6): SU.rivp(c, x, h / 2, 1.5)
    done_iron(p, 1.06, .98)
def paint_wood():
    p, c = new('bam', 5540, True, .8, BAMB, 0); g = c.noise(14, .6); c.H += .10 * g; c.C = np.clip(c.C * (1 + (.08 * g + .04 * c.noise(14, 2))[..., None]), 0, 1); [c.shade(np.exp(-((c.y - y) / .5) ** 2), .5) for y in CAPV]; c.C = np.clip(c.C * (1 + .10 * np.exp(-((c.y - c.h * .5) / 4) ** 2))[..., None], 0, 1); clean(p, 1.05, .94, dirt=.05, rough=.70, pad=14, weave=0)
    # woven tray: strips over two, under two, laid diagonally
    p, c = new('wea', 5541, False, .8, '#9c8a66', 0); s = 5.; a, b = (c.x + c.y) / np.sqrt(2) + 99, (c.x - c.y) / np.sqrt(2) + 99; i, j = np.floor(a / s), np.floor(b / s); up = ((i - j) % 4) < 2; u = np.where(up, b / s % 1, a / s % 1); k = np.where(up, j, i).astype(int); r = np.random.default_rng(56).uniform(-.09, .09, 64)
    f = np.where(up, a / s % 1, b / s % 1); st = np.where(up, (i - j) % 4, (i - j) % 4 - 2); v = (f + np.where(up, st, 1 - st)) / 2; v = np.clip(v, 0, 1); c.H += 1.0 * np.sin(np.pi * u) ** .5 + .7 * np.sin(np.pi * v); c.C = np.clip(c.C * (1 + r[k % 64] + .04 * np.where(up, 1, -1))[..., None], 0, 1); c.D *= 1 - .48 * np.exp(-(np.minimum(u, 1 - u) / .09) ** 2); c.D *= 1 - .30 * np.exp(-(np.minimum(v, 1 - v) / .10) ** 2); q = np.hypot(c.x - 40, c.y - 40); c.D *= 1 - .30 * sstep(32, 37, q); clean(p, 1.03, 1.0, dirt=.05, rough=.80, pad=14, weave=0)
    p, c = new('rim', 5542, True, .9, '#8f7c58', 0); g = c.noise(.6, 14); c.H += .12 * g; c.C = np.clip(c.C * (1 + (.06 * g)[..., None]), 0, 1); [ink(c, [(-2, y), (130, y)], .3, .35) for y in (3.4, 6.6)]
    m = sstep(1.9, 1.6, np.abs((c.x + 8) % 16 - 8)); c.layer(m, '#6f5f45', .8, tint=0, shadow=.5); c.D *= 1 - .35 * m * np.exp(-(np.abs(((c.x + 8) % 16 - 8) % 1.3 - .65) / .25 - 2.6) ** 2); clean(p, 1.06, .96, dirt=.05, rough=.78, pad=14, weave=0)
STRIPE = '#33455f'          # painted as a dye of about #4b5d76
def paint_towel():
    p, c = new('twl', 5550, False, 1.6); w, h = c.w, c.h; c.ripple(.06, 9, 6); m = c.rect(-9, 21.5, 40, 28.); c.C = lerp(c.C, rgb(STRIPE), m[..., None]); c.T *= 1 - m; c.Cl = m          # woven in: no height
    for x, x1, y1, a in ((10, 5, 24, 1.3), (13, 13, 27, 1.2), (16.5, 21, 25, 1.3)): c.fold((x, 0), (x1, y1), w=1.7, amp=a, taper=(.45, .04))
    dashes(c, c.y - h + 2.2, c.x); ink(c, [(-2, h - 3.6), (w + 2, h - 3.6)], .35, .25); quiet(c, .2); fine(p, 1.05, .97, twill=.035, celshade=.16, dirt=.02, wear=.3)
CAP = [(.118, .004), (.118, .040), (.100, .045), (.090, .053), (.078, .045), (-.086, .045), (-.098, .053), (-.116, .040), (-.119, .004)]
_l = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(CAP), axis=0).T))]; CAPV = [.4 + _l[i] / _l[-1] * 19.2 for i in (2, 4, 5, 7)]
PAINTERS = [paint_iron, paint_cords, paint_mask, paint_bracer, paint_wood, paint_towel]
# ---------------------------------------------------------------- 55: plates on the right shoulder
def lace(M, a, b, n):
    """two crossed leather laces; a, b = (p, q) pairs of points on the upper and on the lower plate"""
    for k, (p, q) in enumerate(((a[0], b[1]), (a[1], b[0]))): up = .010 + .010 * k; SU.cord(M, 'lac', [p - n * .004, p + n * up + (q - p) * .12, q + n * up - (q - p) * .12, q - n * .004], [n] * 4, .034, .016)
def ironlayers():
    """three stiff plates, each lies over the next one; as LayerPlates of Sand 52, but longer and of iron. Belongs to the ARM and stays outside x -.5: turns away from the head with a raised arm"""
    M = Mesh('IronLayers', 'Right Arm'); L = [plate(M, 'pl1', [(1.165, .085, .52, .0, 0, 1), (1.150, .090, .82, .58, 0, 14), (1.075, .120, .985, .95, 0, 23), (.92, .158, 1, 1, 0, 32), (.715, .200, 1, 1, .02, 47.6)], 1.42),
        plate(M, 'pl2', [(.79, .118, 1, 1, 0, .4), (.61, .150, 1, 1, .01, 15), (.440, .190, 1, 1, .02, 29.6)], 1.36, cols=9), plate(M, 'pl2', [(.52, .108, 1, 1, 0, .4), (.34, .140, 1, 1, .01, 15), (.165, .178, 1, 1, .02, 29.6)], 1.28, cols=9)]
    for i, (w, y) in enumerate(((92, 40.6), (88, 22.6))):
        for f in (1, -1): a = [L[i](x, y, f)[0] for x in (w - 5.4, w - 10.4)]; b = [L[i + 1](x, 18.6 if i == 0 else 18.6, f)[0] for x in (82.6, 77.6)]; n = L[i](w - 8, y, f)[1]; lace(M, a, b, vg.un(n))
    q = P['stp']; sheet(M, q, .5, .5, [1.60, 1.97, 2.03, 2.97, 3.03, 3.40], [.47, .35], limb_off([(.47, .075), (.35, .075)], .55), .47, gain=0, kv=8.4 / (.12 * 64), v0=.3, uf=lambda t: np.clip((np.asarray(t, float) - 1.6) / 1.8, 0, 1) * 62 + 1); return M.finish(48)
RX, RY, RR = .64, .60, .112          # ring on the chest
def ringstrap():
    """leather strap from the plates over the right shoulder, ring on the chest, round the left side under the arm and up over the back. Outside a collar of .67; close tops (up to .07 off, .10 low down)"""
    M = Mesh('RingStrap', 'Torso'); zf = lambda y: float(np.interp(y, [.10, .26], [.622, .600])); WD = .125; s = -1; E = A3(-.950, .120, 0); C_ = A3(RX, RY, 0); d = vg.un(E - C_); Ln = np.linalg.norm(E - C_)
    at = lambda q, b, h=0.: A3(q[0], q[1], b * (zf(q[1]) + h)); side = lambda b: [[-1.046, .098, b * .604], [-1.078, .090, b * .50], [-1.074, .082, b * .25], [-1.072, .080, 0]]; ns = lambda b: [(-.15, 0, b), (-.7, 0, b * .7), (-1, 0, b * .25), (-1, 0, b * .05), (-1, 0, 0)]
    A.st(M, 'str', [at(C_ + d * r, -1) for r in (RR - .01, .55 * Ln, Ln)] + side(-1), [(0, 0, -1)] * 2 + ns(-1), WD, .024, ends=False)
    T = A3(.80, .955, 0); u = vg.un(T - C_); A.st(M, 'str', [at(C_ + u * (RR - .01), -1), at(T, -1), [.830, 1.068, -.580], [.845, 1.072, -.25], [.845, 1.074, 0]], [(0, 0, -1), (0, .1, -1), (0, .7, -.8), (0, 1, -.05), (0, 1, 0)], [WD, WD, .15, .17, .17], .026, ends=False)
    B_ = A3(.74, .80, 0); e = vg.un(E - B_); Lb = np.linalg.norm(E - B_); A.st(M, 'str', [[.845, 1.074, 0], [.845, 1.072, .25], [.830, 1.068, .580], at(A3(.80, .935, 0), 1), at(B_ + e * .10, 1), at(B_ + e * .6 * Lb, 1), at(E, 1)] + side(1), [(0, 1, 0), (0, 1, .05), (0, .7, .8), (0, .1, 1), (0, 0, 1), (0, 0, 1)] + ns(1), np.interp(np.linspace(0, 1, 11), [0, .2, .3, 1], [.17, .15, WD, WD]), .026, ends=False)
    for v in (d, u): A.st(M, 'lop', [at(C_ + v * r, -1, h) for r, h in ((RR + .150, .012), (RR + .135, .042), (RR + .010, .064), (RR - .034, .030))], [(0, 0, -1)] * 3 + [-v * .8 + A3(0, 0, -.6)], [.120, .120, .100, .094], .014, ends=False, rep=24)
    A.ring3(M, 'rng', at(C_, -1, .034), (1, 0, 0), (0, 1, 0), RR, RR, .026, 12, 4); return M.finish(50)
# ---------------------------------------------------------------- 55: shin guard
def ironshin(M):
    """over the shin bandage, its top over the gathers of the trousers (.155 off); two cords round the leg"""
    T0, H, W = .150, .690, .68; v = np.array([k for k, _ in SHW]); hw = np.array([k for _, k in SHW]) * W / 2; u = np.array([-1, -.72, -.32, 0, .32, .72, 1.]); ys = T0 - v * H; f = lambda y: np.interp(-y, [-.15, -.03, .10, .22, .40, .54], [.186, .214, .200, .182, .154, .140])
    G = np.array([np.stack([a * u, 0 * u + y, -(.5 + f(y)) + .062 * (a * u / .34) ** 2], 1) for a, y in zip(hw, ys)]); p = P['shn']; X = np.stack([(.5 + a / W * u) * p.w for a in hw]); Y = np.repeat(v[:, None] * p.h, len(u), 1); x, y = p.uv(np.clip(X, .5, p.w - .5), np.clip(Y, .5, p.h - .5)); face(M, G, x, y, (0, 0, -1))
    o = np.concatenate([G[0], G[1:, -1], G[-1, ::-1][1:], G[::-1][1:, 0]]); q = P['shb']; X = 2 + 20 * np.abs(np.linspace(0, 6, len(o)) % 2 - 1); c = A3(0, ys.mean(), o[:, 2].mean()); I = o + [0, 0, .045] - (o - c) * [.02, .02, 0]; a = np.array([o, I]); face_o = np.cross(a[1, 9] - a[0, 9], a[0, 10] - a[0, 9]) @ (o[9] - c); M.grid(a, q.uv(X, 0)[0], q.uv(0, np.array([1., 5.]))[1], flip=face_o > 0)          # edge, .045 thick
    b = G[::3][:, [0, 3, 6]] + [0, 0, .045]; face(M, b, q.uv(np.array([2., 12, 22]), 0)[0], q.uv(0, np.linspace(2, 22, len(b)))[1], (0, 0, 1))
    for yc, k in ((.005, .166), (-.375, .060)):
        sheet(M, P['crd'], .5, .5, [.02, .5, .97, 1.03, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02], [yc + .030, yc, yc - .030], lambda t, y: rnd(np.asarray(t, float) % 4, k + .026 * (abs(np.mean(y) - yc) < .01), .75), yc + .030, gain=0, kv=5.4 / (.060 * 64), v0=.3, uf=lambda t: np.abs((np.asarray(t, float) * 64 / 95 + 1) % 2 - 1) * 94 + 1)
        w = np.interp(yc, ys[::-1], hw[::-1])
        for s in (1, -1): lathe(M, 'crd', A3(s * w, yc, -(.5 + f(yc)) + .050), [(.058, .014), (.0, .052), (-.058, .014)], axis=(0, 1, .1), n=6)
# ---------------------------------------------------------------- 54: mask
MW = [(0, .130), (.025, .225), (.08, .325), (.18, .412), (.32, .465), (.48, .462), (.64, .410), (.78, .328), (.90, .228), (.97, .138), (1, .070)]          # (down, half width)
def plainmask():
    """plain wooden mask, two eye slits, a cord round the head with a knot on each side. Lies in front of the inner hood (.68) and inside the edge of TieHood"""
    M = Mesh('PlainMask', 'Head'); T0, H = .50, 1.05; v = np.array([k for k, _ in MW]); hw = np.array([k for _, k in MW]); u = np.array([-1, -.80, -.50, -.20, 0, .20, .50, .80, 1.]); p = P['msk']; G = []
    for k, a in zip(v, hw): y = T0 - k * H; x = a * u; R = np.interp(k, [0, .10, .30, .55, .80, 1.], [.638, .662, .672, .690, .700, .672]) + .016 * np.exp(-(x / .075) ** 2) * np.interp(k, [.25, .42, .60, .72], [0, 1, 1, 0]); G.append(np.stack([x, 0 * x + y, -np.sqrt(R ** 2 - x ** 2)], 1))
    G = np.array(G); X, Y = p.uv(np.clip(np.abs(hw[:, None] * u) * 64 * 1.03 + .15, .15, p.w - .5), np.clip(np.repeat(v[:, None] * (p.h - .8) + .4, len(u), 1), .4, p.h - .4)); face(M, G, X, Y, (0, 0, -1))
    o = np.concatenate([G[0], G[1:, -1], G[-1, ::-1][1:], G[::-1][1:, 0]]); r = o * [1, 0, 1]; I = o * [.985, 1, 1] - r / np.linalg.norm(r, axis=1, keepdims=True) * .040; c = A3(0, 0, o[:, 2].mean()); a = np.array([o, I]); g = np.cross(a[1, 14] - a[0, 14], a[0, 15] - a[0, 14]) @ (o[14] - c); M.grid(a, p.uv(24.5 + 0 * o[:, 0], 0)[0] + np.array([[0], [1.]]) * p.c.k * 2.4, p.uv(0, np.clip((T0 - o[:, 1]) / H * p.h, .4, p.h - .4))[1] + np.zeros((2, 1)), flip=g > 0)
    y = .035; an = np.radians(np.linspace(44.5, 181, 8))
    for s in (1, -1): SU.cord(M, 'crd', [(s * np.sin(t) * .624, y - .003 * k, -np.cos(t) * .624) for k, t in enumerate(an)], [(s * np.sin(t), 0, -np.cos(t)) for t in an], .050, .022)          # two halves that meet at the back
    for s in (1, -1):
        k = A3(s * .482, y, -.478); lathe(M, 'crd', k, [(.062, .014), (.030, .046), (-.030, .046), (-.062, .014)], axis=(0, 1, 0), n=6)
        for dx, L in ((.020, .31), (-.012, .23)): hose(M, 'crd', [k + A3(s * dx, -.03, -.012), k + A3(s * (dx + .012), -L * .55, -.030), k + A3(s * dx, -L, -.028)], .016, 4, sub=0)
    return M.finish(55)
# ---------------------------------------------------------------- 54: cord belt with three capsules
def capsulebelt():
    """double cord round the waist, over a waist wrap (.14 to .16 off); three bamboo capsules on the wearer's left in front. All above y -.50"""
    M = Mesh('CapsuleBelt', 'Torso'); p = P['rop']; yb = -.205; h = .088; T = np.array([.02, .97, 1.03, 1.5, 2., 2.5, 2.97, 3.03, 3.97, 4.03, 4.5, 5., 5.5, 5.97, 6.02]); off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), .152, .172) + .022 * (abs(abs(np.mean(y) - yb) - h / 4) < .008)
    sheet(M, p, 1, .5, T, [yb + h / 2, yb + h / 4, yb, yb - h / 4, yb - h / 2], off, yb + h / 2, gain=0, tuck=(1, 1), kv=p.h / (h * 64), uf=lambda t: np.abs((np.asarray(t, float) * 64 / 127 + 1) % 2 - 1) * 126 + 1); z = -.5 - .172
    for i, x in enumerate((-.38, -.56, -.74)):
        c = A3(x, -.374 - .003 * (i == 1), z - .040); lathe(M, 'bam', c, CAP, axis=(.03 * (i - 1), 1, 0), n=8); lathe(M, 'crd', c + A3(0, .128, 0), [(.022, .016), (0, .036), (-.022, .016)], n=6)
        for s in (1, -1): hose(M, 'crd', [c + A3(s * .014, .135, 0), A3(x + s * .024, yb + .010, z - .034), A3(x + s * .024, yb + .056, z + .004)], .013, 3, sub=0)
    pillow(M, P['knt'], A3(.06, yb, z - .004), (.125, .125, .050), E3, (3, 3), .4, edge=.7); return M.finish(50)
# ---------------------------------------------------------------- 54: bracer
def splintguard(M):
    """cloth round the forearm over a bandage (.063 off), seven iron splints: three outside, two in front, two behind"""
    o = [(-.235, .072), (-.248, .096), (-.36, .106), (-.62, .104), (-.742, .098), (-.755, .072)]; sheet(M, Half(P['brc']), .5, .5, [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02], [y for y, _ in o], limb_off(o, .75), -.235, gain=.6, tuck=(1, 1), kv=36 / (.52 * 64))
    for t in (.18, .5, .82, 1.24, 1.60, 3.76, 3.40):
        a = 0 if t < 1 else (1 if t < 2 else 3); n = A3((1, 0, 0) if a == 0 else (0, 0, -1) if a == 1 else (0, 0, 1)); s = np.cross((0, 1, 0), n); x, z = outline(np.array([t]), .5, .5, np.array([.108])); c = A3(x[0], -.495, z[0]) + n * .020; w, h = .056, .215
        G = np.array([[c + s * i * w + A3(0, j * h, 0) for i in (-1, 1)] for j in (1, -1)]); q = P['spl']; A.shell(M, 'spl', G, np.array([[.4, .4], [q.w - .4] * 2]), np.array([[.4, q.h - .4]] * 2), np.broadcast_to(n, G.shape), .030)
    for y in (-.366, -.624): k = A3(-.18, y, -.5 - .118); lathe(M, 'crd', k, [(.046, .012), (0, .036), (-.046, .012)], axis=(1, 0, 0), n=6); hose(M, 'crd', [k + A3(.01, -.01, -.014), k + A3(.025, -.06, -.018), k + A3(.02, -.115, -.006)], .014, 3, sub=0)
# ---------------------------------------------------------------- 56: tray and towel
def fishtray():
    """round woven tray flat on the back, open side out, on a cord over the right shoulder and under the left arm"""
    M = Mesh('FishTray', 'Torso'); R = .575; c = A3(0, .37, .5 + .175); n = 18; t = np.linspace(0, 2 * np.pi, n + 1); p = P['wea']; ring = lambda r, z: c + np.stack([np.cos(t) * r, np.sin(t) * r, 0 * t + z], 1); rs = np.array([.002, .34, R - .055]); X = np.array([40 + np.cos(t) * r / R * 40 for r in rs]); Y = np.array([40 - np.sin(t) * r / R * 40 for r in rs])
    face(M, [ring(r, z) for r, z in zip(rs, (.030, .032, .046))], *p.uv(X, Y), (0, 0, 1)); lathe(M, 'rim', c, [(.046, R - .060), (.108, R - .042), (.120, R - .018), (.108, R), (.020, R - .030), (.0, R - .070)], axis=(0, 0, 1), n=n)
    face(M, [ring(r, .0) for r in (R - .070, .002)], *p.uv(X[[2, 0]], Y[[2, 0]]), (0, 0, -1))
    for s in (1, -1): a = np.linspace(-1, 1, 6); hose(M, 'grp', [c + A3(s * (R - .020 + .135 * np.cos(q * np.pi / 2) ** .7), q * .150, .075 + .02 * np.cos(q * 1.5)) for q in a], .023, 4, sub=0)
    g = lambda s, y: c + A3(s * (R + .06), y, .05); hose(M, 'grp', [c + A3(.50, .30, .06), (.70, .96, .672), (.77, 1.098, .590), (.78, 1.140, .30), (.78, 1.140, -.42), (.75, 1.085, -.640), (.60, .87, -.688), (.05, .50, -.715), (-.45, .20, -.690), (-.92, .03, -.655), (-1.085, -.005, -.52), (-1.090, .0, .45), (-.95, .09, .62), c + A3(-.52, -.20, .055)], .021, 4, sub=0); return M.finish(48)
ZT = .165          # how far the waist of 56 stands off in front
def stripetowel():
    """hand towel, folded double, tucked in at the waist in front on the wearer's right: goes in over the sloping edge of the apron of 56 (edge at x .75: y .05, x .85: y -.15)"""
    M = Mesh('StripeTowel', 'Torso'); x0 = .775; p = P['twl']; u = np.linspace(0, 1, 7)
    def layer(z0, dx, w1, V, amp, th):
        G = []
        for v, y, dz in V: x = dx * v + (.5 - u) * lerp(.215, w1, S01(v / .70) ** .8); G.append(np.stack([x0 + x, y - .75 * x * (1 - v) ** 5, -(.5 + z0 + dz) - amp * np.cos((u - .5) * 4 * np.pi) * lerp(1, .30, v)], 1))
        G = np.array(G); n = np.broadcast_to(A3(0, .05, -1.), G.shape); A.shell(M, 'twl', G, np.repeat((u * (p.w - .8) + .4)[None], len(V), 0), np.repeat(np.array([v * (p.h - .8) + .4 for v, _, _ in V])[:, None], 7, 1), n, th)
    layer(ZT, .02, .400, [(0, -.060, .004), (.20, -.150, .004), (.60, -.330, .008), (1, -.495, .010)], .006, .012)
    layer(ZT, 0, .395, [(0, -.075, -.110), (.03, -.030, -.060), (.05, -.008, .010), (.10, -.030, .036), (.30, -.130, .042), (.55, -.245, .044), (.80, -.355, .046), (1, -.455, .046)], .010, .016); return M.finish(50)
BB = dict(IronLayers=(ironlayers, Q), RingStrap=(ringstrap, Q), **two(Q, 'IronShin', 'Leg', ironshin, cr=48), PlainMask=(plainmask, Q), CapsuleBelt=(capsulebelt, Q), **two(Q, 'SplintGuard', 'Arm', splintguard, cr=48), FishTray=(fishtray, Q), StripeTowel=(stripetowel, Q))
if __name__ == '__main__': run('mist_acc11', {Q: (2048, 2048)}, PAINTERS, BB, [])
