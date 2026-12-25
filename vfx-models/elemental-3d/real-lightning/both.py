# A bit of both (owner, 25 December): the natural paths, fine branches and glow of bolt.py under bold anime strokes of anime.py.
#   python both.py bolts|ground|crown|sheet
import sys, os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
import bolt as B, anime as A, game as G

A.OUT = os.path.join(B.HERE, "both")
os.makedirs(A.OUT, exist_ok=True)
BANDS = [(2.5, (22, 72, 246), 0.88), (1.8, (70, 158, 255), 1.0), (1.35, (176, 228, 255), 1.0), (1.0, (255, 255, 255), 1.0)]


def lively(parts, rng, amp):
    """Gives the straight pieces back the small zigzag of the real channel; thorns stay straight."""
    out = []
    for p, w in parts:
        if len(p) > 2:
            for _ in range(2):
                d = np.diff(p, axis=0)
                m = (p[:-1] + p[1:]) / 2 + np.stack([-d[:, 1], d[:, 0]], 1) * rng.normal(0, amp, (len(d), 1))
                q, v = np.empty((len(p) * 2 - 1, 2)), np.empty(len(p) * 2 - 1)
                q[::2], q[1::2], v[::2], v[1::2] = p, m, w, (w[:-1] + w[1:]) / 2 * rng.uniform(0.8, 1.15, len(m))
                p, w = q, v
        out.append((p, w))
    return out


def melt(parts, fine, size, off, glow):
    """fine: rgb light of the realistic layer. The bold strokes lie over it, their bands melted a little into each other."""
    rgb, al = A.paint(parts, size, off, glow, BANDS)
    pre = np.dstack([rgb * al[..., None], al])
    pre = np.dstack([gaussian_filter(pre[..., i], 0.9) for i in range(4)])
    fa = np.clip(fine.max(-1), 0, 1)
    out_a = pre[..., 3] + fa * (1 - pre[..., 3])
    out = pre[..., :3] + fine * (1 - pre[..., 3:4])
    return np.clip(out / np.maximum(out_a, 1e-4)[..., None], 0, 1), out_a


def upright(xy, tip):
    """Takes the lean out of a tree, so it stays in the picture and strikes the middle."""
    y = xy[:, 1] / xy[tip, 1]
    out = xy.copy()
    out[:, 0] -= xy[tip, 0] * y - (1 - y) * 0
    return out


def bolts():
    size = (512, 1024)
    side = np.clip(np.minimum(np.arange(512), np.arange(512)[::-1]) / 90, 0, 1)[None]
    for tag, seed in {"0": 4, "1": 1, "2": 3}.items():
        xy, parent = B.sky(seed)
        tip = int(np.argmax(xy[:, 1]))
        xy = upright(xy, tip)
        k = size[1] / xy[tip, 1]
        off = np.array([256.0, 0.0])
        rng = np.random.default_rng(seed)
        runs = B.chains(parent, tip)
        fine = B.develop(B.shine(B.lines(runs, xy, size, k, off, seed, main=0.9, branch=0.62, least=0.012, thick=3.4), 1.1, 0.7), 1.1)
        parts = lively(A.strokes(xy, parent, tip, rng, 6.4, 1.7, 0.08, 8, 0.4, k), rng, 0.10)
        rgb, al = melt(parts, fine, size, off, 0.9)
        A.store(rgb, al * side, "bolt" + tag)
        thin = B.develop(B.shine(B.lines(runs, xy, size, k, off, seed, main=0.7, branch=0.16, least=0.06, thick=2.4), 0.9, 0.4), 1.0)
        rgb, al = melt([(p, w * 0.40) for p, w in parts[:1]], thin, size, off, 0.6)
        A.store(rgb, al * side, "core" + tag)
        rgb, al = melt([(p, w * 0.32) for p, w in parts[:1]], thin * 0.5, size, off, 0.12)
        y = gaussian_filter(rng.normal(size=1024), 11)
        y = (y - y.min()) / np.ptp(y)
        A.store(rgb, al * np.clip((y - 0.34) * 2.6, 0, 1)[:, None] * side, "ember" + tag)


def star(cell, foot, many, wide, power, glow, cut=1.0, tol=4.0, near=0.8, air=0.4):
    fine = B.develop(B.shine(G.arms([(s, a, l, 1.0) for s, a, l in many], cell, foot, cut, 1.7, power, 0.01), near, air), 1.0)
    rng = np.random.default_rng(many[0][0])
    parts = []
    for seed, ang, long in many:
        xy, parent = G.arm(seed)
        far = np.hypot(*xy.T)
        k = far <= cut
        k[0] = True
        for i in range(1, len(k)):
            k[i] = k[i] and k[parent[i]]
        new = np.cumsum(k) - 1
        n = np.array([[np.cos(ang), np.sin(ang)], [-np.sin(ang), np.cos(ang)]])
        p, par = xy[k] @ n * long, np.where(parent[k] >= 0, new[parent[k]], -1)
        if len(p) > 8:
            parts += lively(A.strokes(p, par, int(np.argmax(np.hypot(*p.T))), rng, wide, tol, 0.2, 2, 0.5, 1.0, 0.97), rng, 0.08)
    return melt(parts, fine, (cell, cell), np.array(foot, float), glow)


def ground():
    cell = 512
    sheet, al4 = np.zeros((1024, 1024, 3)), np.zeros((1024, 1024))
    rng = np.random.default_rng(5)
    many = [(100 + k, 2 * np.pi * (k + rng.uniform(-.28, .28)) / 9, cell * 0.46 * rng.uniform(0.66, 1.0)) for k in range(9)]
    for k, (cut, wide, power, glow) in enumerate([(0.42, 6.6, 1.2, 1.1), (0.8, 5.6, 1.1, 1.0), (1.0, 4.0, 1.0, 0.8), (1.0, 1.5, 0.45, 0.3)]):
        rgb, al = star(cell, (256, 256), many, wide, power, glow, cut, 5.0)
        s = np.s_[(k // 2) * cell:(k // 2 + 1) * cell, (k % 2) * cell:(k % 2 + 1) * cell]
        sheet[s], al4[s] = rgb, al
    A.store(sheet, al4, "ground")


def crown():
    cell = 256
    sheet, al16 = np.zeros((1024, 1024, 3)), np.zeros((1024, 1024))
    yy, xx = np.mgrid[:cell, :cell]
    side = np.clip(np.minimum(np.minimum(xx, cell - 1 - xx), np.minimum(yy, cell - 1 - yy)) / 10, 0, 1)
    rng = np.random.default_rng(3)
    for k in range(16):
        n = int(rng.integers(3, 6))
        a = np.linspace(-78, 78, n) + rng.uniform(-15, 15, n)
        many = [(200 + (k * 5 + m) % 24, np.radians(a[m] - 90), cell * rng.uniform(0.3, 0.52)) for m in range(n)]
        rgb, al = star(cell, (128, 256 * 0.80), many, 2.9, 0.75, 0.6, 1.0, 4.0, 0.5, 0.1)
        s = np.s_[(k // 4) * cell:(k // 4 + 1) * cell, (k % 4) * cell:(k % 4 + 1) * cell]
        sheet[s], al16[s] = rgb, al * side
    A.store(sheet, al16, "crown")


def sheet():
    names = ["bolt0", "bolt1", "bolt2", "core0", "ember0", "ground", "crown"]
    out = Image.new("RGB", (5 * 215 + 2 * 430, 880))
    for row, bg in enumerate([(128, 168, 214), (16, 20, 34)]):
        x = 0
        for n in names:
            im = Image.open(os.path.join(A.OUT, n + ".png"))
            w = 215 if im.width == 512 else 430
            im = im.resize((w, 430), 3)
            b = Image.new("RGB", (w, 440), bg)
            b.paste(im, (0, 5), im)
            out.paste(b, (x, row * 440))
            x += w
    out.save(os.path.join(B.HERE, "both.jpg"), quality=92)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        globals()[a]()
        print(a, "done", flush=True)