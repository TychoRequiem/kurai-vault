"""acc4345 2026-12-25: the separate accessories of Leaf 43 and 45 (43/45-hd-accessories.png). They are painted on the lower half of sheet a42; the upper half is painted by acc_42.py, whose models stay valid.
hd.ps1 acc_4345.py -A "paint" -Small a42      tools: acc_46.py, acc_42.py. New maps must also go on the six parts of Leaf 42."""
import acc_42 as B
from acc_42 import *
Q = 'a42'; A = B.A
# frozen: name: width, height (1/64 stud), pixels per unit at 2048
NEW = dict(lm1=(86, 46, 6), lm2=(86, 26, 6), blt=(150, 13, 6), scr=(34, 34, 8), wod=(32, 24, 6), bkp=(26, 46, 7), hrn=(64, 6, 6), rib=(128, 14, 6), shw=(128, 64, 5.4), clp=(24, 24, 7), msk=(72, 42, 7), bam=(32, 32, 8), slt=(40, 28, 8), kn2=(24, 24, 6), tl2=(16, 34, 7), brc=(128, 36, 5.2), wnd=(32, 24, 7))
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
IRON, CORD = '#565b66', '#5b4031'
# ---------------------------------------------------------------- paint
def eyelet(c, x, y, r=1.7, col='#4a3226'):
    d = np.hypot(c.x - x, c.y - y); m = sstep(r + .5, r + .2, d); c.layer(m, col, .5, tint=0, shadow=.4, sr=.8); k = sstep(r - .35, r - .75, d); c.layer(k, '#0f0d0d', -1., tint=0, shadow=0); c.D *= 1 - .3 * np.exp(-((d - r - .5) / .35) ** 2)
HX = (71, 80)          # holes for the cords along the front and back edge
def paint_lames():
    """dark iron with a leather edge; x 0 = middle of the outside, 86 = front and back edge (mirrored)"""
    for n, sd in (('lm1', 4801), ('lm2', 4802)):
        p, c = new(n, sd, False, 1.0, IRON, 0); c.M[:] = 1; w, h = c.w, c.h; c.H += .09 * c.noise(2.6, 3.4); c.C = np.clip(c.C * (1 + (.10 * c.noise(7, 9) + .05 * c.noise(1.4, 2.))[..., None]), 0, 1); c.D *= .92 + .16 * np.exp(-((c.x - 24) / 13) ** 2)
        r = np.random.default_rng(sd); [ink(c, [(x, y), (x + r.uniform(3, 9), y + r.uniform(-2, 2))], .14, .28) for x, y in zip(r.uniform(2, w - 12, 12), r.uniform(4, h - 6, 12))]
        bind(c, [(w, -4), (w, h), (-4, h)], 3.4); [eyelet(c, x, h - 7.) for x in HX]
        if n == 'lm2': [eyelet(c, x, 13.2) for x in HX]
        p.done(dirt=.13, wear=.55, pad=14, sun=.12)
P43 = [paint_lames]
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
    """three iron plates laced with leather cords; they sit on the arm, .22 clear of the neck side, so the flaps of a vest stay free"""
    a = lame(M, 'lm1', [(1.165, .10, .45, .0, 0, 1), (1.145, .10, .76, .56, 0, 14), (1.065, .125, .96, .94, 0, 23), (.90, .160, 1, 1, .01, 32), (.69, .182, 1, 1, .05, 45.6)])
    b = lame(M, 'lm2', [(.80, .122, 1, 1, 0, .4), (.62, .155, 1, 1, .02, 13), (.455, .176, 1, 1, .05, 25.6)])
    d = lame(M, 'lm2', [(.56, .118, 1, 1, 0, .4), (.38, .152, 1, 1, .02, 13), (.225, .172, 1, 1, .05, 25.6)])
    r1, r2 = [x / 85.6 * 1.28 for x in HX]
    for up, lo, yb in ((a, b, .69), (b, d, .455)):
        for s in (1, -1):
            for q1, q2 in ((r1, r2), (r2, r1)): e, f = up(s * q1, yb + .085, .010), lo(s * q2, yb - .085, .010); m = up(s * (q1 + q2) / 2, yb + .004, .026); hose(M, 'crd', [e, m, f], .022, 3, sub=0)
    k = A3(-.275, 1.075, -.36); lathe(M, 'crd', k, [(.05, .012), (.0, .052), (-.05, .012)], axis=(1, 0, 0), n=5); [hose(M, 'crd', [k, k + e], .018, 3, sub=0) for e in (A3(.02, -.15, -.17), A3(.11, -.12, -.16))]          # knot on the neck side
    q = Half(P['crd']); sheet(M, q, .5, .5, [1.72, 1.97, 2.03, 2.97, 3.03, 3.28], [.70, .62], limb_off([(.70, .125), (.62, .125)], .5), .70, gain=0, kv=.9)          # strap on the inner side
B43 = {**two(Q, 'LamedPauldron', 'Arm', lamedpauldron, cr=72)}
if __name__ == '__main__': run('acc4345', {Q: (2048, 2048)}, [paint_wallet, paint_leather42, paint_knee, paint_whistle] + P43, B43, [])
