# The wind blade: a sickle of packed air, flies towards -z, 2 wide (x), flat (y). edge0-3: the hard cutting edge, body0-3: torn sheets of air
# that trail behind it, whirl0-1: air that turns round and up (for the burst). python gust_parts.py  -> ingame/gust/*
import os, json
import numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, "fire_parts.py"), encoding="utf-8").read()
exec(compile(src.split("# ---- the core: radius 1")[0].replace('"ingame", "fire"', '"ingame", "gust"'), "head", "exec"))
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def grid(n, m, flip=False):
    F = []
    for i in range(n):
        for j in range(m): a = i * (m + 1) + j; b = a + m + 1; F += [(a, b, b + 1), (a, b + 1, a + 1)]
    F = np.array(F); return F[:, ::-1] if flip else F
def two(P, UV, F):
    N = normals(P, F); m = len(P); return np.concatenate([P, P - N * .003]), np.concatenate([N, -N]), np.concatenate([UV, UV]), np.concatenate([F, F[:, ::-1] + m])
def n3(a, b, c): return noise(np.stack([a, b, np.broadcast_to(np.asarray(c, float), np.shape(a))], -1))

for k in range(4):
    # the edge: a lens in section, thickest behind the cut, thin as paper at both tips
    n, m = 60, 12; th = np.linspace(-1.42, 1.42, n + 1); s = np.linspace(0, 2 * np.pi, m + 1); T, S = np.meshgrid(th, s, indexing="ij"); w = np.cos(T / 1.42 * np.pi / 2) ** .8
    c = (np.cos(S) + 1) / 2; deep = w * (.30 + .07 * n3(T * 3, k * 3.1 + 0 * T, 1.)); rad = 1 - (1 - c) * deep; y = np.sin(S) * .040 * w * (1 - .55 * c); jagged = (1 - c) * w * .10 * n3(T * 9, k * 5. + 0 * T, 4.); rad = rad - jagged
    P = np.stack([np.sin(T) * rad, y, .42 - np.cos(T) * rad * 1.02], -1).reshape(-1, 3); UV = np.stack([(T + 1.42) / 2.84, .02 + .21 * (1 - c) + 0 * T], -1).reshape(-1, 2); F = grid(n, m); N = normals(P, F)
    mesh("edge%d" % k, P, N, UV, F)
    # the sheets: five torn strips that follow the sickle, each lifted and rolled a little more than the last
    L = []
    for j in range(5):
        n, m = 44, 8; rg = np.random.default_rng(90 + k * 7 + j); a, b = sorted(rg.uniform(-1.3, 1.3, 2)); b = max(b, a + 1.1); a, b = max(a, -1.36), min(b, 1.36); th = np.linspace(a, b, n + 1); s = np.linspace(0, 1, m + 1); T, S = np.meshgrid(th, s, indexing="ij"); q = (T - a) / (b - a); w = np.sin(q * np.pi) ** .7
        R0 = .92 - .13 * j; rad = R0 - S * w * (.16 + .05 * j); lift = (.05 + .05 * j) * (-1) ** j; y = lift * S * w + .05 * n3(T * 2.4, S * 1.5, k + j * 3.) * w * (.5 + j * .35); back = .10 * j + S * w * (.16 + .08 * j) + .05 * n3(T * 3, S * 2, 9. + k + j)
        P = np.stack([np.sin(T) * (rad + .06 * j), y, .42 - np.cos(T) * rad + back * .9], -1).reshape(-1, 3); UV = np.stack([q, .27 + .70 * ((j % 4) + .06 + .86 * S) / 4], -1).reshape(-1, 2); L.append(two(P, UV, grid(n, m)))
    o = 0; Q = [[], [], [], []]
    for p, nn, uv, f in L: Q[0].append(p); Q[1].append(nn); Q[2].append(uv); Q[3].append(f + o); o += len(p)
    mesh("body%d" % k, *[np.concatenate(q) for q in Q])
for k in range(2):
    L = []; rg = np.random.default_rng(140 + k)
    for j in range(7):
        n, m = 54, 5; a0 = rg.uniform(0, 6.28); sp = rg.uniform(2.6, 4.4); h0 = rg.uniform(0, .5); q = np.linspace(0, 1, n + 1); s = np.linspace(0, 1, m + 1); T, S = np.meshgrid(q, s, indexing="ij"); w = np.sin(T * np.pi) ** .7; rad = (.42 + .10 * j * .7) * (.72 + .55 * T) + .03 * n3(T * 5, S, j * 2.); a = a0 + sp * T
        P = np.stack([np.cos(a) * rad, h0 + .55 * T + (S - .5) * w * (.10 + .10 * rg.random()), np.sin(a) * rad], -1).reshape(-1, 3); UV = np.stack([T, .27 + .70 * ((j % 4) + .06 + .86 * S) / 4], -1).reshape(-1, 2); L.append(two(P, UV, grid(n, m)))
    o = 0; Q = [[], [], [], []]
    for p, nn, uv, f in L: Q[0].append(p); Q[1].append(nn); Q[2].append(uv); Q[3].append(f + o); o += len(p)
    mesh("whirl%d" % k, *[np.concatenate(q) for q in Q])

# ---- paint: top quarter the cut (white hot line of pressed air), below four strips of torn air. alpha = where there is air
W = 1024; yy, xx = np.mgrid[0:W, 0:W]; u, v = (xx + .5) / W, (yy + .5) / W
st = n3(u * 5, v * 90, 2.); fine = n3(u * 11, v * 190, 7.); wisp = n3(u * 3.2, v * 34, 11.); tear = n3(u * 7, v * 46, 15.)
q = np.clip(v / .25, 0, 1); cut = np.clip(1 - q * 1.05 + .16 * st, 0, 1); ends = ss(0, .10, u) * ss(1, .90, u); a1 = np.clip(ss(.06, .62, cut) + .22 * fine * cut, 0, 1) * ss(0, .06, u) * ss(1, .94, u)
r = ((v - .27) / .70 * 4) % 1; body = np.sin(np.clip(r, 0, 1) * np.pi) ** .6; a2 = np.clip(ss(-.30, .55, st * .9 + wisp * .9) * .9 + .25 * fine, 0, 1) * body * ss(-.62, -.1, tear + .35) * ends
top = v < .255; al = np.where(top, a1, a2 * .92); tone = np.where(top, .42 + .62 * cut + .12 * st, .40 + .36 * st + .20 * wisp + .10 * fine)
col = ramp(tone, [(0, "5f8f93"), (.22, "8fbdbd"), (.42, "bfdedb"), (.62, "e6f5f1"), (.80, "ffffff")], .12); save("gust", col, al)
json.dump(ABOUT, open(os.path.join(O, "about.json"), "w")); print(",".join("%s={%s}" % (k, ",".join(map(str, x["mid"]))) for k, x in ABOUT.items())); print({k: x["tris"] for k, x in ABOUT.items()})
bg = np.array([96., 80, 66]); cv2.imwrite(os.path.join(O, "view.jpg"), (col * al[..., None] + bg * (1 - al[..., None]))[..., ::-1].clip(0, 255).astype(np.uint8))
