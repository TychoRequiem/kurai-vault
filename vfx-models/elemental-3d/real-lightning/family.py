# Own shapes for two small lightning jutsu, in the look of both.py (Thunderbolt): thick white core, bright blue edge, sharp points, fine branches.
#   python family.py pearl|needle|fork|sheet
# pearl: 4x4, sixteen shapes of a knot of lightning (Storm Pearl). needle: two needles above each other, 512 px long each (Thunder Needle; the Beam picks one with its texture offset).
import sys, os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
import bolt as B, anime as A, game as G, both as D

A.OUT = os.path.join(B.HERE, "family")
os.makedirs(A.OUT, exist_ok=True)


def loop(rng, R):
    """One arc that runs round a ball: seen from the front, sharp bends, a point at both ends."""
    n = 44
    axis = rng.normal(size=3)
    axis /= np.linalg.norm(axis)
    u = np.cross(axis, rng.normal(size=3))
    u /= np.linalg.norm(u)
    v = np.cross(axis, u)
    a = np.linspace(0, np.radians(rng.uniform(120, 230)), n) + rng.uniform(0, 6.28)
    lift = rng.uniform(-0.35, 0.35)
    p = np.outer(np.cos(a), u) + np.outer(np.sin(a), v) + lift * axis
    p = p / np.linalg.norm(p, axis=1)[:, None] * R * rng.uniform(0.86, 1.1)
    walk = np.cumsum(rng.normal(0, 1, (n, 2)), 0)
    walk -= np.linspace(0, 1, n)[:, None] * walk[-1]
    q = A.bend(p[:, :2] + walk * R * 0.035, R * 0.075)
    L = np.linspace(0, 1, len(q))
    return q, np.sin(np.pi * np.clip(L, 0.0, 1.0)) ** 0.6


def pearl():
    cell, R = 256, 64
    sheet, al16 = np.zeros((1024, 1024, 3)), np.zeros((1024, 1024))
    yy, xx = np.mgrid[:cell, :cell]
    side = np.clip(np.minimum(np.minimum(xx, cell - 1 - xx), np.minimum(yy, cell - 1 - yy)) / 10, 0, 1)
    rr = np.hypot(xx - 127.5, yy - 127.5) / R
    rng = np.random.default_rng(8)
    for k in range(16):
        parts = []
        for m in range(8):
            q, w = loop(rng, R)
            w = w * (4.2 if m < 2 else 2.4) * rng.uniform(0.8, 1.2, len(w))
            w[0] = w[-1] = 0
            parts.append((q, w))
        parts = D.lively(parts, rng, 0.07)
        # what breaks out of the ball: short, fine, ending in points
        n = int(rng.integers(4, 7))
        a = 2 * np.pi * (np.arange(n) + rng.uniform(-.35, .35, n)) / n
        many = [(200 + (k * 7 + m) % 24, a[m], cell * rng.uniform(0.33, 0.47)) for m in range(n)]
        fine = B.develop(B.shine(G.arms([(s, t, l, 1.0) for s, t, l in many], cell, (128, 128), 1.0, 1.5, 0.8, 0.05), 0.55, 0.1), 1.0)
        # a hot heart, so it is a ball and not a scribble
        heart = np.exp(-(rr / 0.5) ** 2)[..., None] * np.array([0.95, 1.0, 1.0]) + np.exp(-(rr / 0.95) ** 4)[..., None] * np.array([0.05, 0.17, 0.5])
        fine = 1 - (1 - np.clip(fine, 0, 1)) * (1 - np.clip(heart, 0, 1))
        rgb, al = D.melt(parts, fine, (cell, cell), np.array([128.0, 128.0]), 0.55)
        s = np.s_[(k // 4) * cell:(k // 4 + 1) * cell, (k % 4) * cell:(k % 4 + 1) * cell]
        sheet[s], al16[s] = rgb, al * side
    A.store(sheet, al16, "pearl")


def needle():
    # tail at the top, point at the bottom; 512 px is the whole needle
    W, H = 256, 512
    sheet, al2 = np.zeros((1024, W, 3)), np.zeros((1024, W))
    rng = np.random.default_rng(21)
    for k in range(2):
        y = np.linspace(10, H - 8, 60)
        L = (y - y[0]) / np.ptp(y)
        w = 8.6 * np.clip(L / 0.86, 0, 1) ** 0.8 * np.clip((1 - L) / 0.14, 0, 1) ** 0.75
        parts = [(np.stack([np.zeros(60), y], 1), w)]
        # tiny barbs that lean back, away from the point, like the splinters of a shaft
        for j in range(10):
            t = rng.uniform(0.16, 0.9)
            s = 1 if (j + k) % 2 else -1
            y0, w0 = 10 + t * (H - 18), 8.6 * min(t / 0.86, 1)
            long = rng.uniform(34, 74) * (0.55 + 0.45 * t)
            a = np.radians(rng.uniform(26, 44))
            p1 = np.array([s * w0 * 0.4, y0])
            p2 = p1 + long * 0.55 * np.array([s * np.sin(a), -np.cos(a)])
            p3 = p2 + long * 0.6 * np.array([s * np.sin(a * 0.35), -np.cos(a * 0.35)])
            parts.append((np.array([p1, p2, p3]), np.array([3.6, 2.3, 0.0]) * (0.6 + 0.5 * t)))
        off = np.array([W / 2, 0.0])
        rgb, al = D.melt(parts, np.zeros((H, W, 3)), (W, H), off, 0.75)
        yy, xx = np.mgrid[:H, :W]
        side = np.clip(np.minimum(xx, W - 1 - xx) / 24, 0, 1) * np.clip(np.minimum(yy, H - 1 - yy) / 8, 0, 1)
        sheet[k * H:(k + 1) * H], al2[k * H:(k + 1) * H] = rgb, al * side
    A.store(sheet, al2, "needle")


def fork():
    # three short bolts under each other, 341 px each: as Thunderbolt's, but with a thicker channel for its length and only a few branches. Both ends in the middle, so pieces join up
    W, H = 256, 341
    sheet, al3 = np.zeros((H * 3, W, 3)), np.zeros((H * 3, W))
    side = np.clip(np.minimum(np.arange(W), np.arange(W)[::-1]) / 30, 0, 1)[None]
    for n, seed in enumerate(FORK):
        xy, parent = B.sky(seed, 64)
        tip = int(np.argmax(xy[:, 1]))
        xy = D.upright(xy, tip)
        k = H / xy[tip, 1]
        off = np.array([W / 2, 0.0])
        rng = np.random.default_rng(seed)
        runs = B.chains(parent, tip)
        fine = B.develop(B.shine(B.lines(runs, xy, (W, H), k, off, seed, main=0.9, branch=0.6, least=0.06, thick=2.0), 0.8, 0.3), 1.0)
        parts = D.lively(A.strokes(xy, parent, tip, rng, 4.3, 1.6, 0.16, 4, 0.5, k), rng, 0.09)
        rgb, al = D.melt(parts, fine, (W, H), off, 0.7)
        # the glow dies away before both ends, only the channel itself runs on: no straight edge where two pieces meet
        end = np.clip(1 - np.minimum(np.arange(H), np.arange(H)[::-1]) / 46, 0, 1)[:, None] ** 1.5
        al = al * (1 - end) + al * np.clip((al - 0.8) / 0.18, 0, 1) * end
        sheet[n * H:(n + 1) * H], al3[n * H:(n + 1) * H] = rgb, al * side
    A.store(sheet, al3, "fork")


FORK = [int(v) for v in os.environ.get("FORK", "1,8,2").split(",")]


def sheet():
    out = Image.new("RGB", (1290, 1720))
    for row, bg in enumerate([(128, 168, 214), (16, 20, 34)]):
        x = 0
        for n, w in (("pearl", 860), ("needle", 215), ("fork", 215)):
            im = Image.open(os.path.join(A.OUT, n + ".png")).resize((w, 860), 3)
            b = Image.new("RGB", (w, 860), bg)
            b.paste(im, (0, 0), im)
            out.paste(b, (x, row * 860))
            x += w
    out.save(os.path.join(B.HERE, "family.jpg"), quality=90)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        globals()[a]()
        print(a, "done", flush=True)
