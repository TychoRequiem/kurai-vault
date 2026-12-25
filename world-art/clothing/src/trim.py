# KuraiClothing 2026-12-23. Fewer triangles for the parts of the heaviest looks; same shape, same maps, normals taken from the full part.
import bpy, json, sys
D = r'C:\Users\matvo\Documents\Claude Game\world-art\clothing\models'
WANT = {'v': {'Vest': 2280}, 'c': {'Sleeve': 520, 'Trouser': 450}, 'g': {'ArmGuard': 620}, 'f': {'Boots': 1000, 'Headband': 700}, 'l': {'ShinTape': 950, 'Sandal': 790}}
out, keep = {}, []
bpy.ops.wm.read_factory_settings(use_empty=True)
for s, parts in WANT.items():
    bpy.ops.import_scene.gltf(filepath=f'{D}\\hq_{s}.glb')
    new = [o for o in bpy.context.selected_objects if o.type == 'MESH']
    for o in new:
        if o.name not in parts:
            bpy.data.objects.remove(o); continue
        bpy.ops.object.select_all(action='DESELECT')
        full = o.copy(); full.data = o.data.copy(); full.name = o.name + '_full'
        bpy.context.collection.objects.link(full)
        full.matrix_world = o.matrix_world
        o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.mesh.remove_doubles(threshold=1e-5); bpy.ops.object.mode_set(mode='OBJECT')
        n = len(o.data.polygons)
        m = o.modifiers.new('d', 'DECIMATE'); m.ratio = parts[o.name] / n; m.use_collapse_triangulate = True
        t = o.modifiers.new('n', 'DATA_TRANSFER'); t.object = full; t.use_loop_data = True
        t.data_types_loops = {'CUSTOM_NORMAL'}; t.loop_mapping = 'POLYINTERP_NEAREST'
        a0 = [min(v.co[i] for v in full.data.vertices) for i in range(3)] + [max(v.co[i] for v in full.data.vertices) for i in range(3)]
        bpy.ops.object.modifier_apply(modifier='d'); bpy.ops.object.modifier_apply(modifier='n')
        a1 = [min(v.co[i] for v in o.data.vertices) for i in range(3)] + [max(v.co[i] for v in o.data.vertices) for i in range(3)]
        out[o.name] = {'from': n, 'tris': len(o.data.polygons), 'boxdiff': round(max(abs(x - y) for x, y in zip(a0, a1)), 4),
                       'center': [round((a1[0] + a1[3]) / 2, 5), round((a1[2] + a1[5]) / 2, 5), round(-(a1[1] + a1[4]) / 2, 5)]}
        bpy.data.objects.remove(full); keep.append(o)
bpy.ops.object.select_all(action='DESELECT')
for o in keep: o.select_set(True)
for m in list(bpy.data.materials): m.use_nodes = True
bpy.ops.export_scene.gltf(filepath=f'{D}\\hq_trim.glb', export_format='GLB', use_selection=True, export_materials='NONE')
json.dump(out, open(f'{D}\\trim_parts.json', 'w'), indent=1)
print(json.dumps(out))
