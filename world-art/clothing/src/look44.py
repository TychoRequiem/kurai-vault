"""Blender 5.3: R6 figure in the new clothes. blender -b --python look.py -- <out.jpg> <json>
json: {sets:[d1], tag:[leaf1], shirt, pants, shirt_tint, pants_tint, skin, tint:{part:#hex}, hide:[...], views:[[yaw,pitch,pose]], size:[w,h], span, center}
poses: stand, arms, step"""
import warnings; warnings.filterwarnings('ignore')
import bpy, sys, json, math, os
from mathutils import Matrix, Vector
import numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; out = a[0]; J = json.load(open(a[1])); R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
lin = lambda h: [((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i + 2], 16) > 10 else int(h[i:i + 2], 16) / 255 / 12.92 for i in (1, 3, 5)]
C = lambda v: (-v[0], v[2], v[1]) if False else (v[0], -v[2], v[1])                       # Roblox -> Blender: y up to z up, front (-z) to +y
def img(p, data=False):
    i = bpy.data.images.load(p, check_existing=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; i.alpha_mode = 'CHANNEL_PACKED'; return i
def mat(name, color, tint, normal=None, rough=None, metal=None, skin=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']; t = n.new('ShaderNodeTexImage'); t.image = img(color)
    def mix(kind, f, x, y):
        q = n.new('ShaderNodeMix'); q.data_type = 'RGBA'; q.blend_type = kind; q.clamp_factor = True
        for s, v in ((q.inputs[0], f), (q.inputs[6], x), (q.inputs[7], y)):
            if hasattr(v, 'links'): l.new(v, s)
            else: s.default_value = v
        return q.outputs[2]
    tn = (*lin(tint), 1)
    if skin: c = mix('MIX', t.outputs['Alpha'], (*lin(skin), 1), mix('MULTIPLY', 1., t.outputs['Color'], tn))
    else: c = mix('MULTIPLY', t.outputs['Alpha'], t.outputs['Color'], tn)
    l.new(c, b.inputs['Base Color']); b.inputs['Roughness'].default_value = .8
    if normal: q = n.new('ShaderNodeTexImage'); q.image = img(normal, True); w = n.new('ShaderNodeNormalMap'); l.new(q.outputs['Color'], w.inputs['Color']); l.new(w.outputs['Normal'], b.inputs['Normal'])
    for p, s in ((rough, 'Roughness'), (metal, 'Metallic')):
        if p: q = n.new('ShaderNodeTexImage'); q.image = img(p, True); l.new(q.outputs['Color'], b.inputs[s])
    m.use_backface_culling = True; return m
POS = {'Torso': (0, 0, 0), 'Head': (0, 1.5, 0), 'Left Arm': (-1.5, 0, 0), 'Right Arm': (1.5, 0, 0), 'Left Leg': (-.5, -2, 0), 'Right Leg': (.5, -2, 0)}; SIZE = {'Torso': (2, 2, 1)}
PIV = {'Left Arm': (-1.5, .5, 0), 'Right Arm': (1.5, .5, 0), 'Left Leg': (-.5, -1, 0), 'Right Leg': (.5, -1, 0)}
E = {k: bpy.data.objects.new(k, None) for k in POS}; [sc.collection.objects.link(e) for e in E.values()]
TR = dict(R=(165, 74, 64, 128), F=(231, 74, 128, 128), L=(361, 74, 64, 128), B=(427, 74, 128, 128)); RA, LA = dict(L=19, B=85, R=151, F=217), dict(F=308, L=374, B=440, R=506)
def box(limb, m):
    w, h, d = (np.array(SIZE.get(limb, (1, 2, 1))) / 2); V = {'F': [(w, h, -d), (-w, h, -d), (-w, -h, -d), (w, -h, -d)], 'B': [(-w, h, d), (w, h, d), (w, -h, d), (-w, -h, d)], 'R': [(w, h, d), (w, h, -d), (w, -h, -d), (w, -h, d)], 'L': [(-w, h, -d), (-w, h, d), (-w, -h, d), (-w, -h, -d)], 'U': [(w, h, d), (-w, h, d), (-w, h, -d), (w, h, -d)], 'D': [(w, -h, -d), (-w, -h, -d), (-w, -h, d), (w, -h, d)]}
    r = TR if limb == 'Torso' else {f: (x, 355, 64, 128) for f, x in (RA if 'Right' in limb else LA).items()}; vs, fs, uv = [], [], []
    for f, c in V.items(): x, y, W, H = r.get(f, (3, 3, 2, 2)); fs.append([len(vs) + i for i in range(4)]); vs += [C(q) for q in c]; uv += [(x / 585, 1 - y / 559), ((x + W) / 585, 1 - y / 559), ((x + W) / 585, 1 - (y + H) / 559), (x / 585, 1 - (y + H) / 559)]
    me = bpy.data.meshes.new(limb); me.from_pydata(vs, [], fs); u = me.uv_layers.new(); [setattr(u.data[i], 'uv', uv[i]) for i in range(len(uv))]; me.materials.append(m); me.update(); o = bpy.data.objects.new('body ' + limb, me); sc.collection.objects.link(o); o.parent = E[limb]
    for p in me.polygons:
        if (p.normal @ p.center if False else p.normal.dot(p.center)) < 0: p.flip()
T = R + '/templates/'; sh, pa = (mat(k, T + J[k], J[k + '_tint'], skin=J['skin']) for k in ('shirt', 'pants'))
for l_ in POS:
    if l_ != 'Head': box(l_, sh if 'Arm' in l_ or l_ == 'Torso' else pa)
if J.get('torso_pants', True):                                                       # trousers show on the torso where the shirt is clear
    m = sh; n, l = m.node_tree.nodes, m.node_tree.links; tp = mat('torso', T + J['shirt'], J['shirt_tint'], skin=J['skin']); nn, ll = tp.node_tree.nodes, tp.node_tree.links; t2 = nn.new('ShaderNodeTexImage'); t2.image = img(T + J['pants'])
    mx = [q for q in nn if q.type == 'MIX' and q.blend_type == 'MIX'][0]; ml = nn.new('ShaderNodeMix'); ml.data_type = 'RGBA'; ml.blend_type = 'MULTIPLY'; ml.inputs[0].default_value = 1; ll.new(t2.outputs['Color'], ml.inputs[6]); ml.inputs[7].default_value = (*lin(J['pants_tint']), 1); q = nn.new('ShaderNodeMix'); q.data_type = 'RGBA'; ll.new(t2.outputs['Alpha'], q.inputs[0]); q.inputs[6].default_value = (*lin(J['skin']), 1); ll.new(ml.outputs[2], q.inputs[7]); ll.new(q.outputs[2], mx.inputs[6]); bpy.data.objects['body Torso'].data.materials[0] = tp
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=.6, depth=1.2); hd = bpy.context.object; hd.modifiers.new('b', 'BEVEL').width = .22; hd.modifiers['b'].segments = 5; hd.parent = E['Head']; hd.location = (0, 0, J.get('heady', .1)); ms = bpy.data.materials.new('skin'); ms.use_nodes = True; ms.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin(J['skin']), 1); hd.data.materials.append(ms); [setattr(p, 'use_smooth', True) for p in hd.data.polygons]
tris = {}
E['Leg'] = E['Right Leg']; E['Arm'] = E['Right Arm']
for s, tag in zip(J['sets'], J['tag']):
    info = json.load(open(f'{R}/models/{tag}_parts.json')); old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{R}/models/hq_{s}.glb'); f = f'{R}/models/hq_{s}_'
    for o in [o for o in bpy.data.objects if o not in old and o.type == 'MESH']:
        n = o.name.split('.')[0]
        if n in J.get('hide', []) or n not in info: bpy.data.objects.remove(o); continue
        col = J['tint'].get(n) or J['tint'].get(n[:-1], '#ffffff'); col = J['skin'] if col == 'skin' else col; g = lambda k: f + k + ('_1k' if J.get('small', 1) else '') + '.png'; o.data.materials.clear(); o.data.materials.append(mat(n, g('color' if J.get('raw') else 'color_game') if True else '', col, g('normal'), g('rough'), g('metal'))); c = info[n]['center']; tris[n] = info[n]['tris']
        o.parent = None; o.rotation_mode = 'XYZ'; o.matrix_world = Matrix.Translation(C(c)); o.parent = E[info[n]['limb']]; o.matrix_parent_inverse = Matrix()
print('TRIS', sum(tris.values()), tris)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*J.get('bg', (.56, .55, .54)), 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
def sun(rot, e, ang=.3): d = bpy.data.lights.new('s', 'SUN'); d.energy = e; d.angle = ang; o = bpy.data.objects.new('s', d); sc.collection.objects.link(o); o.rotation_euler = [math.radians(q) for q in rot]; o.parent = rig; return o
rig = bpy.data.objects.new('rig', None); sc.collection.objects.link(rig); sun((50, 0, 25), 2.6); sun((60, 0, -60), .8)
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); co.parent = rig; sc.camera = co; cam.type = 'ORTHO'; cam.ortho_scale = J.get('span', 6.6); co.location = (0, -20, 0); co.rotation_euler = (math.pi / 2, 0, 0)
sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [i.identifier for i in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'; sc.eevee.taa_render_samples = 24; sc.view_settings.view_transform = 'Standard'
W, H = J.get('size', (420, 760)); sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.image_settings.file_format = 'PNG'
def pose(k):
    A = {'stand': {}, 'arms': {'Right Arm': ('y', -150), 'Left Arm': ('y', 150)}, 'fwd': {'Right Arm': ('x', 95), 'Left Arm': ('x', 95)}, 'step2': {'Right Leg': ('x', -42), 'Left Leg': ('x', 42), 'Right Arm': ('x', 40), 'Left Arm': ('x', -40)}, 'step': {'Right Leg': ('x', 42), 'Left Leg': ('x', -42), 'Right Arm': ('x', -40), 'Left Arm': ('x', 40)}}[k]
    for n, e in [q for q in E.items() if q[0] in POS]:
        M = Matrix.Translation(C(POS[n]))
        if n in A: ax, d = A[n]; p = Matrix.Translation(C(PIV[n])); M = p @ Matrix.Rotation(math.radians(d), 4, ax.upper()) @ p.inverted() @ M
        e.matrix_world = M
files = []
for i, (yaw, pitch, ps, *cs) in enumerate(J['views']):
    pose(ps); c = cs[0] if cs else J.get('center', (0, -.6, 0)); cam.ortho_scale = cs[1] if len(cs) > 1 else J.get('span', 6.6); rig.matrix_world = Matrix.Translation(C(c)) @ Matrix.Rotation(math.radians(180 + yaw), 4, 'Z') @ Matrix.Rotation(math.radians(-pitch), 4, 'X'); sc.render.filepath = f'{out}_{i}.png'; bpy.ops.render.render(write_still=True); files.append(sc.render.filepath)
A = [bpy.data.images.load(f) for f in files]; P_ = []
for i in A: q = np.empty(W * H * 4, 'f4'); i.pixels.foreach_get(q); P_.append(q.reshape(H, W, 4))
cols = J.get('cols', len(P_)); rows = [np.concatenate(P_[i:i + cols] + [np.ones((H, W, 4), 'f4') * .5] * (cols - len(P_[i:i + cols])), 1) for i in range(0, len(P_), cols)][::-1]; q = np.concatenate(rows, 0); o = bpy.data.images.new('o', q.shape[1], q.shape[0]); o.pixels.foreach_set(q.ravel()); o.filepath_raw = out; o.file_format = 'JPEG'; o.save(); [os.remove(f) for f in files]; print('DONE', out)

