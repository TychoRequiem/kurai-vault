"""Finishing of every Sand model (2026-12-22): real window holes with depth, and no loose pieces."""
import math, random
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
UP = V((0, 0, 1)); RN = random.Random(7)
def hole(k, f, x0, x1, z0, z1, dep=1.0, deco=True): k.holes = getattr(k, 'holes', []); k.holes.append((f, x0, x1, z0, z1, dep, deco))
def lerp(a, b, t): return (a[0].lerp(b[0], t), tuple(p + (q - p) * t for p, q in zip(a[1], b[1])), a[2] + (b[2] - a[2]) * t, tuple(p + (q - p) * t for p, q in zip(a[3], b[3])))
def split(P, ax, c, keep):
    """cuts a convex polygon at one line: (inside, outside)"""
    I, O = [], []; n = len(P); s = [(q[3][ax] - c) * keep for q in P]
    for i in range(n):
        a, b, u, v = P[i], P[(i + 1) % n], s[i], s[(i + 1) % n]
        if u >= -1e-6: I.append(a)
        if u <= 1e-6: O.append(a)
        if (u > 1e-6 and v < -1e-6) or (u < -1e-6 and v > 1e-6): m = lerp(a, b, u / (u - v)); I.append(m); O.append(m)
    return I if len(I) > 2 and max(s) > 1e-6 else [], O if len(O) > 2 and min(s) < -1e-6 else []
def stitch(L, NV, cell=2.0, eps=.004):
    """gives neighbouring faces the corner points of the window cuts too, so no hairline cracks open when the clay is made uneven"""
    G = {}
    for p in NV.values(): G.setdefault(tuple(math.floor(c / cell) for c in p), []).append(p)
    out = []
    for P in L:
        pts = [V(q) for q in P[0]]; n = len(pts); A, B, C = [], [], []
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]; A.append(a); B.append(P[1][i]); C.append(P[2][i]); d = b - a; l2 = d.length_squared
            if l2 < 1e-6: continue
            lo = [math.floor((min(a[j], b[j]) - eps) / cell) for j in range(3)]; hi = [math.floor((max(a[j], b[j]) + eps) / cell) for j in range(3)]; H = {}
            for x in range(lo[0], hi[0] + 1):
                for y in range(lo[1], hi[1] + 1):
                    for z in range(lo[2], hi[2] + 1):
                        for p in G.get((x, y, z), ()):
                            t = (p - a).dot(d) / l2
                            if .0005 < t < .9995 and (a + d * t - p).length < eps and (p - a).length > .01 and (p - b).length > .01: H[round(t, 5)] = p
            u, w, cu, cw = P[1][i], P[1][(i + 1) % n], P[2][i], P[2][(i + 1) % n]
            for t in sorted(H): A.append(H[t].copy()); B.append(tuple(p + (q - p) * t for p, q in zip(u, w))); C.append(cu + (cw - cu) * t)
        out.append((A, B, C, *P[3:]))
    return out
def cut(k):
    """opens the walls behind the windows: side faces run back into the wall, dark room behind, lattice or half curtain"""
    H = getattr(k, 'holes', []); k.holes = []; n0 = 0; NV = {}
    if not H: return k
    mat = 'adobe'; L = [(P, sum((V(q) for q in P[0]), V()) / len(P[0])) for P in k.m.get(mat, [])]; L = [(P, c, max((V(q) - c).length for q in P[0])) for P, c in L]
    cl = [m for m in ('linen', 'cloth', 'ochre') if m in k.m]
    for f, x0, x1, z0, z1, dep, deco in H:
        new, add, hit = [], [], 0; mid = f((x0 + x1) / 2, 0, (z0 + z1) / 2); rad = math.hypot(x1 - x0, z1 - z0) / 2 + .9
        for E in L:
            P, c, r = E
            if (c - mid).length > r + rad: new.append(E); continue
            pts = [V(q) for q in P[0]]; nn = (pts[1] - pts[0]).cross(pts[2] - pts[0]); nn = nn if nn.length > 1e-9 or len(pts) < 4 else (pts[2] - pts[0]).cross(pts[3] - pts[0])
            if nn.length < 1e-9 or nn.normalized().dot(f.n) < .45: new.append(E); continue
            q = [(p, tuple(u), cc, ((p - f.p).dot(f.d), (p - f.p).dot(f.n), (p - f.p).z)) for p, u, cc in zip(pts, P[1], P[2])]; out = []
            for ax, c0, s in ((0, x0, 1), (0, x1, -1), (2, z0, 1), (2, z1, -1)):
                if q: q, o = split(q, ax, c0, s); out += [o] if o else []
            if not q or abs(sum(a[3][1] for a in q) / len(q)) > .8: new.append(E); continue
            hit += 1
            for o in out + [q]:
                for a in o: NV[tuple(round(x, 4) for x in a[0])] = a[0]
            for o in out: p = [a[0] for a in o]; m = sum(p, V()) / len(p); new.append(((p, [a[1] for a in o], [a[2] for a in o]), m, max((a - m).length for a in p)))
            for a, b in zip(q, q[1:] + q[:1]):
                for ax, c0, inn in ((0, x0, f.d), (0, x1, -f.d), (2, z0, UP), (2, z1, -UP)):
                    if abs(a[3][ax] - c0) < 1e-4 and abs(b[3][ax] - c0) < 1e-4 and (a[0] - b[0]).length > 1e-4:
                        g = [a[0], b[0], b[0] - f.n * (b[3][1] + dep), a[0] - f.n * (a[3][1] + dep)]; g = g if (g[1] - g[0]).cross(g[2] - g[0]).dot(inn) > 0 else [g[1], g[0], g[3], g[2]]; add.append((g, .62 if ax == 0 else .8 if inn.z > 0 else .4))
        o = -dep if hit else .1; n0 += not hit; L = new
        for g, c in add: k.quad(mat, g, [c, c, c * .6, c * .6]); P = k.m[mat].pop(); L.append((P, V(P[0][0]), 9))
        q = [f(x0 - .04, o + .01, z0 - .04), f(x1 + .04, o + .01, z0 - .04), f(x1 + .04, o + .01, z1 + .04), f(x0 - .04, o + .01, z1 + .04)]; k.quad('pane', q if (q[1] - q[0]).cross(q[2] - q[0]).dot(f.n) > 0 else q[::-1], [1, 1, .6, .6])
        if not (deco and hit): continue
        t = RN.random(); w, h, xm, zm = x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2
        if t < .3 and cl:
            m = RN.choice(cl); z = z1 - h * RN.uniform(.35, .7)
            for q, c in (([f(x0, -.30, z + .06), f(xm, -.38, z), f(xm, -.30, z1), f(x0, -.30, z1)], .85), ([f(xm, -.38, z), f(x1, -.30, z + .06), f(x1, -.30, z1), f(xm, -.30, z1)], .8)): k.quad(m, q if (q[1] - q[0]).cross(q[2] - q[0]).dot(f.n) > 0 else q[::-1], c)
        elif t < .8:
            k.box('timber', f(xm, -.42, zm), (w + .1, .13, .13), f.R, 0, .85, skip='xXY'); k.box('timber', f(xm, -.44, zm), (.13, .13, h + .1), f.R, 0, .8, skip='zZY')
    k.m[mat] = stitch([E[0] for E in L], NV)
    if n0: print('CUT', k.name, len(H), 'windows,', n0, 'without wall behind')
    return k
class Shell: pass
def shells(k, tag=0):
    ks, par = {}, []
    def fd(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    F = []
    for m, L in k.m.items():
        for n, P in enumerate(L):
            P = L[n] = ([V(q) for q in P[0]], *P[1:]); i = len(par); par.append(i); F.append(P)
            for q in P[0]:
                key = (round(q[0], 3), round(q[1], 3), round(q[2], 3)); j = ks.setdefault(key, i); a, b = fd(i), fd(j)
                if a != b: par[a] = b
    G = {}
    for i, P in enumerate(F): G.setdefault(fd(i), []).append(P)
    out = []
    for L in G.values():
        s = Shell(); s.P = L; s.v = [q.copy() for P in L for q in P[0]]; s.lo = [min(q[i] for q in s.v) for i in range(3)]; s.hi = [max(q[i] for q in s.v) for i in range(3)]; s.tag = tag; s.t = None; out.append(s)
    return out
def tree(s):
    if s.t is None:
        F, n = [], 0
        for P in s.P: F.append(tuple(range(n, n + len(P[0])))); n += len(P[0])
        s.t = BVHTree.FromPolygons(s.v, F)
    return s.t
def gap(a, b, lim):
    """shortest way from shell a to shell b"""
    best = None
    if tree(a).overlap(tree(b)): return 0, V()
    for x, y, sg in ((a, b, 1), (b, a, -1)):
        for q in {tuple(round(c, 2) for c in q) for q in x.v}:
            if any(q[i] < y.lo[i] - lim or q[i] > y.hi[i] + lim for i in range(3)): continue
            r = tree(y).find_nearest(V(q), lim)
            if r[0] is not None and (best is None or r[3] < best[0]): best = (r[3], (r[0] - V(q)) * sg)
    return best or (99, V())
def seat(k, extra=None, eps=.03, lim=1.6):
    """moves every loose group against the body it belongs to"""
    S = shells(k) + (shells(extra, 1) if extra else []); n = len(S); par = list(range(n))
    def fd(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    big = max(range(n), key=lambda i: sum((S[i].hi[j] - S[i].lo[j]) for j in range(3))); od = sorted(range(n), key=lambda i: S[i].lo[0]); act = []
    for i in od:
        act = [j for j in act if S[j].hi[0] >= S[i].lo[0] - eps]
        for j in act:
            if fd(i) != fd(j) and all(S[i].lo[q] <= S[j].hi[q] + eps and S[j].lo[q] <= S[i].hi[q] + eps for q in (1, 2)) and gap(S[i], S[j], eps)[0] < eps: par[fd(i)] = fd(j)
        act.append(i)
    root = {fd(i) for i in range(n) if i == big or S[i].tag or S[i].lo[2] < .12}; C = {}; mv = 0; far = []
    for i in range(n):
        if fd(i) not in root: C.setdefault(fd(i), []).append(i)
    base = [i for i in range(n) if fd(i) in root]
    todo = sorted(C.values(), key=lambda g: min(S[i].lo[2] for i in g))
    for _ in range(3):
        rest = []
        for g in todo:
            best = (99, V())
            for i in g:
                for j in base:
                    m = min(lim, best[0])
                    if all(S[i].lo[q] <= S[j].hi[q] + m and S[j].lo[q] <= S[i].hi[q] + m for q in range(3)): r = gap(S[i], S[j], m); best = r if r[0] < best[0] else best
            if best[0] >= 99: rest.append(g); continue
            if best[0] > .001:
                d = best[1] * (1 + .1 / best[0])
                for i in g:
                    for P in S[i].P: P[0][:] = [q + d for q in P[0]]
                    S[i].v = [q + d for q in S[i].v]; S[i].lo = [a + b for a, b in zip(S[i].lo, d)]; S[i].hi = [a + b for a, b in zip(S[i].hi, d)]; S[i].t = None
                mv += 1; far.append(round(best[0], 2))
            base += g
        if not rest or len(rest) == len(todo): todo = rest; break
        todo = rest
    print('SEAT', k.name, 'shells', n, 'moved', mv, 'by', sorted(far, reverse=True)[:6], 'left loose', [[round(sum(S[i].lo[q] for i in g) / len(g), 1) for q in range(3)] for g in todo][:6]); return k
