"""Small model kit without Blender (from Mist's quays.py): triangles per material, convex bodies, polygon splitting, glb and data picture writers."""
import json, math, struct, random, sys, os
import numpy as np
from scipy.spatial import Delaunay, ConvexHull
R = random.Random(3); T = dict(bed=60, dust=16, pave=16, block=18, timber=8, trim=8, rope=1.5, clay=20)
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
        """upright block; courses of the texture always lie level"""
        a = math.radians(yaw); X = (np.array((math.cos(a), 0, -math.sin(a))), np.array((0, 1., 0)), np.array((math.sin(a), 0, math.cos(a)))); c = np.array(c, float); t = T[mat]; o = (R.random(), R.random(), R.random())
        for ax in range(3):
            i, j = {0: (2, 1), 1: (0, 2), 2: (0, 1)}[ax]
            for sg in (-1, 1):
                q = [(x, y) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; P = [c + X[ax] * sg * sz[ax] / 2 + X[i] * x * sz[i] / 2 + X[j] * y * sz[j] / 2 for x, y in q]; n = np.cross(P[1] - P[0], P[2] - P[0]); uv = [(x * sz[i] / 2 / t + o[0], (y * sz[j] / 2 + (c[1] if j == 1 else 0)) / t + (o[1] if j != 1 else 0)) for x, y in q]; k = col * (.72 if ax == 1 and sg < 0 else 1)
                if np.dot(n, X[ax] * sg) < 0: P, uv = P[::-1], uv[::-1]
                s.quad(mat, [tuple(p) for p in P], uv, k)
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
def pack(path, obj):
    """any table as the pixels of a png: 4 bytes length, then the text"""
    from PIL import Image; t = json.dumps(obj, separators=(",", ":")).encode(); b = struct.pack("<I", len(t)) + t; n = 256 if len(b) < 256 * 256 * 3 else 512; assert len(b) <= n * n * 3; b += bytes(n * n * 3 - len(b)); Image.fromarray(np.dstack([np.frombuffer(b, np.uint8).reshape(n, n, 3), np.full((n, n), 255, np.uint8)]), "RGBA").save(path); print("PACK", os.path.basename(path), len(t), "sum", sum(t) % 1000003)
def glb(path, pick=None):
    B = bytearray(); V, A, Me, No, Ma = [], [], [], [], []; mats = {}; info = {}
    def put(a, tgt, typ, ct, mm=False):
        while len(B) % 4: B.append(0)
        V.append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes, target=tgt)); B.extend(a.tobytes()); d = dict(bufferView=len(V) - 1, componentType=ct, count=len(a), type=typ)
        if mm: d['min'] = a.min(0).tolist(); d['max'] = a.max(0).tolist()
        A.append(d); return len(A) - 1
    for n, k in M.all.items():
        if pick and not pick(n): continue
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
