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
for o in plate+riv+cl+kun+emb:o.hide_render=True
sc.render.filepath=O+r'\bg.png';bpy.ops.render.render(write_still=True)
def out(name,src,tris):
    dg=bpy.context.evaluated_depsgraph_get();vs=[];fs=[];k=0
    for o in src:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.transform(o.matrix_world);me.calc_loop_triangles()
        v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);f=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',f)
        vs.append(v.reshape(-1,3));fs.append(f.reshape(-1,3)+k);k+=len(vs[-1])
    me=bpy.data.meshes.new(name);me.from_pydata(np.concatenate(vs).tolist(),[],np.concatenate(fs).tolist());q=bpy.data.objects.new(name,me);sc.collection.objects.link(q)
    n=len(me.polygons)
    if n>tris:
        m=q.modifiers.new('d','DECIMATE');m.ratio=tris/n;bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(q.evaluated_get(dg));q.modifiers.clear();q.data=me
    me.name=name;me.shade_smooth();uv=me.uv_layers.new(name='UVMap')
    for l in me.loops:
        c=w2c(sc,cam,me.vertices[l.vertex_index].co);uv.data[l.index].uv=(c.x,c.y)
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);bpy.context.view_layer.objects.active=q
    bpy.ops.export_scene.fbx(filepath=O+'\\'+name+'.fbx',use_selection=True,object_types={'MESH'},bake_space_transform=True,axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_ALL',mesh_smooth_type='FACE',add_leaf_bones=False,path_mode='STRIP')
    b=np.array([v.co for v in me.vertices]);print('OUT',name,len(me.polygons),'min',b.min(0).round(3).tolist(),'max',b.max(0).round(3).tolist())
def gridobj(name,P,nu,nv):
    me=bpy.data.meshes.new(name);v=[P(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];f=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    me.from_pydata(v,[],f);q=bpy.data.objects.new(name,me);sc.collection.objects.link(q);return q
out('menu_plate',plate+riv,9500);out('menu_cloth',cl,3000);out('menu_kunai',kun,2500)
g=gridobj('g',lambda u,v:(-14+28*u,-9+26*v**1.5,.04),48,60);bpy.context.view_layer.update();out('menu_ground',[g],9000)
b=gridobj('b',lambda u,v:(-19+38*u,17,-1+18*v),24,12);bpy.context.view_layer.update();out('menu_back',[b],2000)
print('ALLDONE')
