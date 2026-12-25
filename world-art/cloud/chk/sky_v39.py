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
def height(gx, gz):
    big, sm_ = bubbles(gx, gz, 104, 66, 100, 1), bubbles(gx, gz, 58, 34, 54, 2); far = np.maximum(np.abs(gx) / BX, np.abs(gz) / BZ); rr = np.clip((np.hypot(gx / BX, gz / BZ) - .80) / .20, 0, 1); f = np.maximum(P.sm((far - .78) / .20), P.sm(rr)); return P.CLOUD - 26 + 46 * big + 15 * sm_ + f * (112 + 95 * P.nz(gx, gz, .0045) + 44 * big + 16 * sm_), big, sm_, f
def sheet():
    st = 25.0; X = np.linspace(-BX, BX, round(2 * BX / st) + 1); Z = np.linspace(-BZ, BZ, round(2 * BZ / st) + 1); gx, gz = np.meshgrid(X, Z, indexing='ij'); g = np.random.default_rng(4); jx, jz = g.uniform(-7, 7, gx.shape), g.uniform(-7, 7, gx.shape); jx[[0, -1]] = 0; jz[:, [0, -1]] = 0; gx, gz = gx + jx, gz + jz
    e = P.edgev(gx, gz); y, big, sm_, f = height(gx, gz); kn = P.sm((e + 210) / 90) * (1 - f); y = y - kn * (.34 * (46 * big + 15 * sm_)) + 3 * kn; near = P.sm((e + 150) / 90); y = np.where(e > -20, P.CLOUD - 20, y)
    c = np.clip((.66 * big + .34 * sm_ - .34) / .50, 0, 1) ** 1.2; hid = e > 0; dy = np.gradient(y); dx, dz = X[1] - X[0], Z[1] - Z[0]; n = np.stack([-dy[0] / dx, np.ones_like(y), -dy[1] / dz], -1); n[..., 1] *= 1.5; n /= np.linalg.norm(n, axis=-1, keepdims=True)
    I_, J_ = gx.shape; cut = lambda n_, k: [round(i * (n_ - 1) / k) for i in range(k + 1)]
    def arc(g, ax):                                              # length along the slope, kept close to the flat picture in the middle
        d = np.diff(y, axis=ax); f_ = np.diff(g, axis=ax); L = np.cumsum(np.sqrt(f_ ** 2 + (.8 * d) ** 2), axis=ax); L = np.concatenate([np.zeros_like(L[:1] if ax == 0 else L[:, :1]), L], ax); m = L.shape[ax] // 2; L = L - (L[m:m + 1] if ax == 0 else L[:, m:m + 1])
        return L
    import scipy.ndimage as ND
    su, sv = [(g_ + ND.gaussian_filter(arc(g_, a_) - (g_ - (g_[g_.shape[0] // 2:g_.shape[0] // 2 + 1] if a_ == 0 else g_[:, g_.shape[1] // 2:g_.shape[1] // 2 + 1])), 2.5)) / TILE for g_, a_ in ((gx, 0), (gz, 1))]
    ci, cj = cut(I_, 3), cut(J_, 2)
    for a in range(3):
        for b in range(2):
            k = M(f'sheet{a}{b}'); L = k.m.setdefault('cloud', [])
            for i in range(ci[a], ci[a + 1]):
                for j in range(cj[b], cj[b + 1]):
                    I = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
                    if all(hid[q] for q in I): continue
                    for t in (((0, 1, 2), (0, 2, 3)) if (i + j) % 2 else ((0, 1, 3), (1, 2, 3))): L.append((tuple((gx[I[v]], y[I[v]], gz[I[v]]) for v in t), tuple((float(su[I[v]]), float(sv[I[v]])) for v in t), tuple(float(c[I[v]]) for v in t), tuple(n[I[t[0]]]), [tuple(n[I[v]]) for v in t]))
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
    fine = Image.fromarray(np.uint16(np.clip(h, 0, 1) * 65535)); H = h; wrap = lambda q, k: sum(np.roll(np.roll(q, i, 0), j, 1) for i in range(-k, k + 1) for j in range(-k, k + 1)) / (2 * k + 1) ** 2; H = wrap(wrap(wrap(H, 3), 3), 2); nx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * n / 2 * .17; ny = (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * n / 2 * .17; N = np.stack([-nx, ny, np.ones_like(nx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); Image.fromarray(np.uint8((N * .5 + .5) * 255)).save(P.D + '/exp/cloud_n.png')
    big = wrap(wrap(H, 14), 14); t = np.clip(.50 + (H - big) * 3.0, 0, 1) * .62 + np.clip((H - .12) * 1.5, 0, 1) * .38; t = P.sm(np.clip(t * 1.12, 0, 1))[..., None]; col = np.array([.60, .73, .93]) * (1 - t) + np.array([1., 1., 1.]) * t; Image.fromarray(np.uint8(np.clip(col, 0, 1) * 255)).save(P.D + '/exp/cloud_c.png')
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
    for i in range(26): t = i / 26 * 2 * math.pi + .1; c, s_ = math.cos(t), math.sin(t); f = 1 / max(abs(c), abs(s_)) ** .55; s = R.uniform(2.0, 3.0); x, z = c * f * (BX - 68 * s), s_ * f * (BZ - 62 * s); x, z = max(-BX + 80 * s, min(BX - 80 * s, x)), max(-BZ + 80 * s, min(BZ - 80 * s, z)); o.append(['puff_' + 'abcd'[i % 4], round(x, 1), round(float(height(np.array([[x]]), np.array([[z]]))[0][0, 0]) - R.uniform(30, 60), 1), round(z, 1), round(math.degrees(-t) + 90, 1), round(s, 2)])
    for a, e, y in ((160, -70, -22), (176, -120, -16), (192, -80, -24), (207, -130, -14), (90, -100, -20), (75, -120, -10), (105, -130, -16), (30, -110, 6), (330, -120, 2), (300, -115, 10), (265, -120, 8), (235, -115, 4), (130, -125, 2), (0, -115, 8)): x, z = pol(a, e); o.append(['mist', round(x, 1), round(max(y, max(float(height(np.array([[x + u * 60]]), np.array([[z + v * 60]]))[0][0, 0]) for u in (-1, 0, 1) for v in (-1, 0, 1)) + 9), 1), round(z, 1), round(90 - a + R.uniform(-20, 20), 1), round(R.uniform(1.0, 1.7), 2)])
    for a, e, s in ((150, -190, .7), (156, -90, .42), (161, -170, .8), (166, -110, .5), (172, -210, .9), (178, -80, .4), (181, -160, .7), (186, -260, 1.0), (190, -100, .5), (196, -190, .8), (201, -90, .45), (207, -150, .7), (212, -230, .9), (218, -110, .55)): x, z = pol(a, e); o.append(['puff_' + 'abcd'[int(a) % 4], round(x, 1), round(float(height(np.array([[x]]), np.array([[z]]))[0][0, 0]) - 10 * s, 1), round(z, 1), round(a * 7.0 % 360, 1), s])
    json.dump(o, open(P.D + '/exp/sky_place.json', 'w')); return len(o)
if __name__ == '__main__':
    import land as LD
    sheet(); [puff('puff_' + c, s, w) for c, s, w in (('a', 5, 1.5), ('b', 9, 1.25), ('c', 14, 1.7), ('d', 23, 1.4))]; mist(); cumulus(); LD.save('sky'); print('placed', place())
