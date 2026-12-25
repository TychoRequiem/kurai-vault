# Earth jutsu models for Kurai (Blender 5.3 headless). 1 unit = 1 stud.
# Run: blender -b --python make_earth_models.py
# Colour: 3-tone cel bake in vertex colours ("Col") + matching UVs into earth_palette.png (fallback).
import bpy, bmesh, math, random, os, json
from mathutils import Vector

OUT = r"C:\Users\matvo\Documents\Claude Game\vfx-models"
# tone ids: 1 light, 2 mid, 3 dark, 4 ink (cracks), 5 glow (white, tint in engine)
# slate grey (owner pick 10); was brown (0.90,0.72,0.47)/(0.63,0.43,0.26)/(0.35,0.22,0.14)/(0.15,0.09,0.07)
# v2 (picks 9/10): 1 edge light, 2 slate, 3 slate dark, 4 ink, 5 glow, 6 red-brown, 7 red-brown dark, 8 underside/soot
PAL = {1: (0.52, 0.56, 0.64), 2: (0.29, 0.31, 0.37), 3: (0.175, 0.185, 0.23), 4: (0.04, 0.04, 0.06), 5: (1, 1, 1),
       6: (0.34, 0.255, 0.26), 7: (0.225, 0.17, 0.18), 8: (0.11, 0.105, 0.125)}
LIGHT = Vector((-0.3, -0.35, 0.89)).normalized()
BME = bmesh.types.BMEdge


def new_bm():
    bm = bmesh.new()
    bm.faces.layers.int.new('tone')
    return bm


def TL(bm):
    return bm.faces.layers.int['tone']


def fib_dirs(n, rng, jit):
    out = []
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        r = math.sqrt(max(0, 1 - z * z))
        a = i * 2.399963
        v = Vector((r * math.cos(a), r * math.sin(a), z))
        v += Vector((rng.uniform(-jit, jit), rng.uniform(-jit, jit), rng.uniform(-jit, jit)))
        out.append(v.normalized())
    return out


def cut_rock(rng, n, dmin, dmax, axes=(1, 1, 1), jit=0.3, bevel=0.0, merge=0.08):
    """Convex plane-cut rock: big flat facets, optional 1-segment bevel."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=6)
    for d in fib_dirs(n, rng, jit):
        co = d * rng.uniform(dmin, dmax)
        res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-6,
                                     plane_co=co, plane_no=d, clear_outer=True, clear_inner=False)
        ed = [g for g in res['geom_cut'] if isinstance(g, BME)]
        if len(ed) >= 3:
            bmesh.ops.contextual_create(bm, geom=ed)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=merge)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-4)
    if bevel:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, offset_type='OFFSET', segments=1,
                        profile=0.5, affect='EDGES')
    for v in bm.verts:
        v.co = Vector((v.co.x * axes[0], v.co.y * axes[1], v.co.z * axes[2]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.faces.layers.int.new('tone')
    return bm


def append(dst, src, offset=Vector((0, 0, 0)), scale=1.0, tone=0):
    tl = TL(dst)
    m = {}
    for v in src.verts:
        m[v.index] = dst.verts.new(v.co * scale + offset)
    src.verts.index_update()
    for f in src.faces:
        nf = dst.faces.new([m[v.index] for v in f.verts])
        nf[tl] = tone


def autotone(bm, hi=0.6, lo=-0.25, L=LIGHT):
    tl = TL(bm)
    bm.normal_update()
    for f in bm.faces:
        if f[tl] == 0:
            d = f.normal.dot(L)
            f[tl] = 1 if d > hi else (3 if d < lo else 2)


def face(bm, verts, tone=0, want=None):
    f = bm.faces.new(verts)
    f[TL(bm)] = tone
    if want is not None:
        f.normal_update()
        if f.normal.dot(want) < 0:
            f.normal_flip()
    return f


MATS = {}


def get_mat(name):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images['earth_palette']
    tex.interpolation = 'Closest'
    nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = 1.0
    MATS[name] = m
    return m


def finish(bm, name, mat='EarthRock'):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    tl = TL(bm)
    tones = [f[tl] for f in bm.faces]
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if 'tone' in me.attributes:
        me.attributes.remove(me.attributes['tone'])
    col = me.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER')
    uv = me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        t = tones[p.index] or 2
        for li in p.loop_indices:
            col.data[li].color_srgb = (*PAL[t], 1.0)
            uv.data[li].uv = ((t - 1 + 0.5) / 8.0, 0.5)
    me.color_attributes.active_color = col
    me.color_attributes.render_color_index = 0
    me.materials.append(get_mat(mat))
    me.validate()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


# ---------------------------------------------------------------- 1 rock chunk
def make_chunk(seed, name):
    rng = random.Random(seed)
    bm = cut_rock(rng, 9, 0.62, 0.9, axes=(0.95, 0.72, 0.62), jit=0.35, bevel=0.07, merge=0.12)
    autotone(bm, hi=0.5, lo=-0.2)
    return finish(bm, name)


# ---------------------------------------------------------------- 2 boulder (+ glow cracks)
def make_boulder(seed):
    rng = random.Random(seed)
    bm = cut_rock(rng, 22, 1.72, 2.0, axes=(1.0, 1.0, 0.96), jit=0.22, bevel=0.1, merge=0.22)
    autotone(bm, hi=0.5, lo=-0.2)
    # glow cracks: ribbons that follow plane/surface intersections so they hug the facets
    cm = new_bm()
    for ci in range(4):
        n = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-0.6, 0.6))).normalized()
        b2 = bm.copy()
        res = bmesh.ops.bisect_plane(b2, geom=b2.verts[:] + b2.edges[:] + b2.faces[:], dist=1e-6,
                                     plane_co=(0, 0, 0), plane_no=n)
        b2.normal_update()
        ed = [g for g in res['geom_cut'] if isinstance(g, BME)]
        adj = {}
        for e in ed:
            a, b = e.verts
            adj.setdefault(a, []).append((e, b))
            adj.setdefault(b, []).append((e, a))
        start = ed[0].verts[0]
        P, N = [start], []
        prev_e, cur = None, start
        while True:
            nxt = [(e, o) for e, o in adj[cur] if e is not prev_e]
            if not nxt:
                break
            e, o = nxt[0]
            N.append(e.link_faces[0].normal.copy())
            if o is start:
                break
            P.append(o)
            prev_e, cur = e, o
        P = [v.co.copy() for v in P]
        m = len(P)
        s = rng.randrange(m)
        c = max(4, int(m * rng.uniform(0.3, 0.42)))
        pts, nrm = [], []
        for j in range(c + 1):
            p = P[(s + j) % m].copy()
            nb, na = N[(s + j - 1) % m], N[(s + j) % m]
            e = nb.cross(na)
            if 0 < j < c and e.length > 0.2:
                p += e.normalized() * 0.1 * (1 if j % 2 else -1)
            pts.append(p)
            nrm.append((nb + na).normalized())
        lens = [0.0]
        for j in range(1, c + 1):
            lens.append(lens[-1] + (pts[j] - pts[j - 1]).length)
        prevpair = None
        for j in range(c + 1):
            t = lens[j] / lens[-1]
            w = 0.2 * math.sin(math.pi * t) ** 0.6
            base = pts[j] + nrm[j] * 0.035
            if j in (0, c):
                pair = [cm.verts.new(base)]
            else:
                tan = (pts[j + 1] - pts[j - 1]).normalized()
                side = nrm[j].cross(tan).normalized()
                pair = [cm.verts.new(base + side * w / 2), cm.verts.new(base - side * w / 2)]
            if prevpair:
                vs = prevpair + pair[::-1]
                face(cm, vs, 5, want=nrm[j])
            prevpair = pair
        b2.free()
    return finish(bm, 'boulder'), finish(cm, 'boulder_cracks', 'EarthGlow')


# ---------------------------------------------------------------- 3 wall slab
def make_wall(seed):
    rng = random.Random(seed)
    bm = new_bm()
    gx = [-3, -1.85, -0.5, 0.85, 2.0, 3]
    ng = 5
    xs, grp = [], []
    for g in range(ng):
        xs += [gx[g] + (0.07 if g else 0), gx[g + 1] - (0.07 if g < ng - 1 else 0)]
        grp += [g, g]
    nc = len(xs)

    def gj(amp):
        v = [rng.uniform(-amp, amp) for _ in range(ng - 1)]
        v.append(v[0])
        return [v[g] for g in grp]

    zb = [0, 2.1, 3.9, 6.0, 7.75]
    yb = [-1.0, -0.76, -1.0, -0.74, -0.94]
    gh = [9.0, 10.0, 8.5, 9.6, 9.0]
    tops = []
    for g in range(ng):
        a, b = gh[g] + rng.uniform(-0.25, 0.25), gh[g] + rng.uniform(-0.25, 0.25)
        if g == 0: a = 9.0
        if g == ng - 1: b = 9.0
        tops += [a, b]
    tops = [min(t, 10.0) for t in tops]
    zj = [[0] * nc] + [gj(0.17) for _ in zb[1:]]
    rows, kind = [], []

    def row(fn, k):
        rows.append([Vector((xs[c],) + tuple(fn(c))) for c in range(nc)])
        kind.append(k)

    for b in range(5):
        yj = gj(0.13)
        row(lambda c: (yb[b] + yj[c], zb[b] + zj[b][c] + (0.1 if b else 0)), 'band')
        if b < 4:
            row(lambda c: (yb[b] + yj[c], zb[b + 1] + zj[b + 1][c] - 0.1), 'ledge')
        else:
            row(lambda c: (yb[b] + yj[c] + 0.12, tops[c] - 0.4), 'top')
    j1, j2 = gj(0.15), gj(0.15)
    row(lambda c: (-0.42 + j1[c], tops[c]), 'top')
    row(lambda c: (0.35 + j2[c], tops[c] - 0.12), 'top')
    row(lambda c: (0.8, tops[c] - 0.7), 'band')
    z1, z2 = gj(0.17), gj(0.17)
    ya, ybk, yc = gj(0.1), gj(0.1), gj(0.1)
    row(lambda c: (0.95 + ya[c], 6.5 + z1[c]), 'ledge')
    row(lambda c: (0.76 + ybk[c], 6.3 + z1[c]), 'band')
    row(lambda c: (0.76 + ybk[c], 3.3 + z2[c]), 'ledge')
    row(lambda c: (1.0 + yc[c], 3.1 + z2[c]), 'band')
    row(lambda c: (1.0 + yc[c], 0), 'bot')
    nr = len(rows)
    V = [[bm.verts.new(p) for p in r] for r in rows]
    for k in range(nr):
        k2 = (k + 1) % nr
        for c in range(nc - 1):
            step = grp[c] != grp[c + 1]
            t = 0
            if kind[k] == 'bot':
                t = 3
            elif step and kind[k] in ('band', 'ledge'):
                t = 3
            elif kind[k] == 'band' and rng.random() < 0.22:
                t = 1
            face(bm, [V[k][c], V[k][c + 1], V[k2][c + 1], V[k2][c]], t)
    face(bm, [V[k][0] for k in range(nr)], 2)
    face(bm, [V[k][-1] for k in range(nr)], 2)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    def surf(kf, x):
        k0 = int(math.floor(kf)); f = kf - k0
        k1 = min(k0 + 1, nr - 1)
        c = max(i for i in range(nc - 1) if xs[i] <= x)
        t = (x - xs[c]) / (xs[c + 1] - xs[c])
        a = rows[k0][c].lerp(rows[k0][c + 1], t)
        b = rows[k1][c].lerp(rows[k1][c + 1], t)
        return a.lerp(b, f)

    def crack(kfs, x0, sgn, wmax):
        prevpair = None
        x = x0
        n = len(kfs)
        for i, kf in enumerate(kfs):
            if i:
                x += rng.uniform(0.12, 0.3) * (1 if i % 2 else -1)
            p = surf(kf, x) + Vector((0, sgn * 0.05, 0))
            w = wmax * (1 - i / (n - 1)) ** 0.8
            if i == n - 1:
                pair = [bm.verts.new(p)]
            else:
                pair = [bm.verts.new(p + Vector((w / 2, 0, 0))), bm.verts.new(p - Vector((w / 2, 0, 0)))]
            if prevpair:
                face(bm, prevpair + pair[::-1], 4, want=Vector((0, sgn, 0)))
            prevpair = pair

    crack([9, 8.66, 8.33, 8, 7, 6.6, 6.25], -1.2, -1, 0.3)       # from the top, front
    crack([9, 8.6, 8.25, 8, 7, 6.7], 1.3, -1, 0.24)
    crack([0, 0.35, 0.7, 1, 2, 2.4, 2.75], 0.15, -1, 0.3)          # from the ground, front
    crack([4, 4.4, 4.75, 5, 6, 6.4], -2.5, -1, 0.2)               # mid, front
    crack([12.15, 12.5, 12.85, 13, 14, 14.4], 0.15, 1, 0.26)       # back, from the top
    crack([17, 16.6, 16.25, 16, 15, 14.7], -1.2, 1, 0.26)         # back, from the ground
    autotone(bm, hi=0.6, lo=-0.5, L=Vector((-0.25, -0.1, 0.96)).normalized())
    return finish(bm, 'wall_slab')


# ---------------------------------------------------------------- 4 spike
def add_spike(bm, rng, base, h, r, lean, ns, levels, twist=0.45):
    a0 = rng.uniform(0, 6.283)
    rings = []
    for li, (t, rr) in enumerate(levels):
        c = base + Vector((0, 0, h * t)) + lean * t
        ring = []
        for i in range(ns):
            a = a0 + li * twist + (i + rng.uniform(-0.18, 0.18)) * 6.283 / ns
            dz = rng.uniform(-1, 1) * 0.05 * h if li else 0
            ring.append(bm.verts.new(c + Vector((math.cos(a), math.sin(a), 0)) * r * rr * rng.uniform(0.82, 1.15)
                                     + Vector((0, 0, dz))))
        rings.append(ring)
    tip = bm.verts.new(base + Vector((0, 0, h)) + lean)
    for a, b in zip(rings, rings[1:]):
        for i in range(ns):
            j = (i + 1) % ns
            # split quads ourselves so the twist gives clean diagonal facets
            face(bm, [a[i], a[j], b[i]])
            face(bm, [a[j], b[j], b[i]])
    top = rings[-1]
    for i in range(ns):
        face(bm, [top[i], top[(i + 1) % ns], tip])
    face(bm, rings[0][::-1], 3)


def make_spike(seed):
    rng = random.Random(seed)
    bm = new_bm()
    add_spike(bm, rng, Vector((0, 0, 0)), 8.0, 0.9, Vector((0.3, 0.1, 0)), 6,
              ((0, 1.0), (0.24, 0.9), (0.62, 0.52)))
    a0 = rng.uniform(0, 6.283)
    for i in range(3):
        a = a0 + i * 2.094 + rng.uniform(-0.3, 0.3)
        d = Vector((math.cos(a), math.sin(a), 0))
        add_spike(bm, rng, d * 0.6, rng.uniform(2.3, 3.8), 0.45, d * rng.uniform(0.45, 0.8), 4,
                  ((0, 1.0), (0.5, 0.7)), twist=0.5)
    for i in range(3):
        a = a0 + 1.05 + i * 2.094 + rng.uniform(-0.3, 0.3)
        s = rng.uniform(0.3, 0.42)
        rock = cut_rock(rng, 7, 0.7, 0.95, axes=(1, 0.85, 0.7), jit=0.35, merge=0.15)
        append(bm, rock, Vector((math.cos(a), math.sin(a), 0)) * 0.95 + Vector((0, 0, s * 0.45)), s)
        rock.free()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    autotone(bm, hi=0.38, lo=-0.22)
    return finish(bm, 'spike')


# ---------------------------------------------------------------- 5 crack + rubble ring
def make_crack(seed):
    rng = random.Random(seed)
    bm = new_bm()
    UP = Vector((0, 0, 1))
    Z = 0.05
    nck = 9
    angs = [i * 6.283 / nck + rng.uniform(-0.16, 0.16) for i in range(nck)]
    # uplifted plates + rubble first (closed shells -> recalc), flat decals after
    skip = set(rng.sample(range(nck), 2))
    for i in range(nck):
        if i in skip:
            continue
        a = (angs[i] + (angs[(i + 1) % nck] + (6.283 if i == nck - 1 else 0))) / 2
        rad = Vector((math.cos(a), math.sin(a), 0)); tan = Vector((-rad.y, rad.x, 0))
        rc = rng.uniform(2.3, 3.7)
        tilt = math.tan(math.radians(rng.uniform(11, 22)))
        npt = rng.choice((4, 5, 5))
        top, bot = [], []
        b0 = rng.uniform(0, 6.283)
        su, sv = rng.uniform(0.75, 1.0), rng.uniform(0.95, 1.35)
        for j in range(npt):
            b = b0 + (j + rng.uniform(-0.2, 0.2)) * 6.283 / npt
            u, v = math.cos(b) * su, math.sin(b) * sv
            xy = rad * (rc + u) + tan * v
            top.append(bm.verts.new(xy + UP * (0.1 + (u + su) * tilt)))
            bot.append(bm.verts.new(xy + UP * -0.05))
        pc = rad * rc
        face(bm, top, 0, want=UP)
        face(bm, bot, 3, want=-UP)
        for j in range(npt):
            k = (j + 1) % npt
            mid = (top[j].co + top[k].co) / 2 - pc
            face(bm, [top[j], bot[j], bot[k], top[k]], 0, want=Vector((mid.x, mid.y, 0)))
    for i in range(6):
        a = rng.uniform(0, 6.283); r = rng.uniform(2.6, 5.4); s = rng.uniform(0.32, 0.6)
        rock = cut_rock(rng, 7, 0.7, 0.95, axes=(1, 0.85, 0.7), jit=0.35, merge=0.15)
        append(bm, rock, Vector((math.cos(a) * r, math.sin(a) * r, s * 0.4)), s)
        rock.free()
    autotone(bm, hi=0.6, lo=-0.25)
    # centre star
    cv = bm.verts.new((0, 0, Z))
    ring = []
    for i in range(nck):
        ring.append(bm.verts.new((math.cos(angs[i]) * 1.25, math.sin(angs[i]) * 1.25, Z)))
        am = angs[i] + 0.35
        ring.append(bm.verts.new((math.cos(am) * 0.7, math.sin(am) * 0.7, Z)))
    for i in range(len(ring)):
        face(bm, [cv, ring[i], ring[(i + 1) % len(ring)]], 4, want=UP)
    # radial cracks
    for i in range(nck):
        a = angs[i]
        rad = Vector((math.cos(a), math.sin(a), 0)); tan = Vector((-rad.y, rad.x, 0))
        rend = rng.uniform(4.6, 6.0)
        n = 5
        prevpair = None
        pts = []
        for j in range(n):
            t = j / (n - 1)
            r = 0.8 + (rend - 0.8) * t
            off = 0 if j == 0 else rng.uniform(0.15, 0.4) * (1 if j % 2 else -1)
            p = rad * r + tan * off + UP * Z
            pts.append(p)
            w = 0.55 * (1 - t) ** 0.8
            pair = [bm.verts.new(p)] if j == n - 1 else [bm.verts.new(p + tan * w / 2), bm.verts.new(p - tan * w / 2)]
            if prevpair:
                face(bm, prevpair + pair[::-1], 4, want=UP)
            prevpair = pair
        j = rng.choice((1, 2))
        sgn = rng.choice((-1, 1))
        d = (rad * math.cos(0.7) + tan * sgn * math.sin(0.7))
        p = pts[j]
        face(bm, [bm.verts.new(p - rad * 0.2), bm.verts.new(p + rad * 0.2),
                  bm.verts.new(p + d * rng.uniform(1.0, 1.6))], 4, want=UP)
    return finish(bm, 'crack_rubble')


# ---------------------------------------------------------------- build / export / preview
def export(name, obs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, name + '.fbx'), use_selection=True,
                             axis_forward='-Z', axis_up='Y', global_scale=1.0, apply_unit_scale=True,
                             apply_scale_options='FBX_SCALE_ALL', bake_space_transform=True,
                             object_types={'MESH'}, mesh_smooth_type='FACE', colors_type='SRGB',
                             add_leaf_bones=False, bake_anim=False, path_mode='RELATIVE')
    bpy.ops.wm.obj_export(filepath=os.path.join(OUT, name + '.obj'), export_selected_objects=True,
                          forward_axis='NEGATIVE_Z', up_axis='Y', export_colors=True,
                          export_materials=True, export_triangulated_mesh=True, path_mode='RELATIVE')


# ================================================================ v2 models (owner picks 9/10)
def loft(rng, sides, rings, squash=1.0, jit=0.08, phase=0.0, shape=None, twist=0.0):
    """Closed faceted loft. rings: (z, radius, ox, oy[, tilt]). shape: optional unit cross-section points."""
    bm = new_bm()
    if shape is None:
        ph = [phase + (i + rng.uniform(-0.22, 0.22)) * 2 * math.pi / sides for i in range(sides)]
        shape = [(math.cos(a), math.sin(a) * squash) for a in ph]
    R = []
    for k, rg in enumerate(rings):
        z, r, ox, oy = rg[:4]
        tilt = rg[4] if len(rg) > 4 else 0.0
        ca, sa = math.cos(twist * k), math.sin(twist * k)
        ring = []
        for (sx, sy) in shape:
            rr = r * (1 + rng.uniform(-jit, jit))
            x, y = (sx * ca - sy * sa) * rr, (sx * sa + sy * ca) * rr
            ring.append(bm.verts.new((ox + x, oy + y, z + tilt * x + rng.uniform(-jit, jit) * r * 0.6)))
        R.append(ring)
    n = len(shape)
    for k in range(len(R) - 1):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new([R[k][i], R[k][j], R[k + 1][j], R[k + 1][i]])
    bm.faces.new(R[-1])
    bm.faces.new(list(reversed(R[0])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm

def paint(bm, rng, bevel, red=0.0, redaxis=None):
    """Bevel every edge and paint the bevel light (hand-painted edge highlight); body faces slate / red-brown, dark undersides."""
    tl = TL(bm)
    body = set(bm.faces)
    if bevel:
        res = bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, offset_type='OFFSET', segments=1, profile=0.5, affect='EDGES')
        for f in res['faces']:
            if f.is_valid and f not in body:
                f[tl] = 1
    bm.normal_update()
    for f in bm.faces:
        if f[tl]:
            continue
        n = f.normal
        d = n.dot(LIGHT)
        if n.z < -0.45:
            f[tl] = 8
            continue
        isred = (abs(n.dot(redaxis)) > 0.55) if redaxis is not None else (rng.random() < red)
        if redaxis is not None and rng.random() > red:
            isred = False
        f[tl] = (6 if d > 0.1 else 7) if isred else (2 if d > 0.1 else 3)


def shear(bm, lx, ly=0.0, p=1.25):
    for v in bm.verts:
        z = max(v.co.z, 0.0)
        v.co.x += lx * z ** p
        v.co.y += ly * z ** p


def blade_bm(rng, h, w, thick, flat, lean, red, bevel=0.05, tip=0.1):
    """Flat almond blade: sharp side edges, broad faces (flat=False -> diamond section, cheaper)."""
    if flat:
        shape = [(1, 0), (0.42, thick), (-0.48, thick * 0.9), (-1, 0), (-0.4, -thick), (0.5, -thick * 0.9)]
    else:
        shape = [(1, 0), (0.05, thick), (-1, 0), (-0.05, -thick)]
    t1, t2 = rng.uniform(-0.25, 0.25), rng.uniform(-0.3, 0.3)
    rings = [(-0.5, 0.62 * w, 0, 0), (0.34 * h, w, 0, 0, t1), (0.74 * h, 0.72 * w, 0.05 * w, 0, t2), (h, tip * w, 0.25 * w, 0)]
    bm = loft(rng, 0, rings, jit=0.06, shape=shape)
    paint(bm, rng, bevel, red, Vector((0, 1, 0)))
    shear(bm, lean)
    return bm


def make_blade(seed, name, h, w, thick, lean, red):
    rng = random.Random(seed)
    return finish(blade_bm(rng, h, w, thick, True, lean, red), name)


def make_monolith(seed, name, h, r, sides, red, stub=False):
    rng = random.Random(seed)
    if stub:
        rings = [(-0.3, 0.9 * r, 0, 0), (0.62 * h, 1.0 * r, 0, 0, 0.25), (h, 0.5 * r, 0.12 * r, 0, -0.2)]
    else:
        rings = [(-0.5, 0.92 * r, 0, 0), (0.30 * h, 1.0 * r, 0, 0, 0.18), (0.78 * h, 0.82 * r, 0.05 * r, 0, -0.3), (h, 0.42 * r, 0.2 * r, 0.1 * r, 0.25)]
    bm = loft(rng, sides, rings, 0.84, jit=0.1, phase=0.3, twist=0.2)
    paint(bm, rng, 0.065 if not stub else 0.045, red)
    return finish(bm, name)

def make_chunk2(seed, name):
    rng = random.Random(seed)
    bm = cut_rock(rng, 8, 0.6, 0.9, axes=(0.95, 0.75, 0.62), jit=0.35, bevel=0.0, merge=0.14)
    paint(bm, rng, 0.05, 0.25)
    return finish(bm, name)


def make_wall2(seed, name):
    rng = random.Random(seed)
    bm = new_bm()
    xs = [-2.4, -1.2, 0.0, 1.2, 2.4]
    hs = [7.6, 9.2, 8.4, 9.6, 7.9]
    for k, x in enumerate(xs):
        b = blade_bm(rng, hs[k] * rng.uniform(0.95, 1.05), 1.05, 0.5, False, rng.uniform(-0.05, 0.05), 0.6, bevel=0.055, tip=0.14)
        tl = TL(b)
        m = {}
        yo = 0.22 if k % 2 else -0.22
        for v in b.verts:
            m[v] = bm.verts.new(v.co + Vector((x, yo, 0)))
        for f in b.faces:
            nf = bm.faces.new([m[v] for v in f.verts])
            nf[TL(bm)] = f[tl]
        b.free()
    return finish(bm, name)


def make_patch(seed, name):
    rng = random.Random(seed)
    bm = new_bm()
    n = 12
    c = bm.verts.new((0, 0, 0.03))
    rim = []
    for i in range(n):
        a = 2 * math.pi * (i + rng.uniform(-0.25, 0.25)) / n
        r = (4.3 if i % 2 else 3.6) * rng.uniform(0.9, 1.1)
        rim.append(bm.verts.new((math.cos(a) * r, math.sin(a) * r, 0.03)))
    up = Vector((0, 0, 1))
    for i in range(n):
        face(bm, [c, rim[i], rim[(i + 1) % n]], 8, up)

    def crack(p0, ang, length, w0, segs, z=0.06):
        pts = [p0]
        a = ang
        for s in range(segs):
            a += rng.uniform(-0.5, 0.5)
            pts.append(pts[-1] + Vector((math.cos(a), math.sin(a), 0)) * (length / segs) * rng.uniform(0.8, 1.2))
        for s in range(segs):
            d = (pts[s + 1] - pts[s]).normalized()
            nrm = Vector((-d.y, d.x, 0))
            wa = w0 * (1 - s / segs)
            wb = w0 * (1 - (s + 1) / segs)
            A = [bm.verts.new((pts[s] + nrm * wa * 0.5).to_3d() + Vector((0, 0, z))), bm.verts.new((pts[s] - nrm * wa * 0.5).to_3d() + Vector((0, 0, z)))]
            if wb > 1e-4:
                B = [bm.verts.new((pts[s + 1] - nrm * wb * 0.5).to_3d() + Vector((0, 0, z))), bm.verts.new((pts[s + 1] + nrm * wb * 0.5).to_3d() + Vector((0, 0, z)))]
                face(bm, [A[0], A[1], B[0], B[1]], 4, up)
            else:
                face(bm, [A[0], A[1], bm.verts.new(pts[s + 1].to_3d() + Vector((0, 0, z)))], 4, up)
        return pts, a
    for i in range(8):
        a0 = 2 * math.pi * (i + rng.uniform(-0.3, 0.3)) / 8
        pts, a = crack(Vector((math.cos(a0), math.sin(a0), 0)) * 0.5, a0, rng.uniform(4.6, 6.6), 0.26, 3)
        crack(pts[1 + (i % 2)], a0 + rng.choice((-1, 1)) * rng.uniform(0.6, 1.0), rng.uniform(1.6, 2.6), 0.13, 2)
    for i in range(9):
        a = rng.uniform(0, 6.283)
        r = rng.uniform(1.6, 5.2)
        s = rng.uniform(0.22, 0.42)
        pb = cut_rock(rng, 8, 0.55, 0.8, axes=(1, 0.8, 0.6), jit=0.3, bevel=0.0, merge=0.2)
        tl = TL(pb)
        pb.normal_update()
        for f in pb.faces:
            f[tl] = 2 if f.normal.dot(LIGHT) > 0.7 else (3 if f.normal.z > -0.3 else 8)
        m = {}
        for v in pb.verts:
            m[v] = bm.verts.new(v.co * s + Vector((math.cos(a) * r, math.sin(a) * r, s * 0.3)))
        for f in pb.faces:
            nf = bm.faces.new([m[v] for v in f.verts])
            nf[TL(bm)] = f[tl]
        pb.free()
    return finish(bm, name)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    img = bpy.data.images.new('earth_palette', 64, 8)
    px = []
    for y in range(8):
        for x in range(64):
            c = PAL.get(x // 8 + 1, (1, 1, 1))
            px += [c[0], c[1], c[2], 1.0]
    img.pixels = px
    img.filepath_raw = os.path.join(OUT, 'earth_palette.png')
    img.file_format = 'PNG'
    img.save()

    models = {
        'rock_chunk': [make_chunk2(11, 'rock_chunk')],
        'stone_stubby': [make_monolith(21, 'stone_stubby', 2.6, 1.0, 6, 0.2, stub=True)],
        'boulder': list(make_boulder(5)),
        'blade_a': [make_blade(31, 'blade_a', 7.4, 1.3, 0.34, 0.07, 0.7)],
        'blade_b': [make_blade(47, 'blade_b', 5.2, 1.45, 0.4, 0.13, 0.35)],
        'monolith': [make_monolith(8, 'monolith', 8.0, 2.3, 7, 0.12)],
        'wall_blades': [make_wall2(3, 'wall_blades')],
        'crack_patch': [make_patch(4, 'crack_patch')],
    }
    report = {}
    for name, obs in models.items():
        export(name, obs)
        report[name] = {o.name: {'tris': len(o.data.polygons),
                                 'size': [round(v, 2) for v in o.dimensions]} for o in obs}
    print('REPORT ' + json.dumps(report))

    # ---- preview (workbench, vertex colours + studio light)
    glow = models['boulder'][1].data.color_attributes['Col']
    for d in glow.data:
        d.color_srgb = (1.0, 0.6, 0.2, 1.0)
    place = {'rock_chunk': (-1, 0, 0.6), 'stone_stubby': (2, 0, 0), 'boulder': (6.5, 0, 2), 'blade_a': (11, 0, 0),
             'blade_b': (14.5, 0, 0), 'monolith': (19.5, 0, 0), 'wall_blades': (26.5, 0, 0), 'crack_patch': (35, 0, 0)}
    for name, obs in models.items():
        for o in obs:
            o.location = place[name]
    cam = bpy.data.cameras.new('cam'); cam.type = 'ORTHO'; cam.ortho_scale = 46
    co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co)
    target = Vector((19.5, 0, 4.2))
    d = Vector((0.42, -1, 0.5)).normalized()
    co.location = target + d * 80
    co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    sc.camera = co
    w = bpy.data.worlds.new('w'); w.color = (0.11, 0.12, 0.14); sc.world = w
    sc.render.engine = 'BLENDER_WORKBENCH'
    sh = sc.display.shading
    sh.light = 'FLAT'; sh.color_type = 'VERTEX'; sh.show_cavity = False; sh.show_shadows = False
    sh.show_object_outline = False; sh.show_specular_highlight = False
    sc.display.render_aa = '8'
    sc.view_settings.view_transform = 'Standard'
    sc.render.resolution_x = 2400; sc.render.resolution_y = 1000
    sc.render.filepath = os.path.join(OUT, 'PREVIEW.png')
    bpy.ops.render.render(write_still=True)


main()