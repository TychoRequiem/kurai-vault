# Rising Thorns: three stone thorns, about 5 high, broad foot, big flat breaks, one true point that bends forward (+y here, -Z in Roblox).
# python thorn.py   -> ingame/thorn/*.tri, view.png ; then python tools/vfx_mesh.py ingame/thorn jutsufx/ink/thorn     (no Blender needed)
import os
import numpy as np
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, "ingame", "thorn"); os.makedirs(O, exist_ok=True)
TALL = 5.0

def thorn(seed, sides, foot, bend):
    g = np.random.default_rng(seed)
    ang = np.sort((np.arange(sides) + g.uniform(-.24, .24, sides)) / sides * 2 * np.pi)
    side = g.uniform(.86, 1.16, sides)                       # some faces broad, some narrow
    lev = np.array([0, .16, .36, .58, .8]) + np.r_[0, g.uniform(-.03, .03, 4)]
    rings = []
    for k, z in enumerate(lev):
        r = foot * (1 - z) ** .82 * (1.08 if k == 0 else 1)
        rr = r * side * g.uniform(.9, 1.1, sides)            # each break sits a little deeper or higher
        a = ang + z * .35
        zz = z * TALL + (0 if k == 0 else 1) * g.uniform(-.2, .2, sides)
        rings.append(np.c_[np.cos(a) * rr, np.sin(a) * rr + bend * z ** 2, zz])
    tip = np.array([g.uniform(-.05, .05), bend, TALL]); tri = []
    for k in range(len(rings) - 1):
        A, B = rings[k], rings[k + 1]
        for i in range(sides):
            j = (i + 1) % sides
            if g.random() < .5: tri += [(A[i], A[j], B[j]), (A[i], B[j], B[i])]
            else: tri += [(A[i], A[j], B[i]), (A[j], B[j], B[i])]
    for i in range(sides): tri.append((rings[-1][i], rings[-1][(i + 1) % sides], tip))
    c = rings[0].mean(0)
    for i in range(sides): tri.append((rings[0][(i + 1) % sides], rings[0][i], c))
    return np.array(tri)

def view(T, turn, w, h):
    im = Image.new("RGB", (w, h), (96, 66, 50)); d = ImageDraw.Draw(im)
    c, s = np.cos(turn), np.sin(turn); R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]); P = T @ R.T
    n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; L = np.array([-.5, -.6, .62])
    for k in np.argsort(-P[:, :, 1].mean(1)):
        if n[k, 1] > 0: continue
        v = 50 + 150 * max(0, n[k] @ L); q = [(w / 2 + p[0] * h / 6, h - 18 - p[2] * h / 6) for p in P[k]]; d.polygon(q, fill=(int(v), int(v * .92), int(v * .84)))
    return im

W = []
for i, a in enumerate(((11, 6, .92, .75), (27, 7, .84, .5), (46, 5, .98, .95))):
    T = thorn(*a); rows = []
    for t in T:
        n = np.cross(t[1] - t[0], t[2] - t[0]); n = n / (np.linalg.norm(n) + 1e-9)
        for p in t: rows.append((*p, *n, p[0] + p[2] * .3, p[1] + p[2] * .3))
    np.savetxt(os.path.join(O, "thorn%d.tri" % i), np.array(rows), "%.5f"); print("thorn%d" % i, len(T), "tris", T.reshape(-1, 3).min(0).round(2), T.reshape(-1, 3).max(0).round(2))
    W.append([view(T, x, 230, 380) for x in (0, 1.57, 3.5)])
out = Image.new("RGB", (230 * 9, 380)); [out.paste(m, (230 * (i * 3 + k), 0)) for i, r in enumerate(W) for k, m in enumerate(r)]; out.save(os.path.join(O, "view.png"))
