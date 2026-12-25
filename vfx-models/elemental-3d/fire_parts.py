# Fireball pieces for Roblox, in the painted style of the earth wall. python fire_parts.py  -> ingame/fire/*.mesh *.png + view.jpg
# core: a lumpy ball; blades: crescents of flame that turn round it; sheets: the Blender puffs and curls painted as fire that cools to smoke
import sys, os, json
import numpy as np, cv2
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".codex/skills/niagara-to-roblox/scripts"))
import rbxmesh
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, "ingame", "fire"); os.makedirs(O, exist_ok=True)
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)
R = np.random.default_rng(7); PERM = R.permutation(256); PERM = np.concatenate([PERM, PERM, PERM]); GR = R.normal(size=(256, 3)); GR /= np.linalg.norm(GR, axis=1)[:, None]


def noise(p):
    """smooth 3D noise, about -1..1"""
    i = np.floor(p).astype(int); f = p - i; u = f * f * f * (f * (f * 6 - 15) + 10); i &= 255; out = 0
    for x in (0, 1):
        for y in (0, 1):
            for z in (0, 1):
                h = PERM[PERM[PERM[i[..., 0] + x] + i[..., 1] + y] + i[..., 2] + z]
                g = (GR[h] * (f - np.array([x, y, z]))).sum(-1)
                out = out + g * (u[..., 0] if x else 1 - u[..., 0]) * (u[..., 1] if y else 1 - u[..., 1]) * (u[..., 2] if z else 1 - u[..., 2])
    return out * 1.6


def ramp(t, stops, soft=.02):
    """flat painted tones with narrow blends. stops = [(from, colour)]"""
    out = np.empty((*t.shape, 3)); out[:] = hexa(stops[0][1])
    for p, c in stops[1:]:
        k = np.clip((t - p + soft) / (2 * soft), 0, 1)[..., None]; out = out * (1 - k) + hexa(c) * k
    return out


def save(name, rgb, a=None):
    im = rgb[..., ::-1] if a is None else np.dstack([rgb[..., ::-1], a * 255])
    cv2.imwrite(os.path.join(O, name + ".png"), im.clip(0, 255).round().astype(np.uint8))


ABOUT = {}
def mesh(name, P, N, UV, F):
    lo, hi = P.min(0), P.max(0); mid = (lo + hi) / 2
    rbxmesh.write(Path(O) / (name + ".mesh"), P - mid, N, UV, F); ABOUT[name] = {"mid": mid.round(4).tolist(), "size": (hi - lo).round(4).tolist(), "tris": len(F)}


def normals(P, F, weld=True):
    n = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); key = np.unique(P.round(4), axis=0, return_inverse=True)[1].ravel(); acc = np.zeros((key.max() + 1, 3))
    for k in range(3): np.add.at(acc, key[F[:, k]], n)
    N = acc[key]; return N / np.maximum(np.linalg.norm(N, axis=1), 1e-9)[:, None]


# ---- the core: radius 1, swirled lumps
def lumps(d):
    ang = d[..., 1:2] * 1.5; c, s = np.cos(ang), np.sin(ang); q = np.concatenate([d[..., :1] * c - d[..., 2:] * s, d[..., 1:2], d[..., :1] * s + d[..., 2:] * c], -1)
    w = np.stack([noise(q * 1.7 + 3), noise(q * 1.7 + 11), noise(q * 1.7 + 23)], -1); q = q + .42 * w
    return np.abs(noise(q * 2.0 + 5)) * 1.5, np.abs(noise(q * 4.3 + 40)) * 1.5
sph = lambda u, v: np.stack([np.cos(u) * np.sin(v), np.cos(v), np.sin(u) * np.sin(v)], -1)
nu, nv = 48, 28; u, v = np.meshgrid(np.linspace(0, 2 * np.pi, nu + 1), np.linspace(0, np.pi, nv + 1), indexing="ij"); d = sph(u, v); a, b = lumps(d)
P = (d * (.86 + .30 * np.minimum(a, 1) + .05 * b)[..., None]).reshape(-1, 3); UV = np.stack([u / (2 * np.pi), v / np.pi], -1).reshape(-1, 2); F = []
idx = lambda i, j: i * (nv + 1) + j
for i in range(nu):
    for j in range(nv):
        q = (idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)); F += ([(q[0], q[1], q[2])] if j else []) + ([(q[0], q[2], q[3])] if j < nv - 1 else [])
F = np.array(F); N = normals(P, F)
if (N * P).sum() < 0: F = F[:, ::-1]; N = -N
mesh("core", P, N, UV, F)
H, Wd = 512, 1024; uu, vv = np.meshgrid((np.arange(Wd) + .5) / Wd * 2 * np.pi, (np.arange(H) + .5) / H * np.pi); a, b = lumps(sph(uu, vv))
save("core", ramp(a + .22 * b + .05 * noise(sph(uu, vv) * 9), [(0, "fff6cf"), (.16, "ffd866"), (.34, "ffa127"), (.58, "f2611a"), (.86, "b92a10")], .022))

# ---- the blades: crescents that hug the ball and lift off at the tail
PP, NN, UU, FF, base = [], [], [], [], 0
for k in range(9):
    ax = R.normal(size=3); ax = ax * .55 + np.array([0, 1.25 * (1 if k % 3 else -1) * .8, 0]); ax /= np.linalg.norm(ax); e = np.cross(ax, [.3, .1, 1.]); e /= np.linalg.norm(e); g = np.cross(ax, e)
    off = R.uniform(-.62, .62); L = R.uniform(1.6, 2.7); wide = R.uniform(.24, .40); rr = np.sqrt(1 - off * off); m = 20
    s = np.linspace(0, 1, m + 1); th = s * L + R.uniform(0, 6.28); lift = 1.05 + .10 * np.sin(s * 3) + .42 * s ** 2.6; w = wide * np.sin(np.pi * np.clip(s, 0, 1) ** .62) ** .8 * (1 - .15 * s)
    mid = (np.cos(th)[:, None] * e + np.sin(th)[:, None] * g) * rr + ax * off
    row = []
    for c, h in ((-1, 0), (-.35, .13), (.45, .10), (1, 0)):
        p = mid * (lift + h * w / wide)[:, None] + ax * (c * w)[:, None]; row.append(p)
    V = np.stack(row, 1).reshape(-1, 3); T = np.stack([np.repeat(s, 4), np.tile([0, .33, .7, 1], m + 1)], -1); f = []
    for i in range(m):
        for j in range(3): q = (4 * i + j, 4 * i + 4 + j, 4 * i + 5 + j, 4 * i + 1 + j); f += [(q[0], q[1], q[2]), (q[0], q[2], q[3])]
    f = np.array(f); n = normals(V, f)
    if (n * V).sum() < 0: f = f[:, ::-1]; n = -n
    back = f[:, ::-1] + len(V)
    PP += [V, V * .995]; NN += [n, -n]; UU += [T, T]; FF += [f + base, back + base]; base += 2 * len(V)
mesh("blades", *map(np.concatenate, (PP, NN, UU, FF)))
y, x = np.mgrid[0:256, 0:512]; s, t = (x + .5) / 512, (y + .5) / 256
st = noise(np.stack([s * 3.0, t * 9 + .8 * np.sin(s * 4), s * 0 + 2.5], -1)); edge = 1 - np.abs(t * 2 - 1)
save("blades", ramp(.95 - .95 * s + .42 * st + .25 * edge, [(0, "8f1c0e"), (.22, "d63c10"), (.46, "fb7a1c"), (.74, "ffbe3c"), (1.02, "fff0b0")], .03))

# ---- painted sheets from the Blender puffs and curls
CACHE = {}
def raw(n):
    if n not in CACHE:
        im = cv2.imread(os.path.join(D, "textures-v2", "puff%d.png" % n), -1); s = im.shape[0] // 8; fr = [im[(f // 8) * s:(f // 8 + 1) * s, (f % 8) * s:(f % 8 + 1) * s] for f in range(64)]
        al = np.max([f[..., 3] for f in fr[2:62]], 0) > 60; yy, xx = np.where(al); h = int(max(np.ptp(xx), np.ptp(yy)) * .53) + 4; cx, cy = (xx.min() + xx.max()) // 2, (yy.min() + yy.max()) // 2; h = min(h, cx, cy, s - cx, s - cy)
        CACHE[n] = [f[cy - h:cy + h, cx - h:cx + h] for f in fr]
    return CACHE[n]
def bleed(rgb, a, n=10):
    m = (a > .5).astype(np.uint8); src = rgb.copy(); k = np.ones((3, 3), np.uint8)
    for _ in range(n):
        g = cv2.dilate(m, k); new = (g == 1) & (m == 0); b = cv2.blur(src * m[..., None], (3, 3)); w = cv2.blur(m.astype(float), (3, 3))[..., None]; src[new] = (b / np.maximum(w, 1e-6))[new]; m = g
    src[m == 0] = rgb[a > .5].mean(0) if (a > .5).any() else (255, 160, 60); return src
KEY = [(0, ("f2641a", "ff9c2a", "ffd25c", "fff7d6")), (.22, ("c8330e", "f76c18", "ffb236", "ffec9e")), (.48, ("6e1a12", "c4340f", "f4731b", "ffc04a")), (.72, ("2c1a1c", "5a2219", "a83a14", "e8701e")), (1, ("231c20", "372c30", "50434a", "6b5a5e"))]
def palette(q, keys=KEY):
    for (a, x), (b, z) in zip(keys, keys[1:]):
        if q <= b: k = (q - a) / (b - a); return [hexa(i) * (1 - k) + hexa(j) * k for i, j in zip(x, z)]
def sheet(name, n, first, last, q1=1., keys=KEY, px=256):
    out = np.zeros((4 * px, 4 * px, 4))
    for k in range(16):
        f = raw(n)[int(round(first + (last - first) * k / 15))]; c = cv2.resize(f, (px, px), interpolation=cv2.INTER_AREA).astype(float) / 255; a = np.clip((c[..., 3] - .12) / .70, 0, 1); a[:2] = a[-2:] = 0; a[:, :2] = a[:, -2:] = 0
        t = c[..., 2]; pal = palette(k / 15 * q1, keys); rgb = np.empty((px, px, 3)); rgb[:] = pal[0]
        for p, col in zip((.24, .53, .86), pal[1:]): w = np.clip((t - p + .05) / .10, 0, 1)[..., None]; rgb = rgb * (1 - w) + col * w
        r, c_ = divmod(k, 4); out[r * px:(r + 1) * px, c_ * px:(c_ + 1) * px] = np.dstack([bleed(rgb, a), a * 255])
    save(name, out[..., :3], out[..., 3] / 255); return out
S = {"fpuffA": sheet("fpuffA", 0, 3, 52), "fpuffB": sheet("fpuffB", 3, 3, 52), "fcurlA": sheet("fcurlA", 6, 4, 58, .62), "fcurlB": sheet("fcurlB", 8, 4, 58, .62)}
# ---- a tongue of flame: grows, bends, tears off
px = 256; out = np.zeros((1024, 1024, 4)); yy, xx = np.mgrid[0:px, 0:px]; X, Y = (xx + .5) / px * 2 - 1, 1 - (yy + .5) / px
for k in range(16):
    q = k / 15; tall = .55 + .40 * min(1, q * 2.4); y = Y / tall; low = max(0, q - .42) / .58 * .92; bend = .20 * np.sin(y * 4.2 - q * 7) * y + .08 * np.sin(y * 9 - q * 13) * y
    w = .56 * np.clip(y * 5 + .02, 0, 1) ** .55 * np.clip(1 - y, 0, 1) ** .85 * (1 - .35 * q); body = 1 - np.abs(X - bend) / np.maximum(w, 1e-4)
    n = noise(np.stack([X * 3.1, Y * 2.6 - q * 3.2, np.full_like(X, q * 1.2 + 9)], -1)); body = body + .55 * n * np.clip(y * 1.6, .1, 1) - np.clip((low - y) * 5, 0, 3) - .30 * q; body[(y > 1) | (Y < .015)] = -1
    a = np.clip(body / .05 + .5, 0, 1); pal = palette(q * .60); rgb = np.empty((px, px, 3)); rgb[:] = pal[0]
    for p, col in zip((.16, .42, .74), pal[1:]): m = np.clip((body - p + .025) / .05, 0, 1)[..., None]; rgb = rgb * (1 - m) + col * m
    a[:2] = a[-2:] = 0; a[:, :2] = a[:, -2:] = 0; r, c = divmod(k, 4); out[r * px:(r + 1) * px, c * px:(c + 1) * px] = np.dstack([bleed(rgb, a), a * 255])
save("tongue", out[..., :3], out[..., 3] / 255); S["tongue"] = out.astype(float)
# ---- burnt ground
y, x = np.mgrid[0:512, 0:512]; X, Y = (x - 255.5) / 256, (y - 255.5) / 256; r = np.hypot(X, Y); th = np.arctan2(Y, X); ray = noise(np.stack([np.cos(th) * 3.4, np.sin(th) * 3.4, r * .7], -1)); n = noise(np.stack([X * 5, Y * 5, X * 0 + 4], -1)); q = r - .24 * ray - .10 * n
a = np.clip((.66 - q) / .05, 0, 1) * .55 + np.clip((.46 - q) / .05, 0, 1) * .37; save("scorch", ramp(q, [(-1, "140f11"), (.30, "1d1516"), (.46, "33241f")], .03), a)
json.dump(ABOUT, open(os.path.join(O, "about.json"), "w")); print(ABOUT)
# ---- look at it all
def over(im, bg): a = im[..., 3:] / 255; return im[..., :3] * a + np.array(bg) * (1 - a)
T = [cv2.resize(over(S[k], (70, 92, 118)), (520, 520), interpolation=cv2.INTER_AREA) for k in S]; T.append(cv2.resize(np.vstack([cv2.imread(O + "/core.png")[..., ::-1], cv2.resize(cv2.imread(O + "/blades.png")[..., ::-1], (1024, 512))]), (520, 520), interpolation=cv2.INTER_AREA).astype(float))
cv2.imwrite(os.path.join(O, "view.jpg"), np.vstack([np.hstack(T[:3]), np.hstack(T[3:6])])[..., ::-1])
