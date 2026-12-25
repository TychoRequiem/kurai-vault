# Anime lightning on the paths of the simulated discharge (bolt.py): bold, sharp bends, pointed offshoots, clear bands of tone, a glow round it.
#   python anime.py bolts|ground|crown|ember|sheet
import sys, os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
import bolt as B

OUT = os.path.join(B.HERE, "anime")
os.makedirs(OUT, exist_ok=True)
S = 3  # drawn this much larger, for clean edges
# bands from outside in: how much wider than the core, colour, how solid
BANDS = [(3.3, (16, 58, 236), 0.92), (2.25, (46, 138, 255), 1.0), (1.55, (150, 222, 255), 1.0), (1.0, (255, 255, 255), 1.0)]


def bend(p, tol):
    """Few straight pieces with sharp bends (Douglas-Peucker)."""
    if len(p) < 3:
        return p
    a, b = p[0], p[-1]
    d = b - a
    n = np.hypot(*d)
    r = np.hypot(*(p - a).T) if n < 1e-6 else np.abs(d[0] * (p[:, 1] - a[1]) - d[1] * (p[:, 0] - a[0])) / n
    k = int(np.argmax(r))
    if r[k] <= tol:
        return np.array([a, b])
    return np.vstack([bend(p[:k + 1], tol)[:-1], bend(p[k:], tol)])


def strokes(xy, parent, tip, rng, wide, tol=2.2, least=0.03, most=14, thin=0.42, scale=1.0, taper=0.0):
    """Tree -> list of (points, half width at every point). The main channel swells and narrows; offshoots end in a point."""
    out = []
    n = 0
    for run, share, depth in sorted(B.chains(parent, tip), key=lambda r: -r[1] - 9 * (r[2] == 0)):
        if depth and (share < least or len(run) < 7 or n >= most):
            continue
        p = bend(xy[run], tol) * scale
        if len(p) < 2:
            continue
        L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
        L /= L[-1]
        if depth == 0:
            w = wide * rng.uniform(0.72, 1.25, len(p)) * (1 - taper * L)
        else:
            n += 1
            w = wide * thin * (0.45 + 0.55 * share ** 0.4) * 0.8 ** (depth - 1) * (1 - L) ** 0.75
            w[0] *= 1.25
        out.append((p, w))
        # at a bend the stroke shoots past the corner: a sharp thorn
        for j in range(1, len(p) - 1):
            a, b = p[j] - p[j - 1], p[j + 1] - p[j]
            turn = np.dot(a, b) / (np.hypot(*a) * np.hypot(*b) + 1e-9)
            if rng.random() < (0.75 if depth == 0 else 0.3) and turn < 0.93:
                long = min(np.hypot(*a) * 0.7, wide * 9) * rng.uniform(0.5, 1.1)
                d = a / np.hypot(*a)
                out.append((np.array([p[j] - d * w[j] * 0.5, p[j] + d * long]), np.array([w[j] * 0.62, 0.0])))
    return out


def ink(parts, size, off, grow, extra=0.0):
    im = Image.new("L", (size[0] * S, size[1] * S), 0)
    dr = ImageDraw.Draw(im)
    for p, w in parts:
        q = (p + off) * S
        h = (w * grow + extra * (w > 0)) * S
        for j in range(len(q) - 1):
            d = q[j + 1] - q[j]
            n = np.hypot(*d)
            if n < 1e-6:
                continue
            u = np.array([-d[1], d[0]]) / n
            far = q[j + 1] + (d / n * h[j] * 1.6 if h[j + 1] == 0 and grow > 1 else 0)
            dr.polygon([tuple(q[j] + u * h[j]), tuple(far + u * h[j + 1]), tuple(far - u * h[j + 1]), tuple(q[j] - u * h[j])], fill=255)
            if j:  # a mitre, so the bends stay sharp and closed
                r = min(h[j], np.hypot(*(q[j] - q[j - 1])))
                dr.polygon([tuple(q[j] + r * np.array(v)) for v in ((0, -1), (1, 0), (0, 1), (-1, 0))], fill=255)
    a = np.asarray(im, np.float32) / 255
    return a.reshape(size[1], S, size[0], S).mean((1, 3))


def paint(parts, size, off, glow=1.0, bands=BANDS, extra=0.0):
    """Bands of tone over each other, with a soft blue glow behind."""
    rgb, al = np.zeros((size[1], size[0], 3), np.float32), np.zeros((size[1], size[0]), np.float32)
    body = ink(parts, size, off, bands[0][0], extra)
    g = np.clip(gaussian_filter(body, 5) * 0.55 + gaussian_filter(body, 16) * 0.75 + gaussian_filter(body, 40) * 0.6, 0, 1) * glow
    rgb[:] = np.array([36, 104, 255]) / 255
    al = np.clip(g, 0, 0.75)
    for grow, col, solid in bands:
        m = ink(parts, size, off, grow, extra if grow > 1 else 0) * solid
        c = np.array(col) / 255
        a = m + al * (1 - m)
        rgb = (c * m[..., None] + rgb * (al * (1 - m))[..., None]) / np.maximum(a, 1e-4)[..., None]
        al = a
    return rgb, al


def store(rgb, al, name):
    al = np.clip((al - 0.01) / 0.99, 0, 1)
    Image.fromarray((np.dstack([np.clip(rgb, 0, 1), al]) * 255 + 0.5).astype(np.uint8), "RGBA").save(os.path.join(OUT, name + ".png"))


def bolts():
    size = (512, 1024)
    x = np.minimum(np.arange(512), np.arange(512)[::-1]) / 60
    side = np.clip(x, 0, 1)[None]
    for tag, seed in {"0": 4, "1": 1, "2": 12, "3": 9}.items():
        xy, parent = B.sky(seed, 150, 3.6)
        tip = int(np.argmax(xy[:, 1]))
        k = size[1] / xy[:, 1].max()
        rng = np.random.default_rng(seed)
        parts = strokes(xy, parent, tip, rng, 7.2, 3.0, 0.05, 11, 0.5, k)
        off = np.array([256 - xy[tip, 0] * k, 0.0])
        rgb, al = paint(parts, size, off)
        store(rgb, al * side, "bolt" + tag)
        if tag in "01":  # what stays: only the thin channel, torn in pieces
            main = [(p, w) for p, w in parts[:1]]
            p, w = main[0]
            rgb, al = paint([(p, w * 0.42)], size, off, 0.55)
            y = gaussian_filter(rng.normal(size=1024), 16)
            y = (y - y.min()) / np.ptp(y)
            store(rgb, al * np.clip((y - 0.36) * 9, 0, 1)[:, None] * side, "ember" + tag)


def fan(cell, foot, many, wide, glow, cut=1.0, tol=5.0):
    import game as G
    parts = []
    rng = np.random.default_rng(many[0][0])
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
        if len(p) < 8:
            continue
        parts += strokes(p, par, int(np.argmax(np.hypot(*p.T))), rng, wide, tol, 0.12, 4, 0.55, 1.0, 0.97)
    return paint(parts, (cell, cell), np.array(foot, float), glow)


def ground():
    # one discharge over the ground from above, four moments: it shoots out, stands, thins, breaks
    cell = 512
    sheet, al4 = np.zeros((1024, 1024, 3)), np.zeros((1024, 1024))
    rng = np.random.default_rng(5)
    many = [(100 + k, 2 * np.pi * (k + rng.uniform(-.3, .3)) / 8, cell * 0.45 * rng.uniform(0.7, 1.0)) for k in range(8)]
    for k, (cut, wide, glow) in enumerate([(0.5, 7.5, 1.1), (0.85, 6.4, 1.0), (1.0, 4.6, 0.8), (1.0, 2.2, 0.4)]):
        rgb, al = fan(cell, (256, 256), many, wide, glow, cut, 7.0)
        s = np.s_[(k // 2) * cell:(k // 2 + 1) * cell, (k % 2) * cell:(k % 2 + 1) * cell]
        sheet[s], al4[s] = rgb, al
    store(sheet, al4, "ground")


def crown():
    # sixteen bursts of sharp arcs that shoot up and out from the foot
    cell = 256
    sheet, al16 = np.zeros((1024, 1024, 3)), np.zeros((1024, 1024))
    yy, xx = np.mgrid[:cell, :cell]
    side = np.clip(np.minimum(np.minimum(xx, cell - 1 - xx), np.minimum(yy, cell - 1 - yy)) / 10, 0, 1)
    rng = np.random.default_rng(3)
    for k in range(16):
        n = int(rng.integers(4, 7))
        a = np.linspace(-80, 80, n) + rng.uniform(-13, 13, n)
        many = [(200 + (k * 5 + m) % 24, np.radians(a[m] - 90), cell * rng.uniform(0.28, 0.5)) for m in range(n)]
        rgb, al = fan(cell, (128, 256 * 0.80), many, 3.3, 0.7, 1.0, 5.0)
        s = np.s_[(k // 4) * cell:(k // 4 + 1) * cell, (k % 4) * cell:(k % 4 + 1) * cell]
        sheet[s], al16[s] = rgb, al * side
    store(sheet, al16, "crown")


def sheet():
    names = ["bolt0", "bolt1", "bolt2", "bolt3", "ember0", "ground", "crown"]
    out = Image.new("RGB", (5 * 215 + 2 * 430, 880), (0, 0, 0))
    for row, bg in enumerate([(128, 168, 214), (16, 20, 34)]):
        x = 0
        for n in names:
            im = Image.open(os.path.join(OUT, n + ".png"))
            w = 215 if im.width == 512 else 430
            im = im.resize((w, 430), 3)
            b = Image.new("RGB", (w, 440), bg)
            b.paste(im, (0, 5), im)
            out.paste(b, (x, row * 440))
            x += w
    out.save(os.path.join(B.HERE, "anime.jpg"), quality=92)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        globals()[a]()
        print(a, "done", flush=True)
