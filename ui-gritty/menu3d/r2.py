import bpy,numpy as np,math
from mathutils import Matrix,Vector
M=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\menu3d';bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;d=np.load(M+r'\real.npz');s=np.load(M+r'\scene.npz');Q,CP,SC,F=d['Q'],d['CP'],float(d['SC']),float(d['F'])
cam=lambda w:(w-CP)@Q.T*SC
wor=lambda c:c/SC@Q+CP
flip=np.array([1,1,-1.]);obs=[]
def mat(k):
    m=bpy.data.materials.new(k);m.use_nodes=True;t=m.node_tree;t.nodes.clear();i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(M+f'\\{k}.png');e=t.nodes.new('ShaderNodeEmission');q=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(i.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],q.inputs[0]);return m
mats={}
def put(name,c,f,u,tex,lim=0):
    b=np.stack([-c[:,0],-c[:,2],-c[:,1]],1);me=bpy.data.meshes.new(name);me.from_pydata(b.tolist(),[],f.tolist());l=me.uv_layers.new(name='UVMap');l.data.foreach_set('uv',u.reshape(-1).astype(np.float32));o=bpy.data.objects.new(name,me);sc.collection.objects.link(o)
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    if lim and len(f)>lim:m=o.modifiers.new('d','DECIMATE');m.ratio=lim/len(f);bpy.ops.object.modifier_apply(modifier='d')
    me=o.data;me.shade_smooth() if 'ground' in name or 'plate' in name.lower() else None;v=np.array([x.co[:] for x in me.vertices]);print('OUT',name,len(me.polygons),'centre',((v.min(0)+v.max(0))/2).round(2).tolist(),flush=True)
    bpy.ops.export_scene.fbx(filepath=M+f'\\r_{name}.fbx',use_selection=True,object_types={'MESH'},bake_space_transform=True,axis_forward='-Z',axis_up='Y',apply_scale_options='FBX_SCALE_ALL',mesh_smooth_type='FACE',add_leaf_bones=False,path_mode='STRIP')
    mats.setdefault(tex,mat(tex));me.materials.append(mats[tex]);obs.append(o)
gf=d['ground_f'];gu=d['ground_u'];ym=d['ground_v'][:,1][gf].mean(1);cut=np.median(ym)
for n,k in(('groundA',ym>=cut),('groundB',ym<cut)):
    f=gf[k];uq,iv=np.unique(f,return_inverse=True);put(n,cam(d['ground_v'][uq]),iv.reshape(-1,3),gu[k],'real_ground')
for n in('houseL','houseR'):
    v,f,u=d[n+'_v'],d[n+'_f'],d[n+'_u'];put(n,cam(v),f,u,'real_'+n,11000);put(n+'M',cam(v*flip),f[:,::-1],u[:,::-1],'real_'+n,9000)
for n in('plate','cloth'):
    c,f,u=s[n+'_v'],s[n+'_f'],s[n+'_u'];u=np.stack([u[:,0],1-u[:,1]],1);put(n+'M',cam(wor(c)*flip),f[:,::-1],u[f][:,::-1],'tex_'+n,2500)
    if n=='plate' :put('plate0',c,f,u[f],'tex_plate')
    else:put('cloth0',c,f,u[f],'tex_cloth')
# dark water sheet just under the stones
w=cam(np.array([[-30,20,-.03],[30,20,-.03],[30,-60,-.03],[-30,-60,-.03]]));me=bpy.data.meshes.new('w');me.from_pydata(np.stack([-w[:,0],-w[:,2],-w[:,1]],1).tolist(),[],[(0,1,2,3)]);o=bpy.data.objects.new('w',me);sc.collection.objects.link(o);m=bpy.data.materials.new('w');m.use_nodes=True;t=m.node_tree;t.nodes.clear();a=t.nodes.new('ShaderNodeBsdfTransparent');a.inputs[0].default_value=(.55,.55,.55,1);q=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(a.outputs[0],q.inputs[0]);me.materials.append(m)
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.013,.023,.038,1)
sc.render.engine='CYCLES';sc.cycles.samples=8;sc.cycles.transparent_max_bounces=8;sc.view_settings.view_transform='Standard';sc.render.resolution_x,sc.render.resolution_y=1280,720
cd=bpy.data.cameras.new('c');cd.sensor_width=36;cd.lens=F/1920*36*.98;co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);sc.camera=co;T=Vector((0,-12.1,-.35))
for j,(yw,pt) in enumerate(((0,0),(6,2))):
    b=Matrix(((-1,0,0,0),(0,0,1,0),(0,1,0,0),(0,0,0,1)));co.matrix_world=Matrix.Translation(T)@Matrix.Rotation(math.radians(yw),4,'Z')@Matrix.Rotation(math.radians(pt),4,'X')@Matrix.Translation(-T)@b;sc.render.filepath=M+f'\\rv{j}.png';bpy.ops.render.render(write_still=True)
n=np.array([[0,0,0.],[0,0,1.]]);k=cam(n);z=k[1]-k[0];print('WATER normal roblox',(z[0]).round(4),(-z[1]).round(4),(-z[2]).round(4),'point',(k[0]*[1,-1,-1]).round(3).tolist())
