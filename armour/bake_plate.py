"""blender -b --python bake_plate.py -- knight_hero.obj out_dir
Packs a plate harness for Studio with smooth normals and painted shading (corner shadow, edge wear, rust, mud)."""
import sys, os, json, collections, math
import numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector as Vec

a = sys.argv[sys.argv.index('--') + 1:]
src, out = a[0], a[1]
OUT = json.load(open(src.replace('.obj', '.outward.json')))
V = []; groups = collections.OrderedDict(); cur = None
for l in open(src):
    if l.startswith('v '): V.append(tuple(map(float, l.split()[1:4])))
    elif l[:2] in ('o ', 'g '): cur = l[2:].strip(); groups.setdefault(cur, [])
    elif l.startswith('f '):
        ix = [int(t.split('/')[0]) - 1 for t in l.split()[1:]]
        for k in range(1, len(ix) - 1): groups[cur].append((ix[0], ix[k], ix[k + 1]))
V = np.array(V)

def norm(t): return np.cross(V[t[:, 1]] - V[t[:, 0]], V[t[:, 2]] - V[t[:, 0]])

merged = collections.OrderedDict()
for g, f in groups.items():
    f = np.array(f)
    if not len(f): continue
    p = g.split('__'); limb, mat = p[0], p[1]
    lo = f.min(); n = norm(f); c = V[f].mean(1)
    A = ((f - lo) % 2 == 0).all(1); B = ((f - lo) % 2 == 1).all(1)
    if g in OUT:
        vote = 0
        for q, m in OUT[g]:
            q, m = np.array(q), np.array(m); d = np.linalg.norm(c - q, axis=1); s = (n @ m) / (np.linalg.norm(n, axis=1) + 1e-12)
            near = np.argsort(d + (s < .6) * 9)[:3]
            vote += sum(1 if A[i] else -1 if B[i] else 0 for i in near)
        f = f[~B] if vote > 0 else f[~A]
    merged.setdefault((limb, mat), []).append(f)

rnd = np.random.default_rng(4)
H = []
for i in range(40):
    u = (i + .5) / 40; p = i * 2.399963; r = math.sqrt(u); H.append((r * math.cos(p), r * math.sin(p), math.sqrt(1 - u)))
H = np.array(H)

def basis(n):
    t = np.cross(n, (0, 1, 0) if abs(n[1]) < .9 else (1, 0, 0)); t /= np.linalg.norm(t); return np.stack([t, np.cross(n, t), n])

# cheap smooth value noise
G = rnd.random((32, 32, 32))
def noise(P, f):
    q = P * f + 100; i = np.floor(q).astype(int); w = q - i; w = w * w * (3 - 2 * w); r = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                r = r + G[(i[:, 0] + dx) % 32, (i[:, 1] + dy) % 32, (i[:, 2] + dz) % 32] * abs(1 - dx - w[:, 0]) * abs(1 - dy - w[:, 1]) * abs(1 - dz - w[:, 2])
    return r

limbs = collections.OrderedDict()
for (limb, mat), fs in merged.items(): limbs.setdefault(limb, []).append(np.vstack(fs))
trees = {}
for limb, fs in limbs.items():
    f = np.vstack(fs); trees[limb] = BVHTree.FromPolygons(V.tolist(), f.tolist())

CREASE = math.cos(math.radians(38)); REACH = .7
index = []; blob = bytearray()
for (limb, mat), fs in merged.items():
    f = np.vstack(fs); n = norm(f); L = np.linalg.norm(n, axis=1); f = f[L > 1e-9]; n = n[L > 1e-9]; nu = n / np.linalg.norm(n, axis=1)[:, None]
    byv = collections.defaultdict(list)
    for i, t in enumerate(f):
        for k in range(3): byv[int(t[k])].append((i, k))
    verts = []; VN = []; nf = np.zeros_like(f)
    for v, cs in byv.items():
        cl = []
        for i, k in cs:
            for g in cl:
                if nu[i] @ (g[0] / np.linalg.norm(g[0])) > CREASE: g[0] = g[0] + n[i]; nf[i, k] = g[1]; break
            else: cl.append([n[i].copy(), len(verts)]); nf[i, k] = len(verts); verts.append(v)
        for g in cl: VN.append((g[1], g[0] / np.linalg.norm(g[0])))
    VN.sort(key=lambda q: q[0]); N = np.array([q[1] for q in VN]); P = V[verts]
    # corner shadow
    bv = trees[limb]; ao = np.zeros(len(P))
    for i in range(len(P)):
        o = Vec(P[i] + N[i] * .012); s = 0.
        for d in H @ basis(N[i]):
            h, hn, _, ds = bv.ray_cast(o, Vec(d), REACH); s += 1 if h is None else (ds / REACH) ** .6 * .8
        ao[i] = s / len(H)
    # convexity: how far neighbours fall away from the surface
    acc = np.zeros(len(P)); cnt = np.zeros(len(P))
    for x, y in ((0, 1), (1, 2), (2, 0)):
        for s, e in ((x, y), (y, x)):
            d = P[nf[:, e]] - P[nf[:, s]]; ln = np.linalg.norm(d, axis=1) + 1e-9
            c = -(d * N[nf[:, s]]).sum(1) / ln; np.add.at(acc, nf[:, s], c); np.add.at(cnt, nf[:, s], 1)
    conv = acc / np.maximum(cnt, 1)
    big, mid, fine = noise(P, 1.7), noise(P + 7, 5.5), noise(P + 3, 17)
    sh = np.clip(ao * 1.12, 0, 1) ** 1.5
    col = np.ones((len(P), 3))
    if mat in ('steel', 'brass'):
        lum = (.34 + .66 * sh) * (.70 + .28 * big + .16 * mid + .12 * (fine - .5)) + np.clip(conv - .10, 0, .5) * .75
        rust = np.clip((1 - sh) * 1.25 + (mid - .62) * 1.6, 0, 1) * .62
        col = lum[:, None] * ((1 - rust)[:, None] + rust[:, None] * np.array([.62, .42, .29]))
    else:
        lum = (.30 + .70 * sh) * (.74 + .3 * big + .16 * (fine - .5)) + np.clip(conv - .12, 0, .4) * .35
        col = lum[:, None] * np.array([1, .97, .93])
    foot = P[:, 2] + (.9 if 'LowerLeg' in limb else .15)  # rough height above the ground
    m = np.clip((1.15 + .7 * (big - .5) + .5 * (mid - .5) - foot) / 1.0, 0, 1) * .8 if ('Foot' in limb or 'LowerLeg' in limb) else np.zeros(len(P))
    mud = np.array([.36, .27, .19]) * (.75 + .4 * fine)[:, None] * (.45 + .55 * sh)[:, None]
    col = np.clip(col * (1 - m)[:, None] + mud * m[:, None], 0, 1)
    Q = np.c_[P[:, 0], P[:, 2], -P[:, 1]]; R = np.c_[N[:, 0], N[:, 2], -N[:, 1]]
    lo, hi = Q.min(0), Q.max(0); q = np.round((Q - lo) / np.maximum(hi - lo, 1e-9) * 65535).astype('<u2')
    index.append([limb, mat, len(Q), len(nf), [round(float(x), 5) for x in lo], [round(float(x), 5) for x in hi], len(blob)])
    blob += q.tobytes() + np.round(R * 127).astype('i1').tobytes() + np.round(col * 255).astype('u1').tobytes() + nf.astype('<u2').tobytes()
    while len(blob) % 2: blob += b'\0'
os.makedirs(out, exist_ok=True)
name = os.path.basename(src)[:-4]
open(os.path.join(out, name + '.bin'), 'wb').write(blob); json.dump(index, open(os.path.join(out, name + '.idx.json'), 'w'))
print('PLATE', name, 'parts', len(index), 'verts', sum(i[2] for i in index), 'tris', sum(i[3] for i in index), 'bytes', len(blob), 'z', V[:, 2].min(), V[:, 2].max())
