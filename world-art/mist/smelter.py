"""Mist smelter: furnace (+ember bed), box bellows, tool rack. Own design. 1 unit = 1 stud, floor z=0, mouth faces -Y.
tools\\heavy.ps1 blender world-art\\mist\\smelter.py <log> <size furnace> <size props> <samples> <mode: draft|final>
-> world-art/mist/smelter/{furnace,props}_{color,normal,roughness}.png, *.glb, view_*.jpg, info.json"""
import bpy, bmesh, math, random, sys, os, json
from math import sin, cos, pi, hypot, atan2
from mathutils import Vector as V, Matrix, noise as mn
W = os.path.dirname(os.path.abspath(__file__)); O = W + '/smelter/'; os.makedirs(O, exist_ok=True)
a = sys.argv[sys.argv.index('--') + 1:]; SZ = {'furnace': int(a[0]), 'props': int(a[1])}; SPP = int(a[2]); MODE = a[3]
ONLY = a[4].split(',') if len(a) > 4 else None
random.seed(11); U = random.uniform
def lerp(a, b, t): return a + (b - a) * t
def ss(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def pw(P, x):
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        if x <= x1: return lerp(y0, y1, ss(0, 1, max(0, (x - x0) / (x1 - x0)))) if x > x0 else y0
    return P[-1][1]

class Geo:
    """verts, faces with material, per-face uv (None = smart project later), per-vertex tint and local coordinate"""
    def __init__(s, name): s.name = name; s.v = []; s.t = []; s.p = []; s.f = []; s.parts = []
    def add(s, vs, fs, mat, tint=None, loc=None, uv=None, k=1.0):
        b = len(s.v); tint = U(0, 1) if tint is None else tint; o = V((U(-40, 40), U(-40, 40), U(-40, 40)))
        s.v += [V(q) for q in vs]; s.t += [tint] * len(vs); s.p += [(V(q) + o) for q in (loc or vs)]
        f0 = len(s.f); s.f += [([b + i for i in f], mat, None if uv is None else uv[j]) for j, f in enumerate(fs)]
        s.parts.append((f0, len(s.f), k)); return s
    def tris(s): return sum(len(f[0]) - 2 for f in s.f)

# ---------------------------------------------------------------- shapes
def hexa(g, mat, C, bev=.09, jit=.03, tint=None, skip='', k=1.0, grain=None):
    """bevelled block from 8 corners (x fastest, then y, then z); jitter makes it hand-cut; 44 triangles"""
    C = [V(c) for c in C]; L = [(C[1] - C[0]).length, (C[2] - C[0]).length, (C[4] - C[0]).length]
    def P(q):
        x, y, z = [(t + 1) / 2 for t in q]
        return ((C[0] * (1 - x) + C[1] * x) * (1 - y) + (C[2] * (1 - x) + C[3] * x) * y) * (1 - z) + ((C[4] * (1 - x) + C[5] * x) * (1 - y) + (C[6] * (1 - x) + C[7] * x) * y) * z
    b = [min(.45, 2 * bev / max(l, 1e-3)) for l in L]; ids = {}; vs = []; lc = []; jo = {}
    ax = max(range(3), key=lambda i: L[i]) if grain is None else grain
    def vid(q, c):
        key = (tuple(round(t, 4) for t in q))
        if key not in ids:
            j = jo.setdefault(c, V((U(-1, 1), U(-1, 1), U(-1, 1))) * jit); ids[key] = len(vs); p = P(q) + j + V((U(-1, 1), U(-1, 1), U(-1, 1))) * jit * .3; vs.append(p)
            l = [q[i] * L[i] / 2 for i in range(3)]; lc.append((l[ax], l[(ax + 1) % 3], l[(ax + 2) % 3]))
        return ids[key]
    fs = []; nm = 'xyz'
    def ins(c, i):  # vertex on face i of corner c
        q = [c[j] * (1 if j == i else 1 - b[j]) for j in range(3)]; return vid(q, c)
    def add(ix, n):
        A, B, D = [V(ids_q[i]) for i in ix[:3]]; fs.append(ix if (B - A).cross(D - A).dot(V(n)) > 0 else ix[::-1])
    S = (-1, 1); todo = []
    for i in range(3):
        j, l = (i + 1) % 3, (i + 2) % 3
        for s in S:
            if (nm[i] if s < 0 else nm[i].upper()) in skip: continue
            ring = []
            for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                c = [0] * 3; c[i], c[j], c[l] = s, x, y; ring.append(ins(tuple(c), i))
            n = [0] * 3; n[i] = s; todo.append((ring, n))
        for x in S:
            for y in S:
                if (nm[j] if x < 0 else nm[j].upper()) in skip or (nm[l] if y < 0 else nm[l].upper()) in skip: continue
                q = []
                for s, m in ((-1, j), (1, j), (1, l), (-1, l)):
                    c = [0] * 3; c[i], c[j], c[l] = s, x, y; q.append(ins(tuple(c), m))
                n = [0] * 3; n[j], n[l] = x, y; todo.append((q, n))
    for x in S:
        for y in S:
            for z in S:
                if any((nm[i] if c < 0 else nm[i].upper()) in skip for i, c in enumerate((x, y, z))): continue
                todo.append(([ins((x, y, z), i) for i in range(3)], (x, y, z)))
    ids_q = {v: k_ for k_, v in ids.items()}
    for r, n in todo: add(r, n)
    return g.add(vs, fs, mat, tint, lc, k=k)
def box(g, mat, c, d, rot=(0, 0, 0), bev=.05, jit=.015, tint=None, skip='', k=1.0, grain=None):
    R = Matrix.Rotation(math.radians(rot[2]), 3, 'Z') @ Matrix.Rotation(math.radians(rot[1]), 3, 'Y') @ Matrix.Rotation(math.radians(rot[0]), 3, 'X') if not isinstance(rot, Matrix) else rot
    return hexa(g, mat, [V(c) + R @ V((x * d[0] / 2, y * d[1] / 2, z * d[2] / 2)) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)], bev, jit, tint, skip, k, grain)
def beam(g, mat, p, q, w, h=None, bev=.03, jit=.01, up=(0, 0, 1), tint=None):
    p, q = V(p), V(q); z = (q - p).normalized(); u = V(up); x = u.cross(z)
    if x.length < .1: x = V((1, 0, 0)).cross(z)
    x.normalize(); y = z.cross(x); return box(g, mat, (p + q) / 2, (w, h or w, (q - p).length), Matrix((x, y, z)).transposed(), bev, jit, tint)
def tube(g, mat, pts, rad, n=6, cap=True, tint=None, k=1.0, flat=None, closed=False, cuts=4.0):
    """swept tube with its own strip uv"""
    pts = [V(p) for p in pts]; m = len(pts); R = rad if isinstance(rad, (list, tuple)) else [rad] * m
    T = [(pts[(i + 1) % m] - pts[i - 1]).normalized() if closed else (pts[min(i + 1, m - 1)] - pts[max(i - 1, 0)]).normalized() for i in range(m)]
    x = V((0, 0, 1)) if abs(T[0].z) < .8 else V((1, 0, 0)); vs = []; lc = []; Ls = [0]
    for i in range(1, m + (1 if closed else 0)): Ls.append(Ls[-1] + (pts[i % m] - pts[i - 1]).length)
    for i in range(m):
        x = (x - T[i] * x.dot(T[i])).normalized(); y = T[i].cross(x)
        for j in range(n):
            t = 2 * pi * (j + .5) / n; e = x * cos(t) * (flat or 1) + y * sin(t); vs.append(pts[i] + e * R[i]); lc.append((Ls[i], cos(t) * R[i], sin(t) * R[i]))
    fs = []; uv = []; per = 2 * pi * max(R)
    for i in range(m if closed else m - 1):
        for j in range(n):
            j2 = (j + 1) % n; i2 = (i + 1) % m; fs.append([i * n + j, i * n + j2, i2 * n + j2, i2 * n + j])
            seg = int(Ls[i] / cuts); y0 = Ls[i] - seg * cuts; y1 = Ls[i + 1] - seg * cuts; ox = seg * (per + .3)
            uv.append([(ox + j / n * per, y0), (ox + (j + 1) / n * per, y0), (ox + (j + 1) / n * per, y1), (ox + j / n * per, y1)])
    if cap and not closed:
        for e, r in ((0, True), (m - 1, False)):
            f = [e * n + j for j in range(n)]; f = f[::-1] if r else f; fs.append(f); c = [(cos(2 * pi * j / n) * R[e] - per - 1 - e * 2 * max(R) - e, sin(2 * pi * j / n) * R[e]) for j in range(n)]; uv.append(c)
    return g.add(vs, fs, mat, tint, lc, uv, k)
ICO = None
def ico():
    global ICO
    if not ICO: bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); ICO = ([v.co.copy() for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces]); bm.free()
    return ICO
def lump(g, mat, c, r, sq=(1, 1, .7), jit=.28, tint=None, k=.8):
    vs, fs = ico(); R = Matrix.Rotation(U(0, 6), 3, V((U(-1, 1), U(-1, 1), U(-1, 1))).normalized()); q = [R @ v for v in vs]
    return g.add([V(c) + V((v.x * sq[0], v.y * sq[1], v.z * sq[2])) * r * (1 + U(-jit, jit)) for v in q], fs, mat, tint, k=k)
def rivet(g, mat, c, n, r=.075, h=.05, m=6, tint=.5):
    c, n = V(c), V(n).normalized(); x = n.orthogonal().normalized(); y = n.cross(x); vs = []
    for rr, hh in ((r, -.02), (r * .62, h)): vs += [c + (x * cos(2 * pi * j / m) + y * sin(2 * pi * j / m)) * rr + n * hh for j in range(m)]
    fs = [[j, (j + 1) % m, m + (j + 1) % m, m + j] for j in range(m)] + [[m + j for j in range(m)]]; return g.add(vs, fs, mat, tint, k=1.3)

# ---------------------------------------------------------------- the round, slightly crooked body
PROF = [(0, 3.02), (1.2, 2.96), (2.8, 2.84), (4.4, 2.62), (5.2, 2.46), (5.8, 2.06), (6.35, 1.52), (6.9, 1.27), (8.2, 1.10), (9.6, .98)]
def Rad(t, z):
    r = PROF[-1][1]
    for (z0, r0), (z1, r1) in zip(PROF, PROF[1:]):
        if z <= z1: r = lerp(r0, r1, max(0, (z - z0) / (z1 - z0))); break
    w = 1 - .45 * ss(5, 7, z); return r * (1 + w * (.030 * cos(2 * t + .7) + .022 * cos(3 * t - 1.1 + z * .35) + .012 * sin(5 * t + z)))
def Cen(z): return V((.10 * sin(z * .55) + .012 * z, .025 * z + .04 * sin(z * .8), 0))
def S(t, z, off=0): r = Rad(t, z) + off; return Cen(z) + V((cos(t) * r, sin(t) * r, z))
def SN(t, z, off=0):   # offset along the real slope of the wall
    d = (Rad(t, z + .1) - Rad(t, z - .1)) / .2; return S(t, z) + V((cos(t), sin(t), -d)).normalized() * off
FR = -pi / 2
def xf(t): return ((t - FR + pi) % (2 * pi) - pi)   # angle from the front

def rubble(g, z0, z1, rr, hh, Rm, asp=1.3, gap=.05, chai=.2, keep=None, hole=None, bev=.13, tries=4000, mat='stone', slope=0):
    """power-diagram stones on the unrolled wall: no courses, every stone its own outline"""
    P = []; Lx = 2 * pi * Rm
    for _ in range(tries):
        z = U(z0, z1); k = ss(z0, z1, z); r = U(*rr) * (1.12 - .24 * k); x = U(0, Lx); zz = z * asp
        if all(hypot((x - q[0] + Lx / 2) % Lx - Lx / 2, zz - q[1]) > .86 * (r + q[2]) for q in P): P.append((x, zz, r))
    n = 0
    for i, (x, z, r) in enumerate(P):
        poly = [(-3, z0 * asp - z), (3, z0 * asp - z), (3, z1 * asp - z), (-3, z1 * asp - z)]
        for j, (x2, z2, r2) in enumerate(P):
            if i == j: continue
            dx = (x2 - x + Lx / 2) % Lx - Lx / 2; dz = z2 - z; d = hypot(dx, dz)
            if d > 4: continue
            m = (d * d + r * r - r2 * r2) / (2 * d) - gap; nx, nz = dx / d, dz / d; out = []
            for a_, b_ in zip(poly, poly[1:] + poly[:1]):
                da, db = a_[0] * nx + a_[1] * nz - m, b_[0] * nx + b_[1] * nz - m
                if da <= 0: out.append(a_)
                if (da < 0) != (db < 0) and abs(da - db) > 1e-9: t = da / (da - db); out.append((lerp(a_[0], b_[0], t), lerp(a_[1], b_[1], t)))
            poly = out
            if not poly: break
        q = []
        for p in poly:
            if not q or hypot(p[0] - q[-1][0], p[1] - q[-1][1]) > .13: q.append(p)
        if len(q) > 1 and hypot(q[0][0] - q[-1][0], q[0][1] - q[-1][1]) < .13: q.pop()
        if len(q) < 3: continue
        q = [(p[0], p[1] / asp) for p in q]; zc = z / asp
        A = sum(a_[0] * b_[1] - b_[0] * a_[1] for a_, b_ in zip(q, q[1:] + q[:1])) / 2
        if A < .05: continue
        if hole:
            tx = xf(x / Rm) * Rm
            if hole(tx, zc, 1): continue
            q = [hole(tx + p[0], zc + p[1], 0) for p in q]; q = [(p[0] - tx, p[1] - zc) for p in q]
        if keep and not keep(xf(x / Rm), zc): continue
        if chai:
            c2 = []
            for a_, b_ in zip(q, q[1:] + q[:1]):
                L = hypot(a_[0] - b_[0], a_[1] - b_[1])
                if L < .3: c2.append((lerp(a_[0], b_[0], .5), lerp(a_[1], b_[1], .5)))
                else: c2 += [(lerp(a_[0], b_[0], chai), lerp(a_[1], b_[1], chai)), (lerp(b_[0], a_[0], chai), lerp(b_[1], a_[1], chai))]
            q = c2
        cx, cz = sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q); h = U(*hh); tx_, tz_ = U(-.09, .09), U(-.10, .06); m = len(q); vs = []; uv0 = []
        q = [(p[0] + U(-.02, .02), p[1] + U(-.02, .02)) for p in q]
        for off, ins in ((-.07, 0), (h * .60, .015), (h, bev)):
            for p in q:
                dx, dz = cx - p[0], cz - p[1]; d = hypot(dx, dz) or 1; k = min(.6, ins * U(.8, 1.25) / d); u, w = p[0] + dx * k, p[1] + dz * k
                o = off if off < 0 else max(.03, off + (u - cx) * tx_ + (w - cz) * tz_ + U(-.018, .018)); vs.append((SN if slope else S)((x + u) / Rm, zc + w, o)); e = {0: h * .9 + .1, 1: .08, 2: -bev}[len(uv0) // m]; uv0.append((p[0] - dx / d * e, p[1] - dz / d * e))
        vs.append((SN if slope else S)((x + cx) / Rm, zc + cz, h + .035)); uv0.append((cx, cz)); fs = []
        for a_ in range(2):
            for j in range(m): fs.append([a_ * m + j, a_ * m + (j + 1) % m, a_ * m + m + (j + 1) % m, a_ * m + m + j])
        for j in range(m): fs.append([2 * m + j, 2 * m + (j + 1) % m, 3 * m])
        g.add(vs, fs, mat, None, None, [[uv0[i] for i in f] for f in fs]); n += 1
    return n
def skin(g, mat, nt, zs, off, k=1.0, holes=None, tint=.5, pieces=4, t0=0, flip=False):
    """clay skin over the body; zs(t) -> list of heights, off(t,i) -> offset"""
    cols = [t0 + 2 * pi * i / nt for i in range(nt + 1)]; per = nt // pieces
    for p in range(pieces):
        vs = []; uv = []; idx = cols[p * per:(p + 1) * per + 1]; Z = len(zs(0)); tm = idx[len(idx) // 2]
        for t in idx:
            v = 0; pr = None
            for i, z in enumerate(zs(t)):
                q = S(t, z, off(t, i)); v += (q - pr).length if pr else 0; pr = q; vs.append(q); r = Rad(t, z) + off(t, i); uv.append(((t - tm) * r, v))
        fs = []
        for a_ in range(len(idx) - 1):
            for i in range(Z - 1):
                f = [a_ * Z + i, (a_ + 1) * Z + i, (a_ + 1) * Z + i + 1, a_ * Z + i + 1]; c = sum((vs[j] for j in f), V()) / 4
                if holes and holes(c): continue
                fs.append(f[::-1] if flip else f)
        o = V((3., 5., 7.)); g.add(vs, fs, mat, tint, None, [[uv[i] for i in f] for f in fs], k)
        for i in range(len(vs)): g.p[-1 - i] = g.v[-1 - i] + o
def band(g, z, h, off, th=.10, nt=32, riv=8, tilt=.0, r0=0):
    for p in range(4):
        vs = []; uv = []; prof = [(-h / 2, off - .12), (-h / 2, off + th), (h / 2, off + th), (h / 2, off - .12)]; L = [0, .2, .2 + h, .4 + h]; n = nt // 4
        for i in range(n + 1):
            t = r0 + 2 * pi * (p * n + i) / nt; zz = z + tilt * cos(t)
            for (dz, o), l in zip(prof, L): r = Rad(t, zz) + o; vs.append(S(t, zz + dz, o + .015 * sin(7 * t))); uv.append((l, i * 2 * pi / nt * r))
        fs = [[i * 4 + j, (i + 1) * 4 + j, (i + 1) * 4 + j + 1, i * 4 + j + 1] for i in range(n) for j in range(3)]; g.add(vs, fs, 'iron', .5, None, [[uv[i] for i in f] for f in fs])
    for i in range(riv): t = r0 + 2 * pi * (i + .5) / riv; zz = z + tilt * cos(t); p = S(t, zz, off + th); rivet(g, 'iron', p, V((cos(t), sin(t), .05)), .085, .06)
    # overlap and wedge
    t = r0 + .02; p = S(t, z, off + th + .05); R = Matrix.Rotation(t, 3, 'Z'); box(g, 'iron', p, (.12, .62, h * 1.02), R, .03, .008, .3, 'x'); box(g, 'iron', p + R @ V((.12, .05, 0)), (.2, .13, h * 1.5), R, .03, .01, .6)

# ---------------------------------------------------------------- furnace
def furnace():
    g = Geo('furnace'); SILL, SPR, AR = 1.6, 2.55, 1.0
    def hole(x, z, centre):
        if centre: return abs(x) < 1.42 and 1.15 < z < 4.15 or abs(x) < .62 and z < 1.3
        if abs(x) < 1.22 and 1.3 < z < 4.3:   # push the outline back under the frame
            dx = 1.22 - abs(x); up = 4.3 - z; dn = z - 1.3; m = min(dx, up, dn)
            if m == dx: return (math.copysign(1.22, x), z)
            return (x, 4.3 if m == up else 1.3)
        if abs(x) < .42 and z <= 1.3: return (math.copysign(.42, x), z)
        return (x, z)
    n1 = rubble(g, .62, 4.86, (.36, .86), (.19, .38), 2.8, hole=hole, bev=.14)
    skin(g, 'mortar', 32, lambda t: [.0, .9, 1.7, 2.6, 3.5, 4.4, 5.2], lambda t, i: .02 + .03 * sin(9 * t + i * 2), .55, lambda c: c.y < 0 and abs(c.x) < 1.15 and 1.3 < c.z < 4.0 or c.y < 0 and abs(c.x) < .35 and c.z < 1.2)
    # footing: big flat stones, each its own height and depth
    t = FR + .30; ends = FR + 2 * pi - .30
    while t < ends - .12:
        w = min(U(.42, .68), ends - t); w = ends - t if ends - t - w < .3 else w; r0 = 2.75; r1 = U(3.35, 3.62); h = U(.55, .86); g0 = .014; q = []
        for z in (0, 1):
            for r in (r0, r1 - .12 * z):
                for e in (t + g0, t + w - g0): c = Rad(e, 0) / 3.02; q.append((cos(e) * r * c * (1.0 if r == r0 else 1 / cos(w / 2) ** .5), sin(e) * r * c, -.12 if z == 0 else h + (.06 if r == r0 else 0)))
        q = [q[1], q[0], q[3], q[2], q[5], q[4], q[7], q[6]]; hexa(g, 'stone', q, .13, .045, skip='zy'); t += w
    # mouth: jambs, sill, wedge stones, lintel
    for s in (-1, 1):
        z = 1.42
        for i, h in enumerate((.62, .56) if s < 0 else (.48, .70)):
            w = U(.52, .66); x0, x1 = 1.0 + U(-.02, .03), 1.0 + w; y0 = -3.18 - U(0, .12); box(g, 'stone', (s * (x0 + x1) / 2, (y0 - 1.95) / 2, z + h / 2), (x1 - x0, -1.95 - y0, h - .03), (U(-1, 1), U(-2, 2), U(-3, 3)), .10, .035, skip='Y'); z += h
    hexa(g, 'stone', [(-1.72, -3.62, 1.20), (1.60, -3.56, 1.18), (-1.70, -2.1, 1.20), (1.62, -2.1, 1.20), (-1.68, -3.56, 1.60), (1.58, -3.50, 1.57), (-1.70, -2.1, 1.62), (1.60, -2.1, 1.62)], .11, .03, .35, 'Y')
    N = 7; A = [pi * i / N for i in range(N + 1)]; A = [a_ + (U(-.05, .05) if 0 < i < N else 0) for i, a_ in enumerate(A)]
    for i in range(N):
        a0, a1 = A[i] + .02, A[i + 1] - .02; r1 = 1.50 + U(-.04, .06) + (.10 if i == 3 else 0); y0 = -3.16 - U(0, .10) - (.10 if i == 3 else 0); q = []
        for r in (1.0, r1):
            for y in (y0, -2.1):
                for e in (a1, a0): q.append((cos(e) * r, y, 2.62 + sin(e) * r * 1.0))
        hexa(g, 'stone', [q[0], q[1], q[2], q[3], q[4], q[5], q[6], q[7]], .08, .02, skip='Y')
    hexa(g, 'stone', [(-1.98, -3.62, 4.02), (2.06, -3.55, 4.10), (-1.9, -2.15, 4.02), (1.95, -2.15, 4.10), (-1.90, -3.50, 4.58), (1.92, -3.44, 4.68), (-1.9, -2.15, 4.66), (1.90, -2.15, 4.72)], .13, .035, .62, 'Y')
    for s in (-1, 1): hexa(g, 'stone', [(s * 1.62 - .2, -3.22, 3.52), (s * 1.62 + .2, -3.22, 3.52), (s * 1.62 - .26, -1.9, 3.5), (s * 1.62 + .26, -1.9, 3.5), (s * 1.66 - .26, -3.40, 4.06), (s * 1.66 + .26, -3.40, 4.10), (s * 1.66 - .26, -1.9, 4.06), (s * 1.66 + .26, -1.9, 4.10)], .08, .03, skip='Y')
    # clay between the arch and the lintel
    A = [pi * i / 8 for i in range(9)]; vs = [(cos(q) * 1.38, -2.97, 2.62 + sin(q) * 1.38) for q in A] + [(cos(q) * 1.9, -2.92, 4.12 if 0 < i < 8 else 3.3) for i, q in enumerate(A)]
    g.add(vs, [[i, 9 + i, 10 + i, 1 + i] for i in range(8)], 'mortar', .6, None, [[(vs[k][0], vs[k][2]) for k in (i, 9 + i, 10 + i, 1 + i)] for i in range(8)])
    # hollow: arched throat that widens into the hearth
    pr = [(-.97, 1.63)] + [(-.97, 2.6)] + [(cos(pi - pi * i / 6) * .97, 2.6 + sin(pi * i / 6) * .98) for i in range(1, 6)] + [(.97, 2.6), (.97, 1.63)]
    st = [(-2.98, 1, 0), (-2.1, 1.0, 0), (-1.6, 1.42, .0), (-.5, 1.75, .1), (.7, 1.6, .1), (1.5, .9, .3)]; vs = []; uv = []; m = len(pr); Ls = 0; per = [0]
    for i in range(1, m): per.append(per[-1] + hypot(pr[i][0] - pr[i - 1][0], pr[i][1] - pr[i - 1][1]))
    for i, (y, k, dz) in enumerate(st):
        for j, (x, z) in enumerate(pr): vs.append((x * k, y, 1.63 + (z - 1.63) * (1 + (k - 1) * .5) + (dz if j in (0, m - 1) else 0))); uv.append((per[j], y))
    fs = [[i * m + j, i * m + j + 1, i * m + m + j + 1, i * m + m + j] for i in range(len(st) - 1) for j in range(m - 1)]; fs += [[i * m, i * m + m, i * m + 2 * m - 1, i * m + m - 1] for i in range(len(st) - 1)]
    b = (len(st) - 1) * m; fs.append([b + j for j in range(m)]); u2 = [[uv[i] for i in f] for f in fs[:(len(st) - 1) * (m - 1)]] + [[(vs[i][0] + 9, vs[i][1]) for i in f] for f in fs[(len(st) - 1) * (m - 1):-1]] + [[(vs[i][0] + 14, vs[i][2]) for i in fs[-1]]]
    cen = V((0, -.6, 2.4)); fs2 = []; u3 = []
    for f, q in zip(fs, u2):
        p = [V(vs[i]) for i in f]; n = (p[1] - p[0]).cross(p[2] - p[0]); c = sum(p, V()) / len(p); inn = V((0, c.y, 2.4)) - c if f is not fs[-1] else V((0, -1, 0)); ok = n.dot(inn) > 0; fs2.append(f if ok else f[::-1]); u3.append(q if ok else q[::-1])
    g.add(vs, fs2, 'hearth', .5, None, u3, .7)
    # charcoal between the embers
    for i in range(8): lump(g, 'coal', (U(-.95, .95), U(-2.35, -.4), 1.72 + U(0, .18)), U(.16, .27), jit=.25, k=.6)
    # clay shoulder with a wavy, thick lower edge
    def low(t): return 4.36 + .13 * sin(3 * t + .6) + .13 * sin(7 * t + 2) + .07 * sin(13 * t) + .42 * ss(1.0, .75, abs(xf(t)))
    def zs(t): z = low(t); return [z + .06, z, z + .10, 5.12, 5.62, 6.05, 6.45, 6.80, 7.05 + .07 * sin(5 * t), 7.06 + .07 * sin(5 * t)]
    def off(t, i): return [.0, .27, .39, .34, .31, .28, .26, .25, .19, .0][i] + .03 * sin(4 * t + i * 1.3) + .022 * sin(9 * t - i)
    skin(g, 'clay', 32, zs, off, 1.0, tint=.5, t0=.1)
    # places where the clay has come off
    n2 = rubble(g, 5.2, 6.75, (.30, .5), (.30, .37), 2.0, slope=1, gap=.05, keep=lambda x, z: hypot((x - .75) * 2.0, (z - 5.75) * 1.3) < .85 or hypot((x + 2.0) * 2, (z - 5.8) * 1.2) < .6, bev=.14)
    # chimney
    n3 = rubble(g, 6.95, 9.22, (.36, .52), (.13, .22), 1.15, asp=1.25, gap=.035, chai=0, bev=.09)
    skin(g, 'mortar', 16, lambda t: [6.9, 8.0, 9.3], lambda t, i: 0, .6)
    t = .35; i = 0
    while t < .35 + 2 * pi - .05:
        w = min(U(.50, 1.0), .35 + 2 * pi - t); w = .35 + 2 * pi - t if .35 + 2 * pi - t - w < .35 else w; h = (.40, .34, .44, .20, .30, .38, .46, .36, .27)[i % 9]; q = []; c = Cen(9.4)
        for z in (9.12, 9.12 + h):
            for r in (1.27 + U(-.03, .05) - (.07 if z > 9.2 else 0), .72):
                for e in (t + .012, t + w - .012): q.append((c.x + cos(e) * r / (cos(w / 2) ** .5 if r > 1 else 1), c.y + sin(e) * r, z + (U(-.09, .07) if z > 9.2 else U(-.02, .02))))
        hexa(g, 'stone', q, .09, .03, skip='z'); t += w; i += 1
    c = Cen(9.4); vs = [(c.x + cos(2 * pi * j / 12) * r, c.y + sin(2 * pi * j / 12) * r, z) for r, z in ((.80, 9.5), (.74, 8.3)) for j in range(12)]; g.add(vs, [[j, 12 + j, 12 + (j + 1) % 12, (j + 1) % 12] for j in range(12)] + [[12 + j for j in range(12)]], 'coal', .2, k=.5)
    # iron
    band(g, 4.98, .32, .37, .09, 32, 10, .05, FR + .85); band(g, 8.02, .24, .20, .08, 16, 6, -.04, FR + .6)
    # door: iron grate on two hinges, standing open
    hx = V((-1.52, -3.34, 0)); ph = math.radians(143); ex = V((cos(ph), -sin(ph), 0)); ny = V((-ex.y, ex.x, 0)); D = lambda u, z, o=0: hx + ex * u + ny * o + V((0, 0, z)); w = 1.98; z0 = 1.68; zs_ = 2.62; r = w / 2 - .08; uc = .14 + w / 2
    path = [D(uc - r, z0), D(uc - r, zs_)] + [D(uc - cos(pi * j / 8) * r, zs_ + sin(pi * j / 8) * r) for j in range(1, 8)] + [D(uc + r, zs_), D(uc + r, z0)]; tube(g, 'iron', path, .085, 4, tint=.4); beam(g, 'iron', D(uc - r - .06, z0), D(uc + r + .06, z0), .16, .13, .025, .006, ny)
    for j in range(1, 6): u = uc - r + 2 * r * j / 6; top = zs_ + math.sqrt(max(0, r * r - (u - uc) ** 2)); beam(g, 'iron', D(u, z0), D(u, top), .10, .07, .015, .008, ny)
    for z in (2.0, 2.92):
        beam(g, 'iron', D(-.02, z, .07), D(uc + r * (.96 if z < 2.5 else .9), z, .07), .19, .05, .015, .006, ny)
        for u in (uc - r * .66, uc, uc + r * .66): rivet(g, 'iron', D(u, z, .095), ny, .06, .05)
        q = D(-.02, z); tube(g, 'iron', [q - V((0, 0, .17)), q + V((0, 0, .17))], .085, 6); box(g, 'iron', (-1.42, -3.16, z), (.16, .34, .2), (0, 0, 0), .03, .006)
    q = D(uc + r * .72, 2.45, .06); tube(g, 'iron', [q + V((0, 0, .16 * cos(2 * pi * j / 8))) + ex * .13 * sin(2 * pi * j / 8) + ny * .05 for j in range(8)], .028, 4, closed=True)
    # tap hole, gutter and trough
    for s in (-1, 1): hexa(g, 'stone', [(s * .56 - .22, -3.34, -.05), (s * .56 + .22, -3.34, -.05), (s * .56 - .22, -2.3, -.05), (s * .56 + .22, -2.3, -.05), (s * .56 - .22, -3.26, .86), (s * .56 + .22, -3.26, .9), (s * .56 - .22, -2.3, .9), (s * .56 + .22, -2.3, .9)], .08, .03, skip='Yz')
    hexa(g, 'stone', [(-.86, -3.40, .84), (.84, -3.40, .86), (-.86, -2.3, .84), (.84, -2.3, .84), (-.84, -3.34, 1.22), (.82, -3.34, 1.20), (-.84, -2.3, 1.2), (.82, -2.3, 1.2)], .09, .03, .8, 'Y')
    g.add([(-.36, -3.3, .3), (.36, -3.3, .3), (.36, -3.3, .88), (-.36, -3.3, .88), (-.3, -2.5, .42), (.3, -2.5, .42), (.3, -2.5, .84), (-.3, -2.5, .84)], [[4, 5, 6, 7], [0, 1, 5, 4], [0, 4, 7, 3], [1, 2, 6, 5]], 'hearth', .2, k=.6)
    ang = math.radians(9); X = V((cos(ang), sin(ang), 0)); Y = V((sin(ang), -cos(ang), 0)); G = lambda x, y, z: V((0, -3.05, 0)) + X * x + Y * y + V((0, 0, z))
    for s in (-1, 1):
        y = .12
        for L in ((.74, .62) if s < 0 else (.55, .82)):
            z1, z2 = .62 - .17 * y, .62 - .17 * (y + L); o = U(-.03, .03); i_, o_ = s * .27, s * (.62 + o); xa, xb = min(i_, o_), max(i_, o_)
            hexa(g, 'stone', [G(xa, y + L - .03, -.05), G(xb, y + L - .03, -.05), G(xa, y, -.05), G(xb, y, -.05), G(xa, y + L - .03, z2), G(xb, y + L - .03, z2 - .05), G(xa, y, z1), G(xb, y, z1 - .05)], .07, .025, skip='z'); y += L
    vs = [G(x, y, z - .17 * y) for y in (-.5, .3, .9, 1.6) for x, z in ((-.32, .50), (-.12, .36), (.12, .35), (.32, .50))]; g.add(vs, [[i * 4 + j + 4, i * 4 + j + 5, i * 4 + j + 1, i * 4 + j] for i in range(3) for j in range(3)], 'slag', .3, k=.8)
    M = 14; rings = [(1.02, .72, -.05), (1.0, .70, .50), (.93, .63, .60), (.74, .45, .59), (.66, .38, .50), (.60, .34, .30)]; vs = []; uv = []; L = 0; jt = [1 + U(-.035, .035) for _ in range(M)]
    for i, (hx_, hy_, z) in enumerate(rings):
        if i: L += hypot(rings[i][0] - rings[i - 1][0], rings[i][2] - rings[i - 1][2])
        for j in range(M):
            t = 2 * pi * j / M; c_, s_ = cos(t), sin(t); e = .38; x = math.copysign(abs(c_) ** e, c_) * hx_ * jt[j]; y = math.copysign(abs(s_) ** e, s_) * hy_ * jt[(j + 5) % M]
            vs.append(G(x, 2.12 - y, z + (.02 * sin(3 * t) if 0 < i < 5 else 0))); rr_ = 2.2 - L; uv.append((cos(t) * rr_ * 1.0, sin(t) * rr_ * .8))
    fs = [[i * M + j, i * M + (j + 1) % M, i * M + M + (j + 1) % M, i * M + M + j] for i in range(len(rings) - 1) for j in range(M)]
    p = [V(vs[i]) for i in fs[0]]; flip = (p[1] - p[0]).cross(p[2] - p[0]).dot(sum(p, V()) / 4 - G(0, 2.12, .2)) < 0
    if flip: fs = [f[::-1] for f in fs]
    g.add(vs, fs, 'stone', .15, None, [[uv[i] for i in f] for f in fs])
    K = 9; vs = [G(0, 2.12, .43)] + [G(cos(2 * pi * j / K) * .66 * U(.95, 1.05), 2.12 + sin(2 * pi * j / K) * .39, .36 + U(-.02, .03)) for j in range(K)]; f = [[0, 1 + (j + 1) % K, 1 + j] for j in range(K)]; n = (vs[f[0][1]] - vs[0]).cross(vs[f[0][2]] - vs[0]); g.add(vs, f if n.z > 0 else [q[::-1] for q in f], 'slag', .7)
    # ash heap, slag and charcoal at the foot
    def heap(cx, cy, rx, ry, h, rot, mat='ash'):
        K = 13; vs = []; c, s = cos(rot), sin(rot); wob = [U(.66, 1.2) for _ in range(K)]
        for r, z in ((1, -.04), (.72, .42), (.36, .85)): vs += [V((cx + (cos(t) * rx * c - sin(t) * ry * s) * r * (w if r > .5 else 1), cy + (cos(t) * rx * s + sin(t) * ry * c) * r * (w if r > .5 else 1), h * z + (U(-.03, .03) if z > 0 else 0))) for w, t in ((wob[j], 2 * pi * j / K) for j in range(K))]
        vs.append(V((cx, cy, h))); g.add(vs, [[i * K + j, i * K + (j + 1) % K, i * K + K + (j + 1) % K, i * K + K + j] for i in range(2) for j in range(K)] + [[2 * K + j, 2 * K + (j + 1) % K, 3 * K] for j in range(K)], mat, .5, None, [[(vs[i].x, vs[i].y) for i in f] for f in [[i * K + j, i * K + (j + 1) % K, i * K + K + (j + 1) % K, i * K + K + j] for i in range(2) for j in range(K)] + [[2 * K + j, 2 * K + (j + 1) % K, 3 * K] for j in range(K)]])
    heap(1.95, -3.95, 1.25, .8, .42, .25); heap(-1.75, -3.85, .8, .55, .22, -.4)
    for x, y, r in ((2.75, -4.1, .24), (1.35, -4.45, .2), (2.2, -4.55, .15), (1.75, -3.95, .27), (3.2, -3.55, .16), (-1.45, -4.2, .22), (-2.35, -3.95, .15), (-1.9, -3.75, .2), (-1.35, -4.75, .12)): lump(g, 'slag' if r > .14 else 'coal', (x, y, r * .35 + (.32 if (x, r) in ((1.75, .27),) else .12 if y > -4.2 else 0)), r, (1.15, .95, .75), .3)
    print('stones', n1, n2, n3, 'tris', g.tris()); return g
def bed():
    """ember bed: becomes the part the script colours (NeonPart)"""
    g = Geo('bed'); random.seed(5)
    for i in range(16): lump(g, 'glow', (U(-.85, .85), -2.45 + 2.0 * (i / 15), 1.66 + U(0, .16)), U(.2, .32), (1.1, 1, .65), .22)
    return g
def embers():
    g = Geo('embers'); random.seed(8)
    for i in range(12): lump(g, 'glow', (U(-.8, .8), U(-2.4, -.9), 1.80 + U(0, .10)), U(.09, .15), (1.1, 1, .8), .25)
    return g

# ---------------------------------------------------------------- bellows (long side along Y, nozzle to +X) and rack
def bellows():
    g = Geo('bellows'); random.seed(21); L, B, H, z0 = 3.3, 1.35, 1.55, .36
    for y in (-1.15, 1.1): box(g, 'wood', (0, y, .18), (1.9, .42, .36), (0, 0, U(-2, 2)), .05, .02, .12)
    for s in (-1, 1):
        z = z0
        for i, h in enumerate((.56, .46, .53) if s > 0 else (.48, .58, .49)): box(g, 'wood', (s * (B / 2 - .06), U(-.03, .03), z + h / 2), (.14, L + U(-.03, .03), h - .018), (0, U(-.6, .6), 0), .025, .008); z += h
        for y in (-1.28, 0, 1.28): box(g, 'wood', (s * (B / 2 + .055), y, z0 + H / 2), (.12, .2, H + .04), (0, 0, 0), .03, .008, .2)
        # end boards, set back in the frame
        z = z0
        for i, h in enumerate((.80, .75)): box(g, 'wood', (0, s * (L / 2 - .12), z + h / 2), (B - .2, .12, h - .015), (0, 0, 0), .02, .006); z += h
        # flap that lets the air in
        box(g, 'wood', (0, s * (L / 2 - .01), z0 + .42), (.66, .12, .62), (s * -6, 0, 0), .03, .006, .75); beam(g, 'wood', (-.45, s * (L / 2 + .0), z0 + .80), (.45, s * (L / 2 + .0), z0 + .80), .12, .12, .02, .006, tint=.15)
        for x in (-.2, .2): box(g, 'leather', (x, s * (L / 2 + .055), z0 + .70), (.13, .035, .3), (s * -5, 0, 0), .01, .004)
    for i, x in enumerate((-.47, 0, .47)): box(g, 'wood', (x, U(-.03, .03), z0 + H + .06), (.455, L + .2, .12), (0, U(-1, 1), 0), .03, .012)
    for y in (-1.0, 1.0): box(g, 'wood', (0, y, z0 + H + .17), (B + .22, .24, .12), (0, 0, U(-1, 1)), .03, .01, .2)
    for sx in (-1, 1):   # iron corners
        for sy in (-1, 1):
            for z in (z0 + .2, z0 + H - .22):
                box(g, 'iron', (sx * (B / 2 + .02), sy * (L / 2 - .16), z), (.05, .42, .2), (0, 0, 0), .012, .004); box(g, 'iron', (sx * (B / 2 - .16), sy * (L / 2 + .02), z), (.42, .05, .2), (0, 0, 0), .012, .004); rivet(g, 'iron', (sx * (B / 2 + .045), sy * (L / 2 - .24), z), (sx, 0, 0), .045, .03, 5)
    # push rod and handle, worn pale where the hands go
    box(g, 'iron', (0, -L / 2 - .02, z0 + 1.12), (.36, .05, .36), (0, 0, 0), .02, .004); tube(g, 'wood', [(0, -L / 2 + .3, z0 + 1.12), (0, -L / 2 - .5, z0 + 1.12), (0, -L / 2 - 1.05, z0 + 1.11)], .085, 7, tint=.8); tube(g, 'wood', [(-.48, -L / 2 - 1.05, z0 + 1.1), (-.2, -L / 2 - 1.07, z0 + 1.12), (.2, -L / 2 - 1.07, z0 + 1.12), (.48, -L / 2 - 1.05, z0 + 1.1)], [.075, .105, .105, .075], 7, tint=.95); tube(g, 'rope', [(.0, -L / 2 - .93 - .035 * i, z0 + 1.12) for i in range(4)], .115, 7, tint=.4)
    # weight stone, tied down
    lump(g, 'stone', (.05, .15, z0 + H + .30), .42, (1.05, 1.25, .62), .10, .4, 1.0); tube(g, 'rope', [(-.76, .1, z0 + H - .12), (-.70, .12, z0 + H + .16), (-.38, .14, z0 + H + .40), (.06, .15, z0 + H + .575), (.48, .14, z0 + H + .40), (.72, .12, z0 + H + .16), (.76, .1, z0 + H - .12)], .038, 5, tint=.5)
    # wind chest and pipe
    box(g, 'wood', (B / 2 + .27, .1, z0 + .34), (.46, 1.7, .60), (0, 0, 0), .04, .01, .3); box(g, 'wood', (B / 2 + .28, .1, z0 + .67), (.56, 1.82, .08), (0, 4, 0), .02, .008, .65)
    x = B / 2 + .46; tube(g, 'clay', [(x, .1, .72), (x + .16, .1, .74), (x + .34, .1, .78)], [.30, .28, .19], 9, tint=.5); tube(g, 'iron', [(x + .2, .1, .76), (x + .7, .1, .88), (x + 1.25, .1, 1.02), (x + 1.9, .1, 1.18)], [.165, .15, .145, .14], 9, tint=.4)
    for d in (.5, .98): p = V((x + d, .1, .76 + (d - .2) * .245)); e = V((1, 0, .245)).normalized(); tube(g, 'iron', [p - e * .055, p + e * .055], .185, 9, tint=.7)
    print('bellows tris', g.tris()); return g
def rack():
    g = Geo('rack'); random.seed(33); w = 1.25
    for s in (-1, 1):
        box(g, 'wood', (s * w, 0, .11), (.26, 1.35, .22), (0, 0, s * 2), .05, .015, .2); beam(g, 'wood', (s * w, 0, .1), (s * (w - .05), .02, 3.42), .24, .22, .045, .015, (0, 1, 0))
        for e in (-1, 1): beam(g, 'wood', (s * w, e * .5, .18), (s * w, e * .06, .86), .13, .13, .025, .008, (1, 0, 0))
        for z, tn in ((3.06, 5), (.98, 4)):
            c = V((s * (w - .035 * z / 3), .0, z)); tube(g, 'rope', [c + V((cos(2 * pi * j / 6 * 1.0) * .19, sin(2 * pi * j / 6) * .20 - .03, (j - tn * 1.5) * .032)) for j in range(tn * 3)], .034, 4, tint=.45)
    beam(g, 'wood', (-w - .32, -.12, 3.05), (w + .34, -.12, 3.10), .20, .18, .04, .015); beam(g, 'wood', (-w - .12, -.10, .98), (w + .14, -.10, .96), .16, .15, .035, .012)
    # small shingle cap keeps the rain off the iron
    for i in range(6): box(g, 'wood', (-1.33 + .53 * i, -.16 + U(-.03, .03), 3.52 + U(-.012, .012)), (.51, 1.0 + U(-.06, .06), .07), (14, 0, U(-1.5, 1.5)), .02, .01, grain=1)
    def hook(x): tube(g, 'iron', [(x, -.18, 3.16), (x, -.27, 3.15), (x, -.33, 3.0), (x, -.37, 2.93), (x, -.43, 2.95), (x, -.46, 3.03)], .028, 4, tint=.5); box(g, 'iron', (x, -.215, 3.08), (.11, .03, .24), (0, 0, 0), .01, .003)
    for x in (-.78, .05, .78): hook(x)
    y = -.38
    for s in (-1, 1): tube(g, 'iron', [(-.78 + s * .17, y - .02 * s, 2.70), (-.78 + s * .18, y - .02 * s, 2.45), (-.78 + s * .11, y - .02 * s, 1.75), (-.78 + s * .02, y - .035 * s, 1.36), (-.78 - s * .16, y - .02 * s, 1.12), (-.78 - s * .19, y, .88), (-.78 - s * .06, y, .66), (-.78 - s * .015, y, .50)], [.042, .042, .045, .062, .056, .05, .048, .036], 6, tint=.35)
    tube(g, 'iron', [(-.78 + sin(2 * pi * j / 9) * .20, y, 2.79 + cos(2 * pi * j / 9) * .13) for j in range(9)], .028, 4, tint=.6, closed=True); rivet(g, 'iron', (-.78, y - .085, 1.36), (0, -1, 0), .075, .05, 7)
    tube(g, 'iron', [(.05, y, 2.66), (.05, y, 1.6), (.05, y, .62), (.07, y - .02, .52), (.17, y - .03, .47), (.25, y - .03, .53)], [.042, .04, .045, .043, .036, .018], 6, tint=.4); tube(g, 'iron', [(.05 + sin(2 * pi * j / 9) * .115, y, 2.79 + cos(2 * pi * j / 9) * .13) for j in range(9)], .03, 4, tint=.5, closed=True); tube(g, 'leather', [(.05, y, 2.55), (.05, y, 2.3), (.05, y, 2.02)], [.062, .07, .062], 7, tint=.4)
    tube(g, 'wood', [(.78, y, 2.9), (.78, y, 2.6), (.79, y, 1.45)], [.05, .06, .055], 7, tint=.8); tube(g, 'iron', [(.79, y, 1.62), (.79, y, 1.35)], [.078, .07], 7, tint=.5)
    vs = []; prf = [(-.13, 1.36, 0), (.13, 1.36, 0), (.27, 1.22, .02), (.29, .62, .05), (.22, .52, .06), (-.22, .52, .06), (-.29, .62, .05), (-.27, 1.22, .02)]
    vs = [(.79 + x, y - .02 - o * .9 - d, z) for d in (.02, -.02) for x, z, o in prf]; m = 8; vs += [(.79, y + .03, 1.22), (.79, y + .015, .62), (.79, y + .07, 1.22), (.79, y + .055, .62)]
    F = [[0, 16, 1], [1, 16, 2], [2, 16, 17, 3], [3, 17, 4], [4, 17, 5], [5, 17, 6], [6, 17, 16, 7], [7, 16, 0]]; F2 = [[(i + 8 if i < 8 else i + 2) for i in f][::-1] for f in F]; E = [[j, (j + 1) % 8, 8 + (j + 1) % 8, 8 + j] for j in range(8)]; n = (V(vs[16]) - V(vs[0])).cross(V(vs[1]) - V(vs[0]))
    if n.y > 0: F = [f[::-1] for f in F]; F2 = [f[::-1] for f in F2]; E = [f[::-1] for f in E]
    c = V((.79, y, .9)); e = E[2]; p = [V(vs[i]) for i in e]; E = E if (p[1] - p[0]).cross(p[2] - p[0]).dot(sum(p, V()) / 4 - c) > 0 else [f[::-1] for f in E]
    g.add(vs, F + F2 + E, 'iron', .45)
    print('rack tris', g.tris()); return g

# ---------------------------------------------------------------- shaders (painted look of the Mist set), baked
MATS = {}; IMG = {}
def lin(c): return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c)
class N:
    def __init__(s, name): s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear()
    def n(s, k, **p):
        q = s.t.nodes.new(k)
        for a_, b_ in p.items(): setattr(q, a_, b_)
        return q
    def put(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        else: sock.default_value = v if not isinstance(v, tuple) or len(v) != 3 or sock.type != 'RGBA' else (*v, 1)
    def math(s, op, a_, b_=0., c_=0., clamp=False):
        q = s.n('ShaderNodeMath', operation=op, use_clamp=clamp); s.put(q.inputs[0], a_); s.put(q.inputs[1], b_); s.put(q.inputs[2], c_); return q.outputs[0]
    def mul(s, *a_):
        r = a_[0]
        for b_ in a_[1:]: r = s.math('MULTIPLY', r, b_)
        return r
    def add(s, a_, b_): return s.math('ADD', a_, b_)
    def sub(s, a_, b_): return s.math('SUBTRACT', a_, b_)
    def step(s, a_, lo, hi, t0=0., t1=1.):
        q = s.n('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP');
        for i, v in enumerate((a_, lo, hi, t0, t1)): s.put(q.inputs[i], v)
        return q.outputs[0]
    def mix(s, a_, b_, f, mode='MIX'):
        q = s.n('ShaderNodeMix', data_type='RGBA', blend_type=mode, clamp_factor=True); s.put(q.inputs[0], f); s.put(q.inputs[6], a_); s.put(q.inputs[7], b_); return q.outputs[2]
    def noise(s, v, sc, det=3., rough=.55, st=(1, 1, 1), dist=0.):
        mp = s.n('ShaderNodeMapping'); s.put(mp.inputs[0], v); mp.inputs[3].default_value = st; q = s.n('ShaderNodeTexNoise'); s.put(q.inputs['Vector'], mp.outputs[0]); q.inputs['Scale'].default_value = sc; q.inputs['Detail'].default_value = det; q.inputs['Roughness'].default_value = rough; q.inputs['Distortion'].default_value = dist; return q.outputs[0]
    def voro(s, v, sc, feat='F1', rnd=1.):
        q = s.n('ShaderNodeTexVoronoi', feature=feat); s.put(q.inputs['Vector'], v); q.inputs['Scale'].default_value = sc; q.inputs['Randomness'].default_value = rnd; return q.outputs[0]
def shader(kind, img):
    s = N('M_' + kind); at = lambda n_: s.n('ShaderNodeAttribute', attribute_name=n_)
    P = at('loc').outputs['Vector']; t = at('tint').outputs['Fac']; geo = s.n('ShaderNodeNewGeometry'); pos = geo.outputs['Position']; sx = s.n('ShaderNodeSeparateXYZ'); s.put(sx.inputs[0], pos); x, y, z = sx.outputs
    sn = s.n('ShaderNodeSeparateXYZ'); s.put(sn.inputs[0], geo.outputs['Normal']); up = sn.outputs[2]
    furn = kind in ('stone', 'mortar', 'clay', 'hearth')
    bv = s.n('ShaderNodeBevel', samples=6); bv.inputs[0].default_value = {'stone': .075, 'wood': .03, 'iron': .02}.get(kind, .03)
    dt = s.n('ShaderNodeVectorMath', operation='DOT_PRODUCT'); s.put(dt.inputs[0], bv.outputs[0]); s.put(dt.inputs[1], geo.outputs['Normal']); edge = s.step(dt.outputs['Value'], .995, .90)
    ao = s.n('ShaderNodeAmbientOcclusion', samples=8); ao.inputs['Distance'].default_value = {'iron': .3, 'wood': .35}.get(kind, .55); occ = ao.outputs['AO']; crev = s.step(occ, .15, .85)
    ao2 = s.n('ShaderNodeAmbientOcclusion', samples=6); ao2.inputs['Distance'].default_value = .16; ink = s.step(ao2.outputs['AO'], .25, .80)
    n1 = s.noise(P, 1.3, 4); n2 = s.noise(P, 5., 5, .6); n3 = s.noise(P, 22., 3, .6); h = 0.; bst = .35
    if kind == 'stone':
        c = s.mix(lin((.335, .385, .415)), lin((.47, .515, .53)), t); c = s.mix(c, lin((.43, .415, .385)), s.step(s.math('FRACT', s.mul(t, 7.3)), .72, .9, 0, .7)); c = s.mix(c, lin((.27, .33, .37)), s.step(s.math('FRACT', s.mul(t, 13.7)), .75, .9, 0, .75))
        c = s.mix(c, (0, 0, 0), s.step(n1, .52, .30, 0, .42)); c = s.mix(c, lin((.62, .67, .68)), s.step(n1, .52, .72, 0, .42)); st = s.noise(P, 9., 4, .6, (1, 1, .22)); c = s.mix(c, lin((.60, .64, .65)), s.step(st, .54, .72, 0, .35)); c = s.mix(c, lin((.18, .21, .23)), s.step(st, .46, .30, 0, .45))
        wv = s.n('ShaderNodeVectorMath', operation='ADD'); s.put(wv.inputs[0], P); nn = s.n('ShaderNodeTexNoise'); s.put(nn.inputs['Vector'], P); nn.inputs['Scale'].default_value = 4.; s.put(wv.inputs[1], nn.outputs[1])
        ck = s.voro(wv.outputs[0], 1.15, 'DISTANCE_TO_EDGE'); ckm = s.mul(s.step(ck, .035, .004), s.step(s.noise(P, .9, 2), .50, .60)); pit = s.mul(s.step(s.voro(wv.outputs[0], 5.5), .20, .11), s.step(n2, .50, .62)); c = s.mix(c, lin((.13, .15, .165)), s.math('MAXIMUM', s.mul(ckm, .85), s.mul(pit, .6)))
        h = s.add(s.add(s.mul(n1, .5), s.mul(n2, .30)), s.add(s.mul(n3, .07), s.mul(s.math('MAXIMUM', ckm, s.mul(pit, .7)), -.22))); bst = .55; rough = s.add(.72, s.mul(n2, .3)); hi = lin((.70, .75, .76)); hs = .60; inkc = lin((.075, .09, .10))
    elif kind in ('clay', 'mortar'):
        a_, b_ = ((.50, .485, .45), (.62, .60, .555)) if kind == 'clay' else ((.27, .265, .25), (.37, .355, .33))
        c = s.mix(lin(a_), lin(b_), s.step(n1, .35, .65)); c = s.mix(c, lin((.36, .37, .36)), s.step(s.noise(P, 2.6, 4, .6, (1, 1, .3)), .54, .70, 0, .6))
        wv = s.n('ShaderNodeVectorMath', operation='ADD'); s.put(wv.inputs[0], P); nn = s.n('ShaderNodeTexNoise'); s.put(nn.inputs['Vector'], P); nn.inputs['Scale'].default_value = 1.6; nn.inputs['Detail'].default_value = 5; s.put(wv.inputs[1], nn.outputs[1])
        ck = s.voro(wv.outputs[0], .85, 'DISTANCE_TO_EDGE'); ck2 = s.voro(wv.outputs[0], 2.4, 'DISTANCE_TO_EDGE'); ma = s.step(s.noise(P, .7, 2), .43, .56); ckm = s.math('MAXIMUM', s.mul(s.step(ck, .032, .006), ma), s.mul(s.step(ck2, .035, .006), s.mul(s.step(n1, .50, .62), .7)))
        c = s.mix(c, lin((.72, .70, .66)), s.mul(s.step(ck, .085, .03), ma, .35)); c = s.mix(c, lin((.12, .115, .11)), s.mul(ckm, .92)); c = s.mix(c, lin((.30, .29, .27)), s.step(n3, .62, .75, 0, .5))
        h = s.add(s.add(s.mul(n1, .45), s.mul(n2, .20)), s.add(s.mul(n3, .05), s.mul(ckm, -.32))); bst = .5; rough = .93; hi = lin((.78, .765, .72)); hs = .45; inkc = lin((.085, .085, .085))
    elif kind == 'hearth':
        c = s.mix(lin((.20, .15, .125)), lin((.34, .21, .14)), n1); c = s.mix(c, lin((.06, .055, .055)), s.step(z, 2.1, 3.4, .15, .95)); c = s.mix(c, lin((.62, .27, .10)), s.mul(s.step(z, 2.5, 1.55), s.step(y, -3.0, -2.2), .75)); h = s.add(n1, s.mul(n2, .4)); bst = .4; rough = .95; hi = lin((.4, .25, .16)); hs = .1; inkc = lin((.05, .035, .03))
    elif kind == 'iron':
        c = s.mix(lin((.165, .18, .195)), lin((.255, .27, .285)), s.step(n1, .3, .7)); ru = s.mul(s.step(s.noise(P, 3.4, 5, .65), .50, .66), s.step(occ, 1.0, .55, .45, 1.)); c = s.mix(c, lin((.36, .215, .13)), s.mul(ru, .8)); c = s.mix(c, lin((.115, .12, .13)), s.step(s.voro(P, 7.), .42, .15, 0, .45))
        h = s.add(s.add(s.mul(s.voro(P, 6.), .3), s.mul(n2, .3)), s.mul(ru, .15)); bst = .25; rough = s.add(.46, s.mul(ru, .45)); hi = lin((.50, .53, .55)); hs = .75; inkc = lin((.05, .055, .06))
    elif kind == 'wood':
        c = s.mix(lin((.30, .265, .225)), lin((.50, .455, .395)), t); gr = s.noise(P, 7., 5, .62, (.09, 1, 1), .6); gf_ = s.noise(P, 26., 3, .6, (.05, 1, 1)); c = s.mix(c, lin((.60, .56, .49)), s.step(gr, .52, .68, 0, .55)); c = s.mix(c, lin((.13, .11, .095)), s.step(gr, .47, .32, 0, .8)); c = s.mix(c, lin((.15, .13, .11)), s.step(gf_, .44, .30, 0, .5))
        c = s.mix(c, lin((.42, .46, .46)), s.step(n1, .55, .72, 0, .35)); h = s.add(s.mul(gr, .6), s.mul(gf_, .25)); bst = .45; rough = .84; hi = lin((.68, .64, .56)); hs = .6; inkc = lin((.06, .055, .05))
    elif kind == 'leather': c = s.mix(lin((.24, .155, .10)), lin((.36, .25, .165)), n2); h = n3; rough = .7; hi = lin((.5, .37, .26)); hs = .6; inkc = lin((.06, .04, .03))
    elif kind == 'rope': w_ = s.n('ShaderNodeTexWave', bands_direction='DIAGONAL'); s.put(w_.inputs['Vector'], P); w_.inputs['Scale'].default_value = 9.; w_.inputs['Distortion'].default_value = 1.; c = s.mix(lin((.27, .23, .165)), lin((.55, .48, .36)), w_.outputs[1]); h = w_.outputs[1]; bst = .5; rough = .95; hi = lin((.6, .54, .42)); hs = .3; inkc = lin((.08, .065, .045))
    elif kind == 'ash': c = s.mix(lin((.29, .295, .30)), lin((.47, .47, .46)), n2); c = s.mix(c, lin((.14, .14, .145)), s.step(s.noise(P, 5., 5, .7), .50, .72, 0, .8)); h = s.add(n2, s.mul(n3, .4)); bst = .5; rough = .98; hi = lin((.7, .7, .68)); hs = .1; inkc = lin((.15, .15, .15))
    elif kind == 'slag': c = s.mix(lin((.10, .105, .115)), lin((.24, .245, .25)), n1); c = s.mix(c, lin((.32, .20, .135)), s.step(n2, .56, .68, 0, .7)); bub = s.step(s.voro(P, 9.), .32, .12); c = s.mix(c, lin((.05, .05, .055)), s.mul(bub, .8)); h = s.sub(s.add(s.mul(n1, .5), s.mul(n2, .4)), s.mul(bub, .3)); bst = .7; rough = s.add(.35, s.mul(n2, .5)); hi = lin((.42, .43, .45)); hs = .8; inkc = lin((.03, .03, .035))
    else: c = s.mix(lin((.045, .045, .05)), lin((.13, .13, .14)), n2); h = n2; rough = .8; hi = lin((.24, .24, .26)); hs = .7; inkc = lin((.02, .02, .02))
    if kind in ('stone', 'mortar', 'clay', 'wood'):   # damp and moss
        ms = s.mul(s.step(s.noise(pos, 1.05, 4, .62), .50, .60), s.step(n3, .35, .55, .55, 1.)); ms = s.mul(ms, s.math('MAXIMUM', s.step(up, .15, .75), s.step(z, 2.0, .1, 0, .75)) if kind != 'mortar' else s.step(z, 2.4, .3, .1, 1.), {'wood': .45}.get(kind, .9));
        if furn: ms = s.mul(ms, s.step(s.math('ABSOLUTE', x), .9, 2.0, .15, 1.))
        c = s.mix(c, s.mix(lin((.19, .25, .155)), lin((.36, .43, .25)), n2), ms); h = s.add(h, s.mul(ms, .12, n3)); c = s.mix(c, (0, 0, 0), s.step(z, .75, .0, 0, .38))
    ed = s.mul(edge, s.step(occ, .35, .75), s.step(n2, .34, .56), hs); c = s.mix(c, hi, ed); c = s.mix(c, inkc, s.step(crev, 1., 0., 0, .62)); c = s.mix(c, inkc, s.step(ink, 1., 0., 0, .80))
    if furn or kind == 'iron':   # soot: tongue over the mouth, chimney head
        sn_ = s.noise(pos, 1.5, 4, .6); wob = s.mul(s.sub(sn_, .5), 1.4); ax = s.math('ABSOLUTE', s.add(x, s.mul(s.sub(s.noise(pos, .8, 2), .5), 1.1))); fr = s.step(y, -.7, -1.5)
        s1 = s.mul(fr, s.step(ax, s.sub(3.0, s.mul(z, .20)), .95), s.step(s.add(z, wob), 2.9, 3.7), s.step(s.add(z, wob), 8.4, 6.2, 0, 1.)); s2 = s.step(s.add(z, wob), 7.2, 8.9, 0, .95); so = s.math('MAXIMUM', s1, s2); c = s.mix(c, lin((.055, .055, .06)), s.mul(so, .86 if kind != 'iron' else .4)); rough = s.math('MAXIMUM', rough, s.mul(so, .9))
    bm = s.n('ShaderNodeBump'); bm.inputs['Strength'].default_value = bst; bm.inputs['Distance'].default_value = .12; s.put(bm.inputs['Height'], h); s.put(bm.inputs['Normal'], bv.outputs[0])
    e = s.n('ShaderNodeEmission'); d = s.n('ShaderNodeBsdfDiffuse'); s.put(d.inputs['Normal'], bm.outputs[0]); o = s.n('ShaderNodeOutputMaterial'); im = s.n('ShaderNodeTexImage'); im.image = img; s.t.nodes.active = im
    rg = s.n('ShaderNodeCombineColor'); [s.put(rg.inputs[i], rough) for i in range(3)]
    def mode(k):
        if k == 'normal': s.t.links.new(d.outputs[0], o.inputs[0])
        else: s.t.links.new(e.outputs[0], o.inputs[0]); s.t.links.new(c if k == 'color' else rg.outputs[0], e.inputs[0])
    return s.m, mode, im
def make(g, loc=(0, 0, 0), rot=0, k_uv=True):
    me = bpy.data.meshes.new(g.name); me.from_pydata([tuple(v) for v in g.v], [], [f[0] for f in g.f]); o = bpy.data.objects.new(g.name, me); bpy.context.scene.collection.objects.link(o)
    ta = me.attributes.new('tint', 'FLOAT', 'POINT'); ta.data.foreach_set('value', g.t); la = me.attributes.new('loc', 'FLOAT_VECTOR', 'POINT'); la.data.foreach_set('vector', [c for p in g.p for c in p])
    kinds = sorted({f[1] for f in g.f}); o['kinds'] = kinds; me.polygons.foreach_set('material_index', [kinds.index(f[1]) for f in g.f]); me.polygons.foreach_set('use_smooth', [f[1] not in ('slag', 'coal', 'glow') for f in g.f])
    for k in kinds: me.materials.append(bpy.data.materials.get('M_' + k) or bpy.data.materials.new('M_' + k))
    bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); uvl = me.uv_layers.new(name='UV')
    if k_uv:
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT'); me.polygons.foreach_set('select', [f[2] is None for f in g.f]); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.smart_project(angle_limit=math.radians(58), island_margin=.0, area_weight=.2); bpy.ops.object.mode_set(mode='OBJECT'); uvl = me.uv_layers[0]
        for p, f in zip(me.polygons, g.f):
            if f[2]:
                for l, u in zip(p.loop_indices, f[2]): uvl.data[l].uv = u
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT'); uvl = me.uv_layers[0]
        for f0, f1, k in g.parts:
            if k != 1:
                for p in me.polygons[f0:f1]:
                    for l in p.loop_indices: uvl.data[l].uv *= k
    md = o.modifiers.new('w', 'WEIGHTED_NORMAL'); md.weight = 80; md.keep_sharp = True; me.set_sharp_from_angle(angle=math.radians(62)); bpy.ops.object.modifier_apply(modifier='w')
    o.location = loc; o.rotation_euler = (0, 0, rot); return o
def pack(objs, size):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale() if len(objs) > 1 else None
    bpy.ops.uv.pack_islands(rotate=True, rotate_method='ANY', scale=True, margin_method='FRACTION', margin=2.2 / size, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT')
    A = sum(abs(sum(u[i][0] * u[(i + 1) % len(u)][1] - u[(i + 1) % len(u)][0] * u[i][1] for i in range(len(u)))) / 2 for o in objs for u in ([tuple(o.data.uv_layers[0].data[l].uv) for l in p.loop_indices] for p in o.data.polygons)); S_ = sum(p.area for o in objs for p in o.data.polygons); print('uv fill', round(A, 3), 'px/stud', round(size * math.sqrt(A / S_), 1), flush=True)

sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP; sc.cycles.use_denoising = False; sc.render.bake.margin = 4; sc.render.threads_mode = 'FIXED'; sc.render.threads = 10; sc.cycles.max_bounces = 2
SETS = {'furnace': [furnace()], 'props': [bellows(), rack()]}; PLACE = {'bellows': ((-4.95, .1, 0), 0), 'rack': ((4.45, -2.35, 0), math.radians(28))}
OB = {}; info = {}
for name, gs in SETS.items():
    objs = [make(g) for g in gs]; OB[name] = objs; pack(objs, SZ[name])
    for o, g in zip(objs, gs):
        b = [V(c) for c in o.bound_box]; lo = [min(c[i] for c in b) for i in range(3)]; hi_ = [max(c[i] for c in b) for i in range(3)]; info[g.name] = dict(tris=g.tris(), min=[round(v, 4) for v in lo], max=[round(v, 4) for v in hi_])
for g in (bed(), embers()):
    o = make(g, k_uv=False); OB[g.name] = [o]; b = [V(c) for c in o.bound_box]; info[g.name] = dict(tris=g.tris(), min=[round(min(c[i] for c in b), 4) for i in range(3)], max=[round(max(c[i] for c in b), 4) for i in range(3)])
json.dump(info, open(O + 'info.json', 'w'), indent=1); print(json.dumps(info), flush=True)
def bake(name, objs, size):
    img = bpy.data.images.new(name, size, size, alpha=False, float_buffer=False); kinds = sorted({k for o in objs for k in o['kinds']}); modes = []; ims = []
    for k in kinds:
        old = bpy.data.materials.get('M_' + k)
        if old: old.name = 'old_' + k + name
        m, f, im = shader(k, img); modes.append(f); ims.append(im)
        for o in objs:
            for i, kk in enumerate(o['kinds']):
                if kk == k: o.data.materials[i] = m
    for o in bpy.data.objects: o.hide_render = o not in objs
    out = {}
    for ch in ('color', 'roughness', 'normal'):
        im = img if ch == 'color' else bpy.data.images.new(name + ch, size, size, alpha=False)
        im.colorspace_settings.name = 'sRGB' if ch == 'color' else 'Non-Color'
        for f, q in zip(modes, ims): f(ch); q.image = im
        for i, o in enumerate(objs):   # one at a time, so neighbours do not darken each other
            for q in objs: q.hide_render = q is not o
            bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
            bpy.ops.object.bake(type='NORMAL' if ch == 'normal' else 'EMIT', use_clear=i == 0, margin=4)
        im.filepath_raw = O + f'{name}_{ch}.png'; im.file_format = 'PNG'; im.save(); out[ch] = im; print('baked', name, ch, flush=True)
    m = bpy.data.materials.new('F_' + name); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']; tx = {}
    for ch, im in out.items(): tx[ch] = nt.nodes.new('ShaderNodeTexImage'); tx[ch].image = im
    nt.links.new(tx['color'].outputs[0], bs.inputs['Base Color']); nt.links.new(tx['roughness'].outputs[0], bs.inputs['Roughness']); nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tx['normal'].outputs[0], nm.inputs[1]); nt.links.new(nm.outputs[0], bs.inputs['Normal'])
    for o in objs: o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons))
for name in SETS:
    if ONLY is None or name in ONLY: bake(name, OB[name], SZ[name])
# export: one glb per object, no pictures inside (textures go up apart)
for o in [q for l in OB.values() for q in l]:
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    for at_ in ('tint', 'loc'): q = o.data.attributes.get(at_); q and o.data.attributes.remove(q)
    bpy.ops.export_scene.gltf(filepath=O + o.name + '.glb', use_selection=True, export_image_format='NONE', export_yup=True, export_materials='NONE', export_vertex_color='NONE')
# views
for n_, (l, r) in PLACE.items(): OB_ = bpy.data.objects[n_]; OB_.location = l; OB_.rotation_euler = (0, 0, r)
def emit(o, c, s): m = bpy.data.materials.new('E'); m.use_nodes = True; nt = m.node_tree; e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = s; nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs[0]); o.data.materials.clear(); o.data.materials.append(m)
emit(OB['bed'][0], (.02, .012, .01), 1); emit(OB['embers'][0], (1, .22, .03), 2.2)
bpy.ops.mesh.primitive_plane_add(size=60); pl = bpy.context.object; m = bpy.data.materials.new('G'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.10, .125, .14, 1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .9; pl.data.materials.append(m)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .62, .68, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
l = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); l.data.energy = 3.0; l.data.angle = .15; l.data.color = (1, .96, .9); l.rotation_euler = (math.radians(48), 0, math.radians(-32)); sc.collection.objects.link(l)
q = bpy.data.objects.new('pt', bpy.data.lights.new('pt', 'POINT')); q.data.energy = 25; q.data.color = (1, .42, .12); q.data.shadow_soft_size = .3; q.location = (0, -1.7, 2.35); sc.collection.objects.link(q)
for o in bpy.data.objects: o.hide_render = False
sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = 24 if MODE == 'draft' else 64; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
V_ = {'front': ((1.5, -17, 5.0), (0, 0, 4.4), 38, (900, 900)), 'left': ((-13.5, -11, 6.5), (-.6, 0, 4.2), 38, (900, 900)), 'back': ((12, 11, 7), (0, 0, 4.4), 38, (900, 900)), 'close': ((2.4, -9.2, 4.6), (.1, -2.6, 2.7), 38, (900, 900)), 'bellows': ((-8.8, -5.6, 4.2), (-4.4, 0, 1.0), 38, (900, 900)), 'rack': ((3.2, -9.6, 3.4), (4.1, -2.8, 1.8), 42, (900, 900))}
for n_, (p, t_, ln, rs) in V_.items():
    cam.data.lens = ln; cam.location = p; cam.rotation_euler = (V(t_) - V(p)).to_track_quat('-Z', 'Y').to_euler(); sc.render.resolution_x, sc.render.resolution_y = rs; sc.render.filepath = O + f'view_{n_}.jpg'; bpy.ops.render.render(write_still=True)
print('DONE', flush=True)
