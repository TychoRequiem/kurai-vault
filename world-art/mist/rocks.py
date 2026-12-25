"""Mist rock kit: every rock is a cluster of closed, solid, convex slabs that lean into each other (square sea pillars, cliffs, mountains, boulders).
python rocks.py -> exp/rocks.glb + rocks.json (at.top = level places for trees) + chk/_rocks.jpg (quick shaded picture, no Blender)"""
import json, math, random
import numpy as np
from scipy.spatial import ConvexHull
import quays as Q
D = Q.D; Q.T.update(basalt=44, moss=14)
TR = random.Random(77)
def turf(k, g, n, tile, tone):
    """level top: bare rock rim with a ragged edge, moss inside, darker towards the rim"""
    V = {}
    for q, _ in g:
        for b in q: V[tuple(np.round(b, 3))] = b
    P = list(V.values()); c = sum(P) / len(P); P.sort(key=lambda b: math.atan2(b[2] - c[2], b[0] - c[0])); size = max(np.linalg.norm(b - c) for b in P); O, I = [], []
    for a, b in zip(P, P[1:] + P[:1]):
        m = max(1, min(5, round(np.linalg.norm(b - a) / max(4, size * .28))))
        for i in range(m): p = a + (b - a) * i / m; O.append(p); I.append(c + (p - c) * TR.uniform(.70, .93))
    e = np.array((-n[2], 0, n[0])); e = e / np.linalg.norm(e) if np.linalg.norm(e) > .02 else np.array((1., 0, 0)); w = np.cross(e, n); ru = lambda b: (b.dot(e) / tile, b.dot(w) / tile); mu = lambda b: (b[0] / 11, b[2] / 11); M_ = [c + (p - c) * .55 for p in I]; N = len(O)
    def tri(mt, q, uv, sh):
        if np.cross(q[1] - q[0], q[2] - q[0]).dot(n) < 0: q, sh = q[::-1], sh[::-1]
        k.tri(mt, [tuple(b) for b in q], [uv(b) for b in q], sh)
    for i in range(N):
        j = (i + 1) % N; a, b, p, q, s, t = O[i], O[j], I[i], I[j], M_[i], M_[j]; hi, lo = tone * 1.0, tone * .74
        tri('basalt', [a, b, q], ru, [hi, hi, lo]); tri('basalt', [a, q, p], ru, [hi, lo, lo]); tri('moss', [p, q, t], mu, [.60, .60, .95]); tri('moss', [p, t, s], mu, [.60, .95, .95]); tri('moss', [s, t, c], mu, [.95, .95, 1.05])
PEND, HUL, BIG = None, [], 300
def ledges(k):
    """moss only on tops that lie wide open; ledges mostly hidden behind other rocks stay bare rock"""
    moss = 0
    for g, n, tile, tone, own in PEND:
        S, A = [], 0
        for q, _ in g:
            a = np.linalg.norm(np.cross(q[1] - q[0], q[2] - q[0])) / 2; A += a
            for u in range(1, 8):
                for v in range(1, 9 - u): S.append((q[0] + (q[1] - q[0]) * u / 9 + (q[2] - q[0]) * v / 9, a / 28))
        B = np.array([p + n * .3 for p, _ in S]); W = np.array([w for _, w in S]); free = np.ones(len(S), bool)
        for i, e in enumerate(HUL):
            if i != own: free &= ~np.all(B @ e[:, :3].T + e[:, 3] < 0, axis=1)
        op = (W * free).sum()
        if op / max(A, .01) > .8 and op > BIG: turf(k, g, n, tile, tone); moss += 1; continue
        e = np.array((-n[2], 0, n[0])); e = e / (np.linalg.norm(e) or 1); w = np.cross(e, n)
        for q, _ in g: k.tri('basalt', [tuple(b) for b in q], [(b.dot(e) / tile, b.dot(w) / tile) for b in q], [tone * .92] * 3)
    return moss, len(PEND)
def slab(k, r, x, z, w, d, y0, y1, yaw, tilt=.26, taper=.16, tone=1.0, peak=0.0, tile=44, mossy=.72, steps=2, top=None, bev=.035):
    """one closed convex slab: squarish plan with cut corners, drawn in towards the top, top face sloping"""
    a = math.radians(yaw); ca, sa = math.cos(a), math.sin(a); H = y1 - y0; pts = []; lx, lz = r.uniform(-1, 1) * .05 * H, r.uniform(-1, 1) * .05 * H; tx, tz = r.uniform(-tilt, tilt), r.uniform(-tilt, tilt)
    cut = [r.uniform(.04, .36) for _ in range(8)]; ring = [(-1 + cut[0] * 2, -1), (1 - cut[1] * 2, -1), (1, -1 + cut[2] * 2), (1, 1 - cut[3] * 2), (1 - cut[4] * 2, 1), (-1 + cut[5] * 2, 1), (-1, 1 - cut[6] * 2), (-1, -1 + cut[7] * 2)]
    lv = [0.0, r.uniform(.30, .45), r.uniform(.62, .78), r.uniform(.90, .97), 1.0][:3 + steps]
    if lv[-1] != 1: lv[-1] = 1
    for n, t in enumerate(lv):
        s = 1 - taper * t - (peak * t * t) - (bev if t == 1 else 0)
        for u, v in ring:
            j = r.uniform(.93, 1.05); px, pz = u * w / 2 * s * j, v * d / 2 * s * j; y = y0 + H * t + (px * tx + pz * tz + r.uniform(-.03, .03) * w if t > .88 else r.uniform(-.05, .05) * H * (0 < t)); pts.append((x + px * ca + pz * sa + lx * t, y, z - px * sa + pz * ca + lz * t))
    p = np.array(pts); h = ConvexHull(p, qhull_options='QJ'); c = p.mean(0); fs = {}
    for f in h.simplices:
        q = p[f]; n = np.cross(q[1] - q[0], q[2] - q[0]); l = np.linalg.norm(n)
        if l < 1e-6: continue
        n = n / l
        if n.dot(q[0] - c) < 0: q = q[::-1]; n = -n
        fs.setdefault(tuple(np.round(n, 1)), []).append((q, n))
    for g in fs.values():
        n = g[0][1]; up = n[1] > mossy; t = tile
        if up and PEND is not None: PEND.append((g, n, tile, tone, len(HUL))); continue
        if up: turf(k, g, n, tile, tone); continue
        mt = 'basalt'; e = np.array((-n[2], 0, n[0])); e = e / (np.linalg.norm(e) or 1); v = np.cross(n, e) if not up else None
        for q, _ in g:
            uv = [(b.dot(e) / t, b.dot(v) / t) for b in q] if n[1] > .5 else [(b.dot(e) / t + x * .013, b[1] / t + z * .011) for b in q]; sh = [tone * (.60 + .42 * max(0, min(1, (b[1] - y0) / max(6, H * .8)))) * (.94 + .1 * n[0]) for b in q]; k.tri(mt, [tuple(b) for b in q], uv, sh)
    if PEND is not None: HUL.append(h.equations)
    if top is not None: top.append([round(x + lx, 1), round(y1 - abs(tx) * w * .1 - abs(tz) * d * .1, 1), round(z + lz, 1), round(min(w, d) * (1 - taper - .1 - peak) * .36, 1)])
AT = {}
def cluster(n, sd, main, m, spread, lo, hi, size, **kw):
    """main slabs plus m lower ones around the foot"""
    global PEND, BIG; PEND, BIG = [], 60; HUL.clear()
    k = Q.M(n); r = random.Random(sd); T = []
    for x, z, w, d, h, yaw in main: slab(k, r, x, z, w, d, -24, h, yaw, tone=r.uniform(.92, 1.06), top=T, **kw)
    for i in range(m): a = 2 * math.pi * (i + r.uniform(-.3, .3)) / m; q = r.uniform(.82, 1.05); w = r.uniform(*size); slab(k, r, math.cos(a) * spread[0] * q, math.sin(a) * spread[1] * q, w, w * r.uniform(.7, 1.2), -24, r.uniform(lo, hi) * (1 if i % 2 else .55), r.uniform(0, 90), tone=r.uniform(.86, 1.05), top=T, **kw)
    print('LEDGES', n, ledges(k)); PEND = None
    AT[n] = T
def cliff(n, sd, W, D_, h0, h1, m):
    """rock wall W wide: three rows of slabs, front (negative z) lowest, broken skyline, no gaps between them"""
    global PEND, BIG; PEND, BIG = [], 300; HUL.clear(); k = Q.M(n); r = random.Random(sd); T = []
    for row, (z, a, b) in enumerate(((-.62, .30, .62), (-.12, .60, .95), (.42, .72, 1.0))):
        x = -W; q = m + row
        for i in range(q): w = 2 * W / q; hh = (h0 + (h1 - h0) * r.random() ** 1.25) * r.uniform(a, b); slab(k, r, -W + w * (i + .5), z * D_ + r.uniform(-.16, .16) * D_, w * r.uniform(1.35, 1.75), D_ * r.uniform(.70, 1.0), -24, hh, r.uniform(-30, 30), tone=r.uniform(.84, 1.05), taper=r.uniform(.08, .30), top=T, tilt=.36 if row == 0 else r.uniform(.3, .75), peak=0 if row == 0 else r.choice((0, .10, .24)))
    for i in range(m): w = W / m; slab(k, r, r.uniform(-.8, .8) * W, r.uniform(.0, .5) * D_, w * r.uniform(1.5, 2.1), w * r.uniform(1.4, 2.0), -24, h1 * r.uniform(.70, .98), r.uniform(0, 90), tone=r.uniform(.84, 1.0), taper=r.uniform(.24, .40), tilt=.7, peak=r.uniform(.10, .28))
    print('LEDGES', n, ledges(k)); PEND = None
    AT[n] = T
def mount(n, sd, R, H, m):
    """closed mountain: ridged relief on a grid, skirt and floor, cut into rock faces and dark green shoulders"""
    k = Q.M(n); r = random.Random(sd); G = np.random.default_rng(sd).random((40, 40)); A, B = 26, 20
    def no(x, z, f): u, v = x * f + 7.3, z * f + 5.1; i, j = math.floor(u), math.floor(v); p, q = u - i, v - j; p, q = p * p * (3 - 2 * p), q * q * (3 - 2 * q); g = lambda s, t: G[s % 40, t % 40]; return (g(i, j) * (1 - p) + g(i + 1, j) * p) * (1 - q) + (g(i, j + 1) * (1 - p) + g(i + 1, j + 1) * p) * q
    pk = [(0, 0, 1.0)] + [(r.uniform(-.75, .75), r.uniform(-.35, .35), r.uniform(.45, .78)) for _ in range(m // 3)]; P = {}
    for i in range(A + 1):
        for j in range(B + 1):
            u, v = i / A * 2 - 1, j / B * 2 - 1; x, z = (u + r.uniform(-.03, .03)) * R * 1.35, (v + r.uniform(-.03, .03)) * R; e = max(q * max(0, 1 - math.hypot((u - a_) * 1.15, (v - b_) * .95) * (1.0 + .25 / q)) for a_, b_, q in pk); w = 1 - abs(2 * no(x, z, 3.2 / R) - 1); y = H * (e ** .80) * (.50 + .50 * w + .22 * no(x, z, 7 / R)) + H * .16 * (no(x, z, 11 / R) - .5) * min(1, e * 4); P[i, j] = (x, y - 24 if e > 0 else -30.0, z)
    for i in range(A):
        for j in range(B):
            q = [P[i, j], P[i, j + 1], P[i + 1, j + 1], P[i + 1, j]]
            if max(v[1] for v in q) <= -29.9: continue
            for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])) if (i + j) % 2 else ((q[0], q[1], q[3]), (q[1], q[2], q[3])):
                N = np.cross(np.subtract(t[1], t[0]), np.subtract(t[2], t[0])); N = N / (np.linalg.norm(N) or 1); mt = 'moss' if N[1] > .80 and max(v[1] for v in t) < H * .55 else 'basalt'; tl = 40 if mt == 'moss' else 90; k.tri(mt, t, [(v[0] / tl, v[2] / tl) if mt == 'moss' else ((v[0] + v[2] * .7) / tl, v[1] / tl) for v in t], [.72 + .3 * max(0, min(1, v[1] / H)) for v in t])
    k.quad('basalt', [(-R * 1.4, -30.2, -R * 1.05), (R * 1.4, -30.2, -R * 1.05), (R * 1.4, -30.2, R * 1.05), (-R * 1.4, -30.2, R * 1.05)], [(0, 0), (1, 0), (1, 1), (0, 1)], .5)
def rocks():
    cluster('pil_a', 3, [(0, 0, 25, 22, 102, 12), (13, -6, 19, 17, 74, 38), (-11, 7, 17, 19, 57, -8)], 6, (18, 15), 14, 38, (11, 17)); cluster('pil_b', 8, [(0, 0, 32, 28, 140, 8), (-17, -8, 25, 22, 104, 30), (16, 9, 24, 26, 82, -14), (3, 18, 20, 18, 60, 20)], 7, (27, 23), 16, 46, (14, 22)); cluster('pil_c', 13, [(0, 0, 17, 16, 66, 20), (-9, 5, 13, 14, 44, -10)], 5, (13, 11), 8, 26, (8, 12))
    cliff('cliff_a', 21, 74, 40, 74, 150, 3); cliff('cliff_b', 22, 62, 36, 54, 104, 3); cliff('cliff_c', 23, 82, 42, 92, 205, 4)
    for n, sd, R, H, m in (('mount_a', 31, 235, 300, 15), ('mount_b', 35, 215, 345, 12), ('mount_c', 33, 255, 245, 18)): mount(n, sd, R, H, m)
    for n, sd, w, h, m in (('bould_a', 41, 7, 4.6, 3), ('bould_b', 42, 12, 8.4, 4), ('bould_c', 43, 4.4, 2.4, 2)):
        k = Q.M(n); r = random.Random(sd)
        for i in range(m): a = 2.4 * i + .7; q = w * (.0 if i == 0 else .46); s = w * (1 if i == 0 else r.uniform(.5, .72)); slab(k, r, math.cos(a) * q, math.sin(a) * q * .8, s, s * r.uniform(.72, .92), -h * .5, h * (1 if i == 0 else r.uniform(.42, .7)), r.uniform(0, 90), tilt=.28, taper=.26, peak=.14, tile=20, mossy=2, tone=r.uniform(.95, 1.08))
if __name__ == '__main__':
    rocks(); info = Q.glb(D + '/exp/rocks.glb'); json.dump(dict(pos=info, at=AT), open(D + '/exp/rocks.json', 'w')); print({n.split('__')[0]: sum(v[6] for m, v in info.items() if m.split('__')[0] == n.split('__')[0]) for n in info}); print('TOP', json.dumps({n: AT[n] for n in AT if n.startswith('pil')}))
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (1500, 900), (176, 190, 198)); d = ImageDraw.Draw(im); L = np.array((-.45, .7, -.55))
    for c, n in enumerate(('pil_a', 'pil_b', 'pil_c', 'bould_b', 'bould_a', 'cliff_a', 'cliff_c', 'mount_a', 'mount_b')):
        F = [(t[0], mt, t[3]) for mt, l in Q.M.all[n].m.items() for t in l]; P = np.array([v for f in F for v in f[0]]); s = min(270 / np.ptp(P[:, 0]), 270 / (P[:, 1].max() + 4)); ox, oy = (c % 5) * 300 + 150, 420 if c < 5 else 860; ya = .5; e = lambda v: (v[0] * math.cos(ya) + v[2] * math.sin(ya), v[1] + .12 * v[2], -v[0] * math.sin(ya) + v[2] * math.cos(ya))
        if c >= 5: ox = 190 + (c - 5) * 370; s *= 1.1
        for f, mt, nn in sorted(F, key=lambda f: -sum(e(v)[2] for v in f[0])):
            if e(nn)[2] > .35: continue
            g = max(.25, min(1.2, .5 + .6 * float(np.dot(nn, L)))); col = (94, 116, 84) if mt == 'moss' else (112, 122, 130); d.polygon([(ox + e(v)[0] * s, oy - max(e(v)[1], -4) * s) for v in f], fill=tuple(int(q * g) for q in col))
    im.save(D + '/chk/_rocks.jpg', quality=88)
