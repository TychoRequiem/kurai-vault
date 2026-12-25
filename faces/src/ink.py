"""Small ink-brush engine for Kurai faces. Coordinates are in the game's 420-unit face space.
Character's LEFT eye is on the image's right: iris centre (282,159.5) r25; mirror axis x=209.5."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

OUT = 512
SS = 4
K = OUT * SS / 420.0
N = OUT * SS
INK = (20, 15, 17)
IRIS = (282.0, 159.5, 25.0)


def spline(pts, n=160):
    p = np.array(pts, float)
    if len(p) == 2:
        t = np.linspace(0, 1, n)[:, None]
        return p[0] * (1 - t) + p[1] * t
    d = np.r_[0, np.cumsum(np.maximum(np.hypot(*np.diff(p, axis=0).T), 1e-3) ** 0.5)]
    from scipy.interpolate import PchipInterpolator, CubicSpline
    f = CubicSpline(d, p, bc_type="natural") if len(p) > 3 else PchipInterpolator(d, p)
    if len(p) == 3:
        f = CubicSpline(d, p, bc_type="natural")
    return f(np.linspace(0, d[-1], n))


def noise1(rng, n, scale):
    k = max(3, int(n / scale) + 3)
    return np.interp(np.linspace(0, k - 1, n), np.arange(k), rng.normal(0, 1, k))


class Face:
    def __init__(self, seed=1):
        self.im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
        self.rng = np.random.default_rng(seed)
        self.flip = False

    # ---- helpers
    def _p(self, pts):
        p = np.array(pts, float).copy()
        if self.flip:
            p[:, 0] = 419 - p[:, 0]
        return p

    def mask(self):
        m = Image.new("L", (N, N), 0)
        return m, ImageDraw.Draw(m)

    def lay(self, m, color, a=1.0, inside=None):
        arr = np.asarray(m, np.float32) * a
        if inside is not None:
            arr = arr * (np.asarray(inside, np.float32) / 255)
        im = Image.new("RGBA", (N, N), tuple(color) + (0,))
        im.putalpha(Image.fromarray(arr.clip(0, 255).astype(np.uint8)))
        self.im = Image.alpha_composite(self.im, im)

    def erase(self, m, a=1.0):
        arr = np.asarray(self.im).copy()
        arr[..., 3] = (arr[..., 3] * (1 - np.asarray(m, np.float32) / 255 * a)).astype(np.uint8)
        self.im = Image.fromarray(arr)

    def circle(self, x, y, r):
        if self.flip:
            x = 419 - x
        m, d = self.mask()
        d.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill=255)
        return m

    # ---- marks
    def stroke_mask(self, pts, w, rough=0.10, draw=None, caps=True):
        """w = list of full widths along the stroke."""
        c = spline(self._p(pts))
        n = len(c)
        t = np.gradient(c, axis=0)
        t /= np.maximum(np.hypot(t[:, 0], t[:, 1])[:, None], 1e-6)
        nrm = np.c_[-t[:, 1], t[:, 0]]
        ww = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(w)), w) / 2
        ww = ndi.gaussian_filter1d(ww, 5, mode="nearest")
        a = ww * (1 + rough * noise1(self.rng, n, 7)) + 0.08 * noise1(self.rng, n, 3) * (ww > 0.6)
        b = ww * (1 + rough * noise1(self.rng, n, 7)) + 0.08 * noise1(self.rng, n, 3) * (ww > 0.6)
        poly = np.r_[c + nrm * a[:, None], (c - nrm * b[:, None])[::-1]] * K
        if draw is None:
            m, d = self.mask()
        else:
            m, d = None, draw
        d.polygon([tuple(q) for q in poly], fill=255)
        for i in ((0, n - 1) if caps else ()):
            r = ww[i] * K
            if r > 1:
                x, y = c[i] * K
                d.ellipse([x - r, y - r, x + r, y + r], fill=255)
        return m

    def stroke(self, pts, w, color=INK, a=1.0, rough=0.10, inside=None):
        self.lay(self.stroke_mask(pts, w, rough), color, a, inside)

    def shape_mask(self, top, bot):
        """Closed form between two smooth edges sharing corners."""
        p = np.r_[spline(self._p(top)), spline(self._p(bot))[::-1]] * K
        m, d = self.mask()
        d.polygon([tuple(q) for q in p], fill=255)
        return m

    def dry(self, pts, w, color, a=1.0, load=0.75, bristle=1.5, spread=0.0, inside=None, seed=None):
        """Dry-brush stroke made of bristles that run out of paint towards the end."""
        rng = self.rng if seed is None else np.random.default_rng(seed)
        c = spline(self._p(pts), 220)
        n = len(c)
        t = np.gradient(c, axis=0)
        t /= np.maximum(np.hypot(t[:, 0], t[:, 1])[:, None], 1e-6)
        nrm = np.c_[-t[:, 1], t[:, 0]]
        ww = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(w)), w) / 2
        m, d = self.mask()
        nb = int(max(w) / bristle * 2.0) + 2
        for u in np.linspace(-1, 1, nb):
            u += rng.normal(0, 0.03)
            s0 = int(max(0, rng.normal(0.02, 0.02)) * n)
            end = min(1.0, load + rng.exponential(0.16) - 0.12 * abs(u))
            s1 = int(end * n)
            if s1 - s0 < 8:
                continue
            off = u * ww * (1 + spread * np.linspace(0, 1, n)) + 0.35 * noise1(rng, n, 25)
            q = (c + nrm * off[:, None]) * K
            wid = bristle * K * rng.uniform(0.7, 1.25)
            gap = noise1(rng, n, 9) + np.linspace(1.9, 0.4, n)
            run = []
            for i in range(s0, s1):
                if gap[i] > -0.15:
                    run.append(tuple(q[i]))
                else:
                    if len(run) > 3:
                        d.line(run, fill=255, width=int(wid), joint="curve")
                    run = []
            if len(run) > 3:
                d.line(run, fill=255, width=int(wid), joint="curve")
        m = m.filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: min(255, max(0, int((v - 70) * 2.2))))
        self.lay(m, color, a, inside)
        return m

    def wash(self, m, color, a, blur):
        self.lay(m.filter(ImageFilter.GaussianBlur(blur * K)), color, a)

    def spots(self, x0, y0, x1, y1, n, r0, r1, color=INK, a=1.0):
        m, d = self.mask()
        for _ in range(n):
            x, y = self.rng.uniform(x0, x1), self.rng.uniform(y0, y1)
            if self.flip:
                x = 419 - x
            r = self.rng.uniform(r0, r1)
            e = self.rng.uniform(0.75, 1.0)
            d.ellipse([(x - r) * K, (y - r * e) * K, (x + r) * K, (y + r * e) * K], fill=255)
        self.lay(m, color, a)

    # ---- output
    def png(self):
        a = np.asarray(self.im, np.float32) / 255
        pm = a.copy()
        pm[..., :3] *= a[..., 3:]
        s = pm.reshape(OUT, SS, OUT, SS, 4).mean((1, 3))
        al = s[..., 3:]
        rgb = np.where(al > 1e-3, s[..., :3] / np.maximum(al, 1e-3), 0)
        solid = al[..., 0] > 0.02
        if solid.any():  # bleed edge colour outwards: no light fringe when Roblox filters the decal
            idx = ndi.distance_transform_edt(~solid, return_distances=False, return_indices=True)
            rgb = rgb[idx[0], idx[1]]
        o = np.dstack([rgb, np.where(al < 0.004, 0, al)])
        return Image.fromarray((o * 255 + 0.5).clip(0, 255).astype(np.uint8), "RGBA")
