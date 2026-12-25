# Thrown water: a million drops leave the ground in one turbulent push. Where they catch each other up they fold into sheets, strands and knots,
# the way real water does. Dense water is blue and glossy, thin water is white spray, lit by the sky from above.
# 2048 sheets, 4x4, 512 px a frame. python splash_hd.py splash|spray [quick] [0|1] -> ingame/waterhd/<kind>A.png B.png, <kind>.jpg (quick: six frames, big)
import sys, os, time
import numpy as np, cv2
from scipy.ndimage import map_coordinates, gaussian_filter
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, "ingame", "waterhd"); os.makedirs(O, exist_ok=True)
KIND = sys.argv[1]; QUICK = "quick" in sys.argv; PX = 512; W = 1024; f32 = np.float32; cv2.setNumThreads(4)
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def blur(q, s): return cv2.GaussianBlur(q, (0, 0), s)
SET = dict(splash=dict(g=4.2, T=1.42, sheets=((.86, .30, -.10), (1.0, .26, .0), (.66, .36, .08)), fan=.74, top=3.25),
           spray=dict(g=3.9, T=1.22, sheets=((1.0, .34, -.12), (.85, .30, .10), (.62, .40, .0)), fan=1.0, top=2.25))[KIND]
Y0, LAYERS = -.90, 3
N = 760 if QUICK else 1000

def sheet_of(R, power, wide, lean):
    """one skin of water. X runs along it, s is its share of the push (0 stays low, 1 is the lip)"""
    G = 640; X, s = np.meshgrid((np.arange(N) + .5) / N * 2 - 1, (np.arange(N) + .5) / N, indexing="ij"); X, s = X.astype(f32), s.astype(f32); at = np.stack([(X + 1) / 2 * (G - 1), s * (G - 1)])
    def rnd(sig): a = gaussian_filter(R.normal(size=(G, G)).astype(f32), sig, mode="reflect"); return a / a.std()
    def take(a): return map_coordinates(a, at, order=1, mode="nearest").astype(f32)
    pulls = []                                                                 # what draws it together: wide folds first, then webs, strands and beads
    for sig, c, t0_, t1 in ((58, .70, .0, .9), (25, .80, .02, .55), (11, .92, .08, .50), (5.2, 1.0, .16, .62), (3.0, 1.35, .30, .85)):
        gx, gs = np.gradient(rnd((sig, sig * 1.5))); m = np.sqrt((gx ** 2 + gs ** 2).mean() / 2); pulls.append((take(gx / m) * c * sig / G * 2, take(gs / m) * c * sig * 1.2 / G, t0_, t1))
    line = lambda sig: take(np.repeat(rnd((sig, 60))[:, 320:321], G, 1))
    lip = 1 + .26 * np.tanh(.95 * line(46) + .75 * line(17) + .42 * line(7)); hill = (1 - .46 * np.abs(X) ** 2) * lip; late = (.10 * np.abs(X) ** 1.5 + .05 * line(30)).clip(0)
    drop = R.random((N, N)).astype(f32); mist = drop < .07; ja, jb = [R.normal(size=(N, N)).astype(f32) * np.where(mist, .15, .0040) for _ in range(2)]; sway = take(rnd(70)) * .10
    def go(t):
        tt = np.maximum(t - late, 0); slow = (1 - np.exp(-.5 * tt)) / .5; dx, ds = 0, 0
        for gx, gs, a, b in pulls: w = ss(a, b, t); dx = dx + gx * w; ds = ds + gs * w
        S = np.clip(s + ds, 0, 1.25); XX = X + dx; pushy = SET["top"] * power * hill * (.06 + .94 * S ** .80)
        x = XX * (wide + SET["fan"] * slow * (.45 + .55 * S)) + (lean + sway) * S * slow + ja * slow; y = pushy * tt - .5 * SET["g"] * tt * tt + jb * tt
        w = np.where(mist, .55, 1.0) * (1 - .45 * s); return x.ravel(), y.ravel(), (w * (y > -.02) * (tt > 0)).ravel()
    return go
def splat(x, y, w):
    c = (x * .5 + .5) * W - .5; r = (.5 - (y + Y0) * .5) * W - .5; ok = (c > 1) & (c < W - 2) & (r > 1) & (r < W - 2); c, r, w = c[ok], r[ok], w[ok]
    i, j = c.astype(np.int32), r.astype(np.int32); fx, fy = c - i, r - j; out = np.zeros(W * W)
    for dj, di, k in ((0, 0, (1 - fx) * (1 - fy)), (0, 1, fx * (1 - fy)), (1, 0, (1 - fx) * fy), (1, 1, fx * fy)): out += np.bincount((j + dj) * W + i + di, k * w, W * W)
    return out.reshape(W, W).astype(f32)

DEEP, BODY, THIN, SKY = [np.array(c, f32) for c in ((.015, .17, .33), (.05, .40, .61), (.68, .91, .97), (.96, 1.0, 1.0))]
SUN = np.array([-.40, .74, .54]); SUN /= np.linalg.norm(SUN)
def liquid(f, over, q):
    """f: water in this layer; over: water between it and the sky"""
    m = blur(f, 1.2 + 1.0 * q) * .66 + blur(f, 3.2 + 1.2 * q) * .34; m = m * (1 + 1.1 * q); al = 1 - np.exp(-(m * 1.7) ** (1.35 + 1.0 * q)); h = np.log1p(m * 1.6) * 7 + np.log1p(blur(m, 7) * 1.2) * 10
    gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, scale=.125); gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, scale=.125); l = np.sqrt(gx * gx + gy * gy + 1); nx, ny, nz = -gx / l, gy / l, 1 / l
    thick = np.clip(np.log1p(blur(m, 4)) / 2.3, 0, 1); shade = np.exp(-over); c = BODY + (DEEP - BODY) * (ss(.40, .95, thick) * .8 * (1 - .5 * shade))[..., None]
    c = c + (THIN - c) * np.clip((1 - ss(.08, .50, thick)) + .35 * shade * (1 - ss(.4, .9, thick)), 0, 1)[..., None]                     # thin water lets the light through
    up = np.clip(.45 + .75 * ny, 0, 1); rim = np.clip(1 - nz, 0, 1); c = c + (SKY - c) * np.clip(rim ** 1.3 * up * (.35 + .75 * shade), 0, .96)[..., None]
    sp = np.clip(nx * SUN[0] + ny * SUN[1] + nz * SUN[2], 0, 1); c = c + (1 - c) * (ss(.90, .99, sp) * ss(.18, .5, thick) * (.25 + .75 * shade))[..., None]
    foam = np.clip(blur(np.abs(f - blur(f, 2.2)), 1.6) / (blur(f, 3) + .25) - .22, 0, 1); c = c + (SKY - c) * np.clip(foam * 3.0 * (.6 + .4 * shade), 0, .95)[..., None]   # broken water is white
    return np.clip(c, 0, 1), al

yy, _ = np.mgrid[0:PX * 4, 0:PX * 4].astype(f32) / (PX * 4); day = np.dstack([.30 + .10 * (1 - yy), .22 + .10 * (1 - yy), .17 + .10 * (1 - yy)]); t0 = time.time()
ramp = np.minimum(np.arange(PX), PX - 1 - np.arange(PX)).astype(f32); wall = ss(1, 26, ramp)[None] * ss(1, 26, np.arange(PX, dtype=f32))[:, None]
ground = (1 - ss(-.010, .030, (np.arange(W) / W * 2 - 1) + Y0))[:, None].astype(f32)      # it fades into the ground line
for v in ([int(q) for q in sys.argv[2:] if q in "01"] or ([0] if QUICK else [0, 1])):
    R = np.random.default_rng((31, 78)[v] + (KIND == "spray") * 5); L = [sheet_of(R, *q) for q in SET["sheets"]]; PICK = list(range(0, 16, 3)) if QUICK else list(range(16)); sheet = np.zeros((PX * 4, PX * 4, 4), f32); unit = N * N / 1.0e6 * 2.4
    haze = blur(R.normal(size=(W, W)).astype(f32), 22); haze = haze / haze.std()
    for k in PICK:
        t = .05 + SET["T"] * (k / 15) ** 1.05; F = [splat(*g(t)) / unit for g in L]; whole = sum(F); small = cv2.resize(whole, (W // 4, W // 4), interpolation=cv2.INTER_AREA); over = cv2.resize((np.cumsum(blur(small, 1.5), 0) * .022).astype(f32), (W, W))
        rgb = np.zeros((W, W, 3), f32); al = np.zeros((W, W), f32); fog = cv2.resize(blur(small, 9), (W, W)); fog = (1 - np.exp(-fog * .55)) * np.clip(.62 + .22 * np.roll(haze, -int(t * 90), 0), .1, 1) * (.42 if KIND == "splash" else .60)
        for n in range(LAYERS):
            c, a = liquid(F[n], over * (1.25 - .25 * n), float(ss(.25, .85, k / 15))); c = c * (.80 + .20 * n / (LAYERS - 1))
            for cc, aa in ((c, a),) + (((SKY * np.array([.90, .96, 1], f32), fog),) if n == 0 else ()): aa = aa[..., None]; rgb = cc * aa + rgb * (1 - aa); al = aa[..., 0] + al * (1 - aa[..., 0])
        rgb, al = cv2.resize((rgb * ground[..., None]).astype(f32), (PX, PX), interpolation=cv2.INTER_AREA), cv2.resize((al * ground).astype(f32), (PX, PX), interpolation=cv2.INTER_AREA); rgb = rgb / np.maximum(al, .004)[..., None]; al = al * wall * (1 - ss(12.0, 15.8, k))
        m = np.clip(al * 6, 0, 1)[..., None]; far = blur(rgb * al[..., None], 12) / np.maximum(blur(al, 12), 1e-4)[..., None]; rgb = rgb * m + np.clip(far, 0, 1) * (1 - m); a, b = divmod(k, 4); sheet[a * PX:a * PX + PX, b * PX:b * PX + PX] = np.dstack([rgb, al])
    im = (np.nan_to_num(sheet).clip(0, 1) * 255).round().astype(np.uint8); seen = np.nan_to_num(sheet[..., :3] * sheet[..., 3:] + day * (1 - sheet[..., 3:]))
    if QUICK: g = [seen[(k // 4) * PX:(k // 4) * PX + PX, (k % 4) * PX:(k % 4) * PX + PX] for k in PICK]; out, name = np.vstack([np.hstack(g[:3]), np.hstack(g[3:])]), KIND
    else: cv2.imwrite(os.path.join(O, KIND + "AB"[v] + ".png"), im[..., [2, 1, 0, 3]]); out, name = cv2.resize(seen, (1280, 1280), interpolation=cv2.INTER_AREA), KIND + "AB"[v]
    cv2.imwrite(os.path.join(O, name + ".jpg"), (out[..., ::-1].clip(0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
print("done", round(time.time() - t0))
