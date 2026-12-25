# Real 3D fire for the Fireball: heat, soot and swirl in a box, seen from two sides, as 4x4 sheets for Roblox.
# python fire3d.py burst|lick|dust|ball [quick]   ball = the comet: a burning ball in a head wind, loops; A,B from the side (it flies down), C from its end   -> ingame/fire3d/<name>A.png, <name>B.png, <name>.jpg (check picture on brown ground)
import sys, os, time
import numpy as np, cv2
from scipy import fft as F
from scipy.ndimage import map_coordinates, gaussian_filter
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, "ingame", "fire3d"); os.makedirs(O, exist_ok=True)
KIND = sys.argv[1]; QUICK = "quick" in sys.argv; W = 6; pool = ThreadPoolExecutor(W); cv2.setNumThreads(W)
f32 = np.float32; DUST = KIND == "dust"; COMET = KIND == "ball"; BIG = KIND in ("burst", "dust")
SH = dict(burst=(112, 112, 128), dust=(112, 112, 128), lick=(72, 72, 160), ball=(96, 96, 184))[KIND]
if QUICK: SH = tuple(int(s * .6) for s in SH)
NX, NY, NZ = SH; K = NX / dict(burst=112, dust=112, lick=72, ball=96)[KIND]            # K keeps the shape the same at every grain
R = np.random.default_rng({"burst": 5, "lick": 11, "dust": 23, "ball": 31}[KIND])
I = np.meshgrid(*[np.arange(n, dtype=f32) for n in SH], indexing="ij")
kx, ky, kz = F.fftfreq(NX)[:, None, None] * 2 * np.pi, F.fftfreq(NY)[None, :, None] * 2 * np.pi, F.rfftfreq(NZ)[None, None, :] * 2 * np.pi
kx, ky, kz = kx.astype(f32), ky.astype(f32), kz.astype(f32); k2 = kx * kx + ky * ky + kz * kz; k2[0, 0, 0] = 1
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def field(*sig):
    """layers of soft noise, sigma in grid cells of the full grain"""
    out = 0
    for s, g in sig: q = gaussian_filter(R.normal(size=SH).astype(f32), s * K, mode="wrap"); out = out + g * q / q.std()
    return out
def project(U):
    H = list(pool.map(lambda q: F.rfftn(q), U)); dv = (kx * H[0] + ky * H[1] + kz * H[2]) / k2
    return list(pool.map(lambda a: F.irfftn(a[0] - a[1] * dv, s=SH).astype(f32), zip(H, (kx, ky, kz))))
def swirl(U, e):
    """gives back the small eddies that the grid smears out"""
    g = list(pool.map(lambda q: np.gradient(q), U)); w = [g[2][1] - g[1][2], g[0][2] - g[2][0], g[1][0] - g[0][1]]; m = np.sqrt(sum(q * q for q in w)); n = np.gradient(m); l = np.sqrt(sum(q * q for q in n)) + 1e-4; n = [q / l for q in n]
    return [U[0] + e * (n[1] * w[2] - n[2] * w[1]), U[1] + e * (n[2] * w[0] - n[0] * w[2]), U[2] + e * (n[0] * w[1] - n[1] * w[0])]
def carry(Q, U):
    P = [I[a] - U[a] for a in range(3)]; return list(pool.map(lambda q: map_coordinates(q, P, order=1, mode="constant", prefilter=False).astype(f32), Q))
def sharp(q, U):
    """second order, so flames keep their edges"""
    P, B = [I[a] - U[a] for a in range(3)], [I[a] + U[a] for a in range(3)]
    f = map_coordinates(q, P, order=1, mode="constant", prefilter=False); b = map_coordinates(f, B, order=1, mode="constant", prefilter=False); r = f + .5 * (q - b); return np.clip(r, 0, np.maximum(f * 1.18, f + .03)).astype(f32)

hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], f32) / 255
HEAT = [(.0, "120809"), (.14, "3a0a08"), (.24, "8c1a0a"), (.36, "d23c0c"), (.50, "f4701a"), (.68, "ffa634"), (.88, "ffdc84"), (1.05, "fff3cf")]
HP, HC = np.array([p for p, _ in HEAT], f32), np.stack([hexa(c) for _, c in HEAT])
LUT = np.stack([np.interp(np.linspace(0, 1.1, 1024), HP, HC[:, c]) for c in range(3)], -1).astype(f32)
def flame(T, view, box, px=256):
    if view: T = T.transpose(1, 0, 2)
    cx, cz, h = box; M = np.array([[2 * h / px, 0, cx - h], [0, -2 * h / px, cz + h]], f32); q = (np.clip(T - .10, 0, 1) ** 1.35).sum(1) / K
    q = cv2.warpAffine(q.T.astype(f32), M, (px, px), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderValue=0); g = cv2.warpAffine(np.clip(T, 0, 1).max(1).T.astype(f32), M, (px, px), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderValue=0)
    fine = q - cv2.GaussianBlur(q, (0, 0), 5); i = 1 - np.exp(-np.clip(q, 0, 99) * .135); heat = np.clip(.10 + .74 * i * (.55 + .45 * g) + .055 * fine, 0, 1.0); return LUT[(heat / 1.1 * 1023).astype(int)], ss(.12, .34, heat) * ss(.10, .22, g)
def comet(T, view, box, px=256):
    """glows through and through: how thick the fire is there, and what its near side looks like"""
    if view == 1: T = T.transpose(1, 0, 2)
    if view == 2: T = T[:, :, :int(NZ * .42)].transpose(0, 2, 1)
    cx, cz, h = box; M = np.array([[2 * h / px, 0, cx - h], [0, -2 * h / px, cz + h]], f32)
    hot = ss(.10, .62, T); a = 1 - np.exp(-hot * .16 / K); tr = np.cumprod(1 - a, 1); w = np.concatenate([np.ones_like(tr[:, :1]), tr[:, :-1]], 1) * a
    al = w.sum(1); near = (w * T).sum(1) / np.maximum(al, 1e-3); thick = np.clip(T - .12, 0, 1).sum(1) / K
    up = lambda q: cv2.warpAffine(q.T.astype(f32), M, (px, px), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderValue=0)
    al, near, thick = up(al), up(near), up(thick); fine = near - cv2.GaussianBlur(near, (0, 0), 7); i = 1 - np.exp(-np.clip(thick, 0, 99) * .085)
    heat = np.clip(.15 + .45 * i ** 1.3 + .42 * near * i ** .6 + 2.0 * fine, 0, 1.08); return LUT[(heat / 1.1 * 1023).astype(int)], ss(.10, .55, al)
def shoot(T, S, view, box, px=256):
    if COMET: return comet(T, view, box, px)
    if KIND == "lick": return flame(T, view, box, px)
    """walks through the fire from front to back. view 0 looks along y, 1 along x"""
    if view: T, S = T.transpose(1, 0, 2), S.transpose(1, 0, 2)
    top = np.exp(-np.cumsum(S[:, :, ::-1], 2)[:, :, ::-1] * .10 / K); glow = gaussian_filter(T, 5 * K)
    side = np.exp(-np.cumsum(S, 0) * .05 / K)
    cx, cz, h = box; col = np.zeros((px, px, 3), f32); tr = np.ones((px, px), f32); M = np.array([[2 * h / px, 0, cx - h], [0, -2 * h / px, cz + h]], f32)
    up = lambda q: cv2.warpAffine(q.T, M, (px, px), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderValue=0)
    old = None; N = 5
    for j in range(T.shape[1]):
        if max(T[:, j].max(), S[:, j].max()) < .03: old = None; continue
        new = [up(q[:, j]) for q in (T, S, top, glow, side)]; prev, old = old or new, new
        for m in range(1, N + 1):
          t, s, l, g, d = [p + (q - p) * (m / N) for p, q in zip(prev, new)]; t = np.clip(t, 0, 1.09); s = np.clip(s, 0, 2)
          hot = ss(.16, .46, t); a = 1 - np.exp(-(hot * .30 + ss(.05, .30, s) * s * .30) / K / N)
          fire = LUT[(t / 1.1 * 1023).astype(int)]; soot = (np.array([.115, .085, .085], f32) + np.array([.34, .27, .235], f32) * (.65 * l * l + .35 * d * d)[..., None]) + np.array([1.0, .30, .07], f32) * np.clip(g * 1.5, 0, .75)[..., None]
          if DUST: soot = np.clip(np.array([.36, .345, .33], f32) + np.array([.62, .61, .59], f32) * (.72 * l * l + .28 * d * d)[..., None], 0, 1)
          c = soot * (1 - hot[..., None]) + fire * hot[..., None]; col += (tr * a)[..., None] * c; tr *= 1 - a
    al = 1 - tr; al2 = ss(.06, .90, al) if DUST else ss(.10, .62, al); return col / np.maximum(al, 1e-3)[..., None], al2

z = I[2]; x0, y0 = NX / 2, NY / 2; T = np.zeros(SH, f32); S = T.copy(); U = [T.copy() for _ in range(3)]
if BIG:
    zc = NZ * .40; dx, dy, dz = I[0] - x0, I[1] - y0, z - zc; r = np.sqrt(dx * dx + dy * dy + dz * dz) / K + 1e-3; n = field((9, 1), (4.5, .7), (2.2, .4)); n2 = field((7, 1), (3, .6))
    fuel = ss(25, 14, r + 5.0 * n); T = fuel * np.clip(.98 + .30 * n2, .25, 1.12); S = fuel * .35; push = (4.6 + 1.7 * n) * ss(34, 6, r) * ss(0, 9, r); U = [push * q / (r * K) * K for q in (dx, dy, dz)]
    NF, SUB, LIFT, COOL, SW = 44, 2, .115, 1.0, .42; PICK = [0, 1, 2, 4, 6, 8, 11, 14, 17, 20, 23, 27, 31, 35, 39, 43]
    if DUST:                                                              # ground dust: a low lump that rolls outwards, no heat at all
        zc = NZ * .26; dz = z - zc; r = np.sqrt(dx * dx + dy * dy + (dz * 1.5) ** 2) / K + 1e-3; fuel = ss(21, 11, r + 6.0 * n); T = fuel * .0; S = fuel * np.clip(.95 + .5 * n2, .2, 1.5); push = (3.4 + 2.0 * n) * ss(32, 5, r) * ss(0, 8, r); U = [push * dx / r, push * dy / r, push * dz / r * .7 + 1.3 * K * ss(26, 4, r)]; LIFT = .10; SW = .60; PICK = [8, 10, 11, 13, 15, 17, 19, 21, 23, 25, 28, 31, 34, 37, 40, 43]
elif COMET:
    zc = NZ * .17; dx, dy, dz = I[0] - x0, I[1] - y0, z - zc; r = np.sqrt(dx * dx + dy * dy + dz * dz) / K; n = field((7, 1), (3.4, .7), (1.8, .35)); n2 = field((7, 1), (3, .7))
    def feed(i):
        """the ball: always burning, always turning over"""
        a = np.roll(np.roll(n, int(i * 3 * K), 2), int(i * 1.5 * K), 0); b = np.roll(np.roll(n2, int(i * 4 * K), 2), -int(i * 2 * K), 1); return (ss(30, 20, r + 2.7 * a) * np.clip(.80 + .38 * b, .15, 1.12)).astype(f32)
    T = feed(0); far = np.sqrt(dx * dx + dy * dy) / K; WIND = ((5.0 * ss(14, 40, r) + 1.0) * np.exp(-(far / 46) ** 2) * K).astype(f32); WAY = ((dz / K - 10).clip(0, 200) / 60).astype(f32)
    NF, SUB, LIFT, COOL, SW = 62, 2, .05, .70, .95; PICK = list(range(28, 60))
else:
    zc = NZ * .09; dx, dy, dz = I[0] - x0, I[1] - y0, z - zc; r = np.sqrt(dx * dx + dy * dy + (dz * .9) ** 2) / K; n = field((5, 1), (2.4, .8)); n2 = field((6, 1), (2.6, .7))
    def feed(i):
        """the foot of the flame: burns, sways, goes out"""
        a = np.roll(n, int(i * 5 * K), 2); b = np.roll(n2, -int(i * 4 * K), 2); on = ss(-3, .5, i) * (1 - ss(13, 19, i)); return (ss(16.5, 6, r + 4.6 * a) * np.clip(.86 + .26 * b, .2, 1.1) * on).astype(f32)
    T = feed(0); WIND = (2.3 * K * np.exp(-(dx * dx + dy * dy) / (20 * K) ** 2)).astype(f32); SX = (field((10, 1)) * .55 * K).astype(f32)
    NF, SUB, LIFT, COOL, SW = 24, 2, .24, .92, .62; PICK = [0, 1, 3, 4, 6, 7, 9, 10, 12, 13, 15, 17, 18, 20, 21, 23]
DET = None
if KIND == "burst":                                                       # the fine cracks between the flames, too small for the grid to carry
    q = field((2.6, 1), (1.4, .55)); w = field((6, 1)); DET = (1 - np.abs(q + .35 * w) * 1.15).clip(-.9, 1).astype(f32)
T, S, U = T.astype(f32), S.astype(f32), [q.astype(f32) for q in U]; FR = []; t0 = time.time(); var = np.clip(1 + .45 * field((8, 1), (3, .6)), .35, 2.2).astype(f32)
for i in range(NF):
    if i in PICK: FR.append((T.copy() if DET is None else np.clip(T * (.80 + .36 * np.roll(DET, int(i * .7 * K), 2)), 0, 1.02), S.copy()))
    for _ in range(SUB):
        U[2] = U[2] + (LIFT * (T * 1.5 + .22 * S) * K / SUB * 2).astype(f32); U = swirl(U, SW / SUB); U = project(U); drag = .955 if BIG else .975; U = [q * drag for q in U]; V = [q / SUB for q in U]
        if KIND == "lick": T = np.maximum(T, feed(i)); V = [V[0] + np.roll(SX, int(i * 6 * K), 2) / SUB, V[1] + np.roll(SX, int(i * 6 * K) + NZ // 2, 2) / SUB, V[2] + WIND / SUB]
        if COMET:
            q = i + _ / SUB; T = np.maximum(T - .075 / SUB * ss(.1, .9, np.roll(n, int(q * 5 * K), 2)) * ss(24, 60, dz / K), feed(q)).clip(0, 1.12).astype(f32); V = [V[0] + (np.sin(z / K * .075 - q * .42) * WAY * 1.0 * K / SUB).astype(f32), V[1] + (np.cos(z / K * .068 - q * .39) * WAY * 1.0 * K / SUB).astype(f32), V[2] + WIND / SUB]
        old = T; T1 = pool.submit(sharp, T, V); S1 = pool.submit(sharp, S, V); U = carry(U, V); T, S = T1.result(), S1.result()
        cool = (.012 + .050 * (1 - np.clip(T, 0, 1))) * COOL * var * (1 + i / NF); T2 = np.clip(T - cool, 0, 1.12); S = np.clip(S + (T - T2) * (.85 if BIG else .16), 0, 1.6); S = np.clip(S - (.004 + .012 * (i / NF) ** 2) * ((2.1 if DUST else 1) if BIG else 2.4), 0, 2); T = T2.astype(f32); S = S.astype(f32)
        if i % 3 == 0: var = np.roll(var, int(R.integers(1, 9)), int(R.integers(0, 3)))
    if i % 10 == 0: print(i, round(time.time() - t0), "s heat", round(float(T.max()), 2), "speed", round(float(max(np.abs(q).max() for q in U)), 1), flush=True)
if COMET: FR = [tuple(b * (1 - k / 16) + a * (k / 16) for a, b in zip(FR[k], FR[k + 16])) for k in range(16)]      # the end runs into the start
# the square that holds it at every moment, per side
def bleed(rgb, a, n=20):
    m = (a > .35).astype(np.uint8); src = rgb.copy(); k = np.ones((3, 3), np.uint8)
    for _ in range(n):
        g = cv2.dilate(m, k); new = (g == 1) & (m == 0); b = cv2.blur(src * m[..., None], (3, 3)); w = cv2.blur(m.astype(f32), (3, 3))[..., None]; src[new] = (b / np.maximum(w, 1e-6))[new]; m = g
    src[m == 0] = (.72, .70, .68) if DUST else (.35, .10, .05); return src
show = []
for v in ((0, 1, 2) if COMET else (0, 1)):
    seen = np.max([(t[:, :, :int(NZ * .42)].max(2) if v == 2 else t.max(1 - v)) - .22 if COMET else np.maximum(t.max(1 - v) - .12, s.max(1 - v) - .22) for t, s in FR], 0) > 0; a, b = np.where(seen); h = max(np.ptp(a), np.ptp(b)) / 2 * 1.04 + 2; box = ((a.min() + a.max()) / 2, (b.min() + b.max()) / 2, h); sheet = np.zeros((1024, 1024, 4), f32)
    if COMET and v < 2: h = NZ * .375; box = (x0, b.min() + h - 3 * K, h)
    for k, (t, s) in enumerate(FR):
        c, al = shoot(t, s, v, box); fade = 1 if COMET else 1 - ss(12.5, 16.2, k); edge = np.minimum.outer(np.minimum(np.arange(256), 255 - np.arange(256)), np.full(256, 255)); edge = np.minimum(edge, edge.T); al = al * ss(1, 9, edge)
        al = np.clip((al - (1 - fade)) / max(fade, .05), 0, 1) * min(1, fade * 1.6); p, q = divmod(k, 4); sheet[p * 256:p * 256 + 256, q * 256:q * 256 + 256] = np.dstack([bleed(c, al), al])
    im = (sheet.clip(0, 1) * 255).round().astype(np.uint8); cv2.imwrite(os.path.join(O, "%s%s.png" % (KIND, "ABC"[v])), im[..., [2, 1, 0, 3]])
    bg = np.array([104, 80, 66], f32) / 255; show.append(sheet[..., :3] * sheet[..., 3:] + bg * (1 - sheet[..., 3:])); print("side", v, "box", [round(float(q), 1) for q in box], flush=True)
cv2.imwrite(os.path.join(O, KIND + ".jpg"), (np.hstack(show)[..., ::-1].clip(0, 1) * 255).astype(np.uint8)); print("done", round(time.time() - t0))
