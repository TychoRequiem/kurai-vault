"""Low-poly garment meshes built straight from numbers (studs, Roblox axes: +x = wearer's right, front = -z). Writes GLB."""
import numpy as np, json, struct
R3 = np.array

class Mesh:
    def __init__(s, name, limb): s.name, s.limb = name, limb; s.v, s.uv, s.f, s.g = [], [], [], []; s.n = 0; s.gid = 0
    def add(s, V, UV, F, group=None):
        V, UV, F = np.asarray(V, float), np.asarray(UV, float), np.asarray(F, int); s.gid += 1
        s.v.append(V); s.uv.append(UV); s.f.append(F + s.n); s.g += [group or s.gid] * len(F); s.n += len(V)
    def grid(s, P, U, V, flip=False, closed=False, skip=None):
        """P: rows x cols x 3; U cols (or rows x cols), V rows: atlas pixels. Outside = right hand rule with cols going round to the wearer's left"""
        P = np.asarray(P, float); r, c = P.shape[:2]; U = np.broadcast_to(np.asarray(U, float), (r, c)); V = np.asarray(V, float); V = V if V.ndim == 2 else np.repeat(V[:, None], c, 1)
        F = []
        for j in range(r - 1):
            for i in range(c - 1):
                if skip and skip(j, i): continue
                a, b, d, e = j * c + i, j * c + i + 1, (j + 1) * c + i + 1, (j + 1) * c + i
                q = [(a, e, d), (a, d, b)]; F += [t[::-1] for t in q] if flip else q
        s.add(P.reshape(-1, 3), np.dstack([U, V]).reshape(-1, 2), F)
    def box(s, c, size, uv, rot=None, taper=.86, faces='FRLUD', sides=None, bev=0):
        """pocket-like block: base at c, front looks along its local -z; uv = front rect (x,y,w,h) px; sides use the rim of the same rect"""
        w, h, d = np.array(size) / 2 * [1, 1, 2]; t = taper
        B = R3([(w, h, 0), (-w, h, 0), (-w, -h, 0), (w, -h, 0)]); T = R3([(w * t, h * t, -d), (-w * t, h * t, -d), (-w * t, -h * t, -d), (w * t, -h * t, -d)])
        x, y, W, H = uv; k = (1 - t) / 2 * 1.4 + .03
        ub = R3([(x, y), (x + W, y), (x + W, y + H), (x, y + H)]); ut = R3([(x + W * k, y + H * k), (x + W * (1 - k), y + H * k), (x + W * (1 - k), y + H * (1 - k)), (x + W * k, y + H * (1 - k))])
        M = np.eye(3) if rot is None else rot; o = lambda P: P @ M.T + c
        if 'F' in faces: s.add(o(T), ut, [(0, 3, 2), (0, 2, 1)])
        for n, (i, j) in {'U': (1, 0), 'R': (0, 3), 'D': (3, 2), 'L': (2, 1)}.items():
            if n in faces: s.add(o(R3([B[i], B[j], T[j], T[i]])), R3([ub[i], ub[j], ut[j], ut[i]]), [(0, 1, 2), (0, 2, 3)][::1])
    def tube(s, a, b, r, uv, n=6, half=None, caps=True):
        """round rod from a to b; half = outward direction for a half round one"""
        a, b = R3(a, ), R3(b); ax = (b - a) / np.linalg.norm(b - a); up = R3([0, 0, -1.]) if half is None else R3(half, dtype=float); up -= ax * (up @ ax); up /= np.linalg.norm(up); sd = np.cross(ax, up)
        an = np.linspace(-np.pi / 2, np.pi / 2, n + 1) if half is not None else np.linspace(0, 2 * np.pi, n + 1)
        O = np.cos(an)[:, None] * up + np.sin(an)[:, None] * sd; x, y, W, H = uv
        s.grid(np.stack([a + O * r, b + O * r]), x + np.linspace(0, 1, n + 1) * W, [y, y + H], flip=True)
        if caps:
            for e, q, fl in ((a, -ax, False), (b, ax, True)):
                V = np.vstack([e + O[:-1] * r if half is None else e + O * r]); m = len(V); F = [(0, i, i + 1) for i in range(1, m - 1)]
                s.add(V, np.tile([x + W * .5, y + 2], (m, 1)) + (O[:m] @ np.stack([sd, up]).T) * 3, F if fl else [f[::-1] for f in F])
    def finish(s, crease=48):
        V, UV, F = np.vstack(s.v), np.vstack(s.uv), np.vstack(s.f)
        n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); ar = np.linalg.norm(n, axis=1); ok = ar > 1e-8; F, n, ar = F[ok], n[ok], ar[ok]; nu = n / ar[:, None]
        key = {}; vk = [key.setdefault(tuple(np.round(p, 3)), len(key)) for p in V]; at = {}
        for i, f in enumerate(F):
            for q in f: at.setdefault(vk[q], []).append(i)
        cc = np.cos(np.radians(crease)); out = {}; NV, NN, NU, NF = [], [], [], []
        for i, f in enumerate(F):
            t = []
            for q in f:
                a = R3(at[vk[q]]); a = a[nu[a] @ nu[i] > cc]; m = n[a].sum(0); m /= np.linalg.norm(m) + 1e-12; k = (vk[q], tuple(np.round(UV[q], 2)), tuple(np.round(m, 2)))
                if k not in out: out[k] = len(NV); NV.append(V[q]); NN.append(m); NU.append(UV[q])
                t.append(out[k])
            NF.append(t)
        s.V, s.N, s.UV, s.F = R3(NV), R3(NN), R3(NU), R3(NF); s.lo, s.hi = s.V.min(0), s.V.max(0); s.center = (s.lo + s.hi) / 2; return s
    @property
    def tris(s): return len(s.F)
    def preview(s, tex, k=1.0): return (s.V, s.N, s.UV * k, s.F, tex, s.limb)

def glb(meshes, path, atlas=1024):
    """each mesh centred on its own box (that is where Roblox puts the part centre)"""
    B = b''; views, acc, ms, nodes = [], [], [], []
    def put(a, tgt, typ, ct, mm=False):
        nonlocal B; raw = a.tobytes(); views.append(dict(buffer=0, byteOffset=len(B), byteLength=len(raw), target=tgt)); B += raw + b'\0' * (-len(raw) % 4)
        d = dict(bufferView=len(views) - 1, componentType=ct, count=len(a) if a.ndim > 1 else a.size, type=typ)
        if mm: d['min'], d['max'] = a.min(0).tolist(), a.max(0).tolist()
        acc.append(d); return len(acc) - 1
    for i, m in enumerate(meshes):
        p = put((m.V - m.center).astype('<f4'), 34962, 'VEC3', 5126, True); n = put(m.N.astype('<f4'), 34962, 'VEC3', 5126); t = put((m.UV / atlas).astype('<f4'), 34962, 'VEC2', 5126); f = put(m.F.astype('<u4').ravel(), 34963, 'SCALAR', 5125)
        ms.append(dict(name=m.name, primitives=[dict(attributes=dict(POSITION=p, NORMAL=n, TEXCOORD_0=t), indices=f, material=0)])); nodes.append(dict(name=m.name, mesh=i, translation=[i * 3.0, 0, 0]))
    J = dict(asset=dict(version='2.0', generator='kurai'), scene=0, scenes=[dict(nodes=list(range(len(nodes))))], nodes=nodes, meshes=ms, materials=[dict(name='cloth', pbrMetallicRoughness=dict(baseColorFactor=[.8, .8, .8, 1], metallicFactor=0, roughnessFactor=1))], accessors=acc, bufferViews=views, buffers=[dict(byteLength=len(B))])
    j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(B)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + B)

# ---------- box outlines
def outline(t, a, b, off):
    """strip position t (0..4(a+b), R F L B from the back edge of the right side) -> x,z pushed out by off(t); corners rounded by the offset itself"""
    w, d = 2 * a, 2 * b; per = 2 * (w + d); t = np.asarray(t, float) % per; o = np.asarray(off, float) * np.ones_like(t)
    x = np.where(t < d, a, np.where(t < d + w, a - (t - d), np.where(t < 2 * d + w, -a, -a + (t - 2 * d - w)))); z = np.where(t < d, b - t, np.where(t < d + w, -b, np.where(t < 2 * d + w, -b + (t - d - w), b)))
    nx = np.where(t < d, 1., np.where(t < d + w, 0., np.where(t < 2 * d + w, -1., 0.))); nz = np.where(t < d, 0., np.where(t < d + w, -1., np.where(t < 2 * d + w, 0., 1.)))
    return x + nx * o, z + nz * o
