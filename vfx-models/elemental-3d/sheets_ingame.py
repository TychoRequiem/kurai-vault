"""Puff sheets of the wall (8x8, 3072) -> Roblox particle sheets (4x4, 1024, painted tones, clean edges), ground cracks -> 2x2 growth sheet, spark."""
import cv2, numpy as np, os, sys
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, "ingame")
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (4, 2, 0)], float)
PAL = [hexa(h) for h in ("654b40", "896755", "b18d74", "d8b99b")]
POS = [0, .24, .53, .86]


def tones(t):
    """the four painted tones with narrow blends, as in the original"""
    out = np.empty((*t.shape, 3)); out[:] = PAL[0]
    for p, c in zip(POS[1:], PAL[1:]):
        k = np.clip((t - p + .05) / .10, 0, 1)[..., None]; out = out * (1 - k) + c * k
    return out


def bleed(rgb, a, n=24):
    """carry the paint out under the clear parts, so edges never go dark"""
    m = (a > .5).astype(np.uint8); src = rgb.copy(); k = np.ones((3, 3), np.uint8)
    for _ in range(n):
        g = cv2.dilate(m, k); new = (g == 1) & (m == 0); b = cv2.blur(src * m[..., None], (3, 3)); w = cv2.blur(m.astype(float), (3, 3))[..., None]
        src[new] = (b / np.maximum(w, 1e-6))[new]; m = g
    src[m == 0] = PAL[2]; return src


def sheet(n):
    im = cv2.imread(os.path.join(D, "textures-v2", "puff%d.png" % n), -1); s = im.shape[0] // 8; return im, s


def box(n):
    """the square that holds the shape at every moment"""
    im, s = CACHE.setdefault(n, sheet(n)); a = np.max([im[(f // 8) * s:(f // 8 + 1) * s, (f % 8) * s:(f % 8 + 1) * s, 3] for f in range(2, 62)], 0) > 60
    y, x = np.where(a); h = int(max(np.ptp(x), np.ptp(y)) * .53) + 4; cx, cy = (x.min() + x.max()) // 2, (y.min() + y.max()) // 2
    h = min(h, cx, cy, s - cx, s - cy) if h < s // 2 else s // 2; return (cx - h, cy - h, 2 * h) if h < s // 2 else (0, 0, s)


def make(name, cells):
    """cells: sixteen (sheet, moment) pairs"""
    out = np.zeros((1024, 1024, 4), np.uint8)
    for k, (n, f) in enumerate(cells):
        im, s = CACHE.setdefault(n, sheet(n)); r, c = divmod(f, 8); bx, by, bs = BOX.setdefault(n, None) or BOX.update({n: box(n)}) or BOX[n]; q = cv2.resize(im[r * s + by:r * s + by + bs, c * s + bx:c * s + bx + bs], (256, 256), interpolation=cv2.INTER_AREA).astype(float) / 255
        a = np.clip((q[..., 3] - .12) / .70, 0, 1); a[:2] = a[-2:] = 0; a[:, :2] = a[:, -2:] = 0
        col = bleed(tones(q[..., 0]), a); y, x = divmod(k, 4)
        out[y * 256:(y + 1) * 256, x * 256:(x + 1) * 256] = np.dstack([col, a * 255]).clip(0, 255).round()
    cv2.imwrite(os.path.join(O, name + ".png"), out)


CACHE = {}; BOX = {}
life = [int(round(x)) for x in np.linspace(2, 61, 16)]
for name, n in (("puffA", 0), ("puffB", 3), ("billow", 4), ("curlA", 6), ("curlB", 7), ("curlC", 8)): make(name, [(n, f) for f in life])
print("share of the frame used", {n: round(b[2] / CACHE[n][1], 2) for n, b in BOX.items()})
# ground cracks: cut to the wall (28 x 14 studs), first the run from the hand, then everything
cr = cv2.imread(os.path.join(D, "textures", "cracks.png"), -1).astype(float) / 255; N = cr.shape[0]; px = N / 52
cx, cy = N * .4975, N * .5080; w, h = 14 * px, 7.6 * px; cut = cr[int(cy - h):int(cy + h), int(cx - w):int(cx + w)]
cut = cv2.resize(cut, (1024, 512), interpolation=cv2.INTER_AREA); core, arrive, away = cut[..., 2], cut[..., 1], cut[..., 0]
print("arrive", np.percentile(arrive[core > .5], [0, 10, 25, 50, 90]).round(2)); sm = lambda x, a, b: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))
paint, mask = np.zeros((1024, 1024, 4)), np.zeros((1024, 1024, 3)); line = sm(core, .30, .62); lip = sm(away, .115, .07)
a = np.maximum(line, lip * .62); col = hexa("8a6a58")[None, None] * (1 - line[..., None]) + hexa("170c0e")[None, None] * line[..., None]
paint[:512] = np.dstack([col, a * 255])                                     # above: the cooled crack
near = sm(away, .085, .0) ** 1.6; hot = np.maximum(line, near * .55); k = np.clip(line * .75 + near * .25, 0, 1)[..., None]
col = hexa("ff7a1e")[None, None] * (1 - k) + hexa("fff0c0")[None, None] * k; paint[512:] = np.dstack([col, hot * 255]); mask[512:] = 255        # below: its glow, own layer
cv2.imwrite(os.path.join(O, "cracks.png"), paint.round().astype(np.uint8)); cv2.imwrite(os.path.join(O, "cracks_heat.png"), mask.round().astype(np.uint8))
# sparks: a small hot fleck, long side up
y, x = np.mgrid[0:128, 0:128]; u, v = (x - 63.5) / 63.5, (y - 63.5) / 63.5; dist = np.abs(u) / .26 + np.abs(v) / .92
cv2.imwrite(os.path.join(O, "fleck.png"), np.dstack([np.full((128, 128, 3), 255.), np.clip((1 - dist) * 14, 0, 1) * 255]).astype(np.uint8))
view = np.full((1024 * 2 // 2 + 0, 3 * 512, 3), (90, 80, 90), np.uint8)
for i, n in enumerate(("puffA", "billow", "puffB", "curlA", "curlB", "curlC")):
    im = cv2.resize(cv2.imread(os.path.join(O, n + ".png"), -1), (512, 512), interpolation=cv2.INTER_AREA).astype(float); a = im[..., 3:] / 255; y, x = divmod(i, 3)
    view[y * 512:(y + 1) * 512, x * 512:(x + 1) * 512] = im[..., :3] * a + view[y * 512:(y + 1) * 512, x * 512:(x + 1) * 512] * (1 - a)
cv2.imwrite(os.path.join(O, "puffs_view.jpg"), view); c = paint[..., :3] * paint[..., 3:] / 255 + np.array([60, 80, 105]) * (1 - paint[..., 3:] / 255); hot = np.clip(c + mask / 255 * np.array([40, 130, 255]) * 1.2, 0, 255); cv2.imwrite(os.path.join(O, "cracks_view.jpg"), np.hstack([c, hot]))
