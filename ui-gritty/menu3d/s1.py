import bpy,numpy as np,math
from mathutils import Matrix
O=r'C:\Users\matvo\Documents\Claude Game\ui-gritty';bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=O+r'\work\glb\tplate.glb');bpy.context.view_layer.update()
riv=[]
for o in bpy.data.objects:
    if o.type=='MESH' and o.name.startswith('rivet'):riv.append(np.mean([(o.matrix_world@v.co)[:] for v in o.data.vertices],0))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=O+r'\menu3d\menu_plate.fbx');bpy.context.view_layer.update()
o=[q for q in bpy.data.objects if q.type=='MESH'][0]
inv=(Matrix.Translation((0,.35,1.22))@Matrix.Rotation(math.radians(3.2),4,'Y')@Matrix.Rotation(math.radians(66),4,'X')).inverted()
v=np.array([(inv@(o.matrix_world@q.co))[:] for q in o.data.vertices]);o.data.calc_loop_triangles();f=np.array([t.vertices[:] for t in o.data.loop_triangles])
np.savez(O+r'\menu3d\plate_local.npz',v=v,f=f,riv=np.array(riv));print('PL',v.min(0),v.max(0),len(f),np.round(riv,3).tolist())
