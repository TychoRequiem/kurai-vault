"""KuraiRVfx 2026-12-23: the substitution log. Blender 5.3 headless: gentle_blender log_model.py <log> prev|export
4.4 long, about 1.5 thick, axis Z (Y in Roblox). Cut on +Y (-Z in Roblox, the front), dent on -Y."""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector, noise
D = os.path.dirname(os.path.abspath(__file__)); mode = sys.argv[sys.argv.index('--') + 1]; random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True); L, R, N, M = 4.4, .74, 20, 9; tau = math.tau
def rad(a, t): return R * (1 + .055 * math.cos(2 * a + .7) + .045 * math.cos(3 * a + 2 + t) + .03 * math.cos(5 * a) + .05 * noise.noise(Vector((math.cos(a) * 1.4, math.sin(a) * 1.4, t * 3)))) * (1.10 - .14 * t + .10 * max(0, 1 - t * 5)**2)
def axis(t): return Vector((.10 * math.sin(t * 3.0), .06 * math.sin(t * 4.2 + 1), 0))
def pt(j, t, k=1.):
    a = j / N * tau; z = (t - .5) * L
    if t in (0, 1): z += (.10 if t else -.07) * math.cos(a + (1 if t else 4)) + .05 * noise.noise(Vector((a * 2, t * 9, 1)))
    v = axis(t) + Vector((math.cos(a), math.sin(a), 0)) * rad(a, t) * k; v.z = z; return v, a, z
bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap'); V = lambda px: 1 - px / 1024
rows = []
for i in range(M + 1):
    t = i / M; row = []
    for j in range(N):
        v, a, z = pt(j, t); g = abs((a - tau * .75)); dz = z - .04
        dent = math.exp(-(g / .42)**2 - (dz / .42)**2); v -= Vector((math.cos(a), math.sin(a), 0)) * .20 * dent      # the blow has pressed the wood in
        row.append(bm.verts.new(v))
    rows.append(row)
for i in range(M):
    for j in range(N):
        f = bm.faces.new((rows[i][j], rows[i][(j + 1) % N], rows[i + 1][(j + 1) % N], rows[i + 1][j]))
        for l, (jj, ii) in zip(f.loops, ((j, i), (j + 1, i), (j + 1, i + 1), (j, i + 1))): l[uv].uv = (jj / N, V(636 - 632 * ii / M))
def cap(row, top, cx):
    c0 = sum((v.co for v in row), Vector()) / N; inner = []
    for j, v in enumerate(row): inner.append(bm.verts.new(c0 + (v.co - c0) * .90 + Vector((0, 0, -.035 if top else .035))))
    mid = bm.verts.new(c0 + Vector((0, 0, .0 if top else 0)))
    def U(j, r): a = j / N * tau; return (cx + 183 * r * math.cos(a)) / 1024, V(640 + 190 + 183 * r * math.sin(a))
    for j in range(N):
        k = (j + 1) % N; q = [(row[j], (j, 1.)), (row[k], (j + 1, 1.)), (inner[k], (j + 1, .92)), (inner[j], (j, .92))]; tri = [(inner[j], (j, .92)), (inner[k], (j + 1, .92)), (mid, (0, 0))]
        for face in (q, tri):
            f = bm.faces.new([p[0] for p in (face if top else face[::-1])])
            for l, p in zip(f.loops, (face if top else face[::-1])): l[uv].uv = U(*p[1])
cap(rows[-1], True, 190); cap(rows[0], False, 384 + 190); bm.normal_update()
# sawn-off branch
def stub(a, z, d, r0, r1, l, n=8):
    out = Vector((math.cos(a), math.sin(a), .42)).normalized(); s = out.cross(Vector((0, 0, 1))).normalized(); u = s.cross(out); b = axis((z / L) + .5) + Vector((math.cos(a), math.sin(a), 0)) * d + Vector((0, 0, z)); ring = []
    for k, (q, r) in enumerate(((0, r0 * 1.45), (.34, r0), (1, r1))): ring.append([bm.verts.new(b + out * l * q + (s * math.cos(j / n * tau) + u * math.sin(j / n * tau)) * r * (1 + .10 * math.sin(j * 2.4 + k))) for j in range(n)])
    for k in range(2):
        for j in range(n):
            f = bm.faces.new((ring[k][j], ring[k][(j + 1) % n], ring[k + 1][(j + 1) % n], ring[k + 1][j]))
            for lo, (jj, kk) in zip(f.loops, ((j, k), (j + 1, k), (j + 1, k + 1), (j, k + 1))): lo[uv].uv = (.36 + jj / n * .30, V(420 - kk * 70))
    f = bm.faces.new(ring[2])
    for lo, j in zip(f.loops, range(n)): lo[uv].uv = ((190 + 120 * math.cos(j / n * tau)) / 1024, V(830 + 120 * math.sin(j / n * tau)))
stub(tau * .985, .95, .60, .19, .145, .50); stub(tau * .56, -.85, .58, .13, .09, .30, 7)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('KuraiSubLog'); bm.to_mesh(me); bm.free(); ob = bpy.data.objects.new('KuraiSubLog', me); bpy.context.collection.objects.link(ob); me.materials.append(None)
# the cut: a wedge taken out across the front, slanting
w = bmesh.new(); hw, hh, dp = 1.3, .29, .60; q = [w.verts.new(p) for p in ((-hw, 0, -hh), (-hw, 0, hh), (-hw, -dp, .02), (hw, 0, -hh * .7), (hw, 0, hh * .7), (hw, -dp * .8, 0))]
for f in ((0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (0, 2, 5, 3)): w.faces.new([q[i] for i in f])
bmesh.ops.recalc_face_normals(w, faces=w.faces); wm = bpy.data.meshes.new('w'); w.to_mesh(wm); w.free(); wo = bpy.data.objects.new('w', wm); bpy.context.collection.objects.link(wo); wm.materials.append(None)
mats = [bpy.data.materials.new('log'), bpy.data.materials.new('fresh')]; me.materials[0] = mats[0]; wm.materials[0] = mats[1]
wo.rotation_euler = (0, math.radians(33), 0); wo.location = (0, .90, .22); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
b = ob.modifiers.new('cut', 'BOOLEAN'); b.object = wo; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'; b.material_mode = 'TRANSFER'; bpy.ops.object.modifier_apply(modifier='cut'); bpy.data.objects.remove(wo)
bm = bmesh.new(); bm.from_mesh(me); uv = bm.loops.layers.uv.active
print('MATS', [m.name if m else None for m in me.materials], 'fresh faces', sum(1 for f in bm.faces if me.materials[f.material_index] == mats[1]))
for f in bm.faces:
    if me.materials[f.material_index] == mats[1]:
        for l in f.loops: p = l.vert.co; l[uv].uv = ((896 + p.x * 95) / 1024, V(896 - (p.z * 60 + p.y * 60)))
        f.smooth = False
    else: f.smooth = abs(f.normal.z) < .8
# torn slivers standing out of the cut and round the dent
def sliver(p, dr, l, wd):
    dr = dr.normalized(); s = dr.cross(Vector((0, 1, .3))).normalized() * wd; o = dr.cross(s).normalized() * wd * .5; vs = [bm.verts.new(x) for x in (p - s, p + s, p + o, p + dr * l)]
    for t in ((0, 1, 3), (1, 2, 3), (2, 0, 3)):
        f = bm.faces.new([vs[i] for i in t])
        for lo in f.loops: c = lo.vert.co; lo[uv].uv = ((830 + (c.x * 60) % 120) / 1024, V(900 + (c.z * 70) % 90))
for x in (-.46, -.30, -.12, .08, .26, .44):
    z = .22 - x * math.tan(math.radians(33)); up = random.random() > .4; sliver(Vector((x, math.sqrt(max(.05, .62 - x * x)) - .10, z + (.16 if up else -.16))), Vector((random.uniform(-.2, .2), .55, -.8 if up else .8)), random.uniform(.18, .34), .045)
for k in range(5):
    a = tau * .75 + random.uniform(-.40, .40); z = .04 + random.choice((-1, 1)) * random.uniform(.25, .42); sliver(Vector((math.cos(a) * .60, math.sin(a) * .60, z)), Vector((math.cos(a), math.sin(a) * 1.0, random.uniform(-.9, .9))), random.uniform(.16, .30), .04)
bmesh.ops.triangulate(bm, faces=bm.faces);
for v in bm.verts: pass
bm.to_mesh(me); print('TRIS', len(bm.faces), 'VERTS', len(bm.verts)); bm.free(); me.materials.clear(); me.materials.append(mats[0])
for p in me.polygons: p.material_index = 0
co = [v.co for v in me.vertices]; print('SIZE xyz', [round(max(c[i] for c in co) - min(c[i] for c in co), 3) for i in range(3)], 'MID', [round((max(c[i] for c in co) + min(c[i] for c in co)) / 2, 3) for i in range(3)])
if mode == 'export':
    ob.select_set(True); bpy.ops.export_scene.gltf(filepath=D + '/sub_log.glb', use_selection=True, export_image_format='NONE', export_yup=True); print('EXPORTED'); sys.exit()
nt = mats[0]; nt.use_nodes = True; T = nt.node_tree; B = T.nodes['Principled BSDF']; B.inputs['Roughness'].default_value = .85; i1 = T.nodes.new('ShaderNodeTexImage'); i1.image = bpy.data.images.load(D + '/log_col.png'); T.links.new(i1.outputs[0], B.inputs['Base Color'])
i2 = T.nodes.new('ShaderNodeTexImage'); i2.image = bpy.data.images.load(D + '/log_nrm.png'); i2.image.colorspace_settings.name = 'Non-Color'; nm = T.nodes.new('ShaderNodeNormalMap'); T.links.new(i2.outputs[0], nm.inputs[1]); T.links.new(nm.outputs[0], B.inputs['Normal'])
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.cycles.device = 'CPU'; sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (.35, .4, .5, 1); sc.world.node_tree.nodes['Background'].inputs[1].default_value = .55
su = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); su.data.energy = 3.4; su.data.angle = .1; bpy.context.collection.objects.link(su); cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 5.2; bpy.context.collection.objects.link(cam); sc.camera = cam
sc.render.resolution_x, sc.render.resolution_y = 420, 620
for k, (p, up) in enumerate((((1.5, 6, 1.6), 'Z'), ((-1.6, -6, 1.8), 'Z'), ((4, 2, 5), 'Z'), ((5.5, .6, -1.5), 'Z'))):
    cam.location = p; cam.rotation_euler = (-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); su.rotation_euler = (Vector((0, 0, 0)) - (Vector(p).normalized() + Vector((-.7, .2, 1.1)))).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = f'{D}/_log{k}.png'; bpy.ops.render.render(write_still=True)
