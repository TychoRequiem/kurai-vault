"""Height-field cloth painter: draw layers, folds, seams and wraps as height + colour, then light it.
Units are template pixels (64 px = 1 stud); K = work pixels per unit. x wraps around the body (R,F,L,B)."""
import numpy as np, os
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, gaussian_filter1d, zoom

K = 4

def rgb(h):
    if isinstance(h, str):
        h = h.lstrip('#'); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float) / 255
    return np.array(h, float)

SAT, GAM = .70, .99
LEATHER = {'#5a4330', '#3a2d22', '#231b15', '#4a3b2d', '#5a4027', '#3c3a3a', '#3f3330', '#4d3626', '#4a4038', '#46392c', '#4a3a2b', '#2b2622', '#1d1c1f', '#1d1c20', '#26272b', '#2b2a2c', '#241b14'}
def pre(c):
    """Kurai's lighting adds a lot of saturation, contrast and a violet ambient: export flatter, lighter and a touch warmer"""
    c = np.clip(np.asarray(c, float), 0, 1); l = (c * [.30, .59, .11]).sum(-1, keepdims=True); c = l + (c - l) * SAT
    return np.clip(np.clip(c, 0, 1) ** GAM * [1.0, .985, .945], 0, 1)

def lerp(a, b, t): return a + (b - a) * t
def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

class Canvas:
    def __init__(s, w, h, seed=0, wrap=True, k=K):
        s.w, s.h, s.k, s.wrap = w, h, k, wrap
        s.W, s.Hh = int(w * k), int(h * k)
        s.H = np.zeros((s.Hh, s.W)); s.C = np.zeros((s.Hh, s.W, 3)); s.A = np.zeros((s.Hh, s.W))
        s.D = np.ones((s.Hh, s.W))          # extra painted shade
        s.T = np.ones((s.Hh, s.W))          # tint mask (3D atlas only)
        s.M = np.zeros((s.Hh, s.W))         # metal mask
        s.L = np.zeros((s.Hh, s.W))         # leather mask
        s.rng = np.random.default_rng(seed)
        s.y, s.x = np.mgrid[0:s.Hh, 0:s.W] / k + 0.5 / k

    # ---------- helpers
    def blur(s, a, r):
        if np.isscalar(r): r = (r, r)
        a = gaussian_filter1d(a, r[0] * s.k, axis=0, mode='nearest')
        return gaussian_filter1d(a, r[1] * s.k, axis=1, mode='wrap' if s.wrap else 'nearest')
    def noise(s, ry, rx=None):
        n = s.blur(s.rng.standard_normal((s.Hh, s.W)), (ry, rx or ry)); return n / (n.std() + 1e-9)
    def poly(s, pts, soft=.25):
        im = Image.new('L', (s.W, s.Hh), 0); d = ImageDraw.Draw(im)
        for off in ((-s.w, 0, s.w) if s.wrap else (0,)):
            d.polygon([((x + off) * s.k, y * s.k) for x, y in pts], fill=255)
        return s.blur(np.asarray(im, float) / 255, soft)
    def rect(s, x0, y0, x1, y1, r=0, soft=.25):
        im = Image.new('L', (s.W, s.Hh), 0); d = ImageDraw.Draw(im)
        for off in ((-s.w, 0, s.w) if s.wrap else (0,)):
            d.rounded_rectangle([(x0 + off) * s.k, y0 * s.k, (x1 + off) * s.k - 1, y1 * s.k - 1], radius=r * s.k, fill=255)
        return s.blur(np.asarray(im, float) / 255, soft)
    def below(s, f, soft=.4):  # mask of everything below curve y=f(x)
        yy = f(s.x) if callable(f) else f
        return sstep(-soft, soft, s.y - yy)
    def dist(s, pts):
        """signed distance to polyline and 0..1 position along it"""
        P = np.array(pts, float); seg = np.diff(P, axis=0); L = np.hypot(*seg.T); cum = np.r_[0, np.cumsum(L)]
        best = np.full(s.H.shape, 1e9); sd = np.full(s.H.shape, 1e9); tt = np.zeros(s.H.shape)
        for off in ((-s.w, 0, s.w) if s.wrap else (0,)):
            for i in range(len(seg)):
                ax, ay = P[i, 0] + off, P[i, 1]
                m = 26
                x0, x1 = sorted((ax, ax + seg[i, 0])); y0, y1 = sorted((ay, ay + seg[i, 1]))
                a, b = max(0, int((x0 - m) * s.k)), min(s.W, int((x1 + m) * s.k)); c, d = max(0, int((y0 - m) * s.k)), min(s.Hh, int((y1 + m) * s.k))
                if a >= b or c >= d: continue
                sl = np.s_[c:d, a:b]; px, py = s.x[sl] - ax, s.y[sl] - ay
                t = np.clip((px * seg[i, 0] + py * seg[i, 1]) / (L[i] ** 2 + 1e-9), 0, 1)
                dx, dy = px - t * seg[i, 0], py - t * seg[i, 1]; dd = np.hypot(dx, dy)
                sg = np.sign(seg[i, 0] * dy - seg[i, 1] * dx); sg[sg == 0] = 1
                u = dd < best[sl]
                best[sl] = np.where(u, dd, best[sl]); sd[sl] = np.where(u, dd * sg, sd[sl]); tt[sl] = np.where(u, (cum[i] + t * L[i]) / cum[-1], tt[sl])
        return sd, tt, cum[-1]
    @staticmethod
    def bez(a, b, c, n=14):
        t = np.linspace(0, 1, n)[:, None]; a, b, c = map(lambda q: np.array(q, float), (a, b, c))
        return (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c

    # ---------- shaping
    def fold(s, a, c, bend=0, w=2.6, amp=1.0, skew=2.2, mask=None, taper=(.0, .0)):
        """one drapery fold a->c: crisp on one side, soft on the other, thin at the ends"""
        a, c = np.array(a, float), np.array(c, float); m = (a + c) / 2; n = np.array([-(c - a)[1], (c - a)[0]])
        n /= np.hypot(*n) + 1e-9
        d, t, _ = s.dist(s.bez(a, m + n * bend * 2, c))
        env = np.sin(np.clip(lerp(taper[0], 1 - taper[1], t), 0, 1) * np.pi) ** .7
        ww = w * (.45 + .55 * env)
        prof = np.where(d > 0, np.exp(-(d / ww) ** 2), np.exp(-(d / (ww * skew)) ** 2))
        trough = -.42 * np.exp(-((d - ww * 1.9) / (ww * .9)) ** 2)
        h = amp * env * (prof + trough)
        s.H += h if mask is None else h * mask
    def ripple(s, amp, ry, rx, mask=None, sharp=.5):
        n = s.noise(ry, rx); r = 1 - np.abs(n); r = lerp(n, r, sharp) * amp
        s.H += r if mask is None else r * mask
    def layer(s, m, col, th=1.0, tint=1.0, metal=0.0, shadow=.42, keep=0.0, sr=1.6):
        """lay a piece of cloth on top: raises height, own colour, drop shadow around it"""
        lea = 1.0 if col in LEATHER and not metal else 0.0; col = rgb(col); base = s.blur(s.H, 2.2)
        sh = np.roll(s.blur(m, sr), int(1.0 * s.k), axis=0)
        s.D *= 1 - shadow * sh * (1 - m)
        s.H = lerp(s.H, base * (1 - keep) + s.H * keep + th, m)
        s.D = lerp(s.D, 1.0, m)
        s.C = lerp(s.C, col, m[..., None]); s.A = np.maximum(s.A, m); s.T = lerp(s.T, tint, m); s.M = lerp(s.M, metal, m); s.L = lerp(s.L, lea, m)
    def hem(s, m, w=1.6, th=.45):
        """rolled edge just inside a mask"""
        e = np.clip(m - s.blur(m, w), 0, 1) * 2; s.H += th * s.blur(e, .3) * m
    def seam(s, pts, depth=.7, w=.55, stitch=True, off=1.5, both=False):
        d, t, L = s.dist(pts); s.H -= depth * np.exp(-(d / w) ** 2)
        s.D *= 1 - .28 * np.exp(-(d / (w * 1.5)) ** 2)
        if stitch:
            for o in ((off, -off) if both else (off,)):
                dash = sstep(.32, .42, np.abs(((t * L / 2.5) % 1) - .5) * 1.0 + .0)
                dash = 1 - dash
                g = np.exp(-((d - o) / .42) ** 2) * dash
                s.H += .30 * g - .16 * np.exp(-((d - o) / .7) ** 2); s.D *= 1 + .20 * g
    def paint(s, m, col, a=1.0): s.C = lerp(s.C, rgb(col), (m * a)[..., None])
    def shade(s, m, v): s.D *= lerp(1, v, m)
    def cut(s, m): s.A *= 1 - m
    def wraps(s, y0, y1, n, col, th=.8, mask=None, tint=1.0, tilt=5.0):
        """bandage winding round the limb: overlapping, uneven, slightly crossing turns"""
        st = (y1 - y0) / n; m = s.rect(-9, y0, s.w + 9, y1) if mask is None else mask
        s.layer(m, col, 1.0, tint=tint); base = s.H.copy(); r = s.rng; ph = s.x / s.w * 2 * np.pi
        H = np.zeros_like(s.H); sh = np.ones_like(s.H); tone = np.ones_like(s.H)
        for i in range(-1, n + 1):                      # each turn lies over the one above it
            a1, a2, p1, p2 = r.uniform(.5, 1) * tilt * .5, r.uniform(-.2, .3) * tilt * .5, r.uniform(-.5, .5) + (i % 2) * np.pi, r.uniform(0, 6)
            top = y0 + i * st + a1 * np.sin(ph + p1) + a2 * np.sin(2 * ph + p2) + r.uniform(-.12, .12) * st
            wd = st * 1.75
            q = sstep(-.18, .18, s.y - top); f = np.clip((s.y - top) / wd, 0, 1)
            h = th * (.5 + 1.0 * np.sin(np.clip(f * 1.15 + .12, 0, 1) * np.pi) ** .6) + .10 * i
            e = np.exp(-((s.y - top + 1.0) / 1.1) ** 2) * (s.y < top)
            sh = sh * (1 - .42 * e); H = lerp(H, h, q); sh = lerp(sh, 1.0, q); tone = lerp(tone, r.uniform(.90, 1.06), q)
            hemd = np.abs(s.y - top - .75); H -= .22 * np.exp(-(hemd / .28) ** 2) * q
        s.H = lerp(base, base + H + .07 * s.noise(1.3, 1.8) , m); s.D *= lerp(1, sh, m); s.C = lerp(s.C, s.C * tone[..., None], m[..., None])
    def woven(s, m, p=2.0, amp=.35):
        """coarse visible weave: over/under threads"""
        n = max(1, round(s.w / p)); u, v = s.x * n / s.w, s.y / p; q = ((np.floor(u) + np.floor(v)) % 2) * 2 - 1; a, b = np.sin(np.pi * (u % 1)) ** .6, np.sin(np.pi * (v % 1)) ** .6
        h = np.where(q > 0, a * (.55 + .45 * b), b * (.55 + .45 * a)); s.H += amp * (h - .7) * m; s.D *= 1 + (.16 * (h - .75)) * m
    def netting(s, m, cell=4.6, col='#1c1d20', lw=.62, a=.9):
        """see-through knotted mesh: skin shows between the threads"""
        u, v = (s.x + s.y) / cell, (s.x - s.y) / cell
        n = max(1, round(s.w / cell)); u = s.x * n / s.w + s.y / cell; v = s.x * n / s.w - s.y / cell
        du, dv = np.abs((u % 1) - .5) * cell * .72, np.abs((v % 1) - .5) * cell * .72
        l = np.maximum(1 - sstep(lw * .5, lw, du), 1 - sstep(lw * .5, lw, dv)); kn = np.exp(-(du ** 2 + dv ** 2) / .9)
        g = np.clip(l + kn, 0, 1) * m
        s.C = lerp(s.C, rgb(col), (g > .02).astype(float)[..., None] * m[..., None]); s.H += .8 * g
        s.A = np.maximum(s.A, g * a + .16 * m)

    # ---------- light
    def light(s, relief=1.0, wear=.35, dirt=.22, weave=.022, warm=(1.05, 1.01, .95), cool=(.80, .86, 1.02), form=None, brush=.05):
        H = s.H * relief * s.k
        g1 = s.blur(s.rng.standard_normal(H.shape), (.18, .5)); g2 = s.blur(s.rng.standard_normal(H.shape), (.5, .18))
        L, Mt = s.L, s.M; cl = np.clip(1 - L - Mt, 0, 1)
        H = H + weave * s.k * (g1 / g1.std() + g2 / g2.std()) * .5 * cl
        pore = np.exp(-(s.noise(.42) / .24) ** 2) * L; H = H - .075 * s.k * pore + .10 * s.k * s.noise(3.2) * L       # grained hide with soft dents
        scr = np.zeros_like(H)
        if Mt.max() > .5:                                                                      # hammered, scratched plate
            for _ in range(int(s.w * s.h / 260) + 3):
                x, y, a, l = s.rng.uniform(0, s.w), s.rng.uniform(0, s.h), s.rng.uniform(-.9, .9), s.rng.uniform(3, 11); d_, t_, _q = s.dist([(x, y), (x + l * np.cos(a), y + l * np.sin(a))]); scr = np.maximum(scr, np.exp(-(d_ / .22) ** 2) * np.sin(np.pi * np.clip(t_, 0, 1)) * s.rng.uniform(.3, 1))
            scr *= Mt; H = H - .05 * s.k * scr + .10 * s.k * s.noise(2.6) * Mt
        s.Hf = H
        gx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) / 2; gy = np.gradient(H, axis=0)
        s.N = np.dstack([-gx, gy, np.ones_like(H)]); s.N /= np.linalg.norm(s.N, axis=2, keepdims=True)
        lx, ly, lz = -.18, .62, .76
        v = (-gx * lx + (gy) * ly + lz) / np.sqrt(gx ** 2 + gy ** 2 + 1) / lz
        hs = H / s.k
        ao = np.clip(s.blur(hs, 1.2) - hs, 0, 3) * .34 + np.clip(s.blur(hs, 4) - hs, 0, 4) * .20
        cav = np.clip(hs - s.blur(hs, .7), 0, 1)
        v = 1 + (v - 1) * (.70 * cl + .85 * L + 1.25 * Mt)
        v = np.clip(v, .30, 1.28 + .5 * Mt) * np.clip(1 - ao, .35, 1) * s.D
        if form is not None: v = v * form
        st = np.floor(v * 5 + .5) / 5; st = s.blur(st, .22); v = lerp(v, st, .28)            # painterly tone steps
        b = s.noise(1.5) * .45 * cl + s.noise(5) * .35; v = v * (1 + brush * b) * (1 - .13 * pore) * (1 + .22 * scr)
        C = s.C.copy()
        hue = s.noise(6, 9)[..., None]; C = C * (1 + .008 * hue * np.array([1, .2, -1]))
        sh = np.clip(1 - v, 0, 1)[..., None]; hi = np.clip(v - 1, 0, 1)[..., None]
        out = C * v[..., None] * (1 + sh * (rgb(cool) - 1) * 1.1) * (1 + hi * (rgb(warm) - 1) * 2)
        w = np.clip(cav * 1.6, 0, 1) * sstep(.1, 1.6, s.noise(1.0, 1.8)) * wear
        lum = out.mean(2, keepdims=True); out = lerp(out, np.clip(out * 1.3 + .06, 0, 1), w[..., None])
        e = np.clip(cav * (2.2 * L + 3.0 * Mt), 0, 1) * (.45 + .55 * sstep(-.6, 1.0, s.noise(1.6))); out = lerp(out, np.clip(out * 1.55 + rgb('#2a2018') * .5 * L[..., None] + .10 * Mt[..., None], 0, 1), (.75 * e)[..., None])     # worn edges
        sc = sstep(.7, 2.0, s.noise(2.4)) * L * .30; out = lerp(out, out * 1.28 + .03, sc[..., None])                       # rubbed patches
        gr = np.clip(ao * 1.2, 0, .7) * Mt + .30 * sstep(.6, 1.8, s.noise(3)) * Mt; out = lerp(out, out * np.array([.62, .55, .50]), np.clip(gr, 0, .8)[..., None])   # grime in the plate joints
        if dirt:
            d = sstep(.45, 1.25, s.y / s.h + .22 * s.noise(3, 5)) * dirt
            out = lerp(out, out * np.array([.66, .58, .47]) + .02, d[..., None])
        s.out = np.clip(out, 0, 1); return s

    def image(s):
        return np.dstack([s.out, np.clip(s.A, 0, 1)])
    def mirror(s):
        """swap to the other limb: reflect around the middle of the front face (x=96 of 256)"""
        def f(a):
            idx = (int(192 * s.k) - 1 - np.arange(s.W)) % s.W; return a[:, idx]
        for n in 'HCADTML': setattr(s, n, f(getattr(s, n)))
        return s

# ---------- Roblox classic template
TW, TH = 585, 559
TORSO = {'R': (165, 74, 64), 'F': (231, 74, 128), 'L': (361, 74, 64), 'B': (427, 74, 128)}
RARM = {'L': 19, 'B': 85, 'R': 151, 'F': 217}
LARM = {'F': 308, 'L': 374, 'B': 440, 'R': 506}
UT = {'R': 0, 'F': 64, 'L': 192, 'B': 256}; UL = {'R': 0, 'F': 64, 'L': 128, 'B': 192}

class Template:
    def __init__(s, k=K): s.k = k; s.im = np.zeros((TH * k, TW * k, 4))
    def put(s, a, x, y, w, h, bleed=1):
        """paste a face, repeating its edge into the gutter so mipmaps don't show a line"""
        k = s.k; a = np.pad(a, ((bleed * k,) * 2, (bleed * k,) * 2, (0, 0)), mode='edge')
        s.im[(y - bleed) * k:(y + h + bleed) * k, (x - bleed) * k:(x + w + bleed) * k] = a
    def torso(s, img, up=None, down=None):
        k = s.k
        for f, (x, y, w) in TORSO.items(): s.put(img[:, UT[f] * k:(UT[f] + w) * k], x, y, w, 128)
        if up is not None: s.put(up, 231, 8, 128, 64)
        if down is not None: s.put(down, 231, 204, 128, 64)
    def limb(s, img, side, up=None, down=None):
        k = s.k
        for f, x in (RARM if side == 'R' else LARM).items(): s.put(img[:, UL[f] * k:(UL[f] + 64) * k], x, 355, 64, 128)
        x = 217 if side == 'R' else 308
        if up is not None: s.put(up, x, 289, 64, 64)
        if down is not None: s.put(down, x, 485, 64, 64)
    def save(s, path, scale=1):
        a = s.im.copy(); a[..., :3] *= a[..., 3:4]                      # premultiplied resize: no dark fringes
        size = (TW * scale, TH * scale)
        ch = [np.asarray(Image.fromarray(a[..., i].astype('f4')).resize(size, Image.LANCZOS)) for i in range(4)]
        al = np.clip(ch[3], 0, 1); o = np.dstack([np.clip(c / np.maximum(al, 1e-3), 0, 1) for c in ch[:3]] + [al])
        lum = o[..., :3]; bl = np.dstack([gaussian_filter(lum[..., i], .7 * scale) for i in range(3)])
        o[..., :3] = np.clip(lum + (lum - bl) * .45 * (al > .98)[..., None], 0, 1)       # crisp after downsizing
        Image.fromarray((np.dstack([o[..., :3], o[..., 3]]) * 255 + .5).astype('u1'), 'RGBA').save(path)                      # as designed (for previews)
        o[..., :3] = pre(o[..., :3]); d = os.path.join(os.path.dirname(path), 'game'); os.makedirs(d, exist_ok=True)
        Image.fromarray((o * 255 + .5).astype('u1'), 'RGBA').save(os.path.join(d, os.path.basename(path)))    # upload this one
