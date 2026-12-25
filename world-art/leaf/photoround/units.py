"""Leaf photo round 2026-12-23: units (one texture sheet per set) and the pieces built from them at the old places.
tools\\heavy.ps1 blender world-art\\leaf\\photoround\\units.py <log> <size> <samples> <lant|road|office|soft> [geo]
-> <set>/<set>_color*.png, normal, roughness, <set>.glb, view_*.jpg, pos.json (centre and size of every piece, Roblox axes)
Blender axes: front = -Y, ground z = 0. Roblox (x, y, z) = Blender (x, z, -y)."""
import os, sys, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np
SET = a_[2]; R3 = Matrix.Rotation; LEAF = os.path.dirname(W) + '/'
B = lambda p: V((p[0], -p[2], p[1]))     # Roblox/glb point to Blender

# ---------------------------------------------------------------- old meshes: middle and size of every loose piece
def parts(f, name):
    b = open(LEAF + f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); D = b[28 + n:]
    def acc(i):
        a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; d = {5126: '<f4', 5125: '<u4', 5123: '<u2'}[a['componentType']]; c = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
        return np.frombuffer(D, d, a['count'] * c, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, c)
    p = j['meshes'][[q for q in j['nodes'] if q['name'] == name][0]['mesh']]['primitives'][0]; Q = acc(p['attributes']['POSITION']); F = acc(p['indices']).reshape(-1, 3).astype(int)
    _, inv = np.unique(np.round(Q, 3), axis=0, return_inverse=True); inv = inv.ravel(); par = list(range(inv.max() + 1))
    def fd(q):
        while par[q] != q: par[q] = par[par[q]]; q = par[q]
        return q
    for t in inv[F]:
        for q in t[1:]: par[fd(q)] = fd(t[0])
    lab = np.array([fd(inv[t[0]]) for t in F]); out = []
    for l in dict.fromkeys(lab): q = Q[F[lab == l].ravel()]; out.append(((q.max(0) + q.min(0)) / 2, q.max(0) - q.min(0), q))
    return out

# ---------------------------------------------------------------- shapes
def shell(g, mat, prof, n, a0=0., a1=2 * pi, tint=.5, k=1., wob=0.):
    """turned skin from angle a0 to a1 with one clean strip of texture"""
    m = len(prof); vs = [V((cos(lerp(a0, a1, j / n)) * r, sin(lerp(a0, a1, j / n)) * r, z)) for r, z in prof for j in range(n + 1)]; w = n + 1; R = max(r for r, _ in prof); ln = [0]
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]): ln.append(ln[-1] + hypot(r1 - r0, z1 - z0))
    fs = [[i * w + j, i * w + j + 1, (i + 1) * w + j + 1, (i + 1) * w + j] for i in range(m - 1) for j in range(n)]; per = (a1 - a0) * R
    return g.add(vs, fs, mat, tint, [(j / n * per, 0, prof[i][1]) for i in range(m) for j in range(w)], [[(j / n * per, ln[i]), ((j + 1) / n * per, ln[i]), ((j + 1) / n * per, ln[i + 1]), (j / n * per, ln[i + 1])] for i in range(m - 1) for j in range(n)], k)
def meta(g, mat, blobs, tris, res=.09, tint=.5, k=1., thr=.4, smooth=1):
    """one skin over balls ((x,y,z), r, (sx,sy,sz)); for animals and bags"""
    md = bpy.data.metaballs.new('mb'); md.resolution = res; md.threshold = thr; o = bpy.data.objects.new('mb', md); bpy.context.scene.collection.objects.link(o)
    for p, r, s in blobs: e = md.elements.new(type='ELLIPSOID'); e.co = p; e.radius = r * 1.5; e.size_x, e.size_y, e.size_z = s
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); q = bpy.data.objects.new('mt', me); bpy.context.scene.collection.objects.link(q)
    if smooth: s = q.modifiers.new('s', 'SMOOTH'); s.iterations = smooth; s.factor = .5
    me.calc_loop_triangles(); d = q.modifiers.new('d', 'DECIMATE'); d.ratio = min(1, tris / max(1, len(me.loop_triangles))); d.use_collapse_triangulate = True; bpy.context.view_layer.update(); e = bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    vs = [v.co.copy() for v in e.vertices]; fs = [list(p.vertices) for p in e.polygons]; bpy.data.objects.remove(q); return g.add(vs, fs, mat, tint, k=k)
def outline(g, mat, poly, y0, y1, bev=.04, tint=.5, k=1.):
    """board from an outline (x, z), front y0, back y1, broken edges; grain along x"""
    n = len(poly); c = sum((V((p[0], 0, p[1])) for p in poly), V()) / n; ar = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n)); P = poly if ar > 0 else poly[::-1]
    def ins(q, d):
        out = []
        for i in range(n):
            a, b_, c_ = V(P[i - 1]).to_2d(), V(P[i]).to_2d(), V(P[(i + 1) % n]).to_2d(); e, f = (b_ - a).normalized(), (c_ - b_).normalized(); m = V((-(e.y + f.y), e.x + f.x)).to_2d(); m = m / max(.3, m.length_squared) * 2 if m.length > 1e-4 else m; out.append(V((b_.x + m.x * d * .5 * 1, q, b_.y + m.y * d * .5 * 1)))
        return out
    P = [(p[0], p[1], 0) for p in P]; rings = [ins(y0, bev), ins(y0 + bev, 0), ins(y1 - bev, 0), ins(y1, bev)]; vs = [p for r in rings for p in r]; fs = [list(range(n)), [3 * n + j for j in range(n)][::-1]]
    for i in range(3): fs += [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for j in range(n)]
    return g.add(vs, fs, mat, tint, [(v.x, v.y, v.z) for v in vs], None, k)
def strap(g, p, d, w=.16, t=.03): box(g, 'iron', p, d, bev=.015, jit=.003)
def flip(g, i0=0):
    return g

G = {}
def new(n): G[n] = Geo(n); return G[n]
COMP = {}
def comp(n, items): COMP[n] = items     # items: (unit, 4x4)
def at(p, s=1., rz=0., rx=0., ry=0.): s = s if isinstance(s, tuple) else (s,) * 3; return Matrix.Translation(V(p)) @ R3(rz, 4, 'Z') @ R3(ry, 4, 'Y') @ R3(rx, 4, 'X') @ Matrix.Diagonal((*s, 1))

if SET == 'lant':
    PALS = ('red', 'cream'); random.seed(4)
    g = new('half'); prof = [(.40, -.88), (.66, -.80), (.86, -.60), (.965, -.32), (1.0, 0), (.965, .32), (.86, .60), (.66, .80), (.40, .88)]; shell(g, 'lpaper', prof, 7, 0, pi, .5, 1.)
    c = new('cap')
    for s in (-1, 1):
        P = [(.44, .82), (.46, .86), (.46, .97), (.40, 1.0), (0.001, 1.0)]; lathe(c, 'lacq', [(r, z) for r, z in P] if s > 0 else [(r, -z) for r, z in P[::-1]], 10, tint=.5, k=.8)
    lathe(c, 'brass', [(.10, .99), (.12, 1.04), (.05, 1.10), (.001, 1.10)], 6); tube(c, 'lacq', [(0, 0, 1.08), (0, 0, 1.30)], .035, 4, False)
    lathe(c, 'brass', [(.001, -1.12), (.07, -1.10), (.09, -1.04), (.06, -.99)], 6); lathe(c, 'seal', [(.001, -1.72), (.15, -1.70), (.13, -1.42), (.07, -1.14), (.05, -1.09)], 7, k=.8)
    t = new('capshort')      # lamp with its own hanger in the old model: only the two rings
    for s in (-1, 1):
        P = [(.44, .82), (.46, .86), (.46, .97), (.40, 1.0), (0.001, 1.0)]; lathe(t, 'lacq', [(r, z) for r, z in P] if s > 0 else [(r, -z) for r, z in P[::-1]], 10, tint=.5, k=.8)
    def lan(c, s, cap='cap', turn=0.):
        """c, s = middle and size of the old ball (Roblox axes)"""
        r = (s[0] + s[2]) / 4; h = s[1] / 1.76; q = at(B(c), (r, r, h), turn); return [('half', q), ('half', q @ R3(pi, 4, 'Z')), (cap, q)]
    def swap(n, f, node, cap='cap', turn=.7): comp(n, [x for i, (c, s, _) in enumerate(parts(f, node)) if s[1] > .9 for x in lan(c, s, cap, turn * i)])
    swap('L_string', 'leafkit_7.glb', 'lanterns__lamp'); swap('L_cart', 'lifekit.glb', 'foodcart__lred', 'capshort'); swap('L_elder', 'leafkit_2.glb', 'landmark__paper'); swap('L_room', 'shopkit3.glb', 'shop3in__paper', 'capshort')
    swap('L_bath', 'inkit.glb', 'in_bath__paper', 'capshort'); swap('L_cgate', 'groundkit.glb', 'cgate__paper', 'capshort'); comp('L_one', lan((0, 0, 0), (2.3, 2.1, 2.3), 'capshort')); comp('L_tassel', lan((0, 0, 0), (2.3, 2.1, 2.3)))

elif SET == 'road':
    PALS = ('leaf',); random.seed(8)
    # arm of a road sign: two joined boards, pointed; origin = middle of the old board (post side = -x)
    g = new('arm'); L = 3.55; outline(g, 'wood', [(-L, -.72), (L - .78, -.76), (L, .0), (L - .80, .76), (-L + .05, .74), (-L - .10, .22), (-L + .02, -.1)], -.15, .15, .05, .55)
    for x in (-L + .42,): box(g, 'iron', (x, 0, 0), (.24, .37, 1.62), bev=.02, jit=.004); [rivet(g, 'iron', (x, s * .185, z), (0, s, 0), .06, .045) for s in (-1, 1) for z in (-.55, 0, .55)]
    for s in (-1, 1):   # raised edge, so the text lies in a field
        for a, b_ in (((-L + .75, -.60), (L - .86, -.63)), ((-L + .75, .60), (L - .88, .63)), ((L - .86, -.63), (L - .22, 0)), ((L - .88, .63), (L - .22, 0))): beam(g, 'wood', (a[0], s * .158, a[1]), (b_[0], s * .158, b_[1]), .055, .09, .015, .004, (0, 1, 0), .9)
    # name sign at the gate: posts on stone feet, beam, small shingle roof, hanging board
    g = new('name')
    for s in (-1, 1):
        x = s * 3.0; stone(g, 'stone', (x, 0, .18), (.82, .82, .62), 3 + s, 10, 2, .4 * s, .05, -.42, .4, 1, (.72, .93), 90); box(g, 'wood', (x, 0, 3.4), (.56, .56, 6.6), (0, 0, s * 2), .07, .02, .25); box(g, 'iron', (x, 0, 1.05), (.63, .63, .18), (0, 0, s * 2), .02, .005)
        beam(g, 'wood', (x, 0, 5.3), (x - s * 1.0, 0, 6.35), .26, .3, .04, .012, (0, 1, 0), .4); box(g, 'wood', (x, 0, 6.85), (.36, 1.7, .3), (0, 0, 0), .05, .012, .35)
    box(g, 'wood', (0, 0, 6.45), (8.2, .42, .48), (0, .3, 0), .06, .02, .3)
    RZ, EZ, RY = 7.75, 6.98, 1.25
    for s in (-1, 1):
        n = V((0, s * (RZ - EZ), RY)).normalized(); d = V((0, s * RY, EZ - RZ)).normalized(); Ls = hypot(RY, RZ - EZ); a = V((0, 0, RZ - .10)); q = [V((-4.3, 0, 0)) + a, V((4.3, 0, 0)) + a]; e = d * Ls; vs = [q[0], q[1], q[1] + e, q[0] + e]; f = [0, 1, 2, 3] if (q[1] - q[0]).cross(e).dot(n) < 0 else [3, 2, 1, 0]; g.add(vs, [f], 'wood', .1, k=.5); NT = 11; RR = 3
        for r in range(RR):
            t0 = Ls * r / RR - .05; w = 8.7 / NT
            for i in range(NT + r % 2):
                x0 = max(-4.38, -4.35 + (i - .5 * (r % 2)) * w); x1 = min(4.38, -4.35 + (i - .5 * (r % 2) + 1) * w); l = Ls / RR + .14 + U(-.03, .04); h1 = .15 + U(-.015, .02); P = []
                for x in (x0 + .015, x1 - .015): P += [a + V((x, 0, 0)) + d * t0 + n * .09, a + V((x, 0, 0)) + d * (t0 + l) + n * (.03 + h1), a + V((x, 0, 0)) + d * (t0 + l) + n * .03]
                fs = [[0, 1, 4, 3], [1, 2, 5, 4], [0, 2, 1], [3, 4, 5]]; ok = (P[1] - P[0]).cross(P[4] - P[0]).dot(n) > 0; g.add(P, fs if ok else [f_[::-1] for f_ in fs], 'tile')
    tube(g, 'tile', [(-4.5, 0, RZ + .04), (0, 0, RZ + .02), (4.5, 0, RZ + .04)], .17, 8, True, .4); [beam(g, 'wood', (x, s * 1.2, EZ - .06), (x, 0, RZ - .2), .2, .2, .03, .01, (1, 0, 0), .3) for x in (-3.9, 3.9) for s in (-1, 1)]
    for i, (z, h) in enumerate(((3.72, .72), (4.45, .74), (5.18, .70))): box(g, 'wood', (U(-.02, .02), 0, z), (4.86, .22, h), (0, U(-.1, .1), 0), .03, .008, .72 + .1 * (i % 2))
    for x in (-2.32, 2.32): box(g, 'wood', (x, 0, 4.45), (.3, .34, 2.4), (0, 0, 0), .04, .012, .2)
    for z in (3.28, 5.62): box(g, 'wood', (0, 0, z), (4.94, .34, .24), (0, 0, 0), .04, .012, .2)
    for x in (-1.75, 1.75):
        box(g, 'iron', (x, 0, 5.62), (.2, .4, .3), bev=.015, jit=.003)
        for i in range(3): ring3(g, 'iron', (x, 0, 5.86 + i * .15), (1, 0, 0) if i % 2 else (0, 1, 0), .085, .025, 7, 4)
    # board for the shop marks over the market (old panel 2.3 x 1.8)
    g = new('panel')
    for i, (z, h) in enumerate(((-.56, .54), (0, .56), (.56, .54))): box(g, 'wood', (0, 0, z), (2.06, .10, h), (0, 0, 0), .02, .005, .25 + .3 * (i % 2), k=1.2)
    for x in (-1.1, 1.1): box(g, 'wood', (x, 0, 0), (.2, .2, 1.9), (0, 0, 0), .035, .01, .8)
    for z in (-.88, .88): box(g, 'wood', (0, 0, z), (2.5, .22, .2), (0, 0, 0), .035, .01, .85)
    [rivet(g, 'iron', (x, s * .115, z), (0, s, 0), .045, .035) for x in (-1.1, 1.1) for z in (-.88, .88) for s in (-1, 1)]
    # water gate: iron bars in a timber frame, fits the arch (radius 6); origin = middle of the opening at the arch springing, bars go down 7
    g = new('grate'); H = lambda x: 4.55 * math.sqrt(max(0, 1 - (x / 5.75) ** 2))
    for i in range(-6, 7):
        x = i * .86; top = H(x) - .05; tube(g, 'iron', [(x, 0, top), (x, 0, -6.6)], .13, 6, False, U(.2, .8), .55); lathe(g, 'iron', [(.001, -7.1), (.13, -6.6)], 6, (x, 0, 0), None, .6)
    for z in (2.2, -1.2, -4.2):
        xx = 5.75 * math.sqrt(max(0, 1 - (max(0, z) / 4.55) ** 2)) - .05; box(g, 'iron', (0, 0, z), (2 * xx, .36, .3), bev=.03, jit=.006, k=.7); [rivet(g, 'iron', (i * .86, -.19, z), (0, -1, 0), .10, .07) for i in range(-6, 7) if abs(i * .86) < xx - .1]
    pts = [(cos(t) * 5.75, 0, sin(t) * 4.55) for t in [pi * i / 14 for i in range(15)]]; tube(g, 'iron', pts, .2, 6, False, .4, .7); [tube(g, 'iron', [(s * 5.75, 0, .1), (s * 5.75, 0, -7)], .2, 6, False, .4, .6) for s in (-1, 1)]
    lathe(g, 'iron', [(.001, -.25), (.55, -.25), (.55, .1), (.42, .22), (.001, .22)], 14, (0, -.05, 2.2), .5, 1, R3(pi / 2, 3, 'X')); lathe(g, 'brass', [(.001, -.02), (.2, -.02), (.2, .08), (.001, .1)], 10, (0, -.27, 2.2), .5, 1, R3(pi / 2, 3, 'X'))
    # sunken hearth 4.2 x 4.2 with raked ash, embers, two iron sticks
    g = new('hearth')
    for i in range(4):
        q = R3(i * pi / 2, 3, 'Z'); c = q @ V((.0, -1.96, .22)); box(g, 'wood', c, (4.2 if i % 2 == 0 else 3.66, .32, .44), q @ R3(0, 3, 'Z'), .05, .012, .3 + .15 * i)
        if i % 2 == 0: [box(g, 'wood', q @ V((s * 1.96, -1.96, .455)), (.24, .24, .05), q, .015, .004, .9) for s in (-1, 1)]
    N_ = 9; hh = lambda x, y: .17 + .13 * math.exp(-(x * x + y * y) / .8) + .03 * mn.noise(V((x * 2, y * 2, 3))); vs = [(-1.84 + 3.68 * i / N_, -1.84 + 3.68 * j / N_, hh(-1.84 + 3.68 * i / N_, -1.84 + 3.68 * j / N_)) for i in range(N_ + 1) for j in range(N_ + 1)]; w = N_ + 1
    g.add(vs, [[i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1] for i in range(N_) for j in range(N_)], 'gash', .5, vs, [[(vs[k_][0], vs[k_][1]) for k_ in (i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1)] for i in range(N_) for j in range(N_)])
    rnd = random.Random(5)
    for i in range(11): a = i * 2.4; r = .62 * math.sqrt(i / 11); lump(g, 'coalhot', (cos(a) * r, sin(a) * r, .33 - r * .12), rnd.uniform(.15, .24), (1, .8, .62), .2)
    for a in (.6, 2.5, 4.4): log(g, (cos(a) * 1.05, sin(a) * 1.05, .33), (cos(a) * .18, sin(a) * .18, .42), .10, .08, 7, int(a * 10), 'bark', 'coalhot', 3, .06, .03)
    for x in (1.25, 1.4): tube(g, 'iron', [(x, -1.35, .52), (x - .08, -1.3, .02)], .03, 5, False); ring3(g, 'iron', (x + .005, -1.36, .57), (0, 1, 0), .06, .02, 7, 4)
    # kettle on a bamboo pot hook with a carved fish as lever; origin = hearth floor, hangs to z = 8.4 (rope above that)
    g = new('hook'); kz = 1.0; KP = [(.001, 0), (.42, .02), (.66, .18), (.74, .42), (.68, .66), (.46, .82), (.34, .86), (.34, .92), (.30, .93), (.12, 1.0), (.06, 1.02), (.06, 1.1), (.10, 1.16), (.001, 1.2)]; lathe(g, 'iron', [(r, z + kz) for r, z in KP], 14, tint=.4)
    tube(g, 'iron', [(-.66, 0, kz + .52), (-.95, 0, kz + .66), (-1.08, 0, kz + .92)], [.13, .09, .065], 7); pts = [(cos(t) * .52, 0, kz + .82 + sin(t) * .78) for t in [pi * i / 10 for i in range(11)]]; tube(g, 'iron', pts, .035, 5, False)
    tube(g, 'iron', [(0, .0, kz + 1.52), (.09, 0, kz + 1.62), (.05, 0, kz + 1.80), (0, 0, kz + 1.95), (0, 0, kz + 3.0)], .04, 5)
    tube(g, 'bamboo', [(0, 0, 3.5), (0, 0, 4.7), (0, 0, 5.9), (0, 0, 7.1), (0, 0, 8.2)], .17, 9, True, .5, .9)
    for z in (4.3, 5.5, 6.7, 7.9): ring3(g, 'bamboo', (0, 0, z), (0, 0, 1), .17, .03, 9, 4)
    F = [(-.62, -.02), (-.40, -.17), (.0, -.21), (.35, -.10), (.55, -.20), (.68, -.16), (.60, .0), (.68, .18), (.52, .20), (.35, .10), (.0, .22), (-.40, .16)]; g0 = len(g.v); outline(g, 'wood', [(x, z + 3.75) for x, z in F], -.10, .10, .035, .85, 1.3); [rivet(g, 'iron', (-.36, s * .10, 3.80), (0, s, 0), .04, .02) for s in (-1, 1)]; ropetube(g, [(-.05, 0, 3.95), (-.08, .1, 4.3), (0, .2, 4.6)], .03, 5)
    tube(g, 'rope', [(0, 0, 8.15), (0, 0, 8.4)], .06, 6)
    # sign post without arms: stone foot, squared post, two bands, small shingled cap; origin = ground
    g = new('post'); stone(g, 'stone', (0, 0, .15), (1.05, 1.0, .62), 9, 10, 2, .3, .05, -.5, .4, 1, (.72, .93), 90); box(g, 'wood', (0, 0, 5.6), (.62, .62, 11.0), (0, 0, 0), .07, .018, .3)
    for z in (1.0, 3.6): box(g, 'iron', (0, 0, z), (.70, .70, .2), (0, 0, 0), .02, .005); [rivet(g, 'iron', (s * .35, 0, z), (s, 0, 0), .06, .04) for s in (-1, 1)]; [rivet(g, 'iron', (0, s * .35, z), (0, s, 0), .06, .04) for s in (-1, 1)]
    box(g, 'wood', (0, 0, 11.12), (1.1, 1.1, .16), (0, 0, 0), .03, .008, .4)
    for i in range(4):
        q = R3(i * pi / 2, 3, 'Z'); n = (q @ V((0, -.62, .78))).normalized()
        for r_, (z0, z1, w0, w1) in enumerate(((11.52, 11.16, .52, .86), (11.92, 11.46, .06, .60))):
            P = [q @ V(v) for v in ((-w1, -w1, z1), (w1, -w1, z1), (w0, -w0, z0), (-w0, -w0, z0), (-w1, -w1, z1 - .07), (w1, -w1, z1 - .07))]; g.add(P, [[0, 1, 2, 3], [4, 5, 1, 0]], 'tile', .3 + .2 * r_)
    lathe(g, 'wood', [(.10, 11.86), (.15, 11.98), (.10, 12.12), (.001, 12.2)], 7, tint=.6)
    # inn sign: framed boards with a raised brass moon and two stars; 2.75 x 1.95, front = -y
    g = new('inn')
    for i, (z, h) in enumerate(((-.58, .56), (0, .58), (.58, .56))): box(g, 'wood', (0, 0, z), (2.3, .10, h), (0, 0, 0), .02, .005, .2 + .3 * (i % 2), k=1.2)
    for x in (-1.22, 1.22): box(g, 'wood', (x, 0, 0), (.22, .24, 1.95), (0, 0, 0), .035, .01, .8)
    for z in (-.88, .88): box(g, 'wood', (0, 0, z), (2.75, .26, .2), (0, 0, 0), .035, .01, .85)
    [rivet(g, 'iron', (x, -.135, z), (0, -1, 0), .05, .035) for x in (-1.22, 1.22) for z in (-.88, .88)]
    A0 = [(cos(a_) * .56 - .28, sin(a_) * .56) for a_ in [pi * (.30 + 1.40 * i / 12) for i in range(13)]]; e0, e1 = A0[-1], A0[0]; cx = .04; r1 = hypot(e1[0] - cx, e1[1]); b0 = math.atan2(e0[1], e0[0] - cx) % (2 * pi); b1 = math.atan2(e1[1], e1[0] - cx) % (2 * pi)
    outline(g, 'brass', A0 + [(cx + cos(lerp(b0, b1, i / 10)) * r1, sin(lerp(b0, b1, i / 10)) * r1) for i in range(1, 10)], -.12, -.04, .02)
    for sx, sz, sr in ((.42, .26, .21), (.72, -.22, .15)): outline(g, 'brass', [(sx + cos(pi / 2 + i * pi / 5) * sr * (1 if i % 2 == 0 else .45), sz + sin(pi / 2 + i * pi / 5) * sr * (1 if i % 2 == 0 else .45)) for i in range(10)], -.11, -.04, .012)
    comp('R_post', [('post', at((0, 0, 0)))]); comp('R_inn', [('inn', at((0, 0, 0)))])
    comp('R_arm', [('arm', at((0, 0, 0)))]); comp('R_name', [('name', at((0, 0, 0)))]); comp('R_panel', [('panel', at((0, 0, 0)))]); comp('R_grate', [('grate', at((0, 0, 0)))]); comp('R_hearth', [('hearth', at((0, 0, 0)))]); comp('R_hook', [('hook', at((0, 0, 0)))])

elif SET == 'office':
    PALS = ('leaf',); random.seed(12)
    def roll(g, p, L, r, rz=0., band='ribred', rods=True, seed=0, paper='paper'):
        c, s = cos(rz), sin(rz); d = V((c, s, 0)); p = V(p); log(g, p - d * L / 2, p + d * L / 2, r, r, 9, seed + 3, paper, paper, 1, .02, 0); q = V((-s, c, 0))
        tube(g, band, [p + (q * cos(2 * pi * j / 9) + V((0, 0, 1)) * sin(2 * pi * j / 9)) * (r + .012) + d * .02 for j in range(9)], .03, 4, False, closed=True)
        if rods: [lathe(g, 'lacq', [(.001, -.10), (r * .42, -.10), (r * .5, -.04), (r * .36, .0)] if e < 0 else [(r * .36, 0), (r * .5, .04), (r * .42, .10), (.001, .10)], 7, p + d * e * L / 2, .5, 1, Matrix((V((-s, c, 0)), V((0, 0, 1)), d)).transposed() if True else None) for e in (-1, 1)]
    # scrolls lying in a pile on the shelf, ends to the front: 1.5 x .8 x 1.0
    g = new('pile'); bands = ('ribred', 'ribblue', 'ribgold'); i = 0
    for r_, (n_, z) in enumerate(((5, .14), (4, .38), (3, .62))):
        for j in range(n_): i += 1; roll(g, ((j - (n_ - 1) / 2) * .285 + U(-.01, .01), U(-.05, .03), z), .72, .132, pi / 2 + U(-.05, .05), bands[(i * 2 + r_) % 3], True, i)
    # books lying and a small box: 1.5 x .8 x 1.0
    g = new('books'); z = 0
    for i in range(6):
        h = U(.12, .17); wx, wy = U(.82, .95), U(.60, .68); r = U(-5, 5); box(g, 'paper', (-.28, 0, z + h / 2), (wx - .05, wy - .04, h * .74), (0, 0, r), .01, .003, k=.8); [box(g, ('ribblue', 'ribred', 'leather', 'ribblue', 'ribgold', 'leather')[i], (-.28, 0, z + (h * .92 if t else h * .08)), (wx, wy, h * .16), (0, 0, r), .008, .002, k=.8) for t in (0, 1)]; z += h
    box(g, 'wood', (.52, .02, .26), (.52, .56, .52), (0, 0, 4), .03, .006, .7); box(g, 'wood', (.52, .02, .55), (.58, .62, .09), (0, 0, 4), .025, .005, .3); rivet(g, 'brass', (.50, -.28, .42), (0, -1, 0), .05, .04, 7); roll(g, (.52, .0, .74), .70, .12, .12, 'ribred', True, 40)
    # tray with slips: 1.9 x 1.3
    g = new('tray'); box(g, 'wood', (0, 0, .05), (1.9, 1.3, .08), bev=.02, jit=.005, tint=.4); [box(g, 'wood', (0, s * .62, .14), (1.92, .07, .2), bev=.02, jit=.005, tint=.6) for s in (-1, 1)]; [box(g, 'wood', (s * .92, 0, .14), (.07, 1.2, .2), bev=.02, jit=.005, tint=.6) for s in (-1, 1)]
    for i in range(6): w, h = U(.78, .9), U(1.0, 1.1); p = V((-.42 + U(-.03, .03), U(-.03, .03), .105 + i * .028)); q = R3(U(-.09, .09), 3, 'Z'); b_ = .035 * (i == 5); g.add([p + q @ V((x * w / 2, y * h / 2, b_ * (x > 0) * (y > 0) * 2)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[0, 1, 2, 3]], 'script', .5, k=1.1) if i == 5 else box(g, 'paper', p, (w, h, .024), (0, 0, U(-5, 5)), .004, .002)
    for i in range(3): roll(g, (.46 + (i % 2) * .02, -.32 + i * .30, .21), .74, .11, U(-.12, .12), bands[i], False, 50 + i)
    # open ledger with brush rest, ink stone, stamp: 4.6 wide
    g = new('desk')
    for s in (-1, 1): cloth(g, 'paper', lambda u, v, s=s: (s * u * .78, -.55 + v * 1.1, .075 + .055 * sin(min(1, u * 1.25) * pi) + .01), 5, 2, .4, False, k=1.2)
    [g.add([(s * .08 if e == 0 else s * .68, -.42 + i * .17 + d_, .155 if e == 0 else .10) for e, d_ in ((0, 0), (1, 0), (1, .03), (0, .03))], [[0, 1, 2, 3] if s > 0 else [3, 2, 1, 0]], 'eye', .5, k=.4) for s in (-1, 1) for i in range(5)] if False else None
    box(g, 'ribblue', (0, 0, .03), (1.68, 1.18, .06), bev=.015, jit=.004); box(g, 'wood', (2.2, -.05, .25), (.72, .62, .5), (0, 0, 5), .03, .006, .2); box(g, 'seal', (2.2, -.05, .56), (.34, .34, .13), (0, 0, 12), .02, .004); box(g, 'wood', (2.2, -.05, .78), (.24, .24, .32), (0, 0, 12), .05, .006, .8)
    lathe(g, 'lacq', [(.24, 0), (.27, .06), (.22, .38), (.25, .44), (.20, .44), (.17, .2), (.001, .18)], 11, (-1.7, .05, 0)); [(tube(g, 'bamboo', [(-1.7 + .08 * cos(a), .05 + .08 * sin(a), .2), (-1.7 + .26 * cos(a), .05 + .26 * sin(a), h)], .026, 5, True), lathe(g, 'eye', [(.034, 0), (.045, .06), (.001, .2)], 5, (-1.7 + .26 * cos(a), .05 + .26 * sin(a), h))) for a, h in ((.5, .86), (2.4, .80), (4.2, .92))]
    box(g, 'eye', (-1.15, -.2, .05), (.42, .6, .1), (0, 0, -6), .03, .005, k=.8)
    # three rolls lying on the counter
    g = new('three'); [roll(g, (U(-.05, .05), y, z), 1.7, .19, U(-.03, .03), b_, True, 60 + i) for i, (y, z, b_) in enumerate(((-.2, .19, 'ribred'), (.2, .19, 'ribblue'), (0, .53, 'ribgold')))]
    # rolls standing in the barrel (length 3.2), origin at their feet
    g = new('stand')
    for i, (x, y, tx, ty, L, b_) in enumerate(((-.42, .1, -.14, .05, 3.2, 'ribred'), (.36, .3, .12, .10, 2.9, 'ribblue'), (.05, -.42, .02, -.14, 3.3, 'ribgold'), (.45, -.3, .18, -.05, 2.6, 'ribred'))):
        p = V((x, y, 0)); d = V((tx, ty, 1)).normalized(); log(g, p, p + d * L, .19, .19, 9, 70 + i, 'paper', 'paper', 1, .02, 0); x_ = d.orthogonal().normalized(); y_ = d.cross(x_); c_ = p + d * L * .72; tube(g, b_, [c_ + (x_ * cos(2 * pi * j / 9) + y_ * sin(2 * pi * j / 9)) * .205 for j in range(9)], .035, 4, False, closed=True)
    # map table 6 x 4.2, top at 3.05; map with weights, pins, a roll
    g = new('table'); [box(g, 'wood', (0, -1.575 + i * 1.05, 2.95), (6.0 + U(-.04, .04), 1.03, .24), (0, 0, 0), .04, .012, .25 + .2 * (i % 3)) for i in range(4)]
    for sx in (-1, 1):
        for sy in (-1, 1): beam(g, 'wood', (sx * 2.45, sy * 1.6, 0), (sx * 2.45, sy * 1.6, 2.84), .34, .34, .04, .012, (0, 1, 0), .15)
        box(g, 'wood', (sx * 2.45, 0, 2.62), (.24, 3.2, .34), bev=.03, jit=.01, tint=.2); box(g, 'wood', (sx * 2.45, 0, .55), (.2, 3.2, .24), bev=.03, jit=.01, tint=.2)
    box(g, 'wood', (0, 0, .55), (4.9, .22, .24), bev=.03, jit=.01, tint=.3); cloth(g, 'map', lambda u, v: (-2.4 + u * 4.8 + .05 * sin(v * 5), -1.6 + v * 3.2, 3.085 + .16 * max(0, u - .9) * 10 * (u > .9) * .6 + .012 * sin(u * 9 + v * 4)), 8, 4, .5, False, k=1.25)
    for x, y, m in ((-.9, .5, 'seal'), (1.5, -.55, 'ribblue'), (.35, .95, 'seal')): lathe(g, m, [(.13, 0), (.10, .05), (.05, .10), (.045, .30), (.10, .38), (.08, .48), (.001, .52)], 7, (x, y, 3.09))
    for x, y in ((-2.25, 1.4), (-2.2, -1.42)): stone(g, 'stone', (x, y, 3.16), (.2, .16, .11), int(x * 9 + y), 6, 1, y, .05, None, .3)
    roll(g, (2.62, -.1, 3.26), 3.0, .18, pi / 2, 'ribred', True, 90)
    # slip board 7 x 5 with ledge, origin = middle of the old panel, front -Y
    g = new('slips'); [box(g, 'wood', (0, .02, -2.1 + i * .84), (6.7, .14, .83), (0, U(-.05, .05), 0), .02, .006, .1 + .13 * (i % 4), k=.85) for i in range(6)]
    for x in (-3.42, 3.42): box(g, 'wood', (x, 0, 0), (.3, .3, 5.2), bev=.04, jit=.01, tint=.8)
    for z in (-2.56, 2.56): box(g, 'wood', (0, 0, z), (7.4, .32, .3), bev=.04, jit=.01, tint=.8)
    box(g, 'wood', (0, -.34, -2.62), (7.3, .62, .16), bev=.03, jit=.01, tint=.6); [tube(g, 'rope', [(-3.2, -.10, z + .02), (-1.1, -.09, z - .05), (1.1, -.09, z - .05), (3.2, -.10, z + .02)], .022, 4, False) for z in (1.72, .22)]
    rnd = random.Random(3)
    def slip(x, z, w, h, kind, rot, nail='iron'):
        c, s = cos(rot), sin(rot)
        def P(u, v): a, b_ = (u - .5) * w, (v - 1) * h; return (x + a * c - b_ * s, -.085 - .10 * (1 - v) ** 2 * (.5 + u * .6), z + a * s + b_ * c)
        cloth(g, kind, P, 2, 3, rnd.random(), False, k=1.15); box(g, 'wood', (x - s * -.02, -.12, z - .02), (.09, .07, .22), (0, 0, 0), .01, .003, .95)
    for r, z in enumerate((1.72, .22)):
        x = -2.85
        while x < 2.9: w = rnd.uniform(.62, .86); slip(x + w / 2, z + .02, w, rnd.uniform(.95, 1.22), 'paper', rnd.uniform(-.06, .06)); x += w + rnd.uniform(.10, .5)
    for i, x in enumerate((-2.4, -1.5, 1.2, 2.3)): roll(g, (x, -.38, -2.40), .85, .115, U(-.15, .15), bands[i % 3], True, 100 + i)
    # bench with a woven mat 6.6 x 1.5, top 1.95
    g = new('bench'); [box(g, 'wood', (0, s * .37, 1.8), (6.6, .72, .24), (0, 0, 0), .05, .014, .35 + .2 * s) for s in (-1, 1)]
    for x in (-2.55, 2.55): [beam(g, 'wood', (x + (.12 if x > 0 else -.12), s * .56, 0), (x, s * .45, 1.7), .28, .26, .04, .012, (1, 0, 0), .2) for s in (-1, 1)]; box(g, 'wood', (x, 0, 1.56), (.26, 1.3, .24), bev=.03, jit=.01, tint=.3)
    box(g, 'wood', (0, 0, .75), (5.2, .16, .26), bev=.03, jit=.01, tint=.3); cloth(g, 'ribred', lambda u, v: (-2.55 + 5.1 * u, -.8 + 1.6 * v, 1.95 + .035 * sin(v * pi) ** .4 - .22 * (max(0, abs(v - .5) - .47) * 33) + .006 * sin(u * 23)), 8, 8, .4, False)
    for n_ in ('pile', 'books', 'tray', 'desk', 'three', 'stand', 'table', 'slips', 'bench'): comp('O_' + n_, [(n_, at((0, 0, 0)))])

elif SET == 'soft':
    PALS = ('leaf',); random.seed(21)
    # ---- small brown bird, 1.1 long
    g = new('bird'); meta(g, 'birdfur', [((0, .10, .32), .17, (1, 1.5, .95)), ((0, -.10, .40), .15, (1, 1.1, 1.05)), ((0, -.24, .55), .125, (1, 1.05, 1)), ((0, .30, .31), .08, (1, 1.6, .7))], 210, .035)
    for s in (-1, 1):
        W_ = [(s * .14, -.10, .43), (s * .175, .05, .42), (s * .12, .26, .37), (s * .045, .44, .335), (s * .10, .20, .28), (s * .165, .0, .30)]; c = (s * .195, .06, .355); g.add([c] + W_, [[0, 1 + i, 1 + (i + 1) % 6][::s] for i in range(6)], 'birdfur', .3)
        for a in (-.5, 0, .5): tube(g, 'beak', [(s * .06, -.03, .02), (s * .06 + sin(a) * .07, -.03 - cos(a) * .10, .008)], [.014, .006], 4, False)
        tube(g, 'beak', [(s * .06, .02, .22), (s * .06, -.03, .015)], .015, 4, False); rivet(g, 'eye', (s * .105, -.315, .585), (s, -.75, .1), .024, .014, 6)
    T = [(-.05, .34, .335), (.05, .34, .335), (.095, .68, .36), (-.095, .68, .36)]; g.add(T, [[0, 1, 2, 3]], 'birdfur', .2); g.add([(x, y, z - .02) for x, y, z in T], [[3, 2, 1, 0]], 'birdfur', .8); lathe(g, 'beak', [(.042, 0), (.03, .06), (.001, .13)], 6, (0, -.365, .55), .4, 1, R3(pi / 2 + .12, 3, 'X'))
    # ---- sitting cat, front -Y, head at 1.72
    def ear(g, c, s, sc=1.): c = V(c); a, b_, d, t = [c + V((s * p[0], p[1], p[2])) * sc for p in ((.13, .03, 0), (-.08, -.03, .03), (.05, .10, .0), (.07, .0, .30))]; F = [[a, t, b_], [b_, t, d], [d, t, a]]; [g.add(f if s > 0 else f[::-1], [[0, 1, 2]][:1], m, .4) for f, m in zip(F, ('nose', 'catfur', 'catfur'))]
    def face(g, c, r, s=1.):
        c = V(c); rivet(g, 'nose', c + V((0, -r * 1.12, -.035)), (0, -1, .2), .042, .03, 5)
        for e in (-1, 1): rivet(g, 'eye', c + V((e * r * .44, -r * .90, .10 * r / .34)), (e * .35, -1, .12), .058 * r / .34, .03, 8)
    g = new('sit'); meta(g, 'catfur', [((0, .30, .42), .46, (1, .95, .92)), ((0, .08, .85), .36, (.98, .9, 1.15)), ((0, -.08, 1.20), .33, (1, .95, 1.15)), ((0, -.30, 1.74), .325, (1.06, .95, .92)), ((.30, .18, .24), .27, (.75, 1.2, .9)), ((-.30, .18, .24), .27, (.75, 1.2, .9)), ((.34, -.18, .10), .13, (.8, 1.7, .7)), ((-.34, -.18, .10), .13, (.8, 1.7, .7))], 430, .075)
    meta(g, 'whitefur', [((0, -.55, 1.64), .125, (1.25, .8, .8)), ((0, -.27, 1.12), .17, (.95, .62, 1.4))], 90, .05)
    for s in (-1, 1): tube(g, 'catfur', [(s * .12, -.06, .98), (s * .155, -.24, .72), (s * .165, -.36, .40), (s * .17, -.42, .12)], [.10, .15, .118, .10], 8, False); meta(g, 'whitefur', [((s * .17, -.47, .08), .105, (1, 1.35, .75))], 40, .05); ear(g, (s * .19, -.27, 1.94), s)
    tube(g, 'catfur', [(.18, .62, .16), (.52, .60, .13), (.74, .28, .12), (.72, -.12, .12), (.50, -.38, .12), (.28, -.46, .12)], [.12, .13, .13, .12, .105, .05], 7); face(g, (0, -.30, 1.74), .325)
    # ---- sleeping cat, curled
    g = new('sleep'); meta(g, 'catfur', [((.70 * cos(a), .52 * sin(a), .33 + .05 * sin(i * .39)), r, (1, 1, .92)) for i, (a, r) in enumerate(zip([.55 + .5 * i for i in range(10)], [.25, .33, .38, .40, .40, .40, .38, .33, .27, .22]))] + [((.0, .0, .26), .34, (1.1, .9, .7)), ((.66, -.18, .40), .30, (1.02, 1.0, .9))], 420, .085)
    meta(g, 'whitefur', [((.70, -.44, .33), .115, (1.2, .8, .75))], 40, .05); tube(g, 'catfur', [(-.55, -.52, .14), (-.10, -.72, .13), (.35, -.74, .12), (.72, -.62, .11), (.92, -.45, .10)], [.14, .13, .12, .11, .05], 7); [ear(g, (.66 + s * .17, -.14, .60), s, .92) for s in (-1, 1)]; rivet(g, 'nose', (.70, -.545, .37), (0, -1, .2), .038, .025, 5)
    for e in (-1, 1): tube(g, 'eye', [(.66 + e * .08, -.468, .45), (.66 + e * .13, -.468, .425), (.66 + e * .18, -.44, .45)], .012, 4, False)
    # ---- sacks: tied and standing, and flat with a sewn end
    g = new('sack'); random.seed(5); n = 12; ph = [U(0, 6) for _ in range(3)]; prof = [(.30, .0), (.86, .02), (1.0, .28), (1.02, .62), (.92, .98), (.66, 1.28), (.30, 1.46), (.20, 1.53), (.30, 1.63), (.44, 1.80)]; rg = []
    for i, (r, z) in enumerate(prof): f = ss(.9, 1.45, z); rg.append([V((cos(2 * pi * j / n), sin(2 * pi * j / n), 0)) * r * (1 + .06 * sin(2 * 2 * pi * j / n + ph[0] + z) + .05 * sin(3 * 2 * pi * j / n + ph[1]) * (1 - f) + (.13 if j % 2 else -.13) * f * (1 if i < 7 else 1.5)) + V((0, 0, z + (.08 if (i == 9 and j % 2) else 0) - .05 * sin(2 * pi * j / n + ph[2]) * (1 - f) * (z > .1))) for j in range(n)])
    vs = [p for r in rg for p in r]; per = 6.2; ln = [0]
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]): ln.append(ln[-1] + hypot(r1 - r0, z1 - z0))
    g.add(vs, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(prof) - 1) for j in range(n)], 'burlap', .5, [(j / n * per, 0, ln[i]) for i in range(len(prof)) for j in range(n)], [[(j / n * per, ln[i]), ((j + 1) / n * per, ln[i]), ((j + 1) / n * per, ln[i + 1]), (j / n * per, ln[i + 1])] for i in range(len(prof) - 1) for j in range(n)], .8)
    g.add([V((0, 0, 1.62))] + rg[-1], [[0, 1 + j, 1 + (j + 1) % n] for j in range(n)], 'burlap', .1, k=.6); lashing(g, (0, 0, 1.53), (0, 0, 1), .23, .045, 2, 5, 9); tube(g, 'rope', [(.22, -.08, 1.53), (.42, -.18, 1.40), (.50, -.22, 1.16)], [.045, .04, .035], 5)
    g.add([V((cos(t) * 1.045 * 1, sin(t) * 1.045, z)) for t, z in ((-2.0, .42), (-1.35, .42), (-1.35, .92), (-2.0, .92))], [[0, 1, 2, 3]], 'burlap2', .8) if False else None
    g = new('flat'); random.seed(9)
    def pil(u, v, s): a, b_ = 2 * u - 1, 2 * v - 1; e = max(0, 1 - abs(a) ** 3.2) ** .5 * max(0, 1 - abs(b_) ** 3.0) ** .5; return V((a * 1.12 * (1 - .07 * (1 - b_ * b_)), b_ * .78 * (1 - .06 * (1 - a * a)), .42 + s * .42 * e * (1 + .10 * sin(a * 4 + 1) * sin(b_ * 3)) - (.0 if s > 0 else -.02)))
    for s in (1, -1):
        nu, nv = 8, 6; vs = [pil(i / nu, j / nv, s) for i in range(nu + 1) for j in range(nv + 1)]; w = nv + 1; fs = [[i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1] for i in range(nu) for j in range(nv)]; uv = [[(2.3 * (q // w) / nu, 1.7 * (q % w) / nv) for q in f] for f in fs]; loc = [(2.3 * (q // w) / nu, 0, 1.7 * (q % w) / nv) for q in range(len(vs))]; g.add(vs, fs if s > 0 else [f[::-1] for f in fs], 'burlap2', .6, loc, uv if s > 0 else [q[::-1] for q in uv], .9 if s > 0 else .5)
    for s in (-1, 1): tube(g, 'rope', [(s * 1.11, -.70 + i * .35, .42 + .03 * (i % 2)) for i in range(5)], .035, 4, True)
    # ---- parasol: twelfth part of the screen, ribs underneath
    g = new('sector'); a0, a1 = -pi / 12, pi / 12; PR = [(.0, 1.32), (.7, 1.20), (2.1, .92), (3.7, .46), (5.2, -.22), (6.32, -1.02)]; na = 4
    def pt(i, j, dz=0.): r, z = PR[i]; t = lerp(a0, a1, j / na); q = 1 - (.012 * (i / 5) ** 3) * (j % 2); return V((cos(t) * r * q, sin(t) * r * q, z + dz - .05 * (j % 2) * i / 5))
    for dz, m in ((0, 'oilred'), (-.05, 'oilunder')):
        vs = [pt(i, j, dz) for i in range(6) for j in range(na + 1)]; w = na + 1; fs = [[i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1] for i in range(1, 5) for j in range(na)] + [[0, w + j, w + j + 1] for j in range(na)]; f_ = lambda q: (vs[q].x, vs[q].y); g.add(vs, fs if dz == 0 else [f[::-1] for f in fs], m, .5, vs, [[f_(q) for q in (f if dz == 0 else f[::-1])] for f in fs], 1 if dz == 0 else .55)
    [beam(g, 'bamboo', V((cos(t) * .5, sin(t) * .5, 1.13)), V((cos(t) * 6.15, sin(t) * 6.15, -1.03)), .09, .07, .0, .0, (0, 0, 1)) for t in ()]
    for t in (a0 / 2, a1 / 2): vs = []; [vs.extend([V((cos(t) * r - sin(t) * s * .045, sin(t) * r + cos(t) * s * .045, z - .06 - d_)) for s, d_ in ((-1, 0), (0, .10), (1, 0))]) for r, z in PR[1:]]; g.add(vs, [[i * 3 + j, i * 3 + j + 1, (i + 1) * 3 + j + 1, (i + 1) * 3 + j][::1] for i in range(4) for j in range(2)], 'bamboo', .5, [(v.x * 1.0, v.y, v.z) for v in vs], None, .7)
    # ---- cattail head 1.5 long, middle in the origin, spike on top
    g = new('tail'); vs = [V((0, 0, -.62))] + [V((cos(2 * pi * j / 5) * r, sin(2 * pi * j / 5) * r, z)) for r, z in ((.185, -.45), (.17, .45), (.035, .58)) for j in range(5)] + [V((0, 0, 1.05))]
    g.add(vs, [[0, 1 + (j + 1) % 5, 1 + j] for j in range(5)] + [[1 + i * 5 + j, 1 + i * 5 + (j + 1) % 5, 6 + i * 5 + (j + 1) % 5, 6 + i * 5 + j] for i in range(2) for j in range(5)] + [[11 + j, 11 + (j + 1) % 5, 16] for j in range(5)], 'cattail', .5)
    # ---- one petal (x outward), heart of the flower, one star petal
    g = new('petal'); vs = [V((.03, 0, -.02)), V((.46, -.20, .09)), V((.46, .20, .09)), V((.44, 0, .05)), V((.78, 0, .06))]; g.add(vs, [[0, 1, 3], [0, 3, 2], [1, 4, 3], [3, 4, 2]], 'petal', .5, vs, None, 1.)
    g = new('star'); vs = [V((.03, 0, 0)), V((.42, -.19, .07)), V((.42, .19, .07)), V((.78, 0, .02))]; g.add(vs, [[0, 1, 3], [0, 3, 2]], 'petal', .5, vs, None, .8)
    g = new('heart'); vs = [V((0, 0, .10))] + [V((cos(2 * pi * j / 5) * .13, sin(2 * pi * j / 5) * .13, .02)) for j in range(5)]; g.add(vs, [[0, 1 + j, 1 + (j + 1) % 5] for j in range(5)], 'heart', .5)
    # ---- broad leaf blade, x outward, length 1
    g = new('blade'); X = ((.36, .20, .33, .04), (.74, .20, .39, .045)); vs = [V((0, 0, 0))]
    for x, w, z, d in X: vs += [V((x, -w, z)), V((x, 0, z - d)), V((x, w, z))]
    vs.append(V((1.0, 0, .20))); g.add(vs, [[0, 1, 2], [0, 2, 3]] + [[1 + i * 3 + j, 4 + i * 3 + j, 5 + i * 3 + j, 2 + i * 3 + j] for i in range(1) for j in range(2)] + [[4, 7, 5], [5, 7, 6]], 'blade', .5, vs, None, 1.6)
    # ---- dried fish, hangs by the tail, middle in the origin, 1.45 long
    g = new('fish'); n = 8; pr = [(.02, -.74, 0), (.085, -.64, 0), (.135, -.42, 0), (.155, -.15, 0), (.125, .18, 0), (.07, .42, 0), (.045, .56, 0)]; vs = [V((cos(2 * pi * j / n) * r * .72, sin(2 * pi * j / n) * r * 1.35, z)) for r, z, _ in pr for j in range(n)]; g.add(vs, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(6) for j in range(n)], 'fishs', .5, k=1.2)
    for f in ([(0, 0, .52), (0, -.24, .80), (0, 0, .70), (0, .24, .82)], [(0, -.20, -.10), (0, -.33, .10), (0, -.13, .24)], [(0, .18, .02), (0, .27, .18), (0, .11, .26)]): g.add(f, [list(range(len(f)))], 'fishs', .5); g.add([V(p) + V((-.012, 0, 0)) for p in f], [list(range(len(f)))[::-1]], 'fishs', .5)
    [rivet(g, 'eye', (s * .075, -.07, -.58), (s, 0, 0), .026, .012, 6) for s in (-1, 1)]
    # ---- the pieces at the places of the old ones
    comp('S_bird', [('bird', at((0, 0, 0)))]); comp('S_catsit', [('sit', at((0, 0, 0)))]); comp('S_catsleep', [('sleep', at((0, 0, 0)))])
    comp('S_load', [('sack', at((-1.97, -.78, 3.05), 1.0, .4)), ('sack', at((-1.92, .92, 3.05), .97, 2.2)), ('flat', at((.18, -.55, 3.05), (1.0, 1.0, .95), .1)), ('flat', at((.10, .92, 3.05), (.98, .95, .9), 3.0)), ('flat', at((-.55, .15, 3.78), (.98, .98, .95), 1.45, .06))])
    comp('S_parasol', [('sector', Matrix.Translation(V((0, 0, 9.94))) @ R3(i * pi / 6, 4, 'Z')) for i in range(12)])
    rnd = random.Random(2)
    def stem(q):   # axis of an old bulrush head: from the middle of its low end to the middle of its high end
        q = np.array(sorted(q.tolist(), key=lambda p: p[1])); k_ = len(q) // 4; lo, hi = q[:k_].mean(0), q[-k_:].mean(0); return B(lo), B(hi)
    it = []
    for c, s, q in parts('forestkit.glb', 'reeds__reedhead'): lo, hi = stem(q); d = (hi - lo).normalized(); M_ = d.to_track_quat('Z', 'X').to_matrix().to_4x4(); it.append(('tail', Matrix.Translation(B(c)) @ M_ @ R3(rnd.uniform(0, 6), 4, 'Z') @ Matrix.Diagonal((rnd.uniform(.9, 1.1), rnd.uniform(.9, 1.1), rnd.uniform(.88, 1.15), 1))))
    comp('S_tails', it)
    for n_, node in (('S_plantA', 'plant_a__leaf'), ('S_plantB', 'plant_b__leaf'), ('S_plantC', 'plant_c__leaf')):
        it = []
        for c, s, q in parts('leaves5.glb', node):
            r = (s[0] + s[2]) / 4 * 1.04; big_ = r > 1.45; k_ = 7 if big_ else 4; o = B((c[0], c[1] - s[1] / 2, c[2])); h = s[1] / (.42 if big_ else .60) * (.95 if big_ else 1.); ph = rnd.uniform(0, 6)
            for j in range(k_): f = rnd.uniform(.82, 1.05); it.append(('blade', Matrix.Translation(o) @ R3(ph + 2 * pi * j / k_ + rnd.uniform(-.14, .14), 4, 'Z') @ R3(rnd.uniform(-.10, .12) - (0 if big_ else .18), 4, 'Y') @ Matrix.Diagonal((r * f, r * f * rnd.uniform(.9, 1.1) * (1 if big_ else .9), h * f * rnd.uniform(.88, 1.08), 1))))
        comp(n_, it)
    def bloom(n_, f, node, np_, k_, u_='petal'):
        it = []
        for i, (c, s, q) in enumerate(parts(f, node)):
            r = max(s[0], s[2]) / 2 / .78 * k_; o = B(c); tilt = Matrix.Rotation(rnd.uniform(-.35, .35), 4, 'X') @ Matrix.Rotation(rnd.uniform(-.35, .35), 4, 'Y'); M_ = Matrix.Translation(o) @ tilt @ R3(rnd.uniform(0, 6), 4, 'Z') @ Matrix.Scale(r, 4)
            it += [(u_, M_ @ R3(2 * pi * j / np_, 4, 'Z') @ R3(-.25, 4, 'Y')) for j in range(np_)] + [('heart', M_ @ Matrix.Translation(V((0, 0, .0))))]
        comp(n_, it)
    bloom('S_bloom', 'leafkit_7.glb', 'shrub__bloom', 5, .92); bloom('S_meadow', 'forestkit.glb', 'flowers__bloom', 5, 1.05, 'star')
    it = [('fish', Matrix.Translation(B(c)) @ R3(pi / 2 + rnd.uniform(-.3, .3), 4, 'Z') @ Matrix.Scale(s[1] / 1.30, 4)) for c, s, q in parts('lifekit.glb', 'fishrack__foil') if s[1] > 1.0]
    it += [('fish', Matrix.Translation(B(c)) @ R3(rnd.uniform(0, 6), 4, 'Z') @ R3(pi / 2, 4, 'X') @ R3(pi / 2, 4, 'Z') @ Matrix.Scale(.85, 4)) for c, s, q in parts('lifekit.glb', 'fishrack__foil') if .4 < s[1] < .7]; comp('S_fish', it)

# ---------------------------------------------------------------- make, bake, build the pieces, export, look
O = f'{W}/{SET}/'; os.makedirs(O, exist_ok=True); objs = {n: make(g) for n, g in G.items()}; print({n: g.tris() for n, g in G.items()}, flush=True); pack(list(objs.values()), SIZE); allm = {}
if GEO: allm = {p: flat_mat((.62, .6, .56)) for p in PALS}
else:
    dn = bake(O, SET, list(objs.values()), PALS)
    for p in PALS: allm[p] = final_mat(dn, p)
pos = {}; out = []
for o in objs.values():
    for q in ('tint', 'loc'): z_ = o.data.attributes.get(q); z_ and o.data.attributes.remove(z_)
    o.data.materials.clear(); o.data.materials.append(allm[PALS[0]]); o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons))
for n, items in COMP.items():
    bpy.ops.object.select_all(action='DESELECT'); cp = []
    for u, M_ in items: q = bpy.data.objects.new('c', objs[u].data.copy()); sc.collection.objects.link(q); q.matrix_world = M_; q.select_set(True); cp.append(q)
    e = bpy.data.objects.new('c', bpy.data.meshes.new(n)); sc.collection.objects.link(e); e.data.materials.append(allm[PALS[0]]); e.select_set(True); bpy.context.view_layer.objects.active = cp[0]; bpy.data.objects.remove(e); bpy.context.view_layer.update()
    if len(cp) > 1: bpy.ops.object.join()
    q = cp[0]; q.name = n; q.data.name = n; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); vs = [v.co for v in q.data.vertices]; lo = [min(v[i] for v in vs) for i in range(3)]; hi = [max(v[i] for v in vs) for i in range(3)]; c = [(a + b_) / 2 for a, b_ in zip(lo, hi)]; q.data.calc_loop_triangles()
    pos[n] = dict(c=[round(c[0], 4), round(c[2], 4), round(-c[1], 4)], s=[round(hi[0] - lo[0], 4), round(hi[2] - lo[2], 4), round(hi[1] - lo[1], 4)], tris=len(q.data.loop_triangles)); out.append(q)
json.dump(pos, open(O + 'pos.json', 'w'), indent=1); print(json.dumps(pos), flush=True)
if not GEO:
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in out]; bpy.context.view_layer.objects.active = out[0]
    bpy.ops.export_scene.gltf(filepath=O + SET + '.glb', use_selection=True, export_image_format='NONE', export_yup=True, export_materials='NONE', export_vertex_color='NONE')
def look(name, sel, res=900, pal=None, d=(.55, -1, .42), cols=4, gap=1.25):
    """every piece at the same size next to each other"""
    for o in out: o.hide_render = o.name not in sel
    for i, n in enumerate(sel):
        o = bpy.data.objects[n]; p = pos[n]; m = max(p['s']); s_ = 2. / m; o.scale = (s_,) * 3; o.location = V(((i % cols) * 2 * gap, 0, -(i // cols) * 2 * gap)) - V((p['c'][0], -p['c'][2], p['c'][1])) * s_; o.rotation_euler = (0, 0, 0)
        if pal: o.data.materials.clear(); o.data.materials.append(allm[pal])
    rows = (len(sel) - 1) // cols + 1; cc = V(((min(cols, len(sel)) - 1) * gap, 0, -(rows - 1) * gap)); cam = sc.camera; cam.data.type = 'ORTHO'; cam.data.ortho_scale = max(min(cols, len(sel)), rows) * 2 * gap; cam.location = cc + V(d) * 40; cam.rotation_euler = (cc - cam.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.resolution_x = res * min(cols, len(sel)) // max(min(cols, len(sel)), rows); sc.render.resolution_y = res * rows // max(min(cols, len(sel)), rows); sc.render.filepath = O + f'view_{name}.jpg'; bpy.ops.render.render(write_still=True)
FLOOR_ = -500; views(O, out, [allm[PALS[0]]], {}, 900, (.3, .32, .3), (PALS[0],)); bpy.data.objects['plane_'].hide_render = True; [bpy.data.objects.remove(o) for o in list(objs.values())]; names = [o.name for o in out]
for p in PALS: look(p, names, 1400, p)
look('back', names, 1200, PALS[0], (-.7, 1, -.25))
print('DONE', flush=True)
