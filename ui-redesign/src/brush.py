"""Ink brush engine: paints original strokes with bristle dryness into numpy alpha buffers."""
import numpy as np, cv2
from PIL import Image

def noise(h, w, sy, sx, rng):
    n = rng.standard_normal((h, w)).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), sigmaX=max(sx, .01), sigmaY=max(sy, .01), borderType=cv2.BORDER_REFLECT)
    n -= n.min(); n /= (n.max() + 1e-6)
    m, s = n.mean(), n.std() + 1e-6
    return np.clip((n - m) / (s * 5) + .5, 0, 1)

def tile_noise(h, w, sy, sx, rng):
    n = rng.standard_normal((h, w)).astype(np.float32)
    n = cv2.GaussianBlur(np.tile(n, (3, 3)), (0, 0), sigmaX=max(sx, .01), sigmaY=max(sy, .01))[h:2*h, w:2*w]
    m, s = n.mean(), n.std() + 1e-6
    return np.clip((n - m) / (s * 5) + .5, 0, 1)

def spline(pts, n):
    """Catmull-Rom through pts, resampled to n even samples."""
    p = np.asarray(pts, float)
    if len(p) == 2:
        t = np.linspace(0, 1, n)[:, None]; return p[0] * (1 - t) + p[1] * t
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); out = []
    for i in range(1, len(q) - 2):
        t = np.linspace(0, 1, 60, endpoint=False)[:, None]
        a, b, c, d = q[i - 1], q[i], q[i + 1], q[i + 2]
        out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    out = np.vstack(out + [p[-1:]])
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(out, axis=0).T))]
    s = np.linspace(0, L[-1], n)
    return np.c_[np.interp(s, L, out[:, 0]), np.interp(s, L, out[:, 1])]

class Ink:
    def __init__(s, w, h, ss=2):
        s.w, s.h, s.ss = w, h, ss
        s.b = np.zeros((h * ss, w * ss), np.float32)

    def stroke(s, pts, width, seed=0, dry=.5, prof=None, rough=.10, tin=.06, tout=.12, streak=60, minw=.12, rag=0, smooth=.004):
        """prof: list of (pos, scale) pressure keys. dry: 0 wet .. 1 very dry tail."""
        rng = np.random.default_rng(seed); k = s.ss
        p0 = np.asarray(pts, float) * k; W = width * k
        ln = np.hypot(*np.diff(spline(p0, 200), axis=0).T).sum()
        n = int(max(ln * 1.5, 40)); m = int(max(W * 1.7, 12))
        P = spline(p0, n)
        T = np.gradient(P, axis=0); T = np.c_[cv2.GaussianBlur(T[:, :1], (1, 0 * 2 + 9), 3), cv2.GaussianBlur(T[:, 1:], (1, 9), 3)]
        T /= np.hypot(T[:, 0], T[:, 1])[:, None] + 1e-6
        N = np.c_[-T[:, 1], T[:, 0]]
        u = np.linspace(0, 1, n); t = np.linspace(-1, 1, m)
        w = np.ones(n)
        if prof: w = np.interp(u, *zip(*prof)); w = cv2.GaussianBlur(w[None].astype(np.float32), (0, 0), max(n * smooth, .3), borderType=cv2.BORDER_REPLICATE)[0].astype(float)
        if tin > 0: w = w * (minw + (1 - minw) * np.sqrt(np.clip(u / tin, 0, 1)))
        if tout > 0: w = w * (minw * .4 + (1 - minw * .4) * np.sqrt(np.clip((1 - u) / tout, 0, 1)))
        def edge():
            a = noise(1, n, 0.01, max(ln / 14, 2), rng)[0] - .5; b = noise(1, n, .01, 3 * k, rng)[0] - .5
            return 1 + rough * (1.6 * a + .7 * b) - rough * .3
        eu, el = edge(), edge()
        tt, uu = np.meshgrid(t, u)
        lim = np.where(tt >= 0, eu[:, None], el[:, None])
        inside = np.clip((lim - np.abs(tt)) * W * w[:, None] / 2 / k * 1.2 + .2, 0, 1)
        tex = noise(n, m, max(streak * k, 1), .7 * k, rng) * .72 + noise(n, m, 2 * k, .8 * k, rng) * .28
        thr = dry * (uu ** 1.7) * .95 + dry * .22 * np.abs(tt) ** 3 + dry * .10 - .06
        a = inside * np.clip((tex - thr) * 9 + .5, 0, 1)
        if rag:
            q = noise(1, m, .01, 1.1 * k, rng)[0] * .6 + noise(1, m, .01, 7 * k, rng)[0] * .4
            a = a * np.clip((1 - rag * (1 - q) - uu) * n / (22 * k), 0, 1)
        pos = P[:, None, :] + N[:, None, :] * (t[None, :, None] * (W * w / 2)[:, None, None])
        x = np.round(pos[..., 0]).astype(int).ravel(); y = np.round(pos[..., 1]).astype(int).ravel()
        ok = (x >= 0) & (y >= 0) & (x < s.b.shape[1]) & (y < s.b.shape[0])
        np.maximum.at(s.b, (y[ok], x[ok]), a.ravel()[ok].astype(np.float32))
        return s

    def blob(s, x, y, r, seed=0, rough=.25, sx=1, sy=1, rot=0):
        rng = np.random.default_rng(seed); k = s.ss
        th = np.linspace(0, 2 * np.pi, 120, endpoint=False); rr = np.ones(120)
        for f in range(2, 9): rr += rough / f * rng.normal() * np.cos(f * th + rng.uniform(0, 6.3))
        px, py = r * rr * np.cos(th) * sx, r * rr * np.sin(th) * sy
        c, d = np.cos(rot), np.sin(rot)
        q = np.c_[(x + px * c - py * d) * k, (y + px * d + py * c) * k]
        o = np.zeros_like(s.b, np.uint8); cv2.fillPoly(o, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        s.b = np.maximum(s.b, o / 255.); return s

    def spray(s, x, y, ang, spread, dist, count, rmax, seed=0, rmin=.8):
        """droplets thrown along ang (radians)."""
        rng = np.random.default_rng(seed)
        for i in range(count):
            a = ang + rng.normal() * spread; d = dist * rng.beta(1.3, 2.2)
            r = rmin + (rmax - rmin) * rng.beta(1, 5)
            s.blob(x + np.cos(a) * d, y + np.sin(a) * d, r, seed * 991 + i, .25, sx=1 + rng.uniform(0, 1.6), rot=a)
        return s

    def cut(s, other): s.b = s.b * (1 - other.b); return s

    def alpha(s):
        a = cv2.resize(s.b, (s.w, s.h), interpolation=cv2.INTER_AREA)
        return np.clip(cv2.GaussianBlur(a, (0, 0), .45) * 1.12 - .03, 0, 1)

def save(path, alpha, lum=None):
    """white (or lum greyscale) image with alpha; ready for ImageColor3 tint."""
    a = np.clip(alpha, 0, 1); l = np.ones_like(a) if lum is None else np.clip(lum, 0, 1)
    g = (l * 255).round().astype(np.uint8)
    Image.fromarray(np.dstack([g, g, g, (a * 255).round().astype(np.uint8)]), 'RGBA').save(path, optimize=True)

def roughen(a, seed, amp=.5, scale=1.6):
    """woodcut/ink bite on a clean alpha silhouette."""
    rng = np.random.default_rng(seed); h, w = a.shape
    b = cv2.GaussianBlur(a.astype(np.float32), (0, 0), scale)
    n = noise(h, w, 2.2, 2.2, rng) * .6 + noise(h, w, 9, 9, rng) * .4
    return np.clip((b - .5 + (n - .5) * amp) * 4 + .5, 0, 1)
