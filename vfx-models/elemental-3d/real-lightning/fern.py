# Lichtenberg marks for the Lightning Cloak (SmexyWaffles, 26 December 2026): what a real strike leaves on skin. Needs only numpy:
#   "C:/Program Files/Blender Foundation/Blender 4.4/4.4/python/bin/python.exe" fern.py
# Sixteen pictures each, 4 x 4: 0 to 3 it grows from the root, 4 to 15 a slow swell of light runs outwards through it (loops).
# Soft on purpose, light under the skin and not sparks on it (SmexyWaffles: "less sparky and more aura like").
#   fern/limb.png  512 x 1024, root at the top: arms, legs, sides
#   fern/heart.png 512 x 512, root in the middle: chest and back
import os, struct, zlib
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fern")
# the four tones of Thunderbolt (both.py): rim, body, light, core
RIM, BODY, LIGHT, CORE = [np.array(c) / 255 for c in ((22, 72, 246), (70, 158, 255), (176, 228, 255), (255, 255, 255))]
S = 2  # drawn twice as large
Q = 2 * S  # and stored at half size: soft light needs no more


def blur(a, s):
    fy, fx = np.fft.fftfreq(a.shape[0])[:, None], np.fft.rfftfreq(a.shape[1])[None]
    return np.fft.irfft2(np.fft.rfft2(a) * np.exp(-2 * (np.pi * s) ** 2 * (fx**2 + fy**2)), a.shape)


def grow(seed, w, h, roots, step=7.0, fork=(0.42, 0.14), rim=None):
    """Arms of the same charge push each other away, so nothing may cross or touch: that alone makes the fern."""
    rng = np.random.default_rng(seed)
    P, D, par, dist, order = [], [], [], [], []
    tips = []
    for x, y, a in roots:
        P.append((x, y)); par.append(-1); dist.append(0.0); order.append(0)
        tips.append([len(P) - 1, a, 0, 0, a])
    while tips:
        first = min(t[2] for t in tips)  # the main veins first, so their own branches cannot stop them
        nxt = [t for t in tips if t[2] > first]
        for i, a, o, since, home in [t for t in tips if t[2] == first]:
            a += (home - a) * 0.22  # every arm keeps to the way it set out, else it curls up like a hair
            a += np.radians(rng.normal(0, 7)) + (np.radians(rng.choice([-1, 1]) * rng.uniform(22, 38)) if rng.random() < 0.16 else 0)
            for turn in (0, 25, -25, 50, -50):
                b = a + np.radians(turn)
                q = np.array(P[i]) + step * np.array([np.cos(b), np.sin(b)])
                if not (15 < q[0] < w - 15 and min(15, roots[0][1] - 1) < q[1] < h - 15) or abs(b - home) > (1.0 if o == 0 else 1.4) or (rim and np.hypot(q[0] - w / 2, q[1] - h / 2) > rim):
                    continue
                A = np.array(P)
                d = np.hypot(*(A - q).T)
                near = d < step * (0.95 if since < 3 else 2.6)
                near[i] = False
                if par[i] >= 0:
                    near[par[i]] = False
                near &= np.array(par) != i
                if not near.any():
                    P.append(tuple(q)); par.append(i); dist.append(dist[i] + step); order.append(o)
                    k = len(P) - 1
                    if rng.random() < (1, 0.95, 0.88, 0.75)[min(o, 3)]:
                        nxt.append([k, b, o, since + 1, home])
                    if o < 2 and since >= 1 and rng.random() < fork[o]:
                        c = b + np.radians(rng.choice([-1, 1]) * rng.uniform(34, 56))
                        nxt.append([k, c, o + 1, 0, c])
                    break
        tips = nxt
    return np.array(P), np.array(par), np.array(dist), np.array(order)


def paint(P, par, dist, w, h, thick):
    """-> how far from a line (in half widths, 1 = its edge) and how far along the tree each pixel is."""
    many = np.zeros(len(P))
    kids = np.bincount(par[par >= 0], minlength=len(P))
    for i in range(len(P) - 1, -1, -1):  # as many ends hang on it, as thick it is
        many[i] += kids[i] == 0
        if par[i] >= 0:
            many[par[i]] += many[i]
    wide = thick * (many / many.max()) ** 0.42 + 0.9
    near, along = np.full((h * S, w * S), 99.0), np.zeros((h * S, w * S))
    for i, p in enumerate(par):
        if p < 0:
            continue
        a, b, r = P[p] * S, P[i] * S, wide[i] * S
        x0, y0 = np.maximum(np.floor(np.minimum(a, b) - 5 * r), 0).astype(int)
        x1, y1 = np.ceil(np.maximum(a, b) + 5 * r).astype(int)
        yy, xx = np.mgrid[y0:min(y1, h * S), x0:min(x1, w * S)]
        t = np.clip(((xx - a[0]) * (b - a)[0] + (yy - a[1]) * (b - a)[1]) / ((b - a) @ (b - a)), 0, 1)
        d = np.hypot(xx - a[0] - t * (b - a)[0], yy - a[1] - t * (b - a)[1]) / r
        n, l = near[y0:y1, x0:x1], along[y0:y1, x0:x1]
        hit = d < n
        n[hit], l[hit] = d[hit], (dist[p] + t * (dist[i] - dist[p]))[hit]
    return near, along / dist.max()


def frame(near, along, k):
    ss = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))
    if k < 4:
        end = (0.3, 0.58, 0.82, 1.05)[k]
        there, hot = 1 - ss(end - 0.08, end, along), ss(end - 0.4, end, along)
    else:
        gap = np.abs((along - (k - 4) / 12 + 0.5) % 1 - 0.5)  # one swell on its way at a time; the last picture runs into the first
        there, hot = 1.0, 1 - ss(0.0, 0.42, gap)
    line = np.exp(-((near / 1.25) ** 2)) * there
    wide = np.exp(-near / 1.7) * there
    al = np.clip(line * (0.3 + 0.55 * hot) + blur(wide, 4 * S) * (0.25 + 0.75 * hot), 0, 0.95)
    warm = np.clip(line * (0.35 + 0.65 * hot), 0, 1)[..., None]
    rgb = RIM + (BODY - RIM) * np.clip(warm * 1.8, 0, 1) + (LIGHT - BODY) * np.clip(warm * 1.8 - 0.9, 0, 1)
    h, w = al.shape
    a2 = al.reshape(h // Q, Q, w // Q, Q).mean((1, 3))
    c2 = (rgb * al[..., None]).reshape(h // Q, Q, w // Q, Q, 3).mean((1, 3)) / np.maximum(a2, 1e-4)[..., None]
    return np.dstack([np.where(a2[..., None] > 1e-3, c2, RIM), a2])


def store(img, name):
    raw = (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)
    h, w = raw.shape[:2]
    rows = b"".join(b"\0" + raw[y].tobytes() for y in range(h))
    part = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    with open(os.path.join(OUT, name + ".png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + part(b"IDAT", zlib.compress(rows, 6)) + part(b"IEND", b""))


def sheet(name, w, h, roots, thick):
    # of forty the one that covers its cell best
    tries = [grow(seed, w, h, roots) for seed in range(40)]
    P, par, dist, order = max(tries, key=lambda g: len(set(map(tuple, (g[0] // 24).astype(int)))))
    near, along = paint(P, par, dist, w, h, thick)
    cells = [frame(near, along, k) for k in range(16)]
    ramp = lambda n: np.clip((np.minimum(np.arange(n), np.arange(n)[::-1]) - 1) / 9, 0, 1)
    for c in cells:
        c[..., 3] *= ramp(h // 2)[:, None] * ramp(w // 2)[None]
    # no line may leave its cell, or it shows up on the other side of a limb
    assert all(c[:2, :, 3].max() < 0.05 and c[-2:, :, 3].max() < 0.05 and c[:, :2, 3].max() < 0.05 and c[:, -2:, 3].max() < 0.05 for c in cells)
    store(np.vstack([np.hstack(cells[i:i + 4]) for i in range(0, 16, 4)]), name)
    preview = np.hstack([c[..., :3] * c[..., 3:] + np.array([0.16, 0.18, 0.17]) * (1 - c[..., 3:]) for c in cells[:4] + cells[4::3]])
    store(np.dstack([preview, np.ones(preview.shape[:2])]), name + "-preview")
    print(name, "pieces", len(P), "share of the picture that is line %.2f" % (near < 1).mean())


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    down = np.pi / 2
    sheet("limb", 256, 512, [(98, 8, down + 0.05), (160, 8, down - 0.05)], 7.0)
    sheet("heart", 256, 256, [(128 + 5 * np.cos(a), 128 + 5 * np.sin(a), a) for a in np.radians([80, 152, 215, 283, 335, 25])], 5.0)
