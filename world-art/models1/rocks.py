"""Training rocks: 3 real boulders in a rope harness, 12.487 x 12.487 x 6.253. Pull side = +Y (Roblox -Z), iron rings where the training script hangs its ropes.
Built from cut chunks, melted together (voxel remesh), weathered, thinned out."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
S = 12.487; H = 6.253
def chunk(c, r, seed, cuts=12, depth=(.62, .90), rot=0, flat=None):
    g = Geo('c'); stone(g, 'stone', c, r, seed, cuts, 5, rot, .015, depth=depth); return g
def boulder(name, chunks, seed, tris, vox=.13, layers=0):
    vs = []; fs = []
    for g in chunks: b = len(vs); vs += [tuple(v) for v in g.v]; fs += [[i + b for i in f[0]] for f in g.f]
    me = bpy.data.meshes.new('b'); me.from_pydata(vs, [], fs); ob = bpy.data.objects.new('b', me); sc.collection.objects.link(ob)
    m = ob.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m.adaptivity = 0
    m = ob.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = 1
    dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); bm.from_mesh(ob.evaluated_get(dg).to_mesh()); bm.normal_update(); o = V((seed * 5.1, seed * 2.7, seed))
    for v in bm.verts:
        p = v.co; n = v.normal.copy(); q = p * .55 + o; d = .10 * mn.noise(q) + .07 * mn.noise(p * 1.4 + o) + .04 * mn.noise(p * 3.6 + o)
        if layers: d += layers * mn.noise(V((p.x * .12, p.y * .12, p.z * 1.7)) + o) * (1 - abs(n.z))   # weathered out layers
        d -= .20 * max(0, 1 - abs(mn.noise(p * .38 + o * 2)) / .035)    # cracks
        v.co = p + n * d
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True)
    lo = [min(v.co[i] for v in bm.verts) for i in range(3)]; hi = [max(v.co[i] for v in bm.verts) for i in range(3)]
    for v in bm.verts: v.co = V(((v.co.x - lo[0]) / (hi[0] - lo[0]) * S - S / 2, (v.co.y - lo[1]) / (hi[1] - lo[1]) * S - S / 2, (v.co.z - lo[2]) / (hi[2] - lo[2]) * H))
    print(name, 'shape before fit', [round(hi[i] - lo[i], 2) for i in range(3)])
    bm.to_mesh(me); bm.free(); ob.modifiers.clear(); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = tris / sum(len(p.vertices) - 2 for p in me.polygons); m.use_collapse_triangulate = True
    dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); bm.from_mesh(ob.evaluated_get(dg).to_mesh()); bmesh.ops.triangulate(bm, faces=bm.faces[:]); vs, fs = mesh_out(bm); bvh = BVHTree.FromBMesh(bm); bm.free(); bpy.data.objects.remove(ob)
    g = Geo(name); g.add(vs, fs, 'stone', .5); return g, bvh
def hull2(P):
    """convex outline: a rope spans the hollows"""
    P = sorted(P);
    def half(Q):
        h = []
        for p in Q:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    a = half(P); b = half(P[::-1]); return a[:-1] + b[:-1]
def even(P, n, closed=True):
    Q = P + [P[0]] if closed else P; L = [0]
    for a, b in zip(Q, Q[1:]): L.append(L[-1] + math.dist(a, b))
    out = []; m = n if closed else n - 1; k = 0
    for i in range(n):
        s = L[-1] * i / m
        while k < len(L) - 2 and L[k + 1] < s: k += 1
        t = (s - L[k]) / max(1e-6, L[k + 1] - L[k]); out.append(tuple(lerp(x, y, t) for x, y in zip(Q[k], Q[k + 1])))
    return out
RR = .15
def belt(g, bvh, z0, tilt, n=48, r=RR):
    """rope around the rock at height z0; tilt(x, y) lifts it"""
    P = []
    for i in range(180):
        t = 2 * pi * i / 180; d = V((cos(t), sin(t), 0)); best = 0
        for dz in (-r * .7, 0, r * .7):
            z = z0 + tilt(cos(t) * 5.6, sin(t) * 5.6) + dz; h = bvh.ray_cast(d * 12 + V((0, 0, z)), -d); best = max(best, d.dot(h[0]) if h[0] else 0)
        P.append((cos(t) * (best + r * .72), sin(t) * (best + r * .72)))
    Q = even(hull2(P), n); pts = [V((x, y, z0 + tilt(x, y))) for x, y in Q]; ropetube(g, pts, r, 6, True, False, 1.25, cuts=6.); return pts
def over(g, bvh, x0, lean, zb, n=28, r=RR):
    """rope over the top in the plane x = x0 + lean*y, from belt to belt"""
    P = []; d0 = V((lean, 1, 0));
    for i in range(121):
        t = pi * i / 120; d = V((cos(t) * lean, cos(t), sin(t))); o = V((x0, 0, 1.6)); h = bvh.ray_cast(o + d * 14, -d)
        if h[0]: p = h[0] - o; P.append((p.dot(d0) / d0.length_squared + cos(t) * r * .8, p.z + sin(t) * r * .8))
    H_ = [q for q in hull2(P + [(-9, -9), (9, -9)]) if q[1] > -8]; H_.sort(key=lambda q: -q[0]); H_ = [q for q in H_ if q[1] + 1.6 > zb - .3]
    Q = even(H_, n, False); pts = [V((x0 + lean * y, y, z + 1.6)) for y, z in Q]; ropetube(g, pts, r, 6, False, True, 1.25, cuts=6.)
    for p in (pts[0], pts[-1]): knot(g, p + V((0, .10 if p.y > 0 else -.10, .0)), .19, (0, 1, .1), 1, 5)
    return pts
def harness(g, bvh, lift=(0, 0), xs=((-2.0, .06), (2.2, -.05))):
    f = lambda x, y: lift[0] * (y - 2.75) * .1 + lift[1] * x * .04 * (1 if y < 0 else 0); z = 2.98
    a = belt(g, bvh, z, f); belt(g, bvh, z + .29, lambda x, y: f(x, y) + .03 * sin(3 * atan2(y, x)))
    for x0, ln in xs: over(g, bvh, x0, ln, z)
    for s, x in ((-1, -5.6), (1, 5.0)):     # rings for the pulling ropes
        p = min(a, key=lambda q: (q - V((x, 2.75, q.z))).length); n = V((p.x, p.y, 0)).normalized(); t = V((-n.y, n.x, 0)); lashing(g, p + V((0, 0, .145)), t, .36, .085, 4, 5, 7, (1, .62), (0, 0, 1))
        c = p + n * .52 + V((0, 0, .02)); ring3(g, 'iron', c, t, .34, .062, 14, 5); ring3(g, 'iron', p + n * .20 + V((0, 0, .1)), n.cross(V((0, 0, 1))).cross(n), .20, .05, 8, 4)
        q = [p + n * .20 + V((0, 0, -.1)), p + n * .34 + V((0, 0, -.6)) + t * .1, p + n * .26 + V((0, 0, -1.15)) + t * .22 * s, p + n * .32 + V((0, 0, -1.6)) + t * .16 * s]; ropetube(g, q, .10, 5, tint=.5)
G = []; SHARP[0] = 34
# A: split block, broken flat top with a step
random.seed(1); g, b = boulder('rock_a', [chunk((-.8, .2, 2.3), (5.2, 5.3, 4.1), 3, 14, (.52, .78), .3), chunk((3.4, -1.6, 1.5), (3.6, 4.1, 3.0), 8, 11, (.62, .86), .9), chunk((2.6, 3.3, 1.2), (3.3, 2.7, 2.7), 21, 10, (.62, .86), .2), chunk((-3.6, -3.4, .9), (2.7, 2.6, 2.2), 27, 9, (.62, .86))], 1, 2500, layers=.10); harness(g, b, (.0, 0)); print('rock_a', g.tris()); G.append(g)
# B: worn round boulder with one great broken side
random.seed(2); g, b = boulder('rock_b', [chunk((.2, 0, 2.2), (6.0, 5.8, 4.3), 41, 9, (.60, .88), .0), chunk((-2.4, 3.0, 1.0), (3.4, 3.2, 2.8), 46, 8, (.70, .9), .5), chunk((3.4, -2.6, .9), (2.9, 3.0, 2.4), 49, 8, (.70, .9), .7)], 2, 2500, layers=.05); harness(g, b, (.18, 1), ((-1.4, -.10), (2.8, .04))); print('rock_b', g.tris()); G.append(g)
# C: leaning layered slabs, high at one end
random.seed(3); g, b = boulder('rock_c', [chunk((-2.0, .6, 2.7), (4.2, 5.0, 4.2), 63, 13, (.56, .80), .5), chunk((1.6, .2, 1.9), (4.2, 5.4, 3.1), 67, 12, (.58, .82), -.3), chunk((4.2, .8, 1.1), (2.6, 4.3, 2.2), 71, 11, (.6, .84), .2), chunk((-.4, -4.0, .9), (3.8, 2.2, 1.9), 74, 10, (.6, .84))], 3, 2500, layers=.16); harness(g, b, (-.12, -1), ((-2.6, .05), (1.4, .10))); print('rock_c', g.tris()); G.append(g)
if __name__ == '__main__': run('rocks', G, {'a': ((3, 34, 9), (0, 0, 2.6), 30), 'back': ((-6, -32, 10), (0, 0, 2.6), 30), 'close': ((-5.5, 15.5, 5.2), (-1.5, 2.5, 3.0), 30), 'close2': ((19, 14, 5.0), (14.5, 2.5, 2.8), 26), 'right': ((34, 14, 6), (15, 0, 2.6), 30)}, ('mist', 'leaf', 'sand'), big=.4, each=True, spread=15, res=900)
