"""look_mau.py (copy of look_sau.py): an accessory worn on a Mist outfit. Runs the look script of that outfit unchanged and only adds things to look44.py while it is read.
json: "base": look_<..>.json, "script": look script of that outfit, "wear": [extra parts], "wtint": {}, "off": [parts of the outfit to hide], "xsets": {set: parts file}, "hair": name in world-art/hair/models, "hairc": colour, "tip": degrees the head tips back in a sprint, "gear": [[file in world-art/accessories/models, part, dye]] for the older accessories, rest as look files (views, size, cols, span)"""
import os, sys, json, io, builtins, tempfile
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); a = sys.argv.index('--') + 2; N = json.load(open(sys.argv[a])); J0 = json.load(open(f'{H}/{N["base"]}'))
xs = N.get('xsets', {'mist_acc_upper': 'mist_acc_upper'}); J0['sets'] += list(xs); J0['tag'] += list(xs.values()); k = lambda n: n[:-1] if n[-1] in 'RL' else n
J0['hide'] = J0.get('hide', []) + N.get('off', []) + [n for t in xs.values() for n in json.load(open(f'{W}/models/{t}_parts.json')) if n not in N['wear'] and k(n) not in N['wear']]
if 'use' in J0: J0['use'] += N['wear']
J0['tint'].update(N.get('wtint', {})); J0['neck'] = N.get('neck', 0)
for q in ('views', 'size', 'cols', 'span', 'center', 'skin', 'hair', 'hairc', 'tip', 'cloth', 'gear', 'game'):
    if q in N: J0[q] = N[q]
f = tempfile.mktemp('.json'); json.dump(J0, open(f, 'w')); sys.argv[a] = f
ADD = '''PIV['Head'] = (0, 1, 0); ANG['sprint']['Head'] = (J.get('tip', 20), 0); ANG['raise'] = {'Right Arm': (0, 150), 'Left Arm': (165, -4)}; ANG['tip'] = {'Head': (J.get('tip', 20), 0)}; ANG['out'] = {'Right Arm': (0, 88), 'Left Arm': (90, 0)}
for o in bpy.data.objects:
    if o.name.split('.')[0] == 'Headband': o.location.z += .40
if J.get('hair'):
    Z = np.load(os.path.join(R, '..', 'hair', 'models', J['hair'] + '.npz')); me = bpy.data.meshes.new('hair'); me.from_pydata([C(v) for v in Z['v'].tolist()], [], Z['f'].tolist()); m = bpy.data.materials.new('hair'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*lin(J.get('hairc', '#2b2024')), 1); b.inputs['Roughness'].default_value = .75; me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new('hair', me); sc.collection.objects.link(o); o.parent = E['Head']
for f_, n_, col_ in J.get('gear', []):
    old = set(bpy.data.objects); q_ = os.path.join(R, '..', 'accessories', 'models', f_); inf = json.load(open(q_ + '.json'))[n_]; bpy.ops.import_scene.gltf(filepath=q_ + '.glb')
    for o in [o for o in bpy.data.objects if o not in old]:
        if o.type != 'MESH' or o.name.split('.')[0] != n_: bpy.data.objects.remove(o); continue
        o.data.materials.clear(); o.data.materials.append(mat(n_, q_ + '_color.png', col_, q_ + '_normal.png', q_ + '_rough.png', q_ + '_metal.png')); o.parent = None; o.rotation_mode = 'XYZ'; o.matrix_world = Matrix.Translation(C(inf['center'])); o.parent = E[inf['limb']]; o.matrix_parent_inverse = Matrix()
files = []
'''
_open = builtins.open
def opened(p, *x, **y):
    if str(p).endswith('look44.py'): t = _open(p, *x, **y).read(); assert t.count('files = []\n') == 1; return io.StringIO(t.replace('files = []\n', ADD).replace('def img(p, data=False):\n', 'def img(p, data=False):\n    p = p if os.path.exists(p) else p.replace("_1k", "")\n'))
    return _open(p, *x, **y)
builtins.open = opened; __file__ = f'{H}/{N["script"]}'; exec(compile(_open(__file__, encoding='utf-8-sig').read(), __file__, 'exec'))
