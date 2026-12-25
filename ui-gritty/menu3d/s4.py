import bpy,numpy as np,math
from mathutils import Matrix,Vector
M=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\menu3d';bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;d=np.load(M+r'\scene.npz');F=float(d['F']);obs=[]
for k in('ground','cloth','plate'):
    c,f,u=d[k+'_v'],d[k+'_f'],d[k+'_u'];b=np.stack([-c[:,0],-c[:,2],-c[:,1]],1);me=bpy.data.meshes.new('menu_'+k);me.from_pydata(b.tolist(),[],f.tolist());l=me.uv_layers.new(name='UVMap');li=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);l.data.foreach_set('uv',np.stack([u[:,0],1-u[:,1]],1)[li].astype(np.float32).ravel());me.shade_smooth()
    o=bpy.data.objects.new('menu_'+k,me);sc.collection.objects.link(o);obs.append(o);n=np.array([p.normal[:] for p in me.polygons]);ct=np.array([p.center[:] for p in me.polygons]);print('OUT',k,len(f),'facing',float(((n*ct).sum(1)<0).mean().round(2)))
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    bpy.ops.export_scene.fbx(filepath=M+f'\\scene_{k}.fbx',use_selection=True,object_types={'MESH'},bake_space_transform=True,axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_ALL',mesh_smooth_type='FACE',add_leaf_bones=False,path_mode='STRIP')
    m=bpy.data.materials.new(k);m.use_nodes=True;t=m.node_tree;t.nodes.clear();i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(M+f'\\tex_{k}.png');e=t.nodes.new('ShaderNodeEmission');q=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(i.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],q.inputs[0]);me.materials.append(m)
sc.render.engine='CYCLES';sc.cycles.samples=4;sc.view_settings.view_transform='Standard';sc.render.resolution_x,sc.render.resolution_y=960,540
cam=bpy.data.cameras.new('c');cam.sensor_width=36;cam.lens=F/1920*36*1.05;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;T=Vector((0,-12.1,-.35))
for j,(yw,pt) in enumerate(((0,0),)):
    b=Matrix(((-1,0,0,0),(0,0,1,0),(0,1,0,0),(0,0,0,1)));r=Matrix.Translation(T)@Matrix.Rotation(math.radians(yw),4,'Z')@Matrix.Rotation(math.radians(pt),4,'X')@Matrix.Translation(-T);co.matrix_world=r@b;sc.render.filepath=M+f'\\view{j}.png';bpy.ops.render.render(write_still=True)

