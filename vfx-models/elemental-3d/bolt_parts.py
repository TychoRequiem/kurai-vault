# The lightning strike: 4 forked bolts (core + halo, 1 high, foot at 0), 4 arcs that crawl over the ground (1 long), 2 sheets of electric bursts.
# python bolt_parts.py   -> ingame/bolt/*
import os, json
import numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, "fire_parts.py"), encoding="utf-8").read()
exec(compile(src.split("# ---- the core: radius 1")[0].replace('"ingame", "fire"', '"ingame", "bolt"'), "head", "exec"))
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)

def jag(a, b, rg, n, amp, flat=0.):
    """a broken line from a to b: halved again and again, each half pushed aside"""
    P = np.array([a, b], float); L = np.linalg.norm(P[1] - P[0]); k = amp * L
    for _ in range(n):
        m = (P[1:] + P[:-1]) / 2 + rg.normal(0, 1, (len(P) - 1, 3)) * np.array([1, .35 if not flat else flat, 1]) * k; Q = np.empty((len(P) * 2 - 1, 3)); Q[::2] = P; Q[1::2] = m; P = Q; k *= .60
    return P
def tube(P, r, sides=5):
    """hard edged tube along the line; both ends come to a point"""
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; ref = np.where(np.abs(T[:, :1]) < .8, [[1., 0, 0]], [[0., 0, 1]]); A = np.cross(T, ref); A /= np.linalg.norm(A, axis=1)[:, None]; B = np.cross(T, A)
    an = np.linspace(0, 2 * np.pi, sides, endpoint=False); V = (P[:, None] + r[:, None, None] * (np.cos(an)[None, :, None] * A[:, None] + np.sin(an)[None, :, None] * B[:, None])).reshape(-1, 3); F = []
    for i in range(len(P) - 1):
        for j in range(sides): p, q = i * sides + j, i * sides + (j + 1) % sides; F += [(p, q, q + sides), (p, q + sides, p + sides)]
    return V, np.array(F)
def join(L):
    V, F, o = [], [], 0
    for v, f in L: V.append(v); F.append(f + o); o += len(v)
    return np.concatenate(V), np.concatenate(F)
def fork(P, r, rg, depth, out, down):
    out.append((P, r)); n = len(P)
    if depth == 0: return
    for _ in range(7 if depth == 2 else 2):
        i = int(rg.uniform(.10, .80) * n); d = P[min(i + 3, n - 1)] - P[i]; L = rg.uniform(.10, .30) if depth == 2 else rg.uniform(.05, .11); side = rg.normal(0, 1, 3); side[1] *= .2; side /= np.linalg.norm(side); v = d / (np.linalg.norm(d) + 1e-9) * .75 + side * .75
        if down: v[1] = min(v[1], -.35)
        e = P[i] + v / np.linalg.norm(v) * L; Q = jag(P[i], e, rg, 5 if depth == 2 else 4, .13); fork(Q, r[i] * (.52 if depth == 2 else .6) * np.linspace(1, .12, len(Q)), rg, depth - 1, out, down)
def write(name, lines, k):
    V, F = join([tube(P, r * k, 5) for P, r in lines]); mesh(name, V, normals(V, F), np.full((len(V), 2), .5), F)
for k in range(4):
    rg = np.random.default_rng(40 + k); P = jag((rg.normal(0, .10), 1.0, rg.normal(0, .10)), (0, 0, 0), rg, 7, .085); t = np.linspace(0, 1, len(P)); r = .0050 + .0062 * t ** 1.5; r[-1] *= .5; L = []; fork(P, r, rg, 2, L, True)
    write("bolt%d" % k, L, 1.0); write("halo%d" % k, [(p, q) for p, q in L if len(p) > 20], 2.7)
for k in range(4):
    rg = np.random.default_rng(70 + k); P = jag((0, 0, 0), (0, 0, -1.0), rg, 6, .12, .25); t = np.linspace(0, 1, len(P)); P[:, 1] = np.abs(P[:, 1]) + .05 * np.abs(np.sin(t * np.pi * 3)); r = .020 * (1 - t * .85); L = []; fork(P, r, rg, 1, L, False)
    L = [(np.column_stack([p[:, 0], np.maximum(p[:, 1], .012), p[:, 2]]), q) for p, q in L]; write("arc%d" % k, L, 1.0)

# ---- electric bursts: every moment is a new discharge, strongest at the start
def sheet(name, seed, rays, upward):
    S = np.zeros((1024, 1024, 4)); px = 512
    for k in range(16):
        rg = np.random.default_rng(seed + k); t = k / 15; lim = (.40 + .60 * ss(0, .35, t)) * .92; m = max(3, int(rays * (1 - .72 * t))); core = np.zeros((px, px), np.float32); thick = 1 - .62 * t
        for i in range(m):
            an = (i + rg.uniform(-.4, .4)) / m * 2 * np.pi if not upward else rg.uniform(.06, .94) * np.pi; o = np.array([np.cos(an), 0, -np.sin(an)]); st = o * lim * ss(.30, 1, t) * rg.uniform(.1, .5); e = o * lim * rg.uniform(.55, 1.0); P = jag(st, e, rg, 5, .15); L = []; fork(P, np.linspace(1, .25, len(P)) * 4.2 * thick, rg, 1, L, False)
            for p, r in L:
                q = np.stack([p[:, 0], p[:, 2]], -1) * px * .47 + np.array([px / 2, px / 2 if not upward else px * .92])
                for a, b, w in zip(q[:-1], q[1:], r[:-1]): cv2.line(core, tuple(int(v * 16) for v in a), tuple(int(v * 16) for v in b), float(min(1, .35 + .4 * w)), max(1, int(round(w))), cv2.LINE_AA, 4)
        g1, g2 = cv2.GaussianBlur(core, (0, 0), 3.5), cv2.GaussianBlur(core, (0, 0), 13); fade = 1 - ss(.55, 1.05, t); i = np.clip(core * 1.0 + g1 * 1.1, 0, 1); al = np.clip(core + g1 * 1.3 + g2 * 1.15, 0, 1) * fade; yy, xx = np.mgrid[0:px, 0:px]; ed = np.minimum(np.minimum(xx, px - 1 - xx), np.minimum(yy, px - 1 - yy)); al = al * ss(0, 26, ed)
        col = ramp(np.clip(i * .85 + g2 * .5, 0, 1), [(0, "2348d8"), (.22, "3f7dff"), (.42, "86bcff"), (.64, "e4f2ff"), (.82, "ffffff")], .12); p, q = divmod(k, 4)
        S[p * 256:p * 256 + 256, q * 256:q * 256 + 256] = np.dstack([cv2.resize(col, (256, 256), interpolation=cv2.INTER_AREA), cv2.resize(al, (256, 256), interpolation=cv2.INTER_AREA)])
    save(name, S[..., :3], S[..., 3]); return S
A, B = sheet("zapA", 100, 11, False), sheet("zapB", 300, 9, True)
json.dump(ABOUT, open(os.path.join(O, "about.json"), "w")); print({k: v["tris"] for k, v in ABOUT.items()})
print(",".join("%s={%s}" % (k, ",".join(map(str, v["mid"]))) for k, v in ABOUT.items()))

# ---- a look
def line(im, name, seed, ox, scale, kind):
    pass
view = []
for S in (A, B): view.append(S[..., :3] * S[..., 3:] + np.array([60., 48, 42]) * (1 - S[..., 3:]))
side = np.full((1024, 1024, 3), (60., 48, 42))
for k in range(4):
    rg = np.random.default_rng(40 + k); P = jag((rg.normal(0, .10), 1.0, rg.normal(0, .10)), (0, 0, 0), rg, 7, .085); t = np.linspace(0, 1, len(P)); r = .0050 + .0062 * t ** 1.5; L = []; fork(P, r, rg, 2, L, True); m = np.zeros((1024, 1024), np.float32)
    for p, q in L:
        z = np.stack([p[:, 0] * 960 + 130 + 255 * k, 990 - p[:, 1] * 960], -1)
        for a, b, w in zip(z[:-1], z[1:], q[:-1]): cv2.line(m, tuple(int(v * 16) for v in a), tuple(int(v * 16) for v in b), 1., max(1, int(round(w * 1500))), cv2.LINE_AA, 4)
    g = np.clip(cv2.GaussianBlur(m, (0, 0), 7) * 1.6, 0, 1)[..., None]; side = side * (1 - g) + np.array([80., 140, 255]) * g; side = side * (1 - m[..., None]) + 255. * m[..., None]
view.append(side); cv2.imwrite(os.path.join(O, "view.jpg"), np.hstack(view)[..., ::-1].clip(0, 255).astype(np.uint8))
