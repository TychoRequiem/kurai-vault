"""acc4345 2026-12-25: the separate accessories of Leaf 43 and 45 (43/45-hd-accessories.png). They are painted on the lower half of sheet a42; the upper half is painted by acc_42.py, whose models stay valid.
hd.ps1 acc_4345.py -A "paint" -Small a42      tools: acc_46.py, acc_42.py. New maps must also go on the six parts of Leaf 42.
Bar (owner, 25-12): Leaf 2. Clean simple shapes, one or two calm colours, few details that read from game distance."""
import acc_42 as B
from acc_42 import *
Q = 'a42'; A = B.A
# frozen: name: width, height (1/64 stud), pixels per unit at 2048
NEW = dict(lm1=(86, 46, 6), lm2=(86, 26, 6), blt=(150, 13, 6), scr=(34, 34, 8), wod=(32, 24, 6), bkp=(26, 46, 7), hrn=(64, 6, 6), rib=(128, 14, 6), shw=(128, 64, 5.4), clp=(24, 24, 7), msk=(72, 42, 7), bam=(32, 32, 8), slt=(40, 28, 8), kn2=(24, 24, 6), tl2=(16, 34, 7), brc=(128, 36, 5.2), wnd=(32, 24, 7), drk=(64, 6, 6))
Y0 = 872
def shelves(spec, y0, m=16):
    at, rows, top = {}, [], y0
    for n, (w, h, k) in sorted(spec.items(), key=lambda q: (-q[1][1] * q[1][2], q[0])):
        a, b = int(w * k) + 2 * m, int(h * k) + 2 * m; r = next((r for r in rows if r[0] + a <= 2048), None)
        if r is None: r = [0, top, b]; rows.append(r); top += b
        at[n] = (r[0] + m, r[1] + m); r[0] += a
    print('sheet used to y', top); assert top <= 2048, top
    return at
A.AT.update(shelves(NEW, Y0)); A.SPEC.update(NEW); SPEC = A.SPEC
IRON, STRAP = '#2a3242', '#2b2422'
def lea(p, a, b): cel(p.c, .30); p.done(weave=0, dirt=.05, wear=.35, sun=.16, relief=1.5, rough=.56, pad=14, shade=lerp(a, b, p.c.y / p.c.h))          # smooth leather, no weave and no scratches
# ---------------------------------------------------------------- paint
def calm(c, a=.8): c.ripple(.20 * a, 9, 10); c.H += .025 * c.noise(1.1, 1.3); c.C = np.clip(c.C * (1 + (.030 * c.noise(9, 10))[..., None]), 0, 1)
def iron(n, sd, col=IRON):
    p, c = new(n, sd, False, 1.0, col, 0); c.M[:] = 1; c.H += .05 * c.noise(4, 5); c.C = np.clip(c.C * (1 + (.045 * c.noise(9, 12))[..., None]), 0, 1); return p, c
def rimmed(c, pts, w=2.4):
    """plain dark leather edge"""
    d, _, _ = c.dist(pts); m = sstep(w + .25, w - .15, np.abs(d)); c.layer(m, STRAP, 1.1, tint=0, keep=.3, shadow=.7, sr=1.4); c.hem(m, 1., .7)
def hole(c, x, y, r=1.6): d = np.hypot(c.x - x, c.y - y); m = sstep(r + .15, r - .15, d); c.H -= 1.1 * m; c.shade(m, .12); c.D *= 1 - .25 * np.exp(-((d - r - .3) / .4) ** 2)
def paint_lames():
    """dark iron with a leather edge; x 0 = middle of the outside, 86 = front and back edge (mirrored)"""
    for n, sd in (('lm1', 4801), ('lm2', 4802)):
        p, c = iron(n, sd); w, h = c.w, c.h; c.D *= .94 + .12 * np.exp(-((c.x - 24) / 14) ** 2); rimmed(c, [(w, -4), (w, h), (-4, h)], 2.6); p.done(dirt=.02, wear=.25, pad=14, sun=.12)
def paint_43():
    p, c = new('blt', 4810, False, 1.1, HIDE); calm(c, .7); c.H += .8 * np.sin(np.pi * S01(c.y / 13)) ** .5; [stitches(c, [(-2, y), (152, y)], (0,), 2.6, 1.4, .4) for y in (1.8, 11.2)]; lea(p, 1.04, .95)
    p, c = new('drk', 4816, True, .8, STRAP, 0); c.H += 1.2 * np.sin(np.pi * S01(c.y / 6)); lea(p, 1.05, .95)
    p, c = new('scr', 4811, True, 1.0, '#d6caac', 0); w, h = c.w, c.h; c.H += .05 * c.noise(6, .5); ink(c, [(20, -2), (20, h + 2)], .6, .5)
    for y in (0, h): c.D *= 1 - .35 * sstep(3., .4, np.abs(c.y - y))
    clean(p, 1.02, .96, dirt=.06, rough=.88, pad=14)
    p, c = new('wod', 4812, True, .8, '#7d5230', 0); c.H += .07 * c.noise(5, .5); c.C = np.clip(c.C * (1 + (.09 * c.noise(8, .7))[..., None]), 0, 1); [ink(c, [(-2, y), (34, y)], .4, .4) for y in (6, 18)]; clean(p, 1.08, .92, dirt=.06, rough=.5, pad=14, weave=0)
    p, c = new('bkp', 4813, False, 1.5, HIDE); calm(c); w, h = c.w, c.h; stitches(c, [(2.2, 2.2), (w - 2.2, 2.2), (w - 2.2, h - 2.2), (2.2, h - 2.2), (2.2, 2.2)], (0,), 2.6, 1.4, .42); lea(p, 1.0, .9)
    p, c = new('hrn', 4814, True, .7, '#2b1d17', 0); g = c.noise(1.4, 6); c.C = np.clip(c.C * (1 + (.18 * np.clip(g, -.6, 1.6))[..., None]), 0, 1); clean(p, 1.05, 1., dirt=.02, rough=.36, pad=14, weave=0)
    p, c = new('rib', 4815, True, 1.4); r = np.random.default_rng(15); [c.fold((x, r.uniform(3, 11)), (x + r.uniform(20, 40), r.uniform(3, 11)), w=1.1, amp=.7, taper=(.2, .1)) for x in np.arange(0, 128, 18.)]; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (1.4, 12.6)]; fine(p, 1.03, .94, celshade=.12)
def paint_shawl():
    """wool; x 0 = middle of the back, 128 = front edge with the clasp at y 24; y 0 = neck, 64 = hem"""
    p, c = new('shw', 4820, False, 2.4); c.ripple(.30, 8, 11); w, h = c.w, c.h
    for x, y, b, a in ((66, 5, .10, 1.6), (44, 16, .11, 1.8), (62, 28, .04, 1.4), (92, 45, -.05, 1.3)): c.fold((126, 23 + (y - 24) * .12), (x, y), bend=b, w=2.1, amp=a, taper=(.30, .03))
    crease(c, -4, 18, 38, 22, 1.3, 2.4, .06); crease(c, 8, 36, 22, 56, 1.2, 2.4, .06)
    q = (c.x / 1.7 + .15 * c.noise(5, 3)) % 1; v = (c.y / 1.7 + .15 * c.noise(3, 5)) % 1; c.H += .10 * np.sin(np.pi * q) + .10 * np.sin(np.pi * v); c.C = np.clip(c.C * (1 + (.030 * c.noise(.6, 1.6) + .035 * c.noise(7, 9))[..., None]), 0, 1)
    stitches(c, [(-2, 60.0), (124.8, 60.0), (124.8, 30)], (0,), 2.6, 1.5, .5); fine(p, 1.04, .93, twill=0, celshade=.22, rough=.95)
    p, c = new('clp', 4821, False, 1.0, '#8c6b3a', 0); c.M[:] = 1; q = np.hypot(c.x - 12, c.y - 12); c.H += .8 * sstep(11.5, 10.2, q) - .9 * np.exp(-((q - 8.2) / .5) ** 2); c.D *= 1 - .4 * np.exp(-((q - 8.2) / .55) ** 2); p.done(dirt=.06, wear=.4, pad=14)
def paint_45():
    # mask: x 0 = middle of the face, 72 = ear; y 0 = upper edge, 42 = chin
    p, c = new('msk', 4830, False, 1.6, HIDE); calm(c, 1.1); w, h = c.w, c.h; ink(c, [(.2, -2), (.2, h + 2)], .6, .45); stitches(c, [(-2, 2.4), (w - 2.4, 2.4), (w - 2.4, h - 2.4), (-2, h - 2.4)], (0,), 2.6, 1.4, .42); [hole(c, x, y) for x, y in ((8, 23), (17, 23), (8, 30))]; lea(p, 1.06, .90)
    p, c = new('bam', 4831, True, .9, '#85854c', 0); g = c.noise(9, .45); c.H += .08 * g; c.C = np.clip(c.C * (1 + (.06 * g)[..., None]), 0, 1); [(np.add(c.H, .9 * np.exp(-((c.y - y) / .7) ** 2), out=c.H), np.multiply(c.D, 1 - .42 * np.exp(-((c.y - y - 1.) / .5) ** 2), out=c.D)) for y in (10, 24.5)]; c.D *= 1 - .3 * sstep(1.6, .2, np.minimum(c.y, 32 - c.y))
    m = c.rect(-9, 3.2, 40, 7.4); c.layer(m, STRAP, 1.1, tint=0, shadow=.7); q = ((c.y - 3.2) / 1.4 + c.x / 32) % 1; c.H += .8 * m * np.sin(np.pi * q); c.D *= 1 - .45 * m * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); clean(p, 1.04, .96, dirt=.05, rough=.8, pad=14, weave=0)
    # slit guard: x 0 = middle of the face, 40 = end of the plate
    p, c = iron('slt', 4832, '#2e3543'); w, h = c.w, c.h; d = np.minimum(w - c.x, np.minimum(c.y, h - c.y)); c.H += .7 * sstep(.2, 1.6, d); m = c.rect(-9, 12.0, 30, 16.0, 1.8); rim = np.clip(c.blur(m, .8) * 2, 0, 1) * (1 - m); c.H += .5 * rim; c.D *= 1 + .15 * rim; c.layer(m, '#08080a', -1.6, tint=0, shadow=0)
    for y in (5., h - 5.): q = np.hypot(c.x - 35.4, c.y - y); c.D *= 1 - .45 * np.exp(-((q - 2.1) / .4) ** 2); c.H += 1.3 * np.clip(1 - (q / 2.) ** 2, 0, 1) ** .5; c.D *= 1 + .2 * sstep(1.9, 1.2, q)
    p.done(dirt=.02, wear=.25, pad=14, sun=.12)
    p, c = new('kn2', 4833, False, 1.3); c.H += 1.8 * np.sin(np.pi * S01(c.x / 24)) + 1. * np.sin(np.pi * S01(c.y / 24)); [c.fold((q, 0), (12 + (q - 12) * .5, 24), w=1.4, amp=.9, taper=(.2, .2)) for q in (5, 12, 19)]; fine(p, 1.05, .9, celshade=.12)
    p, c = new('tl2', 4834, False, 1.4); [c.fold((8 + q * .3, 0), (8 + q, 32), w=1.8, amp=1.2, taper=(.4, .1)) for q in (-4, 3)]; stitches(c, [(1.4, 2), (1.4, 32.6), (14.6, 32.6), (14.6, 2)], (0,)); fine(p, .97, 1.04)
    # bracer: x 128 = middle of the outside, 64 = front and back (closed with a cord), 0 = inside
    p, c = new('brc', 4835, False, 1.4, HIDE); calm(c, 1.1); w, h = c.w, c.h; c.H -= 1.2 * np.exp(-((c.x - 64) / 1.2) ** 2); c.D *= 1 - .55 * np.exp(-((c.x - 64) / 1.1) ** 2)
    for m in (c.rect(-9, -3, 140, 4.4), c.rect(-9, h - 4.4, 140, h + 3)): c.layer(m, '#dcd8d4', 1., keep=.4, shadow=.6); c.hem(m, .9, .6)
    for y in (10.5, 18, 25.5): d, t, _ = c.dist([(58.5, y), (69.5, y)]); m = sstep(1.35, 1.1, np.abs(d)); c.layer(m, STRAP, 1.3, tint=0, shadow=.6, sr=.9); c.H += .5 * m * (1 - (d / 1.35) ** 2)
    crease(c, 100, 26, 80, 29, .7, 1.8); lea(p, 1.05, .93)
    p, c = new('wnd', 4836, True, .9, '#8a7458', 0); q = (c.y / 3. + c.x / 32) % 1; c.H += 1.6 * np.sin(np.pi * q) ** .6; c.D *= 1 - .5 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); p.done(weave=.04, dirt=.06, wear=.4, pad=14)
P43 = [paint_lames, paint_43, paint_shawl]; P45 = [paint_45]
# ---------------------------------------------------------------- mesh
RL = np.array([-1.28, -.88, -.57, -.43, 0, .43, .57, .88, 1.28])
def lame(M, pc, rows, th=.034):
    """curved plate round the outside of the shoulder. rows: y, distance from the arm, size towards the neck and front/back, dip in the middle, place on the painting"""
    G = []
    for y, o, sx, sz, dip, _ in rows: t = RL + .5; x, z = outline(t % 4, .5, .5, o * (1.05 - .15 * (np.abs(t % 1 - .5) * 2) ** 3)); G.append(np.stack([-.28 + (x + .28) * sx, y - dip * np.cos(RL / 1.28 * np.pi / 2), z * sz], 1))
    G = np.array(G); du, dv = np.gradient(G, axis=1), np.gradient(G, axis=0); N = np.cross(du, dv); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9; N *= np.sign((N[-1] * (G[-1] - [-.2, G[-1, 0, 1], 0])).sum()); I = G - th * N; p = P[pc]; X = np.abs(RL) / 1.28 * 85.6; V = np.array([r[5] for r in rows]); face(M, G, p.uv(X, 0)[0], p.uv(0, V)[1], 'c')
    face(M, [G[-1], I[-1]], p.uv(X, 0)[0], p.uv(0, np.array([p.h - .4, p.h - 1.6]))[1], (0, -1, 0))
    for j, s in ((0, -1), (-1, 1)): face(M, [G[:, j], I[:, j]], p.uv(V, 0)[0], p.uv(0, np.array([p.h - .4, p.h - 1.6]))[1], (-1, 0, 0))
    return lambda r, y, lift=0.: (lambda g, n: g + n * lift)(*[np.array([np.interp(r, RL, [np.interp(-y, -K[:, j, 1], W[:, j, i]) for j in range(len(RL))]) for i in range(3)]) for K, W in ((G, G), (G, N))])
def lamedpauldron(M):
    """three plain iron plates, tied to each other with leather; they sit on the arm, .22 clear of the neck side, so a vest stays free"""
    a = lame(M, 'lm1', [(1.165, .10, .45, .0, 0, 1), (1.145, .10, .76, .56, 0, 14), (1.065, .125, .96, .94, 0, 23), (.90, .160, 1, 1, .01, 32), (.69, .186, 1, 1, .05, 45.6)])
    b = lame(M, 'lm2', [(.80, .122, 1, 1, 0, .4), (.62, .155, 1, 1, .02, 13), (.455, .180, 1, 1, .05, 25.6)])
    d = lame(M, 'lm2', [(.56, .118, 1, 1, 0, .4), (.38, .152, 1, 1, .02, 13), (.225, .176, 1, 1, .05, 25.6)])
    for up, lo, yb in ((a, b, .69), (b, d, .455)):
        for s in (1, -1): q = s * 1.06; A.st(M, 'drk', [up(q, yb + .10, -.004), up(q, yb + .075, .014), up(q, yb + .006, .026), lo(q, yb - .075, .014), lo(q, yb - .10, -.004)], [(0, 0, -s)] * 5, .070, .018, ends=False)
    sheet(M, Half(P['drk']), .5, .5, [1.72, 1.97, 2.03, 2.97, 3.03, 3.28], [.70, .62], limb_off([(.70, .125), (.62, .125)], .5), .70, gain=0, kv=.9)          # strap on the inner side
T6 = [.02, .5, .97, 1.03, 1.6, 2.3125, 2.97, 3.03, 3.5, 3.97, 4.03, 4.625, 5.3, 5.97, 6.02]; BO = .195          # belt: lies over a wound sash
def beltring(M, y, h):
    p = P['blt']; uf = lambda t: np.abs((np.asarray(t, float) * 64 / 148 + 1) % 2 - 1) * 148 + 1; e = h * .1
    sheet(M, p, 1, .5, T6, [y + h / 2, y + h / 2 - e, y - h / 2 + e, y - h / 2], lambda t, yy: 0 * np.asarray(t, float) + BO - .022 * (abs(np.mean(yy) - y) > h * .45), y + h / 2, gain=.3, tuck=(1, 1), kv=13 / (h * 64), uf=uf)
def scrollholder():
    """two small closed scrolls in a plain leather holder at the back of the right hip, on a belt of its own"""
    M = Mesh('ScrollHolder', 'Torso'); yb = -.62; beltring(M, yb, .165); x0, z0 = .50, .5 + BO; R = rot_y(180) @ rot_x(5); c = A3(x0, -.985, z0 + .035); pillow(M, P['bkp'], c, (.44, .62, .05), R, (2, 2), 0., edge=.8)
    A.st(M, 'blt', [c + R @ A3(0, .24, -.055), c + R @ A3(0, .34, -.045), (x0, yb + .10, z0 + .045), (x0, yb + .115, z0 - .02)], [(0, .1, 1), (0, .1, 1), (0, .8, .6), (0, 1, -.2)], .22, .026, ends=False); up = R @ A3(0, 1, 0)
    for s in (1, -1):
        q = c + R @ A3(s * .102, -.045, -.140); lathe(M, 'scr', q, [(.205, .035), (.20, .086), (.185, .092), (-.185, .092), (-.20, .086), (-.205, .035)], axis=up, n=8)
        for k in (1, -1): f = [(.115, .004), (.106, .056), (.050, .062), (.030, .036), (.0, .046)]; lathe(M, 'wod', q + up * k * .20, f if k > 0 else [(-a, b) for a, b in f[::-1]], axis=up, n=6, v0=2 if k > 0 else 22, v1=22 if k > 0 else 2)
    X = [-.212, -.190, -.102, 0, .102, .190, .212]; D = [.035, .150, .247, .180, .247, .150, .035]; N = [(-1, 0, -.1), (-.8, 0, -.6), (0, 0, -1), (0, 0, -1), (0, 0, -1), (.8, 0, -.6), (1, 0, -.1)]; A.st(M, 'blt', [c + R @ A3(x, -.045, -d) for x, d in zip(X, D)], [R @ A3(*n) for n in N], .13, .018, ends=False)
    return M.finish(52)
def hornglasses():
    """round reading glasses, dark horn, held by a cloth ribbon that is knotted at the back"""
    M = Mesh('HornGlasses', 'Head'); y = .08
    for s in (1, -1):
        R = rot_y(-13 * s); c = A3(s * .215, y, -.674); u, w = R @ A3(1, 0, 0), A3(0, 1, 0); A.ring3(M, 'hrn', c, u, w, .170, .170, .024, 16, 5); e = c + u * s * .185 + A3(0, .03, 0); lathe(M, 'hrn', e + u * s * .03, [(.05, .012), (.03, .030), (-.05, .024)], axis=u * s, n=5)
        g = lambda a, r, yy: (s * np.sin(a) * r, yy, -np.cos(a) * r); an = [.60, .76, 1.05, 1.57, 2.1, 2.65, 3.10]; A.st(M, 'rib', [g(a, r, yy) for a, r, yy in zip(an, [.690, .676, .662, .662, .660, .660, .664], [.11, .108, .10, .085, .07, .06, .055])], [g(a, 1, 0) for a in an], [.045, .105, .125, .13, .13, .12, .08], .018, ends=False)
    hose(M, 'hrn', [A3(.052, y + .03, -.706), A3(.02, y + .068, -.720), A3(-.02, y + .068, -.720), A3(-.052, y + .03, -.706)], .022, 5, sub=0); pillow(M, P['kn2'], A3(0, .055, .665), (.14, .13, .075), rot_y(180), (2, 2), .3); return M.finish(56)
KS = [0, .25, .42, .58, .75, 1]
SHW = [(1, [(0, 1.18, .72), (.52, 1.17, .56), (.73, 1.15, .20), (.71, 1.08, -.26), (.44, .92, -.66), (0, .66, -.775)]),
       (2.5, [(0, 1.37, .785), (.56, 1.35, .61), (.81, 1.30, .20), (.79, 1.21, -.30), (.48, 1.00, -.72), (0, .72, -.82)]),
       (7, [(0, 1.345, .865), (.62, 1.32, .675), (.885, 1.275, .20), (.865, 1.18, -.33), (.54, .95, -.80), (0, .67, -.875)]),
       (13, [(0, 1.20, .805), (.64, 1.21, .665), (.93, 1.195, .26), (.92, 1.15, -.42), (.60, .88, -.81), (0, .60, -.870)]),
       (20, [(0, 1.06, .752), (.74, 1.13, .72), (1.05, 1.145, .42), (1.03, 1.135, -.55), (.74, .82, -.835), (.015, .53, -.865)]),
       (32, [(0, .84, .748), (.72, .98, .765), (1.125, 1.075, .56), (1.125, 1.055, -.68), (.82, .66, -.840), (.075, .34, -.855)]),
       (47, [(0, .52, .745), (.67, .76, .765), (1.125, .98, .70), (1.125, .94, -.745), (.80, .44, -.835), (.17, .07, -.845)]),
       (62, [(0, .15, .735), (.57, .53, .755), (1.09, .875, .755), (1.09, .82, -.785), (.72, .22, -.815), (.28, -.24, -.825)])]
def fclot(M, G, X, Y, out, at):
    """like villagegear.flat, but the outside is read at a chosen place"""
    i, j = at; g = np.cross(G[i, j] - G[i, j - 1], G[i, j] - G[i - 1, j]); M.grid(G, X, Y, flip=bool(g @ np.asarray(out) > 0) != vg.FL)
def woolshawl():
    """shoulder shawl: rolled at the neck, a point on the back, two points in front, held by a bronze clasp; ends at the shoulder joint, so an arm never pulls through it"""
    from scipy.interpolate import PchipInterpolator as Pc
    M = Mesh('WoolShawl', 'Torso'); p = P['shw']; u = np.array([0, .09, .19, .29, .37, .44, .51, .58, .66, .75, .84, .92, 1.]); G = np.array([Pc(KS, np.array(k))(u) for _, k in SHW]); V = np.array([v for v, _ in SHW]); X = u * 127.4 + .3
    n = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9; n *= np.sign((n[4] * G[4]).sum()); rl = np.array([p.rel(X, np.full(len(X), v)) for v in V]) - MED(p); rl[[0, -1]] = 0; rl[:, -1] = 0; G = G + n * (rl * .85)[..., None]; H = np.concatenate([G, (G[-1] - n[-1] * .035)[None]]); VV = np.r_[V, 60.]; S = n[:, -1] * .035
    for s in (1, -1): m = A3(s, 1, 1); fclot(M, H * m, p.uv(X, 0)[0], p.uv(0, VV)[1], n[4, 9] * m, (4, 9)); face(M, np.stack([G[3:, -1], G[3:, -1] - S[3:]], 1) * m, p.uv(np.array([127.3, 125.5]), 0)[0], p.uv(0, V[3:])[1], (-s, 0, 0))
    A.disc(M, 'clp', A3(0, .595, -.905), (0, 0, -1), .115, .034, 14, (.80, .02), .48); return M.finish(60)
B43 = {**two(Q, 'LamedPauldron', 'Arm', lamedpauldron, cr=72), 'ScrollHolder': (scrollholder, Q), 'HornGlasses': (hornglasses, Q), 'WoolShawl': (woolshawl, Q)}
# ---------------------------------------------------------------- Leaf 45
def breathmask():
    """hard leather over nose and mouth; the middle only rises a little over the nose"""
    M = Mesh('BreathMask', 'Head'); u = np.array([-1, -.78, -.55, -.34, -.16, 0, .16, .34, .55, .78, 1.]); v = np.array([0, .08, .28, .52, .76, .93, 1.]); k = np.abs(u); an = u * 1.52; K = [0, .16, .34, .55, .78, 1]; top = np.interp(k, K, [-.050, -.080, -.125, -.125, -.075, -.030]); low = np.interp(k, K, [-.615, -.605, -.565, -.480, -.370, -.290])
    y = top + (low - top) * v[:, None]; o = np.ones_like(y); r = .655 + .050 * np.exp(-(an / .20) ** 2) * np.exp(-((y + .16) / .13) ** 2) + .022 * np.exp(-(an / .55) ** 2) * np.exp(-((y + .36) / .14) ** 2) - 2.2 * np.clip(-.47 - y, 0, 1) ** 2 - .008 * ((v[:, None] == 0) | (v[:, None] == 1)); G = np.stack([-np.sin(an) * r, y, -np.cos(an) * r], 2); n = np.stack([-np.sin(an) * o, 0 * y, -np.cos(an) * o], 2)
    A.shell(M, 'msk', G, np.repeat((k * 71.4 + .3)[None], len(v), 0), np.repeat(v[:, None] * 41.4 + .3, len(u), 1), n, .034); t = np.linspace(1.47, 2 * np.pi - 1.47, 13); hose(M, 'drk', np.stack([np.sin(t) * .666, -.13 + .02 * np.cos(t), -np.cos(t) * .666], 1), .020, 4, sub=0)
    for s in (1, -1):          # knot in front of the ear with two loose ends
        c = A3(s * np.sin(1.40) * .700, -.13, -np.cos(1.40) * .700); lathe(M, 'drk', c, [(.055, .014), (.02, .042), (-.02, .042), (-.055, .014)], axis=(0, 1, 0), n=6); [hose(M, 'drk', [c, c + A3(s * .02, -.10, k * .035), c + A3(s * .012, -L, k * .055)], .018, 4, sub=0) for k, L in ((1, .20), (-1, .25))]
    return M.finish(60)
def tubebelt():
    """belt with five bamboo tubes in leather loops, tied with cord"""
    M = Mesh('TubeBelt', 'Torso'); yb = -.60; beltring(M, yb, .185); z = -(.5 + BO + .050); a = np.radians(np.linspace(-105, 105, 5))
    for i in range(5):
        x = .52 - i * .205; lathe(M, 'bam', A3(x, yb + (.022, -.012, .010, -.020, .016)[i], z), [(.235, .004), (.232, .066), (-.232, .066), (-.235, .004)], n=8); G = [np.stack([x + np.sin(a) * r, 0 * a + yb + y, z - np.cos(a) * r], 1) for y, r in ((.072, .062), (.060, .078), (-.060, .078), (-.072, .062))]; face(M, G, P['blt'].uv(30 + a * 5, 0)[0], P['blt'].uv(0, np.array([.5, 1.4, 11.6, 12.5]))[1], (0, 0, -1))
    k = A3(-.68, yb, -(.5 + BO + .035)); lathe(M, 'rop', k, [(.075, .02), (.03, .062), (-.03, .062), (-.075, .02)], axis=(0, 1, 0), n=6); [hose(M, 'rop', [k, k + A3(s * .035 - .01, -.13, -.028), k + A3(s * .06 - .01, -L, -.02)], .024, 4, sub=0) for s, L in ((1, .27), (-1, .33))]; return M.finish(52)
def slitguard():
    """iron plate with one narrow slit in front of the eyes, on a cloth band knotted at the back"""
    M = Mesh('SlitGuard', 'Head'); u = np.linspace(-1, 1, 9); an = u * .655; Y = np.array([.262, .254, .004, -.004]); r = np.array([.680, .690, .690, .680]); o = np.ones((4, 1)); G = np.stack([-np.sin(an) * r[:, None], np.repeat(Y[:, None], 9, 1), -np.cos(an) * r[:, None]], 2); A.shell(M, 'slt', G, np.repeat((np.abs(u) * 39.6 + .2)[None], 4, 0), np.repeat(np.array([.3, 1.3, 26.7, 27.7])[:, None], 9, 1), np.stack([-np.sin(an) * o, 0 * an * o, -np.cos(an) * o], 2), .034)
    p = P['rib']; t = np.linspace(.58, 2 * np.pi - .58, 15); ys = np.array([.262, .252, .165, .085, .0, -.010]); V = np.array([.4, 1.2, 5, 9, 12.8, 13.6]); X = np.abs(t - np.pi) * 40 + 1; rr = np.array([.640, .664, .670, .670, .664, .640]); e = np.array([p.rel(X, np.full(len(X), v)) for v in V]) - MED(p); e[[0, -1]] = 0; G = np.array([np.stack([np.sin(t) * (a + d * .8), 0 * t + y, -np.cos(t) * (a + d * .8)], 1) for y, a, d in zip(ys, rr, e)]); face(M, G, p.uv(X, 0)[0], p.uv(0, V)[1], 'c')
    pillow(M, P['kn2'], A3(0, .13, .665), (.19, .19, .10), rot_y(180), (3, 3), .5)
    for s, L in ((1, .42), (-1, .36)): A.st(M, 'tl2', [(s * .03, .10, .735), (s * .10, -.04, .76), (s * .17, -.04 - L * .5, .775), (s * .21, -.04 - L, .78)], [(s * .1, .2, 1), (s * .1, 0, 1), (s * .1, 0, 1), (s * .1, 0, 1)], [.07, .13, .16, .17], .018)
    return M.finish(56)
def reelbracer():
    """plain leather bracer on the left forearm with a wooden reel of cord on the outside"""
    M = Mesh('ReelBracerR', 'Right Arm'); ys = [-.27, -.283, -.335, -.345, -.72, -.73, -.785, -.80]; sheet(M, Half(P['brc']), .5, .5, W12, ys, limb_off([(-.27, .098), (-.283, .118), (-.335, .120), (-.345, .106), (-.72, .106), (-.73, .120), (-.785, .118), (-.80, .098)], .7), -.27, gain=.4, tuck=(1, 1), kv=36 / (.53 * 64)); c = A3(.5 + .112 + .070, -.535, 0); lathe(M, 'wnd', c, [(.105, .066), (-.105, .066)], n=10)
    for s in (1, -1): f = [(.050, .004), (.047, .084), (.0, .088), (-.003, .050)]; lathe(M, 'wod', c + A3(0, s * .105, 0), f if s > 0 else [(-a, b) for a, b in f[::-1]], n=10, v0=2 if s > 0 else 22, v1=22 if s > 0 else 2)
    return mirror(M, 'ReelBracerL', 'Left Arm').finish(56)
B45 = dict(BreathMask=(breathmask, Q), TubeBelt=(tubebelt, Q), SlitGuard=(slitguard, Q), ReelBracerL=(reelbracer, Q))
if __name__ == '__main__': run('acc4345', {Q: (2048, 2048)}, [paint_wallet, paint_leather42, paint_knee, paint_whistle] + P43 + P45, {**B43, **B45}, [])
