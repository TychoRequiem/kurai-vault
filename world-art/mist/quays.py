"""Everything of Mist that exists once and follows the plan: quays, causeways with arches, big stair, high bridge with tower galleries, jetties, tree rings.
Writes exp/quays.glb straight (no Blender). Village coordinates: x east, y up from the water, z south. Mesh names: <thing>__<material>; material col = invisible convex collision body.
python quays.py"""
import json, math, struct, random, sys, os
import numpy as np
from scipy.spatial import Delaunay, ConvexHull
import plan as P
D = P.D; R = random.Random(3); T = dict(stone=18, flag=16, moss=14, timber=8, trim=8, verdi=12, rope=1.5); BOT = -19.0
class M:
    """one model: triangles per material with uv, vertex colour and smooth-free normals"""
    all = {}
    def __init__(s, n): s.n = n; s.m = {}; M.all[n] = s
    def tri(s, mat, p, uv, c):
        a, b, d = (np.array(q, float) for q in p); n = np.cross(b - a, d - a); l = np.linalg.norm(n)
        if l < 1e-7: return
        L = s.m.setdefault(mat, []); L.append((p, uv, c if isinstance(c, (list, tuple)) else (c,) * 3, tuple(n / l)))
    def quad(s, mat, p, uv=None, c=1.0):
        """corners in order; the normal follows the right hand rule"""
        c = c if isinstance(c, (list, tuple)) else (c,) * 4
        if uv is None:
            a, b, d = (np.array(p[i], float) for i in (0, 1, 3)); n = np.abs(np.cross(b - a, d - a)); t = T[mat]; k = int(np.argmax(n)); uv = [((q[0], q[2]), (q[2], q[1]), (q[0], q[1]))[{1: 0, 0: 1, 2: 2}[k]] for q in p]; uv = [(u / t, v / t) for u, v in uv]
        s.tri(mat, (p[0], p[1], p[2]), (uv[0], uv[1], uv[2]), (c[0], c[1], c[2])); s.tri(mat, (p[0], p[2], p[3]), (uv[0], uv[2], uv[3]), (c[0], c[2], c[3]))
    def beam(s, mat, a, b, w, h, c=.9, up=(0, 1, 0)):
        a, b, up = (np.array(v, float) for v in (a, b, up)); d = b - a; L = np.linalg.norm(d); d /= L; x = np.cross(up, d); x = x / np.linalg.norm(x) if np.linalg.norm(x) > 1e-6 else np.array((1., 0, 0)); y = np.cross(d, x); t = T[mat]; o = R.random()
        C = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]; f = lambda e, i: tuple(e + x * C[i][0] + y * C[i][1])
        for i in range(4): j = (i + 1) % 4; q = math.dist(C[i], C[j]) / t; k = c * (.72 if i == 0 else 1); s.quad(mat, [f(a, j), f(a, i), f(b, i), f(b, j)][::-1], [(o + q, 0), (o, 0), (o, L / t), (o + q, L / t)][::-1], k)
        s.quad(mat, [f(a, 0), f(a, 3), f(a, 2), f(a, 1)], [(u / t, v / t) for u, v in (C[0], C[3], C[2], C[1])], c * .8); s.quad(mat, [f(b, i) for i in range(4)], [(u / t, v / t) for u, v in C], c * .8)
    def box(s, mat, c, sz, yaw=0.0, col=1.0):
        a = math.radians(yaw); u, v = np.array((math.cos(a), 0, -math.sin(a))), np.array((math.sin(a), 0, math.cos(a))); c = np.array(c, float); s.beam(mat, c - v * sz[2] / 2, c + v * sz[2] / 2, sz[0], sz[1], col)
    def hull(s, pts, kind='col'):
        """convex body: col = invisible, only collision; body = opaque filling just under the stone skin"""
        n = f'{kind}{sum(1 for k in s.m if k.startswith(kind))}'      # one convex piece per mesh: Roblox fuses grouped pieces into one lump (measured)
        p = np.array(pts, float); h = ConvexHull(p, qhull_options='QJ'); c = p.mean(0)
        for f in h.simplices:
            a, b, d = p[f]; q = (a, b, d) if np.dot(np.cross(b - a, d - a), a - c) > 0 else (a, d, b); s.tri(n, tuple(tuple(v) for v in q), ((0, 0), (1, 0), (0, 1)), 1.0)
    def hbox(s, c, sz, yaw=0.0):
        a = math.radians(yaw); u, v = (math.cos(a), -math.sin(a)), (math.sin(a), math.cos(a)); s.hull([(c[0] + u[0] * i * sz[0] / 2 + v[0] * k * sz[2] / 2, c[1] + j * sz[1] / 2, c[2] + u[1] * i * sz[0] / 2 + v[1] * k * sz[2] / 2) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)])
# ---------------------------------------------------------------- polygons
def ears(Q):
    I = list(range(len(Q))); o = []; cr = lambda a, b, c: (Q[b][0] - Q[a][0]) * (Q[c][1] - Q[a][1]) - (Q[b][1] - Q[a][1]) * (Q[c][0] - Q[a][0])
    while len(I) > 3:
        best = None
        for k in range(len(I)):
            a, b, c = I[k - 1], I[k], I[(k + 1) % len(I)]
            if cr(a, b, c) <= 1e-9: continue
            if any(cr(a, b, i) > 1e-9 and cr(b, c, i) > 1e-9 and cr(c, a, i) > 1e-9 for i in I if i not in (a, b, c)): continue
            q = math.dist(Q[a], Q[c])
            if best is None or q < best[0]: best = (q, k, (a, b, c))
        o.append(best[2]); I.pop(best[1])
    return o + [tuple(I)]
def convex(Q):
    """split a polygon into few convex pieces (join triangles as long as the piece stays convex)"""
    S = [list(t) for t in ears(Q)]; cr = lambda a, b, c: (Q[b][0] - Q[a][0]) * (Q[c][1] - Q[b][1]) - (Q[b][1] - Q[a][1]) * (Q[c][0] - Q[b][0]); go = True
    while go:
        go = False
        for i in range(len(S)):
            for j in range(i + 1, len(S)):
                A, B = S[i], S[j]
                for x in range(len(A)):
                    a, b = A[x], A[(x + 1) % len(A)]
                    if any(B[y] == b and B[(y + 1) % len(B)] == a for y in range(len(B))):
                        y = next(y for y in range(len(B)) if B[y] == b and B[(y + 1) % len(B)] == a); N = A[x + 1:] + A[:x + 1] if x + 1 < len(A) else A[:]; n = N + [B[(y + 2 + k) % len(B)] for k in range(len(B) - 2)]
                        if all(cr(n[k - 1], n[k], n[(k + 1) % len(n)]) > -.35 for k in range(len(n))): S[i] = n; S.pop(j); go = True
                        break
                if go: break
            if go: break
    return S
FOOTC = [P.corners(i) for i in P.I if i['m'] in P.SOLID and i['a'] != 'pillar']
def shade(x, z): d = min(9, min(max(0, -P.sd((x, z), c)) for c in FOOTC)); return (.62 + .30 * P.smooth(d / 5)) * (.90 + .22 * P.noise(x, z, .05))
def quay(n, y, Q):
    k = M('quay_' + n); A = Q; N = len(A); W = [(p[0], p[1]) for p in A]
    out = []                                              # mitred outward direction per corner
    for i in range(N):
        a, b, c = A[i - 1], A[i], A[(i + 1) % N]; e = lambda p, q: ((q[1] - p[1]) / math.dist(p, q), -(q[0] - p[0]) / math.dist(p, q)); u, v = e(a, b), e(b, c); m = (u[0] + v[0], u[1] + v[1]); l = math.hypot(*m) or 1; f = 1 / max(.5, math.sqrt(max(.01, (1 + u[0] * v[0] + u[1] * v[1]) / 2))); out.append((m[0] / l * f, m[1] / l * f))
    if P.inside((A[0][0] + out[0][0] * .5, A[0][1] + out[0][1] * .5), Q): raise SystemExit('normal ' + n)
    off = lambda i, d: (A[i % N][0] + out[i % N][0] * d, A[i % N][1] + out[i % N][1] * d); s = 0.0
    prof = [(BOT, 1.5, .45), (-1.0, .95, .5), (1.2, .8, .72), (y - 1.7, .25, .95), (y - 1.7, .65, .8), (y - .75, .65, 1.0), (y - .75, 0, .9), (y, 0, 1.0)] if y < 10 else [(BOT, 2.4, .45), (-1.0, 1.9, .5), (1.2, 1.8, .7), (8.6, 1.35, .9), (8.6, 1.85, .8), (9.6, 1.85, 1.0), (9.6, 1.2, .9), (y - 1.9, .3, .95), (y - 1.9, .9, .75), (y - .8, .9, 1.0), (y - .8, 0, .9), (y, 0, 1.0)]
    for i in range(N):
        L = math.dist(A[i], A[(i + 1) % N])
        for (y0, d0, c0), (y1, d1, c1) in zip(prof, prof[1:]):
            a, b, c, d = off(i, d0), off(i + 1, d0), off(i + 1, d1), off(i, d1); v0, v1 = (y0 - d0) / 18, (y1 - d1) / 18; k.quad('stone', [(a[0], y0, a[1]), (d[0], y1, d[1]), (c[0], y1, c[1]), (b[0], y0, b[1])], [(s / 18, v0), (s / 18, v1), ((s + L) / 18, v1), ((s + L) / 18, v0)], (c0, c1, c1, c0))
        s += L
    # buttresses and the green band at the water line
    rim = P.rim(n, 2.6); last = None
    for a, (x, z, ux, uz, L) in enumerate(rim):
        if L > 9 and not P.is_open(x, z, n, 3.4) and (last is None or math.dist(last, (x, z)) > (19 if y < 10 else 15)) and min(math.dist((x, z), q) for q in Q) > 2.6 and not any(P.inside((x + ux * 2, z + uz * 2), q[1]) and q[0] > y - 1 for m, q in P.QUAY.items() if m != n):
            last = (x, z); tx, tz = -uz, ux; h = y - 1.7; pr = [(BOT, 3.4), (-1, 2.7), (h - 1.0, 1.5), (h, .4)]
            for (y0, d0), (y1, d1) in zip(pr, pr[1:]):
                w = 1.7; f = lambda s_, d_, y_: (x + tx * w * s_ + ux * d_, y_, z + tz * w * s_ + uz * d_); g = lambda y_: .55 if y_ < 0 else 1
                k.quad('stone', [f(-1, d0, y0), f(-1, d1, y1), f(1, d1, y1), f(1, d0, y0)][::1], [(0, y0 / 18), (0, y1 / 18), (.19, y1 / 18), (.19, y0 / 18)], (g(y0), g(y1), g(y1), g(y0)))
                for q in (-1, 1): F = [f(q, 0, y0), f(q, 0, y1), f(q, d1, y1), f(q, d0, y0)]; k.quad('stone', F if q < 0 else F[::-1], None, .8)
    s = 0.0; h0 = R.uniform(.3, 1.4)
    for i in range(N):
        L = math.dist(A[i], A[(i + 1) % N]); m = max(1, round(L / 3)); a, b = off(i, 1.05), off(i + 1, 1.05)
        for j in range(m):
            t0, t1 = j / m, (j + 1) / m; h1 = R.uniform(.2, 1.7) if (i, j) != (N - 1, m - 1) else hh; hh = h0 if (i, j) == (0, 0) else hh; p = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); u, v = p(t0), p(t1); k.quad('moss', [(u[0], -2.4, u[1]), (u[0], h0, u[1]), (v[0], h1, v[1]), (v[0], -2.4, v[1])], [((s + L * t0) / 14, -2.4 / 14), ((s + L * t0) / 14, h0 / 14), ((s + L * t1) / 14, h1 / 14), ((s + L * t1) / 14, -2.4 / 14)], (.42, .75, .75, .42)); h0 = h1
        s += L
    # paving: even points inside, darker along the houses
    pts = [tuple(p) for p in A]
    for i in range(N):
        m = int(math.dist(A[i], A[(i + 1) % N]) // 7); pts += [tuple(A[i][j] + (A[(i + 1) % N][j] - A[i][j]) * t / (m + 1) for j in (0, 1)) for t in range(1, m + 1)]
    x0, x1, z0, z1 = min(p[0] for p in A), max(p[0] for p in A), min(p[1] for p in A), max(p[1] for p in A); r = 0; z = z0
    while z < z1:
        x = x0 + (3 if r % 2 else 0)
        while x < x1:
            if P.sd((x, z), Q) > 2.6: pts.append((x, z))
            x += 6
        z += 5.4; r += 1
    c = [shade(*p) for p in pts]; pa = np.array(pts); fa = 0.0
    for t in Delaunay(pa).simplices:
        g = pa[t].mean(0); a, b, d = pa[t]; ar = (b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0])
        if abs(ar) < 1e-6 or not P.inside(g, Q): continue
        fa += abs(ar) / 2; t = t if ar < 0 else t[::-1]; k.tri('flag', [(pts[i][0], y, pts[i][1]) for i in t], [(pts[i][0] / 16, pts[i][1] / 16) for i in t], [c[i] for i in t])
    if abs(fa - abs(P.area(Q))) > abs(P.area(Q)) * .004: print('PAVING HOLE', n, round(fa), round(abs(P.area(Q))))
    # raised kerb with openings
    f = P.rim(n, 1.0); run = []; runs = []; ci = [f_ for f_ in f]
    op = [P.is_open(x, z, n) or any(m != n and P.sd((x, z), q[1]) > -1.2 for m, q in P.QUAY.items()) for x, z, *_ in ci]; st = next((i for i, o in enumerate(op) if o), 0)
    for i in range(len(ci) + 1):
        j = (st + i) % len(ci)
        if i < len(ci) and not op[j]: run.append(j)
        elif run: runs.append(run); run = []
    for run in runs:
        if len(run) < 3: continue
        L = [ci[j] for j in run]; pr = [(-.05, 0), (-.05, .62), (.12, .78), (1.62, .78), (1.8, .62), (1.8, 0)]; s = 0; seg = L[:1]
        for a, b in zip(L, L[1:]):                    # one long piece per straight side
            if abs(a[2] - b[2]) + abs(a[3] - b[3]) > 1e-6: seg += [a, b]
        seg.append(L[-1]); seg = [q for i, q in enumerate(seg) if i == 0 or math.dist(q[:2], seg[i - 1][:2]) > .01]; dirs = []
        for i, q in enumerate(seg): p_, n_ = seg[max(0, i - 1)], seg[min(len(seg) - 1, i + 1)]; dx, dz = n_[0] - p_[0], n_[1] - p_[1]; l = math.hypot(dx, dz) or 1; dirs.append((dz / l, -dx / l))
        g = lambda i, d, h: (seg[i][0] - dirs[i][0] * d, y + h, seg[i][1] - dirs[i][1] * d)
        for i in range(len(seg) - 1):
            l = math.dist(seg[i][:2], seg[i + 1][:2])
            for (d0, h0_), (d1, h1_) in zip(pr, pr[1:]): w = math.dist((d0, h0_), (d1, h1_)); k.quad('stone', [g(i, d0, h0_), g(i, d1, h1_), g(i + 1, d1, h1_), g(i + 1, d0, h0_)], [(s / 9, d0 / 9), (s / 9, (d0 + w) / 9), ((s + l) / 9, (d0 + w) / 9), ((s + l) / 9, d0 / 9)], 1.0 if h0_ == h1_ else .85)
            s += l
        for i, sg in ((0, 1), (len(seg) - 1, -1)): F = [g(i, d, h) for d, h in pr]; [k.tri('stone', (F[0], F[a], F[a + 1]) if sg < 0 else (F[0], F[a + 1], F[a]), ((0, 0), (.1, 0), (.1, .1)), .85) for a in range(1, 5)]
    I_ = [off(i, -.14) for i in range(N)]
    for piece in convex(Q): k.hull([(I_[i][0], h, I_[i][1]) for i in piece for h in (BOT, y - .05)], 'body')
# ---------------------------------------------------------------- causeways
def reach(C, S, t, i, end, tol, off, most):
    """last point up to which one convex piece follows the line: height within tol, sideways bend within off"""
    j = i + 1
    while j < end and S[j + 1] - S[i] < most:
        a, b = np.array(C[i], float), np.array(C[j + 1], float); L = S[j + 1] - S[i]; ok = True
        for q in range(i + 1, j + 1):
            e = (S[q] - S[i]) / L; p = a + (b - a) * e
            if abs(p[2] - C[q][2]) > tol or math.hypot(p[0] - C[q][0], p[1] - C[q][1]) > off: ok = False; break
        if not ok: break
        j += 1
    return j
def way(n, w):
    k = M('way_' + n); C = P.spline(w['p'], 1.5); H = w['W'] / 2; N = len(C); S = [0]; t = []
    for a, b in zip(C, C[1:]): S.append(S[-1] + math.dist(a[:2], b[:2]))
    for i in range(N): a, b = C[max(0, i - 1)], C[min(N - 1, i + 1)]; l = math.dist(a[:2], b[:2]); t.append(((b[0] - a[0]) / l, (b[1] - a[1]) / l))
    at = lambda i, o, y: (C[i][0] - t[i][1] * o, y, C[i][1] + t[i][0] * o); wet = [P.quay_at(c[:2]) is None and math.hypot(*c[:2]) > 91 and P.ground(*c[:2]) < -3 for c in C]; bot = [BOT if q else 4.0 if P.quay_at(c[:2]) not in ('high',) else 18.0 for q, c in zip(wet, C)]; bot = [BOT if (P.quay_at(c[:2]) is None and not q) else b for b, q, c in zip(bot, wet, C)]; bot = [min(b, c[2] - 1.2) for b, c in zip(bot, C)]
    i = 0; piers = []
    while i < N:                                        # arches over every stretch of open water
        if not wet[i]: i += 1; continue
        j = i
        while j < N and wet[j]: j += 1
        L = S[j - 1] - S[i]; m = max(1, round(L / 21)); pw = 2.6
        for q in range(m):
            a, b = S[i] + L * q / m + pw, S[i] + L * (q + 1) / m - pw
            if b - a < 5: continue
            for x in range(i, j):
                if a <= S[x] <= b: e = (S[x] - (a + b) / 2) / ((b - a) / 2); top = min(C[x][2] - 2.4, -3 + (b - a) * .62); bot[x] = max(BOT, -3 + (top + 3) * math.sqrt(max(0, 1 - e * e))) if abs(e) < .999 else BOT
        i = j
    for i in range(N - 1):
        y0, y1, b0, b1 = C[i][2], C[i + 1][2], bot[i], bot[i + 1]; s0, s1 = S[i] / 16, S[i + 1] / 16; g = .84 + .1 * P.noise(C[i][0], C[i][1], .08)
        k.quad('flag', [at(i, -H, y0), at(i, H, y0), at(i + 1, H, y1), at(i + 1, -H, y1)], [(-H / 16, s0), (H / 16, s0), (H / 16, s1), (-H / 16, s1)], g)
        for sg in (-1, 1):
            o = sg * H; q = [at(i, o, b0), at(i, o, y0), at(i + 1, o, y1), at(i + 1, o, b1)]; uv = [(S[i] / 18, b0 / 18), (S[i] / 18, y0 / 18), (S[i + 1] / 18, y1 / 18), (S[i + 1] / 18, b1 / 18)]; cc = [.55 if v < 1 else .95 for v in (b0, y0, y1, b1)]; q, uv, cc = (q, uv, cc) if sg > 0 else (q[::-1], uv[::-1], cc[::-1]); k.quad('stone', q[::-1], uv[::-1], cc[::-1])
        if b0 > BOT + .1 or b1 > BOT + .1: k.quad('stone', [at(i, -H, b0), at(i, H, b0), at(i + 1, H, b1), at(i + 1, -H, b1)][::-1], [(-H / 18, S[i] / 18), (H / 18, S[i] / 18), (H / 18, S[i + 1] / 18), (-H / 18, S[i + 1] / 18)][::-1], .5)
    for i, sg in ((0, 1), (N - 1, -1)): q = [at(i, -H, bot[i]), at(i, -H, C[i][2]), at(i, H, C[i][2]), at(i, H, bot[i])]; k.quad('stone', q if sg < 0 else q[::-1], None, .8)
    # parapets as long as the deck lies above its surroundings
    def low(i):
        q = P.quay_at(at(i, 0, 0)[::2]); return C[i][2] < P.QUAY[q][0] + 1.0 if q else math.hypot(*C[i][:2]) < 91 or P.ground(*C[i][:2]) > C[i][2] - 2.2
    I = [i for i in range(N) if not low(i)]
    if I:
        a, b = I[0], I[-1]; ph, pt = 3.3, 1.3
        for sg in (-1, 1):
            o0, o1 = sg * (H + .25), sg * (H - pt); pr = [(o0, -1.6), (o0, ph - .5), (o0 + sg * .22, ph - .4), (o0 + sg * .22, ph), (o1 - sg * .22, ph), (o1 - sg * .22, ph - .4), (o1, ph - .5), (o1, -.1)]
            for i in range(a, b):
                for (d0, h0), (d1, h1) in zip(pr, pr[1:]): q = [at(i, d0, C[i][2] + h0), at(i, d1, C[i][2] + h1), at(i + 1, d1, C[i + 1][2] + h1), at(i + 1, d0, C[i + 1][2] + h0)]; e = math.dist((d0, h0), (d1, h1)) / 18; v = h0 / 18; uv = [(S[i] / 18, v), (S[i] / 18, v + e), (S[i + 1] / 18, v + e), (S[i + 1] / 18, v)]; k.quad('stone', q[::-1] if sg > 0 else q, uv[::-1] if sg > 0 else uv, .92 if h0 != h1 else 1.05)
            m = max(1, round((S[b] - S[a]) / 17))
            for q in range(m + 1):                     # posts, also closing the ends
                i = min(range(a, b + 1), key=lambda x: abs(S[x] - S[a] - (S[b] - S[a]) * q / m)); x, _, z = at(i, sg * (H - .5), 0); y = C[i][2]; yaw = math.degrees(math.atan2(t[i][0], t[i][1])); k.box('stone', (x, y + 1.1, z), (2.3, 5.8, 2.3), yaw, .95); k.box('stone', (x, y + 4.2, z), (2.9, .5, 2.9), yaw, 1.05); k.box('stone', (x, y + 4.7, z), (1.7, .6, 1.7), yaw, 1.0)
            i = a
            while i < b: j = reach(C, S, t, i, b, .15, .3, 34); k.hull([at(q, d, C[q][2] + h) for q in (i, j) for d in (o0, o1) for h in (-1, ph)]); i = j
    i = 0
    while i < N - 1:                                    # deck bodies: as long as bend and slope allow
        def poke(j):
            """how far the convex body would stick out above the paving between i and j"""
            T = np.array([at(q, d, C[q][2]) for q in range(i, j + 1) for d in (-H + .12, H - .12)]); e = ConvexHull(np.vstack([T, T - (0, 2, 0)]), qhull_options='QJ').equations; e = e[e[:, 1] > 1e-3]; w = 0
            for q in range(i, j):
                for u in (0, .5, 1):
                    for d in np.linspace(-H + .12, H - .12, 7):
                        a, b = np.array(at(q, d, C[q][2])), np.array(at(q + 1, d, C[q + 1][2])); p = a + (b - a) * u; w = max(w, np.min(-(e[:, 0] * p[0] + e[:, 2] * p[2] + e[:, 3]) / e[:, 1]) - p[1])
            return w
        j = i + 1; w = poke(j)
        while j < N - 1 and S[j + 1] - S[i] < 30 and poke(j + 1) < .11: j += 1; w = poke(j)
        WORST.append(w); k.hull([at(q, d, C[q][2] + h) for q in range(i, j + 1) for d in (-H + .12, H - .12) for h in (-.05 - w, -1.8)], 'body'); i = j
    i = 0
    while i < N:                                        # piers and solid ends
        if bot[i] > BOT + .1 or C[i][2] - bot[i] < 3: i += 1; continue
        j = i
        while j < N - 1 and bot[j + 1] <= BOT + .1 and j - i < 12: j += 1
        if j > i: k.hull([at(q, d, h) for q in (i, j) for d in (-H + .12, H - .12) for h in (BOT, min(C[q][2] - 1.8, C[i][2] - 1.8, C[j][2] - 1.8))], 'body')
        i = j + 1
# ---------------------------------------------------------------- one-off pieces
def frame(i):
    a = math.radians(i['r']); f = (-math.sin(a), -math.cos(a)); s = (math.cos(a), -math.sin(a)); return lambda u, y, v: (i['x'] + s[0] * u + f[0] * v, y, i['z'] + s[1] * u + f[1] * v)       # u sideways, v towards the front
def steps(k, g, w, y0, y1, v0, run, n, base, c=1.0):
    """n steps from (v0, y1) down to (v0 + run, y0), solid down to base"""
    r, q = (y1 - y0) / n, run / n
    for i in range(n):
        y, a, b = y1 - r * (i + 1) + r, v0 + q * i, v0 + q * (i + 1); y = y1 - r * i - r * .0 if i == 0 and False else y1 - r * (i + 1); d = R.uniform(.9, 1.05) * c
        A = [g(-w, y, a), g(w, y, a), g(w, y, b), g(-w, y, b)]; k.quad('stone', A if np.cross(np.subtract(A[1], A[0]), np.subtract(A[3], A[0]))[1] > 0 else A[::-1], None, d)
        F = [g(-w, y, a), g(w, y, a), g(w, y + r, a), g(-w, y + r, a)]; fac(k, 'stone', F, g(0, 0, 1), g(0, 0, 0), .8)
        for sg in (-1, 1): F = [g(sg * w, base, a), g(sg * w, base, b), g(sg * w, y, b), g(sg * w, y, a)]; fac(k, 'stone', F, g(sg, 0, 0), g(0, 0, 0), .85)
    F = [g(-w, base, v0 + run), g(w, base, v0 + run), g(w, y0, v0 + run), g(-w, y0, v0 + run)]; fac(k, 'stone', F, g(0, 0, 1), g(0, 0, 0), .8)
    k.hull([g(sg * w, y, v) for sg in (-1, 1) for y, v in ((base, v0), (y1, v0), (y0, v0 + run), (base, v0 + run))])
def fac(k, mat, F, a, b, c):
    n = np.cross(np.subtract(F[1], F[0]), np.subtract(F[3], F[0])); k.quad(mat, F if np.dot(n, np.subtract(a, b)) > 0 else F[::-1], None, c)
def ibox(k, mat, g, u, y, v, su, sy, sv, c=1.0, hull=False):
    F = lambda a, b, d: g(u + a * su / 2, y + b * sy / 2, v + d * sv / 2)
    for ax, sg in ((0, -1), (0, 1), (1, -1), (1, 1), (2, -1), (2, 1)):
        o = [(sg, p, q) if ax == 0 else (p, sg, q) if ax == 1 else (p, q, sg) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; m = np.mean([F(*e) for e in o], 0); fac(k, mat, [F(*e) for e in o], m, F(0, 0, 0), c * (.7 if (ax, sg) == (1, -1) else 1))
    if hull: k.hull([F(a, b, d) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)])
def bigstair():
    i = P.STAIR; k = M('bigstair'); g = frame(i); y0, y1 = 6, P.TER; steps(k, g, 8, y0, y1, -.6, 27.6, 20, 4.5); s = (y1 - y0) / 27.6
    for sg in (-1, 1):
        for a in range(4):
            v0, v1 = -.6 + 6.9 * a, -.6 + 6.9 * (a + 1); h = lambda v: y1 - s * (v + .6) + 3.0; u0, u1 = sg * 8, sg * 9.5; top = [g(u0, h(v0), v0), g(u1, h(v0), v0), g(u1, h(v1), v1), g(u0, h(v1), v1)]; fac(k, 'stone', top, (0, 1, 0), (0, 0, 0), 1.05)
            for u, e in ((u0, -sg), (u1, sg)): fac(k, 'stone', [g(u, 4.5, v0), g(u, 4.5, v1), g(u, h(v1), v1), g(u, h(v0), v0)], g(e, 0, 0), g(0, 0, 0), .9)
            k.hull([g(u, y, v) for u in (u0, u1) for v in (v0, v1) for y in (4.5, h(v))])
        for v, y in ((-.6, y1), (27.6, y0)): ibox(k, 'stone', g, sg * 8.75, y + 1.4, v, 2.4, 5.6, 2.4, .95, True); ibox(k, 'stone', g, sg * 8.75, y + 4.45, v, 3.0, .5, 3.0, 1.05); ibox(k, 'stone', g, sg * 8.75, y + 5.0, v, 1.7, .7, 1.7, 1.0)
def jetty(no, i):
    k = M(f'jetty_{no}'); g = frame(i); steps(k, g, 3.4, 1.1, 6, -.3, 8, 5, -12); ibox(k, 'timber', g, 0, .75, 11.2, 12, .5, 7.2, .95, True); ibox(k, 'timber', g, 0, -.55, 15.3, 9, .5, 1.6, .7, True); [ibox(k, 'timber', g, u, .25, v, 12, .7, .6, .7) for u in (0,) for v in (8.6, 13.8)]
    for u in (-5.4, 5.4): ibox(k, 'timber', g, u, -6.2, 13.9, 1.0, 17.6, 1.0, .75, True); ibox(k, 'timber', g, u, -7, 8.6, .9, 15, .9, .7)
    for u in (-4, 4): ibox(k, 'timber', g, u, -.2, 14.9, .5, 1.6, .5, .7)
def ring(k, mat, cx, cz, pr, n, c, a0=0, a1=360, cap=False):
    q = [(math.cos(math.radians(a0 + (a1 - a0) * i / n)), math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    for i in range(n):
        for (r0, y0), (r1, y1) in zip(pr, pr[1:]): A = [(cx + q[i][0] * r0, y0, cz + q[i][1] * r0), (cx + q[i][0] * r1, y1, cz + q[i][1] * r1), (cx + q[i + 1][0] * r1, y1, cz + q[i + 1][1] * r1), (cx + q[i + 1][0] * r0, y0, cz + q[i + 1][1] * r0)]; t = T[mat]; u0, u1 = math.radians(a0 + (a1 - a0) * i / n) * 6 / t, math.radians(a0 + (a1 - a0) * (i + 1) / n) * 6 / t; k.quad(mat, A, [(u0, (y0 + r0) / t), (u0, (y1 + r1) / t), (u1, (y1 + r1) / t), (u1, (y0 + r0) / t)], c)
def treering(no, i):
    k = M(f'treering_{no}'); x, y, z = i['x'], i['y'], i['z']; ring(k, 'stone', x, z, [(6.5, y - .4), (6.5, y + 1.3), (6.3, y + 1.6), (5.3, y + 1.6), (5.1, y + 1.3), (5.1, y + .5)], 24, 1.0); ring(k, 'moss', x, z, [(5.2, y + .9), (3.6, y + 1.35), (1.8, y + 1.6), (.01, y + 1.7)], 18, .85); k.hull([(x + 6.4 * math.cos(a * math.pi / 8), h, z + 6.4 * math.sin(a * math.pi / 8)) for a in range(16) for h in (y - .4, y + 1.5)])
def sky():
    """wooden arch bridge between the two towers, with a gallery and a ladder on each tower"""
    k = M('skybridge'); w = P.WAYS['sky']; C = P.spline(w['p'], 3); H = 3.6; N = len(C); t = []; S = [0]
    for a, b in zip(C, C[1:]): S.append(S[-1] + math.dist(a[:2], b[:2]))
    for i in range(N): a, b = C[max(0, i - 1)], C[min(N - 1, i + 1)]; l = math.dist(a[:2], b[:2]); t.append(((b[0] - a[0]) / l, (b[1] - a[1]) / l))
    at = lambda i, o, y: (C[i][0] - t[i][1] * o, C[i][2] + y, C[i][1] + t[i][0] * o); arch = lambda i: -1.4 - 9.5 * (2 * S[i] / S[-1] - 1) ** 2
    for i in range(N - 1):
        for q in range(3):                             # planks lie across
            f = lambda e, o: tuple(np.array(at(i, o, -.2)) * (1 - e) + np.array(at(i + 1, o, -.2)) * e); a, b = f((q + .5) / 3, -H - .5), f((q + .5) / 3, H + .5); k.beam('timber', a, b, math.dist(at(i, 0, 0), at(i + 1, 0, 0)) / 3 - .05, .4, R.uniform(.8, 1.1))
        for sg in (-1, 1): o = sg * (H - .1); k.beam('timber', at(i, o, -.95), at(i + 1, o, -.95), .7, 1.1, .8); k.beam('timber', at(i, o, arch(i)), at(i + 1, o, arch(i + 1)), .8, .9, .8); k.beam('timber', at(i, sg * (H + .1), 3.5), at(i + 1, sg * (H + .1), 3.5), .45, .4, 1.0); k.beam('timber', at(i, sg * (H + .1), 1.8), at(i + 1, sg * (H + .1), 1.8), .25, .3, .9)
    i = 0
    while i < N - 1: j = reach(C, S, t, i, N - 1, .05, .3, 30); k.hull([at(q, o, y) for q in range(i, j + 1) for o in (-H - .4, H + .4) for y in (0, -1.2)]); i = j
    i = 1
    while i < N - 2:
        j = reach(C, S, t, i, N - 2, .3, .12, 30); [k.hull([at(q, o, y) for q in (i, j) for o in (sg * (H - .1), sg * (H + .4)) for y in (0, 3.7)]) for sg in (-1, 1)]; i = j
    for i in range(0, N, 2):
        for sg in (-1, 1): k.beam('timber', at(i, sg * (H + .1), -.6), at(i, sg * (H + .1), 3.9), .5, .5, .9, (t[i][0], 0, t[i][1])); k.beam('timber', at(i, sg * (H - .1), arch(i)), at(i, sg * (H - .1), -.9), .5, .5, .8, (t[i][0], 0, t[i][1])) if arch(i) < -2.4 else None
        k.beam('timber', at(i, -H + .1, arch(i)), at(i, H - .1, arch(i)), .5, .5, .7)
    for i in range(0, N - 2, 2):
        for sg in (-1, 1): a, b = (i, i + 2) if S[i] < S[-1] / 2 else (i + 2, i); k.beam('timber', at(a, sg * (H - .1), arch(a) + .2), at(b, sg * (H - .1), -1.0), .4, .4, .8)
    for name, (cx, cz), y0, e in (('c', (-51.5, -206), P.TER, 0), ('d', (50.5, -217), P.ST, N - 1)):
        y = C[e][2]; g0 = math.degrees(math.atan2(C[e][1] - cz, C[e][0] - cx)); rl = lambda z: 11 - 1.6 * (z - 6.5) / 67.5; r0 = rl(y - y0) - .35; r1 = r0 + 5.2; n = 24; ring(k, 'timber', cx, cz, [(r0, y - .7), (r1, y - .7), (r1, y - .02), (r0, y - .02)], n, .95); lad = g0 + (150 if name == 'c' else 180); p = lambda a, r, h: (cx + r * math.cos(math.radians(a)), h, cz + r * math.sin(math.radians(a)))
        for i in range(n):
            a, b = 360 * i / n, 360 * (i + 1) / n; m = (a + b) / 2; df = lambda x: abs((m - x + 180) % 360 - 180); k.hull([p(q, r, h) for q in (a, b) for r in (r0 - .5, r1) for h in (y - .7, y - .02)])
            if i % 2 == 0: k.beam('timber', p(a, r0 - .3, y - 5), p(a, r1 - .7, y - .9), .5, .5, .8); k.beam('timber', p(a, r0 - .3, y - 1.0), p(a, r1 - .1, y - 1.0), .5, .6, .8)
            if df(g0) < 21 or df(lad) < 8: continue
            k.beam('timber', p(a, r1 - .4, y + 3.4), p(b, r1 - .4, y + 3.4), .4, .35, 1.0); k.beam('timber', p(a, r1 - .4, y + 1.7), p(b, r1 - .4, y + 1.7), .25, .25, .9); [k.beam('timber', p(q, r1 - .4, y - .3), p(q, r1 - .4, y + 3.6), .4, .4, .9, (math.cos(math.radians(q)), 0, math.sin(math.radians(q)))) for q in (a, b)]; k.hull([p(q, r, h) for q in (a, b) for r in (r1 - .7, r1 - .1) for h in (y, y + 3.6)])
        for sg in (-1, 1): u = 1.2 * sg; tx, tz = -math.sin(math.radians(lad)), math.cos(math.radians(lad)); q = lambda h: (p(lad, r1 + .55, h)[0] + tx * u, h, p(lad, r1 + .55, h)[2] + tz * u); k.beam('timber', q(y0 - .5), q(y + 3.4), .4, .4, .85, (math.cos(math.radians(lad)), 0, math.sin(math.radians(lad))))
        h = y0 + 1.0
        while h < y + 2.5: a = p(lad, r1 + .55, h); k.beam('timber', (a[0] - tx * 1.4, h, a[2] - tz * 1.4), (a[0] + tx * 1.4, h, a[2] + tz * 1.4), .3, .3, .95); h += 1.3
        for h in (y - 6, (y + y0) / 2 - 2): k.beam('timber', p(lad, rl(h - y0) - .6, h), p(lad, r1 + .6, h), .4, .4, .8)
        LADDER.append([*p(lad, r1 + .55, (y0 + y + .6) / 2), y - y0 + .6, lad])
LADDER = []; WORST = []
# ---------------------------------------------------------------- glb: Studio turns models half round, so x and z are written negative
def pack(path, obj):
    """any table as the pixels of a png: 4 bytes length, then the text"""
    from PIL import Image; t = json.dumps(obj, separators=(",", ":")).encode(); b = struct.pack("<I", len(t)) + t; n = 256 if len(b) < 256 * 256 * 3 else 512; assert len(b) <= n * n * 3; b += bytes(n * n * 3 - len(b)); Image.fromarray(np.dstack([np.frombuffer(b, np.uint8).reshape(n, n, 3), np.full((n, n), 255, np.uint8)]), "RGBA").save(path); print("PACK", os.path.basename(path), len(t), "sum", sum(t) % 1000003)
def glb(path):
    B = bytearray(); V, A, Me, No, Ma = [], [], [], [], []; mats = {}; info = {}
    def put(a, tgt, typ, ct, mm=False):
        while len(B) % 4: B.append(0)
        V.append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes, target=tgt)); B.extend(a.tobytes()); d = dict(bufferView=len(V) - 1, componentType=ct, count=len(a), type=typ)
        if mm: d['min'] = a.min(0).tolist(); d['max'] = a.max(0).tolist()
        A.append(d); return len(A) - 1
    for n, k in M.all.items():
        for mat, L in k.m.items():
            parts = [L[i:i + 17000] for i in range(0, len(L), 17000)]
            for pi, L_ in enumerate(parts):
                p = np.array([v for t in L_ for v in t[0]], np.float32); uv = np.array([v for t in L_ for v in t[1]], np.float32); uv[:, 1] *= -1; c = np.array([v for t in L_ for v in t[2]], np.float32).clip(0, 1); nn = np.repeat(np.array([t[3] for t in L_], np.float32), 3, 0); nm = f'{n}__{mat}' + (f'_{pi}' if pi else ''); info[nm] = [*[round(float(v), 3) for v in (p.min(0) + p.max(0)) / 2], *[round(float(v), 3) for v in p.max(0) - p.min(0)], len(L_)]
                key = np.round(np.hstack([p, uv, c[:, None], nn]), 4); u, ix, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); p, uv, c, nn = p[ix], uv[ix], c[ix], nn[ix]; p = p * np.array([-1, 1, -1], np.float32); nn = nn * np.array([-1, 1, -1], np.float32); m = mat[:3] if mat.startswith('col') else 'body' if mat.startswith('body') else mat
                if m not in mats: mats[m] = len(Ma); Ma.append(dict(name='M_' + m, pbrMetallicRoughness=dict(metallicFactor=0, roughnessFactor=.8)))
                at = dict(POSITION=put(p.astype(np.float32), 34962, 'VEC3', 5126, True), NORMAL=put(nn.astype(np.float32), 34962, 'VEC3', 5126), TEXCOORD_0=put(uv.astype(np.float32), 34962, 'VEC2', 5126), COLOR_0=put(np.repeat(c[:, None], 4, 1).astype(np.float32) * np.array([1, 1, 1, 0], np.float32) + np.array([0, 0, 0, 1], np.float32), 34962, 'VEC4', 5126)); idx = put(inv.reshape(-1).astype(np.uint32), 34963, 'SCALAR', 5125); Me.append(dict(name=nm, primitives=[dict(attributes=at, indices=idx, material=mats[m])])); No.append(dict(name=nm, mesh=len(Me) - 1))
    while len(B) % 4: B.append(0)
    J = json.dumps(dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=list(range(len(No))))], nodes=No, meshes=Me, materials=Ma, accessors=A, bufferViews=V, buffers=[dict(byteLength=len(B))])).encode(); J += b' ' * (-len(J) % 4)
    open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(J) + len(B)) + struct.pack('<II', len(J), 0x4E4F534A) + J + struct.pack('<II', len(B), 0x004E4942) + bytes(B)); return info
if __name__ == '__main__':
    for n, (y, Q) in P.QUAY.items(): quay(n, y, Q)
    for n, w in P.WAYS.items():
        if w['s'] != 'high': way(n, w)
    print('deck bodies', len(WORST), 'lowered at most', round(max(WORST), 3)); bigstair(); sky()
    for m, f in (('jetty', jetty), ('treering', treering)): [f(no, i) for no, i in enumerate([i for i in P.I if i['m'] == m])]
    info = glb(D + '/exp/quays.glb'); json.dump(dict(pos=info, ladder=LADDER), open(D + '/exp/quays.json', 'w')); import os
    cnt = {};
    for n, v in info.items(): g = n.split('__')[0].split('_')[0]; c = cnt.setdefault(g, [0, 0, 0]); h = n.split('__')[1][:3] in ('col', 'bod'); c[h] += 1; c[2] += 0 if h else v[6]
    print('meshes', len(info), 'visible/collision/triangles', cnt, 'KB', os.path.getsize(D + '/exp/quays.glb') // 1024)
