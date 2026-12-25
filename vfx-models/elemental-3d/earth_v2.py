# EARTH wall v2 (ground-coloured rock, stone trail, cooling seams, spires): blender -b --python earth_v2.py -- sim | render <outdir> <scale%> <samples> <start:end:step or t,t,t>
import bpy, sys, os, math, random, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
A=sys.argv[sys.argv.index("--")+1:]; MODE=A[0]
FPS=60; END=5.10
T_SLAM,T_RISE,T_HIT,T_CRUM=.30,.78,2.50,3.35
HIT=Vector((2.6,1.6,6.2))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
meta=json.load(open(W+r"\models\earth_meta.json"))
from mathutils import Quaternion
Tr=Matrix.Translation
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
def ss(a,b,x): x=clamp((x-a)/(b-a)); return x*x*(3-2*x)
def eout(x,p=3.): return 1-(1-clamp(x))**p
rocks=load("earth_rocks"); frags=load("earth_fragments"); rocks.update(load("earth_spires")); frags.update(load("earth_spire_fragments")); meta["crags"]+=json.load(open(W+r"\models\earth_spires.json"))

# ---------- motion of each crag: poke, heavy shove, small overshoot, settle; then the blocked hit jolts it ----------
cr=[]
for i,c in enumerate(meta["crags"]):
    r=random.Random(i*7+3); main=c["name"].startswith("main")
    c["t0"]=T_RISE+.030*abs(c["x"])+r.uniform(0,.05)+(0 if main else .13); c["dur"]=.72 if main else .54
    c["tw"]=(r.uniform(-.10,.10),r.uniform(-.07,.07)); c["ph"]=r.uniform(0,6)
def crag_matrix(c,t):
    s=(t-c["t0"])/c["dur"]; poke=.13*eout((t-(c["t0"]-.13))/.12,2)
    e=poke+(1-poke)*(eout(s,2.7) if s>0 else 0)
    if s>0: e+=.020*math.sin(clamp((s-.55)/.9)*math.pi)*(1 if s<1.45 else 0)
    depth=(c["h"]+1.2)*(1-e); k=1-clamp(e)
    sh=.045*k*(1 if s>-.2 else 0); jx=sh*math.sin(t*140+c["ph"]); jy=sh*math.cos(t*117+c["ph"])
    h=t-T_HIT; j=0
    if h>0: j=-.30*math.exp(-h*9)*math.cos(h*30)*(1-math.exp(-h*90))*math.exp(-((c["x"]-HIT.x)/5)**2)
    piv=Vector((c["x"],c["y"],0)); rot=Matrix.Rotation(c["tw"][0]*k+j*.10,4,'X')@Matrix.Rotation(c["tw"][1]*k,4,'Y')
    return Matrix.Translation(piv+Vector((jx-c["x"]*.10*k,jy+j,-depth)))@rot@Matrix.Translation(-piv)

# ---------- crumble: rigid body simulation of the Sculta fracture cells ----------
SIM=W+r"\work\sim2.npz"
def base_low(o): return min(v.co.z for v in o.data.vertices)<-.05
if MODE=="sim":
    sc.gravity=(0,0,-46); sc.render.fps=FPS; bpy.ops.rigidbody.world_add(); rw=sc.rigidbody_world; rw.substeps_per_frame=12; rw.solver_iterations=30
    col=bpy.data.collections.new("rb"); sc.collection.children.link(col); rw.collection=col
    n=int(1.9*FPS); sc.frame_start=1; sc.frame_end=n; rw.point_cache.frame_start=1; rw.point_cache.frame_end=n
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-.5)); g=bpy.context.object; g.scale=(80,80,1); col.objects.link(g); g.rigid_body.type='PASSIVE'; g.rigid_body.friction=.9; g.rigid_body.collision_shape='BOX'
    acts=[]
    for c in meta["crags"]:
        for k,fn in enumerate(c["frags"]):
            o=frags[fn]
            if base_low(o): continue
            ctr=sum((v.co for v in o.data.vertices),Vector())/len(o.data.vertices); o.data.transform(Matrix.Translation(-ctr)); o.location=ctr; o.scale=(.64,)*3
            col.objects.link(o); b=o.rigid_body; b.type='ACTIVE'; b.collision_shape='CONVEX_HULL'; b.friction=.75; b.restitution=.05; b.mass=max(.3,sum(p.area for p in o.data.polygons)*.2); b.linear_damping=.12; b.angular_damping=.12; b.use_margin=True; b.collision_margin=.0
            rr=random.Random(fn); rel=int(clamp(.02+.20*(ctr.z/9.9 if ctr.z<3 else (1-ctr.z/9.9))+.018*abs(ctr.x)+rr.uniform(0,.12),0,.5)*FPS)+2
            # sag away from the wall plane while still held, so the pieces leave with weight instead of popping
            o.keyframe_insert("location",frame=1); o.keyframe_insert("rotation_euler",frame=1)
            d=Vector((ctr.x*.035+rr.uniform(-.1,.1),(1 if ctr.y>0 else -1)*rr.uniform(.25,.62)*(.5+ctr.z/8),-.14)); o.keyframe_insert("location",frame=max(2,rel-8))
            o.location=ctr+d; o.rotation_euler=(-d.y*.42,rr.uniform(-.20,.20),rr.uniform(-.1,.1)); o.keyframe_insert("location",frame=rel); o.keyframe_insert("rotation_euler",frame=rel)
            b.kinematic=True; b.keyframe_insert("kinematic",frame=1); b.kinematic=True; b.keyframe_insert("kinematic",frame=rel-1); b.kinematic=False; b.keyframe_insert("kinematic",frame=rel)
            acts.append((fn,o,ctr,rel))
    M=np.zeros((n,len(acts),4,4),np.float32)
    for f in range(1,n+1):
        sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get()
        for i,(fn,o,ctr,rel) in enumerate(acts):
            m=o.evaluated_get(dg).matrix_world.copy(); l,q,_=m.decompose(); M[f-1,i]=np.array(Matrix.Translation(l)@q.to_matrix().to_4x4()@Matrix.Translation(-ctr))
    bad=0
    for i,(fn,o,ctr,rel) in enumerate(acts):       # anything the solver flings gets a plain weighted fall instead
        T=np.array([(Matrix(M[f,i].tolist())@ctr)[:] for f in range(n)]); r0=math.hypot(ctr.x,ctr.y); rad=np.hypot(T[:,0],T[:,1])
        up=np.maximum.accumulate(T[:,2][::-1])[::-1]; rise=(T[:,2]-np.minimum.accumulate(T[:,2])).max()
        if rise<.9 and rad.max()<r0+4.5 and T[:,2].min()>-.4: continue
        bad+=1; rr=random.Random(i); k0=max(0,rel-2); m0=Matrix(M[k0,i].tolist()); p=m0@ctr; q0=m0.to_quaternion(); v=Vector((ctr.x*.25+rr.uniform(-1,1),(1 if ctr.y>0 else -1)*rr.uniform(1.5,3.5),0)); ax=Vector((-v.y,v.x,0)).normalized(); an=0; w=rr.uniform(1.5,3); b_=0
        for f in range(k0,n):
            M[f,i]=np.array(Tr(p)@(Quaternion(ax,an)@q0).to_matrix().to_4x4()@Tr(-ctr)); v.z-=46/FPS; p=p+v/FPS; an+=w/FPS
            if p.z<.55: p.z=.55; v=Vector((v.x*.5,v.y*.5,-v.z*.12 if b_<2 else 0)); w*=.35; b_+=1
    print("SIM fixed",bad)
    np.savez(SIM,M=M,names=[a[0] for a in acts],ctr=np.array([a[2][:] for a in acts]),rel=np.array([a[3] for a in acts]))
    P=np.array([[ (Matrix(M[f,i].tolist())@acts[i][2])[:] for i in range(len(acts))] for f in (0,20,40,60,n-1)])
    print("SIM",len(acts),"maxz",P[:,:,2].max(1).round(2),"minz",P[:,:,2].min(1).round(2),"maxr",np.hypot(P[:,:,0],P[:,:,1]).max(1).round(1)); sys.exit()

OUTD,SCALE,SAMP,FR=A[1],int(A[2]),int(A[3]),A[4]
link=sc.collection.objects.link
# ---------- materials ----------
LIGHTDIR=Vector((-.50,-.72,.72)).normalized()
OCH=["1c1318","33232a","4d3430","74503f","97705a","bf997a"]          # deep, shadow, mid brown, sandstone, ochre, sunlit
def rock_mat():
    g=G("rock"); tc=g.n("ShaderNodeTexCoord").outputs["Object"]; x,y,z=g.xyz(tc); sd=g.attr("seed")
    P=g.vec(g.add(x,sd),y,z)
    streak=g.noise(g.vec(g.add(g.mul(x,1.1),sd),g.mul(y,1.1),g.mul(z,.45)),1.0,3,.55)          # vertical brush pulls
    dab=g.noise(P,.55,2,.5); fine=g.noise(P,3.4,2,.6)
    strata=g.noise(g.vec(g.mul(x,.10),g.mul(y,.10),g.add(g.mul(z,1.5),g.mul(dab,.8))),1.0,2,.6)
    geo=g.n("ShaderNodeNewGeometry"); bump=g.n("ShaderNodeBump"); bump.inputs["Strength"].default_value=.35; bump.inputs["Distance"].default_value=.5; g.put(bump.inputs["Height"],g.add(g.mul(streak,.18),g.mul(dab,.7)))
    L=g.light(bump.outputs[0]); nz=g.xyz(geo.outputs["True Normal"])[2]; up=g.step(nz,.45,.75)
    ao=g.n("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value=1.7; ao.samples=8; aov=g.step(ao.outputs["AO"],.15,.95)
    wn=g.n('ShaderNodeTexWhiteNoise',noise_dimensions='4D'); g.put(wn.inputs['Vector'],geo.outputs['True Normal']); g.put(wn.inputs['W'],sd); facet=wn.outputs['Value']
    vz=g.n('ShaderNodeTexVoronoi'); vz.inputs['Scale'].default_value=1.; g.put(vz.inputs['Vector'],g.vec(g.add(g.mul(x,1.15),g.add(sd,g.mul(fine,.5))),g.add(g.mul(y,1.15),g.mul(fine,.4)),g.add(g.mul(z,.62),g.mul(dab,.8)))); chis=g.xyz(vz.outputs['Color'])[0]
    tone=g.add(g.mul(L,.70),g.add(g.add(g.mul(g.sub(streak,.5),.05),g.mul(g.sub(chis,.5),.17)),g.add(g.mul(g.sub(dab,.5),.36),g.add(g.mul(g.sub(strata,.5),.20),g.mul(g.sub(facet,.5),.13)))))
    tone=g.add(tone,g.mul(up,.16)); tone=g.mul(tone,g.add(.36,g.mul(aov,.64)))
    foot=g.step(g.add(z,g.mul(g.sub(dab,.5),1.6)),3.4,-.2); tone=g.sub(tone,g.mul(foot,.11))
    col=g.ramp(tone,[(0,OCH[0]),(.10,OCH[1]),(.24,OCH[2]),(.41,OCH[3]),(.60,OCH[4]),(.80,OCH[5])],.022)
    col=g.mix(g.mul(foot,.30),col,lin("35242a"))
    def edge(n):
        a,b,c=g.xyz(g.attr(n,"GEOMETRY","Vector")); return g.mn(a,g.mn(b,c))
    wear=g.noise(P,.95,2,.5); wob=g.add(g.mul(g.sub(fine,.5),.10),g.mul(g.sub(.52,wear),.42))
    e=g.step(g.add(edge("ecv"),wob),.070,.045); col=g.mix(g.mul(e,.72),col,g.mix(g.step(tone,.10,.46),lin("6a4838"),lin("c9a07c")))    # chipped, lit edges
    c=g.step(edge("ecc"),.10,.03); col=g.mix(g.mul(c,.7),col,lin("1a1015"))
    cut=g.attr("cut","GEOMETRY"); col=g.mix(g.mul(cut,.35),col,lin("5e3f34"))
    ck=g.attr("ck"); kk=edge("eck"); k=g.step(g.sub(kk,g.mul(ck,g.add(.02,g.mul(fine,.09)))),.012,-.004); k=g.mul(k,g.step(ck,0,.05)); col=g.mix(k,col,lin("120a0d"))
    ht=g.attr("heat"); vd=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); vd.inputs['Scale'].default_value=.85; g.put(vd.inputs['Vector'],g.vec(g.add(x,g.add(sd,g.mul(fine,.35))),g.add(y,g.mul(dab,.6)),g.mul(z,.75)))
    gate=g.step(g.add(g.sub(dab,.5),g.mul(ht,.62)),.12,.30); vein=g.mul(g.step(vd.outputs[0],g.mul(ht,.026),g.mul(ht,.012)),gate)
    seam=g.mul(g.step(g.add(edge("ecv"),g.mul(wob,.6)),g.mul(ht,.046),g.mul(ht,.028)),g.step(ht,.05,.35)); crev=g.mul(g.step(edge("ecc"),g.mul(ht,.12),g.mul(ht,.04)),g.step(ht,.02,.3))
    wz=g.xyz(geo.outputs["Position"])[2]; base=g.mul(g.step(g.add(wz,g.mul(g.sub(dab,.5),2.2)),1.9,-.3),g.mul(ht,.55))
    warm=g.f("MINIMUM",g.add(base,g.mul(g.step(vd.outputs[0],.22,.0),g.mul(gate,g.mul(ht,.22)))),1.); col=g.mix(warm,col,g.mix(g.step(tone,.10,.5),lin("8a3a1c"),lin("e0843c")))
    m_=g.mx(vein,g.mx(seam,crev)); col=g.mix(m_,col,g.ramp(g.add(ht,g.mul(g.sub(fine,.5),.25)),[(0,"7a2f18"),(.22,"c85a22"),(.48,"ff9c3e"),(.74,"ffdf9a"),(.93,"fff6dc")],.05))
    hot=g.mx(0,g.sub(L,1.05)); col=g.mix(g.f("MINIMUM",g.mul(hot,.5),.8),col,lin("ffe2c0"))
    return g.out(col)
def ground_mat():
    g=G("ground"); tc=g.n("ShaderNodeTexCoord").outputs["Object"]; x,y,z=g.xyz(tc)
    n1=g.noise(tc,.10,3,.5); n2=g.noise(g.vec(g.mul(x,.8),g.mul(y,1.0),0),.42,3,.55); n3=g.noise(tc,3.2,2,.6)
    L=g.light(); tone=g.add(g.mul(L,.62),g.add(g.mul(g.sub(n1,.5),.36),g.add(g.mul(g.sub(n2,.5),.13),g.mul(g.sub(n3,.5),.10))))
    col=g.ramp(tone,[(0,"1b1420"),(.13,"2c2029"),(.27,"44302f"),(.40,"5a4037"),(.55,"6e5042"),(.75,"87654f")],.035)
    im=g.n("ShaderNodeTexImage",image=bpy.data.images.load(W+r"\textures\cracks.png"),extension='EXTEND',interpolation='Cubic'); im.image.colorspace_settings.name='Non-Color'
    g.put(im.inputs[0],g.vec(g.add(g.f("DIVIDE",x,52),.5),g.add(g.f("DIVIDE",y,52),.5),0)); r,arr,ds=g.xyz(im.outputs[0])
    tn=g.attr("tc"); on=g.step(g.sub(tn,g.mul(arr,1.2)),0,.03)
    lip=g.mul(g.step(ds,.085,.05),on); col=g.mix(g.mul(lip,.75),col,g.mix(g.step(L,.15,.5),lin("50372f"),lin("957060")))
    col=g.mix(g.mul(g.step(r,.35,.65),on),col,lin("120a0d"))
    age=g.sub(tn,g.mul(arr,1.2)); hc=g.mul(g.mul(g.step(age,.42,.02),on),.78); gh=g.attr("gh"); ell=g.f("SQRT",g.add(g.f("POWER",g.f("DIVIDE",x,8.2),2),g.f("POWER",g.f("DIVIDE",y,3.7),2)))
    hc=g.f("MINIMUM",g.mx(hc,g.mul(gh,g.mul(g.step(ell,1.65,.85),.85))),1.); col=g.mix(g.mul(g.step(r,.35,.65),hc),col,g.ramp(hc,[(0,"5a2616"),(.25,"c85a22"),(.55,"ff9c3e"),(.82,"ffe3a6")],.06))
    spill=g.mul(gh,g.step(g.add(ell,g.mul(g.sub(n1,.5),.5)),1.75,.75)); col=g.mix(g.mul(spill,.42),col,g.mix(g.step(tone,.15,.5),lin("7a3a22"),lin("d98246")))
    d=g.n("ShaderNodeCameraData").outputs["View Distance"]; col=g.mix(g.step(d,34,200),col,lin("c2b0b8"))
    hot=g.mx(0,g.sub(L,1.0)); col=g.mix(g.f("MINIMUM",g.mul(hot,.35),.6),col,lin("ffe9c4"))
    return g.out(col)
PAL=[("654b40","896755","b18d74","d8b99b"),("49352f","674a3e","896553","ab8670"),("4f3731","6f4b40","91665a","ac8472")]
def puff_mat():
    g=G("puff",True); tc=g.n("ShaderNodeTexCoord").outputs["UV"]; u,v,_=g.xyz(tc); f=g.f("FLOOR",g.attr("f")); c=g.f("MODULO",f,8); r=g.f("FLOOR",g.f("DIVIDE",f,8))
    uv=g.vec(g.f("DIVIDE",g.add(u,c),8),g.f("DIVIDE",g.add(v,g.sub(7,r)),8),0)
    cols=[];al=[]
    var=g.attr("var"); C=A_=None
    for i in range(9):
        im=g.n("ShaderNodeTexImage",image=bpy.data.images.load(W+rf"\textures-v2\puff{i}.png"),extension='CLIP'); im.image.colorspace_settings.name='Non-Color'; im.image.alpha_mode='CHANNEL_PACKED'; g.put(im.inputs[0],uv)
        s=g.f("COMPARE",var,i,.5); C=g.mul(im.outputs[0],s) if C is None else g.add(C,g.mul(im.outputs[0],s)); A_=g.mul(im.outputs[1],s) if A_ is None else g.add(A_,g.mul(im.outputs[1],s))
    p=g.attr("pal"); lift=g.attr("lift"); t=g.sub(g.add(C,lift),g.mul(g.step(g.xyz(g.n('ShaderNodeNewGeometry').outputs['Position'])[2],2.8,.0),.17)); col=None
    for i,q in enumerate(PAL):
        rr=g.ramp(t,[(0,q[0]),(.24,q[1]),(.53,q[2]),(.86,q[3])],.05); col=rr if col is None else g.mix(g.f("COMPARE",p,i,.5),col,rr)
    P3=g.n('ShaderNodeNewGeometry').outputs['Position']; gz=g.add(g.xyz(P3)[2],g.mul(g.sub(g.noise(P3,1.1,2,.5),.5),1.1)); soft=g.step(gz,.08,.20)
    return g.out(col,g.mul(g.mul(g.step(A_,.15,.85),soft),g.attr("op")))
def polar(g,k,tw=0.):
    u,v,_=g.xyz(g.n("ShaderNodeUVMap",uv_map="sh").outputs[0]); a=g.add(g.mul(u,2*math.pi),g.add(g.attr("spin"),g.mul(v,tw))); return u,v,a,g.f("COSINE",a),g.f("SINE",a)
def wave_mat():
    """curling dust wave and ground swirl: brush streaks that run round the ring and erode into thin arcs"""
    g=G("wave",True); u,v,a,c,s=polar(g,1,-1.1); sd=g.attr("seed"); e=g.attr("e"); hi=g.attr("vf")
    st=g.noise(g.vec(g.mul(c,1.7),g.mul(s,1.7),g.add(g.mul(v,5.2),sd)),1.,3,.55); st2=g.noise(g.vec(g.mul(c,2.6),g.mul(s,2.6),g.add(g.mul(v,8.5),g.add(sd,9))),1.,2,.5)
    big=g.noise(g.vec(g.mul(c,.75),g.mul(s,.75),g.add(sd,3)),1.,1,.5)
    env=g.mul(g.step(v,0,.22),g.step(v,1.02,.90)); q=g.add(g.mul(st,.95),g.add(g.mul(big,.70),g.mul(v,.22)))
    al=g.step(g.sub(g.add(q,g.mul(env,.35)),g.mul(e,1.25)),.70,.72); al=g.mul(al,g.step(env,.02,.10))
    tone=g.add(g.mul(st2,.75),g.add(g.mul(v,.36),g.mul(g.sub(st,.5),.7)))
    p=g.attr("pal"); r0=g.ramp(tone,[(0,"3a2927"),(.36,"57403a"),(.56,"775a4c"),(.78,"9d7c68"),(.97,"d8bfa6")],.02); r1=g.ramp(tone,[(0,"4f3a34"),(.34,"6f5447"),(.54,"92715d"),(.76,"b99a81"),(.95,"ead7c0")],.02)
    return g.out(g.mix(p,r0,r1),g.mul(al,g.attr("op")))
def crown_mat():
    """pale splash crown / dirt streaks: spikes shoot up, then are eaten from below"""
    g=G("crown",True); u,v,a,c,s=polar(g,1); sd=g.attr("seed"); k=g.attr("k"); e=g.attr("e"); rise=g.attr("rise")
    n=g.noise(g.vec(g.mul(c,k),g.mul(s,k),sd),1.,1,.4); n2=g.noise(g.vec(g.mul(c,g.mul(k,2.7)),g.mul(s,g.mul(k,2.7)),g.add(sd,5)),1.,1,.4)
    sp=g.f("POWER",g.sub(1,g.f("ABSOLUTE",g.sub(g.mul(n,2.),1.))),7.); sp2=g.f("POWER",g.sub(1,g.f("ABSOLUTE",g.sub(g.mul(n2,2.),1.))),5.)
    h=g.add(g.attr("base"),g.add(g.mul(sp,.72),g.mul(sp2,.26))); top=g.mul(h,rise)
    al=g.step(g.sub(top,v),0,.012); al=g.mul(al,g.step(g.sub(v,g.sub(g.mul(e,g.add(h,.12)),.02)),0,.012))
    col=g.mix(g.attr("dirt"),g.mix(g.step(v,.05,.45),lin("e9d6c0"),lin("fbf3ea")),g.mix(g.step(n2,.45,.55),lin("6d3f1d"),lin("b57a30")))
    return g.out(col,g.mul(al,g.attr("op")))
def band_mat():
    """thin pale ribbon with a tapered head and tail"""
    g=G("band",True); u,v,_=g.xyz(g.n("ShaderNodeUVMap",uv_map="sh").outputs[0]); hd=g.attr("head"); ln=g.attr("len"); th=g.attr("th")
    op_=g.attr('open'); d0=g.sub(hd,u); d=g.f("DIVIDE",g.add(g.mul(op_,d0),g.mul(g.sub(1,op_),g.f("FLOORED_MODULO",d0,1.))),ln); fin=g.mx(g.sub(1,op_),g.mul(g.step(u,0,.10),g.step(u,1.,.88))); w=g.mul(g.step(d,0,.16),g.f("POWER",g.mx(0,g.sub(1,d)),.8))
    a=g.mul(u,2*math.pi); nn=g.noise(g.vec(g.mul(g.f("COSINE",a),3.),g.mul(g.f("SINE",a),3.),g.attr("seed")),1.,2,.5); w=g.mul(g.mul(w,fin),g.add(.55,g.mul(nn,.9)))
    al=g.step(g.sub(g.mul(w,th),g.f("ABSOLUTE",g.sub(g.mul(v,2),1))),0,.10); al=g.mul(al,g.step(d,1.,.99))
    return g.out(g.mix(g.step(nn,.42,.50),lin("ead2ac"),lin("fffaee")),g.mul(al,g.attr("op")))
def burst_mat():
    """white block flash: angular star plus hard ring"""
    g=G("burst",True); x,y,_=g.xyz(g.n("ShaderNodeTexCoord").outputs["UV"]); x=g.sub(g.mul(x,2),1); y=g.sub(g.mul(y,2),1); r=g.f("SQRT",g.add(g.mul(x,x),g.mul(y,y))); a=g.f("ARCTAN2",y,x)
    sc_=g.mul(g.add(g.add(g.f("DIVIDE",a,2*math.pi),.5),g.mul(g.f("SINE",g.add(g.mul(a,2),1)),.030)),15); fl=g.f("FLOOR",sc_); wn=g.n("ShaderNodeTexWhiteNoise",noise_dimensions='1D'); g.put(wn.inputs['W'],g.add(fl,g.attr("seed"))); n=wn.outputs['Value']
    ln=g.add(.42,g.mul(g.f("POWER",n,1.4),.58)); xx=g.mul(g.f("ABSOLUTE",g.sub(g.f("FRACT",sc_),.5)),2); h=g.mul(g.f("DIVIDE",ln,g.add(1,g.mul(xx,g.add(1.1,g.mul(ln,2.2))))),g.attr("rise"))    # straight tapered star spikes
    al=g.mul(g.step(g.sub(h,r),0,.012),g.step(g.sub(r,g.mul(g.attr("e"),g.add(h,.05))),0,.02))
    rr=g.f("ABSOLUTE",g.sub(r,g.attr("ring"))); ring=g.mul(g.step(rr,g.attr("th"),g.sub(g.attr("th"),.006)),g.step(n,.40,.46)); al=g.mx(al,g.mul(ring,0)); al=g.mx(al,g.mul(g.step(g.sub(g.mul(g.attr('rise'),.24),r),0,.012),g.step(g.sub(r,g.mul(g.attr('e'),.46)),0,.02)))
    return g.out(g.mix(g.step(r,.25,.75),lin("ffffff"),lin("fbe3b4")),g.mul(al,g.attr("op")))
def fig_mat():
    g=G("fig"); L=g.light(); return g.out(g.ramp(L,[(0,"1d1f29"),(.12,"343844"),(.34,"5c616e"),(.62,"8b909b"),(.85,"b9bcc4")],.03))
M=dict(rock=rock_mat(),ground=ground_mat(),puff=puff_mat(),wave=wave_mat(),crown=crown_mat(),band=band_mat(),burst=burst_mat(),fig=fig_mat())
def setp(o,**k):
    for a,b in k.items(): o[a]=float(b)
# ---------- rocks ----------
for c in meta["crags"]:
    o=rocks[c["name"]]; bv=BVHTree.FromPolygons([v.co[:] for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
    edge_attrs(o.data); o.data.materials.append(M["rock"]); sd=random.Random(c["name"]).uniform(0,50); setp(o,seed=sd,ck=0); c["o"]=o
    for fn in c["frags"]:
        q=frags[fn]; edge_attrs(q.data,bv); q.data.materials.append(M["rock"]); setp(q,seed=sd,ck=0)
Z=np.load(SIM); SM=Z["M"]; SN={str(n):i for i,n in enumerate(Z["names"])}; SC=Z["ctr"]; SR=Z["rel"]
R=random.Random(9)
def inst(src,mat,**k):
    o=bpy.data.objects.new(src.name+"_i",src.data); link(o)
    if not o.data.materials: o.data.materials.append(mat)
    setp(o,**k); return o
for n in meta["rubble"]+meta["chips"]+meta["plates"]: edge_attrs(rocks[n].data); rocks[n].data.materials.append(M["rock"]); rocks[n].hide_render=True
# boulders shoved up at the foot; plates of ground tilt outward
foot=[]
for i in range(46):
    a=2*math.pi*(i+R.uniform(-.4,.4))/46; q_=R.random()**1.4; x=(7.0+3.4*q_)*math.cos(a); y=(3.1+2.3*q_)*math.sin(a); s=R.uniform(.50,1.15)*(1-.62*q_)
    foot.append(dict(o=inst(rocks[R.choice(meta["rubble"])],M["rock"],seed=R.uniform(0,50),ck=0),p=Vector((x,y,s*.18)),s=s,rot=(R.uniform(-.5,.5),R.uniform(-.5,.5),R.uniform(0,6)),t0=T_RISE+.10+.03*abs(x)+R.uniform(0,.12),off=R.uniform(0,.35)))
plates=[]
for i in range(22):
    a=2*math.pi*(i+R.uniform(-.35,.35))/22; k=R.uniform(1.0,1.32); x=8.0*k*math.cos(a); y=3.9*k*math.sin(a); s=R.uniform(.7,1.45)
    plates.append(dict(o=inst(rocks[R.choice(meta["plates"])],M["rock"],seed=R.uniform(0,50),ck=0),p=Vector((x,y,0)),d=Vector((x*.5,y*1.4,0)).normalized(),s=s,z=R.uniform(0,6),tilt=R.uniform(.22,.62)/k,t0=T_RISE+.04+.03*abs(x)*.6+R.uniform(0,.1)))
# flying debris, stepped once and cached
deb=[]
def debris(t0,p,v,s,life,g=44.):
    o=inst(rocks[R.choice(meta["chips"]+meta["rubble"][:2])],M["rock"],seed=R.uniform(0,50),ck=0); ax=Vector((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1))).normalized(); w=R.uniform(4,13); tr=[]; p=Vector(p); v=Vector(v); an=R.uniform(0,6); b=0
    for f in range(int(life*FPS)+1):
        tr.append((p.copy(),an)); v.z-=g/FPS; p+=v/FPS; an+=w/FPS
        if p.z<s*.42 and v.z<0:
            p.z=s*.42; b+=1; v=Vector((v.x*.5,v.y*.5,-v.z*(.30 if b<3 else 0))); w*=.45
            if b>=3: v=Vector((0,0,0)); w=0
    deb.append(dict(o=o,t0=t0,tr=tr,s=s,ax=ax,life=life)); return deb[-1]
ONLY=os.environ.get('ONLY',''); puffs=[]; quad=bpy.data.meshes.new("quad"); quad.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); ul=quad.uv_layers.new(name="UVMap"); [setattr(ul.data[i],"uv",c) for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)])]
quad2=quad.copy(); quad.materials.append(M["puff"]); quad2.materials.append(M["burst"])
def puff(t0,life,p,v,size,pal=0,var=None,drag=4.5,up=0.,op=1.,rot=None,lift=0.,z=None):
    o=bpy.data.objects.new("p",quad); link(o); setp(o,f=0,var=R.randrange(6) if var is None else (R.choice([6,7,8]) if var=='s' else var),pal=pal,op=op,lift=lift); o.visible_shadow=size>1.8
    puffs.append(dict(o=o,t0=t0,life=life,p=Vector(p),v=Vector(v),s=size,k=drag,up=up,rot=(R.uniform(-3,3) if var=='s' else R.uniform(-.5,.5)) if rot is None else rot,op=op))
def rim(a,rx=7.2,ry=2.6): return Vector((rx*math.cos(a),ry*math.sin(a),0))
pal=lambda:R.choices([0,1,2],[.50,.38,.12])[0]
# A crack run-up from the hand to the wall line
for i in range(9):
    f=i/8; puff(T_SLAM+.02+.24*f,.42,(R.uniform(-.5,.5),-8.3+6.0*f,.25),(R.uniform(-2,2),2,1.5),R.uniform(.55,.95),pal())
for i in range(9):
    a=2*math.pi*i/9; puff(T_SLAM,.45,(.9*math.cos(a)+.3,-8.4+.7*math.sin(a),.2),(6*math.cos(a),5*math.sin(a),1.0),R.uniform(.5,.85),pal())
# B the ground bursts along the wall
for i in range(20):
    a=2*math.pi*(i+R.uniform(-.4,.4))/20; p=rim(a); d=Vector((math.cos(a)*.8,math.sin(a)*1.5,0)).normalized(); t=T_RISE-.10+.030*abs(p.x)+R.uniform(0,.38)
    sp=R.uniform(7,17); puff(t,R.uniform(.62,1.05),p*R.uniform(.85,1.0)+Vector((0,0,R.uniform(.2,.9))),d*sp+Vector((0,0,R.uniform(.5,5))),R.uniform(1.15,2.25)*(1.15 if abs(p.x)>5 else 1),pal(),up=.6)
for i in range(8):                                                                   # low broad billows that carry the ring outward
    a=2*math.pi*(i+R.uniform(-.4,.4))/8; p=rim(a); d=Vector((math.cos(a)*.8,math.sin(a)*1.4,0)).normalized(); puff(T_RISE+.10+.02*abs(p.x)+R.uniform(0,.16),R.uniform(.95,1.3),p+Vector((0,0,.8)),d*R.uniform(12,18)+Vector((0,0,1)),R.uniform(2.1,2.9),R.choice([0,0,1]),R.choice([4,5]),up=.5,rot=0)
# C dirt sheds off both faces while the rock climbs
for i in range(46):
    a=2*math.pi*(i+R.uniform(-.4,.4))/46; p=rim(a,7.7,3.3); d=Vector((math.cos(a)*.8,math.sin(a)*1.4,0)).normalized(); tn_=Vector((-math.sin(a)*1.5,math.cos(a)*.7,0)); h_=R.random()**1.6; puff(T_RISE+.02+.022*abs(p.x)+R.uniform(0,.50),R.uniform(.60,1.05),p*(1.08-.12*h_)+Vector((0,0,.7+5.6*h_)),d*R.uniform(2,9)+tn_*R.uniform(5,11)+Vector((0,0,R.uniform(1,5))),R.uniform(1.3,3.3)*(1-.25*h_),pal(),'s',drag=3.4,rot=R.uniform(-.9,.9)+(0 if a>math.pi else 3.1))
for i in range(22):
    x=R.uniform(-6.6,6.6); f=R.choice([-1,-1,1]); z=R.uniform(1,7.4); t=T_RISE+.10+.055*z+.02*abs(x)+R.uniform(0,.12); puff(t,R.uniform(.5,.85),(x,f*2.0,z),(x*.5+R.uniform(-2,2),f*R.uniform(4,9),R.uniform(2,8)),R.uniform(1.0,2.0),pal(),R.choice(['s','s',None]),up=-1.2,op=.95)
for i in range(12):
    x=R.uniform(-5.5,5.5); puff(T_RISE+.48+R.uniform(0,.16),R.uniform(.45,.7),(x,R.uniform(-.6,.6),9.4-.28*abs(x)*1.3),(R.uniform(-5,5),R.uniform(-4,4),R.uniform(4,9)),R.uniform(.9,1.6),0,'s',up=-2)
# E a few trickles in the hold
for i in range(0): puff(1.55+R.uniform(0,.6),.6,(R.uniform(-5,5),-2.4,R.uniform(1,5)),(0,-1.5,-3),R.uniform(.35,.6),pal(),'s',op=.9)
NF=len(puffs)
# F the blocked hit: dust thrown back over and round the wall, chips off the near face
for i in range(24):
    a=R.uniform(0,2*math.pi); d=Vector((math.cos(a),.25,math.sin(a))); puff(T_HIT+R.uniform(0,.09),R.uniform(.45,.8),HIT+Vector((0,1.6,0))+d*R.uniform(.5,2.5),d*R.uniform(5,16)+Vector((0,5,0)),R.uniform(.9,2.2),pal(),R.choice(['s',None]),drag=5.5)
for i in range(14): puff(T_HIT+.03+R.uniform(0,.08),R.uniform(.45,.7),(R.uniform(-4,5.5),-2.3,R.uniform(1.5,7.5)),(R.uniform(-2,2),-R.uniform(3,7),R.uniform(-1,3)),R.uniform(.8,1.5),pal(),'s',up=-2)
for d in puffs[NF:]: bpy.data.objects.remove(d['o'])
del puffs[NF:]
for i in range(11):
    a=-.55+2.5*(i+R.uniform(-.4,.4))/11; d=Vector((math.cos(a),0,math.sin(a))); puff(T_HIT+.06+R.uniform(0,.05),R.uniform(.55,.85),HIT+Vector((.6,3.4+R.uniform(0,1.2),-.6))+d*R.uniform(.8,2.2),d*R.uniform(5,11)+Vector((1,2,0)),R.uniform(1.5,2.5),R.choice([0,0,1]),drag=5.,up=-.6)
for i in range(16):
    a=-.6+2.6*(i+R.uniform(-.3,.3))/16; d=Vector((math.cos(a),0,math.sin(a))); puff(T_HIT+.05+R.uniform(0,.07),R.uniform(.45,.75),HIT+Vector((.6,3.4,-.4))+d*R.uniform(1.6,2.8),d*R.uniform(6,14),R.uniform(1.6,3.0),R.choice([0,1]),'s',drag=5.,up=-1,rot=a-.6)
for i in range(9):
    x=-6+12*(i+R.uniform(-.48,.48))/9; puff(T_HIT+.03+.02*abs(x-HIT.x)+R.uniform(0,.10),R.uniform(.4,.8),(x,-3.4+R.uniform(-.5,.5),R.uniform(.4,1.1)),(R.uniform(-5,5),-R.uniform(2,6),R.uniform(.5,2)),R.uniform(.8,2.2),R.choice([0,1,1]),R.choice([4,5,4,'s']),drag=5,rot=R.uniform(-1.2,1.2))
# G crumble: dust rolls out from the collapsing foot
for i in range(34):
    a=2*math.pi*(i+R.uniform(-.4,.4))/34; p=rim(a); d=Vector((math.cos(a)*.9,math.sin(a)*1.4,0)).normalized(); q=R.random(); t=T_CRUM+.16+q*.72
    puff(t,R.uniform(.60,.98),p*R.uniform(.45,1.0)+Vector((0,0,R.uniform(.3,1.6)*(1.4-q))),d*R.uniform(6,16)+Vector((0,0,R.uniform(.5,4))),R.uniform(1.3,2.5),pal(),up=.5)
for i in range(40):
    a=2*math.pi*(i+R.uniform(-.4,.4))/40; p=rim(a,7.4,3.2); d=Vector((math.cos(a)*.8,math.sin(a)*1.4,0)).normalized(); puff(T_CRUM+.25+R.uniform(0,.55),R.uniform(.55,.9),p+Vector((0,0,R.uniform(.8,3.2))),d*R.uniform(5,12)+Vector((0,0,R.uniform(1,6))),R.uniform(1.5,2.7),pal(),'s')
for i in range(18):
    x=R.uniform(-6,6); puff(T_CRUM+.04+R.uniform(0,.3),R.uniform(.45,.75),(x,R.choice([-1.8,1.8]),R.uniform(2,6.5-.4*abs(x))),(x*.6,R.uniform(-6,6),-2),R.uniform(1.2,2.2),pal(),'s',up=-3)
# debris sets, bigger ones drag small dust puffs behind them
def burst(n,t,spread,vs,vz,sz,zf=lambda:.4,yy=None,trail=.35):
    for i in range(n):
        a=2*math.pi*(i+R.uniform(-.5,.5))/n; p=rim(a,6.6,2.2); p.z=zf()
        if yy is not None: p=Vector((R.uniform(-5,5.5),yy,p.z)); d=Vector((R.uniform(-.5,.5),-1,0))
        else: d=Vector((math.cos(a)*.75,math.sin(a)*1.4,0)).normalized()
        s=R.uniform(*sz); t0=t+.030*abs(p.x)*(yy is None)+R.uniform(0,spread); q=debris(t0,p,d*R.uniform(*vs)+Vector((0,0,R.uniform(*vz))),s,R.uniform(1.1,1.6))
        if R.random()<trail and s>.22:
            for f in range(3,24,4): puff(t0+f/FPS,.34,q["tr"][f][0],(0,0,.5),s*R.uniform(1.0,1.5)*(1-f/40),pal())
burst(44,T_RISE-.02,.32,(4,13),(12,25),(.12,.46)); burst(15,T_HIT+.02,.05,(4,11),(1,9),(.10,.30),lambda:R.uniform(2,7.5),-2.2,.2); burst(26,T_CRUM+.15,.6,(3,9),(4,12),(.12,.40),lambda:R.uniform(.5,3))
# stones break out of the ground in a run from the hand to the wall line and stay there as rubble
trail=[]; TR=random.Random(5)
def trail_t(y): return T_SLAM+.02+.44*((y+8.0)/5.4)**.9
for i in range(118):
    f=(i+TR.uniform(-.4,.4))/118; f=clamp(f); y=-8.0+5.4*f; wd_=.45+3.6*f**1.5; x=.3+.9*math.sin(math.pi*min(f*1.1,1))+TR.gauss(0,.45)*wd_+.35*math.sin(y*1.7); big=TR.random()
    sz=(.16+.46*big**2.2)*(.75+.6*f); src=TR.choice(meta["plates"] if big>.45 and TR.random()<.55 else meta["chips"]+meta["rubble"][:3]); n_=Vector((x-.3+TR.uniform(-.4,.4),TR.uniform(-.5,.8),0))
    trail.append(dict(o=inst(rocks[src],M["rock"],seed=TR.uniform(0,50),ck=0,heat=0),p=Vector((x+n_.x*.7,y+n_.y*.7,sz*.20)),q=Vector((x*.8+.06,y,-.5*sz)),s=sz,t0=trail_t(y)+TR.uniform(0,.05),T=TR.uniform(.30,.52)*(1.1 if big<.5 else .85),h=TR.uniform(.7,3.4)*(1.25-.6*big),r=(TR.uniform(-.45,.45),TR.uniform(-.45,.45),TR.uniform(0,6)),w=TR.uniform(-6,6),ax=Vector((TR.uniform(-1,1),TR.uniform(-1,1),.2)).normalized()))
for i in range(12):
    f=i/11; y=-7.8+5.2*f; puff(trail_t(y),TR.uniform(.45,.7),(.3+TR.uniform(-.6,.6)*(1+f),y,.5),(TR.uniform(-4,4),1.5,TR.uniform(2,4)),TR.uniform(.8,1.4)*(1+.4*f),TR.choice([0,1]),TR.choice(['s','s',4]),rot=TR.uniform(-.5,.5))
# sparks: tiny hot flecks, one mesh rebuilt per frame
spk=[]
def spark(t0,p,v,life,sz): spk.append((t0,Vector(p),Vector(v),life,sz))
for i in range(80):
    y=-8.0+5.4*TR.random(); spark(trail_t(y)+TR.uniform(0,.06),(.3+TR.uniform(-.7,.7),y,.2),(TR.uniform(-4,4),TR.uniform(-2,4),TR.uniform(5,15)),TR.uniform(.30,.70),TR.uniform(.030,.062))
for i in range(210):
    a=TR.uniform(0,2*math.pi); d=Vector((math.cos(a)*.8,math.sin(a)*1.3,0)); spark(T_RISE+TR.random()**1.6*.42,rim(a,6.6,2.7)+Vector((0,0,TR.uniform(.1,2.5))),d*TR.uniform(2,12)+Vector((0,0,TR.uniform(8,25))),TR.uniform(.40,1.05),TR.uniform(.035,.080))
for i in range(46):
    a=TR.uniform(-.7,2.4); d=Vector((math.cos(a),TR.uniform(-.2,.4),math.sin(a))); spark(T_HIT+TR.uniform(0,.03),HIT+Vector((.6,1.4,0))+d*1.5,d*TR.uniform(12,30),TR.uniform(.22,.50),TR.uniform(.03,.065))
sme=bpy.data.meshes.new("sparks"); so=bpy.data.objects.new("sparks",sme); link(so); so.visible_shadow=False; gk_=G("spark",True); gk_.out(gk_.attr("col","GEOMETRY","Color")); sme.materials.append(gk_.m)
SC_=[lin("fff4d6"),lin("ffc566"),lin("f07a2c"),lin("8a341a")]
def sparks(t,cp):
    V=[];C=[]
    for t0,p,v,life,sz in spk:
        a=t-t0; q=a/life
        if not 0<=q<1: continue
        k=2.6; e=math.exp(-k*a); P_=p+v*((1-e)/k)+Vector((0,0,-9*a*a)); ve=v*e+Vector((0,0,-18*a))
        if P_.z<.03: continue
        vw=(cp-P_).normalized(); al=ve-vw*ve.dot(vw); sp_=al.length; al=al/sp_ if sp_>1e-4 else Vector((0,0,1)); sd_=al.cross(vw); z_=sz*(1-.65*q**2); L_=z_*1.1+min(.34,sp_*.016)
        V+=[P_+al*L_,P_+sd_*z_*.55,P_-al*L_*1.5,P_-sd_*z_*.55]; u=q*2.999; j=int(u); w=u-j; C.append([SC_[j][n]*(1-w)+SC_[j+1][n]*w for n in range(3)]+[1])
    sme.clear_geometry(); vis(so,bool(V))
    if V:
        sme.from_pydata([x[:] for x in V],[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(C))]); at=sme.attributes.new("col",'FLOAT_COLOR','FACE'); at.data.foreach_set("color",[c for x in C for c in x]); sme.update()
# ---------- shell layers ----------
SJ=json.load(open(W+r"\models\vfx_shells.json")); shells=load("vfx_shells")
for n,o in shells.items(): shell_uv(o,SJ[n]); o.hide_render=True
fx=[]
def shell(kind,mat,fn,t0,life,**k):
    me=shells[kind].data.copy(); me.materials.append(M[mat]); o=bpy.data.objects.new(kind,me); link(o); setp(o,**{**dict(seed=R.uniform(0,40),op=1,spin=0,e=0),**k}); o.visible_shadow=False; fx.append(dict(o=o,fn=fn,t0=t0,life=life)); return o
def S3(x,y,z,p=(0,0,0),rz=0): return Matrix.Translation(p)@Matrix.Rotation(rz,4,'Z')@Matrix.Diagonal((x,y,z,1))
# pale splash crowns (about 0.25 s, like the references) and dirt streaks up the faces
def crown(rx,ry,h,t0,life,grow=.30,**k):
    def fn(o,q,t): g=eout(q,2.2); setp(o,rise=eout(q/.40,2.4),e=ss(.34,1,q)*1.12,op=k.get('op',1)*(1-ss(.48,.78,q))); return S3(rx*(1+grow*g),ry*(1+grow*1.7*g),h*(.85+.15*g))
    shell("crown","crown",fn,t0,life,rise=0,**k)
crown(7.5,3.0,4.6,T_RISE+.05,.30,k=3.6,base=.14,dirt=0,op=.88); crown(8.0,3.4,2.2,T_RISE+.11,.34,.55,k=5.,base=.12,dirt=0,op=.8)


# curling dust waves
def wave(r0,r1,ry,h,t0,life,spin,e0=.12,**k):
    def fn(o,q,t): g=eout(q,2.8); r=r0+(r1-r0)*g; setp(o,spin=spin*eout(q,1.8),e=max(e0+(1.02-e0)*q**1.25,1.05*(1-ss(-.05,.16,q)))); return S3(r,ry*r,h*(.55+.9*ss(0,.35,q))*(1-.35*q))
    shell("wave","wave",fn,t0,life,vf=0,**k)
wave(6.4,10.6,.52,5.2,T_RISE+.05,1.05,3.4,pal=1); wave(7.2,10.0,.50,8.2,T_RISE+.34,1.0,3.2,.34,pal=0); wave(7.0,12.0,.56,3.0,T_RISE+.50,1.05,3.0,.30,pal=1); wave(6.4,11.5,.55,4.2,T_RISE+.14,1.25,2.9,pal=0); wave(6.0,9.4,.50,6.6,T_RISE+.24,.95,2.1,.22,pal=0)
wave(6.2,11.0,.56,4.6,T_CRUM+.36,1.05,2.2,pal=1); wave(6.8,11.8,.58,3.6,T_CRUM+.48,1.12,2.6,.16,pal=0)
def disc(r0,r1,ry,t0,life,spin,p=(0,0,0),**k):
    def fn(o,q,t): r=r0+(r1-r0)*eout(q,2.6); setp(o,spin=spin*eout(q,1.6),e=max(.10+.92*q,1.05*(1-ss(-.05,.17,q)))); return S3(r,r*ry,2.,p)
    shell("disc","wave",fn,t0,life,vf=0,**k)
disc(5.6,11.2,.60,T_RISE+.04,1.1,2.6,pal=0); disc(1.0,2.6,.9,T_SLAM,.5,2.,(.6,-8.3,0),pal=0); disc(6.4,11.2,.62,T_CRUM+.34,1.1,2.3,pal=0)
# thin pale rings that spiral up round the rock, then widen and thin out
def ringfx(kind,rx,ry,z0,z1,h,t0,life,h0,turn,ln,g=.22,tilt=(0,0),th=1.,**k):
    def fn(o,q,t):
        e=eout(q,2.3); setp(o,head=h0+turn*eout(q,1.7),len=ln*(.35+.65*ss(0,.25,q)),th=th*(1-ss(.35,1,q))*ss(0,.10,q)); return Matrix.Translation((0,0,z0+(z1-z0)*e))@Matrix.Rotation(tilt[0],4,'X')@Matrix.Rotation(tilt[1],4,'Y')@S3(rx*(1+g*e),ry*(1+g*1.8*e),h)
    shell(kind,"band",fn,t0,life,head=0,len=1,th=1,open=float(kind=='helix'),**k)
ringfx("helix",7.7,3.1,.2,1.0,8.4,T_RISE+.16,1.05,.0,1.55,.62,th=.46); ringfx("helix",8.3,3.6,.0,.6,6.6,T_RISE+.30,1.05,.0,1.5,.50,th=.34)
ringfx("band",7.9,3.3,.8,6.9,.62,T_RISE+.14,.85,.0,.8,.88,tilt=(.05,.05)); ringfx("band",8.3,3.6,.5,4.2,.42,T_RISE+.24,.95,.45,.9,.80,tilt=(-.05,-.04)); ringfx("band",8.0,3.4,.4,2.0,.34,T_RISE+.34,1.0,.7,1.0,.75)
ringfx("band",8.6,4.4,.12,.12,.26,T_RISE+.10,.70,.2,.6,.97,g=.42); ringfx("band",8.2,4.2,.12,.12,.24,T_HIT+.02,.55,.1,.4,.97,g=.46); ringfx("band",8.4,4.4,.12,.12,.26,T_CRUM+.50,.70,.5,.5,.97,g=.42)
# hit flash
bst=bpy.data.objects.new("burst",quad2); link(bst); setp(bst,seed=3.7,op=1,rise=0,e=0,ring=0,th=0); bst.visible_shadow=False
# incoming attack: a plain pale streak, just enough to show the block
stk=bpy.data.objects.new("streak",quad2.copy()); link(stk); gs=G("streak",True); x,y,_=gs.xyz(gs.n("ShaderNodeTexCoord").outputs["UV"]); hh=gs.mul(gs.f("POWER",x,1.3),gs.step(x,1.,.93)); gs.out(lin("fff6e2"),gs.step(gs.sub(hh,gs.f("ABSOLUTE",gs.sub(gs.mul(y,2),1))),0,.05)); stk.data.materials.clear(); stk.data.materials.append(gs.m); stk.visible_shadow=False
# ---------- figure ----------
fg=load("figure"); [q.data.materials.append(M["fig"]) for q in fg.values()]
P={"torso":fg["torso"],"head":fg["head"]}
for n in ("la","ra","ll","rl"): P[n]=bpy.data.objects.new(n,fg["limb"].data); link(P[n])
fg["limb"].hide_render=True
Tn=Matrix.Translation; Rx=lambda a:Matrix.Rotation(a,4,'X')
def figure(t):
    ant=ss(.0,.14,t)*(1-ss(.16,.28,t)); c=ss(.14,.29,t)*(1-ss(.95,1.55,t)); br=ss(T_HIT,T_HIT+.05,t)*(1-ss(T_HIT+.15,T_HIT+.7,t)); idle=.02*math.sin(t*3.2)
    c=c*(1+.05*math.sin(clamp((t-.29)/.2)*math.pi)); base=Tn((0,-10.0,0))@Matrix.Rotation(-.0,4,'Z')
    pel=base@Tn((0,.15*c-.12*br,2-.82*c+.10*ant-.12*br)); tor=pel@Rx(-(1.05*c-.16*ant+.10*br+idle))
    P["torso"].matrix_world=tor@Tn((0,0,1)); P["head"].matrix_world=tor@Tn((0,0,2))@Rx(.62*c-.1*ant)@Tn((0,0,.62))
    P["ra"].matrix_world=tor@Tn((1.47,0,1.75))@Rx(1.10*c+2.5*ant+.5*br+.05)@Tn((0,0,-.78)); P["la"].matrix_world=tor@Tn((-1.47,0,1.75))@Rx(.45*c+.7*ant+.9*br-.03)@Tn((0,0,-.78))
    P["ll"].matrix_world=pel@Tn((-.5,0,0))@Rx(.92*c+.25*br)@Tn((0,0,-1)); P["rl"].matrix_world=pel@Tn((.5,0,0))@Rx(-.95*c-.30*br)@Tn((0,0,-1))
# ---------- ground, sky, light, camera ----------
me=bpy.data.meshes.new("g"); me.from_pydata([(-400,-400,0),(400,-400,0),(400,400,0),(-400,400,0)],[],[(0,1,2,3)]); gr=bpy.data.objects.new("ground",me); link(gr); me.materials.append(M["ground"]); setp(gr,tc=0,gh=0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=390,segments=64,ring_count=32); sky=bpy.context.object; sky.visible_shadow=False; g=G("sky"); x,y,z=g.xyz(g.n("ShaderNodeTexCoord").outputs["Object"]); el=g.f("DIVIDE",z,390)
cl=g.noise(g.vec(g.mul(x,.006),g.mul(y,.006),g.mul(z,.030)),1.,4,.55); col=g.ramp(g.add(el,g.mul(g.sub(cl,.5),.10)),[(0,"c2b0b8"),(.055,"b0a2b6"),(.12,"958fb0"),(.22,"787aa3"),(.40,"5f6592")],.05); sky.data.materials.append(g.out(col))
wd=bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes["Background"].inputs[0].default_value=(.16,.16,.16,1)
def lamp(ty,en,**k):
    l=bpy.data.lights.new(ty,ty); l.energy=en; [setattr(l,a,b) for a,b in k.items()]; o=bpy.data.objects.new(ty,l); link(o); return o
sun=lamp('SUN',2.75,angle=.03); sun.rotation_euler=LIGHTDIR.to_track_quat('Z','Y').to_euler()
fl1=lamp('POINT',0,shadow_soft_size=.6); fl2=lamp('POINT',0,shadow_soft_size=1.); fl2.data.color=(1,.62,.30); fl2.data.use_shadow=False; fl1.location=HIT+Vector((0,2.6,.5)); fl2.location=(0,-5.5,.8)
cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); link(cam); sc.camera=cam; cam.data.lens_unit='FOV'; cam.data.angle=math.radians(46)
def shake(t):
    a=.10*math.exp(-max(0,t-T_SLAM)*12)*(t>T_SLAM)+.17*ss(T_RISE-.05,T_RISE+.1,t)*math.exp(-max(0,t-T_RISE-.35)*4.5)+.26*(t>T_HIT)*math.exp(-max(0,t-T_HIT)*9)+.12*ss(T_CRUM+.2,T_CRUM+.5,t)*math.exp(-max(0,t-T_CRUM-.7)*4)
    return Vector((math.sin(t*61)+.5*math.sin(t*97+1),0,math.sin(t*73+2)+.5*math.sin(t*109)))*a*.55
def camera(t):
    f=ss(-.4,END+.3,t); az=math.radians(41-6*f); d=32.8-1.6*f; tgt=Vector((1.0,-2.4,3.9)); pos=Vector((math.sin(az)*d,-math.cos(az)*d-2.3,7.4-.5*f)); sh=shake(t)
    q=(tgt-pos).to_track_quat('-Z','Y'); cam.matrix_world=Tn(pos)@q.to_matrix().to_4x4()@Tn((sh.x*.5,sh.z*.5,0)); return q.to_matrix().to_4x4()
# ---------- render settings ----------
sc.render.engine='BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
sc.eevee.taa_render_samples=SAMP; sc.render.resolution_x=1280; sc.render.resolution_y=720; sc.render.resolution_percentage=SCALE; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.compression=30; sc.render.use_persistent_data=True
HIDE=Matrix.Diagonal((0,0,0,1))
i_=lambda fn: fn in SN
def vis(o,b):
    if o.hide_render==b: o.hide_render=not b
def pose(t):
    face=camera(t); setp(gr,tc=max(0,t-T_SLAM-.01),gh=ss(T_RISE-.10,T_RISE+.06,t)*(1-ss(T_RISE+.28,T_RISE+.85,t))); gr.update_tag(); figure(t)
    sf=(t-T_CRUM)*FPS; split=t>=T_HIT; sink=ss(T_CRUM+.86,T_CRUM+1.42,t)
    for c in meta["crags"]:
        c['o']['heat']=float(ss(c['t0']-.14,c['t0']-.02,t)*(1-ss(c['t0']+.12,c['t0']+.62,t))**1.25); c['o'].update_tag()
        m=crag_matrix(c,t); vis(c["o"],not split and t>T_RISE-.15); c["o"].matrix_world=m
        for fn in c["frags"]:
            q=frags[fn]; vis(q,split and (sink<1 or i_(fn)))
            if not split: continue
            i=SN.get(fn); ctr=Vector(SC[i]) if i is not None else None
            dh=((ctr-HIT).length if ctr else 7); ck=.55*ss(0,.10,t-T_HIT-dh*.012)*clamp(1.35-dh/7.5)+ss(T_CRUM-.30,T_CRUM+.02,t)*1.0
            setp(q,ck=min(ck,1.3)*(1-ss(T_CRUM+.12,T_CRUM+.40,t))); q.update_tag()
            if i is None: q.matrix_world=Tn((0,0,-3.2*ss(T_CRUM+.62,T_CRUM+1.35,t)))@m
            elif sf<0: q.matrix_world=m
            else:
                k=min(sf,len(SM)-1.001); a=int(k); mm=Matrix(SM[a,i].tolist()); q1=mm@ctr; dv=Vector((q1.x-ctr.x,q1.y-ctr.y,0)); ln=dv.length; mm=Tn(dv*((4.2*math.tanh(ln/4.2)/ln if ln>1e-4 else 1)-1))@mm; st=.0+.35*(random.Random(fn).random()); s2=ss(T_CRUM+.80+st*.6,T_CRUM+1.15+st,t)
                q.matrix_world=Tn((0,0,-.30*s2))@mm@Tn(ctr)@Matrix.Scale(1-.42*s2,4)@Tn(-ctr)
    end=lambda off:1-ss(T_CRUM+.75+off,T_CRUM+1.15+off,t)
    for d in foot:
        e=eout((t-d["t0"])/.34,2.4); k=e; vis(d["o"],k>0); d["o"].matrix_world=Tn(d["p"]+Vector((0,0,-1.4*d["s"]*(1-k))))@Matrix.Rotation(d["rot"][2],4,'Z')@Matrix.Rotation(d["rot"][0]+.6*(1-e),4,'X')@Matrix.Rotation(d["rot"][1],4,'Y')@Matrix.Scale(d["s"],4)
    for d in trail:
        a=t-d["t0"]; vis(d["o"],a>0)
        if a<=0: continue
        k=clamp(a/d["T"]); b2=clamp((a-d["T"])/.16); p=d["q"].lerp(d["p"],1-(1-k)**1.5); p.z+=d["h"]*4*k*(1-k)+.10*d["h"]*4*b2*(1-b2)*(b2>0); d["o"]["heat"]=float(max(0,1-a/.55)**1.3*.95); d["o"].update_tag()
        d["o"].matrix_world=Tn(p)@Matrix.Rotation(d["w"]*(1-k),4,d["ax"])@Matrix.Rotation(d["r"][2],4,'Z')@Matrix.Rotation(d["r"][0],4,'X')@Matrix.Rotation(d["r"][1],4,'Y')@Matrix.Scale(d["s"]*(.55+.45*min(1,k*4)),4)
    sparks(t,cam.matrix_world.translation)
    for d in plates:
        e=eout((t-d["t0"])/.26,2.6); e+=.12*math.sin(clamp((t-d["t0"])/.5)*math.pi); k=e*(1-.55*ss(T_CRUM+.55,T_CRUM+1.1,t)); vis(d["o"],k>0.001); ax=Vector((0,0,1)).cross(d["d"]); d["o"].matrix_world=Tn(d["p"]+Vector((0,0,.03+.34*d["s"]*k-.12*(1-k))))@Matrix.Rotation(-d["tilt"]*k,4,ax)@Matrix.Rotation(d["z"],4,'Z')@Matrix.Scale(d["s"],4)
    for d in deb:
        f=(t-d["t0"])*FPS; on=0<=f<len(d["tr"])-1; vis(d["o"],on)
        if on: a=int(f); w=f-a; p=d["tr"][a][0].lerp(d["tr"][a+1][0],w); an=d["tr"][a][1]*(1-w)+d["tr"][a+1][1]*w; s=d["s"]*(1-ss(.78,1,f/len(d["tr"])))*ss(-1,2,f); d["o"].matrix_world=Tn(p)@Matrix.Rotation(an,4,d["ax"])@Matrix.Scale(max(s,.001),4)
    for d in puffs:
        q=(t-d["t0"])/d["life"]; on=0<=q<1 and ONLY!='shell'; vis(d["o"],on)
        if on:
            a=t-d["t0"]; p=d["p"]+d["v"]*((1-math.exp(-d["k"]*a))/d["k"])+Vector((0,0,d["up"]*a)); o=d["o"]; r=d["s"]; p.z=max(p.z,r*.42); setp(o,f=min(63,q*64),op=d['op']*(.95-.95*ss(.62,.97,q))); o.update_tag(); o.matrix_world=Tn(p)@face@Matrix.Rotation(d["rot"]*(.4+.6*q),4,'Z')@Matrix.Scale(r*1.12,4)
    for d in fx:
        q=(t-d["t0"])/d["life"]; on=0<=q<1; vis(d["o"],on)
        if on: d["o"].matrix_world=d["fn"](d["o"],q,t); d["o"].update_tag()
    h=t-T_HIT; on=0<=h<.25; vis(bst,on)
    if on: q=h/.25; setp(bst,rise=eout(q/.25,2.),e=ss(.12,.85,q)*1.1,ring=.12+.80*eout(q,2.4),th=.030*(1-q)**1.2); bst.update_tag(); bst.matrix_world=Tn(HIT+Vector((0,2.2,0)))@face@Matrix.Scale(5.9,4)
    k=h/.13+1; vis(stk,0<=k<1)
    if 0<=k<1: a=HIT+Vector((-9,26,5)); d0=(HIT-a); p=a+d0*k; X=(face.inverted().to_3x3()@d0.normalized()); stk.matrix_world=Tn(p)@face@Matrix.Rotation(math.atan2(X.y,X.x),4,'Z')@Matrix.Diagonal((4.2,.34,1,1))
    fl1.data.energy=15000*math.exp(-max(0,h)*17)*(h>=0); r=t-T_RISE-.04; fl2.data.energy=4200*math.exp(-max(0,r)*5)*(r>=0)
if ":" in FR: a,b,s=[int(v) for v in FR.split(":")]; frames=range(a,b,s)
else: frames=[int(round(float(v)*FPS)) for v in FR.split(",")]
os.makedirs(OUTD,exist_ok=True)
import time; t0=time.time()
for i in frames:
    pose(i/FPS); sc.render.filepath=f"{OUTD}\\f{i:04d}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True)
print("RENDERED",len(list(frames)),"in",round(time.time()-t0,1),"objects",len(bpy.data.objects))

