"""KuraiAcc46 2026-12-24: the separate accessories of Leaf 4, 5 and 6 (4/5/6-hd-accessories.png). One sheet a46: painted at 2048, 1024 in the game.
python acc_46.py [paint] [glb] nopic    (or: hd.ps1 acc_46.py -A "paint" -Small a46)
Torso pieces are modelled over a vest (front .745, back .69, shoulder 1.15, side 1.115); THIN brings them in to a bare chest."""
from hd import *
import villagegear as vg; from villagegear import lathe, hose
SETS.clear(); Q = 'a46'
FZ, BZ, TY, SX = .745, .69, 1.15, 1.115          # surface the torso pieces lie on
E3 = np.eye(3); W12 = [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02]
# name: width, height (1/64 stud), pixels per unit at 2048
SPEC = dict(cap=(256, 64, 4.6), rol=(128, 80, 5.4), wov=(200, 60, 5.0), knt=(128, 46, 6.4), bag=(54, 42, 7), bgf=(56, 28, 7), pad=(64, 44, 7), strp=(150, 13.4, 7), brn=(150, 9, 7), web=(150, 9, 7), bnd=(128, 9, 7),
            spr=(34, 34, 8), can=(36, 36, 7.4), ppr=(96, 34, 6.4), cuf=(128, 18, 6.4), pch=(22, 34, 9), pcf=(23, 15, 9), plt=(42, 18, 10), tail=(18, 40, 7), kno=(28, 28, 6), rop=(128, 12, 6), blk=(128, 6, 7), lac=(64, 12, 6.4),
            crd=(96, 6, 7), bea=(32, 16, 6.4), lns=(24, 24, 6), tag=(20, 40, 5), iron=(20, 20, 5), dirn=(20, 20, 5), hoop=(20, 20, 5))
def layout():
    """shelves: high pieces first. The place depends on SPEC only: a model stays valid when a painting changes"""
    at, m, rows, top = {}, 16, [], 0          # rows = [x reached, y, height]
    for n, (w, h, k) in sorted(SPEC.items(), key=lambda q: (-q[1][1] * q[1][2], q[0])):
        a, b = int(w * k) + 2 * m, int(h * k) + 2 * m; r = next((r for r in rows if r[0] + a <= 2048), None)
        if r is None: r = [0, top, b]; rows.append(r); top += b
        at[n] = (r[0] + m, r[1] + m); r[0] += a
    assert top <= 2048, top
    return at
AT = layout()
def new(n, seed, wrap=False, smooth=1.6, col=CLO, tint=1): w, h, k = SPEC[n]; return pnt(n, Q, *AT[n], w, h, k, seed, wrap, smooth, col, tint)
GO = dict(twill=0, rough=.60, wear=1.1, dirt=.15)
HIDE, BRN, BLK = '#f2f0ee', '#5a4033', '#2b2b2e'

# ---------------------------------------------------------------- paint
def hide(c, amp=1.):
    """grain, faint colour spots and small creases of leather"""
    c.ripple(.22 * amp, 8, 9); c.H += .035 * c.noise(1.1, 1.3); c.C = np.clip(c.C * (1 + (.055 * c.noise(8, 9) + .016 * c.noise(1., 1.2))[..., None]), 0, 1)
def band_(n, seed, col, tint, holes=(), edge=1.7):
    """leather strap: rounded edges, burnished rim, a row of stitches along both sides"""
    p, c = new(n, seed, False, 1.0, col, tint); hide(c, .8); h, w = c.h, c.w; c.H += .8 * np.sin(np.pi * S01(c.y / h)) ** .5; rim = sstep(1.0, .3, np.minimum(c.y, h - c.y)); c.shade(rim, .62)
    for y in (edge, h - edge): ink(c, [(-2, y + (.62 if y < h / 2 else -.62)), (w + 2, y + (.62 if y < h / 2 else -.62))], .3, .25); stitches(c, [(-2, y), (w + 2, y)], (0,), 2.4, 1.3, .42, col='#94806a' if tint == 0 else None)
    for x in holes: d = np.hypot(c.x - x, c.y - h / 2); c.shade(sstep(.95, .7, d), .25); c.H -= .9 * sstep(1.0, .6, d); c.H += .25 * np.exp(-((d - 1.25) / .3) ** 2)
    r = np.random.default_rng(seed); [ink(c, [(x, y), (x + r.uniform(1, 4), y + r.uniform(-1, 1))], .18, .22) for x, y in zip(r.uniform(0, w, 26), r.uniform(edge + 1, h - edge - 1, 26))]
    fine(p, 1.04, .96, **GO)
def paint_leather():
    band_('strp', 4601, HIDE, 1, np.arange(8, 60, 7)); band_('brn', 4602, BRN, 0, np.arange(8, 40, 6), 1.4)
    p, c = new('blk', 4603, False, .8, BLK, 0); hide(c, .5); c.H += .6 * np.sin(np.pi * S01(c.y / 6)) ** .5; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (1.2, 4.8)]; fine(p, 1.05, .95, **GO)
    p, c = new('pad', 4604, False, 1.8, HIDE); hide(c, 1.6); w, h = c.w, c.h; d = np.minimum(np.minimum(c.x, w - c.x), np.minimum(c.y, h - c.y)); m = sstep(2.6, 2.3, d); c.layer(m, '#d2ccc6', .8, keep=.6, shadow=.45); c.hem(m, 1., .6); inset(c, 1 - m, 1.5)
    r = np.random.default_rng(4); [ink(c, [(x, y), (x + r.uniform(-5, 5), y + r.uniform(2, 7))], .18, .13) for x, y in zip(r.uniform(5, w - 5, 14), r.uniform(5, h - 9, 16))]; [crease(c, *q) for q in ((10, 12, 26, 17, .7, 1.8), (50, 28, 38, 34, .7, 1.8), (22, 36, 34, 32, .6, 1.6))]; fine(p, 1.08, .88, **GO)
    p, c = new('cuf', 4605, False, 1.2, HIDE); hide(c); [(c.layer(m, '#dcd6d0', .9, keep=.5, shadow=.55), c.hem(m, .9, .6)) for m in (c.rect(-9, -3, 140, 3.6), c.rect(-9, 14.4, 140, 22))]; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (2.4, 15.6)]; fine(p, 1.04, .94, **GO)
    p, c = new('pch', 4606, False, 1.6, BLK, 0); hide(c); c.H += .6 * np.sin(np.pi * S01(c.x / 22)) ** .5; stitches(c, [(1.8, 0), (1.8, 32.2), (20.2, 32.2), (20.2, 0)], (0,), col='#55555a'); ink(c, [(3, 0), (3, 31), (19, 31), (19, 0)], .3, .4); c.D *= 1 - .35 * sstep(16, 11, c.y); crease(c, 6, 28, 15, 24, .5, 1.6); fine(p, 1.1, .95, **GO)
    p, c = new('pcf', 4607, False, 1.3, '#323236', 0); hide(c); e = [(1.8, 0), (1.8, 8.6), (11.5, 13.0), (21.2, 8.6), (21.2, 0)]; stitches(c, e, (0,), col='#606066'); ink(c, [(.7, 0), (.7, 9.3), (11.5, 14.3), (22.3, 9.3), (22.3, 0)], .35, .5); fine(p, 1.15, 1.05, **GO)
def paint_metal():
    for n, col, t, sd in (('iron', '#7c8088', 0, 1), ('dirn', '#1e1f23', 0, 2), ('hoop', '#aeb2ba', 1, 3)): p, c = new(n, 4610 + sd, False, 1., col, t); c.M[:] = 0 if n == 'dirn' else 1; c.H += .05 * c.noise(.8, 2.4); p.done(dirt=.08, wear=.35, pad=12)
    p, c = new('plt', 4615, False, 1.0, '#858a92', 0); c.M[:] = 1; w, h = c.w, c.h; d = np.minimum(np.minimum(c.x, w - c.x), np.minimum(c.y, h - c.y)); c.H += .5 * sstep(.2, 1.4, d); ink(c, [(1.6, 1.6), (w - 1.6, 1.6), (w - 1.6, h - 1.6), (1.6, h - 1.6), (1.6, 1.6)], .3, .22); c.D *= 1 + .10 * sstep(.6, .2, np.abs((c.x + c.y * .5 - 25) / 4 - .5))
    for x in (3.6, w - 3.6):
        for y in (3.6, h / 2, h - 3.6): q = np.hypot(c.x - x, c.y - y); c.D *= 1 - .45 * np.exp(-((q - 1.45) / .35) ** 2); c.H += .9 * np.clip(1 - (q / 1.35) ** 2, 0, 1) ** .5
    r = np.random.default_rng(3); [ink(c, [(x, y), (x + r.uniform(2, 7), y + r.uniform(-2, 2))], .13, .25) for x, y in zip(r.uniform(6, w - 10, 12), r.uniform(2, h - 2, 12))]; p.done(dirt=.12, wear=.5, pad=14, sun=.12)
    p, c = new('tag', 4616, False, 1.0, '#7d8189', 0); c.M[:] = 1; d = np.minimum(np.minimum(c.x, 20 - c.x), np.minimum(c.y, 40 - c.y)); c.H += .5 * sstep(.2, 1.3, d); ink(c, [(1.7, 1.7), (18.3, 1.7), (18.3, 38.3), (1.7, 38.3), (1.7, 1.7)], .3, .25); p.done(dirt=.10, wear=.5, pad=12)
    p, c = new('can', 4617, False, 1.0, '#7b7f87', 0); c.M[:] = 1; q = np.hypot(c.x - 18, c.y - 18); c.D *= 1 - .32 * np.exp(-((q - 14.6) / .4) ** 2); c.H += .6 * sstep(15, 14, q); c.D *= 1 + .10 * np.exp(-(((c.x - c.y * .6 - 6) / 5) ** 2)); p.done(dirt=.10, wear=.6, pad=12)
def paint_cloth():
    # head cloth: x 128 = middle of the back (knot), 0 / 256 = forehead; y 0 = crown, 64 = lower edge
    p, c = new('cap', 4620, True, 2.2); c.ripple(.35, 7, 7); r = np.random.default_rng(6)
    seamline(c, [(128, 9), (128, 40)], (1.6, -1.6), .5, .7, .4); seamline(c, [(0, 9), (0, 40)], (1.6, -1.6), .5, .7, .4)
    for s in (1, -1):
        for y0, y1, x1, a in ((41, 16, 62, .9), (43, 27, 100, 1.1), (45.5, 35, 118, 1.2), (48, 43.5, 122, 1.2), (51, 50, 112, 1.2), (54, 57, 84, 1.0)): c.fold((128 + 7 * s, y0), (128 + s * x1, y1), bend=.03 * s, w=1.5, amp=a, taper=(.35, .04)); ink(c, [(128 + 8 * s, y0 + 1.3), (128 + s * (x1 * .45), lerp(y0, y1, .42) + 1.5)], .45, .30)
        for x0, y0, x1, y1 in ((56, 33, 92, 41), (64, 57, 104, 59), (84, 27, 116, 35), (30, 52, 60, 49)): crease(c, 128 + s * x0, y0, 128 + s * x1, y1, .8, 1.5, .05 * s)
    e = 39 + 2.0 * np.cos(c.x / 256 * 2 * np.pi); m = sstep(-.3, .3, c.y - e); c.layer(m, CLO, 1.1, keep=.9, shadow=.55, sr=2.0); c.D *= 1 - .30 * np.exp(-((c.y - e) / .5) ** 2)          # the band that is folded up over the brow
    hemline(c, 61, 4); fine(p, 1.02, .96, celshade=.16)
    p, c = new('tail', 4621, False, 1.5); [c.fold((9 + q * .3, 0), (9 + q, 38), w=1.9, amp=1.4, taper=(.4, .1)) for q in (-6, -1, 5)]; stitches(c, [(1.5, 3), (1.5, 38.4), (16.5, 38.4), (16.5, 3)], (0,)); fine(p, .92, 1.04)
    p, c = new('kno', 4622, False, 1.4); c.H += 2.0 * np.sin(np.pi * S01(c.x / 28)) + 1. * np.sin(np.pi * S01(c.y / 28)); [(c.fold((q, 0), (14 + (q - 14) * .5, 28), w=1.3, amp=1., taper=(.2, .2)), ink(c, [(q + 1.6, 2), (15 + (q - 14) * .5, 26)], .45, .3)) for q in (3, 10, 17, 24)]; fine(p, 1.05, .9, celshade=.12)
    p, c = new('bnd', 4623, False, .9, BONE); bandage(c, 2, 11, 1.3); r = np.random.default_rng(2); [ink(c, [(x, y), (x + r.uniform(-.4, .4), y + 1.4)], .2, .16) for x in np.arange(1, 128, 2.1) for y in (0, 7.6)]; clean(p, 1.02, .96, dirt=.14, rough=.9, pad=14)
    p, c = new('rol', 4624, True, 2.2); c.ripple(.4, 9, 7); r = np.random.default_rng(12)
    for yy in (19, 61): [c.fold((x, yy + s * 5.5), (x + r.uniform(-5, 5), yy + s * r.uniform(11, 17)), w=1.2, amp=.7, taper=(.45, .05)) for x in np.arange(3, 128, 8.) for s in (1, -1)]; c.H -= 1.3 * np.exp(-((c.y - yy) / 5) ** 2)
    m = c.rect(58, -3, 140, 90) ; ink(c, [(58, 0), (58, 80)], .6, .6); c.D *= 1 - .35 * np.exp(-((c.x - 56) / 1.8) ** 2) * (c.x < 58); stitches(c, [(58, 0), (58, 80)], (-2.2,)); [stitches(c, [(-2, y), (130, y)], (0,)) for y in (2.6, 77.4)]; fine(p, 1.02, .94, celshade=.12)
    p, c = new('spr', 4625, False, .9); q = np.hypot(c.x - 17, c.y - 17); a = np.arctan2(c.y - 17, c.x - 17); u = (q / 2.7 - a / 2 / np.pi) % 1; g = np.exp(-(np.minimum(u, 1 - u) / .13) ** 2); c.H += .9 * np.sin(np.pi * u) ** .6; c.D *= 1 - .62 * g; c.D *= lerp(.75, 1, sstep(1, 9, q)); fine(p, 1., 1., twill=.02)
    p, c = new('knt', 4626, True, 2.4); c.ripple(.4, 5, 9)          # ribbed knit with hanging folds
    for x, y, x1, y1, a in ((4, 13, 56, 18, 1.9), (48, 21, 104, 17, 1.9), (92, 12, 130, 15, 1.6), (8, 29, 68, 33, 1.9), (60, 35, 120, 29, 1.9), (30, 24, 62, 26, 1.1), (100, 24, 138, 27, 1.5)): c.fold((x, y), (x1, y1), bend=.10, w=2.2, amp=a, taper=(.05, .05)); ink(c, [(x + 6, y + 2.8 + (y1 - y) * .12), ((x + x1) / 2, (y + y1) / 2 + 3.6), (x1 - 6, y1 + 2.8)], 1.1, .22)
    q = (c.x / 2) % 1; v = (c.y / 1.5 + np.abs(q - .5) * 1.1) % 1; c.H += .34 * np.sin(np.pi * q) ** .7 + .10 * np.sin(np.pi * v); c.D *= (1 - .34 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2)) * (1 - .10 * np.exp(-(np.minimum(v, 1 - v) / .2) ** 2))
    for a, b in ((-3, 3.2), (42.8, 50)): m = c.rect(-9, a, 140, b); c.layer(m, '#a8803a', 1.2, tint=0, shadow=.6); c.hem(m, 1., .6); z = (c.x / 2.0) % 1; c.H += .35 * m * np.sin(np.pi * z); c.D *= 1 - .3 * m * np.exp(-(np.minimum(z, 1 - z) / .14) ** 2)
    fine(p, 1.03, .92, twill=0, rough=.94, celshade=0)
def paint_bag():
    p, c = new('bag', 4630, False, 2.0); c.ripple(.35, 8, 7); w, h = c.w, c.h; stitches(c, [(2, 0), (2, h - 2), (w - 2, h - 2), (w - 2, 0)], (0,)); ink(c, [(.8, 0), (.8, h - .8), (w - .8, h - .8), (w - .8, 0)], .4, .3); [crease(c, *q) for q in ((4, 38, 16, 31, 1.2, 2.2), (50, 38, 39, 31, 1.2, 2.2), (24, 40, 31, 35, .9, 2.))]; c.D *= 1 - .32 * sstep(26, 19, c.y); fine(p, 1.02, .9, celshade=.16)
    p, c = new('bgf', 4631, False, 1.7); c.ripple(.35, 7, 7); w, h = c.w, c.h; stitches(c, [(2, 0), (2, h - 2.4), (w - 2, h - 2.4), (w - 2, 0)], (0,)); ink(c, [(.7, 0), (.7, h - .8), (w - .7, h - .8), (w - .7, 0)], .45, .45); [crease(c, *q) for q in ((6, 22, 15, 15, .9, 2.), (49, 6, 40, 12, .9, 2.))]
    [c.shade(c.rect(x - 4, 9, x + 5, h + 3), .82) for x in (14, 42)]; fine(p, 1.06, .98, celshade=.16)
    p, c = new('web', 4632, False, .9); c.H += .5 * np.sin(np.pi * S01(c.y / 9)) ** .5; q = (c.y / 1.1) % 1; c.H += .12 * np.sin(np.pi * q); c.D *= 1 - .10 * np.exp(-(np.minimum(q, 1 - q) / .15) ** 2); [stitches(c, [(-2, y), (152, y)], (0,)) for y in (1.3, 7.7)]; fine(p, 1.02, .94, twill=.05)
def paint_rest():
    p, c = new('rop', 4640, True, 1.2, '#94805a', 0); q = (c.x / 6.4 + c.y / 12) % 1; c.H += 2.2 * np.sin(np.pi * q) ** .6 + .4 * np.sin(q * 2 * np.pi * 4 + c.y); c.D *= 1 - .42 * np.exp(-(np.minimum(q, 1 - q) / .09) ** 2); c.H += .3 * c.noise(.4, .8); p.done(weave=.08, dirt=.25, wear=1., pad=14)
    p, c = new('crd', 4641, True, .8, '#4a332a', 0); c.H += 1.2 * np.sin(np.pi * S01(c.y / 6)); hide(c, .4); fine(p, 1.02, .9, **GO)
    p, c = new('ppr', 4642, True, 1.0, '#d9ceb2', 0); c.H += .06 * c.noise(6, .5); [ink(c, [(x, -2), (x, 36)], .25, .22) for x in (11, 27, 44, 58, 75, 88)]; c.C = np.clip(c.C * (1 + (.04 * c.noise(9, 12))[..., None]), 0, 1); ink(c, [(64, -2), (64, 36)], .7, .55); c.D *= 1 - .3 * np.exp(-((c.x - 62) / 1.6) ** 2) * (c.x < 64); [c.shade(sstep(3.4, 1.0, d), .72) for d in (c.y, 34 - c.y)]; clean(p, 1.02, .95, dirt=.16, rough=.85, pad=14)
    p, c = new('lac', 4643, True, .8, '#4b2d24', 0); c.H += .10 * c.noise(5, .5); c.D *= 1 + .10 * c.noise(.6, 7); [ink(c, [(-2, y), (66, y)], .4, .45) for y in (3, 9)]; clean(p, 1.05, .95, dirt=.1, rough=.42, pad=14)
    p, c = new('bea', 4644, True, .8); c.H += .12 * c.noise(.6, 5); g = c.noise(.5, 6); c.C = np.clip(c.C * (1 + (.12 * g)[..., None]), 0, 1); [ink(c, [(-2, y), (34, y + 1.)], .25, .28) for y in (4, 7.4, 10.8)]; c.D *= 1 - .5 * sstep(2.6, .4, np.minimum(c.y, 16 - c.y)); clean(p, 1.05, .95, dirt=.05, rough=.42, pad=14)
    p, c = new('lns', 4645, False, .8, '#2e3038'); q = c.x * .8 + c.y; c.C = np.clip(c.C + (.16 * sstep(1.4, .6, np.abs(q - 17)) + .10 * sstep(.8, .3, np.abs(q - 21)))[..., None], 0, 1); c.D *= 1 - .45 * sstep(9.5, 12, np.hypot(c.x - 12, c.y - 12)); clean(p, 1., 1., dirt=0, rough=.16, pad=12, weave=0)
    # woven hat: plaited strips, every strip over and under; y 0 = top, 60 = rim
    p, c = new('wov', 4646, True, 1.0, '#b8985a', 0); n = 25; v = (c.y + .5 * c.noise(5, 14)) / 6.0; iv = np.floor(v).clip(0, 11); u = c.x / 200 * n + .5 * (iv % 2) + .06 * c.noise(4, 8); iu = np.floor(u); fu, fv = u % 1, v % 1; r = np.random.default_rng(9); t = r.uniform(-1, 1, (13, n + 2))[iv.astype(int), iu.astype(int) % n]; over = r.uniform(0, 1, (13, n + 2))[iv.astype(int), iu.astype(int) % n] < .72
    c.H += np.where(over, .8 * np.sin(np.pi * fv) ** .5 + .35 * np.sin(np.pi * fu), .8 * np.sin(np.pi * fu) ** .5 + .35 * np.sin(np.pi * fv)) + .05 * np.where(over, c.noise(.4, 4), c.noise(4, .4)); edge = np.minimum(np.minimum(fu, 1 - fu) * 8, np.minimum(fv, 1 - fv) * 6); c.D *= (1 - .42 * np.exp(-(edge / .36) ** 2)) * (1 + .10 * t); fib = np.where(over, (c.y / 1.15) % 1, (c.x / 1.15) % 1); c.D *= 1 - .13 * np.exp(-(np.minimum(fib, 1 - fib) / .14) ** 2); c.D *= np.where(over, 1.04, .93); m = c.rect(-9, 56.4, 210, 63); c.layer(m, '#8f7340', 1.2, tint=0, shadow=.6); z = (c.x / 5) % 1; c.D *= 1 - .4 * m * np.exp(-(np.minimum(z, 1 - z) / .1) ** 2); c.H += .5 * m * np.sin(np.pi * z)
    clean(p, 1.02, .97, dirt=.2, rough=.85, pad=14, wear=.7)

# ---------------------------------------------------------------- mesh tools
def st(M, pc, pts, nr, wd, th=.04, ends=True, rep=None): return strip3(M, pc, pts, nr, wd, th, sub=0, rep=rep or SPEC[pc][0] - 4, ends=ends)
def buckle(M, c, w=.20, h=.27, rot=E3, d=.05, t=.042, pc='iron'):
    """frame with its tongue; the strap runs along the local x, the front looks along the local -z"""
    c = A3(*c); r = np.asarray(rot); frame(M, P[pc], c, w, h, t, d, r); hose(M, pc, [c + r @ A3(-w * .46, 0, -d * .9), c + r @ A3(w * .40, 0, -d * 1.05)], .013, 4, sub=0)
def rivet(M, c, n, r=.034, h=.022, pc='iron'): dome(M, P[pc], A3(*c), r, h, n)
def disc(M, pc, c, n, r, h=.0, seg=14, f=(.96, .55, .02), q=.47):
    """round end, painted flat"""
    p = P[pc]; n = vg.un(n); a = vg.un(np.cross(n, (0, 1, 0) if abs(n[1]) < .9 else (1, 0, 0))); b = np.cross(a, n); t = np.linspace(0, 2 * np.pi, seg + 1); f = np.r_[1., f]; G = [A3(*c) + r * k * (np.cos(t)[:, None] * a + np.sin(t)[:, None] * b) + n * h * (1 - k * k) for k in f]
    X, Y = p.uv(p.w * (.5 - q * f[:, None] * np.cos(t)), p.h * (.5 - q * f[:, None] * np.sin(t))); face(M, G, X, Y, n)
def shell(M, pc, G, X, Y, n, th=.035):
    """stiff plate with a rim that shows its thickness. n = outward direction per point"""
    p = P[pc]; G = np.asarray(G, float); I = G - th * n; x, y = p.uv(X, Y); face(M, G, x, y, n.mean((0, 1)))
    for a, b, o in ((G[0], I[0], G[0] - G[1]), (G[-1], I[-1], G[-1] - G[-2]), (G[:, 0], I[:, 0], G[:, 0] - G[:, 1]), (G[:, -1], I[:, -1], G[:, -1] - G[:, -2])): m = len(a); u, v = p.uv(np.linspace(4, p.w - 4, m), 0)[0], p.uv(0, np.array([1.3, .4]))[1]; face(M, [a, b], u, v, o.mean(0))
def ringband(M, pc, y, h, off, T=W12, inner=.6, gain=.4, bulge=.0):
    """closed band round a limb; off = [(y, distance)]"""
    q = Half(P[pc]); f = limb_off(off, inner); ys = [y, y - h * .5, y - h] if h < .16 else [y, y - h * .1, y - h * .9, y - h]
    sheet(M, q, .5, .5, T, ys, lambda t, yy: f(t, yy) + bulge * (y - h < np.mean(yy) < y), y, gain=gain, tuck=(1, 1), kv=SPEC[pc][1] / (h * 64))

# ---------------------------------------------------------------- Leaf 5
def sling(s=1, up=0., low=-.42, x1=.80, xs=.60):
    """points of a strap from the shoulder (s = 1: the wearer's left) across the front, round the hip and up the back"""
    f, b, x0 = -(FZ + up), BZ + up, -.50; k = lambda u: (lerp(x0, x1, u), lerp(.80, low, u)); F = [(*k(u), f) for u in (0, .2, .4, .6, .8, 1)]; B = [(*k(u), b) for u in (1, .8, .6, .4, .2, 0)]; e = low - .13
    pts = [(-xs - .02, TY + up, .05), (-xs, TY - .008 + up, -.38), (-xs + .015, TY - .06 + up, -.60), (-xs + .05, .93, f + .03)] + F + [(x1 + .18, e, f + .05), (SX - .02 + up, e - .07, -.50), (SX + up, e - .10, 0), (SX - .02 + up, e - .07, .46), (x1 + .18, e, b - .04)] + B + [(-xs + .05, .93, b - .02), (-xs + .015, TY - .06 + up, .56), (-xs, TY - .008 + up, .36), (-xs - .02, TY + .002 + up, .0)]
    nr = [(0, 1, 0), (0, 1, -.15), (0, .75, -.65), (0, .2, -1)] + [(0, 0, -1)] * 6 + [(.35, 0, -.9), (.9, 0, -.4), (1, 0, 0), (.9, 0, .4), (.35, 0, .9)] + [(0, 0, 1)] * 6 + [(0, .2, 1), (0, .75, .65), (0, 1, .15), (0, 1, 0)]
    m = np.array([s, 1, 1.]); return np.array(pts) * m, np.array(nr) * m, k, m
def bucklestrap():
    M = Mesh('BuckleStrap', 'Torso'); pts, nr, k, _ = sling(); st(M, 'strp', pts, nr, .215, .045, ends=False); a = np.degrees(np.arctan2(-1.22, 1.30)); R = rot_z(a); Rb = rot_y(180) @ rot_z(-a); z = -(FZ + .045)
    ov = lambda us, zz, n: st(M, 'strp', [(*k(u), zz) for u in us], [n] * len(us), [.205] * (len(us) - 1) + [.05], .034)
    ov((-.02, .15, .30, .44, .50), z, (0, 0, -1)); ov((.84, .70, .60, .55), BZ + .045, (0, 0, 1))          # the end that has been pulled through
    [buckle(M, (*k(u), z - .030), rot=R) for u in (.14, .37)]; buckle(M, (*k(.93), z + .006), rot=R); buckle(M, (*k(.80), BZ + .075), rot=Rb); buckle(M, (*k(.16), BZ + .05), rot=Rb)
    q = A3(*k(.455), z - .036); st(M, 'strp', [q + R @ A3(0, y, dz) for y, dz in ((.128, .06), (.112, 0), (-.112, 0), (-.128, .06))], [R @ A3(0, .8, -.5), (0, 0, -1), (0, 0, -1), R @ A3(0, -.8, -.5)], .055, .018, ends=False)          # loop that holds the end
    rivet(M, (*k(.03), z - .03), (0, 0, -1)); return M.finish(50)
CAPR = [(0, .722, .02), (7, .715, .22), (15, .695, .40), (23, .650, .535), (31, .565, .620), (38.4, .470, .652), (40.5, .455, .672), (50, .335, .676), (59, .205, .668), (63.6, .165, .656)]
def headcloth():
    M = Mesh('HeadCloth', 'Head'); p = P['cap']; a = np.r_[np.linspace(-np.pi, -.5, 9), -.28, 0, .28, np.linspace(.5, np.pi, 9)]; X = (a / 2 / np.pi + .5) * 256; G = []
    fr = (1 - np.cos(a)) / 2          # 1 = forehead, 0 = neck
    low = lambda v: S01((v - 24) / 40) ** 1.2 * (.13 * fr - .15 * (1 - fr) ** 1.5)
    for v, y, r in CAPR: e = (p.rel(X, np.full(len(a), v)) - MED(p)) * min(1, v / 24) * (v < 63) * .62; sq = 1 - .10 * np.exp(-((v - 45) / 12) ** 2) * np.exp(-(a / .30) ** 2); G.append(np.stack([np.sin(a) * (r * sq + e), y + low(v), np.cos(a) * (r * sq + e) + .01], 1))
    G.append(G[-1] * [.93, 1, .93] + [0, .015, 0]); G = np.array(G); Y = np.array([q[0] for q in CAPR] + [60]); m = G.copy(); m[..., 1] -= .10; vg.flat(M, G, p.uv(X, 0)[0], p.uv(0, np.clip(Y, .3, 63.7))[1], (0, 0, 1))
    pillow(M, P['plt'], A3(0, .41, -.655), (.62, .25, .042), E3, (6, 2), 0., edge=.8, bend=.074)
    pillow(M, P['kno'], A3(0, .10, .60), (.20, .21, .17), rot_y(180), (4, 4), .8)
    for s, L in ((1, .50), (-1, .44)): q = [(s * .03, .09, .70), (s * .10, -.05, .73), (s * .17, -.05 - L * .45, .76), (s * .21, -.05 - L, .77)]; st(M, 'tail', q, [(s * .1, .2, 1), (s * .15, 0, 1), (s * .15, 0, 1), (s * .15, 0, 1)], [.09, .17, .20, .22], .022)
    return M.finish(58)
def holster():
    M = Mesh('ThighKit', 'Right Leg'); o = [(1.0, .075), (.80, .092), (.55, .122), (.30, .152), (.10, .184)]
    for y in (.61, .37): ringband(M, 'bnd', y, .135, o, gain=.5)
    ringband(M, 'blk', .435, .050, [(a, b - .006) for a, b in o]); R = rot_z(-7) @ rot_y(-90); c = A3(.640, .385, -.02)
    pillow(M, P['pch'], c, (.31, .50, .16), R, (4, 4), .5, edge=.86); f = c + R @ A3(0, .150, -.118); pillow(M, P['pcf'], f, (.335, .215, .062), R @ rot_x(-3), (5, 3), .5, edge=.75); rivet(M, f + R @ A3(0, -.055, -.062), R @ A3(0, 0, -1), .030, .02)
    [st(M, 'blk', [c + R @ A3(x, y, z) for y, z in ((.30, .02), (.29, -.05), (.12, -.175))], [R @ A3(0, .3, -.9), R @ A3(0, .7, -.7), R @ A3(0, .1, -1)], .045, .012, ends=False) for x in ()]
    return M.finish(54)
B5 = dict(BuckleStrap=(bucklestrap, Q), HeadCloth=(headcloth, Q), ThighKit=(holster, Q))

def layershoulder():
    """two hard leather plates over the right shoulder, the upper one over the lower one, held by a strap round the arm"""
    M = Mesh('LayerShoulder', 'Right Arm'); C = [(-.44, 1.10), (-.10, 1.165), (.28, 1.15), (.56, 1.05), (.69, .86), (.735, .62), (.75, .30)]; L = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(C), axis=0).T))]; at = lambda q: np.array([np.interp(q * L[-1], L, [c[i] for c in C]) for i in (0, 1)])
    def plate_(a, b, up, w, dip):
        v = np.linspace(-1, 1, 8); G, N = [], []
        for i, q in enumerate(np.linspace(a, b, 6)):
            p, d = at(q), at(q + .02) - at(q - .02); n = np.array([-d[1], d[0]]) / np.hypot(*d); n = -n if n[1] + n[0] < 0 else n; e = dip * (1 - v * v) * (i == 5) + dip * .5 * (1 - v * v) * (i == 4); t = np.array([d[0], d[1]]) / np.hypot(*d); hang = np.abs(v) ** 5 * .17; g = np.stack([p[0] + n[0] * (up - hang) + t[0] * e, p[1] + n[1] * (up - hang) + t[1] * e, v * w * (1 - .03 * (i == 0))], 1); G.append(g); N.append(np.stack([np.full(8, n[0]), np.full(8, n[1]), np.sign(v) * np.abs(v) ** 5 * 1.2], 1))
        N = np.array(N); N /= np.linalg.norm(N, axis=-1, keepdims=True); shell(M, 'pad', G, np.repeat(np.linspace(1, 63, 8)[None], 6, 0), np.repeat(np.linspace(1, 43, 6)[:, None], 8, 1), N, .045)
        for s in (1, -1): p, d = at(b - .06), at(b) - at(b - .05); n = np.array([-d[1], d[0]]); n = n / np.hypot(*n); n = -n if n[0] < 0 else n; rivet(M, (p[0] + n[0] * (up - .044), p[1] + n[1] * (up - .044), s * w * .72), (n[0], n[1], 0), .036, .024)
    plate_(.40, .90, .0, .66, .05); plate_(.02, .66, .065, .685, .06)
    ringband(M, 'strp', .50, .125, [(1., .128), (-1., .128)], inner=.6, gain=.2); buckle(M, (.05, .4375, -.636), .15, .18, d=.04, t=.034); return M.finish(48)
def ring3(M, pc, c, a, b, ra, rb, r, n=12, m=5, **k): t = np.linspace(0, 2 * np.pi, n + 1); hose(M, pc, [A3(*c) + A3(*a) * ra * np.cos(q) + A3(*b) * rb * np.sin(q) for q in t], r, m, closed=True, sub=0, **k)
def bedroll():
    M = Mesh('Bedroll', 'Torso'); c = A3(0, -.30, BZ + .27); r = .245; lathe(M, 'rol', c, [(.72, r * .93), (.70, r), (.42, r), (.33, r * .93), (.24, r), (-.24, r), (-.33, r * .93), (-.42, r), (-.70, r), (-.72, r * .93)], axis=(1, 0, 0), n=16)
    for s in (1, -1): disc(M, 'spr', c + A3(s * .72, 0, 0), (s, 0, 0), r * .93, .012, 16, (.5, .02), .49)
    for s in (1, -1):
        t = np.linspace(0, 2 * np.pi, 14) + 2.2; st(M, 'brn', [c + A3(s * .33, np.sin(q) * (r - .008), np.cos(q) * (r - .008)) for q in t], [(0, np.sin(q), np.cos(q)) for q in t], .125, .026, ends=False); q = .35; n = A3(0, np.sin(q), np.cos(q)); R = np.stack([np.cross(n, (1, 0, 0)), A3(1, 0, 0), -n], 1); buckle(M, c + A3(s * .33, 0, 0) + n * (r + .022), .13, .165, R, .035, .03)
        t2 = np.linspace(-.02, -1.1, 4); st(M, 'brn', [c + A3(s * .33, np.sin(q) * (r + .02), np.cos(q) * (r + .02)) for q in t2], [(0, np.sin(q), np.cos(q)) for q in t2], [.115, .115, .11, .03], .02, ends=False)
    return M.finish(50)
def packstraps():
    """two leather straps over the shoulders with a buckle on the chest: under the bedroll and the scroll"""
    M = Mesh('PackStraps', 'Torso')
    for s in (1, -1):
        pt = [(.42, -.30, BZ), (.45, .30, BZ), (.49, .90, BZ - .02), (.52, 1.10, .55), (.53, TY + .002, .28), (.53, TY + .002, -.30), (.52, 1.10, -.60), (.50, .90, -FZ + .02), (.52, .50, -FZ), (.64, .14, -FZ), (.92, -.10, -FZ + .04), (SX - .01, -.19, -.48), (SX, -.22, 0), (SX - .01, -.21, .44), (.92, -.20, BZ - .04), (.42, -.18, BZ + .01)]
        nr = [(0, 0, 1), (0, 0, 1), (0, .2, 1), (0, .75, .65), (0, 1, .1), (0, 1, -.1), (0, .75, -.65), (0, .2, -1), (0, 0, -1), (0, 0, -1), (.35, 0, -.9), (.9, 0, -.4), (1, 0, 0), (.9, 0, .4), (.35, 0, .9), (0, 0, 1)]; m = A3(s, 1, 1); st(M, 'strp', np.array(pt) * m, np.array(nr) * m, .17, .04, ends=False); buckle(M, (s * .51, .62, -FZ - .045), .22, .20, rot_z(90 - 3 * s), .045, .036)
    return M.finish(50)
def ropehank():
    """coil of rope in a leather loop, at the back of the left hip (in front the leg swings through it)"""
    M = Mesh('RopeHank', 'Torso'); c = A3(-.58, -1.02, .835); R = rot_y(192)
    for k, (dx, dz, ra, rb) in enumerate(((0, .0, .165, .27), (.012, -.062, .185, .295), (-.012, .058, .180, .285), (.0, -.03, .235, .345))): t = np.linspace(0, 2 * np.pi, 12); hose(M, 'rop', [c + R @ A3(dx + np.cos(q) * ra * (1 + .03 * np.sin(3 * q + k)), np.sin(q) * rb - .03 * k, dz + .012 * np.sin(2 * q + k)) for q in t], .040, 5, closed=True, sub=0)
    st(M, 'brn', [c + R @ A3(0, y, z) for y, z in ((.22, .085), (.30, .115), (.44, .09), (.46, .03), (.42, -.035), (.33, -.125), (.21, -.12), (.17, -.04), (.20, .06))], [R @ A3(0, a, b) for a, b in ((-.3, 1), (0, 1), (.5, .8), (1, 0), (.6, -.8), (.1, -1), (-.3, -1), (-1, 0), (-.8, .6))], .135, .024, ends=False); rivet(M, c + R @ A3(0, .30, -.150), R @ A3(0, .1, -1), .034, .022); return M.finish(50)
# ---------------------------------------------------------------- Leaf 6
def scrollcase():
    M = Mesh('ScrollCase', 'Torso'); c = A3(0, .16, BZ + .30); r = .185; pillow(M, P['pad'], A3(0, .13, BZ - .01), (.86, .94, .085), rot_y(180), (4, 4), .3, edge=.8)
    lathe(M, 'ppr', c, [(.70, r * .9), (.69, r), (-.69, r), (-.70, r * .9)], axis=(1, 0, 0), n=14)
    for s in (1, -1): lathe(M, 'lac', c + A3(s * .70, 0, 0), [(.155, .005), (.15, .10), (.12, .118), (.085, .105), (.075, .19), (.06, .205), (.01, .205), (-.005, .18)] if s > 0 else [(.005, .18), (-.01, .205), (-.06, .205), (-.075, .19), (-.085, .105), (-.12, .118), (-.15, .10), (-.155, .005)], axis=(1, 0, 0), n=12)
    for s in (1, -1):
        t = np.linspace(2.55, -2.05, 10); pt = [A3(s * .29, .54, BZ + .08)] + [c + A3(s * .29, np.sin(q) * (r + .002), np.cos(q) * (r + .002)) for q in t] + [A3(s * .29, -.27, BZ + .08)]; st(M, 'strp', pt, [(0, .3, 1)] + [(0, np.sin(q), np.cos(q)) for q in t] + [(0, -.3, 1)], .155, .03, ends=False)
        for q in (.55, -.45): n = A3(0, np.sin(q), np.cos(q)); rivet(M, c + A3(s * .29, 0, 0) + n * (r + .032), n, .034, .022)
    return M.finish(50)
def woodbeads():
    """bracelet round the left wrist"""
    M = Mesh('WoodBeadsL', 'Left Arm'); n = 17; f = np.linspace(0, 4, 801); x, z = outline(f, .5, .5, rnd(f, .098, .8)); L = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]; p = P['bea']; a = np.linspace(0, 2 * np.pi, 7)
    for i in range(n):
        q = (i + .5) / n * L[-1]; g = lambda q: A3(np.interp(q % L[-1], L, x), -.775, np.interp(q % L[-1], L, z)); c = g(q); d = vg.un(g(q + .04) - g(q - .04)); u = vg.un(np.cross(d, (0, 1, 0))); w = np.cross(u, d); r = .116 if i else .135; k = i * .6; ph = (-1.35, -.62, .0, .62, 1.35)
        G = [c + d * np.sin(b) * r * .98 + r * max(.12, np.cos(b)) * (np.cos(a + k)[:, None] * u + np.sin(a + k)[:, None] * w) for b in ph]; X, Y = p.uv(np.linspace(1, 31, 7), 0)[0], p.uv(0, np.linspace(1.4, 14.6, 5))[1]; vg.flat(M, G, X, Y, G[2][3] - c)
    return M.finish(75)
def darkglasses():
    M = Mesh('DarkGlasses', 'Head'); y = .055
    for s in (1, -1):
        R = rot_y(-13 * s); c = A3(s * .215, y, -.672); u, w = R @ A3(1, 0, 0), A3(0, 1, 0); n = R @ A3(0, 0, -1); ring3(M, 'dirn', c, u, w, .168, .168, .019, 14, 5); disc(M, 'lns', c, n, .164, .014, 14, (.5, .02))
        e = c + u * s * .165 + A3(0, .035, 0); hose(M, 'dirn', [e, A3(s * .52, y + .05, -.60), A3(s * .655, y + .05, -.42), A3(s * .665, y + .045, .02), A3(s * .655, y - .06, .16)], .021, 4, sub=0)
        hose(M, 'dirn', [c - u * s * .150 + A3(0, -.05, .0), c - u * s * .135 + A3(0, -.10, .035)], .014, 4, sub=0)
    hose(M, 'dirn', [A3(.055, y + .03, -.700), A3(.02, y + .065, -.712), A3(-.02, y + .065, -.712), A3(-.055, y + .03, -.700)], .018, 5, sub=0); return M.finish(56)
def wovenhat():
    M = Mesh('WovenHat', 'Head'); p = P['wov']; n = 22; a = np.linspace(0, 2 * np.pi, n + 1); X = p.uv(np.linspace(.2, 199.8, n + 1), 0)[0]; PR = [(1., .97, .10), (8, .90, .24), (22, .74, .56), (38, .52, .88), (52, .32, 1.10), (57, .245, 1.165), (59.5, .215, 1.165)]
    ln = lambda r, y: np.stack([np.sin(a) * r, 0 * a + y, np.cos(a) * r], 1); face(M, [ln(r, y) for _, y, r in PR], X, p.uv(0, np.array([q[0] for q in PR]))[1], 'c'); I = [ln(1.165, .215), ln(1.11, .235), ln(.70, .56), ln(.20, .86)]; vg.flat(M, I, X, p.uv(0, np.array([59, 55, 26, 4]))[1], -I[1][n // 2] * [1, 0, 1] - [0, 1, 0])
    lathe(M, 'wov', A3(0, .955, 0), [(.075, .005), (.068, .075), (.035, .115), (-.02, .125)], n=10, v0=50, v1=58)
    for s in (1, -1): st(M, 'web', [(s * .66, .42, -.02), (s * .665, .05, -.10), (s * .64, -.30, -.18), (s * .50, -.56, -.38), (s * .26, -.655, -.60), (0, -.675, -.68)], [(s, 0, 0), (s, 0, 0), (s, -.1, -.2), (s * .7, -.5, -.6), (s * .3, -.5, -.8), (0, -.4, -1)], .115, .016, ends=False)
    pillow(M, P['kno'], A3(0, -.67, -.70), (.12, .12, .07), E3, (3, 3), .4); [st(M, 'tail', [(s * .02, -.70, -.74), (s * .06, -.80, -.765), (s * .10, -.95, -.775)], [(0, .1, -1), (0, 0, -1), (0, 0, -1)], [.07, .10, .12], .014) for s in (1, -1)]; return M.finish(44)
def earhoops():
    M = Mesh('EarHoops', 'Head')
    for s in (1, -1): ring3(M, 'hoop', (s * .650, -.20, -.10), (.35 * s, 0, -.937), (0, 1, 0), .100, .115, .021, 14, 6)
    return M.finish(75)
# ---------------------------------------------------------------- Leaf 4
def satchel():
    """canvas bag on the back of the left hip; its strap is a part of its own because it follows the chest"""
    M = Mesh('Satchel', 'Torso'); R = rot_y(180) @ rot_z(3); c = A3(-.36, -.62, BZ + .02); W, H, D = .92, .70, .24; pillow(M, P['bag'], c, (W, H, D), R, (6, 5), .8, edge=.84); f = c + R @ A3(0, .115, -D - .006); pillow(M, P['bgf'], f, (W + .035, .47, .055), R, (6, 4), .7, edge=.8)
    top = [c + R @ A3(0, y, z) for y, z in ((.352, .0), (.362, -.09), (.352, -.20), (.30, -D - .035))]; st(M, 'bgf', top, [R @ A3(0, a, b) for a, b in ((.9, .3), (1, 0), (.9, -.5), (.3, -1))], W + .02, .02, ends=False, rep=50)
    for x in (.24, -.24):
        z = -D - .058; st(M, 'brn', [f + R @ A3(x, y, q) for y, q in ((.13, -.045), (-.05, -.055), (-.20, -.055), (-.31, -.022), (-.38, -.020))], [R @ A3(0, 0, -1)] * 5, [.10, .10, .10, .10, .06], .02, ends=False); buckle(M, f + R @ A3(x, -.19, -.076), .115, .135, R @ rot_z(90), .03, .028); rivet(M, f + R @ A3(x, .075, -.072), R @ A3(0, 0, -1), .024, .016)
    for s in (1, -1): st(M, 'brn', [c + R @ A3(s * (W / 2 + .010), y, -.12) for y in (.38, .16)], [R @ A3(s, 0, 0)] * 2, .09, .022, ends=False)
    return M.finish(50)
def satchelstrap():
    M = Mesh('SatchelStrap', 'Torso'); up = .055; pts, nr, k, m = sling(-1, up, -.40, .78, .60); st(M, 'web', pts, nr, .165, .028, ends=False); a = np.degrees(np.arctan2(-1.2, 1.28)); q = A3(*k(.18), -(FZ + up + .028)) * m; buckle(M, q, .17, .23, rot_z(-a), .035, .034); return M.finish(50)
def neckwarmer():
    M = Mesh('NeckWarmer', 'Torso'); p = P['knt']; n = 25; a = np.linspace(-np.pi, np.pi, n); X = np.abs(((a / np.pi + 1) * 128) % 256 - 128).clip(.5, 127.5); fr = (1 - np.cos(a)) / 2; G = []
    for v, y, rx, rz in ((.4, 1.335, .660, .655), (1.6, 1.355, .700, .695), (3.2, 1.335, .725, .715), (8, 1.28, .720, .705), (14, 1.235, .775, .755), (21, 1.17, .755, .735), (27, 1.12, .805, .775), (34, 1.06, .790, .755), (42.8, .985, .815, .765), (44.6, .965, .825, .770), (45.6, .955, .790, .735)): e = (p.rel(X, np.full(n, v)) - MED(p)) * .8 * (3 < v < 43); G.append(np.stack([np.sin(a) * (rx + e), y - .10 * fr * S01((v - 3) / 40) - .04 * fr + (.17 * np.sin(a) ** 2 + .05 * (1 - fr)) * S01((v - 6) / 38), np.cos(a) * (rz + e)], 1))
    I = G[0] * [.985, 1, .985] - [0, .16, 0]; vg.flat(M, G, p.uv(X, 0)[0], p.uv(0, np.array([.4, 1.6, 3.2, 8, 14, 21, 27, 34, 42.8, 44.6, 45.6]))[1], (0, 0, 1)); vg.flat(M, [G[0], I], p.uv(X, 0)[0], p.uv(0, np.array([8., 16.]))[1], (0, 0, -1)); return M.finish(62)
def canteen():
    """flat round flask in a leather ring, at the back of the right hip"""
    M = Mesh('Canteen', 'Torso'); c = A3(.56, -1.08, .87); r = .255; lathe(M, 'brn', c, [(-.085, r * .90), (-.080, r * 1.0), (-.045, r * 1.07), (.045, r * 1.07), (.080, r * 1.0), (.085, r * .90)], axis=(0, 0, 1), n=18, v0=.6, v1=8.4)
    for s in (1, -1): disc(M, 'can', c + A3(0, 0, s * .083), (0, 0, s), r * .92, .035, 18, (.7, .35, .02), .46)
    lathe(M, 'iron', c + A3(0, r * 1.05, 0), [(.135, .005), (.132, .062), (.075, .066), (.07, .05), (-.02, .055)], n=10); st(M, 'brn', [c + A3(0, y, z) for y, z in ((.12, .125), (.22, .105), (.30, .075), (.36, .0), (.46, -.075), (.58, -.095), (.58, -.135), (.40, -.125), (.20, -.105))], [(0, .2, 1), (0, .3, 1), (0, .6, .8), (0, .8, .6), (.0, .5, .9), (0, 1, 0), (0, 0, -1), (0, 0, -1), (0, 0, -1)], [.11, .10, .10, .10, .12, .12, .12, .12, .12], .022, ends=False); rivet(M, c + A3(0, .165, .137), (0, .2, 1), .032, .02)
    for q in (0, 180, 270): d = A3(np.cos(np.radians(q)), np.sin(np.radians(q)), 0); rivet(M, c + d * r * 1.07, d, .034, .022)
    return M.finish(50)
def platecuff(M):
    ringband(M, 'cuf', -.60, .25, [(1, .114), (-1, .114)], inner=.75, gain=.35, bulge=.008); pillow(M, P['plt'], A3(0, -.725, -.630), (.60, .185, .035), E3, (4, 2), 0., edge=.85)
def tagnecklace():
    M = Mesh('TagNecklace', 'Torso'); h = [(.28, 1.14, .62), (.46, 1.19, .36), (.52, 1.20, 0), (.50, 1.18, -.36), (.45, 1.06, -.64), (.36, .88, -.755), (.20, .66, -.768), (.05, .525, -.775)]; pt = np.array([(0, 1.12, .66)] + h + [(-x, y, z) for x, y, z in h[::-1]] + [(0, 1.12, .66)]); hose(M, 'crd', pt, .023, 5, closed=True, sub=0)
    e = A3(0, .50, -FZ - .03); [lathe(M, 'crd', e + A3(s * .055, .022, -.0), [(.035, .022), (.030, .038), (-.030, .038), (-.035, .022)], axis=(1, .35 * s, 0), n=7) for s in (1, -1)]; ring3(M, 'iron', e + A3(0, -.045, 0), (0, 0, 1), (0, 1, 0), .036, .045, .011, 8, 4)
    [pillow(M, P['tag'], e + A3(0, -.27, .0), (.19, .38, .020), R, (3, 3), 0., edge=.7) for R in (E3, rot_y(180))]; return M.finish(56)
B5 |= dict(LayerShoulder=(layershoulder, Q), Bedroll=(bedroll, Q), PackStraps=(packstraps, Q), RopeHank=(ropehank, Q))
B6 = dict(ScrollCase=(scrollcase, Q), WoodBeadsL=(woodbeads, Q), DarkGlasses=(darkglasses, Q), WovenHat=(wovenhat, Q), EarHoops=(earhoops, Q))
B4 = dict(Satchel=(satchel, Q), SatchelStrap=(satchelstrap, Q), NeckWarmer=(neckwarmer, Q), Canteen=(canteen, Q), **two(Q, 'PlateCuff', 'Arm', platecuff), TagNecklace=(tagnecklace, Q))
ALLB = {**B5, **B6, **B4}
if __name__ == '__main__': run('acc46', {Q: (2048, 2048)}, [paint_leather, paint_metal, paint_cloth, paint_bag, paint_rest], ALLB, [])
