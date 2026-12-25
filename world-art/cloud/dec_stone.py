"""dec_stone.py -- <out> <prefix=ratio,...>: lighter rock walls of Stone Village (reads stone/exp/rocks0-2.glb, writes cloud/exp/<out>)"""
import bpy, bmesh, sys, math, os
W = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[sys.argv.index('--') + 1:]
R = dict((p.split('=')[0], float(p.split('=')[1])) for p in a[1].split(','))
bpy.ops.wm.read_factory_settings(use_empty=True)
for f in ('rocks0', 'rocks1', 'rocks2'):
    bpy.ops.import_scene.gltf(filepath=f'{W}/../stone/exp/{f}.glb')
    for o in [o for o in bpy.data.objects if not (o.type == 'MESH' and o.name.split('_')[0] in R and o.name.endswith('__bed'))]: bpy.data.objects.remove(o)
    bpy.data.orphans_purge(do_recursive=True)
keep = list(bpy.data.objects); s0 = s1 = 0
for o in keep:
    me = o.data; bpy.context.view_layer.objects.active = o; [q.select_set(q == o) for q in keep]
    bpy.ops.mesh.customdata_custom_splitnormals_clear()
    b = bmesh.new(); b.from_mesh(me); n0 = len(b.faces); bmesh.ops.remove_doubles(b, verts=b.verts, dist=.002); b.to_mesh(me); b.free(); d0 = o.dimensions.copy()
    d = o.modifiers.new('d', 'DECIMATE'); d.ratio = R[o.name.split('_')[0]]; d.use_collapse_triangulate = True; bpy.ops.object.modifier_apply(modifier='d')
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38)); n1 = len(o.data.polygons); s0 += n0; s1 += n1
    print('TRI', o.name, n0, '->', n1, 'dim', [round(o.dimensions[i] / d0[i], 3) for i in range(3)])
print('TRI total', s0, '->', s1)
[q.select_set(True) for q in keep]
bpy.ops.export_scene.gltf(filepath=f'{W}/exp/{a[0]}', use_selection=True, export_image_format='NONE', export_yup=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False); print('EXPORT done', len(keep))
