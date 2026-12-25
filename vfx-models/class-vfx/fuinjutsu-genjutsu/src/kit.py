import bpy, math, os, sys, random, numpy as np
from mathutils import Matrix, Vector, Euler, Quaternion
SRC=os.path.dirname(os.path.abspath(__file__)); PI=math.pi; TAU=2*PI
# ---------------- easing
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ramp(t,a,b): return cl((t-a)/(b-a)) if b!=a else float(t>=a)
def sm(x): x=cl(x); return x*x*(3-2*x)
def eo(x,p=3): return 1-(1-cl(x))**p
def ei(x,p=3): return cl(x)**p
def expo(x): return 1. if x>=1 else (0. if x<=0 else 1-2**(-10*x))
def back(x,s=1.7): x=cl(x)-1; return x*x*((s+1)*x+s)+1
def bump(t,a,b,p=.35):  # fast in, slow out
    x=ramp(t,a,b); return 0. if x<=0 or x>=1 else math.sin(PI*x**p)
def lerp(a,b,x): return a+(b-a)*x
# ---------------- scene
def args():
    a=sys.argv[sys.argv.index("--")+1:]; return dict(x.split("=") for x in a)
def scene(res=(1280,720),pct=100,samples=24):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    for e in("BLENDER_EEVEE","BLENDER_EEVEE_NEXT"):
        try: s.render.engine=e; break
        except TypeError: pass
    r=s.render; r.resolution_x,r.resolution_y=res; r.resolution_percentage=int(pct); r.image_settings.file_format="PNG"; r.image_settings.compression=30
    s.eevee.taa_render_samples=int(samples); s.view_settings.view_transform="Standard"; r.film_transparent=False
    r.use_persistent_data=True
    try: s.eevee.use_raytracing=False; s.eevee.use_shadows=True
    except Exception: pass
    return s
def bloom(s,strength=.35,thr=.95,size=.5):
    t=bpy.data.node_groups.new("comp","CompositorNodeTree"); s.compositing_node_group=t
    t.interface.new_socket("Image",in_out="OUTPUT",socket_type="NodeSocketColor")
    rl=t.nodes.new("CompositorNodeRLayers"); g=t.nodes.new("CompositorNodeGlare"); o=t.nodes.new("NodeGroupOutput")
    if "Type" in g.inputs: g.inputs["Type"].default_value="Bloom"
    else: g.glare_type="BLOOM"
    for k,v in(("Threshold",thr),("Strength",strength),("Size",size),("Smoothness",.3),("Saturation",1.)):
        if k in g.inputs: g.inputs[k].default_value=v
    t.links.new(rl.outputs["Image"],g.inputs["Image"]); t.links.new(g.outputs["Image"],o.inputs[0])
# ---------------- node helper
class NT:
    def __init__(s,name,blended=False,shadow=True):
        s.mat=m=bpy.data.materials.new(name); 
        try: m.use_nodes=True
        except Exception: pass
        s.t=m.node_tree; s.t.nodes.clear(); s.o=s.n("ShaderNodeOutputMaterial")
        m.surface_render_method="BLENDED" if blended else "DITHERED"; m.use_backface_culling=False
        try: m.use_transparency_overlap=blended
        except Exception: pass
    def n(s,t,**k):
        x=s.t.nodes.new(t)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def put(s,i,v):
        if isinstance(v,(int,float)): i.default_value=v
        elif isinstance(v,(tuple,list)): i.default_value=v
        else: s.t.links.new(v,i)
    def m(s,op,a,b=0.,c=0.,clamp=False):
        x=s.n("ShaderNodeMath",operation=op,use_clamp=clamp); s.put(x.inputs[0],a); s.put(x.inputs[1],b); s.put(x.inputs[2],c); return x.outputs[0]
    def mul(s,a,b): return s.m("MULTIPLY",a,b)
    def add(s,a,b): return s.m("ADD",a,b)
    def sub(s,a,b): return s.m("SUBTRACT",a,b)
    def clamp(s,a): return s.m("ADD",a,0.,clamp=True)
    def step(s,x,lo,w): # 0 at lo, 1 at lo+w
        return s.m("DIVIDE",s.sub(x,lo),w,clamp=True)
    def mix(s,f,a,b):
        x=s.n("ShaderNodeMix",data_type="RGBA"); s.put(x.inputs[0],f); 
        for i,v in((6,a),(7,b)): s.put(x.inputs[i],tuple(v)+(1,) if isinstance(v,tuple) and len(v)==3 else v)
        return x.outputs[2]
    def attr(s,name): return s.n("ShaderNodeAttribute",attribute_type="OBJECT",attribute_name=name).outputs["Fac"]
    def img(s,file,uv=None,ext="CLIP"):
        x=s.n("ShaderNodeTexImage",extension=ext); im=bpy.data.images.load(SRC+"/tex/"+file,check_existing=True); im.colorspace_settings.name="Non-Color"; x.image=im
        if uv is not None: s.t.links.new(uv,x.inputs[0])
        q=s.n("ShaderNodeSeparateColor"); s.t.links.new(x.outputs[0],q.inputs[0]); return q.outputs
    def uv(s): return s.n("ShaderNodeUVMap").outputs[0]
    def xy(s,v): q=s.n("ShaderNodeSeparateXYZ"); s.t.links.new(v,q.inputs[0]); return q.outputs
    def vec(s,x,y,z=0.): q=s.n("ShaderNodeCombineXYZ"); s.put(q.inputs[0],x);s.put(q.inputs[1],y);s.put(q.inputs[2],z); return q.outputs[0]
    def emit(s,col,st,alpha=None):
        e=s.n("ShaderNodeEmission"); s.put(e.inputs[0],tuple(col)+(1,) if isinstance(col,tuple) and len(col)==3 else col); s.put(e.inputs[1],st)
        if alpha is None: s.t.links.new(e.outputs[0],s.o.inputs[0]); return s.mat
        tr=s.n("ShaderNodeBsdfTransparent"); mx=s.n("ShaderNodeMixShader"); s.put(mx.inputs[0],alpha); s.t.links.new(tr.outputs[0],mx.inputs[1]); s.t.links.new(e.outputs[0],mx.inputs[2]); s.t.links.new(mx.outputs[0],s.o.inputs[0]); return s.mat
    def toon(s,soft=.06,lo=.30,hi=.62):
        """two-step diffuse: 0 shade, .5 half, 1 light"""
        d=s.n("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(1,1,1,1); r=s.n("ShaderNodeShaderToRGB"); s.t.links.new(d.outputs[0],r.inputs[0])
        q=s.n("ShaderNodeSeparateColor"); s.t.links.new(r.outputs[0],q.inputs[0]); v=q.outputs[1]
        return s.add(s.mul(s.step(v,lo,soft),.55),s.mul(s.step(v,hi,soft*1.5),.45)), v
# ---------------- objects
def load(name,coll=None):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=SRC+"/glb/"+name)
    return {o.name.split(".")[0]:o for o in set(bpy.data.objects)-before if o.type=="MESH"}
def setmat(o,m): o.data.materials.clear(); o.data.materials.append(m)
def inst(proto,name,mat=None,shadow=False,own=False):
    me=proto.data.copy() if (own or mat) else proto.data; o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if mat: setmat(o,mat)
    o.visible_shadow=shadow; return o
def P(o,**k):
    for a,b in k.items(): o[a]=float(b)
    o.update_tag()
def show(o,v): o.hide_render=not v
def place(o,loc,rot=(0,0,0),sc=1.): 
    o.matrix_world=Matrix.LocRotScale(Vector(loc),Euler(rot) if not isinstance(rot,Quaternion) else rot,Vector(sc) if isinstance(sc,(tuple,list)) else Vector((sc,)*3))
def solid(name,col,st=1.,blended=True):
    """flat colour whose opacity is the object's 'a'"""
    n=NT(name,blended); return n.emit(col,st,n.attr("a"))
# ---------------- figure
PIV=dict(pelvis=(0,0,.95),chest=(0,0,1.05),head=(0,0,1.54))
for s,n in((1,"L"),(-1,"R")):
    PIV.update({"uparm"+n:(.205*s,0,1.405),"loarm"+n:(.217*s,0,1.155),"hand"+n:(.217*s,-.004,.915),"thigh"+n:(.092*s,0,.90),"shin"+n:(.092*s,0,.48),"foot"+n:(.092*s,0,.09)})
PAR=dict(chest="pelvis",head="chest"); RIDE=dict(sash="pelvis",collar="chest",neck="chest",band="head")
for n in "LR":
    PAR.update({"uparm"+n:"chest","loarm"+n:"uparm"+n,"hand"+n:"loarm"+n,"thigh"+n:"pelvis","shin"+n:"thigh"+n,"foot"+n:"shin"+n}); RIDE.update({"shoulder"+n:"uparm"+n,"wrap"+n:"loarm"+n,"gaiter"+n:"shin"+n})
RP=dict(sash=(0,0,.95),collar=(0,0,1.05),neck=(0,0,1.50),band=(0,0,1.54))
for s,n in((1,"L"),(-1,"R")): RP.update({"shoulder"+n:(.205*s,0,1.405),"wrap"+n:(.217*s,0,1.155),"gaiter"+n:(.092*s,0,.48)})
ORDER=["pelvis","chest","head"]+[j+n for n in "LR" for j in("uparm","loarm","hand","thigh","shin","foot")]
def cloth(name,light,mid,dark,rim=(.9,.92,1.)):
    n=NT(name); f,v=n.toon(); c=n.mix(n.m("MULTIPLY",f,2.,clamp=True),dark,mid); c=n.mix(n.m("MULTIPLY_ADD",f,2.,-1.,clamp=True),c,light)
    lw=n.n("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.35
    r=n.mul(n.step(lw.outputs[1],.80,.05),n.mul(n.clamp(n.add(f,.25)),.45)); c=n.mix(r,c,rim)
    c=n.mix(n.attr("flash"),c,(1.6,1.6,1.7)); return n.emit(c,1.)
class Figure:
    def __init__(s,mats,name="fig"):
        s.o=load("figure.glb"); s.vis=True
        for k,o in s.o.items():
            o.name=name+"_"+k; setmat(o,mats["trim"] if k[:4] in("sash","wrap","band","gait","coll") else mats["skin"] if k[:4] in("head","neck","hand") else mats["leg"] if k[:4] in("pelv","thig","shin","foot") else mats["top"]); P(o,flash=0)
        s.loc=Vector((0,0,0)); s.yaw=0.
    def pose(s,p,loc=(0,0,0),yaw=0.,ground=True):
        """p: joint -> (x,y,z) degrees; pelvis may add 'lift' """
        M={}
        for j in ORDER:
            R=Euler([math.radians(a) for a in p.get(j,(0,0,0))],"XYZ").to_matrix().to_4x4(); pv=Vector(PIV[j])
            M[j]=(Matrix.Translation(pv) if j not in PAR else M[PAR[j]]@Matrix.Translation(pv-Vector(PIV[PAR[j]])))@R
        dz=0
        if ground:
            low=1e9
            for n in "LR":
                F=M["foot"+n]; low=min(low,*[(F@(Vector(q)-Vector((.092,0,.09)))).z for q in((.05,-.17,0),(.134,-.17,0),(.05,.07,0),(.134,.07,0))])
            dz=-low
        W=Matrix.Translation(Vector(loc)+Vector((0,0,dz)))@Matrix.Rotation(yaw,4,"Z"); s.M={k:W@m for k,m in M.items()}
        for k,o in s.o.items():
            if k in RIDE: b=RIDE[k]; o.matrix_world=s.M[b]@Matrix.Translation(Vector(RP[k])-Vector(PIV[b]))
            else: o.matrix_world=s.M[k]
    def verts(s):
        out=[]
        for o in s.o.values():
            a=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get("co",a); a=a.reshape(-1,3); m=np.array(o.matrix_world); out.append(a@m[:3,:3].T+m[:3,3])
        return np.vstack(out)
    def param(s,**k):
        for o in s.o.values(): P(o,**k)
def pmix(a,b,x):
    return {k:tuple(lerp(u,v,x) for u,v in zip(a.get(k,(0,0,0)),b.get(k,(0,0,0)))) for k in set(a)|set(b)}
# ---------------- stage
HAZE=(.36,.35,.50); 
def stage(s,ground=(.315,.31,.36),dark=(.215,.21,.255),sky=(.075,.085,.19),haze=HAZE,sun=3.2,sun_dir=(48,8,38)):
    bpy.ops.mesh.primitive_plane_add(size=160); g=bpy.context.object; g.name="ground"
    n=NT("ground"); geo=n.n("ShaderNodeNewGeometry"); x,y,z=n.xy(geo.outputs["Position"])[:3]
    f,v=n.toon(.25,.10,.55); ns=n.img("noise.png",n.vec(n.mul(x,.16),n.mul(y,.16)),"REPEAT")[0]; n2=n.img("noise.png",n.vec(n.mul(x,.9),n.mul(y,.9)),"REPEAT")[0]
    c=n.mix(n.clamp(n.add(n.mul(n.step(ns,.45,.35),.40),n.mul(n.step(n2,.62,.25),.16))),ground,dark)
    def seam(a): # paving joints every 3.2 m
        q=n.m("PINGPONG",n.add(a,1.6),1.6); return n.sub(1.,n.step(q,.008,.012))
    j=n.m("MAXIMUM",seam(x),seam(y)); c=n.mix(n.mul(j,.42),c,(.10,.10,.13))
    c=n.mix(n.mul(n.sub(1.,n.clamp(n.mul(v,1.25))),.60),c,(.075,.075,.13))
    cam=n.n("ShaderNodeCameraData").outputs["View Distance"]; c=n.mix(n.m("POWER",n.step(cam,9.,34.),.75),c,haze); setmat(g,n.emit(c,1.))
    w=bpy.data.worlds.new("w"); s.world=w
    try: w.use_nodes=True
    except Exception: pass
    t=w.node_tree; t.nodes.clear(); o=t.nodes.new("ShaderNodeOutputWorld"); b=t.nodes.new("ShaderNodeBackground"); tc=t.nodes.new("ShaderNodeTexCoord"); sp=t.nodes.new("ShaderNodeSeparateXYZ"); r=t.nodes.new("ShaderNodeValToRGB")
    t.links.new(tc.outputs["Generated"],sp.inputs[0]); t.links.new(sp.outputs[2],r.inputs[0]); t.links.new(r.outputs[0],b.inputs[0]); t.links.new(b.outputs[0],o.inputs[0])
    e=r.color_ramp.elements; e[0].position=.0; e[0].color=haze+(1,); e[1].position=.42; e[1].color=sky+(1,)
    L=bpy.data.lights.new("sun","SUN"); L.energy=sun; L.angle=math.radians(2.5); lo=bpy.data.objects.new("sun",L); lo.rotation_euler=[math.radians(a) for a in sun_dir]; s.collection.objects.link(lo)
    c=bpy.data.cameras.new("cam"); co=bpy.data.objects.new("cam",c); s.collection.objects.link(co); s.camera=co; c.sensor_width=36; return g,lo,co
def look(cam,eye,at,lens,roll=0):
    e=Vector(eye); q=(Vector(at)-e).to_track_quat("-Z","Y"); cam.matrix_world=Matrix.Translation(e)@q.to_matrix().to_4x4()@Matrix.Rotation(roll,4,"Z"); cam.data.lens=lens
def shake(t,t0,amp,dur,f=23):
    x=t-t0
    if x<0 or x>dur: return (0,0)
    k=amp*(1-x/dur)**2; return (k*math.sin(x*f*TAU*.5+.6),k*math.sin(x*f*TAU*.37+2))
def run(s,update,a,fps=60,name="f"):
    f0,f1,st=int(a.get("f0",0)),int(a.get("f1",1)),int(a.get("step",1)); out=a["out"]; os.makedirs(out,exist_ok=True); s.render.fps=fps
    fr=[int(x) for x in a["frames"].split(",")] if "frames" in a else range(f0,f1,st)
    import time; T=time.time()
    for f in fr:
        update(f/fps,f); bpy.context.view_layer.update(); s.render.filepath=f"{out}/{f:04d}.png"; bpy.ops.render.render(write_still=True)
    print("RENDERED",len(fr),"in %.1fs"%(time.time()-T))

# ---------------- flat strip that follows a path (Sculta strip)
def outward_only(me,flat=True):
    import bmesh; b=bmesh.new(); b.from_mesh(me); b.normal_update()
    bad=[f for f in b.faces if (f.normal.z<.5 if flat else f.normal.x*f.calc_center_median().x+f.normal.y*f.calc_center_median().y<=0)]
    bmesh.ops.delete(b,geom=bad,context="FACES"); b.to_mesh(me); b.free()
class Band:
    def __init__(s,proto,name,mat,shadow=False):
        s.o=inst(proto,name,mat,shadow,own=True); me=s.o.data; s.n=len(me.vertices); c=np.empty(s.n*3); me.vertices.foreach_get("co",c); c=c.reshape(-1,3); s.s=np.clip(c[:,0],0,1); s.v=c[:,1]
        if not me.uv_layers: me.uv_layers.new()
        L=me.uv_layers[0]
        for l in me.loops: L.data[l.index].uv=(s.s[l.vertex_index],s.v[l.vertex_index]+.5)
        for p in me.polygons: p.use_smooth=True
        if "custom_normal" in me.attributes: me.attributes.remove(me.attributes["custom_normal"])
    def shape(s,path,width,u0=0.,u1=1.):
        q=u0+(u1-u0)*s.s; e=.004; p,nr=path(q); pa,_=path(np.clip(q-e,0,1)); pb,_=path(np.clip(q+e,0,1)); T=pb-pa; T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9
        W=np.cross(T,nr); W/=np.linalg.norm(W,axis=1,keepdims=True)+1e-9; s.o.data.vertices.foreach_set("co",(p+W*(s.v*width(s.s,q))[:,None]).ravel()); s.o.data.update()
def arcpath(c,r,a0,sp,ex=(1,0,0),ey=(0,1,0),nrm=None,rz=lambda u:1.):
    c,ex,ey=np.array(c,float),np.array(ex,float),np.array(ey,float); nn=np.cross(ex,ey) if nrm is None else np.array(nrm,float)
    def f(u): g=a0+sp*u; k=r*rz(u); return c+ex*(np.cos(g)*k)[:,None]+ey*(np.sin(g)*k)[:,None], np.ones((len(u),1))*nn
    return f
class Ghost:
    """one-mesh copy of a figure; vertices are driven directly so it can shear and fray"""
    def __init__(s,fig,name,mats):
        s.fig=fig; V=[];F=[];M=[];s.parts=[];n=0
        for k,o in fig.o.items():
            me=o.data; a=np.empty(len(me.vertices)*3); me.vertices.foreach_get("co",a); a=a.reshape(-1,3); s.parts.append((k,a)); V.append(a)
            i=3 if k[:4] in("sash","wrap","band","gait","coll") else 1 if k[:4] in("head","neck","hand") else 2 if k[:4] in("pelv","thig","shin","foot") else 0
            for p in me.polygons: F.append([v+n for v in p.vertices]); M.append(i)
            n+=len(a)
        me=bpy.data.meshes.new(name); me.from_pydata(np.vstack(V).tolist(),[],F); 
        for m in mats: me.materials.append(m)
        for p,i in zip(me.polygons,M): p.material_index=min(i,len(mats)-1); p.use_smooth=True
        import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=0) ; b.free()
        s.o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(s.o); s.o.visible_shadow=False
    def verts(s,p,loc=(0,0,0),yaw=0.):
        s.fig.pose(p,loc,yaw); out=[]; bpy.context.view_layer.update
        for k,a in s.parts: m=np.array(s.fig.o[k].matrix_world if False else s.mat(k)); out.append(a@m[:3,:3].T+m[:3,3])
        return np.vstack(out)
    def mat(s,k):
        if k in RIDE: b=RIDE[k]; return s.fig.M[b]@Matrix.Translation(Vector(RP[k])-Vector(PIV[b]))
        return s.fig.M[k]
    def set(s,v): s.o.data.vertices.foreach_set("co",v.ravel()); s.o.data.update()
def mirror(p):
    q={}
    for k,(x,y,z) in p.items(): q[k[:-1]+("R" if k[-1]=="L" else "L") if k[-1] in "LR" else k]=(x,-y,-z)
    return q
