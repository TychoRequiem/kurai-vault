# The body of the Fireball: a head of flame that tears into tongues behind it. Four moments shown in turn. python comet_parts.py -> ingame/comet/*
import sys, os, json
import numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, "fire_parts.py"), encoding="utf-8").read()
exec(compile(src.split("# ---- the core: radius 1")[0].replace('"ingame", "fire"', '"ingame", "comet"'), "head", "exec"))
NU, NV = 96, 34; W = H = 1024; TAU = np.pi * 2
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def ring(A, f, o, c, s, lay=0.0):
    """noise that closes on itself round the body; c, s walk it through the four moments"""
    return noise(np.stack([np.cos(A) * f + c * .55 + o, np.sin(A) * f + s * .55, np.full_like(A, o * 1.7) + lay], -1))
def shell(phase, rad, seed, long, n_t, tw):
    """front pole at -z, open torn rim at +z"""
    c, s = np.cos(phase), np.sin(phase); a = np.linspace(0, TAU, NU + 1); v = np.linspace(0, 1, NV + 1); A, V = np.meshgrid(a, v, indexing="ij")
    fr = A / TAU * n_t + .55 * ring(A, .9, seed, c, s); tri = 1 - np.abs(2 * (fr - np.floor(fr)) - 1); big = ring(A, 1.3, seed + 5, s, c)     # tongues
    tip = (.18 + 1.0 * tri ** 1.5) * (1 + .55 * big)
    th = np.minimum(V / .62, 1) * 1.72; r = np.sin(th); z = -np.cos(th); k = np.clip((V - .62) / .38, 0, 1)
    z = z + k ** 1.15 * long * tip; r = r * (1 - k * (.30 + .22 * (1 - tri))) + .16 * np.sin(k * np.pi) * tri
    lump = noise(np.stack([np.cos(A) * r * 1.5 + seed, np.sin(A) * r * 1.5 + c * .4, z * .9 - s * .4], -1)); ridge = 1 - np.abs(noise(np.stack([np.cos(A) * r * 2.6 + .8 * lump, np.sin(A) * r * 2.6 + seed, z * 1.1 + c * .3], -1))) * 2
    g = 1 + (.13 * lump + .10 * np.clip(ridge, -1, 1)) * ss(0, .12, V); r = r * g * rad; z = np.where(k > 0, z, z * g) * rad
    B = A + tw * (k ** 1.2) + .12 * lump; P = np.stack([np.cos(B) * r, np.sin(B) * r, z], -1).reshape(-1, 3); UV = np.stack([A / TAU, V], -1).reshape(-1, 2); F = []
    for i in range(NU):
        for j in range(NV): p = i * (NV + 1) + j; q = p + NV + 1; F += [(p, q, q + 1), (p, q + 1, p + 1)]
    F = np.array(F); N = normals(P, F); m = (NU // 3) * (NV + 1) + 12
    if (N[m] * (P[m] - [0, 0, 0])).sum() < 0: F = F[:, ::-1]; N = -N
    n = len(P); return np.concatenate([P, P - N * .02]), np.concatenate([N, -N]), np.concatenate([UV, UV * [1, 0] + [0, .985 * .5] + UV * [0, .5]]), np.concatenate([F, F[:, ::-1] + n])
def comet(k):
    ph = k * np.pi / 2; out = [shell(ph, 1.0, 3.0, 1.75, 9, .75)]
    P, N, UV, F = out[0]; return P, N, UV, F
def inner(k): return shell(k * np.pi / 2 + .8, .80, 9.0, 2.35, 7, -.6)
for k in range(4): mesh("comet%d" % k, *comet(k)); mesh("heart%d" % k, *inner(k))

# ---- paint: u round, v from the nose to the torn rim. Dark crust, glowing veins that run back, tips that go out
yy, xx = np.mgrid[0:H, 0:W]; u, v = (xx + .5) / W, (yy + .5) / H; A = u * TAU
def n(fu, fv, o, wx=0.0): B = A + wx; return noise(np.stack([np.cos(B) * fu + o, np.sin(B) * fu, v * fv + o * .7], -1))
warp = n(1.6, 3.0, 2.) * .9 + n(3.4, 5, 5.) * .35
flow = n(4.2, 3.2, 7., warp * .55); fine = n(9.5, 6.5, 13., warp * .8); grain = n(22, 15, 21., warp)
vein = 1 - np.abs(flow + .35 * fine) * 2.3; hair = 1 - np.abs(fine + .4 * grain) * 3.0
heat = .30 + .42 * np.clip(vein, -.7, 1) + .20 * np.clip(hair, -.6, 1) * ss(-.2, .5, vein) + .10 * grain + .16 * n(2.0, 2.4, 31.)
heat = heat + .10 * ss(.30, .0, v) - .46 * ss(.70, 1.0, v + .06 * flow) + .10 * np.exp(-((v - .60) / .12) ** 2)
HOT = [(-.2, "160708"), (.08, "2c0a09"), (.20, "6d160b"), (.33, "b52f0b"), (.48, "e5570f"), (.66, "fb8a1f"), (.84, "ffc04e"), (1.0, "ffe8a4")]
save("comet", ramp(heat, HOT, .06)); save("heart", ramp(heat * .8 + .34 - .25 * v, HOT, .08))
json.dump(ABOUT, open(os.path.join(O, "about.json"), "w")); print(ABOUT)
def look(parts, az, el, px=560):
    im = np.full((px, px, 3), (104., 80, 66)); zb = []
    for (P, N, UV, F), t in parts:
        tex = cv2.imread(O + "/%s.png" % t)[..., ::-1].astype(float); ca, sa, ce, se = np.cos(az), np.sin(az), np.cos(el), np.sin(el)
        X = P[:, 0] * ca + P[:, 2] * sa; Z = -P[:, 0] * sa + P[:, 2] * ca; Y = P[:, 1] * ce - Z * se; Dp = P[:, 1] * se + Z * ce; pt = np.stack([X * px * .25 + px / 2, px / 2 - Y * px * .25], -1)
        tr = pt[F]; e1, e2 = tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]; face = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0] < 0; G = F[face]; c = UV[G].mean(1); col = tex[np.clip((c[:, 1] * H).astype(int), 0, H - 1), np.clip((c[:, 0] * W).astype(int), 0, W - 1)]
        zb += [(d, q, k) for d, q, k in zip(Dp[G].mean(1), pt[G], col)]
    for d, q, k in sorted(zb, key=lambda a: a[0]): cv2.fillConvexPoly(im, q.round().astype(np.int32), k.tolist())
    return im
T = [look([(inner(k), "heart"), (comet(k), "comet")], *a) for k, a in ((0, (.9, .25)), (1, (.9, .25)), (2, (2.6, .3)))]; T.append(cv2.resize(cv2.imread(O + "/comet.png")[..., ::-1], (560, 560)).astype(float))
cv2.imwrite(os.path.join(O, "view.jpg"), np.hstack(T)[..., ::-1].clip(0, 255).astype(np.uint8))
