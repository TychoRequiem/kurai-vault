# KuraiAccessories 2026-12-23. Small modelling + baking kit for worn accessories (runs inside Blender 5.3).
# Coordinates while modelling: studs, local to the R6 limb, Roblox axes (x+ = wearer's right, y+ = up, front = -z).
# A piece = parts with a material. One set = pieces that share one 1024 atlas: <set>_color (alpha = tint mask), _normal, _rough, _metal + <set>.glb + <set>.json
import bpy, bmesh, sys, os, json, math, time
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CL = os.path.join(os.path.dirname(R), 'clothing', 'models')
A3 = lambda *a: np.array(a, float)
rad, sin, cos, pi = math.radians, math.sin, math.cos, math.pi
LEA, LEAD, MET, WRAP, DARK, WOOD, GOLD = '#5d4a3c', '#3d332c', '#74736f', '#cdc8be', '#333236', '#8f7048', '#8d6d35'
GREY, TRIM = '#cfcfcf', '#8a8a8a'

def rx(d): a = rad(d); return A3([1, 0, 0], [0, cos(a), -sin(a)], [0, sin(a), cos(a)])
def ry(d): a = rad(d); return A3([cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)])
def rz(d): a = rad(d); return A3([cos(a), -sin(a), 0], [sin(a), cos(a), 0], [0, 0, 1])
def unit(v): v = np.asarray(v, float); return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
def basis(z, up=(0, 1, 0)):  # columns x, y, z(out)
    z = unit(z); x = np.cross(up, z); x = unit(x) if np.linalg.norm(x) > 1e-4 else A3(1, 0, 0); return np.stack([x, np.cross(z, x), z], 1)
def sm(a, b, x): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def spline(P, n, closed=False):
    """smooth curve through points, even steps"""
    P = np.asarray(P, float); m = len(P)
    Q = np.vstack([P[-1], P, P[0], P[1]]) if closed else np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(m if closed else m - 1):
        a, b, c, d = Q[i:i + 4]
        for t in np.linspace(0, 1, 24, endpoint=False): out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not closed: out.append(P[-1])
    out = np.array(out); full = np.vstack([out, out[0]]) if closed else out
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(full, axis=0), axis=1))]; t = np.linspace(0, L[-1], n + 1)[:-1] if closed else np.linspace(0, L[-1], n)
    return np.stack([np.interp(t, L, full[:, i]) for i in range(3)], 1)

def ringrect(hx, hz, rc, y=0., nc=3, ns=2):
    """closed path round a limb (rounded rectangle), starts in front, goes to the wearer's left; returns points, normals"""
    P, N = [], []
    cs = [(-hx + rc, -hz + rc, 180 + 90), (-hx + rc, hz - rc, 180), (hx - rc, hz - rc, 90), (hx - rc, -hz + rc, 0)]
    for (cx, cz, a0) in cs:
        for t in np.linspace(0, 1, nc + 1):
            a = rad(a0 - 90 * t); P.append((cx + rc * cos(a), cz + rc * sin(a))); N.append((cos(a), sin(a)))
    # extra points on the straight sides
    out, on = [], []
    for i in range(len(P)):
        j = (i + 1) % len(P); out.append(P[i]); on.append(N[i])
        if (i + 1) % (nc + 1) == 0:
            for t in np.linspace(0, 1, ns + 2)[1:-1]: out.append(tuple(A3(*P[i]) * (1 - t) + A3(*P[j]) * t)); on.append(N[i])
    p, n = np.array(out), np.array(on); yy = y(p[:, 0], p[:, 1]) if callable(y) else np.full(len(p), float(y))
    return np.stack([p[:, 0], yy, p[:, 1]], 1), np.stack([n[:, 0], 0 * yy, n[:, 1]], 1)

def headr(y, off=0.):
    """radius of the round R6 head at height y (0 = middle of the head), grown by off"""
    y = np.abs(np.asarray(y, float)); b = .29 + off; q = np.clip(y - .31, 0, b); return .31 + np.sqrt(np.maximum(b * b - q * q, 0))
def onhead(a, y, off=0.):
    """a = degrees from the face to the wearer's right"""
    a = np.radians(np.asarray(a, float)); r = headr(y, off); return np.stack(np.broadcast_arrays(np.sin(a) * r, y, -np.cos(a) * r), -1)
def headnormal(a): a = rad(a); return A3(sin(a), 0, -cos(a))
def ringhead(y, off=.02, n=28, tilt=None):
    a = np.linspace(0, 360, n + 1)[:-1]; yy = np.array([tilt(q) for q in a]) if tilt else np.full(n, float(y)); return onhead(-a, yy, off), np.stack([-np.sin(np.radians(a)), 0 * a, -np.cos(np.radians(a))], 1)

class Piece:
    def __init__(s, name, limb, w=1.0): s.name, s.limb, s.w, s.parts = name, limb, w, []
    def add(s, V, F, UV, mat, pos=None, half=(99, 99), smooth=40, w=1.0, inst=None, img=None):
        s.parts.append(dict(V=np.asarray(V, float), F=[tuple(f) for f in F], UV=UV, pos=pos or UV, img=img or pos or UV, half=half if isinstance(half, list) else [half] * len(F), mat=mat, smooth=smooth, w=w, inst=inst)); return len(s.parts) - 1
    # ---------------------------------------------------------------- grids
    def grid(s, P, mat, cc=False, cr=False, out=None, w=1.0, smooth=40, seg=1.7, flip=None, half=None):
        """P rows x cols x 3. cc/cr: closed round the columns / rows. out: point, or ('d', dir) the outside is away from; default the y axis"""
        P = np.asarray(P, float); r, c = P.shape[:2]; V = P.reshape(-1, 3)
        du = np.linalg.norm(np.roll(P, -1, 1) - P, axis=2).mean(0); dv = np.linalg.norm(np.roll(P, -1, 0) - P, axis=2).mean(1)
        u = np.r_[0, np.cumsum(du)][:c + 1]; v = np.r_[0, np.cumsum(dv)][:r + 1]; U = u[c if cc else c - 1]; H = v[r if cr else r - 1]
        F, UV, PO, IM = [], [], [], []; k = max(1, int(np.ceil(U / seg))); cu, cv = c if cc else c - 1, max(r if cr else r - 1, 1)
        for j in range(r if cr else r - 1):
            for i in range(c if cc else c - 1):
                a, b, d, e = j * c + i, j * c + (i + 1) % c, ((j + 1) % r) * c + (i + 1) % c, ((j + 1) % r) * c + i
                q = min(k - 1, int((u[i] + u[i + 1]) / 2 / U * k)); f = [(a, u[i], v[j]), (b, u[i + 1], v[j]), (d, u[i + 1], v[j + 1]), (e, u[i], v[j + 1])]
                f = [z for n, z in enumerate(f) if np.linalg.norm(V[z[0]] - V[f[n - 1][0]]) > 1e-6]
                if len({z[0] for z in f}) < 3 or len(f) < 3: continue
                F.append([z[0] for z in f]); UV.append([(z[1] - q * U / k, z[2] + q * (H + .05)) for z in f]); PO.append([(z[1] - U / 2, z[2] - H / 2) for z in f]); q_ = {a: (i, j), b: (i + 1, j), d: (i + 1, j + 1), e: (i, j + 1)}; IM.append([(q_[z[0]][0] / cu, q_[z[0]][1] / cv) for z in f])
        n = np.array([np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]) for f in F]); m = np.array([V[f].mean(0) for f in F])
        if flip is None:
            d = np.tile(A3(*out[1]), (len(m), 1)) if isinstance(out, tuple) and out[0] == 'd' else m - (m * [0, 1, 0] if out is None else np.asarray(out, float)); flip = (n * d).sum() < 0
        if flip: F, UV, PO, IM = [f[::-1] for f in F], [f[::-1] for f in UV], [f[::-1] for f in PO], [f[::-1] for f in IM]
        return s.add(V, F, UV, mat, PO, half or (99 if cc else U / 2, 99 if cr else H / 2), smooth, w, img=IM)
    def sheet(s, P, t, mat, back=None, out=None, w=1.0, smooth=50, cc=False, rim=True, seg=1.7):
        """cloth or plate with thickness: P is the outside, t the thickness (inwards)"""
        P = np.asarray(P, float); n = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))
        if cc: g = np.roll(P, -1, 1) - np.roll(P, 1, 1); n = np.cross(g, np.gradient(P, axis=0))
        n = unit(n); m = P.reshape(-1, 3); d = np.tile(A3(*out[1]), (len(m), 1)) if isinstance(out, tuple) and out[0] == 'd' else m - (m * [0, 1, 0] if out is None else np.asarray(out, float))
        if (n.reshape(-1, 3) * d).sum() < 0: n = -n
        t = np.broadcast_to(np.asarray(t, float), P.shape[:2])[..., None]; Q = P - n * t; o = out
        s.grid(P, mat, out=o, w=w, smooth=smooth, cc=cc, seg=seg)
        if back: s.grid(Q, mat if back is True else back, out=o, w=w * .6, smooth=smooth, cc=cc, seg=seg); p = s.parts[-1]; [p.__setitem__(k, [f[::-1] for f in p[k]]) for k in ('F', 'UV', 'pos', 'img')]
        if rim:
            if cc: loops = [(P[0], Q[0]), (P[-1], Q[-1])]
            else:
                edge = lambda X: np.vstack([X[0], X[1:, -1], X[-1, -2::-1], X[-2:0:-1, 0]]); loops = [(edge(P), edge(Q))]
            mid = P.reshape(-1, 3).mean(0)
            for k, (a, b) in enumerate(loops):
                ref = mid if not cc else None; G = np.stack([a, b]); s.grid(G, mat, cc=True, w=w * .7, smooth=60, out=ref if not cc else None, flip=None if not cc else False, half=(99, 99))
                if cc:  # outside of a rim = away from the middle of the sheet, along the rows
                    p = s.parts[-1]; f = p['F'][0]; v = p['V']; nn = np.cross(v[f[1]] - v[f[0]], v[f[2]] - v[f[0]]); dirn = P[0] - P[1] if k == 0 else P[-1] - P[-2]
                    if nn @ dirn.mean(0) < 0: [p.__setitem__(q, [z[::-1] for z in p[q]]) for q in ('F', 'UV', 'pos', 'img')]
        return n
    # ---------------------------------------------------------------- strips, tubes, turned shapes
    def strap(s, P, N, wd, t, mat, closed=True, crown=.0, w=1.0, ends=True, wv=None):
        """flat band lying on a surface: path P, outward normals N"""
        P, N = np.asarray(P, float), unit(N); T = np.roll(P, -1, 0) - np.roll(P, 1, 0)
        if not closed: T[0], T[-1] = P[1] - P[0], P[-1] - P[-2]
        W = unit(np.cross(unit(T), N)); wd = np.broadcast_to(np.asarray(wd, float), len(P))[:, None]; h = wd / 2
        rows = [P - W * h, P - W * h * .97 + N * t] + ([P + N * (t + crown)] if crown else []) + [P + W * h * .97 + N * t, P + W * h]
        G = np.stack(rows); k = s.grid(G, mat, cc=closed, w=w, smooth=50, flip=None, out=P.mean(0) if closed else None); p = s.parts[k]
        f = p['F'][len(p['F']) // 2]; v = p['V']; n = np.cross(v[f[1]] - v[f[0]], v[f[2]] - v[f[0]])  # check the way it faces against N
        mid = v[list(f)].mean(0); j = np.argmin(((P - mid) ** 2).sum(1))
        if n @ N[j] < 0: [p.__setitem__(q, [z[::-1] for z in p[q]]) for q in ('F', 'UV', 'pos', 'img')]
        if not closed and ends:
            for i, sg in ((0, -1), (-1, 1)): s.poly(G[:, i], mat, unit(T[i]) * sg, w=.5)
        return k
    def tube(s, P, r, mat, n=6, closed=False, caps=True, w=1.0, up=None, flat=1.0):
        P = np.asarray(P, float); T = np.roll(P, -1, 0) - np.roll(P, 1, 0)
        if not closed: T[0], T[-1] = P[1] - P[0], P[-1] - P[-2]
        T = unit(T); r = np.broadcast_to(np.asarray(r, float), len(P)); u = A3(*up) if up is not None else (A3(0, 1, 0) if abs(T[0][1]) < .8 else A3(0, 0, 1)); X = []
        for t in T: u = unit(u - t * (u @ t)); X.append((u, np.cross(t, u)))
        a = np.linspace(0, 2 * pi, n, endpoint=False); G = np.stack([[p + (x * cos(q) * flat + y * sin(q)) * k for p, (x, y), k in zip(P, X, r)] for q in a])
        k = s.grid(G, mat, cc=closed, cr=True, w=w, smooth=60, flip=False); p = s.parts[k]; f = p['F'][0]; v = p['V']; n_ = np.cross(v[f[1]] - v[f[0]], v[f[2]] - v[f[0]])
        if n_ @ (v[list(f)].mean(0) - (P[0] + P[1]) / 2) < 0: [p.__setitem__(q, [z[::-1] for z in p[q]]) for q in ('F', 'UV', 'pos', 'img')]
        if caps and not closed:
            for i, sg in ((0, -1), (-1, 1)):
                if r[i] > .006: s.poly(G[:, i], mat, T[i] * sg, w=.6)
        return k
    def poly(s, V, mat, nrm, w=1.0):
        V = np.asarray(V, float); B = basis(nrm, (0, 1, 0) if abs(unit(nrm)[1]) < .9 else (0, 0, 1)); q = V @ B[:, :2]; q = q - q.min(0); f = list(range(len(V))); n = np.cross(V[1] - V[0], V[2] - V[0])
        area = sum(np.cross(V[i] - V[0], V[(i + 1) % len(V)] - V[0]) for i in range(len(V)))
        if area @ A3(*nrm) < 0: f = f[::-1]
        c = q.mean(0); return s.add(V, [f], [[tuple(q[i]) for i in f]], mat, [[tuple(q[i] - c) for i in f]], (99, 99), 30, w)
    def lathe(s, prof, mat, c=(0, 0, 0), M=np.eye(3), n=14, w=1.0, a0=0, a1=360, smooth=40):
        """prof: (radius, height) list along the local y axis; M turns it"""
        full = a1 - a0 >= 360; a = np.radians(np.linspace(a0, a1, n, endpoint=not full)); G = np.stack([[(r * cos(q), h, r * sin(q)) for q in a] for r, h in prof]) @ np.asarray(M).T + A3(*c)
        ax = np.asarray(M) @ A3(0, 1, 0); k = s.grid(G, mat, cc=full, flip=False, w=w, smooth=smooth); p = s.parts[k]; tot = 0
        for f in p['F']:
            v = p['V'][list(f)]; m = v.mean(0) - A3(*c); m = m - ax * (m @ ax); tot += np.cross(v[1] - v[0], v[2] - v[0]) @ (m + ax * 1e-9)
        if abs(tot) < 1e-9: tot = 1
        if tot < 0: [p.__setitem__(q, [z[::-1] for z in p[q]]) for q in ('F', 'UV', 'pos', 'img')]
        return k
    def ball(s, c, r, mat, n=8, m=5, w=1.0, sq=1.0): a = np.linspace(-pi / 2, pi / 2, m + 1); return s.lathe([(max(cos(q) * r, 0), sin(q) * r * sq) for q in a], mat, c, np.eye(3), n, w, smooth=80)
    def again(s, k, M=np.eye(3), c=(0, 0, 0), about=(0, 0, 0), mirror=False):
        """the same part once more (shares its picture)"""
        p = s.parts[k]; V = (p['V'] - A3(*about)) @ (np.asarray(M, float) * ([[-1, 1, 1]] if mirror else 1)).T + A3(*c); rev = (lambda L: [z[::-1] for z in L]) if mirror else (lambda L: L)
        s.parts.append(dict(p, V=V, F=rev(p['F']), UV=rev(p['UV']), pos=rev(p['pos']), img=rev(p['img']), inst=p['inst'] if p['inst'] is not None else k, rev=mirror)); return len(s.parts) - 1
    # ---------------------------------------------------------------- blocks
    def rbox(s, c, size, mat, M=np.eye(3), b=.03, seg=2, puff=0., w=1.0, taper=0., skip=(), shape=None, cuts=0):
        """rounded block; local z- is its front. puff: pillow, taper: narrower at the top. skip: hidden sides e.g. ('z+',)"""
        size = A3(*size); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.)
        for v in bm.verts: v.co = [v.co[i] * size[i] for i in range(3)]
        if b: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(b, size.min() * .45), segments=seg, affect='EDGES', profile=.5)
        if puff or cuts: bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > max(size) * .3], cuts=cuts or 2, use_grid_fill=True)
        bm.normal_update(); V = np.array([v.co[:] for v in bm.verts]); bm.verts.index_update(); F, UV, PO, HA = [], [], [], []; h = size / 2
        for f in bm.faces:
            n = np.array(f.normal); k = int(np.argmax(np.abs(n) / 1)); sg = 1 if n[k] > 0 else -1
            if ('xyz'[k] + '+-'[sg < 0]) in skip and abs(n[k]) > .9: continue
            i, j = [(2, 1), (0, 2), (0, 1)][k]; idx = [v.index for v in f.verts]; off = (k * 2 + (sg > 0)) * 50.
            F.append(idx); PO.append([(V[q][i], V[q][j]) for q in idx]); UV.append([((V[q][i] + off) * 1, V[q][j]) for q in idx]); HA.append((h[i], h[j]))
        bm.free(); X = V.copy()
        if puff: a = V / h; X = V + np.stack([np.zeros(len(V)), np.zeros(len(V)), np.sign(V[:, 2]) * puff * (1 - np.clip(a[:, 0], -1, 1) ** 2) * (1 - np.clip(a[:, 1], -1, 1) ** 2) * (np.abs(a[:, 2]) > .5)], 1)
        if taper: X[:, 0] *= 1 - taper * (X[:, 1] / size[1] + .5)
        if shape: X = shape(X)
        X = X @ np.asarray(M, float).T + A3(*c); G = [np.cross(X[f[1]] - X[f[0]], X[f[2]] - X[f[0]]) for f in F[:1]]
        if np.linalg.det(np.asarray(M, float)) < 0: F, UV, PO = [f[::-1] for f in F], [f[::-1] for f in UV], [f[::-1] for f in PO]
        return s.add(X, F, UV, mat, PO, HA, 32, w)
    def rivet(s, c, nrm, r=.022, mat=None, h=.55): return s.lathe([(r, 0), (r * .8, r * h), (0, r * h * 1.45)], mat or M('metal', MET), c, basis(nrm)[:, [0, 2, 1]] * [1, 1, -1], 6, .8, smooth=70)
    def buckle(s, c, M_, w=.13, h=.12, mat=None):
        """square buckle lying on a strap: M_ columns = along the strap, across, out"""
        mat = mat or M('metal', MET); X = np.asarray(M_, float); q = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
        s.tube([A3(*c) + X @ A3(a, b_, .014) for a, b_ in q], .013, mat, 4, closed=True, w=.8); s.tube([A3(*c) + X @ A3(-w / 2, 0, .02), A3(*c) + X @ A3(w / 2 + .01, 0, .022)], .009, mat, 4, w=.6, caps=False)

# -------------------------------------------------------------------- materials (nodes)
MATS = {}
def M(kind, col=GREY, tint=0, **k):
    key = kind + col + str(tint) + ''.join(f'{a}{b}' for a, b in sorted(k.items()))
    if key not in MATS: MATS[key] = (kind, col, tint, k)
    return key
def lin(h): c = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255; return tuple(np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)) + (1.,)
class X:  # small arithmetic on sockets
    t = None
    def __init__(s, k): s.k = k
    @staticmethod
    def math(op, *a, clamp=False):
        n = X.t.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
        for i, v in enumerate(a):
            if isinstance(v, X): X.t.links.new(v.k, n.inputs[i])
            else: n.inputs[i].default_value = float(v)
        return X(n.outputs[0])
    def __add__(s, o): return X.math('ADD', s, o)
    __radd__ = __add__
    def __mul__(s, o): return X.math('MULTIPLY', s, o)
    __rmul__ = __mul__
    def __sub__(s, o): return X.math('SUBTRACT', s, o)
    def __rsub__(s, o): return X.math('SUBTRACT', o, s)
    def __truediv__(s, o): return X.math('DIVIDE', s, o)
    def __pow__(s, o): return X.math('POWER', s, o)
    def abs(s): return X.math('ABSOLUTE', s)
    def sin(s): return X.math('SINE', s)
    def fr(s): return X.math('FRACT', s)
    def fl(s): return X.math('FLOOR', s)
    def min(s, o): return X.math('MINIMUM', s, o)
    def max(s, o): return X.math('MAXIMUM', s, o)
    def cl(s): return X.math('ADD', s, 0, clamp=True)
    def ss(s, a, b):
        n = X.t.nodes.new('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP'; X.t.links.new(s.k, n.inputs[0]); n.inputs[1].default_value = a; n.inputs[2].default_value = b
        if a > b: n.inputs[1].default_value = b; n.inputs[2].default_value = a; n.inputs[3].default_value = 1; n.inputs[4].default_value = 0
        return X(n.outputs[0])
def vec(x, y, z=0):
    n = X.t.nodes.new('ShaderNodeCombineXYZ')
    for i, v in enumerate((x, y, z)):
        if isinstance(v, X): X.t.links.new(v.k, n.inputs[i])
        else: n.inputs[i].default_value = v
    return n.outputs[0]
def uvs(name): n = X.t.nodes.new('ShaderNodeUVMap'); n.uv_map = name; q = X.t.nodes.new('ShaderNodeSeparateXYZ'); X.t.links.new(n.outputs[0], q.inputs[0]); return X(q.outputs[0]), X(q.outputs[1])
def noise(v, scale, det=3, rough=.55):
    n = X.t.nodes.new('ShaderNodeTexNoise'); X.t.links.new(v, n.inputs['Vector']); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = rough; return X(n.outputs[0])
def objv(): n = X.t.nodes.new('ShaderNodeTexCoord'); return n.outputs['Object']
def mix(a, b, f):
    n = X.t.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'; X.t.links.new(f.k, n.inputs[0]) if isinstance(f, X) else setattr(n.inputs[0], 'default_value', f)
    for i, v in ((6, a), (7, b)):
        if isinstance(v, str): n.inputs[i].default_value = lin(v)
        else: X.t.links.new(v, n.inputs[i])
    return n.outputs[2]
def mul(c, f):
    n = X.t.nodes.new('ShaderNodeVectorMath'); n.operation = 'SCALE'
    if isinstance(c, str): n.inputs[0].default_value = lin(c)[:3]
    else: X.t.links.new(c, n.inputs[0])
    if isinstance(f, X): X.t.links.new(f.k, n.inputs['Scale'])
    else: n.inputs['Scale'].default_value = f
    return n.outputs[0]

def shade(kind, col, tint, k):
    """-> colour socket, height (studs), roughness, metal, tint, bevel radius, edge wear"""
    o = objv(); u, v = uvs('src'); px, py = uvs('pos'); hx, hy = uvs('half'); d = (hx - px.abs()).min(hy - py.abs()); dl = hy - py.abs()
    mott = noise(o, 5, 3); fine = noise(o, 38, 2)
    def stitches(at=.036, along=None, both=True):
        a = (u if along is None else along); line = (d - at).abs().ss(.0095, .004); dash = ((a * 13).fr() - .5).abs().ss(.40, .30)
        inner = (d - at - .003).ss(-.001, .002); return line * dash
    if kind in ('cloth', 'knit', 'canvas'):
        f = k.get('fold', 1.); a, b = k.get('dir', (1.3, 7)); q = noise(vec(u * a, v * b, k.get('seed', 0)), 1., 3, .5); q2 = noise(vec(u * a * 2.3 + 7, v * b * .9), 1.6, 2)
        ridge = 1 - (q - .5).abs() * 3.2; H = (ridge * .019 + q2 * .015) * f
        if kind == 'knit': p = 26.; rib = ((v if k.get('rib', 'v') == 'v' else u) * p * 6.283).sin(); H = H + rib * .0045 + ((u + v) * 60 * 6.283).sin() * .001; tone = rib * .10
        else: g = k.get('weave', 34.); wv = (u * g * 6.283).sin() * (v * g * 6.283).sin(); H = H + wv * (.0022 if kind == 'canvas' else .0011); tone = wv * (.05 if kind == 'canvas' else .02)
        c = (ridge.cl() * .46 + .60 + tone) * (mott * .28 + .86) * (fine * .16 + .92)
        if k.get('stitch', 1):
            s_ = stitches(k.get('at', .036)); groove = (d - k.get('at', .036)).abs().ss(.020, .0); H = H - groove * .006 + s_ * .007 + d.ss(0, .03) * .004; c = c * (1 - groove * .22) * (1 + s_ * .55)
        if k.get('trim'): m_ = d.ss(k['trim'] + .004, k['trim'] - .004); H = H + m_ * .008; c = c * (1 - m_ * .38) * (1 - (d - k['trim'] - .006).abs().ss(.012, 0) * .3)
        dirt = noise(o, 2.2, 4).ss(.52, .75); return mul(col, c * (1 - dirt * .16)), H, .92, 0, tint, .012, .06
    if kind == 'wrap':  # bandage turns lying over each other; v runs over the turns
        n_ = k.get('p', 9.); ang = noise(vec(u * 1.1, k.get('seed', 0)), 1.2, 1) - .5; t = v * n_ + (u * 2.1 + k.get('seed', 0)).sin() * .22 + ang * 1.3; fr_ = t.fr(); id_ = t.fl(); lap = fr_.ss(0, .10); H = (1 - fr_) * .010 + lap * .012
        cr = noise(vec(u * 5, v * 60), 1., 3); H = H + cr * .006; tn = ((id_ * 12.9898).sin() * 43758.5).fr(); shd = fr_.ss(.72, 1.) * .34 + (1 - lap) * .42
        c = (1 - shd) * (tn * .14 + .90) * (cr * .22 + .88) * (mott * .3 + .85); dirt = noise(o, 3, 4).ss(.50, .72); return mix(mul(col, c), mul('#8a7355', c), dirt * k.get('dirt', .28)), H, .95, 0, tint, .012, .04
    if kind == 'leather':
        g = noise(o, 60, 2); big = noise(o, 7, 4); H = (g - .5) * .0035 + (big - .5) * .010; c = (big * .5 + .74) * (g * .22 + .89); wear = noise(o, 9, 5).ss(.55, .72)
        c = c * (1 + wear * .22); s_ = None
        if k.get('stitch', 1): s_ = stitches(k.get('at', .030)); gr = (d - k.get('at', .030)).abs().ss(.016, 0); H = H - gr * .006 + s_ * .008; c = c * (1 - gr * .32)
        cc = mul(col, c)
        if s_: cc = mix(cc, '#b79d74', s_ * .75)
        if k.get('holes'): q = ((u * k['holes']).fr() - .5) / k['holes']; ho = (q * q + py * py) ** .5; m_ = ho.ss(.015, .010); H = H - m_ * .012; cc = mix(cc, '#17110d', m_)
        return cc, H, .62 + 0 * 1, 0, tint, .014, .32
    if kind == 'metal':
        s1 = noise(vec(u * 3, v * 46), 1., 4); big = noise(o, 5, 4); pit = noise(o, 26, 3); H = (big - .5) * .006 + pit.ss(.58, .75) * -.0035; c = (big * .36 + .80) * (s1 * .18 + .90) * (1 - pit.ss(.60, .78) * .35)
        cc = mul(col, c); ru = noise(o, 4, 6, .7).ss(.60, .74); cc = mix(cc, '#54402f', ru * k.get('rust', .30))
        if k.get('trim'): m_ = (d - k['trim']).abs().ss(.012, .004); H = H - m_ * .010; cc = mix(cc, '#26231f', m_ * .75)
        if k.get('vents'): q = ((px.abs() * k['vents']).fr() - .5).abs(); m_ = q.ss(.24, .18) * (py.abs()).ss(k.get('vh', .10), k.get('vh', .10) - .02) * px.abs().ss(k.get('vw', .3), k.get('vw', .3) - .02); H = H - m_ * .03; cc = mix(cc, '#0d0c0c', m_)
        return cc, H, X.math('ADD', big * -.25 + .60, pit * .10), .60, tint, .016, .85
    if kind == 'paint':  # lacquer, painted or glazed
        big = noise(o, 4, 4); chip = noise(o, 11, 6, .7).ss(.63, .67) * k.get('chip', .5); H = (big - .5) * .005 - chip * .003; cc = mul(col, big * .30 + .84)
        if k.get('trim'): m_ = d.ss(k['trim'] + .004, k['trim'] - .004); cc = mix(cc, k.get('tcol', '#c9a24a'), m_ * .9); H = H + m_ * .005
        return mix(cc, k.get('under', '#4a3524'), chip), H, k.get('rough', .34) + 0 * 1, 0, tint, .014, .30
    if kind == 'wood':
        a, b = (u, v) if k.get('dir', 'u') == 'u' else (v, u); n_ = noise(vec(a * 1.6, b * 13, k.get('seed', 0)), 1., 4); ring_ = ((n_ * 5 + b * 9) * 6.283).sin(); H = n_ * .010 + ring_ * .0025; c = (n_ * .55 + .70) * (ring_ * .08 + .95) * (mott * .25 + .87); return mul(col, c), H, .70, 0, tint, .014, .30
    if kind == 'rope':
        n_ = k.get('p', 9.); w_ = k.get('n', 1.); t = (u * n_ + v * k.get('q', 12.)).fr(); b_ = (t - .5).abs() * 2; H = (1 - b_ * b_) * k.get('h', .016); hair = noise(vec(u * 30, v * 30), 1., 3); H = H + hair * .003; return mul(col, (1 - b_ ** 3 * .55) * (hair * .3 + .84) * (mott * .3 + .85)), H, .93, 0, tint, .004, .05
    if kind == 'paper':
        n_ = noise(o, 18, 4); H = n_ * .004 + (noise(o, 3, 3) - .5) * .012; age = noise(o, 3, 5).ss(.5, .75); cc = mix(mul(col, n_ * .18 + .90), '#a48a5d', (d.ss(.05, 0) * .55 + age * .30).cl() if k.get('edge', 1) else age * .3)
        if k.get('lines'): q = (v * k['lines']).fr(); m_ = (q - .5).abs().ss(.10, .03) * d.ss(.03, .05); cc = mix(cc, '#8c7b5e', m_ * .5)
        if k.get('ink'):  # brush columns, no real writing
            q = noise(vec(px * 24 + 3, py * 15, k['ink'] * 7.3), 1., 1); col_ = px.abs().ss(.36 * k.get('iw', .12) + .02, .36 * k.get('iw', .12)); m_ = q.ss(.53, .57) * col_ * (hy - py.abs()).ss(.05, .07); cc = mix(cc, k.get('icol', '#201c1b'), m_ * .88)
            fr_ = (d - .022).abs().ss(.007, .003); cc = mix(cc, k.get('icol', '#201c1b'), fr_ * .6)
        return cc, H, .90, 0, tint, .006, .05
    if kind == 'glass':
        g = noise(o, 3, 2); return mul(col, g * .4 + .8), g * .001, .08, .35, tint, .006, .05
    if kind == 'clay':
        big = noise(o, 3, 5); g = noise(o, 45, 2); band = ((py if k.get('vert', 1) else px) * 44 + big * 3).sin(); H = band * .0025 + (g - .5) * .004 + (big - .5) * .02; c = (big * .5 + .74) * (g * .16 + .92) * (band * .04 + .97); return mix(mul(col, c), '#5b4632', noise(o, 1.6, 4).ss(.52, .74) * .5), H, .80, 0, tint, .02, .22
    if kind == 'bone':
        g = noise(vec(u * 3, v * 22), 1., 4); H = g * .005; return mix(mul(col, g * .3 + .82), '#7c6342', (d.ss(.05, 0) * .5 + noise(o, 7, 3).ss(.5, .7) * .4).cl()), H, .48, 0, tint, .01, .1
    if kind == 'feather':
        a = py.abs(); barb = ((u * 34 - a * 26) * 6.283).sin(); H = barb * .002 + a.ss(.012, 0) * .010; tip = (px / hx).ss(.35, .6); return mix(mul(col, barb * .10 + .90), k.get('tip', '#2d2a2b'), tip * .9), H, .8, 0, tint, .004, .0
    if kind == 'straw':
        a = noise(vec(u * 46, v * 2.5), 1., 3); st = ((u * k.get('n', 22.)) * 6.283).sin().abs(); rg = ((v * k.get('p', 7.)).fr() - .5).abs().ss(.40, .50); H = st * .008 + a * .008 - rg * .010; return mix(mul(col, (a * .55 + .62) * (st * .22 + .80) * (1 - rg * .42)), '#5e4524', noise(o, 2.4, 4).ss(.52, .75) * .45), H, .90, 0, tint, .008, .05
    raise KeyError(kind)

OUT = {}; SC = {}
def nodes(key):
    kind, col, tint, k = MATS[key]; m = bpy.data.materials.new(key[:50]); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); X.t = t; L = t.links.new
    c, H, ro, me, ti, bev, wear = shade(kind, col, tint, k)
    if 'sc' in k:   # sculpted part: fine height and painted light from the fine surface (picture laid over img)
        S = SC[k['sc']]; iu = t.nodes.new('ShaderNodeUVMap'); iu.uv_map = 'img'
        def pic(a, n): im_ = bpy.data.images.new(f"{k['sc']}{n}", a.shape[1], a.shape[0], alpha=True, float_buffer=True, is_data=True); im_.alpha_mode = 'CHANNEL_PACKED'; im_.pixels.foreach_set(a.astype('f4').ravel()); q = t.nodes.new('ShaderNodeTexImage'); q.image = im_; q.extension = 'REPEAT' if S['cc'] else 'EXTEND'; q.interpolation = 'Cubic'; L(iu.outputs[0], q.inputs[0]); return q
        q = pic(S['hs'], 'h'); sp = t.nodes.new('ShaderNodeSeparateColor'); L(q.outputs[0], sp.inputs[0]); H = H * k.get('grain', .6) + (X(sp.outputs[0]) - .5) * S['amp']; c = mul(c, X(sp.outputs[1]) * 2)
        if S['paint'] is not None:
            q = pic(S['paint'], 'p'); mv = t.nodes.new('ShaderNodeVectorMath'); mv.operation = 'MULTIPLY'; L(c, mv.inputs[0]); L(q.outputs[0], mv.inputs[1]); c = mv.outputs[0]; ti = X(q.outputs[1]) + 0
    V = lambda q: q if isinstance(q, X) else X.math('ADD', q, 0)
    bn = t.nodes.new('ShaderNodeBevel'); bn.samples = 6; bn.inputs[0].default_value = bev; bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 1.; bu.inputs['Distance'].default_value = 1.; L(V(H).k, bu.inputs['Height']); L(bn.outputs[0], bu.inputs['Normal'])
    ao = t.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 12; ao.only_local = True; ao.inputs['Distance'].default_value = .30
    ge = t.nodes.new('ShaderNodeNewGeometry'); dt = t.nodes.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; L(bn.outputs[0], dt.inputs[0]); L(ge.outputs['Normal'], dt.inputs[1]); edge = (1 - X(dt.outputs['Value'])).ss(.02, .16) * (noise(objv(), 14, 4) * 1.5 - .25).cl()
    a = X(ao.outputs['AO']); a = a * a * .28 + a * .37 + .35; c2 = mul(c, a * (1 + edge * wear)) if wear else mul(c, a)
    em = t.nodes.new('ShaderNodeEmission'); L(c2, em.inputs[0]); e2 = t.nodes.new('ShaderNodeEmission'); L(vec(V(ro), V(me), V(ti)), e2.inputs[0]); bs = t.nodes.new('ShaderNodeBsdfDiffuse'); L(bu.outputs[0], bs.inputs['Normal'])
    o = t.nodes.new('ShaderNodeOutputMaterial'); im = t.nodes.new('ShaderNodeTexImage'); t.nodes.active = im; OUT[key] = (m, o, em, e2, bs, im); return m

# -------------------------------------------------------------------- one set
def mesh(name, parts, uv=None, offs=None):
    me = bpy.data.meshes.new(name); V, F, mi, keys, n = [], [], [], [], 0
    for i, p in enumerate(parts):
        V.append(p['V'] + (offs[i] if offs is not None else 0)); F += [[q + n for q in f] for f in p['F']]; n += len(p['V'])
        if p['mat'] not in keys: keys.append(p['mat'])
        mi += [keys.index(p['mat'])] * len(p['F'])
    V = np.vstack(V); me.from_pydata([(a, -c, b) for a, b, c in V.tolist()], [], F); me.polygons.foreach_set('material_index', mi)
    for lay in ('src', 'pos', 'half', 'img'):
        a = np.array([q for p in parts for f, h in zip(p[{'src': 'UV', 'img': 'img'}.get(lay, 'pos')], p['half']) for q in (f if lay != 'half' else [h] * len(f))], float); me.uv_layers.new(name=lay).data.foreach_set('uv', a.ravel())
    e = {}
    me.shade_smooth(); me.update()
    bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); sm_ = [p['smooth'] for p in parts for _ in p['F']]
    for ed in bm.edges:
        fs = ed.link_faces; ed.smooth = len(fs) == 2 and fs[0].normal.angle(fs[1].normal, 0) < rad(sm_[fs[0].index])
    bm.to_mesh(me); bm.free(); return me, keys

def build(tag, pieces, size=1024, samples=20):
    t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; OUT.clear()
    parts, offs, own, base = [], [], [], []
    for i, pc in enumerate(pieces):
        base.append(len(parts))
        for p in pc.parts: parts.append(p); offs.append(A3(8. * i, 0, 0)); own.append(i)
    me, keys = mesh('all', parts, offs=offs); ob = bpy.data.objects.new('all', me); sc.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    # atlas: every part brings its own flat chart in studs
    ch = []; dead = []
    for i, p in enumerate(parts):
        w = p['w'] * pieces[own[i]].w
        for f in p['UV']: ch += [(a * w + 40. * i, b * w) for a, b in f]; dead += [p['inst'] is not None]
    at = me.uv_layers.new(name='atlas'); at.data.foreach_set('uv', np.array(ch, float).ravel()); me.uv_layers.active = at; at.active_render = True
    for i, p in enumerate(me.polygons): p.hide = dead[i]; p.select = not dead[i]
    bpy.context.scene.tool_settings.use_uv_select_sync = True
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.select_all(action='SELECT') if False else None
    bpy.ops.uv.pack_islands(rotate=True, scale=True, margin_method='FRACTION', margin=.0035, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT')
    at = me.uv_layers['atlas']; uv = np.zeros(len(me.loops) * 2); at.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    cnt = [sum(len(f) for f in p['F']) for p in parts]; st = np.r_[0, np.cumsum(cnt)]; used = 0
    A = []
    for i, p in enumerate(parts):
        if p['inst'] is not None:
            j = base[own[i]] + p['inst']; src = uv[st[j]:st[j + 1]]
            if p.get('rev'):
                q, k = [], 0
                for f in p['F']: q.append(src[k:k + len(f)][::-1]); k += len(f)
                src = np.vstack(q)
            uv[st[i]:st[i + 1]] = src
        A.append(uv[st[i]:st[i + 1]].copy())
    bake = uv.copy()
    for i, p in enumerate(parts):
        if p['inst'] is not None: bake[st[i]:st[i + 1], 0] += 3
    at.data.foreach_set('uv', bake.ravel()); at.active_render = True
    for p in me.polygons: p.hide = False
    live = [i for i, p in enumerate(parts) if p['inst'] is None]; ex = np.vstack([A[i] for i in live])
    print('SET', tag, 'uv', ex.min(0).round(3), ex.max(0).round(3), 'verts', len(me.vertices), flush=True)
    for k in keys: me.materials.append(nodes(k))
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = False; sc.render.bake.margin = 8; sc.render.bake.margin_type = 'EXTEND'; sc.cycles.max_bounces = 0
    sc.view_settings.view_transform = 'Standard'
    maps = {}
    for what, slot in (('color', 2), ('orm', 3), ('normal', 4)):
        img = bpy.data.images.new(tag + what, size, size, alpha=False, float_buffer=True, is_data=True); img.generated_color = (.5, .5, 1, 1) if what == 'normal' else (.3, .3, .3, 1)
        for k in keys: m, o, *q = OUT[k]; m.node_tree.links.new(OUT[k][slot].outputs[0], o.inputs[0]); OUT[k][5].image = img; m.node_tree.nodes.active = OUT[k][5]
        bpy.ops.object.bake(type='NORMAL' if what == 'normal' else 'EMIT', use_clear=True, margin=8); a = np.zeros(size * size * 4, 'f4'); img.pixels.foreach_get(a); maps[what] = a.reshape(size, size, 4)[..., :3].astype(float)
        print(what, round(time.time() - t0, 1), flush=True)
    c = np.clip(maps['color'], 0, 1); c = np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
    l = (c * [.30, .59, .11]).sum(-1, keepdims=True); c = np.clip(l + (c - l) * .80, 0, 1) ** .97 * [1., .985, .945]   # Kurai's light adds colour and contrast
    orm = np.clip(maps['orm'], 0, 1); N = maps['normal']
    def save(n, a, ch_=3):
        im = bpy.data.images.new(n, size, size, alpha=ch_ == 4, is_data=True); q = np.ones((size, size, 4), 'f4'); q[..., :a.shape[-1]] = a; im.alpha_mode = 'CHANNEL_PACKED'; im.pixels.foreach_set(q.ravel()); im.filepath_raw = f'{R}/models/{tag}_{n}.png'; im.file_format = 'PNG'; im.save()
    save('color', np.dstack([c, orm[..., 2]]), 4); save('normal', N); save('rough', np.repeat(orm[..., :1], 3, 2)); save('metal', np.repeat(orm[..., 1:2], 3, 2))
    bpy.data.objects.remove(ob); info = {}; obs = []
    for i, pc in enumerate(pieces):
        ps = parts[base[i]:base[i] + len(pc.parts)]; m2, _ = mesh(pc.name, ps); a = np.vstack(A[base[i]:base[i] + len(pc.parts)])
        for q in ('src', 'pos', 'half', 'img'): m2.uv_layers.remove(m2.uv_layers[q])
        m2.uv_layers.new(name='atlas').data.foreach_set('uv', a.ravel()); V = np.vstack([p['V'] for p in ps]); lo, hi = V.min(0), V.max(0); ce = (lo + hi) / 2; m2.materials.clear()
        co = np.zeros(len(m2.vertices) * 3); m2.vertices.foreach_get('co', co); co = co.reshape(-1, 3) - [ce[0], -ce[2], ce[1]]; m2.vertices.foreach_set('co', co.ravel()); m2.update()
        tris = sum(len(f) - 2 for p in ps for f in p['F']); o = bpy.data.objects.new(pc.name, m2); sc.collection.objects.link(o); obs.append(o); info[pc.name] = dict(limb=pc.limb, center=ce.tolist(), size=(hi - lo).tolist(), tris=tris, set=tag)
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]; bpy.ops.export_scene.gltf(filepath=f'{R}/models/{tag}.glb', export_format='GLB', use_selection=True, export_materials='NONE', export_normals=True, export_apply=False)
    json.dump(info, open(f'{R}/models/{tag}.json', 'w'), indent=1); print({k: v['tris'] for k, v in info.items()}, 'seconds', round(time.time() - t0), flush=True); return info

# -------------------------------------------------------------------- picture on a dressed dummy
CEN = {'Torso': (0, 0, 0), 'Head': (0, 1.5, 0), 'Left Arm': (-1.5, 0, 0), 'Right Arm': (1.5, 0, 0), 'Left Leg': (-.5, -2, 0), 'Right Leg': (.5, -2, 0)}
def preview(tag, info, wear, tint=(.55, .28, .22), views=((25, 6), (205, 6)), px=(330, 430), out=None, res=12, only=None, vest=True, tints=None, foc=None, per=8, bg=(.42, .50, .62), extra=None):
    """wear: name -> list of (part, limb, turn180). One column per name, dressed in the chunin vest; second dummy without vest when vest = 'both'"""
    sc = bpy.context.scene
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    def simple(name, col=None, img=None, tin=None, nrm=None, orm=None):
        m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .8; L = m.node_tree.links.new
        if col: b.inputs['Base Color'].default_value = (*col, 1)
        if img:
            t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); t.image.alpha_mode = 'CHANNEL_PACKED'; mx = m.node_tree.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; L(t.outputs[1], mx.inputs[0]); L(t.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*tin, 1); L(mx.outputs[2], b.inputs['Base Color'])
        if nrm:
            t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(nrm); t.image.colorspace_settings.name = 'Non-Color'; q = m.node_tree.nodes.new('ShaderNodeNormalMap'); L(t.outputs[0], q.inputs[1]); L(q.outputs[0], b.inputs['Normal'])
        if orm:
            for f, s in (('rough', 'Roughness'), ('metal', 'Metallic')): t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(orm % f); t.image.colorspace_settings.name = 'Non-Color'; L(t.outputs[0], b.inputs[s])
        return m
    skin = simple('skin', (.72, .47, .34)); dark = simple('dark', (.05, .05, .06))
    def load(path):
        bpy.ops.object.select_all(action='DESELECT'); bpy.ops.import_scene.gltf(filepath=path); r = {}
        for o in list(bpy.context.selected_objects):
            if o.type == 'MESH': r[o.name.split('.')[0]] = o.data
        for o in list(bpy.context.selected_objects): bpy.data.objects.remove(o)
        return r
    H = {}; C = {}
    for f in ('hq', 'hq2', 'hq4'): C.update(json.load(open(f'{CL}/{f}_parts.json')))
    kit = {}
    for s_, T in dict(v=(.30, .34, .22), c=(.13, .15, .15), g=(1, 1, 1), f=(.7, .65, .55)).items():
        mt = simple('hq' + s_, img=f'{CL}/hq_{s_}_color_game.png', tin=T, nrm=f'{CL}/hq_{s_}_normal.png')
        for n, d in load(f'{CL}/hq_{s_}.glb').items(): kit[n] = (d, mt)
    mine = load(f'{R}/models/{tag}.glb'); mats = {}
    def tinted(n):
        c = tuple((tints or {}).get(n, tint))
        if c not in mats: mats[c] = simple('new%d' % len(mats), img=f'{R}/models/{tag}_color.png', tin=c, nrm=f'{R}/models/{tag}_normal.png', orm=f'{R}/models/{tag}_%s.png')
        return mats[c]
    new = None; put = lambda d, m, pos, turn, x: None
    def place(d, m, c, limb, turn, x):
        o = bpy.data.objects.new('p', d); sc.collection.objects.link(o)
        if m: o.data = d; (d.materials.clear(), d.materials.append(m))
        p = A3(*c); p = ry(180) @ p if turn else p; p = p + CEN[limb]; o.location = (p[0] + x, -p[2], p[1]); o.rotation_mode = 'XYZ'; o.rotation_euler = (0, 0, pi if turn else 0); return o
    cube = bpy.data.meshes.new('c'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.); bm.to_mesh(cube); bm.free(); cube.materials.append(skin); head = bpy.data.meshes.new('h')
    g = Piece('h', 'Head'); y = np.linspace(-.6, .6, 13); g.lathe([(float(headr(q)) if abs(q) < .599 else .0, q) for q in y], 'x', n=24); hv = g.parts[0]; head.from_pydata([(a, -c, b) for a, b, c in hv['V'].tolist()], [], hv['F']); head.shade_smooth(); head.materials.append(skin)
    names = [n for n in wear if not only or n in only]; rows = 2 if vest == 'both' else 1; cols = []
    for i, n in enumerate(names):
        for r in range(rows):
            x = (i * rows + r) * 18.; thick = r == 0 and vest
            for l, s_ in (('Torso', (2, 2, 1)), ('Left Arm', (1, 2, 1)), ('Right Arm', (1, 2, 1)), ('Left Leg', (1, 2, 1)), ('Right Leg', (1, 2, 1))):
                o = bpy.data.objects.new('b', cube); sc.collection.objects.link(o); c = CEN[l]; o.location = (c[0] + x, -c[2], c[1]); o.scale = (s_[0] * .995, s_[2] * .995, s_[1])
            o = bpy.data.objects.new('hd', head); sc.collection.objects.link(o); o.location = (x, 0, 1.5)
            e = np.array([[-.2, 1.52], [.2, 1.52]])
            for a, b in e: q = bpy.data.objects.new('e', cube.copy()); q.data.materials.clear(); q.data.materials.append(dark); sc.collection.objects.link(q); q.location = (a + x, .575, b); q.scale = (.09, .06, .12)
            for k, limbs in (dict(Vest=(('Torso', 0),), Belt=(('Torso', 0),), ShirtBody=(('Torso', 0),), Sleeve=(('Right Arm', 0), ('Left Arm', 1)), Trouser=(('Right Leg', 0), ('Left Leg', 1)), Boots=(('Right Leg', 0), ('Left Leg', 0)))).items():
                if (k == 'Vest' and not thick) or (k == 'ShirtBody' and thick): continue
                for l, turn in limbs: place(kit[k][0], kit[k][1], C[k]['center'], l, turn, x)
            for part, limb, turn in wear[n]: place(mine[part].copy(), tinted(n), info[part]['center'], limb, turn, x)
            cols.append((n, x))
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*bg, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
    su = bpy.data.lights.new('s', 'SUN'); su.energy = 3.2; su.angle = .1; so = bpy.data.objects.new('s', su); sc.collection.objects.link(so); so.rotation_euler = (rad(48), 0, rad(150)); s2 = bpy.data.lights.new('s2', 'SUN'); s2.energy = 2.0; s2.angle = .3; o2 = bpy.data.objects.new('s2', s2); sc.collection.objects.link(o2); o2.rotation_euler = (rad(50), 0, rad(-20))
    ca = bpy.data.cameras.new('c'); ca.lens = 85; co = bpy.data.objects.new('c', ca); sc.collection.objects.link(co); sc.camera = co
    sc.render.engine = 'CYCLES'; sc.cycles.samples = res; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2; sc.render.resolution_x, sc.render.resolution_y = px; sc.render.image_settings.file_format = 'PNG'; tiles = []
    foc = foc or {}; foc = {**{'Head': (1.4, 5.8), 'Torso': (.25, 10.5), 'Right Arm': (.2, 10.8), 'Left Arm': (.2, 10.8), 'Right Leg': (-1.9, 8.), 'Left Leg': (-1.9, 8.)}, **foc}
    for n, x in cols:
        z, dist = foc.get(n) or foc[wear[n][0][1]]; row = []
        for yaw, pit in views:
            from mathutils import Vector
            a, b = rad(yaw), rad(pit); at_ = Vector((x, 0, z)); d = Vector((sin(a) * cos(b), cos(a) * cos(b), sin(b))) * dist; co.location = at_ + d; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
            sc.render.filepath = f'{R}/checks/_t.png'; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(sc.render.filepath, check_existing=False); q = np.zeros(px[0] * px[1] * 4, 'f4'); im.pixels.foreach_get(q); row.append(q.reshape(px[1], px[0], 4)); bpy.data.images.remove(im)
        tiles.append(np.concatenate(row[::-1], 0))
    lines = [tiles[i:i + per] for i in range(0, len(tiles), per)]; lines = [np.concatenate(l + [np.zeros_like(tiles[0])] * (min(per, len(tiles)) - len(l)), 1) for l in lines]; a = np.concatenate(lines[::-1], 0)
    im = bpy.data.images.new('sheet', a.shape[1], a.shape[0]); im.pixels.foreach_set(a.astype('f4').ravel()); im.filepath_raw = out or f'{R}/checks/{tag}.png'; im.file_format = 'PNG'; im.save(); print('PREVIEW', names, flush=True)
