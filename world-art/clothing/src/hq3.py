"""Kurai clothing at the detailed level, part 3: first new genin and rogue pieces. Set z 2048x1536.
ShortJacket (cropped, closed on the side with three straps), RoadStrap (chest strap with pouches), PadSleeve (quilted pad for one arm). python hq3.py [z] [geo] [glb]"""
import hq2; from hq2 import *
SETS.clear(); SETS['z'] = (int(2048 * SC), int(1536 * SC))
def paint_z():
    B = P['jacket'] = Piece('z', 0, 0, 384, 84, K6, 81, True, 2.4); c = B.c; base(c); folds.add(c, 'toA', 0, 1.0, None, 0, 84); c.ripple(.6, 5, 3); r = np.random.default_rng(12)
    for i in range(16): x = i * 24 + r.uniform(-7, 7); c.fold((x, 74), (x + r.uniform(-7, 7), r.uniform(44, 58)), bend=.1, w=3.6, amp=1.7, taper=(.45, .1))
    yoke = c.rect(-9, -4, 393, 25); c.layer(yoke, '#a2a2a2', 1.3, keep=1, shadow=.6); c.hem(yoke, 1.2, .6); c.seam([(-2, 22.4), (386, 22.4)], .5, .5, True, 1.2, True); pucker(c, 27, .7)
    for q in range(1, 3): c.seam([(-2, q * 8), (386, q * 8)], .5, .4, True, 1.0, True)
    for x0, x1 in ((88, 98), (102, 112)): trimline(c, x0, -3, x1, 90)
    for x in (54, 202, 246, 10): c.seam([(x, 25), (x, 74)], .8, .55, True, 1.3, True)
    p_ = c.rect(142, 33, 176, 60, 2); c.layer(p_, GREY, 1.7, shadow=.8, sr=2); c.hem(p_, 1.3, .7); q_ = c.poly([(140, 31), (178, 31), (178, 41), (159, 46), (140, 41)], .4); c.layer(q_, '#b0b0b0', 1.6, shadow=.75); c.hem(q_, 1.3, .7)
    trimline(c, -9, 74, 393, 90, '#6a6a6a'); [c.fold((x, 75), (x, 84), w=1.0, amp=.8) for x in range(2, 384, 5)]; c.seam([(-2, 75.4), (386, 75.4)], .5, .5, True, 0); B.done(weave=.05, dirt=.15, wear=.9, sun=.2, shade=lerp(1.10, .84, c.y / c.h))
    L = P['collar'] = Piece('z', 0, 880, 200, 27, K6, 82, smooth=1.8); c = L.c; base(c, '#a2a2a2')
    for a, b in ((4, 12), (12, 20), (20, 28)): f = np.clip((c.y - a) / (b - a), 0, 1); c.H += 2.0 * np.sin(np.pi * f) ** .6 * (c.y >= a) * (c.y < b)
    [c.seam([(0, y), (200, y)], .6, .5, True, 1.2, True) for y in (12, 20)]; trimline(c, -3, -3, 210, 4.6); L.done(weave=.045, dirt=.08, sun=.2)
    I = P['collarin'] = Piece('z', 0, 1040, 200, 20, K6, 83, smooth=2); c = I.c; base(c, '#7a7a7a'); c.ripple(.9, 3, 5); I.done(weave=.04, dirt=0, shade=lerp(1., .6, c.y / c.h))
    J = P['should'] = Piece('z', 1460, 580, 42, 60, K6, 84, smooth=2); c = J.c; base(c, '#a2a2a2'); c.ripple(.7, 5, 4); [c.seam([(x, -2), (x, 62)], .6, .5, True, 1.4, True) for x in (14, 28)]; J.done(weave=.05, dirt=.05, sun=.15)
    S = P['road'] = Piece('z', 0, 470, 384, 17, K6, 85, True, 1.1); c = S.c; leather(c, LEA); [c.seam([(-2, y), (386, y)], .5, .5, True, 0) for y in (2.2, 14.8)]; c.D *= 1 - .3 * (np.minimum(c.y, 17 - c.y) < 1.2)
    buckle2d(c, 90, 8.5, 15, 15); [c.layer(c.rect(x - 1, 7.4, x + 1, 9.6, .8), DARK, -.7, tint=0) for x in range(102, 126, 7)]; m = c.rect(97, -2, 102, 20); c.layer(m, LEAD, 1.2, tint=0); S.done(grain=.14, dirt=.25, wear=1.)
    A = P['pad'] = Piece('z', 0, 580, 256, 52, K6, 86, True, 2.0); c = A.c; base(c)
    for a, b in ((-2, 12), (12, 25), (25, 38)): f = np.clip((c.y - a) / (b - a), 0, 1); c.H += 3.2 * np.sin(np.pi * f) ** .6 * (c.y >= a) * (c.y < b)
    for y in (12, 25, 38): c.D *= 1 - .55 * np.exp(-((c.y - y) / 1.8) ** 2); c.seam([(-2, y), (258, y)], .8, .55, True, 1.5, True); pucker(c, y, .6)
    m = c.rect(-9, 38.6, 265, 47); c.layer(m, LEA, 1.6, tint=0, shadow=.7); c.hem(m, 1.2, .6); [buckle2d(c, x, 42.8, 11, 10) for x in (32, 160)]; trimline(c, -9, 47.4, 265, 56); A.done(weave=.05, dirt=.3, wear=1., sun=.2, shade=lerp(1.1, .84, c.y / c.h))
    K = P['clasp'] = Piece('z', 1100, 880, 30, 9, 8, 87, smooth=1.); c = K.c; leather(c, LEA); [c.seam([(0, y), (30, y)], .4, .5, True, 0) for y in (1.6, 7.4)]; buckle2d(c, 15, 4.5, 9, 8.4); [rivet2d(c, x, 4.5, 1.2) for x in (4, 26)]; K.done(grain=.12)
    pk = P['pocket']; pk('sack', 1100, 980, 24, 26, 88, LEA, 0, 2, True, 'z'); pk('small', 1560, 980, 15, 18, 89, LEAD, 0, 1, True, 'z')
def jacket():
    M = hq2.shell('ShortJacket', 'jacket', (1.40, 1.62), (1.30, 1.10, .575, .72, 150), [0, 5, 12, 22, 24.5, 33, 44, 56, 66, 73, 75, 83.5], 1.35); return M
def jacket_():
    fin = Mesh.finish; Mesh.finish = lambda s, *a: s
    try: M = jacket()
    finally: Mesh.finish = fin
    for y in (.50, .20, -.08): pillow(M, P['clasp'], A3(.49, y, -.602), (.44, .125, .055), rot_z(-3), (5, 3), 1.)
    return M.finish(56)
def road():
    M = Mesh('RoadStrap', 'Torso'); p = P['road']; o = .040; X0, Y0, X1, Y1 = .62, 1.0, -1.0, -.46; Q, Nn = [], []
    def put(q, n): Q.append(A3(*q)); Nn.append(A3(*n) / np.linalg.norm(n))
    for f in np.linspace(.03, .97, 9): put((lerp(X0, X1, f), lerp(Y0, Y1, f), -.5 - o - .040 * np.sin(np.pi * f)), (0, 0, -1))
    put((X1 - o * .7, Y1 - .05, -.5 - o * .5), (-1, 0, -1)); put((X1 - o, Y1 - .07, -.25), (-1, 0, 0)); put((X1 - o, Y1 - .07, .25), (-1, 0, 0)); put((X1 - o * .7, Y1 - .05, .5 + o * .5), (-1, 0, 1))
    for f in np.linspace(.97, .03, 9): put((lerp(X0, X1, f), lerp(Y0, Y1, f), .5 + o + .030 * np.sin(np.pi * f)), (0, 0, 1))
    put((X0 + .03, Y0 + o * .5, .5 + o * .3), (0, 1, 1)); put((X0 + .05, Y0 + o * .8, .25), (0, 1, 0)); put((X0 + .05, Y0 + o * .8, -.25), (0, 1, 0)); put((X0 + .03, Y0 + o * .5, -.5 - o * .3), (0, 1, -1))
    Q, Nn = np.array(Q), np.array(Nn); T = np.roll(Q, -1, 0) - np.roll(Q, 1, 0); T /= np.linalg.norm(T, axis=1, keepdims=True); Wd = np.cross(Nn, T); Wd /= np.linalg.norm(Wd, axis=1, keepdims=True)
    Q, Nn, Wd = (np.vstack([a, a[:1]]) for a in (Q, Nn, Wd)); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; u = L / L[-1] * 384; h = .135; G = []
    for v, w_, d in ((.3, -h, -.05), (1.2, -h, 0), (4, -h * .6, .022), (8.5, 0, .026), (13, h * .6, .022), (15.8, h, 0), (16.7, h, -.05)): G.append(Q + Wd * w_ + Nn * (d + p.rel(u, np.full(len(u), v))[:, None] * .5))
    M.grid(G, p.uv(u, 0)[0], p.uv(0, np.array([.3, 1.2, 4, 8.5, 13, 15.8, 16.7]))[1], flip=FLIP)
    a = np.degrees(np.arctan2(Y0 - Y1, X0 - X1)); P_ = lambda f, z: A3(lerp(X0, X1, f), lerp(Y0, Y1, f), z)
    pocketed(M, 'small', P_(.34, -.600), (.26, .30, .12), rot_z(a), nb=(4, 4)); pocketed(M, 'small', P_(.52, -.600), (.26, .30, .12), rot_z(a), nb=(4, 4)); return M.finish(50)
FLIP = True
def pad():
    M = Mesh('PadSleeve', 'Arm'); g = P['pad']; G = skin(M, g, .5, .5, LT, [1.0 - y / U for y in (.6, 3, 8, 12, 15, 21, 25, 28, 34, 38, 40, 46, 48, 51.5)], 1.0, lambda t, y: rnd(t, np.interp((1 - y) * U, [0, 6, 20, 38, 52], [.045, .085, .100, .080, .070]), .5), 1.0, .014, (0, 1), arc=.04, mid=MED(g)); ring = G[0]
    cap = [ring, ring * [.93, 1, .93] + [0, .03, 0], ring * [.62, 1, .62] + [0, .05, 0], ring * [.02, 1, .02] + [0, .054, 0]]; M.grid(cap[::-1], g.uv(LT * U, 0)[0], g.uv(0, np.array([11, 8, 4, .6]))[1]); return M.finish(66)
B3 = dict(ShortJacket=jacket_, RoadStrap=road, PadSleeve=pad)
if __name__ == '__main__':
    geo = 'geo' in sys.argv; hq.PAINT.clear(); hq.PAINT.update(v=False, x=False, y=False, z=not geo)
    for k in 'vxy': ST[k] = Set(k, 8, 8)
    ST['z'] = Set('z', *SETS['z']); ST['z'].load() if geo else None
    hq.paint_vest(); hq2.paint_x(); hq2.paint_y(); keep = {k: P[k] for k in ('scarf', 'hang', 'knot', 'wrap', 'sleeve')}; paint_z(); None if geo else ST['z'].save(); ms = {n: f() for n, f in B3.items()}; print({k: len(m.F) for k, m in ms.items()}, flush=True)
    from preview import render, body, head_mesh; sk = A3(.80, .62, .49); im = Image.new('RGB', (1800, 620)); W = dict(fighter_leaf=dict(ShortJacket='#7d8a6c'), wanderer=dict(RoadStrap='#ffffff', PadSleeve='#8f7a62'))
    for i, (o, w) in enumerate(W.items()):
        S, PT = (np.asarray(Image.open(f'{R}/templates/{o}_{q}.png').convert('RGBA')) for q in ('shirt', 'pants')); q = body(S, PT, sk) + head_mesh(sk); t = []
        for n, col in w.items(): m = ms[n]; tx = np.dstack([ST['z'].view(col), np.ones(ST['z'].T.shape)]); v, N, uv, f, _, l = m.preview(tx); t.append((v, N, uv, f, tx, 'Right Arm' if l == 'Arm' else l))
        for j, a in enumerate((-25, 25, 200)): im.paste(render(q, yaw=a, pitch=5, size=(300, 620), tris=t), (i * 900 + j * 300, 0))
    im.save(R + '/checks/hq3.jpg', quality=92)
    if 'glb' in sys.argv:
        glb(list(ms.values()), f'{R}/models/hq_z.glb', atlas=np.array(SETS['z'], float)); import json; json.dump({x: dict(center=m.center.tolist(), size=(m.hi - m.lo).tolist(), limb=m.limb, set='z', tris=len(m.F)) for x, m in ms.items()}, open(R + '/models/hq3_parts.json', 'w'))