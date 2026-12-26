"""look_stau.py (copy of look_mau.py): an accessory worn on a Stone outfit; "own" = [glb, parts file, map, part, dye]; "neckband": size of the headband at the neck, 0 = forehead. Runs the look script of that outfit unchanged and only adds things to look44.py while it is read.
json: "base": look_<..>.json, "script": look script of that outfit, "wear": [extra parts], "wtint": {}, "off": [parts of the outfit to hide], "xsets": {set: parts file}, "hair": name in world-art/hair/models, "hairc": colour, "own": [[glb, sheet, part, dye]] for one part with its own glb, "face": picture on the head, "tip": degrees the head tips back in a sprint, "gear": [[file in world-art/accessories/models, part, dye]] for the older accessories, rest as look files (views, size, cols, span)"""
import os, sys, json, io, builtins, tempfile
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); a = sys.argv.index('--') + 2; N = json.load(open(sys.argv[a])); J0 = json.load(open(f'{H}/{N["base"]}'))
xs = N.get('xsets', {'stone_acc_upper': 'stone_acc_upper'}); J0['sets'] += list(xs); J0['tag'] += list(xs.values()); k = lambda n: n[:-1] if n[-1] in 'RL' else n
J0['hide'] = J0.get('hide', []) + N.get('off', []) + [n for t in xs.values() for n in json.load(open(f'{W}/models/{t}_parts.json')) if n not in N['wear'] and k(n) not in N['wear']]
if 'use' in J0: J0['use'] += N['wear']
J0['tint'].update(N.get('wtint', {})); J0['neck'] = N.get('neck', 0)
for q in ('views', 'size', 'cols', 'span', 'center', 'skin', 'hair', 'hairc', 'tip', 'cloth', 'gear', 'game', 'face', 'own', 'neckband'):
    if q in N: J0[q] = N[q]
f = tempfile.mktemp('.json'); json.dump(J0, open(f, 'w')); sys.argv[a] = f
ADD = '''PIV['Head'] = (0, 1, 0); ANG['sprint']['Head'] = (J.get('tip', 20), 0); ANG['raise'] = {'Right Arm': (0, 150), 'Left Arm': (165, -4)}; ANG['tip'] = {'Head': (J.get('tip', 20), 0)}; ANG['out'] = {'Right Arm': (0, 88), 'Left Arm': (90, 0)}
for o in bpy.data.objects:
    if o.name.split('.')[0] == 'Headband': k_ = J.get('neckband', 0); o.scale = (k_, k_, 1) if k_ else (1, 1, 1); o.location.z += .40 * (not k_)
if J.get('hair'):
    Z = np.load(os.path.join(R, '..', 'hair', 'models', J['hair'] + '.npz')); me = bpy.data.meshes.new('hair'); me.from_pydata([C(v) for v in Z['v'].tolist()], [], Z['f'].tolist()); m = bpy.data.materials.new('hair'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*lin(J.get('hairc', '#2b2024')), 1); b.inputs['Roughness'].default_value = .75; me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new('hair', me); sc.collection.objects.link(o); o.parent = E['Head']
if J.get('face'):          # picture of a face of the game on the front of the head: x a little compressed, y over the full height of 1.2
    xs = [-.52 + 1.04 * i / 24 for i in range(25)]; ys = [.36 - .74 * i / 8 for i in range(9)]; me = bpy.data.meshes.new('face'); me.from_pydata([C((x, y, -math.sqrt(.6035 ** 2 - x * x))) for y in ys for x in xs], [], [(j * 25 + i, (j + 1) * 25 + i, (j + 1) * 25 + i + 1, j * 25 + i + 1) for j in range(8) for i in range(24)]); uv = me.uv_layers.new()
    for l_ in me.loops: v = me.vertices[l_.vertex_index].co; uv.data[l_.index].uv = (.5 - v.x / 1.10, .5 + v.z / 1.2)
    m = bpy.data.materials.new('face'); m.use_nodes = True; q = m.node_tree.nodes.new('ShaderNodeTexImage'); q.image = img(J['face']); m.node_tree.links.new(q.outputs['Color'], m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new('face', me); sc.collection.objects.link(o); o.parent = E['Head']
M_ = os.path.join(R, 'models', 'hq_'); X_ = os.path.join(R, '..', 'accessories', 'models', '')
for glb_, inf_, map_, end_, n_, col_ in [(X_ + f + '.glb', X_ + f + '.json', X_ + f + '_', '', n, c) for f, n, c in J.get('gear', [])] + [(M_ + g_ + '.glb', os.path.join(R, 'models', p_ + '_parts.json'), M_ + m_ + '_', '_1k', n, c) for g_, p_, m_, n, c in J.get('own', [])]:
    old = set(bpy.data.objects); inf = json.load(open(inf_))[n_]; bpy.ops.import_scene.gltf(filepath=glb_); g = lambda q: map_ + q + end_ + '.png'
    for o in [o for o in bpy.data.objects if o not in old]:
        if o.type != 'MESH' or o.name.split('.')[0] != n_: bpy.data.objects.remove(o); continue
        o.data.materials.clear(); o.data.materials.append(mat(n_, g('color_game' if end_ else 'color'), col_, g('normal'), g('rough'), g('metal'))); o.parent = None; o.rotation_mode = 'XYZ'; o.matrix_world = Matrix.Translation(C(inf['center'])); o.parent = E[inf['limb']]; o.matrix_parent_inverse = Matrix()
files = []
'''
_open = builtins.open
def opened(p, *x, **y):
    if str(p).endswith('look_4344.py'): t = _open(p, *x, **y).read(); assert t.count('{ps}|{n}|') == 2; return io.StringIO(t.replace('{ps}|{n}|', '{ps if ps != "raise" else "stand"}|{n}|'))          # panels have no pose of their own for raised arms
    if str(p).endswith('look44.py'): t = _open(p, *x, **y).read(); assert t.count('files = []\n') == 1; return io.StringIO(t.replace('files = []\n', ADD).replace('def img(p, data=False):\n', 'def img(p, data=False):\n    p = p if os.path.exists(p) else p.replace("_1k", "")\n'))
    return _open(p, *x, **y)
builtins.open = opened; __file__ = f'{H}/{N["script"]}'; exec(compile(_open(__file__, encoding='utf-8-sig').read(), __file__, 'exec'))
