"""acc4446 2026-12-25: the separate accessories of Leaf 44 and 46 (44/46-hd-accessories.png). One sheet of their own, a44: painted at 2048, 1024 in the game.
hd.ps1 acc_4446.py -A "paint" -Small a44      tools: acc_46.py, acc_42.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ.
Torso pieces are modelled over a vest (front .745, back .69, shoulder 1.15, side 1.115); ThinScale / ThinShift bring them in to a bare chest."""
import acc_42 as B
from acc_42 import *
A = B.A; Q = A.Q = 'a44'; SETS.clear()
# name: width, height (1/64 stud), pixels per unit at 2048
A.SPEC = SPEC = dict(pkb=(64, 64, 6.6), pkf=(66, 38, 6.6), bar=(90, 9, 7), lsh=(96, 8, 6.6), pst=(150, 12.5, 6.4), lea=(60, 13, 7), scf=(128, 76, 6), sct=(22, 40, 7), knt=(24, 24, 6), fan=(36, 60, 9),
                     pou=(128, 44, 6), bed=(32, 16, 6), ecp=(128, 64, 6), ebr=(84, 20, 6.6), efl=(34, 44, 7), fwr=(128, 40, 6.2), ncr=(128, 8, 6.6))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
FZ, BZ, TY = .70, .67, 1.095          # a little closer than the older packs: the new vests are flatter
WOOD_, CORD, LEA_, NAVY = '#5a4332', '#54453a', '#43362d', '#363e55'
def lea(p, a, b): cel(p.c, .28); p.done(weave=0, dirt=.05, wear=.35, sun=.16, relief=1.5, rough=.58, pad=14, shade=lerp(a, b, p.c.y / p.c.h))
def rope_(n, sd, col, tint=0, pitch=4.6):
    """twisted cord, plain"""
    p, c = new(n, sd, True, 1.0, col, tint); n_ = round(c.w / pitch); q = (c.x * n_ / c.w + c.y / 9) % 1; c.H += 1.5 * np.sin(np.pi * q) ** .6 + 1. * np.sin(np.pi * S01(c.y / c.h)); c.D *= 1 - .42 * np.exp(-(np.minimum(q, 1 - q) / .11) ** 2); p.done(weave=.03, dirt=.08, wear=.5, pad=14)
# ---------------------------------------------------------------- paint
def paint_pack():
    p, c = new('pkb', 4901, False, 2.2); c.ripple(.32, 9, 7); w, h = c.w, c.h; [crease(c, *q) for q in ((6, 54, 19, 45, 1.2, 2.5), (58, 54, 45, 45, 1.2, 2.5), (30, 58, 26, 46, .9, 2.4))]
    stitches(c, [(2.6, 0), (2.6, h - 2.6), (w - 2.6, h - 2.6), (w - 2.6, 0)], (0,)); c.D *= 1 - .20 * np.exp(-((c.y - 37) / 5) ** 2); fine(p, 1.04, .92, celshade=.20)
    p, c = new('pkf', 4902, False, 2.0); c.ripple(.30, 9, 7); w, h = c.w, c.h; crease(c, 8, 8, 20, 15, 1.1, 2.5); crease(c, 58, 8, 46, 15, 1.1, 2.5); e = [(-2, 29), (w / 2, h - 2.6), (w + 2, 29)]; m = c.poly([(-4, 26.6), (w / 2, h - 5), (w + 4, 26.6), (w + 4, h + 4), (-4, h + 4)], .3); c.layer(m, CLO, .8, keep=.7, shadow=.5); c.hem(m, 1., .6)
    stitches(c, e, (0,)); [stitches(c, [(x, 0), (x, 29)], (0,)) for x in (2.6, w - 2.6)]; fine(p, 1.08, 1.0, celshade=.20)
    p, c = new('bar', 4903, False, .9, WOOD_, 0); g = c.noise(.7, 12); c.H += .16 * g; c.C = np.clip(c.C * (1 + (.09 * g + .05 * c.noise(5, 14))[..., None]), 0, 1); [ink(c, [(x, y), (x + 26, y + d)], .22, .35) for x, y, d in ((4, 3, .8), (40, 6, -.7), (62, 2.6, .5))]; clean(p, 1.05, .95, dirt=.08, rough=.72, pad=14, weave=0)
    rope_('lsh', 4904, CORD)
    p, c = new('pst', 4905, False, 1.2); c.ripple(.24, 3, 10); c.H += .8 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (152, y)], (0,)) for y in (1.9, c.h - 1.9)]; fine(p, 1.05, .96, celshade=.16)
    p, c = new('lea', 4906, False, 1.1, LEA_, 0); A.hide(c, .6); c.H += .8 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (62, y)], (0,), 2.6, 1.4, .4, col='#7d6a58') for y in (2., c.h - 2.)]; lea(p, 1.06, .95)
def paint_scarf():
    """x 0 = middle of the back (knot at y 57), 128 = forehead; y 0 = crown, 76 = lower edge. Mirrored"""
    p, c = new('scf', 4910, False, 2.6); c.ripple(.28, 10, 9); w, h = c.w, c.h
    for x, y, b, a in ((18, 20, .08, 1.3), (42, 26, .10, 1.6), (72, 38, .07, 1.6), (92, 54, .04, 1.4), (66, 66, -.05, 1.2)): c.fold((7 + x * .05, 57 + (y - 44) * .16), (x, y), bend=b, w=2.6, amp=a, taper=(.40, .04))
    for x, y0, x1 in ((8, 61, 9), (22, 62, 27)): c.fold((x, y0), (x1, 72), w=2.2, amp=1.0, taper=(.35, .10))
    crease(c, 118, 60, 98, 52, 1.0, 2.6); y = h - 4.4; m = c.rect(-9, y, 140, h + 9); c.layer(m, CLO, .8, keep=.7, shadow=.45); c.hem(m, 1., .6); stitches(c, [(-2, y + 1.7), (130, y + 1.7)], (0,)); fine(p, 1.04, .94, celshade=.22)
    p, c = new('sct', 4911, False, 1.8); [c.fold((11 + q * .3, 0), (11 + q, 30), w=2., amp=1.3, taper=(.4, .1)) for q in (-4, 4)]; fine(p, .95, 1.04, celshade=.2)
    p, c = new('knt', 4912, False, 1.4); c.H += 1.8 * np.sin(np.pi * S01(c.x / 24)) + 1. * np.sin(np.pi * S01(c.y / 24)); [c.fold((q, 0), (12 + (q - 12) * .5, 24), w=1.4, amp=.9, taper=(.2, .2)) for q in (6, 17)]; fine(p, 1.05, .92, celshade=.12)
def paint_fan():
    """x across the closed fan, y 0 = top. Paper to y 34 (dyed), below it the dark ribs"""
    p, c = new('fan', 4920, False, .9); w, h = c.w, c.h; c.H += .04 * c.noise(5, 1.2); m = c.rect(-9, 33.4, 50, 80); c.layer(m, '#4a3527', -.5, tint=0, shadow=.3); c.C = np.clip(c.C * (1 + (.08 * m * c.noise(9, .5))[..., None]), 0, 1); c.D *= 1 - .4 * np.exp(-((c.y - 34) / .8) ** 2); c.D *= 1 - .18 * sstep(1.6, .3, c.y)
    for i in range(1, 12): c.D *= 1 - (.26 if i % 2 else .02) * np.exp(-((c.x - i * w / 12) / .55) ** 2)
    clean(p, 1.04, .94, dirt=.04, rough=.85, pad=14, weave=.012)
def paint_pouch():
    """y 0 = ruffle, 9 = neck with the cord, 44 = middle of the bottom"""
    p, c = new('pou', 4930, True, 2.0); w, h = c.w, c.h; c.ripple(.26, 8, 9); r = np.random.default_rng(49)
    for x in np.arange(4, 128, 10.6): c.fold((x, 10.5), (x + r.uniform(-3, 3), r.uniform(20, 27)), w=1.9, amp=1.2, taper=(.45, .05)); c.fold((x + 3, 7.6), (x + 3, .5), w=1.5, amp=.8, taper=(.35, .10))
    stitches(c, [(-2, 1.8), (130, 1.8)], (0,)); c.D *= 1 - .34 * np.exp(-((c.y - 9.2) / 1.8) ** 2); seamline(c, [(22, 11), (22, 44)], (1.6,), .5, .6, .32); fine(p, 1.05, .90, celshade=.20)
    p, c = new('bed', 4931, True, .8, '#8a6540', 0); g = c.noise(.6, 7); c.H += .06 * g; c.C = np.clip(c.C * (1 + (.09 * g)[..., None]), 0, 1); clean(p, 1.05, .92, dirt=.05, rough=.55, pad=14, weave=0)
def paint_cap():
    """x 0 = middle of the back, 128 = forehead; y 0 = crown, 64 = edge. Mirrored"""
    p, c = new('ecp', 4940, False, 2.4); c.ripple(.30, 8, 8); h = c.h; seamline(c, [(44, 4), (44, 70)], (1.6,), .5, .8, .40); seamline(c, [(92, 4), (92, 70)], (1.6,), .5, .8, .40); c.H += .7 * np.sin(np.pi * np.clip(((c.x + 4) % 48) / 48, 0, 1)) ** .7
    [crease(c, *q) for q in ((50, 44, 64, 36, 1.1, 2.5), (86, 46, 74, 38, 1.0, 2.5), (6, 46, 20, 38, 1.1, 2.5))]; stitches(c, [(-2, h - 2.6), (130, h - 2.6)], (0,)); fine(p, 1.05, .93, celshade=.20)
    p, c = new('ebr', 4941, False, 1.7); w, h = c.w, c.h; c.ripple(.26, 5, 9); c.H += 1. * np.sin(np.pi * S01(c.y / h)) ** .6; stitches(c, [(2.4, 2.4), (w - 2.4, 2.4), (w - 2.4, h - 2.4), (2.4, h - 2.4), (2.4, 2.4)], (0,)); fine(p, 1.08, .96, celshade=.18)
    p, c = new('efl', 4942, False, 1.9); w, h = c.w, c.h; c.ripple(.28, 8, 7); o = [(1.8, -2), (2.4, h * .62), (w * .30, h * .93), (w * .55, h - 2.2), (w * .82, h * .84), (w - 2.2, h * .5), (w - 1.8, -2)]; stitches(c, o, (0,)); crease(c, 8, 12, 17, 20, 1., 2.4); fine(p, 1.03, .94, celshade=.18)
def paint_wrap():
    p, c = new('fwr', 4950, False, 1.4); bandage(c, 5, 7, 3.4); fine(p, 1.03, .95, celshade=.12, twill=.02)
    rope_('ncr', 4951, NAVY, pitch=5.4)
PAINTERS = [paint_pack, paint_scarf, paint_fan, paint_pouch, paint_cap, paint_wrap]
# ---------------------------------------------------------------- mesh tools
def bar(M, a, b, w, t, n, pc='bar', x0=2.):
    """squared bar from a to b; n = direction of its broad face"""
    p = P[pc]; a, b, n = A3(*a), A3(*b), vg.un(A3(*n)); d = vg.un(b - a); s = np.cross(d, n); L = np.linalg.norm(b - a) * 64; R = [s * w / 2 + n * t / 2, -s * w / 2 + n * t / 2, -s * w / 2 - n * t / 2, s * w / 2 - n * t / 2]
    for i, o in enumerate((n, -s, -n, s)): q, r = R[i], R[(i + 1) % 4]; face(M, [[a + q, b + q], [a + r, b + r]], p.uv(np.array([x0, min(x0 + L, p.w - 1)]), 0)[0], p.uv(0, np.array([.6, p.h - .6]))[1], o)
    for e, o in ((a, -d), (b, d)): face(M, [[e + R[0], e + R[1]], [e + R[3], e + R[2]]], p.uv(np.array([4., 10.]), 0)[0], p.uv(0, np.array([1., p.h - 1]))[1], o)
def cord(M, pc, pts, nr, wd, th=.02):
    """cheap cord that lies on something: a ridge of two faces"""
    p = P[pc]; q = np.asarray(pts, float); m = np.asarray(nr, float); m = m / np.linalg.norm(m, axis=1, keepdims=True); d = np.gradient(q, axis=0); a = np.cross(d, m); a /= np.linalg.norm(a, axis=1, keepdims=True); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))] * 64 + 1
    G = np.array([q + a * wd / 2 - m * .006, q + m * th, q - a * wd / 2 - m * .006]); k = len(q) // 2; vg.flat(M, G, p.uv(s, 0)[0], p.uv(0, np.array([.5, p.h / 2, p.h - .5]))[1], m[k]) if len(q) > 2 else face(M, G, p.uv(s, 0)[0], p.uv(0, np.array([.5, p.h / 2, p.h - .5]))[1], m[0])
hs = lambda M, pc, pts, r, n=4: hose(M, pc, [A3(*q) for q in pts], r, n, sub=0)
# ---------------------------------------------------------------- Leaf 46: pack
PX, PT, PB = .565, .80, -.36          # posts, upper and lower bar
def framepack():
    """navy cloth bag on a wooden frame, tied with cord"""
    M = Mesh('FramePack', 'Torso'); z1, z2 = BZ + .045, BZ + .115
    for s in (1, -1): bar(M, (s * PX, PB - .14, z1), (s * PX, PT + .13, z1), .115, .075, (0, 0, 1), x0=2 + 3 * s)
    for y in (PT, PB): bar(M, (-PX - .13, y, z2), (PX + .13, y, z2), .115, .07, (0, 0, 1))
    for s in (1, -1):
        for y in (PT, PB):          # crossed lashing
            for d in (1, -1): h, k = .095, z2 + .037; cord(M, 'lsh', [(s * PX - h, y - d * h, k - .06), (s * PX - h * .60, y - d * h * .60, k), (s * PX + h * .60, y + d * h * .60, k), (s * PX + h, y + d * h, k - .06)], [(-.6, -d * .6, .6), (0, 0, 1), (0, 0, 1), (.6, d * .6, .6)], .048, .024)
    R = rot_y(180); cy = (PT + PB) / 2; W, H, D = .98, 1.02, .30; z = BZ + .085; c = A3(0, cy - .03, z); pillow(M, P['pkb'], c, (W, H, D), R, (5, 5), .7, edge=.80); face(M, [[(-.5, PT, BZ + .02), (.5, PT, BZ + .02)], [(-.5, PB, BZ + .02), (.5, PB, BZ + .02)]], P['pkb'].uv(np.array([4., 60.]), 0)[0], P['pkb'].uv(0, np.array([6., 58.]))[1], (0, 0, -1))
    for y in (PT, PB): lathe(M, 'pkb', A3(0, y, z2), [(.440, .066), (.432, .083), (-.432, .083), (-.440, .066)], axis=(1, 0, 0), n=8, v0=8, v1=56)          # cloth round the bars
    p = P['pkf']; u = np.array([0, .035, .2, .5, .8, .965, 1.]); ed = np.interp(u, [0, .5, 1], [.80, 1., .80]); v = np.array([0, .10, .45, 1.]); top = A3(0, cy + H / 2 - .015, z); fh = 38 / 64
    G = np.array([[top + A3((.5 - a) * (W + .05) * -1, .02 * (k in (.10,)) - max(0, k - .05) * e * fh, {0: .05, .10: D * .80, .45: D + .030, 1.: D + .040}[k] - .05 * (abs(a - .5) == .5)) for a, e in zip(u, ed)] for k in v]); n = np.broadcast_to(A3(0, .2, 1.), G.shape); A.shell(M, 'pkf', G, np.repeat((u[None] * 65 + .5), 4, 0), v[:, None] * ed[None] * 37 + .4, n, .03)
    k = A3(0, cy + H / 2 - .015 - .95 * fh - .02, z + D + .062); hs(M, 'lsh', [k + A3(0, .17, -.030), k + A3(0, .02, .0), k + A3(0, -.18, -.02), k + A3(.004, -.43, -.055), k + A3(0, -.50, -.13)], .021); lathe(M, 'lsh', k, [(.052, .016), (.028, .046), (-.028, .046), (-.052, .016)], n=6); [hs(M, 'lsh', [k + A3(0, -.02, .012), k + A3(s * .055, -.10, .016), k + A3(s * .075, -.19, -.004)], .018) for s in (1, -1)]
    return M.finish(50)
def framestraps():
    """two navy straps outside the high collar, down the front, under the arm and back to the frame; the ends are plain leather"""
    M = Mesh('FrameStraps', 'Torso')
    for s in (1, -1):
        m = A3(s, 1, 1); pt = [(.44, .66, BZ + .015), (.62, .90, BZ + .01), (.73, 1.085, .56), (.775, TY + .004, .28), (.780, TY + .004, -.30), (.765, 1.085, -.62), (.745, .88, -FZ + .01), (.735, .48, -FZ - .005), (.80, .13, -FZ + .005)]; nr = [(0, 0, 1), (0, .3, 1), (0, .75, .65), (0, 1, .1), (0, 1, -.1), (0, .75, -.65), (0, .2, -1), (0, 0, -1), (.1, 0, -1)]
        A.st(M, 'pst', np.array(pt) * m, np.array(nr) * m, .195, .04, ends=False)
        q = [(.785, .235, -FZ - .040), (.80, .10, -FZ - .030), (.955, -.08, -FZ + .055), (SX - .005, -.19, -.48), (SX + .005, -.245, 0), (SX - .005, -.29, .44), (.93, -.33, BZ - .03), (.62, -.36, BZ + .03)]; nq = [(0, .3, -1), (.1, 0, -1), (.45, 0, -.9), (.9, 0, -.4), (1, 0, 0), (.9, 0, .4), (.35, 0, .9), (0, 0, 1)]; A.st(M, 'lea', np.array(q) * m, np.array(nq) * m, [.215, .20, .15, .14, .14, .14, .14, .14], .03, ends=False, rep=56)
    return M.finish(50)
# ---------------------------------------------------------------- Leaf 44
CR = [(0, .745, .02), (6, .735, .22), (13, .710, .41), (21, .655, .555), (29, .560, .640), (36, .450, .672)]
def dome_(M, pc, cols, E, low, ex=None, up=0., rim=.93):
    """cloth over the head. E(a) = height of the lower edge, low = [(place on the painting, share of the way down, radius)]; a: 0 = back, pi = forehead"""
    p = P[pc]; a = cols; X = np.abs(a) / np.pi * (p.w - .6) + .3; e = E(np.abs(a)); G, V = [], []
    for v, y, r in CR + low:
        rr = p.rel(X, np.full(len(a), v)) - MED(p); rr = rr * min(1, v / 24) * .7; yy = np.full(len(a), y) if v <= CR[-1][0] else lerp(CR[-1][1], e, y); ra = r + rr * (v < p.h - 1) + (up if v > 0 else 0) + (ex(np.abs(a), yy) if ex and v > 30 else 0); G.append(np.stack([np.sin(a) * ra, yy + up, np.cos(a) * ra + .01], 1)); V.append(v)
    G.append(G[-1] * [rim, 1, rim] + [0, .02, 0]); V.append(p.h - 3.); G = np.array(G); X = np.where(X < .3, .3, X); vg.flat(M, G, p.uv(X, 0)[0], p.uv(0, np.clip(V, .3, p.h - .3))[1], (0, 0, 1)); return G
def headscarf():
    """linen scarf over all of the hair, tied low at the back: knot and two points"""
    M = Mesh('HeadScarf', 'Head'); a = np.r_[-np.pi, -2.55, -2.1, -1.75, -1.4, -1.05, -.7, -.35, 0, .35, .7, 1.05, 1.4, 1.75, 2.1, 2.55, np.pi]; E = lambda q: np.interp(q, [0, .7, 1.05, 1.4, 1.75, 2.1, 2.55, np.pi], [-.43, -.41, -.34, -.21, -.02, .15, .280, .330]); K = -.10
    ex = lambda q, y: -.018 * np.exp(-((y - K) / .10) ** 2) * (q < 1.2) + .030 * np.exp(-((q - 1.3) / .45) ** 2) * S01((.15 - y) / .3)
    dome_(M, 'scf', a, E, [(47, .30, .680), (56, .60, .682), (66, .84, .682), (75.4, 1., .686)], ex); pillow(M, P['knt'], A3(0, K, .655), (.205, .195, .15), rot_y(180), (3, 3), .6)
    for s, L in ((1, .40), (-1, .36)): A.st(M, 'sct', [(s * .035, K - .01, .735), (s * .12, K - .11, .765), (s * .20, K - .11 - L * .45, .770), (s * .245, K - .10 - L, .765)], [(s * .1, .2, 1), (s * .15, 0, 1), (s * .15, 0, 1), (s * .15, 0, 1)], [.075, .19, .165, .012], .022)
    return M.finish(60)
BF = .705          # the belt lies behind this
def foldfan():
    """closed fan with dyed paper, stuck through a leather loop on the belt, in front of the right hip"""
    M = Mesh('FoldFan', 'Torso'); c = A3(.60, -.50, -BF - .075); R = rot_z(-9); p = P['fan']; L0, L1 = .56, -.46; ys = np.array([L0, -.005, L1]); wd = np.array([.27, .175, .075]); n = 13; u = np.linspace(0, 1, n); zz = np.where(np.arange(n) % 2 == 0, 1., -1.); am = np.array([.026, .020, .008]); pt = np.array([.5, 33.6, 59.4]); X = p.uv(u * (p.w - 1) + .5, 0)[0]; Y = p.uv(0, pt)[1]
    F = np.array([[c + R @ A3((.5 - a) * w, y + (.012 * z if j == 0 else 0), -.030 - h * z) for a, z in zip(u, zz)] for j, (y, w, h) in enumerate(zip(ys, wd, am))]); K = F + (R @ A3(0, 0, .055)); face(M, F, X, Y, (0, 0, -1)); face(M, K, X, Y, (0, 0, 1)); face(M, [F[0], K[0]], X, p.uv(0, np.array([1., 5.]))[1], (0, 1, 0))
    for s in (1, -1): b = lambda x, y: c + R @ A3(s * x, y, -.004); bar(M, b(.043, L1 - .015), b(.152, L0 - .01), .030 if s < 0 else .036, .088, (0, 0, 1), x0=6)
    for z in (-1,): dome(M, P['bed'], c + R @ A3(0, L1 + .035, z * .048), .034, .018, (0, 0, z))
    x = np.array([-.215, -.185, -.125, -.095, 0, .095, .125, .185, .215]); d = np.array([-.075, -.052, -.030, .058, .072, .058, .030 - .06, -.052, -.075]); nn = [(-1, 0, -.6), (-.2, 0, -1), (-.6, 0, -1), (-.5, 0, -1), (0, 0, -1), (.5, 0, -1), (.6, 0, -1), (.2, 0, -1), (1, 0, -.6)]
    A.st(M, 'lea', [c + A3(q, 0, -e) for q, e in zip(x, d)], nn, .205, .026, ends=False, rep=56); return M.finish(50)
def cordpouch():
    """cloth pouch on a cord, one wooden bead; hangs from the belt in front of the left hip"""
    M = Mesh('CordPouch', 'Torso'); p = P['pou']; c = A3(-.60, -.875, -BF - .19); n = 18; t = np.linspace(0, 2 * np.pi, n + 1); X = t / 2 / np.pi * p.w; G, V = [], []
    for y, r, wv, v in (((.185 + (a_ - .185) * 1.17), b_ * 1.17, c_ * 1.17, d_) for a_, b_, c_, d_ in ((.275, .128, .026, .5), (.262, .142, .028, 2.4), (.215, .098, .012, 6.5), (.185, .080, .0, 9.2), (.150, .122, .006, 12.5), (.075, .188, .0, 18), (-.03, .222, 0, 25), (-.13, .208, 0, 31), (-.215, .142, 0, 37.5), (-.255, .015, 0, 43.5))): e = (p.rel(X, np.full(n + 1, v)) - MED(p)) * min(1, r * 6) * .8; rr = r + wv * np.cos(t * 6) + e; rr[-1] = rr[0]; G.append(c + np.stack([np.cos(t) * rr, 0 * t + y, np.sin(t) * rr * .74], 1)); V.append(v)
    G = np.array(G); face(M, G, p.uv(X, 0)[0], p.uv(0, np.array(V))[1], G[6, 4] - c); q = G[0] * 1.; face(M, [q, c + (q - c) * [.25, 1, .25] - [0, .07, 0]], p.uv(X, 0)[0], p.uv(0, np.array([3., 9.]))[1], (0, 1, 0))
    k = c + A3(0, .185, 0); A.ring3(M, 'lsh', k, (1, 0, 0), (0, 0, 1), .112, .088, .021, 10, 4); f = c + A3(.0, .185, -.104); b = c + A3(.045, -.10, -.235)
    for s in (1, -1): hs(M, 'lsh', [f + A3(s * .030, 0, .004), f + A3(s * .036 + .01, -.09, -.060), b + A3(s * .014, .05, -.004)], .014); hs(M, 'lsh', [b + A3(0, -.055, 0), b + A3(s * .022, -.10, .006), b + A3(s * .034, -.155, .022)], .013)
    lathe(M, 'bed', b, [(.052, .014), (.036, .042), (0, .054), (-.036, .042), (-.052, .014)], n=8)
    for s in (1, -1): hs(M, 'lsh', [k + A3(s * .070, .0, .055), (c[0] + s * .055, -.60, -BF - .030), (c[0] + s * .045, -.40, -BF - .022), (c[0] + s * .045, -.335, -BF + .02), (c[0] + s * .045, -.345, -BF + .13)], .017)
    return M.finish(60)
# ---------------------------------------------------------------- Leaf 46: cap, forearm wraps
def earcap():
    """warm cap: four panels, front turned up, flaps over the ears, tied under the chin"""
    M = Mesh('EarCap', 'Head'); a = np.r_[-np.pi, -2.6, -2.2, -1.8, -1.4, -1.0, -.6, -.3, 0, .3, .6, 1.0, 1.4, 1.8, 2.2, 2.6, np.pi]; E = lambda q: np.interp(q, [0, .6, 1.0, 1.4, 1.8, 2.2, np.pi], [-.19, -.18, -.14, -.06, .04, .15, .27]); dome_(M, 'ecp', a, E, [(50, .50, .688), (63.4, 1., .690)], up=.012, rim=.92)
    p = P['ebr']; u = np.linspace(-1, 1, 8); an = u * .98; Y = np.array([.500, .480, .265, .245]); r = np.array([.700, .728, .738, .712]); G = np.stack([-np.sin(an) * r[:, None], Y[:, None] - .035 * np.abs(u) ** 2, -np.cos(an) * r[:, None]], 2); face(M, G, p.uv((u + 1) / 2 * 83 + .5, 0)[0], p.uv(0, np.array([.6, 2., 18., 19.4]))[1], 'c'); I = G[[0, -1]] * [.94, 1, .94]; [face(M, [G[i], I[j]], p.uv((u + 1) / 2 * 83 + .5, 0)[0], p.uv(0, np.array(v))[1], (0, o, 0)) for i, j, v, o in ((0, 0, [.6, 2.], 1), (-1, 1, [19., 17.], -1))]
    [face(M, np.stack([G[:, j], G[:, j] * [.93, 1, .93]], 1), p.uv(np.array([.6, 3.]), 0)[0], p.uv(0, np.array([.6, 2., 18., 19.4]))[1], (o * -1., 0, .5)) for j, o in ((0, -1), (-1, 1))]
    q = P['efl']
    for s in (1, -1):
        v = np.array([0, .30, .62, .86, 1.]); mid = np.array([1.70, 1.72, 1.76, 1.80, 1.83]); hw = np.array([.60, .55, .44, .27, .09]); y = np.array([.20, -.05, -.28, -.43, -.485]); rr = np.array([.712, .708, .682, .664, .655]); w = np.linspace(-1, 1, 5); an = mid[:, None] + w * hw[:, None]; G = np.stack([s * np.sin(an) * rr[:, None], np.repeat(y[:, None], 5, 1) + .05 * (w == -1) * (v[:, None] == 0), np.cos(an) * rr[:, None]], 2); n = np.stack([s * np.sin(an), 0 * an, np.cos(an)], 2); A.shell(M, 'efl', G, 17 + w * hw[:, None] / .6 * 16.4, np.repeat(v[:, None] * 43 + .5, 5, 1), n, .034)
        hs(M, 'pst', [(s * .640, -.45, -.165), (s * .600, -.545, -.28), (s * .44, -.640, -.47), (s * .22, -.675, -.625), (0, -.680, -.690)], .019)
    k = A3(0, -.685, -.705); pillow(M, P['knt'], k + A3(0, 0, .01), (.075, .075, .05), E3, (2, 2), .2)
    for s in (1, -1): A.st(M, 'pst', [k + A3(s * .02, .0, -.03), k + A3(s * .10, .035, -.036), k + A3(s * .165, -.005, -.036), k + A3(s * .10, -.040, -.032), k + A3(s * .02, -.01, -.03)], [(0, 0, -1)] * 5, .040, .012, ends=False); A.st(M, 'pst', [k + A3(s * .012, -.02, -.026), k + A3(s * .05, -.11, -.036), k + A3(s * .065, -.215, -.036)], [(0, 0, -1)] * 3, .038, .012, ends=False)
    return M.finish(58)
def cordwrap(M):
    """linen wound round the forearm, held by a navy cord with a knot in front"""
    o = [(-.20, .080), (-.212, .102), (-.45, .108), (-.60, .106), (-.785, .100), (-.80, .078)]; sheet(M, Half(P['fwr']), .5, .5, W12, [y for y, _ in o], limb_off(o, .75), -.20, gain=.8, tuck=(1, 1), kv=40 / (.60 * 64)); y = -.43; q = Half(P['ncr'])
    for d in (.036, -.036): sheet(M, q, .5, .5, W12, [y + d + .034, y + d, y + d - .034], lambda t, yy: rnd(np.asarray(t, float) % 4, .108 + .030 * (abs(np.mean(yy) - y - d) < .01), .75), y + d + .034, gain=.2, kv=8 / (.068 * 64))
    k = A3(.10, y, -.5 - .138); lathe(M, 'ncr', k, [(.055, .018), (.030, .058), (-.030, .058), (-.055, .018)], n=6); [hs(M, 'ncr', [k + A3(s * .015, -.03, -.004), k + A3(s * .045, -.13, -.002), k + A3(s * .055, -.13 - L, .006)], .024) for s, L in ((1, .10), (-1, .15))]
BB = dict(FramePack=(framepack, Q), FrameStraps=(framestraps, Q), HeadScarf=(headscarf, Q), FoldFan=(foldfan, Q), CordPouch=(cordpouch, Q), EarCap=(earcap, Q), **two(Q, 'CordWrap', 'Arm', cordwrap, cr=60))
if __name__ == '__main__': run('acc4446', {Q: (2048, 2048)}, PAINTERS, BB, [])
