"""Blender-side helpers: node maths, toon FX materials, stage, IK mannequin, frame loop."""
import bpy, math, os, sys, json, random
import numpy as np
from mathutils import Vector as V, Matrix, Quaternion, Euler
from mathutils.kdtree import KDTree
HERE=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(HERE,"models"); WORK=os.path.join(HERE,"..","work")
def args():
    a=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    d=dict(x.split("=") for x in a); return d
clamp=lambda x,a=0.,b=1.: max(a,min(b,x))
def ss(a,b,x): t=clamp((x-a)/(b-a)); return t*t*(3-2*t)
def lin(a,b,x): return clamp((x-a)/(b-a))
def out(t,p=3): return 1-(1-clamp(t))**p
def mix(a,b,t): return a+(b-a)*t
def keys(K,t,ease=None):
    """piecewise (time,value) with smooth ease"""
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b:
            s=(t-a)/(b-a); s=s*s*(3-2*s) if ease is None else ease(s); return x+(y-x)*s
    return K[-1][1]
# ---------- node expression helper
class E:
    def __init__(s,nt,k): s.nt,s.k=nt,k
    def _m(s,op,*o,clamp=False):
        n=s.nt.nodes.new("ShaderNodeMath"); n.operation=op; n.use_clamp=clamp
        for i,v in enumerate((s,)+o):
            if isinstance(v,E): s.nt.links.new(v.k,n.inputs[i])
            else: n.inputs[i].default_value=v
        return E(s.nt,n.outputs[0])
    def __add__(s,o): return s._m("ADD",o)
    __radd__=__add__
    def __sub__(s,o): return s._m("SUBTRACT",o)
    def __rsub__(s,o): return (s*-1)+o
    def __mul__(s,o): return s._m("MULTIPLY",o)
    __rmul__=__mul__
    def __truediv__(s,o): return s._m("DIVIDE",o)
    def __pow__(s,o): return s._m("POWER",o)
    def abs(s): return s._m("ABSOLUTE")
    def sin(s): return s._m("SINE")
    def frac(s): return s._m("FRACT")
    def max(s,o): return s._m("MAXIMUM",o)
    def min(s,o): return s._m("MINIMUM",o)
    def atan2(s,o): return s._m("ARCTAN2",o)
    def clamp(s): return s._m("ADD",0.,clamp=True)
    def step(s,a,b):
        n=s.nt.nodes.new("ShaderNodeMapRange"); n.interpolation_type="SMOOTHSTEP"
        s.nt.links.new(s.k,n.inputs[0])
        for i,v in ((1,a),(2,b)):
            if isinstance(v,E): s.nt.links.new(v.k,n.inputs[i])
            else: n.inputs[i].default_value=v
        return E(s.nt,n.outputs[0])
class G:
    """graph builder for one material"""
    def __init__(g,name,method="DITHERED",cull=True):
        g.m=bpy.data.materials.new(name); g.m.use_nodes=True; g.nt=g.m.node_tree; g.nt.nodes.clear()
        g.m.surface_render_method=method; g.m.use_backface_culling=cull
    def n(g,t): return g.nt.nodes.new(t)
    def link(g,a,b): g.nt.links.new(a.k if isinstance(a,E) else a,b)
    def params(g):
        o=g.n("ShaderNodeObjectInfo"); s=g.n("ShaderNodeSeparateColor"); g.link(o.outputs["Color"],s.inputs[0])
        return [E(g.nt,s.outputs[i]) for i in range(3)]+[E(g.nt,o.outputs["Alpha"]),E(g.nt,o.outputs["Random"])]
    def uv(g):
        u=g.n("ShaderNodeUVMap"); s=g.n("ShaderNodeSeparateXYZ"); g.link(u.outputs[0],s.inputs[0])
        return E(g.nt,s.outputs[0]),E(g.nt,s.outputs[1])
    def coord(g,kind="Object"):
        u=g.n("ShaderNodeTexCoord"); s=g.n("ShaderNodeSeparateXYZ"); g.link(u.outputs[kind],s.inputs[0]); return [E(g.nt,s.outputs[i]) for i in range(3)]
    def geo(g,kind):
        u=g.n("ShaderNodeNewGeometry"); s=g.n("ShaderNodeSeparateXYZ"); g.link(u.outputs[kind],s.inputs[0]); return [E(g.nt,s.outputs[i]) for i in range(3)]
    def vec(g,x,y,z=0.):
        c=g.n("ShaderNodeCombineXYZ")
        for i,v in enumerate((x,y,z)):
            if isinstance(v,E): g.link(v,c.inputs[i])
            else: c.inputs[i].default_value=v
        return c.outputs[0]
    def noise(g,x,y,z=0.,scale=1.,detail=2.,rough=.5,dist=0.):
        n=g.n("ShaderNodeTexNoise"); g.link(g.vec(x,y,z),n.inputs["Vector"])
        n.inputs["Scale"].default_value=scale; n.inputs["Detail"].default_value=detail; n.inputs["Roughness"].default_value=rough; n.inputs["Distortion"].default_value=dist
        return ((E(g.nt,n.outputs[0])-.5)*1.7+.5).clamp()
    def ramp(g,k,stops,interp="CONSTANT"):
        r=g.n("ShaderNodeValToRGB"); g.link(k,r.inputs[0]); c=r.color_ramp; c.interpolation=interp
        while len(c.elements)<len(stops): c.elements.new(.5)
        for e,(p,col) in zip(c.elements,sorted(stops)): e.position=p; e.color=tuple(col[:3])+(col[3] if len(col)>3 else 1,)
        return r
    def finish(g,color,alpha,strength=1.):
        em=g.n("ShaderNodeEmission"); tr=g.n("ShaderNodeBsdfTransparent"); mx=g.n("ShaderNodeMixShader"); o=g.n("ShaderNodeOutputMaterial")
        if isinstance(color,tuple): em.inputs[0].default_value=color+(1,)
        else: g.link(color,em.inputs[0])
        if isinstance(strength,E): g.link(strength,em.inputs[1])
        else: em.inputs[1].default_value=strength
        g.link(alpha,mx.inputs[0]); g.link(tr.outputs[0],mx.inputs[1]); g.link(em.outputs[0],mx.inputs[2]); g.link(mx.outputs[0],o.inputs[0])
        return g.m
def hexc(h,k=1.):
    h=h.lstrip("#"); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(k*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
def slash_mat(name,cols,su=1.2,sv=16.,tear=.35,strands=.5,core=0.,tip=.12,L=10.,inner=.0,glow=1.,seed=0.,cut=None):
    """params: R head, G tail, B erode, A alpha.  uv: u 0 tail..1 head, v 0 inner..1 outer.
    cols: list of (threshold,color[,alpha]) inner->outer, crisp steps. strength in colours (HDR)."""
    g=G(name); H,T,ER,A,_=g.params(); u,v=g.uv()
    st=g.noise(u*L*su/4+seed,v*sv+seed*3,seed,1.,3.,.55)          # long brushed strands
    fine=g.noise(u*L*su/1.6+seed*2,v*sv*2.4,seed+4,1.,2.,.5)
    k=v+(st-.5)*strands+(fine-.5)*strands*.35
    r=g.ramp(k.clamp(),[(p,c) for p,c in cols])
    head=(H-u-(v-.72).abs()*tip-(st-.5)*tip*.5).step(0.,.006)
    tail=(u-T-(st*.75+fine*.25)*tear*T.step(0.,.08)).step(0.,.008)
    er=(st*.65+fine*.35+(v-.5)*.35-ER).step(0.,.03)
    a=head*tail*er*A*E(g.nt,r.outputs["Alpha"])
    if inner>0: a=a*(v+(st-.5)*.9-inner).step(0.,.05)
    return g.finish(r.outputs[0],a,glow)
def flat_mat(name,col,glow=1.):
    g=G(name,cull=False); a=g.params()[3]; return g.finish(col,a,glow)
def puff_mat(name,tones,light=(-.35,.45,.82),scale=1.6):
    """toon smoke: R erode, G brightness, A alpha"""
    g=G(name); er,br,_,A,rnd=g.params(); x,y,z=g.coord(); nx,ny,nz=g.geo("Normal")
    n=g.noise(x+rnd*37,y+rnd*11,z,scale,2.,.5); n2=g.noise(x+rnd*7,y,z+rnd*20,scale*2.4,1.,.5)
    l=nx*light[0]+ny*light[1]+nz*light[2]
    k=(l*.5+.5+(n2-.5)*.14+br).clamp()
    r=g.ramp(k,tones)
    a=(n*.7+n2*.3+(z*.18)-er*1.35+.12).step(0.,.02)*A
    return g.finish(r.outputs[0],a,1.)
def lit(name,col,rough=.75,metal=0.,vary=0.,spec=.3):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=tuple(col)+(1,); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    b.inputs["Specular IOR Level"].default_value=spec; return m
# ---------- loading
def load(name):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(M,name+".glb"))
    new=[o for o in bpy.data.objects if o not in before]; d={}
    for o in new:
        if o.type=="MESH":
            o.data.transform(o.matrix_world); o.parent=None; o.matrix_world=Matrix(); d[o.name.split(".")[0]]=o
    for o in new:
        if o.type!="MESH": bpy.data.objects.remove(o)
    return d
def add_uv(o,grid):
    """grid: rows[i][j] of points -> (u=i, v=j) via nearest grid point"""
    n=len(grid); m=len(grid[0]); kd=KDTree(n*m); inf=[]
    for i,r in enumerate(grid):
        for j,p in enumerate(r): kd.insert(p,len(inf)); inf.append((i/(n-1),j/(m-1)))
    kd.balance(); me=o.data; uv=me.uv_layers.new(name="UVMap") if not me.uv_layers else me.uv_layers[0]
    vv=[inf[kd.find(x.co)[1]] for x in me.vertices]
    for l in me.loops: uv.data[l.index].uv=vv[l.vertex_index]
def fx(o,mat,col=(0,0,0,0)):
    o.data.materials.clear(); o.data.materials.append(mat); o.visible_shadow=False; o.color=col; return o
def dup(o,mat=None):
    c=o.copy(); c.visible_shadow=o.visible_shadow; bpy.context.scene.collection.objects.link(c); return c
def trs(o,p,q=None,s=1.):
    s=V((s,s,s)) if isinstance(s,(int,float)) else V(s)
    o.matrix_world=Matrix.LocRotScale(V(p),q if q is not None else Quaternion(),s)
def hide(o,h): o.hide_render=bool(h)
def align_x(d): return V(d).to_track_quat("X","Z")
# ---------- stage
def stage(ground,line,horizon,zenith,sun=3.,sun_dir=(-.45,.55,.8),fog=(14,48),grid=2.,gn=.12,ground_obj=True):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine="BLENDER_EEVEE"; s.view_settings.view_transform="Raw" if False else s.view_settings.view_transform
    w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear()
    g=G.__new__(G); g.nt=nt
    x,y,z=g.coord("Generated"); n=g.noise(x*1.2,y*1.2,z*5,1.6,4.,.55)
    r=g.ramp((z*1.6+(n-.5)*.10*z.step(0.,.25)).clamp(),[(0,horizon),(.10,tuple(mix(a,b,.35) for a,b in zip(horizon,zenith))),(.6,zenith)],"B_SPLINE")
    bg=g.n("ShaderNodeBackground"); o=g.n("ShaderNodeOutputWorld"); g.link(r.outputs[0],bg.inputs[0]); g.link(bg.outputs[0],o.inputs[0])
    if ground_obj:
        d=load("ground"); gr=d["ground"]
        g=G("ground",cull=False); g.m.surface_render_method="DITHERED"
        px,py,pz=g.geo("Position"); n1=g.noise(px,py,0.,.35,4.,.6); n2=g.noise(px,py,3.,3.5,3.,.6)
        c1=ground; c2=tuple(c*(1-gn*2.2) for c in ground)
        rr=g.ramp((n1*.6+n2*.4).clamp(),[(.25,c2),(.75,c1)],"LINEAR")
        gx=((px/grid).frac()-.5).abs(); gy=((py/grid).frac()-.5).abs()
        ln=gx.max(gy).step(.488,.494)
        mx=g.n("ShaderNodeMix"); mx.data_type="RGBA"; g.link(ln*.8,mx.inputs[0]); g.link(rr.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=line+(1,)
        b=g.n("ShaderNodeBsdfPrincipled"); g.link(mx.outputs[2],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.85; b.inputs["Specular IOR Level"].default_value=.15
        em=g.n("ShaderNodeEmission"); em.inputs[0].default_value=horizon+(1,)
        dd=(px*px+py*py)._m("SQRT").step(*fog)
        ms=g.n("ShaderNodeMixShader"); oo=g.n("ShaderNodeOutputMaterial"); g.link(dd,ms.inputs[0]); g.link(b.outputs[0],ms.inputs[1]); g.link(em.outputs[0],ms.inputs[2]); g.link(ms.outputs[0],oo.inputs[0])
        gr.data.materials.clear(); gr.data.materials.append(g.m)
    l=bpy.data.lights.new("sun","SUN"); l.energy=sun; l.angle=.12; l.color=(1,.95,.88); lo=bpy.data.objects.new("sun",l); s.collection.objects.link(lo)
    lo.rotation_mode="QUATERNION"; lo.rotation_quaternion=V(sun_dir).to_track_quat("Z","Y")
    p=bpy.data.lights.new("flash","POINT"); p.energy=0; p.shadow_soft_size=.6; po=bpy.data.objects.new("flash",p); s.collection.objects.link(po)
    c=bpy.data.cameras.new("cam"); co=bpy.data.objects.new("cam",c); s.collection.objects.link(co); s.camera=co; c.clip_end=300
    return s,co,po
def look(cam,pos,tgt,roll=0.,lens=40.):
    cam.data.lens=lens; q=(V(tgt)-V(pos)).to_track_quat("-Z","Y"); cam.matrix_world=Matrix.LocRotScale(V(pos),q@Quaternion((0,0,1),roll),V((1,1,1)))
# ---------- mannequin
class Man:
    def __init__(s,parts,mats,sword=False):
        s.o={}
        def mk(k,src):
            c=parts[src].copy(); c.data=parts[src].data.copy(); bpy.context.scene.collection.objects.link(c); c.hide_render=False
            c.data.materials.clear(); c.data.materials.append(mats[MATS[src]]); s.o[k]=c
        MATS=dict(pelvis="dark",skirt="top",belt="belt",chest="top",neck="skin",head="skin",hair="hair",uarm="top",farm="wrap",fist="skin",thigh="dark",shin="dark",foot="hair",blade="steel",guard="belt",hilt="hilt",sheath="hair")
        for k in "pelvis skirt belt chest neck head hair".split(): mk(k,k)
        for k in "uarm farm fist thigh shin foot".split():
            for q in "LR": mk(k+q,k)
        s.sword=sword
        if sword:
            for k in "blade guard hilt sheath".split(): mk(k,k)
    def limb(s,k,A,B,hint):
        z=(A-B).normalized(); x=(hint-z*hint.dot(z)); x=x.normalized() if x.length>1e-4 else z.orthogonal().normalized(); y=z.cross(x)
        m=Matrix((x,y,z)).transposed().to_4x4(); m.translation=A; s.o[k].matrix_world=m; return m
    def ik(s,a,b,A,T,l1,l2,pole):
        d=T-A; L=min(d.length,(l1+l2)*.998); n=d.normalized(); T=A+n*L
        c=(l1*l1+L*L-l2*l2)/(2*l1*L); h=math.sqrt(max(0,1-c*c))*l1
        p=pole-n*pole.dot(n); p=p.normalized() if p.length>1e-4 else n.orthogonal().normalized()
        J=A+n*(c*l1)+p*h; return J,T
    def pose(s,root,yaw,P):
        """P numpy-friendly dict; see scenes"""
        R=Matrix.Translation(V(root))@Matrix.Rotation(yaw,4,"Z"); r3=R.to_3x3()
        rad=math.radians
        Mp=R@Matrix.Translation(V(P["pel"]))@Matrix.Rotation(rad(P["pyaw"]),4,"Z")@Matrix.Rotation(rad(P["plean"]),4,"Y")
        s.o["pelvis"].matrix_world=Mp; s.o["belt"].matrix_world=Mp@Matrix.Translation(V((0,0,.05)))
        s.o["skirt"].matrix_world=R@Matrix.Translation(V(P["pel"]))@Matrix.Rotation(rad(P["pyaw"]),4,"Z")@Matrix.Translation(V((0,0,.09)))@Matrix.Rotation(rad(P["plean"]*.8+P.get("flap",0)),4,"Y")@Matrix.Translation(V((0,0,-.03)))
        Mc=Mp@Matrix.Translation(V((0,0,.1)))@Matrix.Rotation(rad(P["cyaw"]),4,"Z")@Matrix.Rotation(rad(P["clean"]),4,"Y")
        s.o["chest"].matrix_world=Mc
        Mn=Mc@Matrix.Translation(V((.0,0,.42)))@Matrix.Rotation(rad(-(P["plean"]+P["clean"])*.35),4,"Y"); s.o["neck"].matrix_world=Mn
        hp=Mn@V((0,0,.085)); Mh=Matrix.Translation(hp)@(r3@Matrix.Rotation(rad(P["hyaw"]),3,"Z")@Matrix.Rotation(rad(P["hpit"]),3,"Y")).to_4x4()
        s.o["head"].matrix_world=Mh; s.o["hair"].matrix_world=Mh
        for q,sg in (("L",1),("R",-1)):
            A=Mc@V((0,.205*sg,.335)); T=R@V(P["h"+q]); pole=r3@V(P["e"+q])
            J,T=s.ik(None,None,A,T,.29,.25,pole)
            s.limb("uarm"+q,A,J,pole); s.limb("farm"+q,J,T,pole)
            d=(T-J).normalized(); s.limb("fist"+q,T,T+d,pole); s.o["fist"+q].matrix_world=s.o["fist"+q].matrix_world
            A=Mp@V((0,.09*sg,-.05)); ft=V(P["f"+q]); T=R@(ft+V((0,0,.075))); pole=r3@V((1,.22*sg,.1))
            J,T=s.ik(None,None,A,T,.44,.42,pole)
            s.limb("thigh"+q,A,J,pole); s.limb("shin"+q,J,T,pole)
            fp=P["t"+q]; s.o["foot"+q].matrix_world=Matrix.Translation(T)@(r3@Matrix.Rotation(rad(fp[0]),3,"Z")@Matrix.Rotation(rad(fp[1]),3,"Y")).to_4x4()
            if q=="R": hand=T
        if s.sword:
            hr=s.o["fistR"].matrix_world@V((0,0,-.05)); x=(r3@V(P["sd"])).normalized(); e=r3@V(P["se"]); z=-(e-x*e.dot(x)).normalized(); y=z.cross(x)
            m=Matrix((x,y,z)).transposed().to_4x4(); m.translation=hr-x*P.get("grip",.03)
            for k in ("blade","guard","hilt"): s.o[k].matrix_world=m
            s.swordm=m; sh=Mp@Matrix.Translation(V((.13,.185,.06))); x=(Mp.to_3x3()@V((-.93,.12,-.30))).normalized(); z=V((0,0,1)); z=(z-x*z.dot(x)).normalized(); y=z.cross(x)
            m2=Matrix((x,y,z)).transposed().to_4x4(); m2.translation=sh.translation; s.o["sheath"].matrix_world=m2; s.sheathm=m2
            s.o["blade"].hide_render=P.get("inS",0)>.5
def lerp_pose(K,t):
    """K: [(time,pose,ease)] ease = power for ease-out into that key, None smooth"""
    if t<=K[0][0]: return dict(K[0][1])
    for a,b in zip(K,K[1:]):
        if t<=b[0]:
            s=(t-a[0])/(b[0]-a[0]); s=s*s*(3-2*s) if b[2] is None else out(s,b[2]); r={}
            for k,x in a[1].items():
                y=b[1][k]; r[k]=tuple(p+(q-p)*s for p,q in zip(x,y)) if isinstance(x,(tuple,list)) else x+(y-x)*s
            return r
    return dict(K[-1][1])
# ---------- frame loop
def run(name,update,nframes,fps=60):
    a=args(); s=bpy.context.scene; res=int(a.get("res",100)); smp=int(a.get("smp",24))
    s.render.resolution_x,s.render.resolution_y=1280,720; s.render.resolution_percentage=res
    s.eevee.taa_render_samples=smp; s.eevee.use_shadows=True
    s.eevee.use_raytracing=False
    s.render.image_settings.file_format="OPEN_EXR"; s.render.image_settings.color_depth="16"; s.render.image_settings.exr_codec="ZIP"; s.render.image_settings.color_mode="RGB"
    s.render.use_overwrite=True; s.render.use_file_extension=True; s.render.film_transparent=False
    od=os.path.join(WORK,name+("_"+a["tag"] if "tag" in a else "")); os.makedirs(od,exist_ok=True)
    if "list" in a: fr=[int(x) for x in a["list"].split(",")]
    else: fr=range(int(a.get("start",0)),int(a.get("end",nframes)),int(a.get("step",1)))
    import time; t0=time.time(); n=0
    for f in fr:
        meta=update(f/fps) or {}
        s.render.filepath=os.path.join(od,f"f{f:04d}.exr"); bpy.ops.render.render(write_still=True)
        json.dump(meta,open(os.path.join(od,f"f{f:04d}.json"),"w")); n+=1
    print("RENDERED",n,"in",round(time.time()-t0,1),"s")

