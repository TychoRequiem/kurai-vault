"""Stone Village ground works that exist once and follow plan.py: rock plateaus, natural arches, stairs, rope bridges, jetties, streets.
Village coordinates (x east, y up, z south). Mesh names <thing>__<material>; colN = invisible convex body. python s_land.py -> exp/land.glb, exp/land.json"""
from glbkit import *
import plan as P
D = P.D; BOT = -14.0
LINKS = [(f[0], f[2], w) for f, t, w in P.STAIR.values()] + [(t[0], t[2], w) for f, t, w in P.STAIR.values()] + [(e[0], e[2], w) for k, f, t, w in P.BRIDGE.values() for e in (f, t)]
FOOT = [(i['x'], i['z'], P.RAD[i['m']]) for i in P.I if i['m'] in P.RAD]
def shade(x, z):
    """darker close to buildings, soft patches elsewhere"""
    d = min((math.hypot(x - a, z - b) - r for a, b, r in FOOT), default=99); return (.70 + .28 * P.smooth(d / 7)) * (.90 + .20 * P.noise(x, z, .05))
def densify(Q, st):
    o = []
    for i in range(len(Q)):
        a, b = Q[i], Q[(i + 1) % len(Q)]; m = max(1, round(math.dist(a, b) / st)); o += [(a[0] + (b[0] - a[0]) * j / m, a[1] + (b[1] - a[1]) * j / m) for j in range(m)]
    return o
def outward(A):
    N = len(A); o = []
    for i in range(N):
        a, b, c = A[i - 1], A[i], A[(i + 1) % N]; e = lambda p, q: ((q[1] - p[1]) / math.dist(p, q), -(q[0] - p[0]) / math.dist(p, q)); u, v = e(a, b), e(b, c); m = (u[0] + v[0], u[1] + v[1]); l = math.hypot(*m) or 1; f = 1 / max(.6, math.sqrt(max(.01, (1 + u[0] * v[0] + u[1] * v[1]) / 2))); o.append((m[0] / l * f, m[1] / l * f))
    return o
def solid_box(k, a, b, w, y0a, y1a, y0b, y1b):
    """convex body along a -> b, w wide, with its own heights at both ends"""
    dx, dz = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dz) or 1; u, v = -dz / l * w / 2, dx / l * w / 2; k.hull([(p[0] + s * u, y, p[1] + s * v) for p, ys in ((a, (y0a, y1a)), (b, (y0b, y1b))) for s in (-1, 1) for y in ys])
def slab_top(k, Q, y, mat='dust', step=8, col=1.0):
    pts = [tuple(p) for p in densify(Q, step)]; x0, x1, z0, z1 = min(p[0] for p in Q), max(p[0] for p in Q), min(p[1] for p in Q), max(p[1] for p in Q); r = 0; z = z0
    while z < z1:
        x = x0 + (step / 2 if r % 2 else 0)
        while x < x1:
            if P.sd((x, z), Q) > step * .4: pts.append((x, z))
            x += step
        z += step * .88; r += 1
    pa = np.array(pts); c = [col * shade(*p) * (.86 + .14 * min(1, P.sd(p, Q) / 4 + .2)) for p in pts]; fa = 0
    for t in Delaunay(pa).simplices:
        g = pa[t].mean(0); a, b, d = pa[t]; ar = (b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0])
        if abs(ar) < 1e-6 or not P.inside(g, Q): continue
        fa += abs(ar) / 2; t = t if ar < 0 else t[::-1]; k.tri(mat, [(pts[i][0], y, pts[i][1]) for i in t], [(pts[i][0] / T[mat], pts[i][1] / T[mat]) for i in t], [c[i] for i in t])
    if abs(fa - abs(P.area(Q))) > abs(P.area(Q)) * .004: print('TOP HOLE', k.n, round(fa), round(abs(P.area(Q))))
def mesa(n, y, Q):
    k = M('mesa_' + n); r = random.Random(sum(map(ord, n))); A = densify(Q, 6.0); N = len(A); out = outward(A); s = [0.0]
    if P.inside((A[0][0] + out[0][0] * .5, A[0][1] + out[0][1] * .5), Q): raise SystemExit('normal ' + n)
    for i in range(N): s.append(s[-1] + math.dist(A[i], A[(i + 1) % N]))
    ys = [y]
    while ys[-1] > BOT + 3: ys.append(max(BOT, ys[-1] - r.choice((2.4, 3.6, 5.2, 7.0))))
    J = len(ys) - 1; cum = [0.0] * N; rows = []; jit = [r.uniform(-.35, .35) for _ in range(N)]
    for j in range(J):
        if j:                                              # stretches of the wall step out at their own bed
            i = 0
            while i < N: L = r.randint(2, 6); st = r.choice((0, .35, .8, 1.5)) if ys[j] > -2 else .3; [cum.__setitem__(q, min(4.6, cum[q] + st)) for q in range(i, min(N, i + L))]; i += L
        rows.append([c + (jit[i] if j else 0) + r.uniform(-.12, .12) * (j > 0) for i, c in enumerate(cum)])
    off = lambda i, d: (A[i % N][0] + out[i % N][0] * d, A[i % N][1] + out[i % N][1] * d); wet = lambda v: .62 if v < .5 else 1
    for j in range(J):
        t, b = ys[j], ys[j + 1]; bv = min(.35, (t - b) * .15); tn = r.uniform(.90, 1.06)
        for i in range(N):
            i2 = (i + 1) % N; d0, d1 = rows[j][i], rows[j][i2]
            if A[i][0] < -346 and A[i2][0] < -346 or A[i][0] > 346 and A[i2][0] > 346: continue      # buried in the canyon wall
            P_ = lambda q, d, h: (off(q, d)[0], h, off(q, d)[1]); u0, u1 = s[i] / 60, s[i + 1] / 60
            top0, top1 = (0, 0) if j == 0 else (d0 - bv, d1 - bv); a, c, e, f = P_(i, d0 + .1, b), P_(i2, d1 + .1, b), P_(i2, d1, t - bv), P_(i, d0, t - bv); sh = tn * wet(b)
            k.quad('bed', [a, f, e, c], [(u0, b / 60), (u0, t / 60), (u1, t / 60), (u1, b / 60)], (sh * .72, sh, sh, sh * .72)); g, h = P_(i2, top1, t), P_(i, top0, t); k.quad('bed', [f, h, g, e], [(u0, t / 60), (u0, t / 60 + .01), (u1, t / 60 + .01), (u1, t / 60)], sh * 1.03)
            if j + 1 < J: q0, q1 = rows[j + 1][i], rows[j + 1][i2]; m0, m1 = P_(i, q0 - min(.35, (b - ys[j + 2]) * .15), b), P_(i2, q1 - min(.35, (b - ys[j + 2]) * .15), b); k.quad('bed', [m0, a, c, m1], [(u0, b / 60 + .02), (u0, b / 60), (u1, b / 60), (u1, b / 60 + .02)], (.98, .55, .55, .98))
    slab_top(k, Q, y)
    # flat rim stones with openings where stairs and bridges arrive
    i = 0.0; per = s[-1]
    def at(u): u %= per; q = next(i for i in range(N) if s[i + 1] >= u); f = (u - s[q]) / max(1e-6, s[q + 1] - s[q]); a, b = A[q], A[(q + 1) % N]; l = math.dist(a, b); return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, (b[0] - a[0]) / l, (b[1] - a[1]) / l
    isopen = lambda x, z: abs(x) > 340 or any(math.hypot(x - a, z - b) < w / 2 + 2.2 for a, b, w in LINKS) or any(m != n and y2 >= y and P.sd((x, z), q) > -3 for m, (y2, q) in P.MESA.items())
    while i < per - 2:
        L = min(r.uniform(2.6, 5.2), per - i); x, z, ux, uz = at(i + L / 2); nx, nz = -uz, ux; nx, nz = (nx, nz) if P.inside((x + nx, z + nz), Q) else (-nx, -nz)
        if not isopen(x, z) and not isopen(*at(i)[:2]) and not isopen(*at(i + L)[:2]): h = r.uniform(.7, 1.25); k.box('block', (x + nx * .95, y + h / 2 - .2, z + nz * .95), (r.uniform(1.5, 2.1), h + .4, L - .12), math.degrees(math.atan2(ux, uz)), r.uniform(.85, 1.05))
        i += L
    for piece in convex(Q): k.hull([(Q[i][0], h, Q[i][1]) for i in piece for h in (BOT, y)], 'col')
def ribbon(k, mat, pts, hw, y, seed, lift, caps=True):
    """worn path: uneven edges, a thin skirt so nothing floats"""
    r = random.Random(seed); pts = P.spline(pts, 5); n = len(pts); L, R_ = [], []
    for i in range(n): a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]; l = math.dist(a, b); u, v = -(b[1] - a[1]) / l, (b[0] - a[0]) / l; w0, w1 = hw + r.uniform(-.7, .7), hw + r.uniform(-.7, .7); L.append((pts[i][0] + u * w0, pts[i][1] + v * w0)); R_.append((pts[i][0] - u * w1, pts[i][1] - v * w1))
    t = T[mat]; h = y + lift; uv = lambda p: (p[0] / t, p[1] / t); up = lambda p, q=0: (p[0], h - q, p[1])
    for i in range(n - 1):
        m0, m1 = pts[i], pts[i + 1]
        for a, b, c, d in ((L[i], m0, m1, L[i + 1]), (m0, R_[i], R_[i + 1], m1)):
            q = [a, b, c, d]; ar = P.area(q); q = q if ar < 0 else q[::-1]; k.quad(mat, [up(p) for p in q], [uv(p) for p in q], [shade(*p) for p in q])
        for a, b in ((L[i], L[i + 1]), (R_[i + 1], R_[i])): k.quad(mat, [up(a), up(b), up(b, .6), up(a, .6)], None, .7); k.quad(mat, [up(a, .6), up(b, .6), up(b), up(a)], None, .7)
def disc(k, mat, cx, cz, rad, y, lift, seed=1):
    r = random.Random(seed); n = 40; E = [(cx + math.cos(2 * math.pi * i / n) * rad * r.uniform(.97, 1.03), cz + math.sin(2 * math.pi * i / n) * rad * r.uniform(.97, 1.03)) for i in range(n)]; slab_top(k, E, y + lift, mat, 9)
    for i in range(n): a, b = E[i], E[(i + 1) % n]; k.quad(mat, [(a[0], y + lift, a[1]), (b[0], y + lift, b[1]), (b[0], y - .5, b[1]), (a[0], y - .5, a[1])], None, .7); k.quad(mat, [(a[0], y - .5, a[1]), (b[0], y - .5, b[1]), (b[0], y + lift, b[1]), (a[0], y + lift, a[1])], None, .7)
def streets():
    k = {}
    for j, (n, (p, hw, y, mat)) in enumerate(P.ST.items()): q = k.setdefault('low' if y == P.LOW else 'up', M('street_low') if y == P.LOW and 'low' not in k else M('street_up') if y != P.LOW and 'up' not in k else None) ; ribbon(q, mat, p, hw, y, j + 5, .07 + .035 * j if y == P.LOW else .07 + .03 * (j % 6))
    disc(k['low'], 'pave', 0, 356, 45, P.LOW, .40, 2); disc(k['low'], 'pave', 18, 174, 36, P.LOW, .42, 3); disc(k['up'], 'pave', 0, -150, 21, 26, .30, 4)
def stair(n, f, t, w):
    k = M('stair_' + n); r = random.Random(len(n)); dx, dz = t[0] - f[0], t[2] - f[2]; run = math.hypot(dx, dz); ux, uz = dx / run, dz / run; m = round((t[1] - f[1]) / 1.0); yaw = math.degrees(math.atan2(ux, uz)); at = lambda s, o: (f[0] + ux * s - uz * o, f[2] + uz * s + ux * o)
    for i in range(m):
        s0 = run * i / m; h = f[1] + (t[1] - f[1]) * (i + 1) / m; dep = run - s0 if i == m - 1 else run / m * 2.2; x, z = at(s0 + min(dep, run - s0) / 2, 0); k.box('block', (x, h - 1.1, z), (w - .1 * (i % 2), 2.2, min(dep, run - s0)), yaw, r.uniform(.88, 1.05))
    for sg in (-1, 1):                                    # cheek walls: stepped masonry down into the ground
        c = max(3, m // 4)
        for i in range(c):
            s0, s1 = run * i / c, run * (i + 1) / c; h = f[1] + (t[1] - f[1]) * (i + 1) / c + 1.7; x, z = at((s0 + s1) / 2, sg * (w / 2 + .9)); lo = -3 if P.top(x, z) < 0 else f[1] - 3; k.box('block', (x, (h + lo) / 2, z), (1.9, h - lo, s1 - s0), yaw, r.uniform(.92, 1.02)); k.box('block', (x, h + .25, z), (2.5, .6, s1 - s0 + .3), yaw, 1.05); a, b = at(s0, sg * (w / 2 + .9)), at(s1, sg * (w / 2 + .9)); solid_box(k, a, b, 1.9, lo, h + .5, lo, h + .5)
        for s_, hh in ((-.9, f[1]), (run + .2, t[1])): x, z = at(s_, sg * (w / 2 + .9)); k.box('block', (x, hh + 1.2, z), (2.7, 5.6, 2.7), yaw, 1.0); k.box('block', (x, hh + 4.3, z), (3.3, .7, 3.3), yaw, 1.08); solid_box(k, at(s_ - 1.3, sg * (w / 2 + .9)), at(s_ + 1.3, sg * (w / 2 + .9)), 2.7, hh - 1, hh + 4.6, hh - 1, hh + 4.6)
    a, b = at(-run / m * .5, 0), at(run, 0); solid_box(k, a, b, w, f[1] - 3, f[1] + .1, t[1] - 8, t[1])
    h0 = f[1] - 3; q = [at(0, w / 2), at(run, w / 2), at(run, -w / 2), at(0, -w / 2)]; k.quad('block', [(q[0][0], h0, q[0][1]), (q[3][0], h0, q[3][1]), (q[2][0], t[1] - 4, q[2][1]), (q[1][0], t[1] - 4, q[1][1])], None, .5)
def posts_rope(k, C, side, every, h=3.2, mat='timber', sag=.55, body=True):
    """posts along a line of (x, y, z) with a rope tied from post to post"""
    S = [0]; [S.append(S[-1] + math.dist(a, b)) for a, b in zip(C, C[1:])]; m = max(1, round(S[-1] / every)); G = []
    for i in range(m + 1): u = S[-1] * i / m; q = min(len(C) - 2, max(0, next((j for j in range(len(S) - 1) if S[j + 1] >= u - 1e-6), len(S) - 2))); f = (u - S[q]) / max(1e-6, S[q + 1] - S[q]); G.append(tuple(a + (b - a) * f for a, b in zip(C[q], C[q + 1])))
    for g in G: k.beam(mat, (g[0], g[1] - .8, g[2]), (g[0], g[1] + h, g[2]), .62, .62, R.uniform(.85, 1.05), (1, 0, 0))
    for a, b in zip(G, G[1:]):
        for hh in (h - .35, h * .5):
            pt = [tuple(p + (q - p) * j / 6 - (sag * 4 * j / 6 * (1 - j / 6) if e == 1 else 0) + (hh if e == 1 else 0) for e, (p, q) in enumerate(zip(a, b))) for j in range(7)]; [k.beam('rope', p, q, .17, .17, .9) for p, q in zip(pt, pt[1:])]
        if body: solid_box(k, (a[0], a[2]), (b[0], b[2]), .4, a[1] - .2, a[1] + h + 1.2, b[1] - .2, b[1] + h + 1.2)
def arch(n, f, t, w, legs=(), thick=5.0, ease=2.4, down=20.0, steps=0, rail=True):
    """natural rock bridge: flat worn top, layered sides, curved belly; legs = places (0..1) where it stands on the ground"""
    k = M('arch_' + n); r = random.Random(len(n) * 7); L = math.hypot(t[0] - f[0], t[2] - f[2]); ux, uz = (t[0] - f[0]) / L, (t[2] - f[2]) / L; e0 = 4.0; m = round((L + 2 * e0) / 3.5); S = [-e0 + (L + 2 * e0) * i / m for i in range(m + 1)]; knots = [-.02, *legs, 1.02]
    yt = lambda s: f[1] + (t[1] - f[1]) * max(0, min(1, s / L)); at = lambda s, o: (f[0] + ux * s - uz * o, f[2] + uz * s + ux * o)
    def belly(s):
        q = s / L; a, b = next(((a, b) for a, b in zip(knots, knots[1:]) if a <= q <= b), (knots[0], knots[1]) if q < 0 else (knots[-2], knots[-1])); v = abs(2 * (q - a) / (b - a) - 1); d = (down if (a in legs and q - a < b - q) or (b in legs and b - q < q - a) else min(down, 17)); return yt(s) - .06 - thick - d * min(1, v) ** ease - 1.0 * P.noise(s, w, .16)
    beds = [0, 1.6, 4.2, 6.4, 10.0, 13.4, 18.0, 24, 40]; bo = [r.uniform(.2, 1.3) if i % 2 == 0 else r.uniform(-.5, .3) for i in range(len(beds) - 1)]; ph = [[P.noise(s * 1.0 + i * 31, i * 17 + sg * 9, .09) * 2.4 - 1.2 for s in S] for sg in (0, 1) for i in range(len(beds) - 1)]; nb = len(beds) - 1; base = max(f[1], t[1])
    low = [[None, None] for _ in S]
    def dd(i, j, g): return (bo[j] + ph[g * nb + j][i]) if j else .25 + .5 * abs(ph[g * nb][i])
    for g, sg in ((0, -1), (1, 1)):
        for i in range(m + 1): u = belly(S[i]); j = max(q for q in range(nb) if yt(S[i]) - beds[q] > u + 1e-6); low[i][g] = (j, u, w / 2 + dd(i, j, g))
        for i in range(m):
            for j in range(nb):
                H = [[max(yt(S[q]) - beds[j + x], low[q][g][1]) for x in (0, 1)] for q in (i, i + 1)]
                if H[0][0] - H[0][1] < 1e-6 and H[1][0] - H[1][1] < 1e-6: continue
                o = [w / 2 + dd(q, j, g) if yt(S[q]) - beds[j] > low[q][g][1] else low[q][g][2] for q in (i, i + 1)]; pt = lambda q, x: (at(S[i + q], sg * o[q])[0], H[q][x], at(S[i + q], sg * o[q])[1]); a, b, c, d = pt(0, 1), pt(0, 0), pt(1, 0), pt(1, 1); v = [a, b, c, d] if sg < 0 else [d, c, b, a]; k.quad('bed', v[::-1], [((S[i] if abs(p[0] - a[0]) + abs(p[2] - a[2]) < 1e-3 else S[i + 1]) / 60, p[1] / 60) for p in v[::-1]], [.70 if p in (a, d) else 1.0 for p in v[::-1]])
                if j + 1 < nb:                             # ledge between two beds
                    o2 = [w / 2 + dd(q, j + 1, g) if yt(S[q]) - beds[j + 1] > low[q][g][1] else o[q - i] for q in (i, i + 1)]; e = lambda q, z: (at(S[i + q], sg * z)[0], H[q][1], at(S[i + q], sg * z)[1])
                    if abs(o2[0] - o[0]) + abs(o2[1] - o[1]) > 1e-3: v = [e(0, o[0]), e(1, o[1]), e(1, o2[1]), e(0, o2[0])]; v = v if (o2[0] + o2[1] > o[0] + o[1]) == (sg > 0) else v[::-1]; k.quad('bed', v[::-1], None, .85); k.quad('bed', v, None, .6)
    for i in range(m): a = [(*at(S[q], sg * low[q][g][2]), low[q][g][1]) for q in (i, i + 1) for g, sg in ((0, -1), (1, 1))]; p = [(v[0], v[2], v[1]) for v in a]; k.quad('bed', [p[0], p[2], p[3], p[1]][::-1], [(v[0] / 60, v[2] / 60) for v in (p[0], p[2], p[3], p[1])][::-1], .55); k.quad('bed', [p[0], p[2], p[3], p[1]], [(v[0] / 60, v[2] / 60) for v in (p[0], p[2], p[3], p[1])], .55)
    E = [[(*at(S[i], sg * (w / 2 + dd(i, 0, g))), yt(S[i])) for i in range(m + 1)] for g, sg in ((0, -1), (1, 1))]
    for i in range(m):
        q = [E[0][i], E[0][i + 1], E[1][i + 1], E[1][i]]; v = [(p[0], p[2] - .03, p[1]) for p in q]; v = v if P.area([(p[0], p[2]) for p in v]) < 0 else v[::-1]; k.quad('dust', v, [(p[0] / 16, p[2] / 16) for p in v], (.95, 1, 1, .95))
    if steps:
        c = round(abs(t[1] - f[1]) / 1.0); yaw = math.degrees(math.atan2(ux, uz))
        for i in range(c): s0 = L * (i + .5) / c; h = f[1] + (t[1] - f[1]) * (i + 1) / c; x, z = at(s0 + .15, 0); k.box('block', (x, h - 1.1, z), (w - 2.2, 2.2, L / c + .5), yaw, r.uniform(.88, 1.05))
    c = max(3, round(L / 11)); X = [-e0 + (L + 2 * e0) * i / c for i in range(c + 1)]
    for a, b in zip(X, X[1:]): k.hull([(*at(s, o)[:1], y, at(s, o)[1]) for s in (a, b) for o in (-w / 2, w / 2) for y in (yt(s) + (.5 if steps else 0), belly(s) + .8)])
    for sg in (-1, 1) if rail else (): posts_rope(k, [(*at(s, sg * (w / 2 - .6))[:1], yt(s) + (.3 if steps else 0), at(s, sg * (w / 2 - .6))[1]) for s in [1.2 + (L - 2.4) * i / 10 for i in range(11)]], sg, 9)
def ropebridge(n, f, t, w, sag=2.6):
    k = M('rope_' + n); L = math.hypot(t[0] - f[0], t[2] - f[2]); ux, uz = (t[0] - f[0]) / L, (t[2] - f[2]) / L; at = lambda s, o: (f[0] + ux * s - uz * o, f[2] + uz * s + ux * o); y = lambda s: f[1] + (t[1] - f[1]) * max(0, min(1, s / L)) - sag * 4 * max(0, min(1, s / L)) * (1 - max(0, min(1, s / L))); pt = lambda s, o, h=0.0: (at(s, o)[0], y(s) + h, at(s, o)[1]); m = round((L + 5) / 1.25)
    for i in range(m): s = -2.5 + (L + 5) * (i + .5) / m; j = R.uniform(-.25, .25); k.beam('trim', pt(s, -w / 2 + .5 + j), pt(s, w / 2 - .5 + j), 1.12, .32, R.uniform(.78, 1.08))
    q = 16; X = [-2.5 + (L + 5) * i / q for i in range(q + 1)]
    for o in (-w / 2 + 1.2, 0, w / 2 - 1.2): [k.beam('timber' if o == 0 else 'rope', pt(a, o, -.36), pt(b, o, -.36), .5, .42, .8) for a, b in zip(X, X[1:])]
    for sg in (-1, 1):
        o = sg * (w / 2 - .15)
        for e, hh in ((-1.6, f[1]), (L + 1.6, t[1])): p = at(e, o + sg * .5); k.beam('timber', (p[0], hh - 1.4, p[1]), (p[0], hh + 6.4, p[1]), 1.15, 1.15, .95, (1, 0, 0)); k.box('block', (p[0], hh + .3, p[1]), (2.6, 1.4, 2.6), math.degrees(math.atan2(ux, uz)), 1.0); solid_box(k, (p[0] - ux * .7, p[1] - uz * .7), (p[0] + ux * .7, p[1] + uz * .7), 1.4, hh - 1, hh + 6.4, hh - 1, hh + 6.4)
        rail = lambda s: (at(s, o + sg * .35)[0], y(s) + 3.5 + 1.7 * (2 * max(0, min(1, s / L)) - 1) ** 4, at(s, o + sg * .35)[1]); Z = [-1.6 + (L + 3.2) * i / 24 for i in range(25)]; [k.beam('rope', rail(a), rail(b), .30, .30, .95) for a, b in zip(Z, Z[1:])]; [(k.beam('rope', rail(s), pt(s, o - sg * .55, -.1), .14, .14, .85)) for s in Z[1:-1]]
        mid = lambda s: tuple((a + b) / 2 for a, b in zip(rail(s), pt(s, o))); [k.beam('rope', mid(a), mid(b), .18, .18, .85) for a, b in zip(Z[1:-1], Z[2:-1])]
        c = 8; W = [L * i / c for i in range(c + 1)]; [solid_box(k, at(a, o), at(b, o), .4, y(a) - .3, y(a) + 4.6, y(b) - .3, y(b) + 4.6) for a, b in zip(W, W[1:])]
    c = 9; W = [-2.5 + (L + 5) * i / c for i in range(c + 1)]; [solid_box(k, at(a, 0), at(b, 0), w - .6, y(a) - .8, y(a) + .16, y(b) - .8, y(b) + .16) for a, b in zip(W, W[1:])]
def jetty(n, f, t, w):
    k = M('jetty_' + n); L = math.hypot(t[0] - f[0], t[2] - f[2]); e = 3.0; ux, uz = (t[0] - f[0]) / L, (t[2] - f[2]) / L; at = lambda s, o: (f[0] + ux * s - uz * o, f[2] + uz * s + ux * o); y = lambda s: f[1] + (t[1] - f[1]) * max(0, min(1, s / L)); pt = lambda s, o, h=0.0: (at(s, o)[0], y(s) + h, at(s, o)[1]); m = round((L + 2 * e) / 1.3)
    for i in range(m): s = -e + (L + 2 * e) * (i + .5) / m; j = R.uniform(-.2, .3); k.beam('trim', pt(s, -w / 2 + j), pt(s, w / 2 + j), 1.2, .36, R.uniform(.78, 1.08))
    for o in (-w / 2 + 1, 0, w / 2 - 1): k.beam('timber', pt(-e, o, -.7), pt(L + e, o, -.7), .7, 1.0, .8)
    c = max(2, round(L / 13))
    for i in range(c + 1):
        s = 1.5 + (L - 3) * i / c
        for sg in (-1, 1): a = at(s, sg * (w / 2 + .1)); h = y(s) + 3.0; k.beam('timber', (a[0], -14, a[1]), (a[0], h, a[1]), 1.0, 1.0, .9, (1, 0, 0)); k.box('rope', (a[0], h - .5, a[1]), (1.25, .5, 1.25), 0, .9); solid_box(k, (a[0] - .5, a[1]), (a[0] + .5, a[1]), 1, -8, h, -8, h)
        k.beam('timber', pt(s, -w / 2 - .4, -1.5), pt(s, w / 2 + .4, -1.5), .75, .8, .85); a, b = at(s, -w / 2), at(s, w / 2); k.beam('timber', (a[0], -1.5, a[1]), (b[0], y(s) - 1.9, b[1]), .4, .5, .8)
        if i < c:
            s2 = 1.5 + (L - 3) * (i + 1) / c
            for sg in (-1, 1):
                a, b = pt(s, sg * (w / 2 + .1), 2.4), pt(s2, sg * (w / 2 + .1), 2.4); q = [tuple(p + (z - p) * j / 6 - (.7 * 4 * j / 6 * (1 - j / 6) if x == 1 else 0) for x, (p, z) in enumerate(zip(a, b))) for j in range(7)]; [k.beam('rope', p, z, .2, .2, .9) for p, z in zip(q, q[1:])]
    solid_box(k, at(-e, 0), at(L + e, 0), w, y(0) - 1, y(0) + .18, y(L) - 1, y(L) + .18)
def wsteps(n, x, z, dx, dz, y, w=9):
    """steps cut in rock from under water up to a rim"""
    l = math.hypot(dx, dz); stair(n, (x + dx / l * (y + 5) * 1.35, -5, z + dz / l * (y + 5) * 1.35), (x - dx / l * 1.0, y, z - dz / l * 1.0), w)
ONLY = sys.argv[1:] if __name__ == '__main__' else []
def build():
    for n, (y, Q) in P.MESA.items(): mesa(n, y, Q)
    streets()
    for n, (f, t, w) in P.STAIR.items(): stair(n, f, t, w)
    for n, (kd, f, t, w) in P.BRIDGE.items():
        if kd == 'arch': arch(n, f, t, w, dict(great=(.27,)).get(n, ()), steps=n == 'stairarch', down=dict(great=24, stairarch=26).get(n, 18))
        elif kd == 'rope': ropebridge(n, f, t, w, dict(hang=1.8).get(n, 3.0))
        else: jetty(n, f, t, w)
    q = P.MESA['isle'][1]; wsteps('isle_e', 283, 72, 1, 0, 10); wsteps('isle_w', 205, 100, -.8, .6, 10)
if __name__ == '__main__':
    build(); info = glb(D + '/exp/land.glb'); json.dump(info, open(D + '/exp/land.json', 'w')); g = {}
    for n, v in info.items(): a = g.setdefault(n.split('__')[0], [0, 0]); a[0] += v[6] if '__col' not in n else 0; a[1] += 1
    print('meshes', len(info), 'visible', sum(1 for n in info if '__col' not in n), 'triangles', sum(a[0] for a in g.values())); print(g)
