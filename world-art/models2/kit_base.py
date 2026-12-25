"""Taken over from mist/smelter.py: shapes, node helper, mesh with UV, packing. 1 unit = 1 stud."""
import bpy, bmesh, math, random, sys, os, json
from math import sin, cos, pi, hypot, atan2
from mathutils import Vector as V, Matrix, noise as mn
U = random.uniform
SHARP = [62]; KEEPK = [0]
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
        b = len(s.v); tint = U(0, 1) if tint is None else tint; o = V((U(-40, 40), U(-40, 40), U(-40, 40))); o = V((o.x, 0, 0)) if mat == 'rope' else V((0, 0, o.z)) if mat == 'endgrain' or mat[:4] in ('leaf', 'fru_') else o   # these two need their own centre line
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
            t = 2 * pi * (j + .5) / n; e = x * cos(t) * (flat or 1) + y * sin(t); vs.append(pts[i] + e * R[i]); lc.append((Ls[i] / max(R) if mat == 'rope' else Ls[i], cos(t) * R[i], sin(t) * R[i]))   # rope: length in radii, so the twist stays regular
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
def make(g, loc=(0, 0, 0), rot=0, k_uv=True):
    me = bpy.data.meshes.new(g.name); me.from_pydata([tuple(v) for v in g.v], [], [f[0] for f in g.f]); o = bpy.data.objects.new(g.name, me); bpy.context.scene.collection.objects.link(o)
    ta = me.attributes.new('tint', 'FLOAT', 'POINT'); ta.data.foreach_set('value', g.t); la = me.attributes.new('loc', 'FLOAT_VECTOR', 'POINT'); la.data.foreach_set('vector', [c for p in g.p for c in p])
    if getattr(g, 'vn', None): va = me.attributes.new('vn', 'FLOAT_VECTOR', 'POINT'); va.data.foreach_set('vector', [c for p in g.vn for c in p])
    kinds = sorted({f[1] for f in g.f}); o['kinds'] = kinds; me.polygons.foreach_set('material_index', [kinds.index(f[1]) for f in g.f]); me.polygons.foreach_set('use_smooth', [f[1] not in ('slag', 'coal', 'glow', 'coalore', 'ironore') for f in g.f])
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
    md = o.modifiers.new('w', 'WEIGHTED_NORMAL'); md.weight = 80; md.keep_sharp = True; me.set_sharp_from_angle(angle=math.radians(SHARP[0])); bpy.ops.object.modifier_apply(modifier='w')
    o.location = loc; o.rotation_euler = (0, 0, rot); return o
def pack(objs, size):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale() if len(objs) > 1 and not KEEPK[0] else None
    bpy.ops.uv.pack_islands(rotate=True, rotate_method='ANY', scale=True, margin_method='FRACTION', margin=2.2 / size, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT')
    A = sum(abs(sum(u[i][0] * u[(i + 1) % len(u)][1] - u[(i + 1) % len(u)][0] * u[i][1] for i in range(len(u)))) / 2 for o in objs for u in ([tuple(o.data.uv_layers[0].data[l].uv) for l in p.loop_indices] for p in o.data.polygons)); S_ = sum(p.area for o in objs for p in o.data.polygons); print('uv fill', round(A, 3), 'px/stud', round(size * math.sqrt(A / S_), 1), flush=True)

