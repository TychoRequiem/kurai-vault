"""Loose eye (EyeTemplate). python items_eye.py = textures; blender = mesh. Front of the eye is -z; uv is polar: centre = pupil, rim = nerve."""
import sys, os, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
TH = [0, 5, 11, 17, 23, 29, 38, 50, 66, 84, 102, 120, 138, 153, 166]; END = 200     # degrees; 166..200 = nerve
if 'bpy' not in sys.modules and not any('blender' in a.lower() for a in sys.orig_argv[:1]):
    import numpy as np
    from items_kit import Atlas
    from scipy.ndimage import gaussian_filter as G, map_coordinates as MC
    A = Atlas('eye', 512, 5)
    def eye(U, V, n):
        x, y = U - .5, V - .5; t = np.hypot(x, y) / .49 * END; a = np.arctan2(y, x); H = U.shape[0]
        s = lambda lo, hi: np.clip((t - lo) / (hi - lo), 0, 1) ** 2 * (3 - 2 * np.clip((t - lo) / (hi - lo), 0, 1))
        m = lambda p, q, k: p + (q - p) * k[..., None]
        col = np.zeros((H, H, 3)) + np.array([.80, .765, .70]); col = m(col, np.array([.70, .50, .42]), s(70, 165) * .75); col *= (1 + .035 * n(14))[..., None]
        r = np.random.default_rng(9); vein = np.zeros((H, H))                        # veins: thin wandering lines from the back towards the iris
        def walk(ang, st, en, w):
            q = st; 
            while q > en:
                q -= .5; ang += r.normal() * .55 / max(q, 20); w *= .9965; R = q / END * .49 * H
                cx, cy = H / 2 + R * math.cos(ang), H / 2 - R * math.sin(ang); k = max(1, int(w * 2.5)); X0, Y0 = int(cx), int(cy); yy, xx = np.mgrid[Y0-k-1:Y0+k+2, X0-k-1:X0+k+2]
                d = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (w * w))); vein[Y0-k-1:Y0+k+2, X0-k-1:X0+k+2] = np.maximum(vein[Y0-k-1:Y0+k+2, X0-k-1:X0+k+2], d)
                if r.random() < .010 and w > 1.0 and q > en + 15: walk(ang + r.choice([-1, 1]) * .10, q, en + r.uniform(0, 25), w * .7)
        for i in range(17): walk(i / 17 * 2 * math.pi + r.normal() * .1, 165, r.uniform(38, 78), r.uniform(1.6, 2.8))
        col = m(col, np.array([.46, .09, .07]), vein * (.35 + .5 * s(35, 110)))
        fib = np.interp(a, np.linspace(-math.pi, math.pi, 400), G(r.normal(size=400), 1.2, mode='wrap')); iris = np.array([.20, .13, .075]) * (1 + .9 * fib[..., None]); iris = m(iris, np.array([.36, .24, .12]), (1 - s(9, 17)) * .6)
        iris = m(iris, np.array([.035, .025, .02]), s(17, 22)); col = m(iris, col, s(21, 24)); col = m(np.zeros((H, H, 3)) + .008, col, s(8, 9.5))
        ner = np.array([.40, .16, .12]) * (1 + .35 * np.sin(a * 7)[..., None]) * (1 + .08 * n(5))[..., None]; col = m(col, ner, s(158, 168)); col = m(col, np.array([.22, .04, .035]), s(188, 197))
        return col, 0, .16 + .12 * s(24, 90) + .25 * s(160, 170), vein * 1.2 + s(160, 170) * np.sin(a * 7) * 1.5
    A.put((0, 0, 512, 512), eye); A.save(); print('TEX ok')
else:
    from items_kit import *
    class M: v = []; f = []; uv = []
    b = M(); n = 20; R = .2; rows = []
    for t in TH: q = math.radians(t); k = R + (.012 * (1 - t / 27) ** .5 if t < 27 else 0); rows.append((t, k * math.sin(q), -k * math.cos(q), 0))
    z = rows[-1][2]; rows += [(171, .043, z + .03, 0), (182, .037, z + .09, .012), (193, .040, z + .145, .034), (200, .004, z + .15, .036)]
    P = lambda i, j: (rows[i][1] * math.cos(2 * math.pi * j / n), rows[i][1] * math.sin(2 * math.pi * j / n) - rows[i][3], rows[i][2])
    Q = lambda i, j: (.5 + .49 * rows[i][0] / END * math.cos(2 * math.pi * j / n), .5 + .49 * rows[i][0] / END * math.sin(2 * math.pi * j / n))
    for i in range(len(rows) - 1):
        for j in range(n):
            c = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)] if i else [(0, 0), (1, j + 1), (1, j)]
            b.f.append(tuple(range(len(b.v), len(b.v) + len(c)))); b.v += [P(*e) if e[0] else (0, 0, rows[0][2]) for e in c]; b.uv.append([Q(*e) for e in c])
    a = sys.argv[sys.argv.index('--') + 1:]; start(); o = build('Eye', b, material('eye'), None, angle=70)
    if 'export' in a: export([o], 'eye')
    else: preview([o], 'chk_item.jpg', cols=4, res=(1600, 420), turns=((0, 180, 0), (15, 140, 0), (10, 60, 0), (-10, 20, 0)))
