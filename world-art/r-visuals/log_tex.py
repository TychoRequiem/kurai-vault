"""KuraiRVfx 2026-12-23: textures of the substitution log (colour + normal, 1024).
Atlas (v from the top): bark 0..640 px over the full width (u = round the log, 1024 px; along = 640 px); below it: end A 0..380, end B 384..764, fresh torn wood 768..1024.
The struck dent with its cracks is painted at u = .75 (the +Z side in Roblox), the cut (real geometry) lies at u = .25."""
import os, numpy as np
from PIL import Image
from scipy import ndimage as nd
OUT = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(21)
S = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def noise(h, w, sy, sx, seed):
    a = np.random.default_rng(seed).random((sy, sx)); y, x = np.meshgrid(np.arange(h) * sy / h, np.arange(w) * sx / w, indexing='ij'); return nd.map_coordinates(a, [y, x], order=3, mode='grid-wrap')
mix = lambda a, b, t: a * (1 - t[..., None]) + np.array(b) * t[..., None]
W, H = 1024, 640; Y, X = np.meshgrid(np.arange(H, dtype=float), np.arange(W, dtype=float), indexing='ij')
# bark: long plates between fissures (worley cells stretched along the log, warped)
wx = X + 26 * (noise(H, W, 6, 7, 1) - .5) + 9 * (noise(H, W, 26, 30, 2) - .5); wy = Y + 60 * (noise(H, W, 5, 9, 3) - .5)
gx, gy = 26, 5; pts = np.stack(np.meshgrid(np.arange(gy), np.arange(gx), indexing='ij'), -1).reshape(-1, 2) + rng.uniform(.05, .95, (gx * gy, 2)); pts = pts * [H / gy, W / gx]
al = np.concatenate([pts + [dy, dx] for dy in (-H, 0, H) for dx in (-W, 0, W)]); sc = np.array([W / gx / (H / gy) * 1.0, 1.0])
from scipy.spatial import cKDTree
d, idx = cKDTree(al * sc).query(np.stack([wy.ravel() * sc[0], wx.ravel()], -1), k=2); e = (d[:, 1] - d[:, 0]).reshape(H, W) / (.35 + 1.25 * noise(H, W, 9, 16, 30)) + 7 * (noise(H, W, 30, 110, 31) - .5); cell = np.random.default_rng(9).random(len(pts))[(idx[:, 0] % len(pts))].reshape(H, W)
plate = S(0, 11, e); fib = noise(H, W, 8, 190, 4) * .6 + noise(H, W, 22, 330, 5) * .4; chip = noise(H, W, 40, 60, 6)
hgt = plate * (.72 + .28 * cell) + .16 * fib * plate + .10 * chip
col = np.zeros((H, W, 3)) + np.array([.255, .205, .165]); col = mix(col, [.36, .31, .265], S(.35, .8, fib) * .75 * plate); col = col * (.80 + .34 * cell)[..., None]
col = mix(col, [.075, .055, .045], 1 - S(0, 9, e)); m = S(.56, .78, noise(H, W, 4, 6, 7) * .7 + noise(H, W, 40, 60, 8) * .3) * plate; col = mix(col, [.20, .235, .135], m * .62)
# the dent of the blow: bark burst away, pale crushed wood, cracks running out along the grain
cu, cv = .75 * W, .52 * H; dx, dy = X - cu, (Y - cv) * .82; r = np.hypot(dx * 1.02, dy); th = np.arctan2(dy, dx); jag = noise(H, W, 34, 46, 12) - .5
edge = 66 + 20 * np.cos(th * 2 + 3.1) + 5 * np.sin(th * 3 + 1) + 62 * jag + 26 * (noise(H, W, 5, 120, 15) - .5); inside = S(6, -6, r - edge); wood = noise(H, W, 7, 230, 13) * .6 + noise(H, W, 16, 420, 14) * .4
fresh = np.array([.60, .46, .30]) * (.62 + .62 * wood)[..., None]; fresh = fresh * (1 - .42 * np.exp(-(r / 34)**2))[..., None]; crack = np.zeros((H, W))
for k in range(8):
    a = k / 8 * 6.283 + rng.normal(0, .14); L = rng.uniform(95, 165) * (1 + .8 * abs(np.sin(a))); px, py = 10 * np.cos(a), 10 * np.sin(a); q = np.linspace(0, 1, 260); kink = np.repeat(rng.normal(0, .42, 13), 20); ax = cu + px + np.cumsum(np.cos(a + kink)) * L / 260; ay = cv + py + np.cumsum(np.sin(a + kink)) * L / 260
    for x_, y_, t in zip(ax, ay, q):
        w = 3.0 * (1 - t) + .9; x0, x1, y0, y1 = int(max(0, x_ - 9)), int(min(W, x_ + 10)), int(max(0, y_ - 9)), int(min(H, y_ + 10))
        if x1 > x0 and y1 > y0: crack[y0:y1, x0:x1] = np.maximum(crack[y0:y1, x0:x1], np.exp(-((X[y0:y1, x0:x1] - x_)**2 + (Y[y0:y1, x0:x1] - y_)**2) / (2 * (w * .6)**2)))
col = col * (1 - inside[..., None]) + fresh * inside[..., None]; col = mix(col, [.07, .045, .03], np.clip(crack, 0, 1) * .93); rim = np.exp(-((r - edge) / 5.)**2); col = mix(col, [.09, .06, .045], rim * .6)
hgt = hgt * (1 - inside) + (.25 * S(0, 70, r) + .18 * wood) * inside - crack * .5
# ends + torn wood
def end(n, seed):
    y, x = np.meshgrid(*[(np.arange(n) + .5) / n * 2 - 1] * 2, indexing='ij'); q = np.random.default_rng(seed); x, y = x - .10, y + .06; r = np.hypot(x, y); a = np.arctan2(y, x)
    rr = r * (1 + .035 * np.cos(2 * a + q.uniform(0, 6)) + .02 * np.cos(3 * a + 1) + .012 * np.cos(7 * a)) + .010 * (noise(n, n, 18, 18, seed) - .5); f = rr * 15 + 1.5 * np.sin(rr * 9); saw = f % 1.
    ring = S(.55, .97, saw) * (1 - S(.97, 1, saw)); c = np.zeros((n, n, 3)) + [.56, .43, .29]; c = mix(c, [.33, .215, .13], ring * .75); c = mix(c, [.37, .24, .15], S(.55, .12, r) * .55); c *= (.80 + .36 * noise(n, n, 60, 60, seed + 1))[..., None]
    h = .5 - .28 * ring + .10 * noise(n, n, 70, 6, seed + 2)
    for k in range(9):
        b = q.uniform(0, 6.283); l = q.uniform(.35, .95); da = np.angle(np.exp(1j * (a - b - .12 * np.sin(r * 9 + k)))); cr = np.exp(-(da * r / (.010 + .012 * r))**2) * S(l, l - .25, r) * S(.02, .08, r); c = mix(c, [.10, .065, .04], cr * .9); h -= cr * .5
    R = np.hypot(x + .10, y - .06); c = mix(c, [.10, .075, .055], S(.90, .97, R)); return c, h
B = 384; col2 = np.zeros((B, W, 3)); h2 = np.zeros((B, W))
for i, s in enumerate((31, 47)): c, h = end(380, s); col2[:380, i * 384:i * 384 + 380] = c; h2[:380, i * 384:i * 384 + 380] = h
g = noise(B, 256, 5, 60, 60) * .55 + noise(B, 256, 10, 120, 61) * .45; col2[:, 768:] = np.array([.66, .51, .335]) * (.55 + .72 * g)[..., None]; h2[:, 768:] = .9 * g
C = np.concatenate([col, col2]); Hh = np.concatenate([hgt * 1.0, h2 * .6])
ao = np.clip(.5 + 2.2 * (Hh - nd.gaussian_filter(Hh, 9)), 0, 1); C = C * (.72 + .56 * ao)[..., None]
g_ = C.mean(-1, keepdims=True); C = g_ + (C - g_) * .62; C[640:] *= .86; C *= np.array([.97, 1., 1.05])  # the game's light is warm already
rng2 = np.random.default_rng(1); Image.fromarray((np.clip(C, 0, 1) * 255 + rng2.random(C.shape) * .9).clip(0, 255).astype(np.uint8)).save(f'{OUT}/log_col.png')
hs = nd.gaussian_filter(Hh, 1.1); gy, gx = np.gradient(hs); k = 7.; n = np.stack([-gx * k, gy * k, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); Image.fromarray(((n * .5 + .5) * 255).astype(np.uint8)).save(f'{OUT}/log_nrm.png'); print('ok')
