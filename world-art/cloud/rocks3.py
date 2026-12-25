"""round 2 rocks: weathered stone columns. Every column is one closed skin: broken faces with chamfered edges, upright cracks, slanting ledges at a different height
on each face, narrow waist, broken crown. Grass caps are draped over the crown and hang ragged over the brink.
python rocks3.py -> exp/rock.glb + rock.json"""
import json, math, random, sys, os
import numpy as np
import q as Q, plan as P
from q import M, T
TOP = {}; pi = math.pi
def finish(k, V, F, mat, C, tile, ru=0.0, U=None, cos=.72, flatuv=.66, G=None):
    """triangles (index lists) -> soft normals with hard edges; steep faces wrap the picture round, level ones take it from above, so nothing is stretched"""
    V = np.asarray(V, float); F = np.asarray([f for f in F], int); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; n = np.cross(b - a, c - a); A = np.linalg.norm(n, axis=1); ok = A > 1e-5; F, n, A = F[ok], n[ok], A[ok]; n = n / A[:, None]
    adj = [[] for _ in V]; [adj[v].append(i) for i, f in enumerate(F) for v in f]; L = k.m.setdefault(mat, [])
    G = None if G is None else np.asarray(G, float)[ok]; dif = lambda a, b: abs((a - b + pi) % (2 * pi) - pi)
    for i, f in enumerate(F):
        N = []
        for v in f:
            J = [j for j in adj[v] if n[j] @ n[i] > cos]; m = (n[J] * A[J][:, None]).sum(0); N.append(tuple(m / (np.linalg.norm(m) or 1)))
        p = [tuple(V[v]) for v in f]
        fa = math.atan2(n[i][2], n[i][0]); side = G is not None and abs(n[i][1]) <= flatuv and (U is None or dif(fa, G[i]) > .9)
        if side:                                      # flat picture along the face group: no stretching on the flanks of cracks
            q_ = G[i] if dif(fa, G[i]) <= .9 else round(fa / (pi / 4)) * pi / 4; uv = [((-math.sin(q_) * q[0] + math.cos(q_) * q[2]) / tile + ru, q[1] / tile) for q in p]
        elif U is None or abs(n[i][1]) > flatuv:
            if abs(n[i][1]) > .6: uv = [(q[0] / tile + ru, q[2] / tile) for q in p]
            elif abs(n[i][0]) > abs(n[i][2]): uv = [(q[2] / tile + ru, q[1] / tile) for q in p]
            else: uv = [(q[0] / tile + ru, q[1] / tile) for q in p]
        else:
            u = [U[v] for v in f]; m = max(u); per = U['per']; u = [w + per if m - w > per / 2 else w for w in u]; uv = [(w / tile + ru, q[1] / tile) for w, q in zip(u, p)]
        P3 = np.array(p, float); W = np.array(uv, float); e1 = P3[1] - P3[0]; e2 = P3[2] - P3[0]; X = e1 / (np.linalg.norm(e1) or 1); Y = np.cross(n[i], X)
        q = np.linalg.svd(np.stack([W[1] - W[0], W[2] - W[0]], 1) @ np.linalg.pinv(np.array([[e1 @ X, e2 @ X], [e1 @ Y, e2 @ Y]])), compute_uv=False)
        if q[0] > 1.55 * q[1] or 1 / tile > 1.55 * q[1]:   # a face the shared picture would smear: lay the picture flat on that face alone
            T = np.cross((0, 1, 0), n[i]); T = T / np.linalg.norm(T) if np.linalg.norm(T) > .05 else np.array((1., 0, 0)); Bt = np.cross(n[i], T); uv = [(float(np.dot(T, w)) / tile + ru, float(np.dot(Bt, w)) / tile) for w in p]
        L.append((tuple(p), tuple(uv), tuple(float(np.clip(C[v], 0, 1)) for v in f), tuple(n[i]), N))
def column(k, r, x, z, w, d, h, y0=-60, yaw=0.0, ns=None, step=11, mat='rock', tone=1.0, tile=60, lean=.05, waist=.13, foot=.16, crown=.52, crack=.10, brk=2, setb=(.05, .15), grass=0, wet0=0, name=None, hull=False, mid=2, even=.62, taper=None):
    R = (w + d) / 4; H = h - y0; ns = ns or r.choice((5, 6, 7)); ya = math.radians(yaw)
    ws = np.array([r.uniform(.65, 1.35) for _ in range(ns)]); th = np.concatenate([[0], np.cumsum(ws / ws.sum() * 2 * pi)]) + r.uniform(0, 6); dS = [r.uniform(.86, 1.06) for _ in range(ns)]
    taper = (.12 if grass else r.uniform(.28, .5)) if taper is None else taper; tl_, ta_ = (r.uniform(.10, .22) if grass else r.uniform(.25, .6)), r.uniform(0, 6.28)
    J = max(5, round(H / step)); ang, sec, kind = [], [], []
    for s in range(ns):
        a, b = th[s], th[s + 1]; g = min(.13, (b - a) * .2); ang += [a, a + g * r.uniform(.7, 1.3)] + [a + (b - a) * (q + 1) / (mid + 1) + r.uniform(-.05, .05) for q in range(mid)] + [b - g * r.uniform(.7, 1.3)]; sec += [s] * (mid + 3); kind += [1] + [0] * (mid + 2)
    n = len(ang); ang = np.array(ang); wob = [(r.uniform(.05, .13), r.uniform(1.0, 2.6), r.uniform(0, 6)) for _ in range(ns)]
    top = [h * 0 + y0 + H * (1 if s == 0 else r.uniform(even, 1.0)) for s in range(ns)]; r.shuffle(top)
    Bk = []
    for s in range(ns):
        L = [(y0 + H * r.uniform(.16, .86), -r.uniform(*setb)) for _ in range(brk)]
        if r.random() < .4: L.append((y0 + H * r.uniform(.3, .75), r.uniform(.03, .06)))
        L = [q for q in L if q[0] < top[s] - .12 * H]
        if top[s] < h - .08 * H: L.append((top[s], -r.uniform(.30, .46)))
        L.sort(); o = []
        for q in L:
            if not o or q[0] - o[-1][0] > 2.2 * H / J: o.append(q)
        Bk.append([(yb, dv, r.uniform(-.45, .45)) for yb, dv in o])
    ys = np.array([y0 + (H - .02 * H) * j / J for j in range(J + 1)]); Y = np.zeros((J + 1, n)); O = np.zeros((J + 1, n)); cq = [r.uniform(.4, 1.25) for _ in range(ns)]
    for i in range(n):
        s = sec[i]; y = ys + np.array([r.uniform(-.13, .13) if 0 < j < J else 0 for j in range(J + 1)]) * H / J; off = np.zeros(J + 1); c0 = (th[s] + th[s + 1]) / 2
        for yb, dv, sl in Bk[s]:
            j = int(np.clip(np.argmin(np.abs(ys - yb)), 1, J - 2)); e = yb + sl * (ang[i] - c0) * R * .8 + r.uniform(-.03, .03) * R; ch = max(.8, abs(dv) * R * r.uniform(.35, .8)); y[j] = e - ch * .5; y[j + 1] = e + ch * .5; off[j + 1:] += dv
        for j in range(1, J + 1): y[j] = max(y[j], y[j - 1] + .25)
        y = np.minimum(y, h + .02 * H); Y[:, i] = y + np.clip((y - (h - .3 * H)) / (.3 * H), 0, 1) * tl_ * math.cos(ang[i] - ta_) * R; O[:, i] = off
    poly = lambda a: (lambda v: .72 * v + .28)(min(dS[s] / max(.35, math.cos(a - (th[s] + th[s + 1]) / 2 - 2 * pi * q)) for s in range(ns) for q in (-1, 0, 1) if math.cos(a - (th[s] + th[s + 1]) / 2 - 2 * pi * q) > .3))
    V, C = [], []; ca, sa = math.cos(ya), math.sin(ya); la = r.uniform(0, 6.28); lx, lz = lean * H * math.cos(la), lean * H * math.sin(la); bx, bz = r.uniform(-.12, .12) * R, r.uniform(-.12, .12) * R; wc = r.uniform(.30, .5)
    for j in range(J + 1):
        for i in range(n):
            t = (Y[j, i] - y0) / H; s = sec[i]; a = ang[i] + (wob[s][0] * math.sin(wob[s][1] * t * 6 + wob[s][2]) if kind[i] else 0) * (.5 if ns > 6 else 1); f = 1 - waist * math.exp(-((t - wc) / .2) ** 2) + foot * max(0, 1 - t / .16) ** 2 - .10 * max(0, t - .5) - taper * max(0, (t - .70) / .30) ** 1.6
            o = O[j, i] if not kind[i] else min(O[j, i], O[j, i - 1]); q = max(.26, poly(a) * f + o) * (1 - (crack * cq[s] * (1.0 if j < J else .4) if kind[i] else 0)) * (1 + r.uniform(-.018, .018)); q *= 1 - .10 * max(0, (t - .93) / .07)
            u, v = q * math.cos(a) * w / 2, q * math.sin(a) * d / 2; g = t * lx + math.sin(pi * t) * bx, t * lz + math.sin(pi * t) * bz; V.append((x + u * ca + v * sa + g[0], Y[j, i], z - u * sa + v * ca + g[1])); y_ = Y[j, i] - wet0; C.append(tone * (.60 if kind[i] else 1 - .05 * (i % 2)) * (.66 + .34 * min(1, max(0, y_ / 9))) * (.9 + .1 * t))
    V = [list(v) for v in V]; top_ = np.array(V[-n:]); c = top_.mean(0); base = len(V)
    for q, up in (((.74, .06), (.38, .12)) if grass else ((.70, .10), (.34, .26))):
        for i in range(n): p = top_[i]; V.append([c[0] + (p[0] - c[0]) * q, p[1] * q + c[1] * (1 - q) + R * up * r.uniform(.5, 1.6), c[2] + (p[2] - c[2]) * q]); C.append(tone * r.uniform(.9, 1.0))
    V.append([c[0], c[1] + R * (.14 if grass else .32), c[2]]); C.append(tone); F = []; JJ = J + 2
    for j in range(JJ):
        for i in range(n):
            a, b, e, g = j * n + i, j * n + (i + 1) % n, (j + 1) * n + i, (j + 1) * n + (i + 1) % n; F += [(a, e, g), (a, g, b)] if (i + j) % 2 else [(a, e, b), (b, e, g)]
    G = [(th[sec[i]] + th[sec[i] + 1]) / 2 - ya for j in range(JJ) for i in range(n) for _ in (0, 1)] + [0] * n; F += [(JJ * n + i, len(V) - 1, JJ * n + (i + 1) % n) for i in range(n)]
    for i in (range(n) if False else ()): pass
    per = round(2 * pi * R * .95 / tile) or 1; tile = 2 * pi * R * .95 / per; U = {}; mean = np.concatenate([[0], np.cumsum(np.diff(np.append(ang, ang[0] + 2 * pi)))]) / (2 * pi) * per * tile
    for j in range(JJ + 1):
        for i in range(n): U[j * n + i] = mean[i]
    U[len(V) - 1] = 0; U['per'] = per * tile; finish(k, V, F, mat, C, tile, r.random(), None, G=G)
    if hull: A = np.array(V[:(J + 1) * n]).reshape(J + 1, n, 3); m = J // 2; k.hull([tuple(p) for j in (0, m) for p in A[j][::2]]); k.hull([tuple(p) for j in (m, J) for p in A[j][::2]])
    if grass:                                                  # draped cap: follows crown and brink, ends in uneven tongues
        A = np.array(V[:-1]).reshape(JJ + 1, n, 3); paths = []
        for i in range(n):
            paths.append([np.array(V[-1])] + [A[j][i] for j in range(JJ, JJ - 5, -1)])
        N2 = n * 2; W_, D_ = [], []
        for i in range(N2):
            a, b = paths[i // 2], paths[(i // 2 + 1) % n]; pth = [(p + q) / 2 if i % 2 else p for p, q in zip(a, b)]; S_ = np.concatenate([[0], np.cumsum([np.linalg.norm(q - p) for p, q in zip(pth, pth[1:])])]); brink = S_[3]; end = min(S_[-1], brink + R * grass * (r.uniform(.02, .10) if i % 2 else r.uniform(.14, .42)))
            for t in (.0, .45, .8, 1.0):
                s = end * t if t < .8 else brink * .96 if t == .8 else end; g = int(np.clip(np.searchsorted(S_, s) - 1, 0, len(pth) - 2)); f = (s - S_[g]) / (S_[g + 1] - S_[g] + 1e-9); p = pth[g] + (pth[g + 1] - pth[g]) * f; out_ = np.array([p[0] - c[0], 0, p[2] - c[2]]); l = np.linalg.norm(out_) or 1; hang = max(0, (s - brink * .9) / (end - brink * .9 + 1e-9)); W_.append(tuple(p + np.array([0, .55 * (1 - hang) + .05, 0]) + out_ / l * (.10 + .55 * math.sin(pi * min(1, hang)) + .12 * hang))); D_.append(.98 - .42 * hang - .1 * (i % 2))
        F2 = []
        for i in range(N2):
            i2 = (i + 1) % N2
            for j in range(3): a, b, e, g = i * 4 + j, i2 * 4 + j, i * 4 + j + 1, i2 * 4 + j + 1; F2 += [(a, g, e), (a, b, g)]
        finish(k, W_, F2, 'moss', D_, 14, 0, None, .3)
    if name: TOP.setdefault(name, []).append([round(float(v), 1) for v in (c[0], c[1], c[2], R * .4)])
def boulder(k, r, x, y, z, w, d, h, mat='rock', tile=30, tone=1.0, cuts=7, hull=True):
    """chipped stone: ball of points cut by slanting planes"""
    from scipy.spatial import ConvexHull
    m = 34; i = np.arange(m) + .5; ph = np.arccos(1 - 2 * i / m); t = pi * (1 + 5 ** .5) * i + r.uniform(0, 6); p = np.stack([np.sin(ph) * np.cos(t), np.cos(ph), np.sin(ph) * np.sin(t)], 1)
    for _ in range(cuts): v = np.array([r.gauss(0, 1), r.gauss(.1, .7), r.gauss(0, 1)]); v /= np.linalg.norm(v); e = r.uniform(.58, .86); s = p @ v; p = p - np.outer(np.maximum(0, s - e), v)
    p = p * (1 + np.array([r.uniform(-.03, .03) for _ in range(m)]))[:, None]; p = p * np.array([w / 2, h / 2, d / 2]) + np.array([x, y, z]); q = ConvexHull(p); c = p.mean(0); F = [f if np.dot(np.cross(p[f[1]] - p[f[0]], p[f[2]] - p[f[0]]), p[f[0]] - c) > 0 else f[::-1] for f in q.simplices]
    finish(k, p, F, mat, [tone * (.62 + .38 * min(1, max(0, (v[1] - y + h * .42) / (h * .55)))) for v in p], tile, r.random(), None, .86)
    if hull: k.hull([tuple(v) for v in p[::2]])
# ---------------------------------------------------------------- kit pieces (same names and about the same outline as before)
def kit():
    def cliff(n, sd, W, D_, h0, h1, mat, deep=-76, st=21):
        k = M(n); r = random.Random(sd); q = lambda **kw: {**dict(mat=mat, name=n, y0=deep, step=st, tone=r.uniform(.92, 1.03)), **kw}
        column(k, r, -W * .34, D_ * .30, W * 1.25, D_ * 1.35, h0 * .62, r.uniform(-9, 9), **{**q(grass=.5, waist=.04, ns=7, setb=(.03, .08), tone=.97)}) if False else column(k, r, -W * .42, D_ * .34, W * 1.2, D_ * 1.3, h0 * .66, yaw=r.uniform(-9, 9), **q(waist=.04, ns=7, setb=(.03, .08), grass=.4)); column(k, r, W * .46, D_ * .30, W * 1.15, D_ * 1.3, h0 * .52, yaw=r.uniform(-9, 9), **q(waist=.04, ns=7, setb=(.03, .08), grass=.4))
        H_ = [1.0, .60, .82, .46, .70]; r.shuffle(H_)
        for i in range(5):                                     # tall ones: slim, of clearly different height, not in one line
            w = W * r.uniform(.40, .56); column(k, r, W * (-.92 + .46 * i + r.uniform(-.08, .08)), D_ * r.uniform(.0, .5), w, w * r.uniform(.85, 1.15), h1 * H_[i] * r.uniform(.95, 1.05), yaw=r.uniform(0, 360), **q(lean=.03, step=19, grass=.55 if H_[i] < .65 else 0, brk=3))
        for i in range(4):                                     # low front ones
            w = W * r.uniform(.42, .56); column(k, r, W * (-.84 + .56 * i + r.uniform(-.1, .1)), -D_ * r.uniform(.36, .56), w, w * r.uniform(.7, .95), h0 * (.30, .62, .42, .54)[(i + sd) % 4] * r.uniform(.85, 1.15), yaw=r.uniform(0, 360), **q(lean=.02, grass=.6, foot=.22))
        for i in range(5): s = r.uniform(9, 19); boulder(k, r, W * r.uniform(-1, 1), 7 + s * .22, -D_ * r.uniform(.80, 1.0), s * 1.2, s, s * .85, mat, 60, .95, hull=False)
    cliff('cliff_a', 21, 74, 40, 84, 150, 'rockb'); cliff('cliff_b', 22, 66, 38, 66, 112, 'rock'); cliff('cliff_c', 23, 80, 42, 104, 196, 'rock')
    # the pass: closed walls of columns, roots far below the clouds
    for n, sd, W, H_, mat in (('pass_a', 61, 32, 58, 'rockb'), ('pass_b', 64, 32, 76, 'rock')):
        k = M(n); r = random.Random(sd)
        for i in range(3): w = W * r.uniform(.72, .9); column(k, r, W * (-.68 + .68 * i), 9 + r.uniform(-2, 3), w, w * r.uniform(.9, 1.1), H_ * (1, .56, .8)[(i + sd) % 3], y0=-74, yaw=r.uniform(0, 360), step=9, mat=mat, name=n, grass=.5 if i % 2 else 0, lean=.03, brk=3, tile=44)
        for i in range(3): w = W * r.uniform(.42, .56); column(k, r, W * (-.62 + .60 * i + r.uniform(-.08, .08)), -5 + r.uniform(-2, 1), w, w * .8, H_ * r.uniform(.22, .42), y0=-60, yaw=r.uniform(0, 360), step=8, mat=mat, name=n, grass=.7, lean=.02, brk=1, foot=.2, tile=44)
        for i in range(4): s = r.uniform(4, 8.5); boulder(k, r, W * r.uniform(-.95, .95), 7 + s * .2, -12.5 + r.uniform(-1.5, 1.5), s * 1.3, s, s * .8, mat, 40, .97, hull=False)
    for n, sd, mat in (('brink_a', 81, 'rockb'), ('brink_b', 83, 'rock')):       # low rocks along the open west side: heads just above the lawn, roots in the clouds
        k = M(n); r = random.Random(sd)
        for i in range(4): w = r.uniform(17, 23); column(k, r, -27 + 18 * i + r.uniform(-2, 2), r.uniform(-1, 4), w, w * .8, (6.5, 2.5, 8.5, 4)[(i + sd) % 4], y0=-70, yaw=r.uniform(0, 360), step=11, mat=mat, name=n, grass=.5 if i % 2 else 0, taper=.15, lean=.02, brk=2, tile=44, waist=.08)
        for i in range(2): s = r.uniform(3, 5.5); boulder(k, r, r.uniform(-26, 26), 3.5, -11, s * 1.3, s, s * .8, mat, 40, .97, hull=False)
    for n, sd, R_, H_, m, mat in (('mount_a', 31, 200, 330, 6, 'rock'), ('mount_b', 35, 150, 420, 5, 'rockb'), ('mount_c', 33, 230, 250, 7, 'rock')):
        k = M(n); r = random.Random(sd)
        for i in range(m): a = 2.4 * i + r.uniform(-.4, .4); q = 0 if i == 0 else r.uniform(.42, .85); w = R_ * (.62 if i == 0 else r.uniform(.30, .52)); column(k, r, math.cos(a) * q * R_, math.sin(a) * q * R_ * .7, w, w * r.uniform(.75, .95), H_ * (1 if i == 0 else r.uniform(.34, .84)), y0=-50, yaw=r.uniform(0, 360), step=30, tile=110, mat=mat, lean=.05, waist=.16, foot=.3, brk=3, mid=1, grass=.5 if i % 2 else 0, tone=r.uniform(.94, 1.03))
    for n, sd, L, mat in (('spire_a', 3, [(0, 0, 30, 128), (14, -10, 20, 80), (-15, 8, 18, 46)], 'rockb'), ('spire_b', 8, [(0, 0, 36, 168), (-19, -9, 24, 104), (17, 12, 22, 60)], 'rock'), ('spire_c', 13, [(0, 0, 20, 82), (-11, 6, 13.5, 36)], 'rocko')):
        k = M(n); r = random.Random(sd)
        for i, (x, z, w, h) in enumerate(L): column(k, r, x, z, w, w * r.uniform(.86, 1.05), h, y0=-42 if n != 'spire_c' else -22, yaw=r.uniform(0, 360), step=10, mat=mat, name=n, waist=.20, foot=.34, lean=.05, crown=.6, brk=3, grass=.6 if n != 'spire_c' or i else .5, hull=n == 'spire_c', tile=44)
        for i in range(4 if n == 'spire_c' else 0): a = 1.57 * i + r.uniform(0, 1); s = r.uniform(5, 9); boulder(k, r, math.cos(a) * L[0][2] * .72, 2, math.sin(a) * L[0][2] * .72, s * 1.2, s, s * .9, mat, 40, .95, hull=False)
    for n, sd, S_, mat in (('bould_a', 41, [(0, 0, 9, 6.4), (5.2, 2.4, 4.6, 3.2), (-3.4, 4.2, 3.4, 2.2)], 'rock'), ('bould_b', 42, [(0, 0, 15, 11.5), (8.5, 3, 8, 5.6), (-5, 7, 6, 4), (2, -8, 5, 3.4)], 'rockb'), ('bould_c', 43, [(0, 0, 5.2, 3.6), (2.8, 1.4, 2.6, 1.8)], 'rock')):
        k = M(n); r = random.Random(sd); [boulder(k, r, x, h * .22, z, w, w * r.uniform(.72, .95), h * 1.25, mat, 26, hull=False) for x, z, w, h in S_]
# ---------------------------------------------------------------- walls of the terraces and pillars: same outline as the solid body, no layers
def wall(k, r, A, NN, y1, y0, mat, out=3.0, dep=1.7, step=8.5, tile=60, closed=True):
    """A = points of the top edge in order (counter clockwise), NN = outward directions; the skin never goes inside the solid body except in the cracks"""
    N = len(A); A = np.array(A, float); NN = np.array(NN, float); J = max(3, round((y1 - y0) / step)); cr = np.zeros(N, bool); i = r.randrange(3)
    while i < N: cr[i] = True; i += r.choice((3, 4, 4, 5, 6))
    if cr[0] and cr[-1]: cr[-1] = False
    sec = np.cumsum(cr); sec[sec == 0] = sec[-1]; S_ = {s: [(r.uniform(.2, .85), r.uniform(.25, 1) * out * .55, r.uniform(-.3, .3)) for _ in range(r.choice((1, 1, 2)))] for s in set(sec)}; bul = {s: r.uniform(0, 1) for s in S_}; cq = {s: r.uniform(.5, 1.3) for s in S_}; wob = {s: (r.uniform(0, 6), r.uniform(1, 2.4)) for s in S_}
    s_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([A, A[:1]]), axis=0), axis=1))]); tan = np.stack([-NN[:, 1], NN[:, 0]], 1); V, C, U = [], [], {}
    for j in range(J + 1):
        for i in range(N):
            s = sec[i]; y = y1 - (y1 - y0) * j / J + (r.uniform(-.16, .16) * step if 0 < j < J else 0); t = (y1 - y) / (y1 - y0); o = .25 * out * t + bul[s] * min(1, t * 5) * .22 * out
            for tb, dv, sl in sorted(S_[s]):
                jb = int(np.clip(round(tb * J), 1, J - 1));
                if j >= jb: o += dv
                if j == jb: y = y1 - tb * (y1 - y0) + sl * 3 - dv * .3
                if j == jb - 1 and j > 0: y = y1 - tb * (y1 - y0) + sl * 3 + dv * .8
            tw = 0
            if cr[i]: o = min(o, o) - dep * cq[s] * min(1, .35 + t * 6); tw = .9 * math.sin(wob[s][0] + wob[s][1] * t * 5)
            o += r.uniform(-.12, .12) * (j > 0); V.append((A[i][0] + NN[i][0] * o + tan[i][0] * tw, y, A[i][1] + NN[i][1] * o + tan[i][1] * tw)); C.append((.58 if cr[i] else .93 + .07 * bul[s]) * (.62 + .38 * min(1, max(0, (y - y0 - 3) / 12)))); U[len(V) - 1] = s_[i]
    V = np.array(V).reshape(J + 1, N, 3)
    for j in range(1, J + 1): V[j, :, 1] = np.minimum(V[j, :, 1], V[j - 1, :, 1] - .4)
    V = V.reshape(-1, 3); F = []
    for j in range(J):
        for i in range(N): a, b, e, g = j * N + i, j * N + (i + 1) % N, (j + 1) * N + i, (j + 1) * N + (i + 1) % N; F += [(a, e, g), (a, g, b)] if (i + j) % 2 else [(a, e, b), (b, e, g)]
    v0 = V[F[0][0]]; n0 = np.cross(V[F[0][1]] - v0, V[F[0][2]] - v0);
    if n0[0] * NN[0][0] + n0[2] * NN[0][1] < 0: F = [f[::-1] for f in F]
    per = max(1, round(s_[-1] / tile)); U = {a: b / s_[-1] * per * tile for a, b in U.items()}; U['per'] = per * tile; finish(k, V, F, mat, C, tile, r.random(), U, G=[math.atan2(NN[i][1], NN[i][0]) for j in range(J) for i in range(N) for _ in (0, 1)])
if __name__ == '__main__':
    import land as LD
    kit(); LD.save('rock'); print({n: v for n, v in TOP.items() if n[:4] in ('clif', 'spir')} if len(sys.argv) > 1 else '')
