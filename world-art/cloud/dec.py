"""dec.py -- <in.glb> <out.glb> <ratio> <name,name>: lighter copies of named meshes (same names, uv, vertex colour)"""
import bpy, bmesh, sys, math, os
W = os.path.dirname(os.path.abspath(__file__)) + '/exp/'
a = sys.argv[sys.argv.index('--') + 1:]; R = float(a[2]); N = a[3].split(',')
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=W + a[0])
keep = [o for o in bpy.data.objects if o.type == 'MESH' and o.name in N]
for o in [o for o in bpy.data.objects if o not in keep]: bpy.data.objects.remove(o)
for o in keep:
    me = o.data; bpy.context.view_layer.objects.active = o; [q.select_set(q == o) for q in keep]
    try: bpy.ops.mesh.customdata_custom_splitnormals_clear()
    except Exception as e: print('CHECK clear', e)
    b = bmesh.new(); b.from_mesh(me); n0 = len(b.faces); bmesh.ops.remove_doubles(b, verts=b.verts, dist=.002); op0 = sum(1 for e in b.edges if e.is_boundary); b.to_mesh(me); b.free()
    d = o.modifiers.new('d', 'DECIMATE'); d.ratio = R; d.use_collapse_triangulate = True; bpy.ops.object.modifier_apply(modifier='d')
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))
    b = bmesh.new(); b.from_mesh(me); print('TRI', o.name, n0, '->', len(b.faces), 'open edges', op0, '->', sum(1 for e in b.edges if e.is_boundary), 'colours', [c.name for c in me.color_attributes], 'dim', [round(v, 2) for v in o.dimensions]); b.free()
[q.select_set(True) for q in keep]
bpy.ops.export_scene.gltf(filepath=W + a[1], use_selection=True, export_image_format='NONE', export_yup=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False); print('EXPORT done', len(keep))

