"""KuraiRVfx 2026-12-23: leaf (tumbling, 4x4), splinter (16 shapes, 4x4), ribbon, ring. Greyscale + alpha.   python small_tex.py"""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
OUT = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(4)
S = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def save(name, v, a):
    im = np.zeros(a.shape + (4,)); im[..., :3] = np.clip(v, 0, 1)[..., None]; im[..., 3] = np.clip(a, 0, 1)
    I = Image.fromarray((im * 255 + rng.random(im.shape) * .9).clip(0, 255).astype(np.uint8)); I.save(f'{OUT}/{name}.png')
    P = Image.new('RGB', I.size, (52, 56, 58)); P.paste(I, (0, 0), I); return P
def rot(ax, t):
    ax = np.array(ax, float) / np.linalg.norm(ax); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
# ---- leaf: a bent, slightly cupped blade turning in space
T, Q = 128, 3; W = T * Q; sheet_v = np.zeros((4 * T, 4 * T)); sheet_a = sheet_v.copy()
s, t = np.meshgrid(np.linspace(0, 1, 900), np.linspace(-1, 1, 500)); half = .27 * np.sin(np.pi * s**.8)**.85 * (1 + .05 * np.sin(s * 60)) * (1 - .25 * s)
x = (s - .5) * 1.5; y = t * half; z = .35 * (x**2) + .9 * y * y / .27 - .1 * np.sin(s * 7) * t
vein = np.exp(-(t / .06)**2) + .6 * np.exp(-((np.sin((s * 9 - abs(t) * .9) * np.pi)) / .16)**2) * (abs(t) > .06)
tone = .78 + .1 * np.sin(s * 5 + t * 3) - .16 * vein; stem = abs(t) < 9
P = np.stack([x, y, z], -1).reshape(-1, 3); dx = np.gradient(np.stack([x, y, z], -1), axis=1); dy = np.gradient(np.stack([x, y, z], -1), axis=0); n = np.cross(dx, dy); n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9; n = n.reshape(-1, 3)
for i in range(16):
    R = rot((.75, .55, .35), i / 16 * 2 * np.pi) @ rot((0, 0, 1), .5); p = P @ R.T; nn = n @ R.T
    px = ((p[:, 0] / 1.8 + .5) * W).astype(int).clip(0, W - 1); py = ((.5 - p[:, 1] / 1.8) * W).astype(int).clip(0, W - 1); o = np.argsort(p[:, 2])
    L = np.array([.3, .75, .6]); lam = nn @ L; lam = np.where(nn[:, 2] < 0, -lam, lam); c = tone.ravel() * (.52 + .5 * np.clip(lam, 0, 1) + .16 * np.clip(-lam, 0, 1))
    v = np.zeros((W, W)); a = v.copy(); v[py[o], px[o]] = c[o]; a[py[o], px[o]] = 1
    a = nd.binary_closing(a > 0, iterations=2); v = np.where(v > 0, v, nd.maximum_filter(v, 3)); q = lambda m: m.reshape(T, Q, T, Q).mean((1, 3))
    A = q(a.astype(float)); V = q(v * a) / np.maximum(A, 1e-3); V = np.where(A > .02, V, .5); r, k = divmod(i, 4); sheet_v[r * T:(r + 1) * T, k * T:(k + 1) * T] = V; sheet_a[r * T:(r + 1) * T, k * T:(k + 1) * T] = A
A1 = save('leaf', sheet_v, sheet_a)
# ---- splinters: torn slivers of fresh wood
sv = np.full((4 * T, 4 * T), .6); sa = np.zeros_like(sv)
for i in range(16):
    v = Image.new('L', (W, W), 0); a = Image.new('L', (W, W), 0); da, dv = ImageDraw.Draw(a), ImageDraw.Draw(v); L = W * rng.uniform(.26, .44); h = W * rng.uniform(.022, .055); m = 9
    xs = np.linspace(-L, L, m); up = -h * np.sin(np.linspace(.12, np.pi - .05, m)) * rng.uniform(.6, 1.3, m); lo = h * np.sin(np.linspace(.05, np.pi - .15, m)) * rng.uniform(.5, 1.2, m); th = rng.uniform(-.5, .5); c, q = np.cos(th), np.sin(th)
    f = lambda X, Y: [(W / 2 + c * p - q * o, W / 2 + q * p + c * o) for p, o in zip(X, Y)]
    poly = f(xs, up) + f(xs[::-1], lo[::-1]); da.polygon(poly, fill=255); dv.polygon(poly, fill=235); mid = (up + lo) / 2 + rng.uniform(-.2, .3) * h; dv.polygon(f(xs, mid) + f(xs[::-1], lo[::-1]), fill=150)
    for _ in range(4):
        o = rng.uniform(-.6, .6) * h; dv.line(f(np.array([-L * .7, L * .6]), np.array([o, o * .6])), fill=int(rng.uniform(120, 200)), width=2)
    q2 = lambda m_: np.asarray(m_, float).reshape(T, Q, T, Q).mean((1, 3)) / 255
    A = q2(a); V = np.where(A > .02, q2(v) / np.maximum(A, .02), .6); r, k = divmod(i, 4); sv[r * T:(r + 1) * T, k * T:(k + 1) * T] = V; sa[r * T:(r + 1) * T, k * T:(k + 1) * T] = A
A2 = save('splinter', sv, sa)
# ---- ribbon: strands of chakra that part and join; soft at both long edges
w, h = 1024, 128; X, Y = np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h * 2 - 1); a = .20 * np.exp(-(Y / .36)**2)
for i in range(9):
    ph = rng.uniform(0, 6.28, 3); amp = .16 + .4 * i / 9; c = amp * (np.sin(X * 6.28 * rng.uniform(.7, 1.3) + ph[0]) * .65 + np.sin(X * 6.28 * rng.uniform(1.8, 2.8) + ph[1]) * .3); wd = rng.uniform(.028, .085) * (1.1 - .5 * i / 9)
    a += (.75 - .35 * i / 9) * np.exp(-((Y - c) / wd)**2) * (.55 + .45 * np.sin(X * 6.28 * rng.uniform(.6, 1.6) + ph[2]))
A3 = save('ribbon', .62 + .38 * np.clip(a, 0, 1), 1 - np.exp(-1.5 * a * S(1, .72, abs(Y))))
# ---- ring close to the ground: thin uneven crest, torn strands trailing inwards
N = 512; u, v = np.meshgrid(*[(np.arange(N) + .5) / N * 2 - 1] * 2); r = np.hypot(u, v); th = np.arctan2(v, u)
def an(k, sd):
    q = np.random.default_rng(sd); z = sum(q.normal() / (1 + j * .25) * np.cos(j * th + q.uniform(0, 6.28)) for j in range(2, k)); return z / abs(z).max()
c = .84 + .022 * an(14, 1); crest = np.exp(-((r - c) / np.where(r > c, .016, .030))**2) * (.62 + .38 * an(9, 2)); tail = 0
for i in range(5): cc = c - .05 - .045 * i + .02 * an(12, 10 + i); tail = tail + (.42 - .06 * i) * np.exp(-((r - cc) / .010)**2) * S(-.1, .7, an(11, 20 + i))
veil = .16 * S(.35, .84, r) * S(.88, .8, r) * (.7 + .3 * an(16, 40)); a = crest + tail + veil
A4 = save('ring', .6 + .4 * np.clip(crest, 0, 1), a * S(1, .93, r))
W_ = Image.new('RGB', (1536, 640)); [W_.paste(p, o) for p, o in ((A1, (0, 0)), (A2, (512, 0)), (A4, (1024, 0)), (A3, (0, 512)))]; W_.save(f'{OUT}/_chk_small.jpg', quality=88); print('ok')
