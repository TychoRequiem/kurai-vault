# Shared stage for the element clips: slate courtyard at dusk, clothed R6 figures, camera, sparks, render loop.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import time
A=sys.argv[sys.argv.index("--")+1:]; OUTD,SCALE,SAMP,FR=A[0],int(A[1]),int(A[2]),A[3]; os.makedirs(OUTD,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; link=sc.collection.objects.link; Tn=Matrix.Translation; FPS=30
Rx=lambda a:Matrix.Rotation(a,4,'X'); Ry=lambda a:Matrix.Rotation(a,4,'Y'); Rz=lambda a:Matrix.Rotation(a,4,'Z')
def ss(a,b,x): u=min(1,max(0,(x-a)/(b-a))); return u*u*(3-2*u)
def clamp(x): return min(1,max(0,x))
def setp(o,**k):
    for a,b in k.items(): o[a]=float(b)
    o.update_tag()
def vm(g,op,a,b=None):
    x=g.n("ShaderNodeVectorMath",operation=op); g.put(x.inputs[0],a)
    if b is not None: g.put(x.inputs[1],b)
    return x.outputs[1] if op in("DOT_PRODUCT","LENGTH","DISTANCE") else x.outputs[0]
def lamp(ty,en,col=(1,1,1),**k):
    l=bpy.data.lights.new(ty,ty); l.energy=en; l.color=col; [setattr(l,a,b) for a,b in k.items()]; o=bpy.data.objects.new(ty,l); link(o); return o
def quad(name,mat,tris=None):
    me=bpy.data.meshes.new(name); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new(name,me); link(o); me.materials.append(mat); o.visible_shadow=False; return o
HZ="8d7a78"
def sky(sun_dir=(-.5,.62,.42),sun=1.7,suncol=(1,.80,.62),amb=.55):
    wd=bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes["Background"]; g=G.__new__(G); g.t=nt
    x,y,z=g.xyz(g.n("ShaderNodeTexCoord").outputs["Generated"]); cl=g.noise(g.vec(g.mul(x,2.2),g.mul(y,2.2),g.mul(z,12.)),1.,4,.55)
    col=g.ramp(g.add(z,g.mul(g.sub(cl,.5),.05)),[(0,"a58a80"),(.03,"8f7f86"),(.065,"70708a"),(.11,"545f80"),(.20,"3d4a6b"),(.45,"28324f")],.012); az=g.f("ARCTAN2",y,x)
    for sc_,am,b,hx in ((4.,.10,.004,"73686f"),(7.5,.075,-.008,"544f5a")):                                 # far hills
        r=g.add(b,g.mul(g.f("POWER",g.noise(g.vec(g.mul(az,sc_),sc_,0.),1.,5,.55),2.),am*1.6)); col=g.mix(g.step(z,g.add(r,.0012),r),col,lin(hx))
    col=g.mix(g.step(z,.004,-.002),col,lin("4b464f")); lp=g.n("ShaderNodeLightPath"); g.put(bg.inputs[0],col); g.put(bg.inputs[1],g.add(g.mul(lp.outputs["Is Camera Ray"],1-amb),amb))
    s=lamp('SUN',sun,suncol,angle=.03); s.rotation_euler=Vector(sun_dir).to_track_quat('Z','Y').to_euler(); f=lamp('SUN',.45,(.62,.74,1),angle=.6,use_shadow=False); f.rotation_euler=Vector((.5,-.7,.5)).to_track_quat('Z','Y').to_euler()
def ground(extra=None):
    """extra(g,x,y,col,rough,noise)->(col,rough,emission,height)"""
    g=G("ground"); pos=g.n("ShaderNodeNewGeometry").outputs["Position"]; x,y,z=g.xyz(pos); p2=g.vec(x,y,0.); br=g.n("ShaderNodeTexBrick"); br.offset=.5
    g.put(br.inputs["Vector"],g.vec(g.add(x,g.mul(g.sub(g.noise(p2,1.7,2),.5),.12)),g.add(y,g.mul(g.sub(g.noise(g.vec(y,x,3.),1.7,2),.5),.12)),0.))
    for a,b in (("Scale",1.),("Brick Width",3.3),("Row Height",2.1),("Mortar Size",.055),("Mortar Smooth",.3),("Bias",0.)): br.inputs[a].default_value=b
    br.inputs["Color1"].default_value=(0,0,0,1); br.inputs["Color2"].default_value=(1,1,1,1); br.inputs["Mortar"].default_value=(.5,.5,.5,1); mort=br.outputs["Fac"]; n1=g.noise(p2,.5,4,.6); n2=g.noise(p2,4.5,4,.65)
    tone=g.add(g.add(g.mul(br.outputs["Color"],.22),g.mul(n1,.55)),g.mul(n2,.25)); col=g.ramp(tone,[(0,"2c2a33"),(.36,"3a3740"),(.50,"49444a"),(.64,"595153"),(.80,"6b605c")],.06); moss=g.mul(g.step(g.noise(p2,.32,3),.54,.68),.45); col=g.mix(moss,col,lin("3f4636")); col=g.mix(g.mul(mort,.75),col,lin("1b1a21")); rough=.78; em=lin("000000"); h=0.
    if extra: col,rough,em,h=extra(g,x,y,col,rough,n2)
    b=g.n("ShaderNodeBump"); b.inputs["Strength"].default_value=.9; b.inputs["Distance"].default_value=1.; g.put(b.inputs["Height"],g.add(h,g.sub(g.mul(n2,.035),g.mul(mort,.055))))
    ps=g.n("ShaderNodeBsdfPrincipled"); g.put(ps.inputs["Base Color"],col); g.put(ps.inputs["Roughness"],rough); g.put(ps.inputs["Normal"],b.outputs[0]); g.put(ps.inputs["Emission Color"],em); ps.inputs["Emission Strength"].default_value=1.
    f=g.n("ShaderNodeEmission"); f.inputs[0].default_value=lin("4b464f"); m=g.n("ShaderNodeMixShader"); g.put(m.inputs[0],g.mul(g.step(g.n("ShaderNodeCameraData").outputs["View Distance"],45.,260.),1.)); g.put(m.inputs[1],ps.outputs[0]); g.put(m.inputs[2],f.outputs[0]); o=g.n("ShaderNodeOutputMaterial"); g.put(o.inputs[0],m.outputs[0])
    me=bpy.data.meshes.new("g"); me.from_pydata([(-600,-600,0),(600,-600,0),(600,600,0),(-600,600,0)],[],[(0,1,2,3)]); gr=bpy.data.objects.new("ground",me); link(gr); me.materials.append(g.m); return gr
FGK=load("figure"); [setattr(o,"hide_render",True) for o in FGK.values()]
def cloth(name,hexs,sc_=7.,rough=.85,rim=None):
    g=G(name); t=g.n("ShaderNodeTexCoord").outputs["Object"]; n=g.noise(t,sc_,4,.65); w=g.noise(g.vec(g.mul(g.xyz(t)[0],30.),g.mul(g.xyz(t)[1],30.),g.mul(g.xyz(t)[2],6.)),1.,2); c=g.ramp(g.add(g.mul(n,.7),g.mul(w,.3)),[(0,hexs[0]),(.45,hexs[1]),(.60,hexs[2])],.08); ps=g.n("ShaderNodeBsdfPrincipled"); g.put(ps.inputs["Base Color"],c); ps.inputs["Roughness"].default_value=rough
    if rim: lw=g.n("ShaderNodeLayerWeight"); g.put(ps.inputs["Emission Color"],lin(rim)); g.put(ps.inputs["Emission Strength"],g.mul(g.step(lw.outputs["Facing"],.35,.8),g.attr("rim")))
    o=g.n("ShaderNodeOutputMaterial"); g.put(o.inputs[0],ps.outputs[0]); return g.m
class Fig:
    """R6 body in plain shinobi colours. pose keys: drop lean twist la ra las ras ll rl head"""
    def __init__(s,base,kind=0,rim=None):
        s.base=base; C=[dict(t=("1c2434","26314a","33415f"),v=("35402f","47553c","5b6a4a"),l=("1a2030","232c42","303c56"),k=("a9744f","c08a62","d09d74")),dict(t=("3a2622","4e332c","64443a"),v=("4c433a","62574a","7a6d5c"),l=("2b2422","3a302c","4b3f38"),k=("8f6246","a87553","ba8763"))][kind]
        M={k:cloth(f"{k}{kind}",h,rim=rim) for k,h in C.items()}; s.p={}
        for n,src,m in (("torso","torso","v"),("head","head","k"),("la","limb","t"),("ra","limb","t"),("ll","limb","l"),("rl","limb","l")): o=bpy.data.objects.new(n,FGK[src].data.copy()); link(o); o.data.materials.clear(); o.data.materials.append(M[m]); s.p[n]=o
        bm=cloth(f"band{kind}",("20232c","2b303c","3a4150")); me=FGK["head"].data.copy(); s.band=bpy.data.objects.new("band",me); link(s.band); me.materials.clear(); me.materials.append(bm); hd=G(f"plate{kind}"); ps=hd.n("ShaderNodeBsdfPrincipled"); ps.inputs["Base Color"].default_value=lin("8d949c"); ps.inputs["Metallic"].default_value=.9; ps.inputs["Roughness"].default_value=.35; o=hd.n("ShaderNodeOutputMaterial"); hd.put(o.inputs[0],ps.outputs[0])
        bpy.ops.mesh.primitive_cube_add(size=1); s.plate=bpy.context.object; s.plate.data.materials.append(hd.m)
        sk=M["k"]; s.hands=[]
        for i in range(2): o=bpy.data.objects.new("hand",FGK["limb"].data); o=bpy.data.objects.new("hand",FGK["limb"].data.copy()); link(o); o.data.materials.clear(); o.data.materials.append(sk); s.hands.append(o)
    def pose(s,drop=0,lean=0,twist=0,la=0,ra=0,las=0,ras=0,ll=0,rl=0,head=0,shift=(0,0,0),base=None):
        b=(base or s.base)@Tn(shift); pel=b@Tn((0,0,2-drop)); tor=pel@Rx(-lean)@Rz(twist); s.p["torso"].matrix_world=tor@Tn((0,0,1)); hd=tor@Tn((0,0,2))@Rz(-twist)@Rx(head)@Tn((0,0,.62)); s.p["head"].matrix_world=hd
        s.band.matrix_world=hd@Tn((0,0,.17))@Matrix.Diagonal((1.05,1.05,.27,1)); s.plate.matrix_world=hd@Tn((0,.62,.17))@Matrix.Diagonal((.62,.06,.26,1)); S=[]
        for k,x,a,sd in (("la",-1.47,la,-las),("ra",1.47,ra,ras)): m=tor@Tn((x,0,1.74))@Rx(a)@Ry(-sd)@Tn((0,0,-.78)); s.p[k].matrix_world=m; S.append(m)
        for h,m in zip(s.hands,S): h.matrix_world=m@Tn((0,0,-.80))@Matrix.Diagonal((.97,.97,.24,1))
        for k,x,a in (("ll",-.5,ll),("rl",.5,rl)): s.p[k].matrix_world=pel@Tn((x,0,0))@Rx(a)@Tn((0,0,-1))
        return S,tor
    def rim(s,v): [setp(o,rim=v) for o in s.p.values()]; [setp(o,rim=v) for o in s.hands]
cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); link(cam); sc.camera=cam; cam.data.lens_unit='FOV'; cam.data.angle=math.radians(44)
def look(eye,tg,sh=0,t=0):
    eye=Vector(eye); tg=Vector(tg)+Vector((math.sin(t*71),0,math.cos(t*83)))*sh; q=(tg-eye).to_track_quat('-Z','Y').to_matrix().to_4x4(); cam.matrix_world=Tn(eye)@q; return eye,q
class Strip:
    """one mesh rebuilt per frame from camera-facing quads; per-corner colour 'col' and across/along 'uv'"""
    def __init__(s,name,mat): s.me=bpy.data.meshes.new(name); s.o=bpy.data.objects.new(name,s.me); link(s.o); s.me.materials.append(mat); s.o.visible_shadow=False; s.V=[];s.U=[];s.C=[]
    def begin(s): s.V=[];s.U=[];s.C=[]
    def q(s,v,u,c): s.V+=[tuple(x) for x in v]; s.U+=u; s.C+=[c]*4
    def end(s):
        s.me.clear_geometry(); n=len(s.V)//4; s.o.hide_render=n==0
        if n:
            s.me.from_pydata(s.V,[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)]); s.me.attributes.new("col",'FLOAT_COLOR','POINT').data.foreach_set("color",np.array(s.C,np.float32).ravel()); s.me.attributes.new("uv",'FLOAT_VECTOR','POINT').data.foreach_set("vector",np.array(s.U,np.float32).ravel()); s.me.update()
def fleck(S,eye,p,v,sz,ln,c):
    p=Vector(p); v=Vector(v); vw=(eye-p).normalized(); al=v-vw*v.dot(vw); al=al.normalized() if al.length>1e-4 else Vector((0,0,1)); sd=al.cross(vw); S.q([p+al*ln,p+sd*sz,p-al*ln*1.4,p-sd*sz],[(0,0,0)]*4,c)
def ribbon(S,eye,P,Wd,c,cap=0.):
    """mitred strip through P; uv.x runs -1..1 across, uv.y 0..1 along"""
    n=len(P); P=[Vector(p) for p in P]; L=[];R=[]
    for i in range(n):
        d=(P[min(n-1,i+1)]-P[max(0,i-1)]); vw=(eye-P[i]).normalized(); s=d.cross(vw); s=s.normalized() if s.length>1e-6 else Vector((1,0,0)); L.append(P[i]+s*Wd[i]); R.append(P[i]-s*Wd[i])
    for i in range(n-1): S.q([L[i],R[i],R[i+1],L[i+1]],[(-1,i/(n-1),Wd[i]),(1,i/(n-1),Wd[i]),(1,(i+1)/(n-1),Wd[i+1]),(-1,(i+1)/(n-1),Wd[i+1])],c)
def emit_mat(name):
    g=G(name,True); return g.out(g.attr("col","GEOMETRY","Color"),g.attr("col","GEOMETRY","Alpha"))
def setup():
    sc.render.engine='BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'; sc.eevee.taa_render_samples=SAMP
    sc.render.resolution_x=1280; sc.render.resolution_y=720; sc.render.resolution_percentage=SCALE; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.compression=30; sc.render.use_persistent_data=True
def run(pose):
    setup(); fr=range(*map(int,FR.split(":"))) if ":" in FR else [int(x) for x in FR.split(",")]; t0=time.time()
    for i in fr: pose(i,i/FPS); sc.render.filepath=f"{OUTD}\\f{i:04d}.png"; bpy.ops.render.render(write_still=True)
    print("RENDERED",len(list(fr)),"in",round(time.time()-t0,1))
