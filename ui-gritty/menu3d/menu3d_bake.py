"""3D menu: approved title picture projected from its own camera on light meshes. blender -b --python menu3d.py"""
import sys,os
W=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\work';O=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\menu3d'
sys.path.insert(0,W);os.chdir(W)
keep=sys.argv[:];sys.argv=['x'];
import scenes,bpy,numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
scenes.shoot=lambda n:print('skip',n)
scenes.title()
bpy.context.view_layer.update()
sc=bpy.context.scene;cam=sc.camera
objs=[o for o in bpy.data.objects if o.type=='MESH']
def is_(o,*p):return any(o.name.startswith(q) for q in p)
plate=[o for o in objs if is_(o,'plate')];riv=[o for o in objs if is_(o,'rivet')];cl=[o for o in objs if o.name.split('.')[0]=='cl']
kun=[o for o in objs if is_(o,'blade','neck','grip','wrap','ring')];emb=[o for o in objs if is_(o,'Sphere')]
print('GROUPS',len(plate),len(riv),len(cl),len(kun),len(emb),[o.name for o in objs if o not in plate+riv+cl+kun+emb])
print('CAM',[round(x,4) for r in cam.matrix_world for x in r],cam.data.angle_x,cam.data.angle_y)
# bake the finished steel, light included, from the detailed models onto light ones
for o in emb:o.hide_render=True
sc.cycles.samples=160;sc.render.bake.use_selected_to_active=True;sc.render.bake.cage_extrusion=.06;sc.render.bake.max_ray_distance=.14;sc.render.bake.margin=12
def low(name,src,tris,size):
    dg=bpy.context.evaluated_depsgraph_get();vs=[];fs=[];k=0
    for o in src:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.transform(o.matrix_world);me.calc_loop_triangles()
        v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);f=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',f)
        vs.append(v.reshape(-1,3));fs.append(f.reshape(-1,3)+k);k+=len(vs[-1])
    me=bpy.data.meshes.new(name);me.from_pydata(np.concatenate(vs).tolist(),[],np.concatenate(fs).tolist());q=bpy.data.objects.new(name,me);sc.collection.objects.link(q);n=len(me.polygons)
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);bpy.context.view_layer.objects.active=q
    if n>tris:
        m=q.modifiers.new('d','DECIMATE');m.ratio=tris/n;bpy.ops.object.modifier_apply(modifier='d')
    q.data.shade_smooth();bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.004);bpy.ops.object.mode_set(mode='OBJECT')
    im=bpy.data.images.new(name,size,size,float_buffer=True);mt=bpy.data.materials.new(name);mt.use_nodes=True;nd=mt.node_tree.nodes.new('ShaderNodeTexImage');nd.image=im;mt.node_tree.nodes.active=nd;q.data.materials.clear();q.data.materials.append(mt)
    for o in src:o.select_set(True)
    bpy.context.view_layer.objects.active=q
    bpy.ops.object.bake(type='COMBINED')
    im.save_render(O+'\\'+name+'.png',scene=sc)
    e=mt.node_tree.nodes.new('ShaderNodeEmission');mt.node_tree.links.new(nd.outputs[0],e.inputs[0]);mt.node_tree.links.new(e.outputs[0],[x for x in mt.node_tree.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
    print('OUT',name,len(q.data.polygons),flush=True);return q
sets=[('menu_plate',plate+riv,9500,2048),('menu_cloth',cl,3000,1024),('menu_kunai',kun,2500,512)]
lows=[low(*s) for s in sets]
for q in lows:
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);bpy.context.view_layer.objects.active=q
    bpy.ops.export_scene.fbx(filepath=O+'\\'+q.name+'.fbx',use_selection=True,object_types={'MESH'},bake_space_transform=True,axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_ALL',mesh_smooth_type='FACE',add_leaf_bones=False,path_mode='STRIP')
# honest check: only the light models with baked textures, straight and from the side
for o in bpy.data.objects:
    if o.type in('MESH','LIGHT') and o not in lows:o.hide_render=True
sc.render.film_transparent=True;sc.cycles.samples=24;sc.render.resolution_x,sc.render.resolution_y=1280,720;cam.data.dof.use_dof=False
for i,x in enumerate((0,-6,6)):
    cam.location=(x,-12.5,3.3);cam.rotation_euler=(Vector((0,.3,1.1))-cam.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=O+f'\\check{i}.png';bpy.ops.render.render(write_still=True)
print('ALLDONE')
