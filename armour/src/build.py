"""blender -b --python build.py -- <set> [nobake]   geometry -> UV -> bake helper maps -> paint in numpy -> export -> pictures"""
import bpy, sys, os, json, math, importlib, time
import numpy as np
from mathutils import Matrix, Vector, Euler
HERE = r'C:\Users\matvo\Documents\Claude Game\armour'
sys.path.insert(0, HERE + '/src')
import lib
T0 = time.time(); sys.stdout.reconfigure(line_buffering=True)
argv = sys.argv[sys.argv.index('--') + 1:]
SET = argv[0]
S = importlib.import_module(SET)
OUT = f'{HERE}/{SET}'
for d in ('models', 'textures', 'renders'):
    os.makedirs(f'{OUT}/{d}', exist_ok=True)
RES = 2048
CENT = {'Torso': (0, 0, 3), 'LeftArm': (1.5, 0, 3), 'RightArm': (-1.5, 0, 3), 'LeftLeg': (.5, 0, 1), 'RightLeg': (-.5, 0, 1), 'Head': (0, 0, 4.5)}
MN = ['steel', 'brass', 'leather', 'cloth', 'mail', 'lacquer', 'cord', 'dark', 'cloth2', 'void', 'bone', 'edge_steel']

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
if 'cpu' in argv: sc.render.threads_mode = 'FIXED'; sc.render.threads = 6
pr = bpy.context.preferences.addons['cycles'].preferences
try:
    pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = d.type != 'CPU'
    sc.cycles.device = 'CPU' if 'cpu' in argv else 'GPU'
except Exception as e:
    print('cpu', e)

# ---- materials used only for baking: one per material id
def node(t, ty, **k):
    n = t.nodes.new(ty)
    for a, b in k.items(): setattr(n, a, b)
    return n
BM = {}
for i, n in enumerate(MN):
    m = bpy.data.materials.new('bk_' + n); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); L = t.links.new
    node(t, 'ShaderNodeOutputMaterial', name='OUT')
    geo = node(t, 'ShaderNodeNewGeometry')
    vm = node(t, 'ShaderNodeVectorMath', operation='MULTIPLY_ADD'); L(geo.outputs['Position'], vm.inputs[0]); vm.inputs[1].default_value = (.01,) * 3; vm.inputs[2].default_value = (.4,) * 3
    e = node(t, 'ShaderNodeEmission', name='POS'); L(vm.outputs[0], e.inputs[0])
    ed = node(t, 'ShaderNodeAmbientOcclusion', samples=24, inside=True, only_local=True); ed.inputs['Distance'].default_value = .045
    cv = node(t, 'ShaderNodeAmbientOcclusion', samples=24, only_local=True); cv.inputs['Distance'].default_value = .10
    cb = node(t, 'ShaderNodeCombineXYZ'); L(ed.outputs[1], cb.inputs[0]); L(cv.outputs[1], cb.inputs[1]); cb.inputs[2].default_value = (i + 1) / 16
    e = node(t, 'ShaderNodeEmission', name='MSK'); L(cb.outputs[0], e.inputs[0])
    ao = node(t, 'ShaderNodeAmbientOcclusion', samples=32, only_local=True); ao.inputs['Distance'].default_value = .5
    e = node(t, 'ShaderNodeEmission', name='AO'); L(ao.outputs[1], e.inputs[0])
    e = node(t, 'ShaderNodeEmission', name='IDM'); e.inputs[0].default_value = ((i + 1) / 16,) * 3 + (1,)
    bv = node(t, 'ShaderNodeBevel', samples=8); bv.inputs[0].default_value = .012
    df = node(t, 'ShaderNodeBsdfDiffuse', name='NRM'); L(bv.outputs[0], df.inputs['Normal'])
    BM[n] = m

OBJ = {}
for n in S.ORDER:
    q = lib.PIECES[n]
    me = bpy.data.meshes.new(n); me.from_pydata(q.v, [], q.f); used = sorted(set(q.m), key=MN.index)
    for u in used: me.materials.append(BM[u])
    me.polygons.foreach_set('material_index', [used.index(x) for x in q.m]); me.update()
    me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.concatenate([np.array(w) for w in q.uv]).astype(np.float32).ravel())
    o = bpy.data.objects.new(n, me); bpy.context.collection.objects.link(o); OBJ[n] = o
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.remove_doubles(threshold=.0005); bpy.ops.mesh.dissolve_degenerate(threshold=.0005); bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))
for o in OBJ.values():
    o.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')

bpy.ops.uv.select_all(action='SELECT')
bpy.ops.uv.pack_islands(udim_source='CLOSEST_UDIM', rotate=True, rotate_method='CARDINAL', scale=True, margin_method='FRACTION', margin=.002, shape_method='AABB')
bpy.ops.object.mode_set(mode='OBJECT')
ua = ga = 0
for o in OBJ.values():
    uv = o.data.uv_layers[0].data
    for f in o.data.polygons:
        q = [uv[i].uv for i in f.loop_indices]; ua += abs(sum(q[i].x * q[(i + 1) % len(q)].y - q[(i + 1) % len(q)].x * q[i].y for i in range(len(q)))) / 2; ga += f.area
DEN = math.sqrt(ua / ga) * RES
TR = {n: sum(len(f.vertices) - 2 for f in o.data.polygons) for n, o in OBJ.items()}
print('TRIS', TR, 'outfit', sum(t * (2 if lib.PIECES[n].mirror else 1) for n, t in TR.items()), 'uvfill', round(ua, 2), 'px/stud@2048', round(DEN))

# ---- bake
img = {k: bpy.data.images.new(k, RES, RES, float_buffer=True) for k in ('POS', 'IDM', 'MSK', 'AO', 'NRM')}
for k, im in img.items():
    im.colorspace_settings.name = 'Non-Color'
tn = {}
for m in BM.values():
    tn[m.name] = m.node_tree.nodes.new('ShaderNodeTexImage'); m.node_tree.nodes.active = tn[m.name]
b = sc.render.bake; b.use_clear = False; b.margin = 6; b.margin_type = 'EXTEND'; b.normal_g = 'POS_Y'; b.use_selected_to_active = False
# all pieces in one mesh, spread 10 studs apart so local AO never sees a neighbour; cached until the geometry changes
import hashlib
hs = hashlib.md5()
for ob in OBJ.values():
    for arr_ in ([v.co[:] for v in ob.data.vertices], [l.uv[:] for l in ob.data.uv_layers[0].data], [f.material_index for f in ob.data.polygons]): hs.update(np.array(arr_, np.float32).round(4).tobytes())
key = hs.hexdigest(); cache = f'{OUT}/bake.npz'; arr = None
if os.path.exists(cache):
    z = np.load(cache)
    if str(z['key']) == key: arr = {k: z[k] for k in img}
print('T geometry', round(time.time() - T0), 'cached', arr is not None)
sc.world = bpy.data.worlds.new('w')
if arr is None:
    for x in bpy.context.selected_objects: x.select_set(False)
    cp = []
    for pi, ob in enumerate(OBJ.values()):
        k = ob.copy(); k.data = ob.data.copy(); k.data.transform(Matrix.Translation((10 * pi, 0, 0))); bpy.context.collection.objects.link(k); cp.append(k); k.select_set(True); ob.hide_render = True
    bpy.context.view_layer.objects.active = cp[0]; bpy.ops.object.join(); J = bpy.context.view_layer.objects.active
    for k, spp in (('POS', 1), ('IDM', 1), ('MSK', 6), ('AO', 6), ('NRM', 8)):
        for m in BM.values():
            m.node_tree.links.new(m.node_tree.nodes[k].outputs[0], m.node_tree.nodes['OUT'].inputs['Surface']); tn[m.name].image = img[k]
        sc.cycles.samples = spp; bpy.ops.object.bake(type='NORMAL' if k == 'NRM' else 'EMIT')
    arr = {}
    for k, im in img.items():
        a = np.empty(RES * RES * 4, np.float32); im.pixels.foreach_get(a); arr[k] = a.reshape(RES, RES, 4)[..., :3].copy()
    bpy.data.objects.remove(J); np.savez(cache, key=key, **arr)
    for ob in OBJ.values(): ob.hide_render = False
for im in img.values(): bpy.data.images.remove(im)
PID = np.where(arr['IDM'][..., 0] > .03, np.round((arr['POS'][..., 0] - .4) / .01 / 10).astype(int) + 1, 0)
print('T bake', round(time.time() - T0))
# ---- paint
from lib import fbm, noise, step, line
ys, xs = np.nonzero(PID); P = (arr['POS'][ys, xs].astype(np.float64) - .4) / .01; P[:, 0] -= 10 * (PID[ys, xs] - 1)
idf = arr['IDM'][..., 0] * 16; idi = np.round(idf).astype(int); used_ = np.array(sorted({MN.index(x) + 1 for q in lib.PIECES.values() for x in q.m}))
okid = (np.abs(idf - idi) < .04) & np.isin(idi, used_)
for _ in range(12):
    for ax, s_ in ((0, 1), (0, -1), (1, 1), (1, -1)):
        nb_ok = np.roll(okid, s_, ax) & ~okid; idi[nb_ok] = np.roll(idi, s_, ax)[nb_ok]; okid |= nb_ok
idi[~okid] = used_[0]; mid = idi[ys, xs] - 1; ao = arr['AO'][ys, xs, 0]; pid = PID[ys, xs]
N = len(P)
o = {k: np.zeros(N, np.float32) for k in ('h', 'black', 'gold', 'stitch', 'leatherize', 'paint_cord', 'paint_bone')}
o['edge'] = step(.12, .55, 1 - arr['MSK'][ys, xs, 0]); o['cav'] = step(.15, .8, 1 - arr['MSK'][ys, xs, 1])
# real edges bend the bevelled normal; plates merely lying close to each other do not
bend = np.linalg.norm(arr['NRM'][ys, xs, :2] * 2 - 1, axis=1); o['edge'] = (step(.10, .42, bend) * (.35 + .65 * o['edge']) * (1 - .7 * o['cav'])).astype(np.float32)
for i, n in enumerate(OBJ):
    w = np.nonzero(pid == i + 1)[0]
    if not len(w): continue
    sub = {k: v[w] for k, v in o.items()}; mm = mid[w]
    sub['is'] = lambda nm, mm=mm: (mm == MN.index(nm)).astype(float)
    for d in lib.PIECES[n].details: d(P[w], sub)
    for k in o: o[k][w] = sub[k]
mid = np.where(o['leatherize'] > .5, MN.index('leather'), mid); mid = np.where(o['paint_cord'] > .5, MN.index('cord'), mid); mid = np.where(o['paint_bone'] > .5, MN.index('bone'), mid)
is_ = lambda n: mid == MN.index(n)
big = fbm(P, 2.2, 4, 1); mids = fbm(P, 7, 4, 5); fine = fbm(P, 40, 3, 9)
col = np.zeros((N, 3), np.float32); ro = np.full(N, .8, np.float32); me_ = np.zeros(N, np.float32); h = o['h'].copy()
C = {k: np.array(v, np.float32) for k, v in S.COL.items()}
def lerp(a, b, k): return a + (b - a) * np.clip(k, 0, 1)[:, None]
G = lambda v: np.repeat(np.asarray(v)[None], N, 0)
wear = np.clip(o['edge'] * step(.30, .62, mids) * 1.25, 0, 1)
grime = np.clip(o['cav'] * .85 + step(.55, .25, ao) * .5, 0, 1)
# scratches: thin lines from stretched noise in three directions
scr = 0
for k, ax in enumerate(((60, 60, 4), (5, 70, 45), (50, 6, 70))):
    q = noise(P, ax, 31 + k); scr = np.maximum(scr, line(q - .5, .035) * step(.52, .68, fbm(P, 3.3, 2, 50 + k)))
def metal(c, edge, rough, rust=.5):
    v = .72 + .56 * big; cc = c[None] * v[:, None]
    cc = cc * (1 + .22 * (mids - .5))[:, None]
    cc = lerp(cc, G(edge), wear * .85); cc = lerp(cc, G(edge * .9), scr * .30)
    cc = lerp(cc, G((.022, .018, .015)), grime * .9)
    r = step(.60, .78, fbm(P, 5, 4, 77) * .75 + grime * .32) * rust; cc = lerp(cc, G((.11, .052, .024)), r * .55)
    rr = rough + .30 * (mids - .5) + .20 * (big - .5) - .12 * wear + .25 * grime + .3 * r + .06 * scr
    return cc, np.clip(rr, .2, .95), np.clip(1. - .75 * grime * .6 - .7 * r, 0, 1)
hm = -.007 * step(.60, .95, fbm(P, 3.4, 2, 21)) + .0016 * (mids - .5) + .0005 * fine - .0010 * scr
def put(w, cc, rr, mm, hh=0):
    if not w.any(): return
    col[w] = cc[w]; ro[w] = np.broadcast_to(rr, N)[w]; me_[w] = np.broadcast_to(mm, N)[w]; h[w] += np.broadcast_to(hh, N)[w]
put(is_('steel'), *metal(C['steel'], C['edge'], .40), hm)
if 'dark' in C: put(is_('dark'), *metal(C['dark'], C['edge'] * .75, .46, .25), hm)
put(is_('brass'), *metal(C['brass'], C['brass'] * 1.9, .38, 0), hm * .5)
# mail: rows of linked rings
if is_('mail').any():
    ang = np.where(np.abs(P[:, 0] - np.round(P[:, 0])) > 9, 0, 0)
    U = (P[:, 0] + P[:, 1]) / .062; V = P[:, 2] / .050; rw = np.floor(V); fu = (U + .5 * (rw % 2)) % 1 - .5; fv = V % 1 - .5
    d = np.hypot(fu, fv * .9); ring = np.clip(1 - ((d - .36) / .16) ** 2, 0, 1); cc = C['mail'][None] * (.10 + 1.25 * ring * (.7 + .6 * big))[:, None]
    put(is_('mail'), cc, .55 - .15 * ring, .25 + .7 * ring, .010 * ring)
def fabric(c, weave=.0012):
    thr = .5 + .5 * np.sin((P[:, 0] + P[:, 1]) * 2 * np.pi * 34) * np.sin(P[:, 2] * 2 * np.pi * 34)
    cc = c[None] * ((.62 + .76 * big) * (.88 + .24 * thr))[:, None]; cc = lerp(cc, G(C['gold'] * .8), o['gold'] * step(.22, .42, mids + .1 * fine))
    dirt = step(1.55, .75, P[:, 2]) * step(.35, .7, mids) * .7; cc = lerp(cc, G(c * .45 + np.array((.010, .007, .005))), np.clip(dirt + grime * .5, 0, .85))
    cc = lerp(cc, cc * 1.7 + .015, wear * .5); return cc, .90, 0, weave * thr + .012 * (fbm(P * np.array([1, 1, .3]), 6, 2, 3) - .5)
put(is_('cloth'), *fabric(C['cloth']))
if 'cloth2' in C: put(is_('cloth2'), *fabric(C['cloth2']))
def leather(c):
    cr = fbm(P, 24, 3, 13); cc = c[None] * ((.65 + .7 * big) * (.8 + .4 * cr))[:, None]; cc = lerp(cc, G(c * 3.2), wear * .7 + scr * .15); cc = lerp(cc, cc * .3, grime)
    cc = lerp(cc, G((.40, .33, .22)), o['stitch']); return cc, .58 + .2 * cr - .1 * wear, 0, .005 * cr
put(is_('leather'), *leather(C['leather']))
if is_('lacquer').any():
    c = C['lacquer']; chip = np.clip(step(.52, .62, mids + .35 * o['edge'] - .10) * step(.05, .5, o['edge'] + .6 * scr), 0, 1)
    cc = c[None] * (.75 + .5 * big)[:, None]; cc = lerp(cc, G(C['edge'] * .55), chip); cc = lerp(cc, G((.02, .015, .012)), grime * .75)
    put(is_('lacquer'), cc, np.clip(.30 + .22 * (mids - .3) + .2 * grime + .15 * chip, .18, .9), chip * .9, -.004 * chip + .0008 * mids)
if is_('cord').any():
    tw = .5 + .5 * np.sin((P[:, 0] + P[:, 1] + P[:, 2]) * 2 * np.pi * 16); put(is_('cord'), C['cord'][None] * ((.55 + .6 * tw) * (.7 + .6 * big))[:, None] * (1 - .7 * grime)[:, None], .85, 0, .008 * tw)
o['black'] = np.maximum(o['black'], is_('void')); put(is_('edge_steel'), *metal(C['steel'] * 1.3, C['edge'], .34, .2), hm * .5)
if is_('bone').any():
    cc = C.get('bone', np.array((.42, .36, .26)))[None] * (.6 + .5 * big + .3 * fbm(P, (12, 12, 5), 3, 61))[:, None]; cc = lerp(cc, cc * 1.8, wear); cc = lerp(cc, cc * .25, grime); put(is_('bone'), cc, .50 + .2 * mids, 0, .003 * mids)
bk = o['black'][:, None]; col = col * (1 - bk) + .004 * bk; me_ *= 1 - o['black']; ro = ro * (1 - o['black']) + .95 * o['black']
col *= (.45 + .55 * step(.05, .9, ao))[:, None]
# height -> tangent normal (uv density is uniform); ignore jumps between islands
H = np.zeros((RES, RES)); H[ys, xs] = h; Q = np.full((RES, RES, 3), 99.); Q[ys, xs] = P
def grad(ax):
    f = np.roll(H, -1, ax) - H; bck = H - np.roll(H, 1, ax); lim = 3.5 / DEN
    a = (np.abs(np.roll(Q, -1, ax) - Q).sum(-1) < lim * 1.8); c = (np.abs(Q - np.roll(Q, 1, ax)).sum(-1) < lim * 1.8)
    return (f * a + bck * c) / np.maximum(a.astype(int) + c, 1) * DEN
gx, gy = grad(1), grad(0); nb = arr['NRM'] * 2 - 1; bad = np.linalg.norm(nb, axis=-1) < .5; nb[bad] = (0, 0, 1)
nn = np.stack([nb[..., 0] / np.maximum(nb[..., 2], .2) - gx, nb[..., 1] / np.maximum(nb[..., 2], .2) - gy, np.ones((RES, RES))], -1); nn /= np.linalg.norm(nn, axis=-1)[..., None]
srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 0, 1) ** (1 / 2.4) - .055)
def full(v, bg):
    a = np.empty((RES, RES, v.shape[1])); a[:] = bg; a[ys, xs] = v; return a
def save(a, name):
    a = a.reshape(RES // 2, 2, RES // 2, 2, -1).mean((1, 3))
    if name == 'normal': v = a * 2 - 1; a = v / np.linalg.norm(v, axis=-1)[..., None] * .5 + .5
    if a.shape[2] == 1: a = np.repeat(a, 3, 2)
    im = bpy.data.images.new('o_' + name, RES // 2, RES // 2, alpha=False); im.colorspace_settings.name = 'Non-Color'
    im.pixels.foreach_set(np.concatenate([np.clip(a, 0, 1), np.ones(a.shape[:2] + (1,))], 2).astype(np.float32).ravel()); im.filepath_raw = f'{OUT}/textures/{SET}_{name}.png'; im.file_format = 'PNG'; im.save()
save(srgb(full(col, C['steel'] * .5)), 'color'); save(nn * .5 + .5, 'normal'); save(full(ro[:, None], .6), 'roughness'); save(full(me_[:, None], 0), 'metalness')
save(full((is_('cloth') & (o['gold'] < .4)).astype(float)[:, None], 0), 'dyemask')

del big, mids, fine, scr, o, H, Q, gx, gy, nb, arr
print('T paint', round(time.time() - T0))
# ---- export
gm = bpy.data.materials.new(SET); gm.use_nodes = True; t = gm.node_tree; bs = t.nodes['Principled BSDF']
def tx(n, cs):
    k = t.nodes.new('ShaderNodeTexImage'); k.image = bpy.data.images.load(f'{OUT}/textures/{SET}_{n}.png'); k.image.colorspace_settings.name = cs; return k.outputs[0]
t.links.new(tx('color', 'sRGB'), bs.inputs['Base Color']); t.links.new(tx('roughness', 'Non-Color'), bs.inputs['Roughness']); t.links.new(tx('metalness', 'Non-Color'), bs.inputs['Metallic'])
nm = t.nodes.new('ShaderNodeNormalMap'); t.links.new(tx('normal', 'Non-Color'), nm.inputs['Color']); t.links.new(nm.outputs[0], bs.inputs['Normal'])
MAN = {}; FIN = {}
for n, ob in OBJ.items():
    q = lib.PIECES[n]; c = Vector(CENT[q.weld]); ob.data.materials.clear(); ob.data.materials.append(gm); ob.data.polygons.foreach_set('material_index', [0] * len(ob.data.polygons)); ob.data.transform(Matrix.Translation(-c)); vs = [(ob, q.weld, n + ('_L' if q.mirror else ''))]
    if q.mirror:
        r = ob.copy(); r.data = ob.data.copy(); bpy.context.collection.objects.link(r); r.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); r.data.flip_normals(); vs.append((r, q.weld.replace('Left', 'Right'), n + '_R'))
    for x, w, nme in vs:
        x.name = x.data.name = nme; FIN[nme] = (x, w); bb = np.array([v.co[:] for v in x.data.vertices]); lo, hi = bb.min(0), bb.max(0); mdl = (lo + hi) / 2
        MAN[nme] = dict(weld=w, tris=TR[n], size=[round(float(v), 4) for v in (hi - lo)[[0, 2, 1]]], offset=[round(float(v), 4) for v in (-mdl[0], mdl[2], mdl[1])], hinge=q.hinge)
json.dump(MAN, open(OUT + '/manifest.json', 'w'), indent=1)
for x in bpy.context.selected_objects: x.select_set(False)
for x, w in FIN.values(): x.select_set(True)
bpy.context.view_layer.objects.active = next(iter(FIN.values()))[0]
bpy.ops.export_scene.gltf(filepath=f'{OUT}/models/{SET}.glb', use_selection=True, export_materials='NONE')
for f in (('models', 'fbx'),):
    sc.unit_settings.scale_length = .01
    bpy.ops.export_scene.fbx(filepath=f'{OUT}/models/{SET}.fbx', use_selection=True, object_types={'MESH'}, axis_forward='Z', axis_up='Y', bake_space_transform=True, use_tspace=True, mesh_smooth_type='FACE', path_mode='STRIP')
    sc.unit_settings.scale_length = 1.

# ---- pictures
def plain(n, c, r):
    m = bpy.data.materials.new(n); m.use_nodes = True; bb = m.node_tree.nodes['Principled BSDF']; bb.inputs['Base Color'].default_value = (*c, 1); bb.inputs['Roughness'].default_value = r; return m
skin = plain('skin', (.62, .36, .22), .7)
old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.dirname(HERE) + '/clothing-3d/src/glb/body_hp.glb'); body = {}
bpy.context.view_layer.update()
for x in [x for x in bpy.data.objects if x not in old]:
    if x.type == 'MESH':
        m2 = x.data.copy(); m2.transform(x.matrix_world); cc = sum((v.co for v in m2.vertices), Vector()) / len(m2.vertices); part = min(CENT, key=lambda k: (Vector(CENT[k]) - cc).length); m2.transform(Matrix.Translation(-Vector(CENT[part]))); m2.materials.clear(); m2.materials.append(skin); body[part] = m2
for x in [x for x in bpy.data.objects if x not in old]: bpy.data.objects.remove(x)
v = np.array([q.co[:] for q in body['Head'].vertices]); print('HEAD', v.min(0) + (0, 0, 4.5), v.max(0) + (0, 0, 4.5))
PIV = {'Torso': (0, 0, 2), 'LeftArm': (1, 0, 3.5), 'RightArm': (-1, 0, 3.5), 'LeftLeg': (.5, 0, 2), 'RightLeg': (-.5, 0, 2), 'Head': (0, 0, 4)}
for x, w in FIN.values(): x.hide_render = True
def char(pos, rz, pose={}):
    root = Matrix.Translation(Vector(pos)) @ Matrix.Rotation(math.radians(rz), 4, 'Z'); PM = {}
    def loc(p):
        pv = Vector(PIV[p]); return Matrix.Translation(pv) @ Euler([math.radians(a) for a in pose.get(p, (0, 0, 0))], 'YXZ').to_matrix().to_4x4() @ Matrix.Translation(-pv)
    for p in CENT: PM[p] = root @ (loc('Torso') if p not in ('LeftLeg', 'RightLeg', 'Torso') else Matrix()) @ loc(p) @ Matrix.Translation(Vector(CENT[p]))
    for p, m in body.items():
        k = bpy.data.objects.new('b', m); k.matrix_world = PM[p]; bpy.context.collection.objects.link(k)
    for n, (x, w) in FIN.items():
        k = bpy.data.objects.new('a', x.data); M = PM[w]; hg = MAN[n]['hinge']
        if hg and n in pose:
            pv = Vector(hg) - Vector(CENT[w]); M = M @ Matrix.Translation(pv) @ Matrix.Rotation(math.radians(pose[n]), 4, 'X') @ Matrix.Translation(-pv)
        k.matrix_world = M; bpy.context.collection.objects.link(k)
w = sc.world; w.use_nodes = True; t = w.node_tree; bg = t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground'); wo = t.nodes.get('World Output') or t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.outputs[0], wo.inputs[0])
env = t.nodes.new('ShaderNodeTexEnvironment'); hd = os.path.join(bpy.utils.resource_path('LOCAL'), 'datafiles', 'studiolights', 'world'); print('HDRI', os.listdir(hd)); env.image = bpy.data.images.load(os.path.join(hd, 'courtyard.exr')); lp = t.nodes.new('ShaderNodeLightPath'); mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; t.links.new(lp.outputs[0], mx.inputs[0]); t.links.new(env.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.10, .12, .14, 1); t.links.new(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .55
me = bpy.data.meshes.new('fl'); me.from_pydata([(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [], [(0, 1, 2, 3)]); me.materials.append(plain('fl', (.055, .06, .055), .9)); fl = bpy.data.objects.new('fl', me); fl.location.z = -.02; bpy.context.collection.objects.link(fl)
def sun(rot, e, a, c=(1, 1, 1)):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = a; l.color = c; k = bpy.data.objects.new('s', l); k.rotation_euler = [math.radians(q) for q in rot]; bpy.context.collection.objects.link(k)
sun((48, 0, -35), 2.6, .06, (1, .95, .88)); sun((60, 0, 150), 1.3, .3, (.75, .86, 1))
run = {'LeftArm': (38, 0, 0), 'RightArm': (-38, 0, 0), 'LeftLeg': (-35, 0, 0), 'RightLeg': (35, 0, 0), **S.RUN}
char((-5.4, 0, 0), 28); char((0, 0, 0), 152); char((5.4, 0, 0), 62, run)
sc.render.film_transparent = False; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = 0.
sc.cycles.samples = 40; sc.cycles.use_denoising = True
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); sc.camera = co
def shot(name, loc, at, lens, res):
    co.location = loc; co.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = lens
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 92; sc.render.filepath = f'{OUT}/renders/{name}.jpg'; bpy.ops.render.render(write_still=True)
shot('sheet', (0, -24, 5.0), (0, 0, 2.62), 56, (1900, 860))
shot('close', (-5.6, -9, 5.0), (-5.4, 0, 3.7), 85, (1000, 1000))
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/{SET}.blend')
print('DONE', SET, 'seconds', round(time.time() - T0))
