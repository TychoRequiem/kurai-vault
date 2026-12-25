"""Blender kit: 1 unit = 100 display px. Camera looks down -Z, +Y is up on screen."""
import bpy,os,math,random,sys
import numpy as np
from mathutils import Vector
W=os.path.dirname(os.path.abspath(__file__));M=W+'/maps/';RAW=W+'/raw/'
def reset(spp=160,view='AgX',exp=0.):
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES'
    p=bpy.context.preferences.addons['cycles'].preferences
    try:
        p.compute_device_type='OPTIX';p.get_devices()
        for d in p.devices:d.use=d.type!='CPU'
        sc.cycles.device='GPU'
    except Exception as e:print(e)
    c=sc.cycles;c.samples=spp;c.use_denoising=True;c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.max_bounces=6;c.sample_clamp_indirect=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.02
    try:c.denoiser='OPENIMAGEDENOISE'
    except Exception:pass
    sc.view_settings.view_transform=view;sc.view_settings.look='AgX - Medium High Contrast' if view=='AgX' else 'None';sc.view_settings.exposure=exp
    sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
    return sc
def aim(o,to):o.rotation_euler=(Vector(to)-o.location).to_track_quat('-Z','Y').to_euler()
def area(loc,to,e,sx,sy,col):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;o=bpy.data.objects.new('l',l);o.location=loc;aim(o,to);bpy.context.collection.objects.link(o);return o
def studio(k=1.):
    """the one light setup every piece shares: cold sky from top left, thin top strip, dying lantern low right"""
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;n=w.node_tree.nodes;n.clear();L=w.node_tree.links.new
    o=n.new('ShaderNodeOutputWorld');b=n.new('ShaderNodeBackground');L(b.outputs[0],o.inputs[0]);tc=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],s.inputs[0])
    r=n.new('ShaderNodeValToRGB');mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;mr.inputs[2].default_value=1;L(s.outputs[1],mr.inputs[0]);L(mr.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs[0])
    r.color_ramp.elements[0].color=(.012,.010,.009,1);r.color_ramp.elements[1].color=(.10,.12,.15,1);r.color_ramp.elements[1].position=.95;b.inputs[1].default_value=k
    area((-5,5.5,6),(0,0,0),520*k,3.5,3.5,(.86,.93,1));area((1.5,7,1.8),(0,0,0),190*k,9,.5,(.8,.9,1));area((7,-4,2.2),(0,0,0),150*k,1.2,1.2,(1,.62,.34));area((3.5,3,9),(1.5,0,0),170*k,5,3,(.80,.88,1))
def cam(w,h,px,z=20,at=(0,0)):
    sc=bpy.context.scene;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(w,h);o=bpy.data.objects.new('c',c);o.location=(at[0],at[1],z);bpy.context.collection.objects.link(o);sc.camera=o
    sc.render.resolution_x=round(w*px);sc.render.resolution_y=round(h*px)
def shoot(name):
    sc=bpy.context.scene;sc.render.filepath=RAW+name+'.png';bpy.ops.render.render(write_still=True);print('DONE',name)
def glb(name):
    old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=W+'/glb/'+name+'.glb');new=[o for o in bpy.data.objects if o not in old];out=[]
    for o in new:
        if o.type=='MESH':
            me=o.data.copy();me.transform(o.matrix_world);q=bpy.data.objects.new(o.name.split('.')[0],me);bpy.context.collection.objects.link(q);me.materials.clear();out.append(q)
    for o in new:bpy.data.objects.remove(o)
    return out
def mod(o,t,**k):
    m=o.modifiers.new(t,t)
    for a,b in k.items():setattr(m,a,b)
    return m
def img(t,path,cs='Non-Color'):
    n=t.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(path,check_existing=True);n.image.colorspace_settings.name=cs;n.extension='EXTEND';return n
class N:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes['Principled BSDF'];s.L=s.t.links.new
    def n(s,k,**d):
        x=s.t.nodes.new(k)
        for a,b in d.items():setattr(x,a,b)
        return x
    def v(s,sock,val):
        if hasattr(val,'links') or hasattr(val,'is_linked'):s.L(val,sock)
        else:sock.default_value=val
    def math(s,op,a,b=0.,c=0.):
        x=s.n('ShaderNodeMath',operation=op)
        for i,q in enumerate((a,b,c)):s.v(x.inputs[i],q)
        return x.outputs[0]
    def mix(s,f,a,b,bl='MIX'):
        x=s.n('ShaderNodeMix',data_type='RGBA',blend_type=bl);s.v(x.inputs[0],f)
        for i,q in((6,a),(7,b)):s.v(x.inputs[i],(*q,1) if isinstance(q,tuple) else q)
        return x.outputs[2]
    def fmix(s,f,a,b):
        x=s.n('ShaderNodeMix');s.v(x.inputs[0],f);s.v(x.inputs[2],a);s.v(x.inputs[3],b);return x.outputs[0]
    def rng(s,x,a,b,c=0.,d=1.):
        q=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP')
        for i,e in enumerate((x,a,b,c,d)):s.v(q.inputs[i],e)
        return q.outputs[0]
    def uv(s,w,h,cx=0,cy=0):
        """planar map: object XY -> 0..1"""
        g=s.n('ShaderNodeNewGeometry');mp=s.n('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/w,1/h,1);mp.inputs['Location'].default_value=(.5-cx/w,.5-cy/h,0);s.L(g.outputs['Position'],mp.inputs[0]);return mp.outputs[0]
    def noise(s,sc,det=6.,rough=.6,vec=None):
        x=s.n('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=det;x.inputs['Roughness'].default_value=rough
        if vec is None:vec=s.n('ShaderNodeNewGeometry').outputs['Position']
        s.L(vec,x.inputs['Vector']);return x.outputs[0]
def steel(name,maps,w,h,dark=(.135,.138,.142),bare=(.60,.595,.575),rust=1.,wear=1.,bump=.05,cx=0,cy=0,tint=None):
    """blackened forge scale, worn to bare metal on edges and scratches, brown oxide in pits and corners"""
    s=N(name);uv=s.uv(w,h,cx,cy);mi=img(s.t,M+maps+'_m.png');s.L(uv,mi.inputs[0]);sp=s.n('ShaderNodeSeparateColor');s.L(mi.outputs[0],sp.inputs[0]);R,G,T=sp.outputs
    hi=img(s.t,M+maps+'_h.png');s.L(uv,hi.inputs[0])
    bp=s.n('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=bump;s.L(hi.outputs[0],bp.inputs['Height'])
    geo=s.n('ShaderNodeNewGeometry');bv=s.n('ShaderNodeBevel',samples=6);bv.inputs[0].default_value=.045
    vm=s.n('ShaderNodeVectorMath',operation='DOT_PRODUCT');s.L(bv.outputs[0],vm.inputs[0]);s.L(geo.outputs['Normal'],vm.inputs[1])
    ao=s.n('ShaderNodeAmbientOcclusion',samples=8);ao.inputs['Distance'].default_value=.16;occ=s.rng(ao.outputs['AO'],.95,.45)
    edge=s.math('MULTIPLY',s.rng(vm.outputs['Value'],.995,.93),s.math('SUBTRACT',1.,occ))
    nz=s.noise(9.);nf=s.noise(60.,4.);mpb=s.n('ShaderNodeMapping');mpb.inputs['Scale'].default_value=(1.3,55,55);mpb.inputs['Rotation'].default_value=(0,0,.05);s.L(geo.outputs['Position'],mpb.inputs[0]);br=s.noise(1.,7,.72,mpb.outputs[0])
    ew=s.math('MULTIPLY',edge,s.rng(nz,.28,.60),1);bw=s.math('MULTIPLY',s.rng(s.math('ADD',s.math('MULTIPLY',T,.8),s.math('MULTIPLY',nf,.25)),.50,.92),.34*wear);bw=s.math('MAXIMUM',bw,s.math('MULTIPLY',s.rng(br,.46,.74),.42*wear))
    worn=s.math('MINIMUM',s.math('MAXIMUM',s.math('MULTIPLY',ew,wear),s.math('MAXIMUM',s.math('MULTIPLY',G,.95),bw)),1.)
    col=s.mix(worn,dark,bare)
    if tint:col=s.mix(1.,col,tint,'MULTIPLY')
    rs=s.math('MINIMUM',s.math('MULTIPLY',s.math('ADD',s.math('MULTIPLY',R,s.math('ADD',s.math('MULTIPLY',occ,.9),s.rng(nz,.56,.72,.05,.8))),s.math('MULTIPLY',s.math('MULTIPLY',occ,s.rng(nz,.35,.65)),.8)),rust),1.)
    rs=s.math('MULTIPLY',rs,s.math('SUBTRACT',1.,s.math('MULTIPLY',ew,.8)))
    rc=s.mix(s.rng(nf,.35,.68),(.028,.015,.010),(.21,.082,.030));col=s.mix(rs,col,rc);col=s.mix(s.math('MULTIPLY',occ,.75),col,(.008,.007,.006))
    s.L(col,s.b.inputs['Base Color']);s.v(s.b.inputs['Metallic'],s.math('SUBTRACT',1.,s.math('MULTIPLY',rs,.92)))
    ro=s.fmix(worn,s.rng(T,.2,.8,.36,.54),s.rng(br,.3,.7,.20,.36));ro=s.fmix(rs,ro,.88);s.v(s.b.inputs['Roughness'],ro);s.L(bp.outputs[0],s.b.inputs['Normal'])
    return s.m
def remesh(o,vox,smooth=6,fac=.5):
    mod(o,'REMESH',mode='VOXEL',voxel_size=vox,use_smooth_shade=True)
    if smooth:mod(o,'SMOOTH',iterations=smooth,factor=fac)
def apply(o):
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me;return o
def warp(o,f):
    me=o.data;a=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',a);a=a.reshape(-1,3);a=f(a);me.vertices.foreach_set('co',a.ravel().astype(np.float32));me.update();return o
def vnoise(x,y,cell,seed=0):
    """smooth value noise, numpy"""
    r=np.random.RandomState(seed);G=r.rand(64,64)*2-1;u=x/cell+31.3;v=y/cell+17.7;i=np.floor(u).astype(int);j=np.floor(v).astype(int);fx=u-i;fy=v-j;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);g=lambda a,b:G[a%64,b%64]
    return (g(i,j)*(1-fx)+g(i+1,j)*fx)*(1-fy)+(g(i,j+1)*(1-fx)+g(i+1,j+1)*fx)*fy

