"""sea of clouds, round 2: billowing sheet that climbs into cloud banks at the border, loose puffs against the rocks, thin mist sheets
python sky.py -> exp/sky.glb, exp/mist.png ; placement list exp/sky_place.json (read by dress.py)"""
import json, math, random
import numpy as np, plan as P, q as Q
from q import M
R = random.Random(12); BX, BZ = 1146, 896; TILE = 300.0
def bubbles(gx, gz, sp, r0, r1, seed):
    """rounded heads: highest of many domes, 0..1"""
    g = np.random.default_rng(seed); h = np.zeros(gx.shape)
    for cx in np.arange(-BX - sp, BX + sp, sp):
        for cz in np.arange(-BZ - sp, BZ + sp, sp):
            x, z, r, a = cx + g.uniform(-.45, .45) * sp, cz + g.uniform(-.45, .45) * sp, g.uniform(r0, r1), g.uniform(.55, 1); d = ((gx - x) ** 2 + (gz - z) ** 2) / r ** 2; h = np.maximum(h, a * np.sqrt(np.clip(1 - d, 0, 1)))
    return h
def outer(gx, gz): return ((np.abs(gx) / BX) ** 4 + (np.abs(gz) / BZ) ** 4) ** .25          # 1 = border of the box, rounded corners
def height(gx, gz):
    """low rolling sea; no banks at the border, the last stretch melts into the sky (haze ring)"""
    big, sm_ = bubbles(gx, gz, 150, 92, 140, 1), bubbles(gx, gz, 66, 38, 62, 2); q = outer(gx, gz); f = P.sm((q - .55) / .45); return P.CLOUD - 20 + 19 * big + 7 * sm_ + 12 * f, big, sm_, f
def sheet():
    st = 25.0; X = np.linspace(-BX, BX, round(2 * BX / st) + 1); Z = np.linspace(-BZ, BZ, round(2 * BZ / st) + 1); gx, gz = np.meshgrid(X, Z, indexing='ij'); g = np.random.default_rng(4); jx, jz = g.uniform(-7, 7, gx.shape), g.uniform(-7, 7, gx.shape); jx[[0, -1]] = 0; jz[:, [0, -1]] = 0; gx, gz = gx + jx, gz + jz
    e = P.edgev(gx, gz); y, big, sm_, f = height(gx, gz); y = np.where(e > -20, P.CLOUD - 20, y); q = outer(gx, gz)
    c = np.clip((.62 * big + .38 * sm_ - .15) / .70, 0, 1); hid = e > 0; dy = np.gradient(y); dx, dz = X[1] - X[0], Z[1] - Z[0]; n = np.stack([-dy[0] / dx, np.ones_like(y) * 1.6, -dy[1] / dz], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    su, sv = gx / TILE, gz / TILE; I_, J_ = gx.shape; cut = lambda n_, k: [round(i * (n_ - 1) / k) for i in range(k + 1)]; ci, cj = cut(I_, 3), cut(J_, 2); an = np.arctan2(gz / BZ, gx / BX) / (2 * np.pi)
    for i in range(I_ - 1):
        for j in range(J_ - 1):
            I = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; Q_ = [q[v] for v in I]
            if all(hid[v] for v in I): continue
            T_ = ((0, 1, 2), (0, 2, 3)) if (i + j) % 2 else ((0, 1, 3), (1, 2, 3))
            if min(Q_) < .73:
                k = M.all.get(nm := f'sheet{min(2, i * 3 // (I_ - 1))}{min(1, j * 2 // (J_ - 1))}') or M(nm)
                for t in T_: L = k.m.setdefault('cloud', []); L.append((tuple((gx[I[v]], y[I[v]], gz[I[v]]) for v in t), tuple((float(su[I[v]]), float(sv[I[v]])) for v in t), tuple(float(c[I[v]]) for v in t), tuple(n[I[t[0]]]), [tuple(n[I[v]]) for v in t]))
            if max(Q_) > .69 and min(Q_) < 1.0:
                a0 = an[I[0]]; k = M.all.get(nm := f'haze{int((a0 + .5) * 6) % 6}') or M(nm)
                for t in T_: L = k.m.setdefault('cloudf', []); L.append((tuple((gx[I[v]], y[I[v]] + 1.2, gz[I[v]]) for v in t), tuple((float((an[I[v]] - round(an[I[v]] - a0)) * 8), 1 - float(np.clip((q[I[v]] - .68) / .30, .008, .98)) * .5) for v in t), tuple(float(max(c[I[v]], .55)) for v in t), tuple(n[I[t[0]]]), [tuple(n[I[v]]) for v in t]))
def curtain():
    n = 84; rows = [(-38, 0), (0, .14), (75, .42), (160, .72), (250, 1)]
    def pt(k): a = k / n * 2 * math.pi; c, d = math.cos(a), math.sin(a); m = (abs(c) ** 4 + abs(d) ** 4) ** -.25 * .985; return c * m * BX, d * m * BZ
    for k_ in range(n):
        p, q = pt(k_), pt(k_ + 1); k = M.all.get(nm := f'veil{k_ * 6 // n}') or M(nm); u = k_ / n * 6, (k_ + 1) / n * 6
        for (y0, v0), (y1, v1) in zip(rows, rows[1:]):
            Q_ = [((p[0], y0, p[1]), (u[0], .5 - .5 * max(v0, .012))), ((q[0], y0, q[1]), (u[1], .5 - .5 * max(v0, .012))), ((q[0], y1, q[1]), (u[1], .5 - .5 * min(v1, .995))), ((p[0], y1, p[1]), (u[0], .5 - .5 * min(v1, .995)))]
            for t in ((0, 1, 2), (0, 2, 3), (2, 1, 0), (3, 2, 0)):
                f_ = np.cross(np.subtract(Q_[t[1]][0], Q_[t[0]][0]), np.subtract(Q_[t[2]][0], Q_[t[0]][0]))
                if f_[0] * p[0] + f_[2] * p[1] < 0: k.m.setdefault('cloudf', []).append((tuple(Q_[v][0] for v in t), tuple(Q_[v][1] for v in t), (1., 1., 1.), (0, 1, 0), [(0, 1, 0)] * 3))
def ico(f):
    g = (1 + 5 ** .5) / 2; V0 = [(-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1)]
    F0 = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]; ix, V, F = {}, [], []
    def add(p): p = np.array(p) / np.linalg.norm(p); k = tuple(np.round(p, 5)); return ix.setdefault(k, len(V)) if k in ix else (V.append(p), ix.setdefault(k, len(V) - 1))[1]
    for a, b, c in F0:
        a, b, c = (np.array(V0[i], float) for i in (a, b, c)); G = {}
        for i in range(f + 1):
            for j in range(f + 1 - i): G[i, j] = add(a + (b - a) * i / f + (c - a) * j / f)
        for i in range(f):
            for j in range(f - i):
                F.append((G[i, j], G[i + 1, j], G[i, j + 1]))
                if i + j < f - 1: F.append((G[i + 1, j], G[i + 1, j + 1], G[i, j + 1]))
    return np.array(V), F
def puff(name, sd, wide=1.5):
    """one cauliflower head, about 100 wide: the outermost of many balls seen from the middle"""
    k = M(name); r = random.Random(sd); V, F = ico(6); B = [((0, .08, 0), .60)]
    for i in range(16): a = r.uniform(0, 6.28); u = r.uniform(.10, .78); d = r.uniform(.42, .66); B.append(((math.cos(a) * d * wide * math.cos(u), .62 * math.sin(u) * d * 1.5, math.sin(a) * d * math.cos(u)), r.uniform(.22, .40)))
    best, sec = np.zeros(len(V)), np.zeros(len(V))
    for c, q in B:
        c = np.array(c); b = V @ c; D = b * b - (c @ c - q * q); t = np.where(D > 0, b + np.sqrt(np.maximum(D, 0)), 0); sec = np.where(t > best, best, np.maximum(sec, t)); best = np.maximum(best, t)
    p = V * best[:, None] * 50; cr = np.clip((best - sec) / .10, 0, 1); keep = [f for f in F if max(V[v][1] for v in f) > -.80]; f_ = np.array(keep); n = np.zeros_like(p); w = np.cross(p[f_[:, 1]] - p[f_[:, 0]], p[f_[:, 2]] - p[f_[:, 0]]); [np.add.at(n, f_[:, i], w) for i in range(3)]; n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
    h = np.clip((p[:, 1] + 4) / 44, 0, 1); c = np.clip(.02 + .62 * h + .40 * cr * (.35 + .65 * h), 0, 1); L = k.m.setdefault('cloud', [])
    th = np.arccos(np.clip(V[:, 1], -1, 1)) * 58; ph = np.arctan2(V[:, 2], V[:, 0]); U = np.stack([th * np.cos(ph) / TILE + .31, th * np.sin(ph) / TILE + .17], 1)
    for f in keep: L.append((tuple(tuple(p[v]) for v in f), tuple((float(U[v][0]), float(U[v][1])) for v in f), tuple(float(c[v]) for v in f), tuple(n[f[0]]), [tuple(n[v]) for v in f]))
def cumulus(n=512):
    """tiling picture of cauliflower heads: colour (white, cool in the folds) and relief"""
    from PIL import Image, ImageFilter
    g = np.random.default_rng(31); y, x = np.mgrid[0:n, 0:n] / n; ww = lambda fx, fy, p: np.sin(2 * np.pi * (fx * x + fy * y) + p); wx = .012 * ww(2, 3, .4) + .007 * ww(5, -4, 2.1); wy = .012 * ww(-3, 2, 1.3) + .007 * ww(4, 6, .2)
    def dome(c, r0, r1, wa=1.0):
        h = np.zeros((n, n)); X, Y = (x + wx * wa) % 1, (y + wy * wa) % 1
        for i in range(c):
            for j in range(c):
                px, py, r = (i + g.uniform(-.42, .42) + .5) / c, (j + g.uniform(-.42, .42) + .5) / c, g.uniform(r0, r1) / c; dx = np.abs(X - px % 1); dy = np.abs(Y - py % 1); dx = np.minimum(dx, 1 - dx); dy = np.minimum(dy, 1 - dy); h = np.maximum(h, g.uniform(.7, 1) * np.sqrt(np.clip(1 - (dx * dx + dy * dy) / r ** 2, 0, 1)))
        return h
    a, b, c = dome(5, .66, .98), dome(10, .66, .98), dome(20, .64, .95); m = .2 + .8 * a; h = a * .54 + b * m * .30 + c * m * b * .16
    fine = Image.fromarray(np.uint16(np.clip(h, 0, 1) * 65535)); H = h; wrap = lambda q, k: sum(np.roll(np.roll(q, i, 0), j, 1) for i in range(-k, k + 1) for j in range(-k, k + 1)) / (2 * k + 1) ** 2; H = wrap(wrap(wrap(H, 3), 3), 2); nx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * n / 2 * .11; ny = (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * n / 2 * .11; N = np.stack([-nx, ny, np.ones_like(nx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); Image.fromarray(np.uint8((N * .5 + .5) * 255)).save(P.D + '/exp/cloud_n.png')
    big = wrap(wrap(H, 14), 14); t = np.clip(.50 + (H - big) * 3.0, 0, 1) * .62 + np.clip((H - .12) * 1.5, 0, 1) * .38; t = P.sm(np.clip(t * 1.12, 0, 1))[..., None]; col = np.array([.74, .835, .96]) * (1 - t) + np.array([1., 1., 1.]) * t; Image.fromarray(np.uint8(np.clip(col, 0, 1) * 255)).save(P.D + '/exp/cloud_c.png')
def haze():
    """upper half: the ring that takes the sea over into sky colour; lower half: the bank of haze standing at its end, thinning out upward"""
    from PIL import Image
    import scipy.ndimage as ND
    W, H_ = 1024, 256; a = np.asarray(Image.open(P.D + '/exp/cloud_c.png').convert('RGB').resize((W // 2, 512)), float) / 255; a = np.tile(a, (1, 2, 1))[:H_]; v = np.arange(H_)[:, None] / (H_ - 1); g = np.random.default_rng(8)
    w = sum(k * ND.gaussian_filter(g.standard_normal((H_, W)), (s_ * .5, s_ * 1.6), mode='wrap') * s_ for k, s_ in ((1, 34), (.6, 16), (.35, 7))); w = np.clip(.5 + w / w.std() * .2, 0, 1); far = np.array([.80, .885, .975])
    al = P.sm(v / (.05 + .09 * w)); t = P.sm((v - .08) / .72)[..., None]; ring = np.dstack([a * (1 - t) + far * t, al])
    h = v; cur = np.dstack([np.broadcast_to(far, (H_, W, 3)), np.clip((1 - P.sm((h - .16 - .20 * w) / (.50 + .12 * w))) * (1 - P.sm((h - .85) / .13)), 0, 1)])
    Image.fromarray(np.uint8(np.clip(np.vstack([ring, cur]), 0, 1) * 255), 'RGBA').save(P.D + '/exp/haze.png')
def mist():
    k = M('mist'); A, B = 6, 6; w, d = 220, 120; at = lambda i, j: ((i / A - .5) * w, 7 * (1 - ((i / A - .5) ** 2 + (j / B - .5) ** 2) * 3), (j / B - .5) * d)
    for i in range(A):
        for j in range(B):
            q = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; k.quad('mist', [at(*v) for v in q], [(v[0] / A, v[1] / B) for v in q], 1.0)
    from PIL import Image
    n = 256; y, x = np.mgrid[0:n, 0:n] / (n - 1) * 2 - 1; f = P.nz(x * 100 + 300, y * 40 + 70, .03); g = P.nz(x * 100, y * 60, .08); f, g = [(v - v.min()) / (v.max() - v.min()) for v in (f, g)]; r = np.clip(1 - np.hypot(x, y), 0, 1); a = r * r * (3 - 2 * r) * (.35 + .42 * f + .23 * g) * .62; im = np.zeros((n, n, 4), np.uint8); im[..., :3] = (240, 245, 252); im[..., 3] = (a * 255).astype(np.uint8); Image.fromarray(im, 'RGBA').save(P.D + '/exp/mist.png')
def place():
    o = []; pol = lambda a, e: ((P.rb(a) - e) * math.cos(math.radians(a)), (P.rb(a) - e) * math.sin(math.radians(a))); n = 0
    a = 0.0
    while a < 360:                                             # heads pressed against the outer foot of the rocks
        west = 154 < a < 214; e = R.uniform(-150, -112) if not west else R.uniform(-150, -70); x, z = pol(a, e); s = R.uniform(.75, 1.35) * (.62 if west else 1)
        if not (abs(x + 60) < 46 and z > 0): o.append(['puff_' + 'abcd'[n % 4], round(x, 1), round(P.CLOUD - 4, 1), round(z, 1), round(R.uniform(0, 360), 1), round(s, 2)]); n += 1
        a += 7.6
    for _ in range(20): x, z = R.uniform(-950, 950), R.uniform(-720, 720); o += [['puff_' + 'abcd'[n % 4], round(x, 1), P.CLOUD - 6, round(z, 1), round(R.uniform(0, 360), 1), round(R.uniform(.8, 1.7), 2)]] if P.edge(x, z) < -190 else []; n += 1
    for x, z, k_ in ((-128, 560, .62), (18, 575, .55), (-150, 640, .75), (40, 648, .7), (-104, 700, .5), (-6, 722, .55), (62, 735, .8), (-190, 720, .85)): o.append(['puff_' + 'abcd'[int(x + z) % 4], x, round(float(height(np.array([[x * 1.]]), np.array([[z * 1.]]))[0][0, 0]) - 2, 1), z, (x * 7 + z) % 360, k_])
    B_ = []
    for i in range(400):                                       # separate rounded banks out on the sea, the biggest far away
        if len(B_) >= 34: break
        a = R.uniform(0, 2 * math.pi); u = R.uniform(.40, .80); x, z = math.copysign(abs(math.cos(a)) ** .7, math.cos(a)) * u * BX, math.copysign(abs(math.sin(a)) ** .7, math.sin(a)) * u * BZ; s = R.uniform(.9, 1.3) + 1.3 * max(0, u - .45) / .35 * R.uniform(.5, 1)
        if P.edge(x, z) > -120 - 55 * s or any(math.hypot(x - p[0], z - p[1]) < 52 * (s + p[2]) for p in B_): continue
        B_.append((x, z, s)); o.append(['puff_' + 'abcd'[i % 4], round(x, 1), round(float(height(np.array([[x]]), np.array([[z]]))[0][0, 0]) - 5 * s, 1), round(z, 1), round(R.uniform(0, 360), 1), round(s, 2)])
    for a, e, y in ((160, -70, -22), (176, -120, -16), (192, -80, -24), (207, -130, -14), (90, -100, -20), (75, -120, -10), (105, -130, -16), (30, -110, 6), (330, -120, 2), (300, -115, 10), (265, -120, 8), (235, -115, 4), (130, -125, 2), (0, -115, 8)): x, z = pol(a, e); o.append(['mist', round(x, 1), round(max(y, max(float(height(np.array([[x + u * 60]]), np.array([[z + v * 60]]))[0][0, 0]) for u in (-1, 0, 1) for v in (-1, 0, 1)) + 9), 1), round(z, 1), round(90 - a + R.uniform(-20, 20), 1), round(R.uniform(1.0, 1.7), 2)])
    for a, e, s in ((150, -190, .7), (156, -90, .42), (161, -170, .8), (166, -110, .5), (172, -210, .9), (178, -80, .4), (181, -160, .7), (186, -260, 1.0), (190, -100, .5), (196, -190, .8), (201, -90, .45), (207, -150, .7), (212, -230, .9), (218, -110, .55)): x, z = pol(a, e); o.append(['puff_' + 'abcd'[int(a) % 4], round(x, 1), round(float(height(np.array([[x]]), np.array([[z]]))[0][0, 0]) - 10 * s, 1), round(z, 1), round(a * 7.0 % 360, 1), s])
    json.dump(o, open(P.D + '/exp/sky_place.json', 'w')); return len(o)
if __name__ == '__main__':
    import land as LD
    sheet(); [puff('puff_' + c, s, w) for c, s, w in (('a', 5, 1.5), ('b', 9, 1.25), ('c', 14, 1.7), ('d', 23, 1.4))]; mist(); cumulus(); haze(); curtain(); LD.save('sky'); print('placed', place())
