"""Sand village cliffs, fourth round (2026-12-22): one continuous, watertight canyon wall round the village and both sides of the exit, cut in segments.
heavy.ps1 blender sand4.py <log> prev <name> | export <file> <from> <to>      (segments wall00..). Coordinates: x,z = Roblox studs from (2600,300,24000).
Writes cliff_path.json (line, normals, heights, depth) for collision, ground and tests."""
import sys, os, json, math, bpy, bmesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mathutils import Vector as V, noise as NZ
import sand, sand2
from sand2 import TILE, tris, export, preview
HERE = os.path.dirname(os.path.abspath(__file__)); N3 = lambda x, y, z=0.0: NZ.noise(V((x, y, z)))
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))
EXT = json.load(open(HERE + '/cliff_ext.json'))      # largest reach of anything built, per 6 degrees
def line():
    """inner foot line, from the south side of the gate, round the village (west), to the north side of the gate"""
    ring = []
    for d in range(20, 341, 5):
        need = max(EXT[int((d + q) % 360 // 6)] for q in (-9, -5, 0, 5, 9)); a = math.radians(d); r = max(346, need + 12) + 7 * (N3(d * .05, 3.3) + .4); ring.append((r * math.cos(a), r * math.sin(a)))
    s = [(1010, 330), (1000, 250), (985, 175), (962, 112), (935, 64), (908, 43), (880, 41), (852, 58), (806, 90), (742, 106), (682, 97), (628, 76), (570, 61), (500, 55), (436, 59), (388, 73), (355, 96)]
    n = [(355, -98), (390, -72), (440, -56), (506, -53), (576, -58), (640, -72), (700, -94), (762, -103), (816, -86), (858, -57), (884, -42), (910, -43), (940, -70), (965, -122), (988, -195), (1003, -270), (1010, -340)]
    P = s + ring + n; Q = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = [np.array(P[i + k], float) for k in (-1, 0, 1, 2)]
        for t in np.linspace(0, 1, 24, endpoint=False): Q.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    Q = np.array(Q); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); return Q, L
Q, L = line(); STEP = 2.6; NC = int(L[-1] / STEP); SEG = 42; NS = NC // SEG; NC = NS * SEG
ss_ = np.linspace(0, L[-1], NC + 1); C = np.stack([np.interp(ss_, L, Q[:, k]) for k in (0, 1)], 1)
def smooth(a, n): k = np.hanning(2 * n + 1); k /= k.sum(); b = np.pad(a, ((n, n),) + ((0, 0),) * (a.ndim - 1), 'edge'); return np.stack([np.convolve(b[:, j], k, 'valid') for j in range(a.shape[1])], 1)
T_ = np.gradient(smooth(C, 6), axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; NO = np.stack([T_[:, 1], -T_[:, 0]], 1)
if (NO[NC // 2] @ C[NC // 2]) < 0: NO = -NO
# depth: thinner where the rock is a narrow nose, so the back never folds over itself
def depth():
    d = np.full(NC + 1, 88.0)
    for i in range(NC + 1):
        for k in (6, 12, 20, 30, 42):
            j = min(NC, i + k); h = max(0, i - k); dn = NO[j] - NO[h]; dc = C[j] - C[h]; q = dn @ dc
            if q < 0: d[i] = min(d[i], .8 * (dc @ dc) / -q)
    d = np.minimum.reduce([np.roll(d, k) for k in range(-16, 17, 2)]); return smooth(np.maximum(d, 16)[:, None], 16)[:, 0]
DEP = depth()
HT = np.array([214 + 34 * N3(s / 210, 1.7) + 26 * (1 if N3(s / 74, 8.1) > .02 else 0) + 12 * N3(s / 46, 5.5) for s in ss_]); HT = smooth(HT[:, None], 3)[:, 0]
r_ = np.random.default_rng(5); beds = []; z = -14.0
while z < 330: t = r_.uniform(7, 21); beds.append((z, z + t, r_.uniform(-1, 1), r_.uniform(.90, 1.04), r_.choice([0, 0, 1, 2]))); z += t
TINT = [(1, .985, .955), (1, .93, .87), (.985, .985, .985)]
def bed(z): return next((b for b in beds if b[0] <= z < b[1]), beds[-1])
ROWS = sorted({-14, -5, 0, 2.2, 4.6, 7, 9.5, 12.5, 16, 20} | {round(q, 2) for b in beds if 20 < b[0] < 188 for q in (b[0] + .2, b[0] + (b[1] - b[0]) * .5, b[1] - 1.0)})
ROWS = [z for z in ROWS if z < 188 and all(abs(z - q) > 1.6 for q in (76, 77, 142, 143))] + [76, 77, 142, 143]; ROWS.sort(); ROWS = [z for i, z in enumerate(ROWS) if i == 0 or z - ROWS[i - 1] > .7]
UP = [.1, .28, .46, .62, .78, .92, 1.0]; NR = len(ROWS) + len(UP)
def col(i):
    """front profile of column i -> points (depth, height), and per row (tint, shade)"""
    s = ss_[i]; H = HT[i]; dep = DEP[i]; k = min(1, dep / 70); out = []; fold = 6 * N3(s / 160, 2.2) + 1.6 * N3(s / 37, 4.4)
    i1 = (3 + 30 * sm(-.12, .42, N3(s / 120, 11.3))) * k; i2 = (2 + 26 * sm(-.15, .4, N3(s / 95, 21.7))) * k; nt = sm(-.05, .3, N3(s / 66, 31))
    zs = ROWS + [ROWS[-1] + (H - ROWS[-1]) * u for u in UP]
    for z in zs:
        zf = z + fold * sm(8, 40, z); b = bed(z); u = (z - b[0]) / (b[1] - b[0]); big = 15 * (N3(s / 96, z / 330, 1) + .42) + 7 * N3(s / 41, z / 170, 7); cv = abs(N3(s / 31, z / 260, .3)); cl = 11 * math.exp(-(cv / .055) ** 2); cv2 = abs(N3(s / 17, z / 120, 5.3)); cl += 3.6 * math.exp(-(cv2 / .06) ** 2)
        fine = 2.1 * N3(s / 9.5, z / 34, 3) + 1.0 * N3(s / 4.2, z / 9, 9); bd = b[2] * 1.7 + 1.5 * max(0, math.sin(math.pi * min(1, max(0, u)))) ** .6
        o = (big + cl + fine) * (.55 + .45 * k) - bd * sm(-2, 10, z) + 5 * z / H + i1 * sm(76.2, 76.9, z) + i2 * sm(142.2, 142.9, z); foot = max(0, 1 - max(0, z + 3) / 21) ** 2 * 7 * (1 - .8 * nt); o += 3.4 * nt * math.exp(-((z - 8) / 4.6) ** 2) - foot; o = max(o, -6.5 if z < 30 else -8)
        c = b[3] * (.98 - .30 * min(1, cl / 11)) * (1 - .10 * sm(.75, 1, u)); c *= 1 - .13 * max(0, N3(s / 5.5, z / 120, 40)) * sm(20, 60, z); c *= .98 + .10 * N3(s / 60, z / 60, 50); dust = sm(16, 0, z); t = TINT[b[4]]; t = [c * (q * (1 - dust) + w * dust) + .05 * dust for q, w in zip(t, (1, .97, .9))]
        out.append((min(o, dep - 8), zf, t))
    return out
def grid(i0, i1):
    G = []; K = []
    for i in range(i0, i1 + 1):
        c = col(i); R = []; k = []
        for o, z, t in c: q = C[i] + NO[i] * o; R.append((q[0], q[1], z)); k.append(t)
        o0, z0 = c[-1][0], c[-1][1]; d = DEP[i]; s = ss_[i]
        for t in (.06, .2, .42, .68, .9, 1): q = C[i] + NO[i] * (o0 + (d - o0) * t); R.append((q[0], q[1], z0 + (2.2 if t < 1 else -2) + 6 * N3(q[0] * .02, q[1] * .02, 4) * min(1, 4 * t) * (1 if t < 1 else .5))); k.append((.98, .95, .9))
        for zb, e in ((z0 * .66, 5), (z0 * .3, 1), (-14, 4)): q = C[i] + NO[i] * (d + e + 5 * N3(s / 50, zb / 60, 60)); R.append((q[0], q[1], zb)); k.append((.86, .82, .78))
        G.append(R); K.append(k)
    return np.array(G), np.array(K)
B = lambda p, o: (-(p[0] - o[0]), p[1] - o[1], p[2])          # Roblox -> Blender, z up
def mesh(name, mat, verts, faces, uvs, cols, M):
    me = bpy.data.meshes.new(name); me.from_pydata([V(v) for v in verts], [], faces); uvl = me.uv_layers.new(name='UV'); ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); j = 0
    for f, uv in zip(faces, uvs):
        for v, u in zip(f, uv): uvl.data[j].uv = u; c = cols[v]; ca.data[j].color = (min(1, c[0]), min(1, c[1]), min(1, c[2]), 1); j += 1
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(46))
    me.color_attributes.active_color_index = 0; me.color_attributes.render_color_index = 0; me.materials.append(M[mat]); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
UA = None
def uaxis():
    """texture length along the wall, so buttress sides are not stretched"""
    global UA
    if UA is None:
        F = np.array([[(*(C[i] + NO[i] * o), z) for o, z, t in col(i)][2:26:3] for i in range(NC + 1)]); UA = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(F, axis=0), axis=2).mean(1))])
    return UA
def segment(n, M):
    i0 = n * SEG; i1 = i0 + SEG; ua = uaxis(); a, b = max(0, i0 - 1), min(NC, i1 + 1); G, K = grid(a, b); w = SEG + 1; e0 = i0 - a; m = G.shape[1]; mid = C[(i0 + i1) // 2]; o = (mid[0], mid[1]); T = TILE['strata']; name = f'wall{n:02d}'
    X = np.array([[B(p, o) for p in r] for r in G]); W = X[e0:e0 + w]; KC = K[e0:e0 + w]; verts = [tuple(p) for r in W for p in r]; cols = [tuple(c) for r in KC for c in r]; ID = lambda i, j: i * m + j % m; faces = []; uvs = []
    vl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(W, axis=1), axis=2).mean(0))])
    # v follows height on the face (level beds, same in every segment), true length on top and back
    zr = ROWS + [ROWS[-1] + 30 * u for u in UP]; v_ = [z / T * 1.08 for z in zr]
    for j in range(NR, m): v_.append(v_[-1] + (vl[j] - vl[j - 1]) / T)
    v_.append(v_[-1] + 1.3); u_ = ua[i0:i1 + 1] / T
    for i in range(SEG):
        for j in range(m):
            f = [ID(i, j), ID(i + 1, j), ID(i + 1, j + 1), ID(i, j + 1)]; g = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; faces.append(f)
            if NR - 1 <= j < NR + 5: uvs.append([(verts[q][0] / T, verts[q][1] / T) for q in f])
            else: uvs.append([(u_[p], v_[q]) for p, q in g])
    for i, rev in ((0, False), (SEG, True)):       # end caps
        c = len(verts); q = C[i0 + i] + NO[i0 + i] * DEP[i0 + i] * .8; verts.append(tuple(B((q[0], q[1], 60), o))); cols.append((.7, .7, .7))
        for j in range(m): f = [c, ID(i, j), ID(i, j + 1)]; f = f[::-1] if rev else f; faces.append(f); uvs.append([(verts[q][1] / T, verts[q][2] / T) for q in f])
    A_ = [np.array(q) for q in verts]; fl = sum(A_[f[0]] @ np.cross(A_[f[k]], A_[f[k + 1]]) for f in faces for k in range(1, len(f) - 1)) < 0
    if fl: faces = [f[::-1] for f in faces]; uvs = [u[::-1] for u in uvs]
    bn = {}
    for i in (0, SEG):
        g = i + e0; l, r = max(0, g - 1), min(len(X) - 1, g + 1)
        for j in range(1, m - 1):
            nn = np.cross(X[r][j] - X[l][j], X[g][j + 1] - X[g][j - 1]); nn = -nn if fl else nn; nn = nn / (np.linalg.norm(nn) + 1e-9); bn[ID(i, j)] = tuple(nn)
    capv = {len(cols) - 1, len(cols) - 2}; ob = mesh(name + '__strata', 'strata', verts, faces, uvs, cols, M); me = ob.data; nn = [tuple(x.vector) for x in me.corner_normals]
    for p in me.polygons:
        if any(v in capv for v in p.vertices): continue
        for li in p.loop_indices:
            v = me.loops[li].vertex_index
            if v in bn: nn[li] = bn[v]
    me.normals_split_custom_set(nn); objs = [ob]
    # sand lying on both set-backs: a closed cushion that sinks into the rock at its edges
    dv, df, du, dc = [], [], [], []
    for zr in (77, 143):
        j = ROWS.index(zr); base = len(dv); q = [0, .3, .68, 1.0]; nq = len(q); D = TILE['dune']
        for i in range(w):
            a_, b_ = W[i][j - 1], W[i][j]; wd = np.linalg.norm((b_ - a_)[:2]); hh = min(2.6, wd * .16) * (1 + .5 * N3(ss_[i0 + i] / 14, zr)) * sm(3, 9, wd)
            for t in q: p = a_ + (b_ - a_) * (t * 1.04 - .02); dv.append((p[0], p[1], p[2] - .35 + (hh * math.sin(math.pi * min(1, t * .9 + .06)) if 0 < t < 1 else (hh * .5 if t == 1 else -.3)))); dc.append((1, .99, .96))
            for t in q: p = a_ + (b_ - a_) * t; dv.append((p[0], p[1], p[2] - 2.4)); dc.append((.8, .8, .8))
        idx = lambda i, k, lo: base + i * 2 * nq + k + (nq if lo else 0)
        def add(f): df.append(f[::-1] if fl else f); du.append([(dv[v][0] / D, dv[v][1] / D) for v in df[-1]])
        for i in range(w - 1):
            for k in range(nq - 1): add([idx(i, k, 0), idx(i + 1, k, 0), idx(i + 1, k + 1, 0), idx(i, k + 1, 0)]); add([idx(i, k, 1), idx(i, k + 1, 1), idx(i + 1, k + 1, 1), idx(i + 1, k, 1)])
            add([idx(i, 0, 1), idx(i + 1, 0, 1), idx(i + 1, 0, 0), idx(i, 0, 0)]); add([idx(i, nq - 1, 0), idx(i + 1, nq - 1, 0), idx(i + 1, nq - 1, 1), idx(i, nq - 1, 1)])
        for i, s in ((0, 0), (w - 1, 1)):
            for k in range(nq - 1): f = [idx(i, k, 1), idx(i, k, 0), idx(i, k + 1, 0), idx(i, k + 1, 1)]; add(f[::-1] if s else f)
    objs.append(mesh(name + '__dune', 'dune', dv, df, du, dc, M)); return objs, o
def collision(n, M):
    """invisible solid pieces that follow the drawn face: three across and three high per segment, each watertight"""
    i0 = n * SEG; mid = C[(i0 + i0 + SEG) // 2]; o = (mid[0], mid[1]); out = []; J77 = ROWS.index(77); JA = min(range(len(ROWS)), key=lambda j: abs(ROWS[j] - 24)); CO = [col(i) for i in range(i0, i0 + SEG + 1)]
    for b, (ja, jb, parts) in enumerate(((0, JA, 3), (JA, J77, 3), (J77, NR - 1, 2))):
        for q in range(parts):
            a, e = SEG * q // parts, SEG * (q + 1) // parts; I = list(range(a, e + 1)); jj = list(range(ja, jb + 1)); jj = jj if b < 2 else jj[::2] + ([jj[-1]] if len(jj) % 2 == 0 else []); back = max(CO[i][j][0] for i in I for j in jj) + 9; vs = []; m = len(jj)
            for i in I:
                P, N = C[i0 + i], NO[i0 + i]
                for j in jj: d, z, _ = CO[i][j]; r = P + N * d; vs.append(B((r[0], r[1], z), o))
                r = P + N * min(back, max(DEP[i0 + i], 14)); vs.append(B((r[0], r[1], CO[i][jj[-1]][1]), o)); vs.append(B((r[0], r[1], CO[i][jj[0]][1]), o))
            w = m + 2; f = [[x * w + y, (x + 1) * w + y, (x + 1) * w + (y + 1) % w, x * w + (y + 1) % w] for x in range(len(I) - 1) for y in range(w)]; f += [list(range(w)), [(len(I) - 1) * w + y for y in range(w)][::-1]]
            A = [np.array(v) for v in vs]; f = [x[::-1] for x in f] if sum(A[x[0]] @ np.cross(A[x[k]], A[x[k + 1]]) for x in f for k in range(1, len(x) - 1)) < 0 else f
            out.append(mesh(f'c{n:02d}{"abc"[b]}{q}__strata', 'strata', vs, f, [[(0, 0)] * len(x) for x in f], [(1, 1, 1)] * len(vs), M))
    return out, o
def openedges(o):
    c = {}
    for p in o.data.polygons:
        v = list(p.vertices)
        for a, b in zip(v, v[1:] + v[:1]): c[(a, b)] = c.get((a, b), 0) + 1
    return sum(1 for (a, b), n in c.items() if c.get((b, a), 0) != n)
def volume(o): return sum(V(o.data.vertices[p.vertices[0]].co).dot(V(o.data.vertices[p.vertices[i]].co).cross(o.data.vertices[p.vertices[i + 1]].co)) / 6 for p in o.data.polygons for i in range(1, len(p.vertices) - 1))
def run():
    a = sys.argv[sys.argv.index('--') + 1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M = sand.mats(); TILE['strata'] = 64
    json.dump(dict(step=STEP, seg=SEG, ns=NS, p=C.round(2).tolist(), n=NO.round(4).tolist(), h=HT.round(1).tolist(), d=DEP.round(1).tolist()), open(HERE + '/cliff_path.json', 'w')); print('PATH', round(L[-1]), 'segments', NS, 'rows', NR, 'H', HT.min().round(), HT.max().round(), 'depth', DEP.min().round(), DEP.max().round())
    lo, hi = (int(a[2]), int(a[3])) if len(a) > 3 else (0, NS); P = {}; ALLO = []
    for n in range(lo, min(hi, NS)):
        ob, o = (collision if a[1].startswith('sand_m') else segment)(n, M); ALLO += ob; print('SEG', n, 'at', [round(float(x), 1) for x in o], list(tris(ob).values()), 'open', [openedges(x) for x in ob], 'vol', [round(volume(x)) for x in ob])
        for x in ob:
            v = [q.co for q in x.data.vertices]; l = [min(p[i] for p in v) for i in range(3)]; h = [max(p[i] for p in v) for i in range(3)]; c = [(q + w) / 2 for q, w in zip(l, h)]; P[x.name] = [round(q, 4) for q in (c[0], c[2], -c[1], h[0] - l[0], h[2] - l[2], h[1] - l[1])] + [round(float(q), 3) for q in o]
            if a[0] == 'prev': x.location = (-o[0], o[1], 0)
    if a[0] == 'export': json.dump(P, open(f'{HERE}/pos_{a[1]}.json', 'w')); export(ALLO, f'{HERE}/{a[1]}.glb', False); return
    sand.tint(M, {m: c for m, c in dict(strata=(.98, .80, .62), dune=(1, .9, .75)).items()})
    k = sand.Kit('floor'); k.quad('dune', [(-1300, -600, 0), (600, -600, 0), (600, 600, 0), (-1300, 600, 0)]); k.build(M)
    for i, (c, l, ln) in enumerate((((-60, 0, 7), (-200, 330, 80), 20), ((150, 260, 7), (230, 330, 22), 24), ((-520, 0, 7), (-800, -20, 40), 20), ((-300, -900, 620), (-250, 0, 60), 26))): preview(f'{HERE}/chk_{a[1]}_{i}.jpg', c, l, ln, (1300, 720))
run()
