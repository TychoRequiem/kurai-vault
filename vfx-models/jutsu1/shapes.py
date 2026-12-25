# Kurai jutsu VFX parts, round 1 (2026-12-23). Blender 5.3 headless.
# Rock slabs (painted, with a separate crack-glow map), debris, dust curl, dust puff, splash crown strip, sweep band.
# Units: 1 Blender unit = 1 stud.
import bpy, bmesh, math, random, os, traceback
from mathutils import Vector, Matrix, noise

OUT = os.path.dirname(os.path.abspath(__file__))
LOG = []
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def obj_from_bm(name, bm):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    scene.collection.objects.link(ob)
    return ob


def slab(name, w, d, h, seed, lean=0.0, sides=7, bevel=0.10, point=0.0):
    """A split stone column: straight-ish sides, a slanted broken top, pale chipped edges."""
    rng = random.Random(seed)
    bm = bmesh.new()
    slant = rng.choice((-1, 1)) * rng.uniform(0.35, 0.75), rng.uniform(-0.35, 0.15)
    levels = [(-0.06, 0.92), (0.12, 1.0), (0.62, 0.93), (0.90, 0.80 - 0.5 * point), (1.0, 0.62 - 0.55 * point)]
    base = [rng.uniform(-0.22, 0.22) for _ in range(sides)]
    for z, r in levels:
        twist = rng.uniform(-0.30, 0.30)        # every level turned a little: long uneven facets, not a barrel
        for k in range(sides):
            if 0.1 < z < 0.95 and rng.random() < 0.38:
                continue
            a = (k + base[k] + twist) / sides * math.tau
            x = math.cos(a) * w / 2 * r * rng.uniform(0.94, 1.06)
            y = math.sin(a) * d / 2 * r * rng.uniform(0.94, 1.06)
            zz = z * h
            if z > 0.8:
                zz += (x * slant[0] + y * slant[1]) * (1 - point) - 0.25 * w * (1 - point)
            bm.verts.new((x + lean * z * h, y, zz))
    res = bmesh.ops.convex_hull(bm, input=bm.verts[:])
    loose = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(19), verts=bm.verts[:], edges=bm.edges[:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    for f in bm.faces:
        f.material_index = 0
    # only real corners get a chipped edge; nearly flat joins stay clean
    sharp = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(21)]
    out = bmesh.ops.bevel(bm, geom=sharp, offset=bevel, segments=1, affect='EDGES', profile=0.5, clamp_overlap=True)
    for f in out['faces']:
        f.material_index = 1
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    ob = obj_from_bm(name, bm)
    return ob


# name, width, depth, height, seed, lean, sides, bevel, point
SLABS = [
    ("SlabA", 4.2, 3.0, 12.0, 11, 0.03, 7, 0.13, 0.0),
    ("SlabB", 3.6, 2.8, 10.4, 23, -0.05, 7, 0.12, 0.1),
    ("SlabC", 3.2, 2.6, 8.6, 37, 0.06, 6, 0.11, 0.2),
    ("SlabD", 2.6, 2.2, 7.0, 41, -0.04, 6, 0.10, 0.3),
    ("ShardA", 1.3, 1.1, 9.6, 53, 0.05, 5, 0.07, 1.0),
    ("ShardB", 1.1, 1.0, 6.4, 67, -0.09, 5, 0.06, 1.0),
    ("ChunkA", 1.7, 1.4, 1.5, 71, 0.0, 6, 0.08, 0.2),
    ("ChunkB", 1.1, 0.9, 0.9, 83, 0.1, 5, 0.06, 0.4),
]


def emission_material(name, kind):
    """kind: 'face' rock face, 'edge' chipped edge. Two outputs are baked: paint and glow (switched by a value node)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    out = N('ShaderNodeOutputMaterial')
    em = N('ShaderNodeEmission')
    L(em.outputs[0], out.inputs[0])
    geo = N('ShaderNodeNewGeometry')
    tc = N('ShaderNodeTexCoord')

    def math_node(op, a, b=None, clamp=False):
        n = N('ShaderNodeMath')
        n.operation = op
        n.use_clamp = clamp
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                L(v, n.inputs[i])
        return n.outputs[0]

    def mix(fac, a, b):
        n = N('ShaderNodeMix')
        n.data_type = 'RGBA'
        if isinstance(fac, (int, float)):
            n.inputs[0].default_value = fac
        else:
            L(fac, n.inputs[0])
        for sock, v in ((n.inputs[6], a), (n.inputs[7], b)):
            if isinstance(v, tuple):
                sock.default_value = (*v, 1)
            else:
                L(v, sock)
        return n.outputs[2]

    # light from above left, stepped into flat tones like a drawing
    dot = N('ShaderNodeVectorMath')
    dot.operation = 'DOT_PRODUCT'
    L(geo.outputs['Normal'], dot.inputs[0])
    dot.inputs[1].default_value = Vector((-0.45, -0.62, 0.64)).normalized()
    big = N('ShaderNodeTexNoise')
    big.inputs['Scale'].default_value = 0.55
    big.inputs['Detail'].default_value = 1.0
    L(tc.outputs['Object'], big.inputs['Vector'])
    patch = math_node('MULTIPLY', math_node('SUBTRACT', big.outputs[0], 0.5), 1.5)
    # the game lights the stone itself, so the paint only hints at light: upper parts paler, foot darker, dry brush strokes between the tones
    pos = N('ShaderNodeSeparateXYZ')
    L(tc.outputs['Object'], pos.inputs[0])
    high = math_node('MULTIPLY', math_node('SUBTRACT', math_node('MULTIPLY', pos.outputs[2], 0.1), 0.42), 0.75)
    stroke_map = N('ShaderNodeMapping')
    stroke_map.inputs['Scale'].default_value = (5.5, 5.5, 0.55)
    stroke_map.inputs['Rotation'].default_value = (0.12, -0.16, 0.0)
    L(tc.outputs['Object'], stroke_map.inputs['Vector'])
    hair = N('ShaderNodeTexNoise')
    hair.inputs['Scale'].default_value = 1.0
    hair.inputs['Detail'].default_value = 3.0
    L(stroke_map.outputs[0], hair.inputs['Vector'])
    brush = math_node('MULTIPLY', math_node('SUBTRACT', hair.outputs[0], 0.5), 0.9)
    tone = math_node('ADD', math_node('ADD', math_node('MULTIPLY', dot.outputs['Value'], 0.38), patch), math_node('ADD', high, brush))
    ramp = N('ShaderNodeValToRGB')
    ramp.color_ramp.interpolation = 'CONSTANT'
    cols = [(0.0, (0.120, 0.066, 0.045)), (0.36, (0.185, 0.105, 0.070)), (0.52, (0.270, 0.160, 0.106)), (0.72, (0.370, 0.232, 0.156))]
    el = ramp.color_ramp.elements
    while len(el) < len(cols):
        el.new(0.5)
    for e, (p, c) in zip(el, cols):
        e.position = p
        e.color = (*c, 1)
    L(math_node('ADD', math_node('MULTIPLY', tone, 0.5), 0.5, True), ramp.inputs[0])

    # cracks: the borders between stretched cells
    mp = N('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (0.47, 0.47, 0.25)
    mp.inputs['Location'].default_value = (3.7, 1.9, 8.3)
    L(tc.outputs['Object'], mp.inputs['Vector'])
    warp = N('ShaderNodeTexNoise')
    warp.inputs['Scale'].default_value = 1.6
    L(mp.outputs[0], warp.inputs['Vector'])
    wm = N('ShaderNodeVectorMath')
    wm.operation = 'MULTIPLY_ADD'
    L(warp.outputs[1], wm.inputs[0])
    wm.inputs[1].default_value = (0.35, 0.35, 0.35)
    L(mp.outputs[0], wm.inputs[2])
    vo = N('ShaderNodeTexVoronoi')
    vo.feature = 'DISTANCE_TO_EDGE'
    vo.inputs['Scale'].default_value = 1.0
    L(wm.outputs[0], vo.inputs['Vector'])
    dist = vo.outputs['Distance']
    thin = N('ShaderNodeTexNoise')
    thin.inputs['Scale'].default_value = 0.9
    L(tc.outputs['Object'], thin.inputs['Vector'])
    width = math_node('MULTIPLY', math_node('SUBTRACT', thin.outputs[0], 0.30, True), 0.036)     # cracks swell and run out
    line = math_node('LESS_THAN', dist, width)
    lip = math_node('LESS_THAN', dist, math_node('MULTIPLY', width, 2.3))
    pale, paler, dark = (0.52, 0.35, 0.235), (0.72, 0.53, 0.37), (0.040, 0.018, 0.012)
    paint = mix(lip, ramp.outputs[0], pale)
    paint = mix(line, paint, dark)
    if kind == 'edge':
        lit = math_node('GREATER_THAN', dot.outputs['Value'], -0.1)
        chip = N('ShaderNodeTexNoise')
        chip.inputs['Scale'].default_value = 0.9
        L(tc.outputs['Object'], chip.inputs['Vector'])
        keep = math_node('MULTIPLY', math_node('GREATER_THAN', chip.outputs[0], 0.36), 1.0)
        paint = mix(keep, paint, mix(lit, pale, paler))
    # glow: hot in the crack, falling off quickly beside it; edges glow too
    g1 = math_node('SUBTRACT', 1.0, math_node('DIVIDE', dist, 0.075), True)
    glow = math_node('POWER', g1, 1.4)
    if kind == 'edge':
        glow = math_node('MAXIMUM', glow, 0.42)
    gl = N('ShaderNodeCombineColor')
    for i in range(3):
        L(glow, gl.inputs[i])
    sw = N('ShaderNodeValue')
    sw.name = 'SWITCH'
    sw.outputs[0].default_value = 0.0
    L(mix(sw.outputs[0], paint, gl.outputs[0]), em.inputs[0])
    img = N('ShaderNodeTexImage')
    img.name = 'TARGET'
    nt.nodes.active = img
    img.select = True
    return m


def setup_cycles(samples):
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = samples
    scene.cycles.use_denoising = False
    scene.render.threads_mode = 'FIXED'
    scene.render.threads = 6
    scene.view_settings.view_transform = 'Standard'


def rocks():
    mats = [emission_material('RockFace', 'face'), emission_material('RockEdge', 'edge')]
    obs = []
    x = 0.0
    for s in SLABS:
        ob = slab(*s[:7], bevel=s[7] * 0.85, point=s[8])
        for m in mats:
            ob.data.materials.append(m)
        obs.append(ob)
    # each has its own place while painting, so no two get the same cracks
    for i, ob in enumerate(obs):
        ob.data.transform(Matrix.Translation((i * 20.0, 0, 0)))
    # two pictures: the tall slabs, and the small pieces, so every stone gets twice the detail
    setup_cycles(16)
    for group, few in (('rock', obs[:4]), ('shard', obs[4:])):
        bpy.ops.object.select_all(action='DESELECT')
        for ob in few:
            ob.select_set(True)
        bpy.context.view_layer.objects.active = few[0]
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=0.003, area_weight=0.0, correct_aspect=True, scale_to_bounds=False)
        bpy.ops.uv.select_all(action='SELECT')
        bpy.ops.uv.pack_islands(margin=0.003, rotate=True, shape_method='CONCAVE')
        bpy.ops.object.mode_set(mode='OBJECT')
        for tag, val in (('paint', 0.0), ('glow', 1.0)):
            im = bpy.data.images.new('%s_%s' % (group, tag), 1024, 1024)
            for m in mats:
                m.node_tree.nodes['TARGET'].image = im
                m.node_tree.nodes['SWITCH'].outputs[0].default_value = val
            bpy.ops.object.bake(type='EMIT', margin=10, use_clear=True)
            im.filepath_raw = os.path.join(OUT, '%s_%s.png' % (group, tag))
            im.file_format = 'PNG'
            im.save()
    for i, ob in enumerate(obs):
        ob.data.transform(Matrix.Translation((-i * 20.0, 0, 0)))
        LOG.append("%s tris %d size %s" % (ob.name, len(ob.data.polygons), [round(v, 2) for v in ob.dimensions]))
    return obs


def grid_mesh(name, nu, nv, fn):
    """A strip of nu x nv quads; fn(u, v) gives the point. UV = (u, v)."""
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new('UVMap')
    P = [[bm.verts.new(fn(i / nu, j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]
    for i in range(nu):
        for j in range(nv):
            f = bm.faces.new((P[i][j], P[i + 1][j], P[i + 1][j + 1], P[i][j + 1]))
            f.smooth = True
            for lp, (a, b) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
                lp[uvl].uv = (a / nu, b / nv)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return obj_from_bm(name, bm)


def curl_fn(turns, r0, r1, thick, wide):
    """A wave of dust: a tapered horn that rolls up on itself. u from tail to tip, v round the cross-section."""
    def fn(u, v):
        a = -math.pi * 0.35 + u * turns * math.tau
        r = r0 * (1 - u) ** 0.85 + r1
        c = Vector((math.cos(a) * r, 0, math.sin(a) * r))
        # rolls up while it goes outwards
        c.x += (1 - u) * r0 * 0.35
        body = math.sin(math.pi * min(1.0, u * 0.93 + 0.07)) ** 0.7
        w = v * math.tau
        rad = Vector((math.cos(a), 0, math.sin(a)))
        # flat inside, round outside
        cr = math.cos(w)
        cr = cr if cr > 0 else cr * 0.35
        return c + rad * (cr * thick * body) + Vector((0, 1, 0)) * (math.sin(w) * wide * body)
    return fn


def puff():
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1.0)
    cells = [Vector(random.Random(i).choice(((1, 0, 0), (0, 1, 0), (0, 0, 1)))) for i in range(3)]
    rng = random.Random(5)
    lobes = []
    for k in range(13):
        z = rng.uniform(-0.35, 1.0)
        a = k * 2.399963
        s = math.sqrt(max(0, 1 - z * z))
        lobes.append((Vector((math.cos(a) * s, math.sin(a) * s, z)) * rng.uniform(0.45, 0.62), rng.uniform(0.42, 0.62)))
    for v in bm.verts:
        d = v.co.normalized()
        best = 0.45
        for c, r in lobes:                      # how far out this direction leaves the union of balls
            b = d.dot(c)
            q = b * b - c.length_squared + r * r
            if q > 0:
                best = max(best, b + math.sqrt(q))
        v.co = d * best
    for f in bm.faces:
        f.smooth = True
    uvl = bm.loops.layers.uv.new('UVMap')
    for f in bm.faces:                          # seen from the front, both halves side by side
        back = f.normal.y > 0
        for lp in f.loops:
            c = lp.vert.co
            lp[uvl].uv = ((c.x / 2.4 + 0.5) * 0.5 + (0.5 if back else 0), c.z / 2.4 + 0.5)
    return obj_from_bm('DustPuff', bm)


def shapes():
    obs = [grid_mesh('DustCurl', 30, 8, curl_fn(0.86, 1.75, 0.34, 0.62, 0.80)),
           grid_mesh('DustCurlB', 26, 8, curl_fn(0.62, 2.1, 0.55, 0.46, 0.66)), puff()]
    # splash crown: a flared collar, u round, v up; the paint cuts the spikes out of it
    def crown(u, v):
        a = u * math.tau
        r = 1.0 + 0.62 * v ** 1.5
        return Vector((math.cos(a) * r, math.sin(a) * r, v * 1.0))
    obs.append(grid_mesh('Crown', 64, 4, crown))
    def band(u, v):
        a = u * math.tau
        return Vector((math.cos(a), math.sin(a), (v - 0.5) * 0.16 + 0.10 * math.sin(a)))
    obs.append(grid_mesh('SweepBand', 72, 1, band))
    def disc(u, v):
        a = u * math.tau
        r = 0.72 + 0.28 * v
        return Vector((math.cos(a) * r, math.sin(a) * r, 0))
    obs.append(grid_mesh('GroundRing', 72, 1, disc))
    for ob in obs:
        LOG.append("%s quads %d size %s" % (ob.name, len(ob.data.polygons), [round(v, 2) for v in ob.dimensions]))
    return obs


def paint_light(ob):
    """How much light each point gets, from above left: the Unreal materials cut it into flat tones."""
    me = ob.data
    lay = me.color_attributes.new('Light', 'BYTE_COLOR', 'CORNER')
    sun = Vector((-0.45, -0.62, 0.64)).normalized()
    for lp in me.loops:
        k = 0.5 + 0.5 * me.vertices[lp.vertex_index].normal.dot(sun)
        lay.data[lp.index].color = (k, k, k, 1)


def export(ob):
    bpy.ops.object.select_all(action='DESELECT')
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, ob.name + '.fbx'), use_selection=True, apply_unit_scale=True,
                             object_types={'MESH'}, use_mesh_modifiers=True, mesh_smooth_type='FACE', path_mode='STRIP', colors_type='LINEAR')
    # plain list for Roblox: corners with place, normal and uv
    me = ob.data
    me.calc_loop_triangles()
    uv = me.uv_layers.active.data
    with open(os.path.join(OUT, ob.name + '.tri'), 'w') as fh:
        for t in me.loop_triangles:
            for li, vi in zip(t.loops, t.vertices):
                p, n, w = me.vertices[vi].co, me.corner_normals[li].vector, uv[li].uv
                fh.write("%.4f %.4f %.4f %.3f %.3f %.3f %.5f %.5f\n" % (*p, *n, *w))


def preview(rock_obs, fx_obs):
    pm = bpy.data.materials.new('Painted')
    pm.use_nodes = True
    nt = pm.node_tree
    nt.nodes.clear()
    o, e, t = nt.nodes.new('ShaderNodeOutputMaterial'), nt.nodes.new('ShaderNodeEmission'), nt.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images['rock_paint']
    nt.links.new(t.outputs[0], e.inputs[0])
    nt.links.new(e.outputs[0], o.inputs[0])
    clay = bpy.data.materials.new('Clay')
    clay.use_nodes = True
    clay.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.55, 0.40, 0.28, 1)
    x = 0
    for ob in rock_obs:
        ob.data.materials.clear()
        ob.data.materials.append(pm)
        ob.location = (x + ob.dimensions.x / 2, 0, 0)
        x += ob.dimensions.x + 0.8
    x = 0
    for ob in fx_obs:
        ob.data.materials.append(clay)
        ob.scale = (1.3,) * 3
        ob.location = (x + 1.8, -9, 1.6)
        x += 4.4
    w = bpy.data.worlds.new('W')
    scene.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.32, 0.30, 0.36, 1)
    sun = bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN'))
    sun.data.energy = 3
    sun.rotation_euler = (0.8, -0.4, 0.3)
    scene.collection.objects.link(sun)
    cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam'))
    scene.collection.objects.link(cam)
    cam.location = (12.5, -42, 13)
    cam.rotation_euler = (Vector((12.5, -3, 4.2)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    cam.data.lens = 48
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = 1500, 800
    setup_cycles(12)
    scene.render.filepath = os.path.join(OUT, 'preview.png')
    bpy.ops.render.render(write_still=True)


try:
    R = rocks()
    F = shapes()
    for ob in F:
        paint_light(ob)
    for ob in R + F:
        export(ob)
    preview(R, F)
    LOG.append('done')
except Exception:
    LOG.append(traceback.format_exc())
open(os.path.join(OUT, 'shapes.log'), 'w').write("\n".join(LOG))
