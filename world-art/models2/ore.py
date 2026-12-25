"""Ore rocks for the mine (Mist): two shapes, each once with coal and once with iron seams. Exactly 6.496 x 6.496 x 3.253, the size the mining script shrinks.
usage: ore.py <log> <size> <samples> [geo] <coal|iron>"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
KIND = 'iron' if 'iron' in a_ else 'coal'
S = 6.496; H = 3.253
def chunk(c, r, seed, cuts=12, depth=(.58, .86), rot=0): g = Geo('c'); stone(g, 'stone', c, r, seed, cuts, 5, rot, .012, depth=depth); return g
def boulder(chunks, seed, tris, planes, vox=.07, layers=.05):
    planes = [(V(n).normalized(), d) for n, d in planes]
    vs = []; fs = []
    for g in chunks: b = len(vs); vs += [tuple(v) for v in g.v]; fs += [[i + b for i in f[0]] for f in g.f]
    me = bpy.data.meshes.new('b'); me.from_pydata(vs, [], fs); ob = bpy.data.objects.new('b', me); sc.collection.objects.link(ob)
    m = ob.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m = ob.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = 1
    dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); bm.from_mesh(ob.evaluated_get(dg).to_mesh()); bm.normal_update(); o = V((seed * 5.1, seed * 2.7, seed))
    for v in bm.verts:
        p = v.co; n = v.normal.copy(); d = .05 * mn.noise(p * 1.1 + o) + .035 * mn.noise(p * 2.8 + o) + .02 * mn.noise(p * 7 + o) + layers * mn.noise(V((p.x * .25, p.y * .25, p.z * 3.2)) + o) * (1 - abs(n.z))
        d -= .11 * max(0, 1 - abs(mn.noise(p * .75 + o * 2)) / .035); v.co = p + n * d
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True)
    lo = [min(v.co[i] for v in bm.verts) for i in range(3)]; hi = [max(v.co[i] for v in bm.verts) for i in range(3)]; print('shape', [round(hi[i] - lo[i], 2) for i in range(3)])
    rc = random.Random(seed * 7 + 3); PL = []
    for _ in range(22): n = V((rc.gauss(0, 1), rc.gauss(0, 1), rc.gauss(.25, .75))).normalized(); PL.append((n, rc.uniform(.73, .94) * max(v.co.dot(n) for v in bm.verts)))
    def hewn(p):   # broken faces, meeting in hard edges
        for n, d in PL:
            e = p.dot(n) - d
            if e > 0: p = p - n * e * .96
        k = min(abs(p.dot(n) - d) for n, d in planes); return p * (1 - .055 * ss(.42, .12, k)) if p.z > .4 else p   # the seam lies in a groove
    for v in bm.verts: v.co = hewn(v.co)
    lo = [min(v.co[i] for v in bm.verts) for i in range(3)]; hi = [max(v.co[i] for v in bm.verts) for i in range(3)]
    for v in bm.verts: v.co = V(((v.co.x - lo[0]) / (hi[0] - lo[0]) * S - S / 2, (v.co.y - lo[1]) / (hi[1] - lo[1]) * S - S / 2, (v.co.z - lo[2]) / (hi[2] - lo[2]) * H))
    bm.to_mesh(me); bm.free(); ob.modifiers.clear(); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = tris / sum(len(p.vertices) - 2 for p in me.polygons); m.use_collapse_triangulate = True
    dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); bm.from_mesh(ob.evaluated_get(dg).to_mesh()); bmesh.ops.triangulate(bm, faces=bm.faces[:]); vs, fs = mesh_out(bm); bvh = BVHTree.FromBMesh(bm); bm.free(); bpy.data.objects.remove(ob); return vs, fs, bvh
def rock(name, chunks, seed, planes, tris=1900):
    rnd = random.Random(seed * 17 + (KIND == 'iron')); g = Geo(name); vs, fs, bvh = boulder(chunks, seed, tris, planes); g.add(vs, fs, 'stone', .5)
    P = [(V(n).normalized(), d) for n, d in planes]
    def dist(p): return [p.dot(n) - d for n, d in P] + [9.] * (3 - len(P))
    # places where a seam comes to the surface
    ar = []; tot = 0
    for f in fs: a, b, c = (vs[i] for i in f); tot += (b - a).cross(c - a).length / 2; ar.append(tot)
    import bisect; spots = []
    for _ in range(60000):
        f = fs[min(len(fs) - 1, bisect.bisect(ar, rnd.random() * tot))]; a, b, c = (vs[i] for i in f); u, v = rnd.random(), rnd.random()
        if u + v > 1: u, v = 1 - u, 1 - v
        p = a + (b - a) * u + (c - a) * v; n = (b - a).cross(c - a).normalized(); dd = min(range(len(P)), key=lambda i: abs(p.dot(P[i][0]) - P[i][1])); e = abs(p.dot(P[dd][0]) - P[dd][1])
        if p.z < .55 or n.z < -.25 or e > .34: continue
        r = rnd.uniform(.17, .50) * (1 - .6 * e / .34)
        if any((p - q).length < (r + s) * .66 for q, _, s, _ in spots): continue
        spots.append((p, n, r, dd))
        if len(spots) >= (66 if KIND == 'coal' else 42): break
    def crystal(kind, c, d, R, npt, k=.9):
        """broken lump: hull of random points on a box-like shape"""
        bm = bmesh.new()
        for _ in range(npt):
            q = V((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))); q /= max(abs(q.x), abs(q.y), abs(q.z)) ** .75 * q.length ** .25; bm.verts.new((q.x * d[0], q.y * d[1], q.z * d[2]))
        bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.triangulate(bm, faces=bm.faces[:])
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if max(v.co.z for v in f.verts) < -d[2] * .30], context='FACES'); v_, f_ = mesh_out(bm); bm.free(); g.add([c + R @ v for v in v_], f_, kind, rnd.random(), v_, None, k)
    for p, n, r, dd in spots:
        t = P[dd][0].cross(n); t = t.normalized() if t.length > .05 else n.orthogonal().normalized(); m = n.cross(t).normalized(); q = Matrix((t, m, n)).transposed() @ Matrix.Rotation(rnd.uniform(-.3, .3), 3, 'X') @ Matrix.Rotation(rnd.uniform(-.3, .3), 3, 'Y') @ Matrix.Rotation(rnd.uniform(-.7, .7), 3, 'Z')
        if KIND == 'coal': crystal('coalore', p - n * r * .10, (r * rnd.uniform(1.0, 1.45), r * rnd.uniform(.8, 1.05), r * rnd.uniform(.55, .95)), q, 13)
        else: crystal('ironore', p - n * r * .10, (r * rnd.uniform(1.0, 1.3), r * rnd.uniform(.85, 1.1), r * rnd.uniform(.65, .95)), q, 20)
    g.vn = [dist(v) for v in g.v]
    lo = [min(v[i] for v in g.v) for i in range(3)]; hi = [max(v[i] for v in g.v) for i in range(3)]; T = (S, S, H)
    g.v = [V([(v[i] - lo[i]) / (hi[i] - lo[i]) * T[i] - (T[i] / 2 if i < 2 else 0) for i in range(3)]) for v in g.v]; print(name, 'tris', g.tris(), 'chunks', len(spots), flush=True); return g
SHARP[0] = 36; kit.set_vein(KIND); G = []
random.seed(5); G.append(rock(KIND + '_a', [chunk((-.5, .2, 1.1), (2.5, 2.7, 2.2), 103, 14, (.52, .80), .3), chunk((1.6, -.7, .8), (1.9, 2.1, 1.6), 108, 11, (.60, .86), .9), chunk((.9, 1.7, .6), (1.8, 1.5, 1.2), 121, 10, (.60, .86), .2), chunk((-1.7, -1.8, .4), (1.4, 1.3, 1.1), 127, 9, (.62, .86))], 1, [((.75, .25, .62), .95), ((-.55, .80, .35), .25)]))
random.seed(6); G.append(rock(KIND + '_b', [chunk((-1.1, .3, 1.2), (2.0, 2.4, 2.1), 163, 13, (.54, .80), .5), chunk((1.3, .1, .8), (2.1, 2.5, 1.45), 167, 12, (.58, .82), -.3), chunk((-.2, -1.9, .4), (1.9, 1.2, 1.1), 174, 10, (.6, .84)), chunk((.4, 2.0, .4), (1.6, 1.2, 1.0), 171, 11, (.6, .84), .2)], 4, [((-.35, -.30, .88), 1.30), ((.88, -.42, .20), .55)]))
if __name__ == '__main__': run('ore_' + KIND, G, {'a': ((2, -13, 6), (0, 0, 1.2), 34), 'back': ((-3, 13, 6), (0, 0, 1.2), 34), 'far': ((4, -20, 7), (0, 0, 1.2), 30), 'close': ((-6.0, -6.0, 3.6), (-3.8, 0, 1.4), 28), 'close2': ((6.0, -6.0, 3.6), (3.8, 0, 1.4), 28)}, ('mist',), big=.62, spread=7.6, res=900, ground=(.20, .19, .16), floor=.7)
