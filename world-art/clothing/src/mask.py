"""Blank porcelain mask, three shapes, as a real shell around the head (radius .60, front = -z). python mask.py [a b c] -> checks/mask_*.jpg ; python mask.py export <shape>"""
import os, sys, numpy as np
from scipy.spatial import Delaunay
from scipy.ndimage import gaussian_filter as gf
from PIL import Image, ImageDraw
from geo import Mesh, glb
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W, H = 1024, 512; TH = np.radians(104); YT, YB = .50, -.62
G = lambda x, s: np.exp(-(x / s) ** 2); SS = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def spline(P, n):      # smooth curve through half outline points
    from scipy.interpolate import PchipInterpolator
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; t = np.linspace(0, d[-1], n); return np.stack([PchipInterpolator(d, P[:, i])(t) for i in (0, 1)], 1)
# outline right half: (angle in degrees, y) from top centre to chin centre. eyes: corner list on the right side, inner corner first, clockwise
S = {
 'a': dict(out=[(0, .425), (24, .425), (48, .395), (66, .32), (76, .20), (77, .06), (68, -.07), (55, -.21), (40, -.34), (25, -.45), (11, -.525), (0, -.54)],      # calm: almond eyes, soft brow, no mouth
           eye=[(10.5, .022), (18, .070), (27, .095), (36, .097), (45.5, .082), (38, .046), (29, .022), (19, .012)], brow=(.158, .030, .030), nose=(.062, .72), cheek=.026, chin=.030, crest=0, mouth=0),
 'b': dict(out=[(0, .395), (14, .41), (38, .425), (62, .40), (82, .33), (88, .21), (78, .08), (68, -.06), (56, -.20), (42, -.335), (25, -.462), (10, -.548), (0, -.566)],   # stern: brow in a V, long temples, pointed chin
           eye=[(10, -.012), (18, .040), (28, .084), (38, .112), (49, .130), (42, .078), (32, .032), (20, -.002)], brow=(.128, .046, .075), nose=(.066, .66), cheek=.044, chin=.040, crest=0, mouth=0),
 'c': dict(out=[(0, .465), (9, .435), (28, .39), (50, .375), (69, .31), (78, .18), (75, .03), (65, -.10), (52, -.24), (37, -.375), (20, -.485), (8, -.545), (0, -.556)],   # veiled: thin eyes, ridge over the forehead, small mouth
           eye=[(10.5, .034), (19, .064), (28, .080), (38, .084), (47, .076), (39, .052), (29, .040), (19, .030)], brow=(.150, .036, .036), nose=(.060, .70), cheek=.032, chin=.034, crest=1, mouth=1)}
def radius(s, th, y):
    """distance from the head's middle line: oval front, then brow, nose, eye hollows, cheeks, mouth and chin"""
    q = np.abs(np.degrees(th)); c = np.cos(np.clip(th, -1.57, 1.57)); r = .628 + .046 * np.clip(c, 0, 1) ** 1.6
    r = r - .055 * SS(.18, .46, y) * (.45 + .55 * c) - .052 * SS(-.24, -.55, y) - .034 * SS(-.14, -.34, y) * SS(10, 34, q) + .012 * SS(-.1, -.4, y) * G(q, 30)       # leans back at the forehead and the chin
    by, ba, slope = s['brow']; yb = by + slope * (q - 12) / 34; r += ba * np.where(y > yb, G(y - yb, .085), G(y - yb, .040)) * SS(4, 13, q) * SS(66, 44, q)
    r -= .026 * G(q - 28, 17) * np.where(y > .06, G(y - .06, .055), G(y - .06, .085))
    h, w = s['nose']; ny = np.clip((.17 - y) / .29, 0, 1); hw = (5.6 + 5.6 * ny ** 1.6) * w; r += h * (.30 + .70 * ny ** 1.2) * SS(.27, .10, y) * SS(-.170, -.105, y) * np.exp(-(q / hw) ** 2)
    r += .016 * SS(.24, .16, y) * SS(-.02, .10, y) * G(q, 9); ck = -.075 - .0016 * (q - 38); r += s['cheek'] * G(q - 41, 17) * np.where(y > ck, G(y - ck, .055), G(y - ck, .12))
    if s['crest']: r += .026 * np.exp(-(q / 3.4) ** 2) * SS(.13, .26, y)
    r += .010 * G(q, 18) * G(y + .262, .07); r -= s['mouth'] * .015 * G(y + .262 - .00005 * q ** 2, .012) * SS(15, 9, q); r += s['chin'] * G(q, 17) * G(y + .425, .08)
    return r
def loops(s, n=33):
    o = spline(s['out'], n); o = np.vstack([o, (o * [-1, 1])[1:-1][::-1]]); e = np.vstack([s['eye'], s['eye'][:1]]); P = []
    for i in range(len(e) - 1): P += [np.array(e[i]) + (np.array(e[i + 1]) - e[i]) * f for f in (0, .34, .67)]
    e = np.array(P, float); return o, e, (e * [-1, 1])[::-1]
def inside(P, L):
    x, y = P[:, 0][:, None], P[:, 1][:, None]; a, b = L, np.roll(L, -1, 0); s = (a[:, 1] > y) != (b[:, 1] > y); d = np.where(b[:, 1] == a[:, 1], 1e-12, b[:, 1] - a[:, 1]); return ((s & (x < (b[:, 0] - a[:, 0]) * (y - a[:, 1]) / d + a[:, 0])).sum(1) % 2) == 1
def uv(th, y): return np.stack([W / 2 - th / TH * (W / 2 - 6), 6 + (YT - y) / (YT - YB) * 400], -1)       # +x (wearer's right) is on the left of the picture
def pos(th, y, r): return np.stack([np.sin(th) * r, y + 0 * th, -np.cos(th) * r], -1)
def build(k):
    s = S[k]; o, e1, e2 = loops(s); sc = np.array([.0112, 1.0]); D = lambda A: A * sc; M = Mesh('Mask', 'Head')
    pts = [o, e1, e2]; ring = lambda L, f: (L - L.mean(0)) * f + L.mean(0); pts += [ring(e1, 1.32), ring(e2, 1.32)]; pin = np.vstack(pts)
    gx, gy = [], []
    for j, y in enumerate(np.arange(.44, -.60, -.050)):
        qs = [0, 4.5, 9, 14, 20, 27, 34, 41, 49, 57, 65, 73, 80]; qs = [q + (2.4 if j % 2 and q > 14 else 0) for q in qs]
        for q in sorted({-q for q in qs} | set(qs)): gx.append(q); gy.append(y)
    for y in (.15, .125, -.10, -.125, -.15, -.178, -.245, -.262, -.28):
        for q in (0, 5, 10, 16): gx += [q, -q] if q else [q]; gy += [y, y] if q else [y]
    g = np.array([gx, gy]).T; g = g[inside(D(g), D(ring(o, .965)))]
    from scipy.spatial import cKDTree
    ok = cKDTree(D(pin)).query(D(g))[0] > .026; g = g[ok]; ok = ~inside(D(g), D(ring(e1, 1.32))) & ~inside(D(g), D(ring(e2, 1.32))); g = g[ok]
    keep = [];                                                                                       # thin out
    for p in D(g):
        if all((p[0] - a[0]) ** 2 + (p[1] - a[1]) ** 2 > .024 ** 2 for a in keep): keep.append(p)
    P = np.vstack([D(pin), keep]); t = Delaunay(P).simplices; c = P[t].mean(1); t = t[inside(c, D(o)) & ~inside(c, D(e1)) & ~inside(c, D(e2))]
    a = P / sc; th, y = np.radians(a[:, 0]), a[:, 1]; V = pos(th, y, radius(s, th, y)); n = np.cross(V[t[:, 1]] - V[t[:, 0]], V[t[:, 2]] - V[t[:, 0]]); m = V[t].mean(1) * [1, 0, 1]; fl = (n * m).sum(1) < 0; t[fl] = t[fl][:, ::-1]
    M.add(V, uv(th, y), t)
    def wall(L, r1, dv, cen, inward):          # edge of the shell, folded towards the head
        L = np.vstack([L, L[:1]]); th, y = np.radians(L[:, 0]), L[:, 1]; A = pos(th, y, radius(s, th, y)); q = L if cen is None else (L - cen) * dv + cen; B = pos(np.radians(q[:, 0]), q[:, 1], r1(q)); U = uv(th, y); Ub = uv(np.radians(q[:, 0]), q[:, 1])
        n = len(L); F = [];
        for i in range(n - 1): F += [(i, i + 1, n + i + 1), (i, n + i + 1, n + i)]
        F = np.array(F); X = np.vstack([A, B]); N = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]]); C = X[F].mean(1); mid = A.mean(0); out = ((C - mid) * N).sum(1) * (-1 if inward else 1)
        if out.sum() < 0: F = F[:, ::-1]
        M.add(X, np.vstack([U, U * .0 + Ub]), F); return B, q
    hr = lambda q: np.where(q[:, 1] < -.40, .57 - .35 * (-.40 - q[:, 1]), np.where(q[:, 1] > .40, .58, .598))
    wall(o, hr, .985, np.array([0, -.05]), False)
    for L in (e1, e2):
        B, q = wall(L, lambda q: np.full(len(q), .612), .90, L.mean(0), True); c = L.mean(0); n = len(B) - 1; th = np.radians(c[0]); X = np.vstack([B[:-1], pos(th, c[1], np.array(.612))[None]]); F = np.array([(i, (i + 1) % n, n) for i in range(n)]); N = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]])
        if (N * X[F].mean(1) * [1, 0, 1]).sum() < 0: F = F[:, ::-1]
        M.add(X, np.tile([40, 470], (n + 1, 1)), F)                                                   # dark floor behind the opening
    # cord round the back of the head with a flat knot and two short ends
    sd = np.radians(np.interp(.13, [-.08, .06, .20, .32], [68, 74, 72, 62]) - 5); p = np.linspace(sd, 2 * np.pi - sd, 19); u = 90 + np.linspace(0, 1, 19) * 800; row = lambda r, y: np.stack([np.sin(p) * r, np.full(19, y) + .02 * np.cos(p), -np.cos(p) * r], 1)
    M.grid([row(.598, .152), row(.626, .146), row(.626, .114), row(.598, .108)], u, [440, 446, 474, 480], flip=True)
    M.box((0, .11, .62), (.12, .085, .045), (900, 440, 44, 40), rot=np.diag([-1., 1, -1]), taper=.72)
    for q, L in ((1, .30), (-1, .24)):
        yy = np.linspace(.10, .10 - L, 4); x = q * (.02 + .30 * (.10 - yy)); z = .655 + .03 * np.sin((.10 - yy) * 9); l, r = np.stack([x - .022, yy, z], 1), np.stack([x + .022, yy, z], 1); P = np.stack([l, r], 1)
        M.grid(P, [90, 118], 440 + (.10 - yy) * 160, flip=False); M.grid(P[:, ::-1], [90, 118], 440 + (.10 - yy) * 160, flip=False)
    M.f0 = np.cumsum([0] + [len(x) for x in M.v]); ps = []                                                      # every surface keeps its own normals: clean edge between shell and rim
    for i in range(len(M.v)):
        q = Mesh('p', 'Head'); q.v, q.uv, q.f, q.g, q.n = [M.v[i]], [M.uv[i]], [M.f[i] - M.f0[i]], [], len(M.v[i]); q.finish(75 if i < 1 else 60); ps.append(q)
    k0 = np.cumsum([0] + [len(q.V) for q in ps]); M.V, M.N, M.UV = (np.vstack([getattr(q, a) for q in ps]) for a in ('V', 'N', 'UV')); M.F = np.vstack([q.F + k for q, k in zip(ps, k0)]); M.lo, M.hi = M.V.min(0), M.V.max(0); M.center = (M.lo + M.hi) / 2; return M
def tex(k, seed=4):
    s = S[k]; rng = np.random.default_rng(seed); px, py = np.meshgrid(np.arange(W) + .5, np.arange(H) + .5); th = -(px - W / 2) / (W / 2 - 6) * TH; y = YT - (py - 6) / 400 * (YT - YB); r = radius(s, th, y)
    o, e1, e2 = loops(s); k_ = 2; im = lambda L, f=1: np.asarray((lambda I: (ImageDraw.Draw(I).polygon([tuple(p * k_) for p in uv(np.radians(L[:, 0]), L[:, 1])], fill=255), I.resize((W, H), Image.LANCZOS))[1])(Image.new('L', (W * k_, H * k_))), float) / 255
    mo, me = im(o), np.maximum(im(e1), im(e2)); no = lambda q, a=1: (lambda z: z / z.std() * a)(gf(rng.standard_normal((H, W)), q))
    ao = sum(w * (gf(r, q, mode='nearest') - r) for q, w in ((5, 1.1), (12, 1.0), (28, .8))); sh = 1 - np.clip(ao * 10, -.08, .34)
    base = np.array([.93, .915, .87]) * (1 + .010 * no(30) + .006 * no(7))[..., None]; sh -= .30 * np.clip(gf(me, 7) - .0, 0, 1) * (1 - me) + .16 * np.clip(gf(me, 18) * 2, 0, 1)
    edge = np.clip(1 - gf(mo, 3) , 0, 1) * mo; wear = np.clip(edge * 2.0 + .30 * no(3) - .50, 0, 1) * mo * np.clip(gf(1 - mo, 5) * 6, 0, 1)                              # rubbed edge, a few chips
    c = base * sh[..., None] * np.where(sh[..., None] < 1, 1, 1); warm = np.clip(1 - sh, 0, 1)[..., None]; c = c * (1 - warm * [.0, .10, .24])
    c = c * (1 - .28 * wear[..., None] * [.5, .8, 1.1]); cr = Image.new('L', (W * 2, H * 2)); D = ImageDraw.Draw(cr)
    for (a, yy), n, d in (((52, .30), 7, (-.6, -1)), ((-47, -.18), 6, (.5, -1)), ((58, -.02), 4, (-1, -.2)), ((-30, .37), 5, (.3, -1))):   # hairline cracks from the edge
        q = uv(np.radians(a), yy) * 2; dr = np.array([-d[0], -d[1]]) * 13
        for i in range(n): q2 = q + dr + rng.normal(0, 7, 2); D.line([tuple(q), tuple(q2)], fill=int(190 - 130 * i / n), width=2); q = q2
    cr = np.asarray(cr.resize((W, H), Image.LANCZOS), float) / 255; c *= 1 - .42 * cr[..., None]
    st = np.clip(no(2.6) - 3.3, 0, 1) * .22; c *= 1 - st[..., None]; c = c * (1 - me[..., None]) + np.array([.045, .04, .042]) * me[..., None]
    c[455:490, 20:62] = [.03, .028, .03]; cord = np.array([.30, .235, .20]) * (1 + .16 * np.sin((px + py * 1.4) * .55) + .05 * no(1.5))[..., None]; z = (py > 432) & (px > 80); c[z] = cord[z]
    hh = r * 420 + 0; hgt = gf(no(7, .16), .6) - cr * 1.6 - wear * .5; hgt = np.where(z, 1.6 * np.sin((px + py * 1.4) * .55), hgt); gx, gy = np.gradient(gf(hgt, .7))[1], np.gradient(gf(hgt, .7))[0]; N = np.dstack([-gx * .5, gy * .5, np.ones_like(gx)]); N /= np.linalg.norm(N, axis=2, keepdims=True)
    ro = np.clip(.36 + .10 * no(20, .5) * .3 + .30 * wear + .35 * cr + .2 * warm[..., 0], .28, .9); ro = np.where(z, .92, ro); ro[me > .5] = .9
    return np.clip(c, 0, 1), N * .5 + .5, ro, (mo > .5) & (me < .5)
def shots(k):
    from preview import render, head_mesh
    M = build(k); c, n, ro, _ = tex(k); T = M.preview(np.dstack([c, np.ones((H, W))])); sk = np.array([.80, .62, .49]); out = Image.new('RGB', (4 * 420, 460))
    for i, (yw, pt) in enumerate(((0, 2), (38, 6), (88, 4), (180, 6))): out.paste(render(head_mesh(sk), yaw=yw, pitch=pt, size=(420, 460), center=(0, 1.58, 0), span=1.62, tris=[T]), (i * 420, 0))
    out.save(f'{R}/checks/mask_{k}.jpg', quality=92); print(k, M.tris, [round(float(x), 4) for x in M.center], M.lo.round(3), M.hi.round(3), flush=True)
if __name__ == '__main__':
    if sys.argv[1:2] == ['export']:
        sys.path.insert(0, R + '/src/v1'); from cloth import pre
        for k in sys.argv[2:]:
            M = build(k); glb([M], f'{R}/models/kurai_mask_{k}.glb', atlas=np.array([W, H])); c, n, ro, m = tex(k); s = lambda a, x: Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('u1')).save(f'{R}/models/kurai_mask_{k}_{x}.png')
            im = np.dstack([pre(c * [.84, .84, .86]), m.astype(float)]); s(im, 'color'); s(n, 'normal'); s(ro, 'rough'); print(k, M.tris, [round(float(x), 4) for x in M.center])
    else:
        for k in sys.argv[1:] or 'abc': shots(k)