# FIRE WALL: blender -b --python fire.py -- <outdir> <scale%> <samples> <frames>   (run fire_sim.py 0,1,2 then pack first)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from stage import *
T_I,T_E=.42,2.12; SIM=W+r"\work\fsim"
def scorch(g,x,y,col,rough,n2):
    p=g.vec(x,y,0.); n=g.noise(p,.9,4,.65); d=g.add(g.f("ABSOLUTE",g.add(y,g.mul(g.sub(g.noise(g.vec(x,0.,0.),.35,2),.5),1.2))),g.mul(g.sub(n,.5),2.6)); ex=g.sub(g.f("ABSOLUTE",x),g.attr("wx")); m=g.mul(g.step(d,2.3,.7),g.step(g.add(ex,g.mul(n,1.5)),.9,-.3)); m2=g.mul(g.step(d,1.5,.1),g.step(ex,.3,-.6))
    col=g.mix(g.mul(m,.88),col,lin("0d0a0d")); v=g.n("ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE'); g.put(v.inputs["Vector"],vm(g,"ADD",p,g.vec(g.mul(n2,.35),g.mul(n,.5),0.))); v.inputs["Scale"].default_value=1.5; h=g.attr("hot"); wd=g.mul(h,.075); cr=g.mul(g.step(v.outputs[0],wd,g.mul(wd,.35)),g.mul(m2,g.step(g.add(g.noise(p,1.3,2),g.mul(h,.6)),.55,.75)))
    em=g.mix(cr,lin("000000"),g.ramp(h,[(0,"3a0d08"),(.25,"a82a0c"),(.5,"ff6a18"),(.8,"ffc552")],.08)); return col,rough,em,g.mul(cr,-.03)
gr=ground(scorch); sky(sun=1.35,amb=.45)
def flame_mat(ch,flip,i,node):
    g=G(f"flame{i}",True); uv=g.n("ShaderNodeTexCoord").outputs["UV"]; u,v,_=g.xyz(uv); u=g.sub(1.,u) if flip else u; R=[]
    for k in "TS":
        im=g.n("ShaderNodeTexImage",interpolation='Cubic',extension='CLIP'); g.put(im.inputs[0],g.vec(u,v,0.)); node[k].append(im); s=g.n("ShaderNodeSeparateColor"); g.put(s.inputs[0],im.outputs[0]); R.append(s.outputs[ch])
    T,S=R; st=g.noise(g.vec(g.mul(u,46.),g.sub(g.mul(v,11.),g.attr("tm")),float(i)),1.,2,.5); T=g.mul(T,g.add(.84,g.mul(st,.32))); q=g.sub(T,g.attr("dim"))
    fire=g.ramp(q,[(0,"4d0d10"),(.17,"8f1712"),(.27,"d4380f"),(.41,"fb6d14"),(.58,"ffa624"),(.76,"ffdc6a"),(.90,"fff6d2")],.012); af=g.step(T,.092,.112)
    smk=g.ramp(g.add(S,g.mul(g.sub(st,.5),.18)),[(0,"4a3b3a"),(.22,"372b2e"),(.42,"261e23")],.03); asm=g.mul(g.step(S,.075,.15),g.attr("sa")); a=g.sub(1.,g.mul(g.sub(1.,af),g.sub(1.,asm))); return g.out(g.mix(af,smk,fire),a)
ND={"T":[],"S":[]}; LY=[]
for i,(y,ch,fl,xo,zs,dim) in enumerate(((1.1,1,1,.2,1.0,.10),(.35,0,0,0,.96,.0),(-.45,2,1,-.3,.80,.0),(-1.05,1,0,.7,.46,-.02),(-1.5,0,1,-.6,.27,.02))):
    n=24; V=[];F=[];U=[]
    for a in range(n+1):
        s=a/n; x=(s-.5)*20; yy=.55*math.sin(s*9+i*2)-.012*x*x*(1 if i<3 else .7)
        for z in (0,1): V.append((x+xo,yy,z*12*zs-.05)); U.append((s,z))
    for a in range(n): F.append((2*a,2*a+2,2*a+3,2*a+1))
    me=bpy.data.meshes.new("fl"); me.from_pydata(V,[],F); uv=me.uv_layers.new(); [setattr(uv.data[l.index],"uv",U[l.vertex_index]) for l in me.loops]; o=bpy.data.objects.new(f"fl{i}",me); link(o); o.location=(0,y,0); o.visible_shadow=False; me.materials.append(flame_mat(ch,fl,i,ND)); setp(o,tm=0,dim=dim,sa=.72 if i<3 else .35); LY.append(o)
EMB=Strip("embers",emit_mat("ember")); FL=[lamp('POINT',0,(1,.42,.12),shadow_soft_size=1.2,use_shadow=k in(1,3)) for k in range(5)]; [setattr(o,"location",(-6+3*k,-1.9,2.3)) for k,o in enumerate(FL)]; BK=lamp('POINT',0,(1,.45,.14),shadow_soft_size=1.5,use_shadow=False); BK.location=(1,2.2,3)
me_=Fig(Tn((-3.4,-9.3,0))@Rz(-.18)); foe=Fig(Tn((4.4,8.6,0))@Rz(math.pi-.1),1); EC=[lin("fff0b8"),lin("ffb43c"),lin("f3601a"),lin("7a1c10")]; cur={}
def pose(i,t):
    seal=ss(.02,.16,t)*(1-ss(.28,.38,t)); th=ss(.30,.43,t)*(1-.8*ss(2.2,2.9,t)); br=.02*math.sin(t*4); w=ss(T_I,T_I+.2,t)*(1-ss(T_E,T_E+.35,t))
    me_.pose(drop=.12*seal+.28*th,lean=.06*seal+.26*th+br,twist=.0,la=1.25*seal+1.50*th,ra=1.25*seal+1.62*th,las=-.42*seal+.10*th,ras=-.42*seal+.10*th,ll=.5*th,rl=-.55*th,head=.1*th)
    g=ss(.5,.68,t)*(1-ss(2.7,3.2,t)); foe.pose(drop=.12*g,lean=-.18*g,la=1.9*g,ra=2.1*g,las=-.3*g,ras=-.3*g,ll=-.35*g,rl=.4*g,shift=(0,-.9*g,0))
    f=t/3.5; az=math.radians(33-7*f); d=27.8-1.4*f; tg=(.6,-2.6,3.9); eye,q=look((tg[0]+math.sin(az)*d,tg[1]-math.cos(az)*d,6.7),tg,.12*math.exp(-max(0,t-T_I)*6)*(t>T_I)+.02*w,t)
    for k in "TS":
        im=bpy.data.images.load(f"{SIM}\\{k}{i:03d}.png"); im.colorspace_settings.name='Non-Color'; [setattr(n,"image",im) for n in ND[k]]; old=cur.get(k); cur[k]=im
        if old: bpy.data.images.remove(old)
    [setp(o,tm=t*13) for o in LY]; setp(gr,wx=7.4*ss(0,.24,t-T_I),hot=ss(T_I,T_I+.15,t)*(1-ss(T_E+.1,3.45,t))**1.4)
    for k,o in enumerate(FL): r=abs(o.location.x); o.data.energy=1500*w*ss(0,.08,t-T_I-r/32)*(1+.22*math.sin(t*31+k*2.1)+.14*math.sin(t*53+k))
    BK.data.energy=2600*w*(1+.15*math.sin(t*37)); EMB.begin()
    for x,z,a,L,y,s in np.load(f"{SIM}\\E{i:03d}.npy"):
        if z<.1: continue
        u=a/L; j=min(2,int(u*3)); m=u*3-j; c=[EC[j][n]*(1-m)+EC[j+1][n]*m for n in range(3)]+[1]; s*=1.25*(1-.6*u*u); fleck(EMB,eye,(x,y-.6,z),(math.sin(y*40+t*8)*3,0,6),s,s*2.0,c)
    EMB.end()
run(pose)
