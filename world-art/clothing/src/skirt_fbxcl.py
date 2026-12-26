"""blender -b --python skirt_fbxcl.py : the two trouser legs of Cloud 26 and 30, hq_cloudshared_<part>.glb -> .fbx (Roblox describes FBX for meshes with bones), then both files are loaded again and compared with cloudshared_bones.json"""
import bpy, json, os, numpy as np
from mathutils import Matrix
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/models/'; D = json.load(open(R + 'cloudshared_bones.json')); RX = Matrix(((1, 0, 0), (0, 0, 1), (0, -1, 0)))          # Blender -> Roblox axes
def clear(): bpy.ops.wm.read_factory_settings(use_empty=True)
def check(d, what):
    bpy.context.view_layer.update(); a = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]; m = [o for o in bpy.data.objects if o.type == 'MESH' and o.vertex_groups][0]; e = t = 0; miss = []
    for b in d['bones']:
        q = a.data.bones.get(b['name'])
        if not q: miss.append(b['name']); continue
        w = a.matrix_world @ q.matrix_local; p = RX @ w.translation; e = max(e, max(abs(p[i] - b['part'][i]) for i in range(3))); r = (RX @ w.to_3x3().normalized()); t = max(t, max(abs(r[i][j] - (i == j)) for i in range(3) for j in range(3))); assert (q.parent.name if q.parent else None) == b['parent'] or b['parent'] is None, b['name']
    n = [[g.weight for g in v.groups if g.weight > 1e-4] for v in m.data.vertices]; V = np.array([RX @ (m.matrix_world @ v.co) for v in m.data.vertices]); used = {m.vertex_groups[g.group].name for v in m.data.vertices for g in v.groups if g.weight > 1e-4}
    print('CHECK', what, d['part'], 'bones', len(a.data.bones), 'missing', miss, '| largest place error %.5f, turn error %.5f' % (e, t), '| most bones per point', max(map(len, n)), 'weight sum %.4f..%.4f' % (min(map(sum, n)), max(map(sum, n))), 'without weight', sum(not k for k in n), 'root used', any('root' in u for u in used), '| size', [round(float(k), 3) for k in V.max(0) - V.min(0)], 'wanted', [round(k, 3) for k in d['size']])
for d, k in [(q, q['part'].lower()) for q in D]:
    clear(); bpy.ops.import_scene.gltf(filepath=R + f'hq_cloudshared_{k}.glb', bone_heuristic='BLENDER'); check(d, 'glb'); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'MESH' and not o.vertex_groups]
    for b in [o for o in bpy.data.objects if o.type == 'ARMATURE'][0].pose.bones: b.custom_shape = None
    bpy.ops.export_scene.fbx(filepath=R + f'hq_cloudshared_{k}.fbx', object_types={'ARMATURE', 'MESH'}, add_leaf_bones=False, bake_anim=False, apply_scale_options='FBX_SCALE_UNITS', mesh_smooth_type='OFF', axis_forward='-Z', axis_up='Y', path_mode='STRIP')
    clear(); bpy.ops.import_scene.fbx(filepath=R + f'hq_cloudshared_{k}.fbx', ignore_leaf_bones=False, automatic_bone_orientation=False); check(d, 'fbx')
print('DONE')

