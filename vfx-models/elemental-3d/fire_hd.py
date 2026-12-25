# Fire that glows like fire: a 3D gas simulation, seen the way a camera sees it (light adds up through the flame, then exposes the film).
# 2048 sheets, 4x4, 512 px a frame, soft edges; Roblox blends the frames.
# python fire_hd.py ball|burst|lick|dust [quick]  -> ingame/firehd/<kind>A.png B.png (C.png = ball from its end), <kind>.jpg on a daylight ground
import sys, os, time
import numpy as np, cv2
from scipy import fft as F
from scipy.ndimage import map_coordinates, gaussian_filter
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, "ingame", "firehd"); os.makedirs(O, exist_ok=True)
KIND = sys.argv[1]; K = .85 if "quick" in sys.argv else 1.28; PX = 512; f32 = np.float32
pool = ThreadPoolExecutor(7); cv2.setNumThreads(8); FW = 8
even = lambda n: int(F.next_fast_len(int(round(n * K / 2)) * 2, real=True))
SH = tuple(even(n) for n in dict(ball=(100, 100, 200), burst=(124, 124, 132), dust=(124, 124, 124), lick=(80, 80, 168))[KIND]); NX, NY, NZ = SH
R = np.random.default_rng(dict(ball=4, burst=8, lick=15, dust=27)[KIND]); I = np.meshgrid(*[np.arange(n, dtype=f32) for n in SH], indexing="ij")
kx, ky, kz = [q.astype(f32) for q in (F.fftfreq(NX)[:, None, None] * 2 * np.pi, F.fftfreq(NY)[None, :, None] * 2 * np.pi, F.rfftfreq(NZ)[None, None, :] * 2 * np.pi)]
k2 = kx * kx + ky * ky + kz * kz; SOFT = np.exp(-k2 * .16).astype(f32); k2[0, 0, 0] = 1                    # SOFT: no grid-size ripples
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def field(*sig):
    out = 0
    for s, g in sig: q = gaussian_filter(R.normal(size=SH).astype(f32), s * K, mode="wrap"); out = out + g * q / q.std()
    return out.astype(f32)
def flow(U, e):
    """keeps the gas from piling up, and gives the small curls back that the grid smears out"""
    H = [F.rfftn(q, workers=FW) for q in U]; dv = (kx * H[0] + ky * H[1] + kz * H[2]) / k2; H = [(h - k * dv) * SOFT for h, k in zip(H, (kx, ky, kz))]
    W = [F.irfftn(q, s=SH, workers=FW).astype(f32) for q in (1j * (ky * H[2] - kz * H[1]), 1j * (kz * H[0] - kx * H[2]), 1j * (kx * H[1] - ky * H[0]))]
    U = [F.irfftn(h, s=SH, workers=FW).astype(f32) for h in H]; m = np.sqrt(W[0] ** 2 + W[1] ** 2 + W[2] ** 2); n = np.gradient(gaussian_filter(m, 1.0)); l = np.sqrt(n[0] ** 2 + n[1] ** 2 + n[2] ** 2) + 2e-3; n = [q / l for q in n]
    return [U[0] + e * (n[1] * W[2] - n[2] * W[1]), U[1] + e * (n[2] * W[0] - n[0] * W[2]), U[2] + e * (n[0] * W[1] - n[1] * W[0])]
def carry(q, V): return map_coordinates(q, [I[a] - V[a] for a in range(3)], order=1, mode="constant", prefilter=False).astype(f32)
def sharp(q, V):
    f = carry(q, V); b = map_coordinates(f, [I[a] + V[a] for a in range(3)], order=1, mode="constant", prefilter=False); return np.clip(f + .5 * (q - b), 0, np.maximum(f * 1.10, f + .02)).astype(f32)

# ---- the camera
FILM = np.array([2.1, .47, .070], f32)                                    # how fast red, green and blue fill up: red first, then orange, yellow, white
def look(T, S, view, box):
    """what comes out of the fire towards the eye: three sums of light, and how much it hides"""
    if view == 1: T, S = T.transpose(1, 0, 2), S.transpose(1, 0, 2)
    if view == 2: c = int(NZ * .46); T, S = T[:, :, :c].transpose(0, 2, 1), S[:, :, :c].transpose(0, 2, 1)
    if KIND == "dust":                                                     # dust: grey, the ground gives it its colour in the game; soft light from the sky, thin at the rim
        tau = S * .17 / K; clear = np.exp(-np.cumsum(tau, 1)).astype(f32); up = np.exp(-np.cumsum(S[:, :, ::-1], 2)[:, :, ::-1] * .10 / K); side = np.exp(-np.cumsum(S, 0) * .06 / K); a = tau * clear
        cx, cz, h = box; M = np.array([[2 * h / PX, 0, cx - h], [0, -2 * h / PX, cz + h]], f32)
        return np.dstack([cv2.warpAffine(q.T.astype(f32), M, (PX, PX), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderValue=0) for q in (a.sum(1), (a * (.30 + .52 * up + .24 * side)).sum(1))])
    t = np.clip(T - .06, 0, 1.1); e = (t ** 4.4 * 1.5 + .035 * ss(.04, .3, t) * t).astype(f32); soot = S * (.24 if KIND == "burst" else .05); tau = (soot + t * .05) / K
    clear = np.exp(-np.cumsum(tau, 1)).astype(f32); hot = ss(.35, .95, T); L = [(e * clear * w).sum(1) / K for w in (1.0, .50 + .62 * hot, .20 + 1.5 * hot * hot)]
    hide = 1 - np.exp(-(soot.sum(1) / K)); out = L + [hide]
    if KIND == "burst":                                                    # smoke: lit by the sky from above and by the fire inside it
        up = np.exp(-np.cumsum(S[:, :, ::-1], 2)[:, :, ::-1] * .11 / K); side = np.exp(-np.cumsum(S, 0) * .06 / K); glow = gaussian_filter(t ** 2, 5 * K); a = soot * clear / K
        out += [(a * (.22 + .85 * up * .7 + .3 * side)).sum(1), (a * glow).sum(1)]
    cx, cz, h = box; M = np.array([[2 * h / PX, 0, cx - h], [0, -2 * h / PX, cz + h]], f32)
    return np.dstack([cv2.warpAffine(q.T.astype(f32), M, (PX, PX), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderValue=0) for q in out])
TONE = [(.0, (.62, .07, .006)), (.13, (.78, .11, .010)), (.28, (.95, .20, .015)), (.45, (1.0, .37, .035)), (.62, (1.0, .60, .11)), (.78, (1.0, .82, .32)), (.90, (1.0, .95, .66)), (1.0, (1.0, .99, .90))]
TP, TC = np.array([p for p, _ in TONE]), np.array([c for _, c in TONE]); TL = np.stack([np.interp(np.linspace(0, 1, 2048), TP, TC[:, c]) for c in range(3)], -1).astype(f32)
def expose(P, gain):
    if KIND == "dust": al = np.clip(P[..., 0], 0, 1); g = np.clip(P[..., 1] / np.maximum(al, .02), .3, 1.05); return np.repeat((.30 + .66 * np.clip((g - .34) / .70, 0, 1) ** 1.9)[..., None], 3, 2), np.clip(al * 1.06, 0, .94) ** 1.15
    m = np.clip(P[..., 0], 0, None) * gain; hot = np.clip(P[..., 2], 0, None) / np.maximum(P[..., 0], 1e-4)
    a = cv2.GaussianBlur(m, (0, 0), 7); b = cv2.GaussianBlur(m, (0, 0), 22); eps = .05                       # the eye sees the curls inside the glare
    curl = np.log((m + eps) / (a + eps)) * .55 + np.log((a + eps) / (b + eps)) * .30
    q = 1 - np.exp(-m * .62); q = q * (.70 + .22 * np.clip(hot, 0, 1.4)); q = np.clip(.05 + q * .84 + curl * (.22 + .62 * q), 0, 1)
    al = 1 - np.exp(-m * 3.4); g = 1 - np.exp(-(.10 * a + .16 * cv2.GaussianBlur(m, (0, 0), 30)) * 1.0); light = TL[(q * 2047).astype(int)]
    rim = np.clip(g * .55, 0, 1); full = 1 - (1 - al) * (1 - rim); rgb = (light * al[..., None] + np.array([1.0, .30, .03], f32) * (rim * (1 - al))[..., None]) / np.maximum(full, .004)[..., None]; al = full
    if KIND == "burst":
        hide = np.clip(P[..., 3], 0, 1); sm = np.clip(P[..., 4:5], 0, None) * np.array([.36, .315, .30], f32) + np.clip(P[..., 5:6], 0, None) * np.array([2.4, .62, .12], f32); sm = sm / np.maximum(hide, .02)[..., None]
        fire = al * np.clip(q * 1.6 + .15, 0, 1); full = 1 - (1 - fire) * (1 - hide); rgb = (rgb * fire[..., None] + np.clip(sm, 0, 1) * (hide * (1 - fire))[..., None]) / np.maximum(full, .004)[..., None]; al = full
    return np.clip(rgb, 0, 1), al
# ---- what burns
z = I[2]; x0, y0 = NX / 2, NY / 2; U = [np.zeros(SH, f32) for _ in range(3)]; S = np.zeros(SH, f32); SUB = 2
if KIND == "ball":
    zc = 37 * K; dx, dy, dz = [(q / K).astype(f32) for q in (I[0] - x0, I[1] - y0, z - zc)]; r = np.sqrt(dx * dx + dy * dy + dz * dz); n = field((8, 1), (3.6, .6)); n2 = field((6.5, 1), (2.8, .75))
    def feed(i): a = np.roll(np.roll(n, int(i * 2.6 * K), 2), int(i * 1.4 * K), 0); b = np.roll(np.roll(n2, int(i * 3.4 * K), 2), -int(i * 1.8 * K), 1); return (ss(28.5, 17, r + 2.6 * a) * np.clip(.72 + .30 * b, .12, 1.08)).astype(f32)
    T = feed(0); far = np.sqrt(dx * dx + dy * dy); WIND = ((4.6 * ss(12, 40, r) + 1.1) * np.exp(-(far / 46) ** 2) * K).astype(f32); WAY = ((dz - 14).clip(0, 200) / 60).astype(f32); NF, LIFT, SW, WARM, TAKE = 60, .05, .48, 26, 32; VIEWS = (0, 1, 2); GAIN = .30
elif KIND == "lick":
    zc = 21 * K; dx, dy, dz = [(q / K).astype(f32) for q in (I[0] - x0, I[1] - y0, z - zc)]; r = np.sqrt(dx * dx + dy * dy + (dz * .9) ** 2); n = field((5, 1), (2.4, .7)); n2 = field((6, 1), (2.6, .7))
    def feed(i): a = np.roll(n, int(i * 5 * K), 2); b = np.roll(n2, -int(i * 4 * K), 2); on = ss(-3, .5, i) * (1 - ss(13, 19, i)); return (ss(19, 8, r + 2.6 * a) * np.clip(.84 + .28 * b, .2, 1.08) * on).astype(f32)
    T = feed(0); WIND = (2.4 * K * np.exp(-(dx * dx + dy * dy) / 23 ** 2)).astype(f32); SX = field((10, 1)) * .5 * K; NF, LIFT, SW, WARM, TAKE = 24, .24, .34, 0, 24; VIEWS = (0, 1); GAIN = .30
elif KIND == "dust":
    zc = 36 * K; dx, dy, dz = [(q / K).astype(f32) for q in (I[0] - x0, I[1] - y0, z - zc)]; r = np.sqrt(dx * dx + dy * dy + (dz * 1.4) ** 2) + 1e-3; n = field((9, 1), (4.5, .8), (2.2, .5), (1.2, .22)); n2 = field((6, 1), (2.4, .7))
    fuel = ss(25, 13, r + 3.4 * n); T = np.zeros(SH, f32); S = (fuel * np.clip(1.0 + .35 * n2, .3, 1.6)).astype(f32); push = (6.0 + 3.4 * n) * ss(40, 5, r) * ss(0, 9, r) * K; U = [(push * q / r * w).astype(f32) for q, w in ((dx, 1), (dy, 1), (dz, .75))]; U[2] = (U[2] + 1.3 * K * ss(28, 5, r)).astype(f32)
    NF, LIFT, SW, WARM, TAKE = 48, .30, .62, 0, 48; VIEWS = (0, 1); GAIN = 1
else:
    zc = 50 * K; dx, dy, dz = [(q / K).astype(f32) for q in (I[0] - x0, I[1] - y0, z - zc)]; r = np.sqrt(dx * dx + dy * dy + dz * dz) + 1e-3; n = field((8, 1), (4, .8), (2.0, .5), (1.2, .25)); n2 = field((6, 1), (2.6, .8), (1.4, .4))
    fuel = ss(27, 14, r + 5 * n); T = (fuel * np.clip(.95 + .30 * n2, .25, 1.12)).astype(f32); S = (fuel * .25).astype(f32); push = (6.4 + 2.6 * n) * ss(38, 6, r) * ss(0, 9, r) * K; U = [(push * q / r).astype(f32) for q in (dx, dy, dz)]
    NF, LIFT, SW, WARM, TAKE = 46, .10, .44, 0, 46; VIEWS = (0, 1); GAIN = .42
BOX = dict(dust={0: (x0, 54 * K, 53 * K), 1: (y0, 54 * K, 53 * K)}, ball={0: (x0, 71 * K, 69 * K), 1: (y0, 71 * K, 69 * K), 2: (x0, y0, 40 * K)}, lick={0: (x0, 57 * K, 57 * K), 1: (y0, 57 * K, 57 * K)}, burst={0: (x0, 61 * K, 49 * K), 1: (y0, 61 * K, 49 * K)})[KIND]
var = np.clip(1 + .45 * field((8, 1), (3, .5)), .35, 2.2); REC = {v: [] for v in VIEWS}; t0 = time.time()
PICK = dict(dust=[4, 6, 8, 10, 12, 14, 17, 20, 23, 26, 29, 32, 35, 39, 43, 47], ball=list(range(26, 58)), lick=[0, 1, 3, 4, 6, 7, 9, 10, 12, 13, 15, 17, 18, 20, 21, 23], burst=[0, 1, 2, 4, 6, 8, 11, 14, 17, 20, 24, 28, 32, 36, 40, 45])[KIND]
KEEP = os.path.join(O, KIND + "_light.npz"); GRADE = "grade" in sys.argv
for i in range(0 if GRADE else NF):
    if i in PICK: [REC[v].append(look(T, S, v, BOX[v])) for v in VIEWS]
    if i >= PICK[-1]: break
    for j in range(SUB):
        U[2] = U[2] + (LIFT * (T * 1.5 + .22 * S) * K / SUB * 2).astype(f32); U = flow(U, SW / SUB); d = dict(burst=.955, dust=.965).get(KIND, .972); U = [(q * d).astype(f32) for q in U]; V = [q / SUB for q in U]; q = i + j / SUB
        if KIND == "ball":
            T = np.maximum(T - .070 / SUB * ss(.1, .9, np.roll(n, int(q * 5 * K), 2)) * ss(26, 64, dz), feed(q)).clip(0, 1.1).astype(f32); V = [V[0] + (np.sin(z / K * .075 - q * .42) * WAY * K / SUB).astype(f32), V[1] + (np.cos(z / K * .068 - q * .39) * WAY * K / SUB).astype(f32), V[2] + WIND / SUB]
        if KIND == "lick": T = np.maximum(T, feed(q)); o = int(q * 6 * K); V = [V[0] + np.roll(SX, o, 2) / SUB, V[1] + np.roll(SX, o + NZ // 2, 2) / SUB, V[2] + WIND / SUB]
        a = pool.submit(sharp, T, V); b = pool.submit(carry, S, V); c = [pool.submit(carry, u, V) for u in U]; T, S, U = a.result(), b.result(), [q.result() for q in c]
        T2 = np.clip(T - (.010 + .046 * (1 - np.clip(T, 0, 1))) * dict(ball=.62, lick=.70, dust=1, burst=.60)[KIND] * var * (1 + (i / NF if KIND != "ball" else .5)) * (2 / SUB) , 0, 1.1); S = np.clip(S + (T - T2) * (.95 if KIND == "burst" else .15), 0, 1.6); S = np.clip(S - (.004 + .012 * (i / NF) ** 2) * dict(burst=1, dust=.55).get(KIND, 2.4), 0, 2).astype(f32); T = T2.astype(f32)
    if i % 3 == 0: var = np.roll(var, int(R.integers(1, 9)), int(R.integers(0, 3)))
    if i % 12 == 0: print(i, round(time.time() - t0), "s", "speed", round(float(max(np.abs(q).max() for q in U)), 1), flush=True)

# ---- onto the sheet
if GRADE: q = np.load(KEEP); REC = {v: list(q["v%d" % v].astype(f32)) for v in VIEWS}
else: np.savez(KEEP, **{"v%d" % v: np.array(REC[v], np.float16) for v in VIEWS})
show = []; ramp = np.minimum(np.arange(PX), PX - 1 - np.arange(PX)); edge = ss(2, 40, np.minimum.outer(ramp, ramp).astype(f32)); tip = ss(0, 190, np.arange(PX, dtype=f32))[:, None]
yy, xx = np.mgrid[0:PX * 4, 0:PX * 4].astype(f32) / (PX * 4); day = np.dstack([.36 + .30 * (1 - yy), .30 + .42 * (1 - yy), .26 + .60 * (1 - yy)])
for v in VIEWS:
    P = REC[v]
    if KIND == "ball": P = [P[k + 16] * (1 - k / 16) + P[k] * (k / 16) for k in range(16)]      # light of the end melts into the start: an endless loop
    sheet = np.zeros((PX * 4, PX * 4, 4), f32)
    for k, q in enumerate(P):
        rgb, al = expose(q, GAIN); al = al * edge * (tip if KIND == "ball" and v < 2 else 1)
        if KIND != "ball": al = al * (1 - ss(8 if KIND == "dust" else 13.2, 15.6, k) * .92)
        m = np.clip(al * 6, 0, 1)[..., None]; far_ = cv2.GaussianBlur(rgb * al[..., None], (0, 0), 14) / np.maximum(cv2.GaussianBlur(al, (0, 0), 14), 1e-4)[..., None]; rgb = rgb * m + np.clip(far_, 0, 1) * (1 - m)      # clean colour under the soft edge
        a, b = divmod(k, 4); sheet[a * PX:a * PX + PX, b * PX:b * PX + PX] = np.dstack([rgb, al])
    dith = R.random(sheet.shape, f32) - .5; im = (sheet.clip(0, 1) * 255 + dith * .8).round().clip(0, 255).astype(np.uint8); cv2.imwrite(os.path.join(O, KIND + "ABC"[v] + ".png"), im[..., [2, 1, 0, 3]])
    show.append(cv2.resize(sheet[..., :3] * sheet[..., 3:] + day * (1 - sheet[..., 3:]), (1024, 1024), interpolation=cv2.INTER_AREA))
cv2.imwrite(os.path.join(O, KIND + ".jpg"), (np.hstack(show)[..., ::-1].clip(0, 1) * 255).astype(np.uint8)); print("done", round(time.time() - t0))
