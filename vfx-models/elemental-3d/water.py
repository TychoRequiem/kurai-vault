# WATER BALL scene: blender -b --python water.py -- <outdir> <scale%> <samples> <start:end:step or frame,frame>
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from water_path import *
import time
A=sys.argv[sys.argv.index("--")+1:]; OUTD,SCALE,SAMP,FR=A[0],int(A[1]),int(A[2]),A[3]; os.makedirs(OUTD,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; link=sc.collection.objects.link
SUN=Vector((-.50,.62,.60)).normalized()                                                  # sun sits behind and left: water lights up from inside
HZ="d8c3ae"; Tn=Matrix.Translation
def setp(o,**k):
    for a,b in k.items(): o[a]=float(b)
    o.update_tag()
def vm(g,op,a,b=None):
    x=g.n("ShaderNodeVectorMath",operation=op); g.put(x.inputs[0],a)
    if b is not None: g.put(x.inputs[1],b)
    return x.outputs[1] if op in("DOT_PRODUCT","LENGTH","DISTANCE") else x.outputs[0]
def raytraced(m,rough=False):
    for a,v in (("use_raytrace_refraction",True),("use_screen_refraction",True),("thickness_mode",'SLAB')):
        try: setattr(m,a,v)
        except Exception: pass
# ---------- water ----------
def water_mat():
    g=G("water"); raytraced(g.m); th=g.attr("th","GEOMETRY"); fm=g.attr("fm","GEOMETRY"); fl=g.attr("fl","GEOMETRY","Vector"); fade=1.
    geo=g.n("ShaderNodeNewGeometry"); wob=g.n("ShaderNodeTexNoise"); g.put(wob.inputs["Vector"],fl); wob.inputs["Scale"].default_value=2.6; wob.inputs["Detail"].default_value=1.
    bp=g.n("ShaderNodeBump"); bp.inputs["Strength"].default_value=.30; bp.inputs["Distance"].default_value=.22; g.put(bp.inputs["Height"],wob.outputs[0]); N=bp.outputs[0]
    lw=g.n("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5; g.put(lw.inputs["Normal"],N); fc=lw.outputs["Facing"]
    V=geo.outputs["Incoming"]; ndl=vm(g,"DOT_PRODUCT",N,tuple(SUN)); refl=vm(g,"REFLECT",vm(g,"SCALE",V) if False else V,N); spec=g.mul(vm(g,"DOT_PRODUCT",refl,tuple(-SUN)),1.)
    # what you see through it, tinted by how much water the ray crosses
    tint=g.ramp(g.mul(th,.42),[(0,"fbffff"),(.12,"def8fa"),(.34,"a6e6ee"),(.66,"6acbe0"),(1.,"3fa6d2")],.12)
    rf=g.n("ShaderNodeBsdfRefraction"); g.put(rf.inputs["Color"],tint); rf.inputs["Roughness"].default_value=.0; rf.inputs["IOR"].default_value=1.22; g.put(rf.inputs["Normal"],N)
    # light scattered inside: deep at the core, bright teal where the sun comes through the far side
    thru=g.f("POWER",g.f("MAXIMUM",vm(g,"DOT_PRODUCT",V,tuple(-SUN)),0.),1.5); core=g.step(th,.15,1.7)
    n1=g.noise(fl,1.35,2,.5); body=g.ramp(g.add(g.add(g.mul(ndl,.26),g.mul(fc,.30)),g.add(g.mul(g.sub(n1,.5),1.0),.34)),[(0,"0f4f8a"),(.22,"1874b0"),(.44,"2aa3cd"),(.66,"5dd0e2"),(.86,"b8f3f4")],.05)
    # thin white lines that curl over the surface, thick in places and gone in others
    w1=g.n("ShaderNodeTexNoise"); g.put(w1.inputs["Vector"],fl); w1.inputs["Scale"].default_value=1.1; w1.inputs["Detail"].default_value=2.; w1.inputs["Distortion"].default_value=1.6
    wd=g.mul(g.step(g.noise(vm(g,"ADD",fl,(7.,3.,1.)),1.25,1),.40,.72),.028); ln=g.step(g.f("ABSOLUTE",g.sub(w1.outputs[0],.5)),wd,g.mul(wd,.45)); ln=g.mul(ln,g.step(th,.10,.34))
    # foam: ragged at the rims, with small holes
    vo=g.n("ShaderNodeTexVoronoi",feature='SMOOTH_F1'); g.put(vo.inputs["Vector"],geo.outputs["Position"]); vo.inputs["Scale"].default_value=5.2; vo.inputs["Smoothness"].default_value=.4
    fn=g.noise(fl,5.,3,.6); foam=g.step(g.add(fm,g.add(g.mul(g.sub(fn,.5),.75),g.mul(g.sub(vo.outputs[0],.35),-.30))),.56,.66)
    fcol=g.ramp(g.add(g.mul(ndl,.42),g.add(.46,g.mul(g.sub(fn,.5),.7))),[(0,"8fc6dd"),(.18,"c2e6ef"),(.36,"e9f9fb"),(.58,"ffffff")],.04)
    gl=g.n("ShaderNodeBsdfAnisotropic") if False else g.n("ShaderNodeBsdfGlossy"); gl.inputs[0].default_value=(1,1,1,1); gl.inputs["Roughness"].default_value=.06; g.put(gl.inputs["Normal"],N)
    em=lambda c,s=1.: (lambda e:(g.put(e.inputs[0],c),g.put(e.inputs[1],s),e.outputs[0])[2])(g.n("ShaderNodeEmission"))
    def ms(f,a,b): x=g.n("ShaderNodeMixShader"); g.put(x.inputs[0],f); g.put(x.inputs[1],a); g.put(x.inputs[2],b); return x.outputs[0]
    sh=ms(g.add(.13,g.mul(core,.36)),rf.outputs[0],em(body)); fr=g.n("ShaderNodeFresnel"); fr.inputs[0].default_value=1.36; g.put(fr.inputs["Normal"],N); sh=ms(g.mn(g.mul(fr.outputs[0],1.15),.85),sh,gl.outputs[0])
    rim=g.mul(g.step(fc,.74,.93),.62); sh=ms(rim,sh,em(lin("d8f8fb")))
    sh=ms(g.mul(ln,.88),sh,em(lin("f2feff"))); sh=ms(foam,sh,em(fcol)); hl=g.step(spec,.962,.975); sh=ms(hl,sh,em(lin("ffffff"),1.25))
    wh=g.attr("white"); sh=ms(wh,sh,em(lin("f6feff"),1.15)); tr=g.n("ShaderNodeBsdfTransparent"); sh=ms(g.attr("gone"),sh,tr.outputs[0]); o=g.n("ShaderNodeOutputMaterial"); g.put(o.inputs[0],sh); g.put(o.inputs["Thickness"],g.mn(th,1.6)) if "Thickness" in o.inputs else None; return g.m
# ---------- slate ground: joints to refract, wet sheen, ripples, caustic light under the ball ----------
NR=9; RR=np.random.default_rng(6); RING=[(BASE[0],BASE[1],T_G+.02,4.6,1.),(BASE[0]+.1,BASE[1],T_G+.34,3.7,.8)]
for i in range(NR-2): f=RR.uniform(0,TAU:=2*math.pi); q=RR.uniform(2.0,4.6); RING.append((BASE[0]+math.cos(f)*q*1.05-.4,BASE[1]+math.sin(f)*q*.9-.5,T_H+RR.uniform(.62,1.15),RR.uniform(1.5,2.4),RR.uniform(.35,.6)))
def ground_mat():
    g=G("ground"); geo=g.n("ShaderNodeNewGeometry"); pos=geo.outputs["Position"]; x,y,z=g.xyz(pos); p2=g.vec(x,y,0.)
    br=g.n("ShaderNodeTexBrick"); br.offset=.5; g.put(br.inputs["Vector"],g.vec(g.add(x,g.mul(g.sub(g.noise(p2,1.7,2),.5),.10)),g.add(y,g.mul(g.sub(g.noise(g.vec(y,x,3.),1.7,2),.5),.10)),0.))
    for a,b in (("Scale",1.),("Brick Width",3.3),("Row Height",2.1),("Mortar Size",.045),("Mortar Smooth",.25),("Bias",0.)): br.inputs[a].default_value=b
    br.inputs["Color1"].default_value=(0,0,0,1); br.inputs["Color2"].default_value=(1,1,1,1); br.inputs["Mortar"].default_value=(.5,.5,.5,1); mort=br.outputs["Fac"]
    n1=g.noise(p2,.55,4,.6); n2=g.noise(p2,4.5,3,.6); tone=g.add(g.add(g.mul(br.outputs["Color"],.20),g.mul(n1,.55)),g.mul(n2,.25)); col=g.ramp(tone,[(0,"37333a"),(.36,"454046"),(.50,"544d50"),(.64,"645b5a"),(.80,"786c66")],.06); col=g.mix(g.mul(mort,.72),col,lin("231f27"))
    wr,wl=g.attr("wr"),g.attr("wl"); dx=g.sub(x,float(BASE[0])-.25); d=g.f("SQRT",g.add(g.f("POWER",g.mul(dx,.92),2.),g.f("POWER",g.sub(y,float(BASE[1])-.2),2.))); dn=g.add(d,g.add(g.mul(g.sub(g.noise(p2,.75,3,.6),.5),2.6),g.mul(g.sub(n2,.5),.20)))
    wet=g.mul(g.step(dn,wr,g.sub(wr,.22)),wl); lip=g.mul(g.mul(g.step(dn,wr,g.sub(wr,.07)),g.step(dn,g.sub(wr,.20),g.sub(wr,.10))),wl)
    h=g.mul(n2,.02); line=None; wob=g.mul(g.sub(g.noise(p2,1.6,2),.5),.34); brk=g.noise(p2,2.6,2)
    for i,(cx,cy,_,_,_) in enumerate(RING):
        r,a=g.attr(f"r{i}"),g.attr(f"a{i}"); q=g.add(vm(g,"DISTANCE",p2,(cx,cy,0.)),wob); e=g.sub(q,r); env=g.mul(g.step(e,.25,-.05),g.step(e,-1.5,-.25)); h=g.add(h,g.mul(g.mul(g.f("SINE",g.mul(e,8.5)),env),g.mul(a,.085)))
        ww=g.mul(a,g.mul(g.step(brk,.34,.60),.085)); l=g.mul(g.step(g.f("ABSOLUTE",e),ww,g.mul(ww,.5)),g.step(a,.02,.15)); l2=g.mul(g.step(g.f("ABSOLUTE",g.add(e,.62)),g.mul(ww,.55),g.mul(ww,.2)),g.step(a,.05,.3)); l=g.mx(l,g.mul(l2,.7)); line=l if line is None else g.mx(line,l)
    # caustics
    cx,cy,cr,cs=[g.attr(n) for n in ("cx","cy","cr","cs")]; cd=g.f("SQRT",g.add(g.f("POWER",g.mul(g.sub(x,cx),.85),2.),g.f("POWER",g.sub(y,cy),2.))); vc=g.n("ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE',voronoi_dimensions='4D'); g.put(vc.inputs["Vector"],g.add(0,0) if False else vm(g,"ADD",p2,g.vec(g.mul(g.sub(n2,.5),.5),g.mul(g.sub(n1,.5),1.2),0.))); g.put(vc.inputs["W"],g.attr("ct")); vc.inputs["Scale"].default_value=1.55
    web=g.f("POWER",g.sub(1.,g.step(vc.outputs[0],.0,.20)),2.2); fall=g.step(cd,cr,g.mul(cr,.15)); ca=g.mul(g.mul(fall,cs),g.add(.16,web))
    b=g.n("ShaderNodeBump"); b.inputs["Strength"].default_value=.9; b.inputs["Distance"].default_value=1.; g.put(b.inputs["Height"],g.sub(h,g.mul(g.mul(mort,g.sub(1.,g.mul(wet,.75))),.05)))
    ps=g.n("ShaderNodeBsdfPrincipled"); g.put(ps.inputs["Base Color"],g.mix(wet,col,g.mix(.60,col,lin("121a2b")))); g.put(ps.inputs["Roughness"],g.sub(.72,g.mul(wet,.62))); g.put(ps.inputs["Normal"],b.outputs[0]); g.put(ps.inputs["Emission Color"],g.mix(g.mn(ca,1.),lin("000000"),lin("9fe6ee"))); ps.inputs["Emission Strength"].default_value=.75
    e=g.n("ShaderNodeEmission"); e.inputs[0].default_value=lin("d9f4f8"); m=g.n("ShaderNodeMixShader"); g.put(m.inputs[0],g.mul(g.mn(g.add(g.mul(line,.80),g.mul(lip,.10)),1.),g.mx(wet,.0))); g.put(m.inputs[1],ps.outputs[0]); g.put(m.inputs[2],e.outputs[0])
    cdn=g.n("ShaderNodeCameraData"); f=g.n("ShaderNodeEmission"); f.inputs[0].default_value=lin(HZ); m2=g.n("ShaderNodeMixShader"); g.put(m2.inputs[0],g.step(cdn.outputs["View Distance"],45.,190.)); g.put(m2.inputs[1],m.outputs[0]); g.put(m2.inputs[2],f.outputs[0]); o=g.n("ShaderNodeOutputMaterial"); g.put(o.inputs[0],m2.outputs[0]); return g.m
def toon(name,stops,grain=0.,sc_=(1,1,1)):
    g=G(name); L=g.light()
    if grain: x,y,z=g.xyz(g.n("ShaderNodeTexCoord").outputs["Object"]); L=g.add(L,g.mul(g.sub(g.noise(g.vec(g.mul(x,sc_[0]),g.mul(y,sc_[1]),g.mul(z,sc_[2])),1.,3,.6),.5),grain))
    lw=g.n("ShaderNodeLayerWeight"); return g.out(g.ramp(L,stops,.03))
def flash_mat():
    g=G("flash",True); x,y,z=g.xyz(g.n("ShaderNodeTexCoord").outputs["Object"]); r=g.f("SQRT",g.add(g.mul(x,x),g.mul(y,y))); an=g.f("ARCTAN2",y,x); s=g.attr("seed"); c=g.vec(g.mul(g.f("COSINE",an),2.6),g.mul(g.f("SINE",an),2.6),s); c2=g.vec(g.mul(g.f("COSINE",an),9.),g.mul(g.f("SINE",an),9.),s)
    ed=g.add(.20,g.add(g.mul(g.f("POWER",g.noise(c,1.,1),3.2),1.9),g.mul(g.f("POWER",g.noise(c2,1.,1),4.),1.6))); al=g.mul(g.step(r,ed,g.mul(ed,.90)),g.attr("op")); col=g.mix(g.step(g.f("DIVIDE",r,ed),.55,.95),lin("ffffff"),lin("c9f4fb")); return g.out(col,al)
KT=load("water_kit"); FGK=load("figure")
wood=toon("wood",[(0,"241a20"),(.14,"3d2a28"),(.34,"64463a"),(.60,"94694c"),(.84,"bd9168")],.22,(7,7,.9)); straw=toon("straw",[(0,"2b2024"),(.14,"4d3a32"),(.34,"7f6446"),(.60,"b3935f"),(.84,"dcc08a")],.42,(9,9,1.3)); rope=toon("rope",[(0,"2c1a20"),(.2,"5e2f2c"),(.5,"94493c"),(.8,"bf7258")],.2,(12,12,12)); fig=toon("fig",[(0,"1b1f2b"),(.12,"323848"),(.34,"596070"),(.62,"8b92a0"),(.85,"bfc4cd")])
DM={}
for n,o in KT.items():
    if n.startswith("drop"): bpy.data.objects.remove(o); continue
    o.data.materials.append(rope if n.startswith("rope") else straw if n in("body","head") else wood); DM[n]=o
P={"torso":FGK["torso"],"head":FGK["head"]}
for n in ("la","ra","ll","rl"): P[n]=bpy.data.objects.new(n,FGK["limb"].data); link(P[n])
[o.data.materials.append(fig) for o in FGK.values()]; FGK["limb"].hide_render=True
Rx=lambda a:Matrix.Rotation(a,4,'X'); Ry=lambda a:Matrix.Rotation(a,4,'Y'); Rz=lambda a:Matrix.Rotation(a,4,'Z')
def figure(t):
    """built facing +Y, turned to face +X. far arm (la) carries the ball"""
    g=ss(.0,.22,t); w=ss(.72,.92,t)*(1-ss(T_L-.02,T_L+.07,t)); th=ss(T_L-.02,T_L+.08,t)*(1-.55*ss(T_L+.35,T_L+1.0,t)); br=.02*math.sin(t*4)
    lunge=.55*th-.30*w; base=Tn((CX,0,0))@Rz(-math.pi/2)
    pel=base@Tn((0,lunge*.6,2-.16*g-.30*th-.10*w)); tor=pel@Rx(-(.10*g-.20*w+.30*th)+br)@Rz(.30*w-.42*th+.12*g)
    P["torso"].matrix_world=tor@Tn((0,0,1)); P["head"].matrix_world=tor@Tn((0,0,2))@Rz(-(.30*w-.42*th+.12*g))@Rx(.05*g+.20*th-.1*w)@Tn((0,0,.62))
    P["la"].matrix_world=tor@Tn((-1.47,0,1.72))@Rx(1.40*g+.25*th-.28*w)@Rz(.0)@Tn((0,0,-.80)); P["ra"].matrix_world=tor@Tn((1.47,0,1.72))@Ry(-.16*g)@Rx(-.45*g-.35*w-.25*th)@Tn((0,0,-.80))
    P["ll"].matrix_world=pel@Tn((-.5,0,0))@Rx(.42*g+.42*th-.1*w)@Tn((0,0,-1)); P["rl"].matrix_world=pel@Tn((.5,0,0))@Rx(-.36*g-.40*th-.05*w)@Tn((0,0,-1))
def dummy(t):
    a=t-T_H; q=.30*math.exp(-3.0*a)*math.sin(min(a*12,99)) if a>0 else 0; m=Tn((DX,0,0)); 
    for n,o in DM.items(): o.matrix_world=m@Rz(-.55) if n.startswith("base") else m@Ry(q)@Rz(-.55)
me=bpy.data.meshes.new("g"); me.from_pydata([(-400,-400,0),(400,-400,0),(400,400,0),(-400,400,0)],[],[(0,1,2,3)]); gr=bpy.data.objects.new("ground",me); link(gr); me.materials.append(ground_mat())
wme=bpy.data.meshes.new("water"); wo=bpy.data.objects.new("water",wme); link(wo); WM=water_mat(); wme.materials.append(WM); wo.visible_shadow=True
fme=bpy.data.meshes.new("fl"); fme.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); fo=bpy.data.objects.new("flash",fme); link(fo); fme.materials.append(flash_mat()); fo.visible_shadow=False; setp(fo,seed=0,op=0)
wd=bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes["Background"]
class GW(G):
    def __init__(s,t): s.t=t
g=GW(nt); dv=g.n("ShaderNodeTexCoord").outputs["Generated"]; x,y,z=g.xyz(dv); cl=g.noise(g.vec(g.mul(x,2.2),g.mul(y,2.2),g.mul(z,11.)),1.,4,.55); sk=g.ramp(g.add(z,g.mul(g.sub(cl,.5),.045)),[(0,HZ),(.018,"cbb9b2"),(.036,"aeaab6"),(.060,"8c9ab2"),(.10,"6a83a6"),(.50,"3b5078")],.009); sd=vm(g,"DOT_PRODUCT",dv,tuple(SUN)); sk=g.mix(g.mul(g.step(sd,.80,1.),.55),sk,lin("fff0d8")); g.put(bg.inputs[0],sk); bg.inputs[1].default_value=1.
def lamp(ty,en,**k):
    l=bpy.data.lights.new(ty,ty); l.energy=en; [setattr(l,a,b) for a,b in k.items()]; o=bpy.data.objects.new(ty,l); link(o); return o
sun=lamp('SUN',3.0,angle=.03); sun.rotation_euler=SUN.to_track_quat('Z','Y').to_euler(); sun.data.color=(1,.93,.84); fill=lamp('SUN',.85,angle=.5); fill.rotation_euler=Vector((.55,-.7,.45)).to_track_quat('Z','Y').to_euler(); fill.data.color=(.75,.86,1); fill.data.use_shadow=False
wl=lamp('POINT',0,shadow_soft_size=1.2); wl.data.color=(.45,.88,1); wl.data.use_shadow=False; wl.data.specular_factor=0; wl.data.transmission_factor=0; wl.data.diffuse_factor=.6
ca=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); link(ca); sc.camera=ca; ca.data.lens_unit='FOV'; ca.data.angle=math.radians(46)
sc.render.engine='BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
ev=sc.eevee; ev.taa_render_samples=SAMP; ev.use_raytracing=True
for a,v in (("ray_tracing_method",'SCREEN'),): setattr(ev,a,v)
try: ev.ray_tracing_options.resolution_scale='1'; ev.ray_tracing_options.trace_max_roughness=.5
except Exception as e: print("rt",e)
sc.render.resolution_x=1280; sc.render.resolution_y=720; sc.render.resolution_percentage=SCALE; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.compression=30; sc.render.use_persistent_data=True
def pose(i):
    t=i/FPS; eye,tg=cam(t); eye=Vector(eye); tg=Vector(tg); q=(tg-eye).to_track_quat('-Z','Y').to_matrix().to_4x4(); ca.matrix_world=Tn(eye)@q; figure(t); dummy(t); c,r,_=ball(t); a=t-T_H
    k=dict(cx=c[0]+.9*(1 if a<0 else 0),cy=c[1]-1.6,cr=3.0*max(r,.05)/1.2+.2,cs=.62*ss(.15,.7,t)*(1-ss(0,.12,a)),ct=t*1.6,wr=max(0,5.4*(1-math.exp(-2.8*max(0,t-T_G+.05))))-7.2*ss(2.72,3.44,t),wl=1.*(t>T_G-.05))
    for j,(_,_,t0,sp,am) in enumerate(RING): g_=t-t0; k[f"r{j}"]=max(0,sp*(1-math.exp(-1.1*max(0,g_)))/1.1*1.15); k[f"a{j}"]=am*math.exp(-1.7*max(0,g_))*(1-ss(.9,1.5,g_)) if g_>0 else 0
    setp(gr,**k); setp(wo,white=1. if i==F_H else .45 if i==F_H+1 else 0,gone=0)
    fo.hide_render=not(F_H<=i<=F_H+1)
    if not fo.hide_render: s=(4.7,5.6)[i-F_H]; setp(fo,seed=(3.3,8.1)[i-F_H],op=(1,.55)[i-F_H]); fo.matrix_world=Tn(Vector(HITP)+(eye-Vector(HITP)).normalized()*2.2)@q@Rz(.4*(i-F_H))@Matrix.Scale(s,4)
    wl.location=(c[0],c[1]-.3,c[2]-.2) if a<0 else (HITP[0],-1.6,3.2); wl.data.energy=260*ss(.2,.8,t)*(1 if a<0 else 5*math.exp(-9*a))
    z=np.load(W+f"\\work\\wgeo\\{i:03d}.npz"); v,f=z["v"],z["f"]; wme.clear_geometry(); wo.hide_render=not len(f)
    if len(f):
        tri=f[:,3]<0; f=np.concatenate([f[~tri],f[tri]]); nq=int((~tri).sum()); nt_=len(f)-nq; lp=np.concatenate([f[:nq].ravel(),f[nq:,:3].ravel()]); st=np.concatenate([np.arange(nq)*4,nq*4+np.arange(nt_)*3])
        wme.vertices.add(len(v)); wme.vertices.foreach_set("co",v.ravel()); wme.loops.add(len(lp)); wme.loops.foreach_set("vertex_index",lp.astype(np.int32)); wme.polygons.add(len(st)); wme.polygons.foreach_set("loop_start",st.astype(np.int32)); wme.update(calc_edges=True); wme.shade_smooth()
        for n,ty,key in (("th",'FLOAT',"value"),("fm",'FLOAT',"value"),("fl",'FLOAT_VECTOR',"vector")): wme.attributes.new(n,ty,'POINT').data.foreach_set(key,z[n].ravel())
fr=range(*map(int,FR.split(":"))) if ":" in FR else [int(x) for x in FR.split(",")]; t0=time.time()
print("REFR",[a for a in dir(WM) if "refr" in a.lower() or "thick" in a.lower()])
for i in fr: pose(i); sc.render.filepath=f"{OUTD}\\f{i:04d}.png"; bpy.ops.render.render(write_still=True)
print("RENDERED",len(list(fr)),"in",round(time.time()-t0,1))
