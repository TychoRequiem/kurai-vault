"""academy wing timber without the porch brace whose foot stuck through the round wall into the class room (backlog 26)."""
import bpy,os,bmesh
D=os.path.dirname(os.path.abspath(__file__)); L=os.path.dirname(D); bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=L+'/hallkit.glb'); o=bpy.data.objects['academy2w__timber']
for x in list(bpy.data.objects):
    if x is not o: bpy.data.objects.remove(x)
me=o.data; n0=len(me.polygons)
kill=[v.index for v in me.vertices if 18.25<v.co.x<18.75 and -11.62<v.co.y<-7.98 and 10.40<v.co.z<12.70]
ks=set(kill); part=[p for p in me.polygons if all(v in ks for v in p.vertices)]; mixed=[p for p in me.polygons if any(v in ks for v in p.vertices) and not all(v in ks for v in p.vertices)]
print('faces',n0,'kill',len(part),'mixed',len(mixed)); assert len(part)==44 and not mixed
bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in kill],context='VERTS'); bm.to_mesh(me); bm.free()
v=[x.co for x in me.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; print('POS',(lo[0]+hi[0])/2,(lo[2]+hi[2])/2,-(lo[1]+hi[1])/2,hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1],'normals',me.has_custom_normals,'uv',len(me.uv_layers),'col',len(me.color_attributes))
o.select_set(True); bpy.ops.export_scene.gltf(filepath=D+'/academywing.glb',use_selection=True,export_image_format='NONE',export_materials='NONE'); print('DONE')
