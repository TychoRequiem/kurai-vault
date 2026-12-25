"""acc47 2026-12-25: the separate accessories of Leaf 47 (47-hd-accessories.png) on the free part of sheet s47, plus the trousers of 47 with darker tops of the thighs that take the light of the leg.
hd.ps1 acc_47.py -A "paint" -Small s47      tools: acc_46.py, leaf_47hd.py. New maps go on WorkHip and WorkLegR/L too.
Bar: CLOTHING-STANDARD.md. Neckerchief, WorkBelt with WorkPouchR/L (pouches sit on the LEGS, so no leg swings through them), LineReel, WorkGloveR/L."""
import acc_46 as A
from acc_46 import *
import leaf_47hd as L
Q = A.Q = 's47'; SETS.clear(); Y0 = 830
A.SPEC = SPEC = dict(leg=(40, 40, 6), ker=(128, 40, 6.4), ktl=(26, 40, 7), kkn=(24, 24, 6), blt=(150, 12, 6), pou=(52, 36, 8), pin=(20, 20, 5), irn=(32, 8, 6), riv=(20, 20, 5), wod=(64, 26, 8), thr=(32, 24, 7), crd=(96, 8, 6), glv=(128, 32, 6.4), cuf=(128, 18, 6.4), lac=(64, 6, 6))
def shelves(spec, y0, m=16):
    at, rows, top = {}, [], y0
    for n, (w, h, k) in sorted(spec.items(), key=lambda q: (-q[1][1] * q[1][2], q[0])):
        a, b = int(w * k) + 2 * m, int(h * k) + 2 * m; r = next((r for r in rows if r[0] + a <= 2048), None)
        if r is None: r = [0, top, b]; rows.append(r); top += b
        at[n] = (r[0] + m, r[1] + m); r[0] += a
    print('sheet used to y', top); assert top <= 2048, top
    return at
A.AT = shelves(SPEC, Y0)
LACE, NAVY = '#3a2d26', '#3c4766'
def calm(c, a=.8): c.ripple(.20 * a, 9, 10); c.H += .025 * c.noise(1.1, 1.3); c.C = np.clip(c.C * (1 + (.030 * c.noise(9, 10))[..., None]), 0, 1)
def lea(p, a, b): cel(p.c, .30); p.done(weave=0, dirt=.05, wear=.35, sun=.16, relief=1.5, rough=.60, pad=14, shade=lerp(a, b, p.c.y / p.c.h))
# ---------------------------------------------------------------- paint
def paint_leg():
    p, c = new('leg', 4760, False, 2.4, '#dedede'); c.ripple(.2, 9, 9); fine(p, .98, .98, celshade=.1)
def paint_ker():
    """x 0 = middle of the back, 128 = knot; y 0 = neck, 40 = hem"""
    p, c = new('ker', 4761, False, 2.3); c.ripple(.28, 8, 12); w, h = c.w, c.h
    for x, y, b, a in ((70, 7, .05, 1.5), (52, 17, .06, 1.7), (74, 26, .02, 1.4), (96, 33, -.03, 1.1)): c.fold((127, 20 + (y - 20) * .25), (x, y), bend=b, w=2.0, amp=a, taper=(.30, .03))
    crease(c, -4, 14, 34, 18, 1.2, 2.4, .06); crease(c, 6, 27, 40, 24, 1.1, 2.4, -.05); stitches(c, [(-2, 36.6), (130, 36.6)], (0,)); fine(p, 1.04, .94, celshade=.22)
    p, c = new('ktl', 4762, False, 1.5); [c.fold((13 + q * .3, 0), (13 + q, 34), w=2.0, amp=1.3, taper=(.4, .1)) for q in (-6, 5)]; stitches(c, [(2, 2), (2, 38), (24, 38), (24, 2)], (0,)); fine(p, .97, 1.04, celshade=.18)
    p, c = new('kkn', 4763, False, 1.3); c.H += 1.6 * np.sin(np.pi * S01(c.x / 24)) + .8 * np.sin(np.pi * S01(c.y / 24)); [c.fold((q, 0), (12 + (q - 12) * .5, 24), w=1.5, amp=.9, taper=(.2, .2)) for q in (6, 13, 19)]; fine(p, 1.05, .92, celshade=.12)
def paint_belt():
    p, c = new('blt', 4764, False, 1.1, HIDE); calm(c, .7); c.H += .8 * np.sin(np.pi * S01(c.y / 12)) ** .5; [stitches(c, [(-2, y), (152, y)], (0,), 2.6, 1.4, .4) for y in (1.8, 10.2)]; lea(p, 1.04, .95)
    # pouch: x 0 = middle of the back, 52 = middle of the front (mirrored); y 0 = open edge
    p, c = new('pou', 4765, False, 1.6, HIDE); calm(c, 1.1); w, h = c.w, c.h; m = c.rect(-9, -3, 60, 4.2); c.layer(m, '#dcd6d0', .9, keep=.5, shadow=.55); c.hem(m, .9, .6); stitches(c, [(-2, 2.5), (54, 2.5)], (0,)); seamline(c, [(33.5, 4), (33.5, h + 2)], (1.6,), .5, .7, .4); stitches(c, [(33.5, h - 2.2), (54, h - 2.2)], (0,)); crease(c, 38, 26, 49, 20, .8, 2.); lea(p, 1.05, .90)
    p, c = new('pin', 4766, False, 1., '#4a4644'); clean(p, .9, .6, dirt=.1, rough=.9, pad=14)
    p, c = new('irn', 4767, True, .8, '#5d6165', 0); c.M[:] = 1; c.H += .05 * c.noise(.8, 2.4); p.done(dirt=.06, wear=.3, pad=14)
    p, c = new('riv', 4768, False, 1., '#8c8f8a', 0); c.M[:] = 1; c.H += .05 * c.noise(.8, 2.4); p.done(dirt=.08, wear=.3, pad=12)
def paint_reel():
    p, c = new('wod', 4769, True, .8, '#6a5440', 0); g = c.noise(.55, 9); c.H += .09 * g; c.C = np.clip(c.C * (1 + (.09 * c.noise(.7, 10) + .03 * g)[..., None]), 0, 1); clean(p, 1.05, .94, dirt=.06, rough=.62, pad=14, weave=0)
    p, c = new('thr', 4770, True, .9, '#c9c3b5', 0); q = (c.y / 2.6 + c.x / 32) % 1; c.H += 1.3 * np.sin(np.pi * q) ** .6; c.D *= 1 - .42 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); p.done(weave=.03, dirt=.05, wear=.3, pad=14)
    p, c = new('crd', 4771, True, 1.0); q = (c.x / 4.8 + c.y / 8) % 1; c.H += 1.5 * np.sin(np.pi * q) ** .6; c.D *= 1 - .45 * np.exp(-(np.minimum(q, 1 - q) / .11) ** 2); p.done(weave=.03, dirt=.05, wear=.4, pad=14)
def paint_glove():
    """x 128 = middle of the outside (back of the hand), 64 = front and back, 0 = palm; y 0 = wrist, 32 = open finger edge"""
    p, c = new('glv', 4772, False, 1.9, HIDE); calm(c, 1.1); w, h = c.w, c.h
    for x, y1 in ((112, 10), (127.7, 9), (96, 11), (.3, 10), (16, 10), (32, 12)): c.H -= 1.3 * np.exp(-((c.x - x) / .8) ** 2) * sstep(y1, y1 + 8, c.y); c.D *= 1 - .58 * np.exp(-((c.x - x) / .75) ** 2) * sstep(y1, y1 + 8, c.y)          # between the fingers
    for x0, x1 in ((118, 113), (104, 100), (74, 71), (52, 55), (90, 88)): c.fold((x0, -1), (x1, 11), w=2.0, amp=1.1, taper=(.45, .05))          # gathers at the wrist
    seamline(c, [(64, 0), (64, 34)], (1.6,), .5, .6, .35); stitches(c, [(-2, h - 2.4), (130, h - 2.4)], (0,)); ink(c, [(-2, h - 4.0), (130, h - 4.0)], .35, .25); lea(p, 1.03, .95)
    p, c = new('cuf', 4773, False, 1.4, HIDE); calm(c, 1.); w, h = c.w, c.h; [stitches(c, [(-2, y), (119, y)], (0,)) for y in (2.2, 15.8)]; stitches(c, [(119, 2.2), (119, 15.8)], (0,))
    m = c.rect(123.4, -3, 140, 22); c.layer(m, '#6a645f', -1.2, tint=1, shadow=0); c.D *= 1 - .35 * np.exp(-((c.x - 123.2) / .7) ** 2); crease(c, 96, 13, 78, 10, .7, 1.8); lea(p, 1.05, .94)
    p, c = new('lac', 4774, True, .8, LACE, 0); c.H += 1.2 * np.sin(np.pi * S01(c.y / 6)); lea(p, 1.05, .95)
# ---------------------------------------------------------------- mesh
def neckerchief():
    """linen cloth, folded, round the neck; knotted in front with two short points"""
    from scipy.interpolate import PchipInterpolator as Pc
    KS = [0, .25, .42, .58, .67, .77, 1]
    R_ = [(1, [(0, 1.15, .715), (.52, 1.14, .555), (.72, 1.12, .20), (.70, 1.07, -.28), (.585, 1.10, -.50), (.42, .89, -.655), (.03, .60, -.78)]), (4, [(0, 1.28, .775), (.56, 1.26, .605), (.80, 1.22, .20), (.78, 1.19, -.34), (.655, 1.19, -.56), (.47, .98, -.725), (.03, .64, -.835)]),
          (11, [(0, 1.27, .845), (.615, 1.25, .665), (.875, 1.20, .20), (.85, 1.20, -.41), (.72, 1.16, -.64), (.53, .94, -.805), (.04, .61, -.885)]), (20, [(0, 1.15, .845), (.655, 1.15, .70), (.93, 1.12, .23), (.90, 1.17, -.49), (.775, 1.09, -.70), (.585, .85, -.845), (.045, .56, -.90)]),
          (30, [(0, 1.01, .80), (.66, 1.04, .715), (.945, 1.10, .29), (.915, 1.14, -.565), (.79, 1.02, -.745), (.60, .73, -.855), (.05, .51, -.885)]), (38.5, [(0, .90, .765), (.62, .96, .73), (.93, 1.08, .33), (.895, 1.11, -.60), (.765, .96, -.755), (.58, .645, -.835), (.055, .475, -.86)])]
    M = Mesh('Neckerchief', 'Torso'); p = P['ker']; u = np.array([0, .12, .24, .34, .43, .52, .62, .72, .82, .92, 1.]); G = np.array([Pc(KS, np.array(k))(u) for _, k in R_]); V = np.array([v for v, _ in R_]); X = u * 127.4 + .3
    n = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9; n *= np.sign((n[3] * G[3]).sum()); rl = np.array([p.rel(X, np.full(len(X), v)) for v in V]) - MED(p); rl[[0, -1]] = 0; G = G + n * (rl * .9)[..., None]; H = np.concatenate([G, (G[-1] - n[-1] * .035)[None]]); VV = np.r_[V, 37.]
    for s in (1, -1):
        m = A3(s, 1, 1); i, j = 3, 7; K = H * m; g = np.cross(K[i, j] - K[i, j - 1], K[i, j] - K[i - 1, j]); M.grid(K, p.uv(X, 0)[0], p.uv(0, VV)[1], flip=bool(g @ (n[3, 7] * m) > 0) != vg.FL)
        T = 1 if s > 0 else .88; A.st(M, 'ktl', [(s * .02, .53, -.915), (s * .10, .42, -.945), (s * .20, .42 - .20 * T, -.945), (s * .29, .42 - .40 * T, -.925)], [(0, .2, -1), (s * .1, .1, -1), (s * .1, 0, -1), (s * .1, 0, -1)], [.09, .20, .23, .05], .022)
    pillow(M, P['kkn'], A3(0, .555, -.845), (.20, .215, .125), E3, (3, 3), .5, edge=.7); return M.finish(60)
YB, HB, BO = -.468, .185, .150          # belt: just under the hem of the work jacket, over the linen line
def workbelt():
    M = Mesh('WorkBelt', 'Torso'); p = P['blt']; T = [2.115, 2.5, 2.97, 3.03, 3.97, 4.03, 4.65, 5.35, 5.97, 6.03, 6.97, 7.03, 7.5, 7.885]; e = .018
    uf = lambda t: np.abs((np.asarray(t, float) * 64 / 148 + 1) % 2 - 1) * 148 + 1
    sheet(M, p, 1, .5, T, [YB + HB / 2, YB + HB / 2 - e, YB - HB / 2 + e, YB - HB / 2], lambda t, yy: BO + .052 * np.sin(np.pi * np.clip(np.asarray(t, float) - 4, 0, 2) / 2) ** .6 - .020 * (abs(np.mean(yy) - YB) > HB * .45), YB + HB / 2, gain=.3, tuck=(1, 1), ends=(1, 1), kv=12 / (HB * 64), uf=uf)
    z = -(.5 + BO); c = A3(0, YB, z - .030); A.ring3(M, 'irn', c, (1, 0, 0), (0, 1, 0), .122, .122, .029, 12, 4)
    for s in (1, -1):
        A.st(M, 'blt', [(s * .225, YB, z - .004), (s * .150, YB, z - .034), (s * .110, YB, z - .066), (s * .082, YB, z - .036), (s * .105, YB, z + .004)], [(0, 0, -1), (s * .3, 0, -1), (0, 0, -1), (-s, 0, 0), (0, 0, 1)], [.135, .125, .105, .105, .105], .014, ends=False)          # loop round the ring
        rivet(M, (s * .195, YB, z - .022), (0, 0, -1), .026, .016, 'riv')
        A.st(M, 'blt', [(s * .43, YB + a, z - b) for a, b in ((HB / 2 + .016, -.07), (HB / 2 + .014, .012), (-HB / 2 - .014, .012), (-HB / 2 - .016, -.07))], [(0, 1, 0), (0, .3, -1), (0, -.3, -1), (0, -1, 0)], .085, .016, ends=False)
        x = 1 + BO; A.st(M, 'blt', [(s * (x - .07), YB + HB / 2 + .014, 0), (s * (x + .012), YB + HB / 2 + .012, 0), (s * (x + .012), YB - HB / 2 - .01, 0), (s * (x - .025), -.74, 0), (s * 1.105, -.97, 0)], [(0, 1, 0), (s, .4, 0), (s, 0, 0), (s, 0, 0), (s, 0, 0)], .17, .018, ends=False)          # strap down to the hip joint
    return M.finish(50)
def workpouch(M):
    """open pouch on the outside of the thigh, below the hand. Sits on the leg; its tongue meets the strap of the belt at the hip joint"""
    W, D, x0, yt, yb = .31, .255, .600, .895, .355; h = [(0, 0), (W * .85, 0), (W, .045), (W, D - .05), (W * .84, D), (0, D)]; lp = np.array(h + [(-a, b) for a, b in h[-2::-1]]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(h), axis=0).T))]; s = s / s[-1] * 51.4 + .3; X = np.r_[s, s[-2::-1]]; p = P['pou']
    def row(y, kz, kd, inn=0.): m = np.array([0, D / 2]); q = lp - m; q = q * [kz, kd] if not inn else q * [(W - inn) / W, (D / 2 - inn) / (D / 2)]; q = q + m; return np.stack([x0 + q[:, 1], 0 * X + y, q[:, 0]], 1)
    v = lambda y: .3 + (yt - y) / (yt - yb) * 35.2; ys = [yt, yt - .055, .56, .375]; G = [row(ys[0], 1.03, 1.06), row(ys[1], 1.0, 1.0), row(ys[2], .97, 1.10), row(ys[3], .87, .93)]; G = [np.c_[np.maximum(g[:, 0], x0 - .005), g[:, 1:]] for g in G]
    G = np.array(G); c = A3(x0 + D / 2, 0, 0); i = 8; g = np.cross(G[2, i] - G[2, i - 1], G[2, i] - G[1, i]); M.grid(G, p.uv(X, 0)[0], p.uv(0, np.array([v(y) for y in ys]))[1], flip=bool(g @ ((G[2, i] - c) * [1, 0, 1]) > 0) != vg.FL)
    b = np.array([G[-1], np.repeat((c + [0, yb, 0])[None], len(X), 0)]); face(M, b, p.uv(np.stack([X, X]), 0)[0], p.uv(0, np.array([34.5, 30.]))[1], (0, -1, 0))
    r = row(yt, 1.0, 1.0, .024); face(M, np.array([G[0], r]), p.uv(X, 0)[0], p.uv(0, np.array([.4, 1.6]))[1], (0, 1, 0)); q = P['pin']; d = row(yt - .20, 1, 1, .034); K = np.array([r, d]); g = np.cross(K[1, i] - K[1, i - 1], K[1, i] - K[0, i]); u = q.uv(np.linspace(2, 18, len(X)), 0)[0]
    M.grid(K, u, q.uv(0, np.array([1., 15.]))[1], flip=bool(g @ ((K[1, i] - c) * [1, 0, 1]) < 0) != vg.FL); face(M, np.array([d, np.repeat((d.mean(0))[None], len(X), 0)]), u, q.uv(0, np.array([15., 19.]))[1], (0, 1, 0))
    A.st(M, 'blt', [(x0 + .012, .80, 0), (x0 + .012, .92, 0), (x0 + .010, 1.035, 0)], [(1, 0, 0)] * 3, [.20, .19, .17], .02)
YC = -.605
def linereel():
    """wooden shuttle with thread on a dark cord round the hips; hangs behind the right hip, high enough for the leg that swings back"""
    M = Mesh('LineReel', 'Torso'); o = .180; T = np.array([.07, .5, .93, 1.07, 1.7, 2.3, 2.93, 3.07, 3.5, 3.93, 4.07, 4.7, 5.3, 5.93, 6.07]); x, z = outline(T, 1, .5, o); cs = .045 * (np.abs(T % 1 - .5) > .4) * np.isin(np.round(T, 2), [.07, .93, 1.07, 2.93, 3.07, 3.93, 4.07, 5.93, 6.07]); hose(M, 'crd', np.stack([x - np.sign(x) * cs, 0 * x + YC, z - np.sign(z) * cs], 1), .024, 5, sub=0)
    k = A3(.52, YC, .5 + o + .014); lathe(M, 'crd', k, [(.062, .018), (.030, .050), (-.030, .050), (-.062, .018)], axis=(1, 0, 0), n=6)
    R = rot_y(180) @ rot_z(9); c = k + A3(0, -.375, .100); n = 12; a = np.linspace(0, 2 * np.pi, n + 1); prof = lambda w, h: np.stack([np.sign(np.sin(a)) * np.abs(np.sin(a)) ** 1.25 * w, np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .80 * h], 1); O, B_, I = prof(.165, .315), prof(.150, .297), prof(.103, .205); D = .070
    L3 = lambda q, z_: np.array([c + R @ A3(u, v, z_) for u, v in q]); p = P['wod']; X = p.uv(a / 2 / np.pi * 64, 0)[0]; rows = [L3(I, D * .6), L3(B_, D), L3(O, D * .7), L3(O, -D * .7), L3(B_, -D), L3(I, -D), L3(I, D * .6)]; f = R @ A3(0, 0, -1)
    Y = p.uv(0, np.array([1, 6, 8, 15, 17, 22, 25.5]))[1]
    for i, j, w in ((0, 3, None), (3, 6, f)):          # rounded frame: back, rim and front
        K = np.array(rows[i:j]); m = K.shape[0] // 2; e = K[m, 3] - c; e = (e - f * (e @ f)) if i == 0 else f; g = np.cross(K[m, 3] - K[m, 2], K[m, 3] - K[m - 1, 3]); M.grid(K, X, Y[i:j], flip=bool(g @ e > 0) != vg.FL)
    for i, j, kind in ((2, 4, 'rim'), (5, 7, 'in')):
        K = np.array(rows[i:j]); e = K[0, 3] - c; e = (e - f * (e @ f)) * (1 if kind == 'rim' else -1); g = np.cross(K[1, 3] - K[1, 2], K[1, 3] - K[0, 3]); M.grid(K, X, Y[i:j], flip=bool(g @ e > 0) != vg.FL)
    up = R @ A3(0, 1, 0); lathe(M, 'thr', c, [(.185, .014), (.150, .058), (.06, .092), (-.06, .092), (-.150, .058), (-.185, .014)], axis=up, n=8); sd = R @ A3(1, 0, 0); lathe(M, 'wod', c + sd * .190, [(.050, .004), (.048, .028), (-.045, .028)], axis=sd, n=6, v0=2, v1=10)
    t = c + up * .285; [hose(M, 'crd', [k + A3(s * .018, .0, .02), t + A3(s * .022, .015, .070), t + A3(s * .012, -.055, .055)], .015, 4, sub=0) for s in (1, -1)]; hose(M, 'crd', [k, k + A3(-.055, -.07, .035), k + A3(-.075, -.19, .03)], .016, 4, sub=0); return M.finish(50)
def workglove(M):
    """fingerless glove: hand part to just above the fingertips, wide cuff laced on the outside"""
    q, u = Half(P['glv']), Half(P['cuf']); T = [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02]
    sheet(M, q, .5, .5, T, [-.60, -.70, -.82, -.935, -.950], limb_off([(-.60, .070), (-.70, .092), (-.82, .092), (-.935, .078), (-.95, .062)], .7), -.60, gain=.45, tuck=(0, 1), kv=31.5 / (.35 * 64))
    sheet(M, u, .5, .5, T, [-.425, -.438, -.60, -.655, -.665], limb_off([(-.425, .100), (-.438, .118), (-.60, .104), (-.655, .108), (-.665, .092)], .7), -.425, gain=.35, tuck=(1, 1), kv=18 / (.24 * 64))
    x = .5 + .118
    for y in (-.475, -.545, -.615): A.st(M, 'lac', [(x - .012, y + .012, -.075), (x + .012, y, 0), (x - .012, y - .012, .075)], [(1, 0, -.3), (1, 0, 0), (1, 0, .3)], .030, .012, ends=False)
    for s, l in ((1, .13), (-1, .16)): hose(M, 'lac', [(x + .004, -.622, 0), (x + .020, -.665, s * .045), (x + .006, -.64 - l, s * .050)], .013, 4, sub=0)
# ---------------------------------------------------------------- trousers: tops of the thighs
def lit(f):
    """the flat top of the leg takes the light of the side below it, so it does not show as a pale strip when you look on it in a step"""
    def g():
        M = f(); t = (M.V[:, 1] > .998) & (M.N[:, 1] > .25); v = M.V[t] - [0, 0, 0]; k = np.maximum(np.abs(v[:, 0]), np.abs(v[:, 2])); w = np.clip((k - .05) / .30, 0, 1); d = np.stack([np.sign(v[:, 0]) * np.abs(v[:, 0]) ** 6, 0 * k, np.sign(v[:, 2]) * np.abs(v[:, 2]) ** 6], 1); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-12; N = d * w[:, None] + A3(0, 1, 0) * (.12 + .88 * (1 - w))[:, None]; M.N[t] = N / np.linalg.norm(N, axis=1, keepdims=True); return M
    return g
def workleg(M):
    keep = P['lin']; P['lin'] = P['leg']
    try: L.workleg(M)
    finally: P['lin'] = keep
BL = {n: (lit(f), s) for n, (f, s) in two(Q, 'WorkLeg', 'Leg', workleg).items()}
BA = dict(Neckerchief=(neckerchief, Q), WorkBelt=(workbelt, Q), **two(Q, 'WorkPouch', 'Leg', workpouch, cr=50), LineReel=(linereel, Q), **two(Q, 'WorkGlove', 'Arm', workglove, cr=60))
if __name__ == '__main__': run('acc47', {Q: (2048, 2048)}, [L.paint_s47, paint_leg, paint_ker, paint_belt, paint_reel, paint_glove], {'WorkHip': (L.workhip, Q), **BL, **BA}, [])
