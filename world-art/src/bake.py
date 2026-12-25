"""blender -b --python bake.py -- name[,name...]   bakes OSL -> raw/<name>.npy (2048, col+hrm)"""
import bpy, sys, os, numpy as np, time
W=os.path.dirname(os.path.abspath(__file__)); names=sys.argv[-1].split(',')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.shading_system=True
sc.cycles.samples=1; sc.cycles.use_denoising=False; sc.cycles.use_adaptive_sampling=False; sc.render.bake.margin=0
bpy.ops.mesh.primitive_plane_add(size=1); ob=bpy.context.object
common=open(W+'/osl/common.h').read(); R=2048
for n in names:
    t=time.time(); txt=bpy.data.texts.new(n+'.osl'); txt.write(common+open(f'{W}/osl/{n}.osl').read())
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    ob.data.materials.clear(); ob.data.materials.append(m)
    s=nt.nodes.new('ShaderNodeScript'); s.mode='INTERNAL'; s.script=txt
    try: s.update()
    except Exception as ex: print(ex)
    if 'Col' not in s.outputs: print('COMPILE FAIL',n); continue
    uv=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(uv.outputs['UV'],s.inputs['P0'])
    em=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0],o.inputs[0])
    out=[]
    for k in('Col','HRM'):
        im=bpy.data.images.new(n+k,R,R,float_buffer=True,is_data=True); ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=im; nt.nodes.active=ti
        for l in list(em.inputs[0].links): nt.links.remove(l)
        nt.links.new(s.outputs[k],em.inputs[0]); bpy.ops.object.bake(type='EMIT')
        a=np.empty(R*R*4,np.float32); im.pixels.foreach_get(a); out.append(a.reshape(R,R,4)[::-1,:,:3].copy())
    np.save(f'{W}/raw/{n}.npy',np.concatenate(out,2).astype(np.float16)); print('BAKED',n,round(time.time()-t,1))
