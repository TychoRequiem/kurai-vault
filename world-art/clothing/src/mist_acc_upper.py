"""mist_acc_upper 2026-12-26: chest, waist plate, head and leg accessories of the Mist outfits 17, 14, 15 and 16. One sheet, half height: painted at 2048 x 1024, 1024 x 512 in the game.
build_mau.ps1 [-Paint] [-Looks ..]      tools: acc_42.py, acc_46.py, sand_acc_upper.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ. Clearances measured with surf_mau.py."""
import acc_42 as B
from acc_42 import *
A = B.A; Q = A.Q = 'mist_acc_upper'; SETS.clear()
# name: width, height (1/64 stud), pixels per unit at 2048
A.SPEC = SPEC = dict(str=(150, 9, 7), lop=(24, 9, 8), rng=(20, 20, 5), plt=(28, 13, 10), crd=(96, 6, 7), hbd=(128, 19, 7), ovl=(100, 11, 7), knt=(24, 24, 6), wod=(32, 60, 5), bnd=(128, 19, 7), cas=(24, 42, 9), cfl=(24, 18, 9), msk=(128, 38, 6.6))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
LEA, LIN, WOOD, METAL, THR = '#463c38', '#c6c9cf', '#7d6a55', '#8d9298', '#6b5c54'
def lea(p, a, b): cel(p.c, .26); p.done(weave=0, dirt=.05, wear=.35, sun=.16, relief=1.5, rough=.62, pad=14, shade=lerp(a, b, p.c.y / p.c.h))
def grain(c, a=.8): c.ripple(.20 * a, 9, 10); c.H += .025 * c.noise(1.1, 1.3); c.C = np.clip(c.C * (1 + (.030 * c.noise(9, 10))[..., None]), 0, 1)
def calm(c, k=.12):
    """light cloth: only the fine grain of the shared finish, no blotches (as Mist 17)"""
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
# ---------------------------------------------------------------- paint
def paint_straps():
    p, c = new('str', 6101, False, 1.0, HIDE); grain(c, .5); c.H += .8 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (152, y)], (0,), 2.6, 1.4, .34) for y in (1.5, c.h - 1.5)]; lea(p, 1.04, .96)
    # the end that goes through the ring: x 0 = sewn end, 24 = behind the ring
    p, c = new('lop', 6102, False, 1.0, HIDE); grain(c, .5); w, h = c.w, c.h; c.H += .8 * np.sin(np.pi * S01(c.y / h)) ** .5; q = [(1.7, 1.6), (9.5, 1.6), (9.5, h - 1.6), (1.7, h - 1.6), (1.7, 1.6)]; stitches(c, q, (0,), 2.2, 1.3, .5); ink(c, [(.4, 0), (.4, h)], .45, .4); c.D *= 1 - .25 * np.exp(-((c.x - 13.5) / 1.6) ** 2); lea(p, 1.10, 1.02)
    p, c = new('rng', 6103, False, .8, METAL, 0); c.M[:] = 1; c.H += .05 * c.noise(3, 3); p.done(dirt=.10, wear=.3, pad=14)
def paint_plate():
    p, c = new('plt', 6110, False, .9, METAL, 0); w, h = c.w, c.h; c.M[:] = 1; c.H += .04 * c.noise(6, 4); c.C = np.clip(c.C * (1 + (.05 * c.noise(7, 9))[..., None]), 0, 1); d = np.minimum(np.minimum(c.x, w - c.x), np.minimum(c.y, h - c.y)); c.D *= 1 - .22 * np.exp(-((d - 1.1) / .35) ** 2)
    for x in (3., w - 3.):
        for y in (3.3, h - 3.3): q = np.hypot(c.x - x, c.y - y); c.D *= 1 - .45 * np.exp(-((q - 1.05) / .28) ** 2); c.H += .9 * np.clip(1 - (q / .95) ** 2, 0, 1) ** .5
    p.done(dirt=.04, wear=.3, pad=14, sun=.12)
    p, c = new('crd', 6111, True, .8); c.H += 1.1 * np.sin(np.pi * S01(c.y / 6)) ** .7; q = (c.x / 4.8 + c.y / 7) % 1; c.D *= 1 - .20 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); c.H += .5 * np.sin(np.pi * q) ** .6; calm(c); fine(p, 1.02, .98, twill=0, celshade=0, wear=.15, dirt=.02)
def paint_wrap():
    # head cloth: x 0 = middle of the back, 128 = forehead, mirrored; y 0 = top
    p, c = new('hbd', 6120, False, 1.8); c.ripple(.10, 11, 6); w, h = c.w, c.h; [c.fold((x, y), (x1, y1), bend=b, w=1.9, amp=a, taper=(.12, .12)) for x, y, x1, y1, b, a in ((-4, 6, 40, 9, .04, 1.3), (30, 13, 74, 8.5, -.04, 1.3), (62, 5, 104, 10, .05, 1.2), (90, 14, 134, 11, -.03, 1.3))]; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (1.8, h - 1.8)]; calm(c); fine(p, 1.05, .94, twill=.022, celshade=.18, dirt=.015, wear=.3)
    p, c = new('ovl', 6121, False, 1.5); w, h = c.w, c.h; [c.fold((x, y), (x + 40, y1), w=1.5, amp=1.1, taper=(.15, .15)) for x, y, y1 in ((-6, 4, 6.5), (28, 7.5, 5), (62, 4.5, 6.5))]; [ink(c, [(-2, y), (102, y)], .35, .28) for y in (.5, h - .5)]; calm(c); fine(p, 1.07, .95, twill=.022, celshade=.16, dirt=.015, wear=.3)
    p, c = new('knt', 6122, False, 1.4); c.H += 1.8 * np.sin(np.pi * S01(c.x / 24)) + 1. * np.sin(np.pi * S01(c.y / 24)); [c.fold((q, 0), (12 + (q - 12) * .5, 24), w=1.5, amp=1., taper=(.2, .2)) for q in (5, 12, 19)]; calm(c); fine(p, 1.08, .92, celshade=.14, dirt=.015)
    p, c = new('wod', 6124, True, .8, WOOD, 0); g = c.noise(1.1, 26); c.C = np.clip(c.C * (1 + (.05 * g + .03 * c.noise(3, 40))[..., None]), 0, 1); c.H += .12 * g; clean(p, 1.04, .96, dirt=.06, rough=.62, pad=14, weave=0)
def paint_leg():
    # linen wound five times round the thigh: every turn lies over the one below
    p, c = new('bnd', 6130, False, 1.2); w, h = c.w, c.h; c.ripple(.08, 12, 5); r = np.random.default_rng(15)
    for i, y in enumerate((3.9, 7.6, 11.2, 14.9)): e = y + .55 * np.sin(c.x / 128 * np.pi * 1.5 + i * 1.7); c.H += .55 * sstep(3.6, 0, e - c.y) * (c.y < e); c.D *= 1 - .40 * np.exp(-((c.y - e - .15) / .32) ** 2); c.D *= 1 - .13 * sstep(1.9, 0, c.y - e) * (c.y > e)
    [c.fold((x, y), (x + r.uniform(12, 20), y + r.uniform(-.6, .6)), w=.7, amp=.35, taper=(.3, .3)) for x, y in zip(r.uniform(0, 116, 9), r.uniform(1.5, h - 1.5, 9))]; calm(c); fine(p, 1.03, .96, twill=.03, celshade=.10, dirt=.02, wear=.3)
    p, c = new('cas', 6131, False, 1.4, LEA, 0); grain(c, 1.); w, h = c.w, c.h; stitches(c, [(4.4, -2), (4.4, h - 4.6), (w - 4.4, h - 4.6), (w - 4.4, -2)], (0,), 2.6, 1.4, .5, col=THR); c.D *= 1 - .30 * sstep(19, 15, c.y); crease(c, 8, 33, 16, 28, .5, 1.8); lea(p, 1.03, .93)
    p, c = new('cfl', 6132, False, 1.2, LEA, 0); grain(c, 1.); w, h = c.w, c.h; stitches(c, [(4., -2), (4., h - 3.4), (w - 4., h - 3.4), (w - 4., -2)], (0,), 2.6, 1.4, .5, col=THR); lea(p, 1.12, 1.03)
def paint_mask():
    # x 0 = middle of the back, 128 = nose, mirrored; y 0 = upper edge
    p, c = new('msk', 6140, False, 2.0); c.ripple(.10, 11, 8); w, h = c.w, c.h; [c.fold((x, y), (x1, y1), bend=b, w=2.2, amp=a, taper=(.35, .05)) for x, y, x1, y1, b, a in ((2, 12, 62, 8, .05, 1.4), (2, 18, 78, 21, -.05, 1.5), (4, 25, 70, 32, -.05, 1.2), (84, 15, 120, 27, .06, 1.2))]; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (2., h - 2.)]; seamline(c, [(w - .2, 2), (w - .2, h)], (-1.5,), .5, .6, .3); calm(c); fine(p, 1.05, .93, twill=.022, celshade=.20, dirt=.015, wear=.3)
PAINTERS = [paint_straps, paint_plate, paint_wrap, paint_leg, paint_mask]
# ---------------------------------------------------------------- 17: crossed straps
RY, RR = .43, .118          # height of the rings, radius
def crossstraps():
    """four leather straps between a ring on the chest and one on the back: two over the shoulders, two round the sides above a waist wrap. Fits a close top (17: inside .11 off the body under y .20, .09 above that); stays outside a collar of .67"""
    M = Mesh('CrossStraps', 'Torso'); WD = .135; zf = lambda y: float(np.interp(y, [.14, .26], [.624, .604]))
    for b in (-1, 1):          # front, back
        for s in (1, -1):
            for up in (1, 0):
                e = A3(s * .75, .985, 0) if up else A3(s * .965, .045, 0); d = e - A3(0, RY, 0); L = np.linalg.norm(d); d /= L; at = lambda r, h=0.: (lambda q: A3(q[0], q[1], b * (zf(q[1]) + h)))(A3(0, RY, 0) + d * r)
                P_ = [at(r) for r in ((RR - .01, L) if up else (RR - .01, .62 * L, L))]; n = [(0, 0, b)] * (len(P_) - 1)
                if up: P_ += [[s * .765, 1.066, b * .535], [s * .772, 1.080, b * .25], [s * .772, 1.082, 0]]; n += [(0, .3, b), (0, .8, b * .6), (0, 1, b * .05), (0, 1, 0)]
                else: P_ += [[s * 1.055, .020, b * .535], [s * 1.066, .010, b * .25], [s * 1.066, .008, 0]]; n += [(s * .3, 0, b), (s * .8, 0, b * .6), (s, 0, b * .05), (s, 0, 0)]
                A.st(M, 'str', P_, n, WD, .024, ends=False)
                A.st(M, 'lop', [at(r, h) for r, h in ((RR + .165, .012), (RR + .150, .042), (RR + .010, .066), (RR - .036, .030))], [(0, 0, b), (0, 0, b), (0, 0, b), -d * .8 + A3(0, 0, b * .6)], [.128, .128, .106, .100], .014, ends=False, rep=24)
        A.ring3(M, 'rng', A3(0, RY, b * (zf(RY) + .034)), (1, 0, 0), (0, 1, 0), RR, RR, .021, 12, 4)
    return M.finish(50)
# ---------------------------------------------------------------- 14: headband plate on a cord, round the waist
YW = -.225
def waistcord():
    """lies on the waist band and over the cord of 14 (mist_14hd.knotband); also over a linen waist wrap"""
    M = Mesh('WaistCord', 'Torso'); T = np.array([0, .5, .97, 1.03, 1.6, 2.0, 2.4, 2.97, 3.03, 3.5, 3.97, 4.03, 4.6, 5.0, 5.4, 5.97, 6.]); o = .118 - .050 * side6(T % 6) + .014 * np.sin(np.pi * np.clip(T % 3 - 1, 0, 2) / 2) + .044; x, z = outline(T % 6, 1, .5, o); sd = side6(T % 6); e = np.isin(np.round(T, 2), (.97, 1.03, 2.97, 3.03, 3.97, 4.03, 5.97)); n = np.stack([np.sign(x) * (sd | e), 0 * x, np.sign(z) * (~sd | e)], 1)
    A.st(M, 'crd', np.stack([x, 0 * x + YW, z], 1), n, .078, .026, ends=False); c = A3(0, YW, -.5 - .118 - .014 - .046); pillow(M, P['plt'], c, (.46, .205, .046), E3, (4, 2), 0., edge=.86, bend=.004)
    for s in (1, -1): lathe(M, 'crd', c + A3(s * .262, 0, -.016), [(.050, .012), (.030, .046), (-.030, .046), (-.050, .012)], axis=(0, 1, 0), n=7)          # the knot on both ends of the plate
    return M.finish(50)
# ---------------------------------------------------------------- 14: light head cloth with a stick
HA = np.r_[-np.pi, -2.7, -2.3, -1.9, -1.45, -1.0, -.5, 0, .5, 1.0, 1.45, 1.9, 2.3, 2.7, np.pi]
def ring_(rows, r0, tilt):
    """folded cloth round the head. rows: height, distance, place on the painting; tilt = how much lower it sits behind"""
    p = P['hbd']; a = HA; X = np.clip(np.abs(a) / np.pi * 128, .3, 127.7); G = []
    for y, o, v in rows: r = r0 + o + (p.rel(X, np.full(len(a), v)) - MED(p)) * .7 * (1 < v < 18); G.append(np.stack([np.sin(a) * r, y - tilt * (1 + np.cos(a)) / 2, np.cos(a) * r + .01], 1))
    return np.array(G), p.uv(X, 0)[0], p.uv(0, np.array([q[2] for q in rows]))[1]
def stickcloth():
    """linen folded round the head, knotted in front on the wearer's left, a wooden stick through the knot"""
    M = Mesh('StickCloth', 'Head'); G, X, V = ring_([(.540, -.030, .4), (.528, .020, 1.6), (.465, .042, 6), (.375, .044, 12.5), (.292, .024, 17.3), (.280, -.030, 18.6)], .640, .05); vg.flat(M, G, X, V, (0, 0, 1)); an = lambda t, r, y: A3(-np.sin(t) * r, y, -np.cos(t) * r + .01); K = .62          # K = angle of the knot from the nose
    t = np.linspace(-1.25, K, 8); A.st(M, 'ovl', [an(q, .684 + .012 * np.sin((q + 1.25) / 1.87 * np.pi), lerp(.480, .395, (q + 1.25) / 1.87)) for q in t], [an(q, 1, 0) for q in t], [.03, .15, .17, .17, .16, .12], .018, ends=False)
    t = np.linspace(K, 2.35, 6); A.st(M, 'ovl', [an(q, .686, lerp(.400, .455, (q - K) / 1.73)) for q in t], [an(q, 1, 0) for q in t], [.12, .16, .15, .03], .016, ends=False)
    n = an(K, 1, 0) * [1, 0, 1]; n /= np.linalg.norm(n); g = A3(-np.cos(K), 0, np.sin(K)); k = an(K, .690, .395); R = np.stack([-g, A3(0, 1, 0), -n], 1); pillow(M, P['knt'], k, (.19, .24, .125), R, (3, 3), .6)          # g = tangent, away from the nose
    A.st(M, 'ovl', [k + n * .05 + g * .02 + A3(0, -.07, 0), k + n * .07 + g * .06 + A3(0, -.18, 0), k + n * .055 + g * .11 + A3(0, -.31, 0)], [n, n, n], [.09, .16, .15], .018)
    d = g * .93 + A3(0, .34, 0) + n * .03; d /= np.linalg.norm(d); lathe(M, 'wod', k + n * .098 + d * .03, [(.44, .004), (.43, .034), (.36, .040), (-.10, .032), (-.40, .010), (-.44, .003)], axis=d, n=7); return M.finish(55)
# ---------------------------------------------------------------- 15: linen thigh band with a narrow case
def thighcase():
    """right leg, over wide gathered trousers (MistMottleLeg: up to .105 off at this height). Everything stays under y .53: the tunic of 15 ends at .52"""
    M = Mesh('ThighCase', 'Right Leg'); q = Half(P['bnd']); sheet(M, q, .5, .5, [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02], [.455, .443, .36, .25, .177, .165], limb_off([(.455, .076), (.443, .100), (.36, .110), (.25, .120), (.177, .126), (.165, .104)], .62), .455, gain=.5, tuck=(1, 1), kv=18.4 / (.29 * 64))
    R = rot_z(6) @ rot_y(-90); c = A3(.620, .225, 0); pillow(M, P['cas'], c, (.27, .56, .150), R, (3, 4), .5, edge=.88); f = c + R @ A3(0, .185, -.020); pillow(M, P['cfl'], f, (.292, .215, .160), R, (3, 3), .4, edge=.90)
    t = f + R @ A3(0, -.075, -.168); lathe(M, 'wod', t, [(.078, .006), (.074, .024), (-.074, .024), (-.078, .006)], axis=R @ A3(0, 1, 0), n=6, v0=6, v1=30); n = R @ A3(0, 0, -1); A.st(M, 'cas', [t + R @ A3(-.055, 0, .012), t + R @ A3(-.030, 0, -.018), t + R @ A3(.030, 0, -.018), t + R @ A3(.055, 0, .012)], [n] * 4, .036, .012, ends=False, rep=30)
    for y in (.385, .235):          # two leather loops from the case to the linen
        for s in (1, -1): A.st(M, 'cas', [(.655, y, s * .125), (.660, y, s * .165), (.648, y, s * .235)], [(.3, 0, s), (.8, 0, s * .6), (1, 0, 0)], .070, .014, ends=False, rep=30)
    return M.finish(50)
# ---------------------------------------------------------------- 16: headband with two ties
def tiedband():
    """forehead band with plate and two wide ties. They hang close to the neck and end at head y -.29 (torso 1.21), so they stay inside the high collar of 16 (the ties of the present headband go through it) and inside a neck scarf"""
    M = Mesh('TiedBand', 'Head'); G, X, V = ring_([(.515, -.030, .4), (.504, .016, 1.6), (.450, .030, 6), (.355, .030, 12.5), (.302, .018, 17.3), (.291, -.030, 18.6)], .640, 0.); vg.flat(M, G, X, V, (0, 0, 1))
    s = np.r_[0, .004, np.linspace(.03, .97, 5), .996, 1.]; q = (s - .5) * .90; e = np.r_[-.032, -.008, np.zeros(5), -.008, -.032]; r = .682; h = .118; Y = [h, h - .006, h - .018, -h + .018, -h + .006, -h]; O = [-.02, .012, .020, .020, .012, -.02]; p = P['plt']
    face(M, np.array([np.stack([-np.sin(q) * (r + o + e), 0 * q + .403 + y, -np.cos(q) * (r + o + e) + .01], 1) for y, o in zip(Y, O)]), p.uv(np.clip(s * p.w, .4, p.w - .4), 0)[0], p.uv(0, np.array([.4, .7, 1.2, 11.8, 12.3, 12.6]))[1], (0, 0, -1))
    k = A3(0, .400, .670); pillow(M, P['knt'], k, (.19, .21, .10), rot_y(180), (3, 3), .6)
    for s, L in ((1, .69), (-1, .60)): A.st(M, 'ovl', [k + A3(s * .02, -.03, .050), k + A3(s * .065, -.15, .070), k + A3(s * .115, -.15 - (L - .15) * .5, .078), k + A3(s * .150, -L + .07, .072), k + A3(s * .185, -L, .068)], [(s * .1, .2, 1)] + [(s * .15, 0, 1)] * 4, [.09, .17, .205, .20, .05], .018, ends=False)
    return M.finish(55)
def nosecloth():
    """close cloth over nose, mouth and chin, tied at the back. In front it goes under the chin and lies against the head there; beside and behind it ends at head y -.42 to -.27, above the foot of the high collar of 16. At most .69 off the middle in front"""
    M = Mesh('NoseCloth', 'Head'); p = P['msk']; D = np.array([0, 14, 40, 75, 110, 145, 172.]); d = np.radians(np.r_[-D[::-1], D[1:]]); k = np.abs(np.degrees(d)); X = np.clip(128 - k / 180 * 128, .3, 127.7)          # d = angle from the nose
    top = np.interp(k, D, [.03, -.01, -.095, -.05, -.02, -.05, -.09]); low = np.interp(k, D, [-.590, -.590, -.580, -.52, -.43, -.36, -.27]); G = []; Y = [.4, 1.2, 8, 17, 28, 36.8, 37.6]
    for v, o in zip(Y, (-.028, .012, .022, .026, .014, .000, -.030)): q = (v - .4) / 37.2; r = .622 + o + .040 * np.exp(-(k / 17) ** 2) * np.interp(q, [0, .1, .30, .55, 1], [.7, 1, .8, .2, 0]) - .055 * S01((q - .50) / .5) ** 1.5 * np.exp(-(k / 85) ** 2) + (p.rel(X, np.full(len(d), v)) - MED(p)) * .6 * (.1 < q < .9); G.append(np.stack([-np.sin(d) * r, lerp(top, low, q), -np.cos(d) * r + .01], 1))
    vg.flat(M, np.array(G), p.uv(X, 0)[0], p.uv(0, np.array(Y))[1], (0, 0, -1)); c = A3(0, -.185, .632); pillow(M, P['knt'], c, (.18, .17, .070), rot_y(180), (3, 3), .4)
    for s, L in ((1, .20), (-1, .15)): A.st(M, 'ovl', [c + A3(s * .02, -.03, .035), c + A3(s * .08, -.05 - L * .4, .052), c + A3(s * .13, -.05 - L, .045)], [(s * .1, .2, 1), (s * .15, 0, 1), (s * .15, 0, 1)], [.08, .14, .06], .014, ends=False)
    return M.finish(58)
BB = dict(NoseCloth=(nosecloth, Q), TiedBand=(tiedband, Q), CrossStraps=(crossstraps, Q), WaistCord=(waistcord, Q), StickCloth=(stickcloth, Q), ThighCase=(thighcase, Q))
if __name__ == '__main__': run('mist_acc_upper', {Q: (2048, 1024)}, PAINTERS, BB, [])
