# Realistic lightning from a simulated discharge (dielectric breakdown, Kim & Lin's fast form), rendered like a camera sees it.
#   python bolt.py look            contact sheet of stills to judge
#   python bolt.py sky <seed>      one tree saved to cache/sky<seed>.npz
import sys, os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache")
os.makedirs(CACHE, exist_ok=True)
N8 = np.array([(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)])


def grow(start, done, eta, seed, pull, most=6000, spread=None):
    """Grows a tree of charge from `start` cells. pull(xy) is the outside field. Stops when done(xy). Returns xy, parent."""
    rng = np.random.default_rng(seed)
    xy = [tuple(p) for p in start]
    parent = [-1] + list(range(len(start) - 1))
    have = set(xy)
    cand, frm, phi = np.zeros((0, 2)), np.zeros(0, int), np.zeros(0)
    where = {}
    pts = np.array(xy, float)

    def add(i):
        nonlocal cand, frm, phi
        p = np.array(xy[i])
        if len(cand):
            phi += 1 - 0.5 / np.maximum(np.hypot(*(cand - p).T), 0.5)
        new = []
        for d in N8:
            q = (int(p[0] + d[0]), int(p[1] + d[1]))
            if q in have or q in where:
                continue
            if spread and not spread(q):
                continue
            where[q] = 1
            new.append(q)
        if new:
            q = np.array(new, float)
            r = np.hypot(q[:, None, 0] - pts[None, :, 0], q[:, None, 1] - pts[None, :, 1])
            cand = np.vstack([cand, q])
            frm = np.concatenate([frm, np.full(len(new), i)])
            phi = np.concatenate([phi, (1 - 0.5 / np.maximum(r, 0.5)).sum(1)])

    for i in range(len(xy)):
        add(i)
    while len(xy) < most:
        f = phi / len(xy) + pull(cand)
        f = (f - f.min()) / max(np.ptp(f), 1e-9)
        w = f ** eta
        w /= w.sum()
        k = rng.choice(len(w), p=w)
        q = (int(cand[k, 0]), int(cand[k, 1]))
        xy.append(q)
        parent.append(int(frm[k]))
        have.add(q)
        keep = np.arange(len(cand)) != k
        cand, frm, phi = cand[keep], frm[keep], phi[keep]
        pts = np.vstack([pts, q])
        add(len(xy) - 1)
        if done(q):
            break
    return np.array(xy, float), np.array(parent)


def sky(seed, tall=150, eta=3.2, bias=0.012):
    f = os.path.join(CACHE, f"sky{seed}_{tall}_{eta}_{bias}.npz")
    if os.path.exists(f):
        d = np.load(f)
        return d["xy"], d["parent"]
    xy, parent = grow([(0, 0), (0, 1), (0, 2)], lambda q: q[1] >= tall, eta, seed, lambda c: bias * c[:, 1], spread=lambda q: q[1] >= 0)
    np.savez(f, xy=xy, parent=parent)
    return xy, parent


def chains(parent, tip):
    """Cuts the tree in runs. First the channel to `tip`, then every branch, each with its share of the charge and its depth."""
    n = len(parent)
    mass = np.ones(n)
    for i in range(n - 1, 0, -1):
        if parent[i] >= 0:
            mass[parent[i]] += mass[i]
    kids = [[] for _ in range(n)]
    for i in range(n):
        if parent[i] >= 0:
            kids[parent[i]].append(i)
    main, i = [], tip
    while i >= 0:
        main.append(i)
        i = parent[i]
    main = main[::-1]
    out, seen = [(main, 1.0, 0)], set(main)
    stack = [(i, 1) for i in main]
    top = mass[[k for i in main for k in kids[i] if k not in seen]].max()
    while stack:
        i, depth = stack.pop()
        for k in kids[i]:
            if k in seen:
                continue
            run = [i, k]
            seen.add(k)
            while True:
                nx = [q for q in kids[run[-1]] if q not in seen]
                if not nx:
                    break
                b = max(nx, key=lambda q: mass[q])
                run.append(b)
                seen.add(b)
            out.append((run, mass[k] / top, depth))
            stack += [(j, depth + 1) for j in run[1:]]
    return out


def rough(p, rng, amp=0.32, depth=4):
    """Takes the grid out of a run and gives it the fine zigzag of a real channel."""
    if len(p) > 4:
        q = p.copy()
        q[1:-1] = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4
        p = np.vstack([q[:1], q[1:-1][::2], q[-1:]])
    for _ in range(depth):
        m = (p[:-1] + p[1:]) / 2
        d = p[1:] - p[:-1]
        m = m + np.stack([-d[:, 1], d[:, 0]], 1) * rng.normal(0, amp * 0.5, (len(m), 1))
        out = np.empty((len(p) + len(m), 2))
        out[::2], out[1::2] = p, m
        p = out
    return p


def lines(runs, xy, size, scale, off, seed, main=1.0, branch=0.35, least=0.0, reach=1.0, thick=2.2, taper=False):
    """Light per pixel of the bare channels. reach: how far down the tree has grown (0..1)."""
    W, H = size
    S = 2
    im = Image.new("F", (W * S, H * S), 0)
    dr = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed)
    low = xy[:, 1].max()
    a = np.zeros((H * S, W * S), np.float32)
    for run, share, depth in sorted(runs, key=lambda r: r[1]):
        p = rough(xy[run], rng)
        if depth and (share < least or len(run) < 3):
            continue
        base = main if depth == 0 else branch * share ** 0.42 * 0.8 ** (depth - 1)
        q = (p * scale + off) * S
        n = len(q) - 1
        for j in range(n):
            if p[j, 1] > reach * low:
                break
            fade = (1 - 0.85 * (j / n) ** 1.5 if taper else 1) if depth == 0 else (1 - (j / n)) ** 0.7
            v = base * fade
            if v < 0.004:
                break
            w = thick * S * ((1 - 0.65 * j / n if taper else 1) if depth == 0 else max(0.35, share ** 0.4 * 0.7))
            dr.line([tuple(q[j]), tuple(q[j + 1])], fill=float(v), width=max(1, int(round(w))))
    a = np.asarray(im)
    return a.reshape(H, S, W, S).mean((1, 3))


def shine(a, near=1.0, air=1.0):
    """What the air and the lens make of it: hot core, tight halo, wide weak glow. Returns three layers."""
    core = gaussian_filter(a, 0.8)
    halo = gaussian_filter(a, 4) * 5 + gaussian_filter(a, 10) * 6
    wide = gaussian_filter(a, 28) * 9 + gaussian_filter(a, 70) * 12
    return core * 3.2, halo * near, wide * air


def develop(layers, expose=1.0):
    core, halo, wide = layers
    c = core[..., None] * np.array([1.0, 1.0, 1.0]) * 2.4
    c = c + halo[..., None] * np.array([0.42, 0.62, 1.0]) * 0.55
    c = c + wide[..., None] * np.array([0.24, 0.40, 1.0]) * 0.12
    return 1 - np.exp(-c * expose)


def still(seed, size=(512, 1024), **k):
    xy, parent = sky(seed)
    tip = int(np.argmax(xy[:, 1]))
    runs = chains(parent, tip)
    mx = xy[:, 0][[i for i in runs[0][0]]]
    scale = size[1] / xy[:, 1].max()
    off = np.array([size[0] / 2 - (mx.min() + mx.max()) / 2 * scale, 0])
    look = {x: k.pop(x) for x in ("near", "air", "expose") if x in k}
    a = lines(runs, xy, size, scale, off, seed, **k)
    return develop(shine(a, look.get("near", 1), look.get("air", 1)), look.get("expose", 1))


if __name__ == "__main__":
    if sys.argv[1] == "look":
        import time
        t = time.time()
        seeds = [int(s) for s in sys.argv[2].split(",")]
        sheet = Image.new("RGB", (400 * len(seeds), 800))
        for i, s in enumerate(seeds):
            im = still(s)
            Image.fromarray((np.clip(im + np.array([.05, .06, .1]), 0, 1) * 255).astype(np.uint8)).resize((400, 800), 3).save(os.path.join(CACHE, "t.png"))
            sheet.paste(Image.open(os.path.join(CACHE, "t.png")), (400 * i, 0))
            print(s, len(sky(s)[0]), round(time.time() - t, 1), flush=True)
        sheet.save(os.path.join(HERE, "look.jpg"), quality=92)
