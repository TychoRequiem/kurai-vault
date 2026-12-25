"""Kurai clothing at the detailed level, part 5: civilians. Set r (short coat with trim, wide robe sleeve, leather apron, head tie, plain sandals) and the waist headband (on set f, already painted).
python hq5.py [r] [geo] [glb]"""
import hq4; from hq4 import *
F_ = Image.open(R + '/models/hq_f_color_game.png').size
SETS.clear(); SETS.update(r=(int(2048 * SC), int(2048 * SC)), f=(int(F_[0] * SC), int(F_[1] * SC)))
CRM = '#c9bfa6'
def paint_r():
    B = P['happi'] = Piece('r', 0, 0, 384, 100, K6, 131, True, 2.6); c = B.c; base(c); folds.add(c, 'toA', 0, 1.4, None, 0, 100); c.ripple(.7, 7, 3); hemfolds(c, 92, 44, 16, 131); [c.seam([(x, 0), (x, 100)], .7, .5, True, 1.3, True) for x in (32, 224, 320)]
    for x0, x1 in ((95, 111), (145, 161)): m = c.rect(x0, -3, x1, 104); c.layer(m, CRM, 1.8, tint=0, shadow=.8); c.hem(m, 1.4, .8); [c.seam([(x0 + q, 0), (x0 + q, 100)], .4, .4, True, 0) for q in (3, 13)]
    m = c.rect(-9, 90, 393, 104); c.layer(m, CRM, 1.6, tint=0, shadow=.7); c.hem(m, 1.4, .8); [c.seam([(-2, y), (386, y)], .4, .4, True, 0) for y in (92, 98)]; B.done(weave=.055, dirt=.25, wear=.9, sun=.2, shade=lerp(1.1, .86, c.y / c.h))
    L = P['ksl'] = Piece('r', 0, 536, 256, 92, K6, 132, True, 2.8); c = L.c; base(c); c.ripple(.8, 9, 4); r = np.random.default_rng(3); [c.fold((i * 21 + r.uniform(-5, 5), 88), (i * 21 + r.uniform(-9, 9), r.uniform(4, 46)), bend=.08, w=5, amp=2.4, taper=(.45, .1)) for i in range(12)]; [c.fold((x, 6), (x + r.uniform(-16, 16), 26), bend=.2, w=3.4, amp=1.4) for x in (70, 95, 200, 228)]
    [c.seam([(x, 0), (x, 92)], .7, .5, True, 1.3, True) for x in (32, 160)]; m = c.rect(-9, 81, 265, 96); c.layer(m, D2, 1.6, shadow=.7); c.hem(m, 1.4, .8); [c.seam([(-2, y), (258, y)], .4, .4, True, 0) for y in (83, 87)]; L.done(weave=.055, dirt=.15, wear=.8, sun=.2, shade=lerp(1.1, .84, c.y / c.h))
    LB, LD = '#6e4a30', '#4c3324'
    B = P['bibL'] = Piece('r', 1370, 536, 84, 108, K6, 133, smooth=2.2); c = B.c; leather(c, LB); c.H += .5 * c.noise(9, 11); hemfolds(c, 108, 30, 5, 9, 1.2, 6); m = c.rect(18, 56, 66, 88, 2.4); c.layer(m, '#7a5336', 1.6, tint=0, shadow=.8); c.hem(m, 1.3, .7); c.seam([(42, 58), (42, 88)], .6, .5, True, 0); [rivet2d(c, x, y, 1.6, '#a98d5c') for x in (20.5, 63.5) for y in (59, 85)]
    for q in ((-3, -3, 4, 112), (80, -3, 88, 112), (-3, -3, 88, 7)): m = c.rect(*q); c.layer(m, LD, 1.6, tint=0, shadow=.6); c.hem(m, 1.3, .8)
    [rivet2d(c, x, 3.4, 1.9, '#a98d5c') for x in (9, 75)]; r = np.random.default_rng(8); [c.seam([(x := r.uniform(12, 72), y := r.uniform(12, 100)), (x + r.uniform(-7, 7), y + r.uniform(-6, 6))], .3, .3, False, 0) for _ in range(9)]; B.done(grain=.14, dirt=.55, wear=1.2)
    B = P['panelL'] = Piece('r', 1370, 1120, 44, 80, K6, 134, smooth=2.2); c = B.c; leather(c, LB); c.H += .5 * c.noise(9, 11); hemfolds(c, 78, 50, 4, 5, 1.3, 5)
    for q in ((40, -3, 48, 84), (-3, 73, 48, 84)): m = c.rect(*q); c.layer(m, LD, 1.6, tint=0, shadow=.6); c.hem(m, 1.3, .8)
    B.done(grain=.14, dirt=.7, wear=1.2); neckset('r', 1120, 135); shoulderpiece('r', 1080, 1120, 137)
    H = P['hang'] = Piece('r', 1640, 1120, 22, 66, K6, 109, smooth=1.6); c = H.c; base(c); c.ripple(1.5, 14, 2.2); c.ripple(.5, 4, 1.4); trimline(c, -2, 60, 24, 70); H.done(weave=.06, dirt=.3, sun=.2)
    H = P['strapL'] = Piece('r', 1780, 1120, 22, 66, K6, 138, smooth=1.4); c = H.c; leather(c, LD); [c.seam([(x, -2), (x, 68)], .4, .5, True, 0) for x in (2.5, 19.5)]; H.done(grain=.14, dirt=.4)
    N = P['knot'] = Piece('r', 1910, 1120, 16, 16, 8, 110, smooth=1.4); c = N.c; base(c); c.ripple(1.6, 1.4, 4); c.H += 1.6 * np.sin(np.pi * np.clip(c.x / 16, 0, 1)); N.done(weave=.05, dirt=.1)
    T = P['tie'] = Piece('r', 0, 1700, 250, 16, 8, 139, True, 1.4); c = T.c; base(c); ph = (c.x / 250 * 22 + c.y / 16 * 1.3) % 1; c.H += 2.6 * np.sin(np.pi * ph) ** .7 + 1.2 * np.sin(np.pi * np.clip(c.y / 16, 0, 1)); c.D *= 1 - .45 * np.exp(-(np.minimum(ph, 1 - ph) / .07) ** 2); c.ripple(.4, 3, 1.2); T.done(weave=.07, dirt=.1)
    S = P['wsole'] = Piece('r', 0, 1850, 256, 8, 5, 140, True, .9); c = S.c; c.layer(np.ones_like(c.H), '#8d7148', 0, tint=0); c.H += .9 * np.sin(c.x * 2.4) * (c.y > 2) + .5 * np.sin(c.y * 4); c.layer(c.rect(-9, -2, 265, 2), '#4a3a2c', .7, tint=0); S.done(rough=.9, dirt=.4)
    S = P['wtop'] = Piece('r', 0, 1500, 64, 34, 5, 141, smooth=1.); c = S.c; c.layer(np.ones_like(c.H), '#9a7d52', 0, tint=0); c.H += .8 * np.sin(c.x * 1.7) * np.sin(c.y * 1.7); S.done(rough=.9, dirt=.35)
    S = P['thong'] = Piece('r', 420, 1500, 60, 8, 8, 142, smooth=1.); c = S.c; base(c, '#8a8a8a'); c.H += 1.2 * np.sin(np.pi * np.clip(c.y / 8, 0, 1)); c.seam([(0, 4), (60, 4)], .5, .4, True, 0); S.done(weave=.05, dirt=.25)
    Q = P['metal'] = Piece('r', 1860, 1500, 20, 20, 8, 15, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), MET, 0, tint=0, metal=1); Q.done(dirt=.1)
def paint_f():
    paint_feet(); H = P['plate2'] = Piece('f', 210, 768, 42, 17, 11, 12, smooth=1.2); c = H.c; c.layer(np.ones_like(c.H), '#a6a8a8', 0, tint=0, metal=1); m = c.rect(1.6, 1.6, 40.4, 15.4, 2.4); c.layer(m, '#b4b6b5', .7, tint=0, metal=1); c.hem(1 - m, 1, .6); H.done(dirt=.12, wear=.8); Q = Piece('f', 690, 768, 20, 20, 8, 15, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), MET, 0, tint=0, metal=1); Q.done(dirt=.1); P['metal'] = Q
def kimono():
    M = Mesh('RobeSleeve', 'Arm'); p = P['ksl']; back = lambda t: np.interp(t % 4, [0, .2, 1, 2, 2.9, 3, 4], [.6, .1, .1, .1, .5, 1., 1.])
    b = lambda t, y: rnd(t, np.interp(y, [-.44, -.2, .15, .55, .9, 1.0], [.185, .165, .115, .060, .036, .018]) * (1 + .35 * (back(t) - .3)), .35)
    def mod(Q, y, t): Q[:, 1] -= .07 * np.clip((1 - y) / 1.44, 0, 1) ** 2.5 * sstep(-.5, .4, Q[:, 2]); return Q
    G = skin(M, p, .5, .5, LT, [1.0 - y / U for y in (.6, 7, 14, 22, 30, 38, 47, 56, 65, 74, 81, 82.5, 87, 91.5)], 1.0, b, .75, .014, (0, 1), arc=.04, mid=MED(p), mod=mod)
    ring = G[0]; cap = [ring, ring * [.93, 1, .93] + [0, .022, 0], ring * [.62, 1, .62] + [0, .034, 0], ring * [.02, 1, .02] + [0, .036, 0]]; M.grid(cap[::-1], p.uv(LT * U, 0)[0], p.uv(0, np.array([24, 14, 5, .6]))[1]); return M.finish(66)
def headtie(r=.625):
    M = Mesh('HeadTie', 'Head'); p = P['tie']; n = 33; a = np.linspace(0, 2 * np.pi, n); x = a / 2 / np.pi * 250; C = lambda rr, y: np.stack([np.sin(a) * rr, 0 * a + y, np.cos(a) * (rr + .15 * np.clip(np.cos(a), 0, 1) ** 1.2)], 1); vv = [.3, 2, 5, 8, 11, 14, 15.7]; G = []
    for v in vv: f = v / 16; G.append(C(r + .015 + .070 * np.sin(np.pi * f) ** .6 + (0 if v in (.3, 15.7) else p.rel(x, np.full(n, v)) * 1.1), .10 - .20 * f + .018 * np.sin(a * 11 + f * 3)))
    M.grid(G, p.uv(x, 0)[0], p.uv(0, np.array(vv))[1]); pillow(M, P['knot'], A3(.10, .02, r + .19), (.24, .24, .16), rot_y(180) @ rot_z(12), (4, 4), 1.); hang(M, .02, -.04, .42, .16, r + .23, 1, -.08); hang(M, .17, -.02, .34, .15, r + .22, 1, .09); return M.finish(56)
def ribbon(M, p, pts, nrm, wd):
    pts = np.asarray(pts, float); nrm = np.asarray(nrm, float); d = np.gradient(pts, axis=0); s = np.cross(d, nrm); s /= np.linalg.norm(s, axis=1, keepdims=True); K = np.stack([pts + s * wd - nrm * .02, pts + s * wd * .8 + nrm * .016, pts + nrm * .024, pts - s * wd * .8 + nrm * .016, pts - s * wd - nrm * .02], 1); X, Y = p.uv(0, np.array([.4, 2, 4, 6, 7.6]))[1], p.uv(np.linspace(1, p.w - 1, len(pts)), 0)[0]
    V = K.reshape(-1, 3); T_ = np.stack([np.repeat(Y, 5), np.tile(X, len(pts))], 1); F = []
    for i in range(len(pts) - 1):
        for j in range(4): q = i * 5 + j; F += [(q, q + 1, q + 6), (q, q + 6, q + 5)]
    F = np.array(F); g = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); ok = (g * np.repeat(nrm[:-1], 8, 0)).sum() > 0; M.add(V, T_, F if ok else F[:, ::-1])
def sandals():
    M = Mesh('PlainSandal', 'Leg'); s = P['wsole']; so = lambda t, o: rnd(t, o, .55) + np.where((t % 4 > 1) & (t % 4 < 2), .10 * np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)) ** .4, 0) * (o > .02); G = []
    for y, o in ((-.862, .012), (-.866, .070), (-.880, .084), (-.985, .080), (-1.012, .064)): x, z = outline(LT, .5, .5, so(LT, o)); G.append(np.stack([x, 0 * x + y, z], 1))
    M.grid(G, s.uv(LT * U, 0)[0], s.uv(0, np.array([.1, .9, 1.9, 6.6, 7.8]))[1]); e = G[-1][:-1]; n = len(e); X, Y = s.uv(np.r_[LT[:-1] * U, 100], np.r_[np.full(n, 7.4), 7.9]); M.add(np.vstack([e, [[0, -1.012, 0]]]), np.stack([X, Y], 1), [((i + 1) % n, i, n) for i in range(n)]); th = P['thong']; k = np.linspace(0, 1, 6)[:, None]
    for q in (1, -1):
        W = np.array([(-.10, -.852, -.535), (-.10 + .28 * (q > 0) - .17 * (q < 0), -.755, -.545), (q * .43, -.665, -.535), (q * .515, -.640, -.500), (q * .535, -.640, -.40), (q * .535, -.70, -.12), (q * .530, -.80, .12), (q * .525, -.875, .26)]); nr = np.array([(0, .1, -1), (0, .1, -1), (0, 0, -1), (q * .7, 0, -.7), (q, 0, 0), (q, 0, 0), (q, 0, 0), (q, 0, 0.)]); ribbon(M, th, W, nr / np.linalg.norm(nr, axis=1, keepdims=True), .055)
    return M.finish(56)
def leatherapron():
    keep = {k: P.get(k) for k in ('bib', 'hang', 'knot')}; P['bib'] = P['bibL']; P['hang'] = P['strapL']; P['knot'] = P['strapL']; M = apron(); M.name = 'LeatherApron'; P.update({k: v for k, v in keep.items() if v is not None}); return M
def leatherleg(s): o = P.get('panel'); P['panel'] = P['panelL']; M = panel(s, False); M.name = 'LeatherLeg' + 'LR'[s > 0]; P['panel'] = o; return M
def waistband():
    M = Mesh('Waistband', 'Torso'); b = P['band']; T = np.array([.02, .5, .97, 1.03, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]); vt = -.50; q = type('q', (), dict(w=384, h=14, S=b.S, rel=lambda s, x, y: b.rel(x / 1.536, y), uv=lambda s, x, y: b.uv(x / 1.536, y)))(); ex = lambda t: np.where(side6(t), .125, .195 + .02 * bul(t))
    skin(M, q, 1, .5, T, [vt - y / U for y in (.2, 1.8, 5, 9, 12.2, 13.8)], vt, lambda t, y: ex(t), .9, .03, (1, 1), mid=MED(b)); h = P['plate2']; x = np.array([-.36, -.353, -.29, -.145, 0, .145, .29, .353, .36]); d = np.array([.010, .042, .054, .058, .060, .058, .054, .042, .010]); yy = [.142, .136, .118, 0, -.118, -.136, -.142]; e = [-.05, -.012, 0, .003, 0, -.012, -.05]; W = [np.stack([x, 0 * x + vt - .11 + y, -(.5 + .215 + d + k)], 1) for y, k in zip(yy, e)]; X, _ = h.uv(np.linspace(0, 42, 9), 0); M.grid(W, X[::-1], h.uv(0, np.array([0, .7, 2, 8.5, 15, 16.3, 17]))[1], flip=True)
    pillow(M, P['knot'], A3(-.42, vt - .11, .5 + .215), (.21, .21, .12), rot_y(180), (4, 4), 1.); t = P['tail']
    for s, L, w in ((1, .66, .19), (-1, .52, .18)):
        k = 8; q_ = np.linspace(0, 1, k); y = vt - .13 - L * q_; xx = -.42 + s * (.03 + .11 * np.sin(np.pi / 2 * np.clip(q_ * 1.8, 0, 1))); z = .5 + .24 + .05 * sstep(0, .4, q_) + .02 * np.sin(q_ * 6 + s); W_ = w * np.interp(q_, [0, .15, .35, 1], [.5, .85, 1, 1.04]); G = np.stack([np.stack([xx + u * W_, y, z + .024 * np.cos(u * np.pi)], 1) for u in (-.5, -.25, 0, .25, .5)], 1); X, Y = t.uv(np.array([.2, 2.8, 5.5, 8.2, 10.8]), 0)[0], t.uv(0, .5 + q_ * 45)[1]; M.grid(G, X, Y, flip=True); M.grid(G - [0, 0, .022], X, Y)
    return M.finish(56)
B5 = dict(ShortCoat=(lambda: shell('ShortCoat', 'happi', (1.72, 2.28), (1.10, 1.0, .58, .68, 150), [0, 5, 12, 20.5, 24.5, 34, 45, 56, 68, 80, 89, 91, 99.5], 1.3), 'r'), RobeSleeve=(kimono, 'r'), LeatherApron=(leatherapron, 'r'), LeatherLegR=(lambda: leatherleg(1), 'r'), LeatherLegL=(lambda: leatherleg(-1), 'r'), HeadTie=(headtie, 'r'), PlainSandal=(sandals, 'r'), Waistband=(waistband, 'f'))
if __name__ == '__main__':
    hq.PAINT.clear(); paint = 'geo' not in sys.argv; ms = {}
    for k, (w, h) in SETS.items(): PAINT[k] = k == 'r' and paint; ST[k] = Set(k, w, h); None if PAINT[k] else ST[k].load()
    paint_r(); [ms.__setitem__(n, f()) for n, (f, s) in B5.items() if s == 'r']; paint_f(); [ms.__setitem__(n, f()) for n, (f, s) in B5.items() if s == 'f']; ST['r'].save() if paint and SC == 1 else None
    print({k: len(m.F) for k, m in ms.items()}, flush=True)
    for q in ('shirt', 'pants'):                       # plain cloth under civilian clothes: grey, coloured in the game
        a = np.asarray(Image.open(f'{R}/templates/child_{q}.png').convert('RGBA')).astype(float); g = a[..., :3] @ [.3, .59, .11]; m = a[..., 3] > 200; g = np.clip(g * (150 / g[m].mean()), 0, 255); a[..., :3] = np.where(m[..., None], g[..., None], a[..., :3]); a[450:483, :, 3] *= q == 'shirt'; Image.fromarray(a.astype(np.uint8)).save(f'{R}/templates/plain_{q}.png')
    from preview import render, body, head_mesh; sk = A3(.80, .62, .49); col = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    W = [('plain', '#8a5a3e', '#5a5048', dict(ShortCoat='#8a4a34', RobeSleeve='#8a4a34', PlainSandal='#5a4636')), ('plain', '#7a7468', '#4c4a48', dict(LeatherApron='#ffffff', LeatherLegR='#ffffff', LeatherLegL='#ffffff', HeadTie='#d8d0bc', PlainSandal='#4a3a30')), ('plain', '#4a5c80', '#4a5c80', dict(RobeSleeve='#4a5c80', PlainSandal='#a05040')), ('fighter_leaf', None, None, dict(Waistband='#4d5a4a'))]
    im = Image.new('RGB', (len(W) * 420, 2 * 640))
    for i, (o, s_, p_, w) in enumerate(W):
        S, PT = (np.asarray(Image.open(f'{R}/templates/{o}_{q}.png').convert('RGBA')).copy() for q in ('shirt', 'pants'))
        if s_: S[..., :3] = (S[..., :3] * col(s_)).astype(np.uint8); PT[..., :3] = (PT[..., :3] * col(p_)).astype(np.uint8)
        q = body(S, PT, sk) + head_mesh(sk); t = []
        for n, cl in w.items():
            m = ms[n]; tx = np.dstack([ST[B5[n][1]].view(cl), np.ones(ST[B5[n][1]].T.shape)]); v, N, uv, f, _, l = m.preview(tx)
            if l in ('Leg', 'Arm'): d = rot_y(180 if l == 'Arm' else 0).T; t += [(v, N, uv, f, tx, 'Right ' + l), (v @ d, N @ d, uv, f, tx, 'Left ' + l)]
            else: t.append((v, N, uv, f, tx, l))
        for j, a in enumerate((22, 200)): im.paste(render(q, yaw=a, pitch=5, size=(420, 640), tris=t), (i * 420, j * 640))
    im.save(R + '/checks/hq5.jpg', quality=92)
    if 'glb' in sys.argv:
        for k in SETS: glb([m for x, m in ms.items() if B5[x][1] == k], f'{R}/models/hq_{k if k == "r" else "f_waist"}.glb', atlas=np.array(SETS[k], float))
        import json; json.dump({x: dict(center=m.center.tolist(), size=(m.hi - m.lo).tolist(), limb=m.limb, set=B5[x][1], tris=len(m.F)) for x, m in ms.items()}, open(R + '/models/hq5_parts.json', 'w'))