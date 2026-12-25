"""Low wooden platform for behind the mission desk (Leaf): boards on a frame with posts, a step at each end. Studs, z up, floor = 0.
Uses the wood the Leaf buildings already have (tiling), so only a UV map, no own textures.
usage: blender -b --python office_dais.py -- <output folder>"""
import bpy, bmesh, math, random, sys, os
from mathutils import Vector as V, Matrix
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'office_dais')
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
random.seed(7)
U = random.uniform
TILE = 5.0          # studs per picture
parts = {'boards': bmesh.new(), 'frame': bmesh.new(), 'nails': bmesh.new()}
uvs = {k: b.loops.layers.uv.new('UVMap') for k, b in parts.items()}

def piece(kind, c, d, bev=.035, tilt=0, wob=.012):
    """one bevelled, slightly uneven beam; the grain runs along its longest side"""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    ax = max(range(3), key=lambda i: d[i])
    cut = [e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co)[ax]) > .5]
    if d[ax] > 2.5:
        bmesh.ops.subdivide_edges(bm, edges=cut, cuts=3)
    for v in bm.verts:
        v.co = V((v.co[i] * d[i] for i in range(3)))
        for i in range(3):
            if i != ax:
                v.co[i] += U(-wob, wob)
    sharp = [e for e in bm.edges if e.is_manifold and e.calc_face_angle() > .8]
    bmesh.ops.bevel(bm, geom=sharp, offset=bev, segments=1, affect='EDGES', profile=.5)
    uv = bm.loops.layers.uv.new('UVMap')
    ou, ov = U(0, 1), U(0, 1)
    a, b = [i for i in range(3) if i != ax]
    for f in bm.faces:
        n = f.normal
        for l in f.loops:
            p = l.vert.co
            if abs(n[ax]) > .8:
                u, w = p[a], p[b]
            else:
                u, w = (p[b] if abs(n[a]) > abs(n[b]) else p[a]), p[ax]
            l[uv].uv = (u / TILE + ou, w / TILE + ov)
    M = Matrix.Translation(V(c)) @ Matrix.Rotation(math.radians(tilt), 4, 'Z')
    dst, layer = parts[kind], uvs[kind]
    new = {v: dst.verts.new(M @ v.co) for v in bm.verts}
    for f in bm.faces:
        g = dst.faces.new([new[v] for v in f.verts])
        g.smooth = False
        for l, m in zip(f.loops, g.loops):
            m[layer].uv = l[uv].uv
    bm.free()

def nail(x, y, z):
    bm = parts['nails']
    top = [bm.verts.new((x + .045 * math.cos(i * math.pi / 3), y + .045 * math.sin(i * math.pi / 3), z + .012)) for i in range(6)]
    low = [bm.verts.new((x + .06 * math.cos(i * math.pi / 3), y + .06 * math.sin(i * math.pi / 3), z - .02)) for i in range(6)]
    fs = [bm.faces.new(top)] + [bm.faces.new((low[i], low[(i + 1) % 6], top[(i + 1) % 6], top[i])) for i in range(6)]
    for f in fs:
        for l in f.loops:
            l[uvs['nails']].uv = (l.vert.co.x, l.vert.co.y)

L, D, H = 8.0, 4.0, 1.25
# platform: six boards over a frame
w = D / 6
for i in range(6):
    y = -D / 2 + (i + .5) * w
    end = U(-.05, .05)
    h = U(-.012, .012)
    piece('boards', (end, y, H - .09 + h), (L + .24, w - .035, .18), .03, U(-.12, .12))
    for x in (-L / 2 + .16, 0, L / 2 - .16):
        for s in (-.17, .17):
            nail(x + U(-.02, .02), y + s, H + h)
for y in (-D / 2 + .13, D / 2 - .13):
    piece('frame', (0, y, H - .36), (L - .1, .2, .34), .03)
    piece('frame', (0, y, .22), (L - .5, .14, .18), .025)
for x in (-L / 2 + .16, 0, L / 2 - .16):
    piece('frame', (x, 0, H - .36), (.22, D - .5, .3), .03)
    for y in (-D / 2 + .15, D / 2 - .15):
        piece('frame', (x, y, (H - .52) / 2), (.3, .3, H - .52), .04)
# a step at each end
for s in (-1, 1):
    x = s * (L / 2 + .62)
    for k in (-1, 1):
        piece('boards', (x + k * .245, 0, .54), (.46, D - 1.1, .15), .03, U(-.3, .3))
        for y in (-1.15, 0, 1.15):
            nail(x + k * .245, y, .615)
    for y in (-1.15, 1.15):
        piece('frame', (x, y, .235), (.86, .2, .46), .035)
objs = []
for k, bm in parts.items():
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('dais_' + k)
    bm.to_mesh(me)
    o = bpy.data.objects.new('dais_' + k, me)
    bpy.context.scene.collection.objects.link(o)
    o.select_set(True)
    me.calc_loop_triangles()
    print(o.name, len(me.loop_triangles), 'triangles', [round(x, 3) for x in o.dimensions])
    objs.append(o)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'office_dais.glb'), use_selection=True, export_yup=True, export_materials='NONE')
# one plain look at the shape
for o, c in zip(objs, ((.42, .25, .14), (.25, .13, .07), (.1, .1, .11))):
    m = bpy.data.materials.new(o.name)
    m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (*c, 1)
    o.data.materials.append(m)
sc = bpy.context.scene
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
sc.collection.objects.link(cam)
cam.location = (7, -9, 5.5)
cam.rotation_euler = (V((0, 0, .4)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN'))
sun.data.energy = 3
sun.rotation_euler = (.7, .3, .5)
sc.collection.objects.link(sun)
sc.world = bpy.data.worlds.new('w')
sc.world.use_nodes = True
sc.world.node_tree.nodes['Background'].inputs[0].default_value = (.5, .55, .6, 1)
sc.camera = cam
sc.render.engine = 'CYCLES'
sc.cycles.samples = 24
sc.render.resolution_x, sc.render.resolution_y = 1000, 560
sc.render.image_settings.file_format = 'JPEG'
sc.render.filepath = os.path.join(OUT, 'office_dais.jpg')
bpy.ops.render.render(write_still=True)
print('DONE')
