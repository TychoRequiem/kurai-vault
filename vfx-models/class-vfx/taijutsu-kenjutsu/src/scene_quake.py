import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fx import *
random.seed(5); U=random.uniform
HOR=hexc("#98a0ae"); s,cam,flash=stage((0,0,0),(0,0,0),HOR,hexc("#3a4359"),sun=3.7,sun_dir=(.62,.42,.75),ground_obj=False)
flash2=flash.copy(); flash2.data=flash.data.copy(); s.collection.objects.link(flash2)
fig=load("figure"); bits=load("bits"); Q=load("quake"); J=json.load(open(os.path.join(M,"quake.json")))
for k,g in J["grid"].items(): add_uv(Q[k],g)
for d in (fig,bits):
    for o in d.values(): o.hide_render=True
TH=.66; WAVE=19.
# ---------- earth material: same soil on ground, plates and rocks
SOIL,SOIL2,CUT,CUT2=hexc("#83603f"),hexc("#6c4d32"),hexc("#6a4629"),hexc("#4a301d")
def earth(name,rock=False):
    """R: heat"""
    g=G(name,cull=False); heat,_,_,_,rnd=g.params(); x,y,z=g.coord(); nx,ny,nz=g.coord("Normal")
    ox=rnd*30 if rock else 0.
    n1=g.noise(x+ox,y,z,.5 if not rock else 2.,3.,.6); n2=g.noise(x+ox,y,z+4.,5.,2.,.6)
    top=g.ramp((n1*.65+n2*.35).clamp(),[(.30,SOIL2),(.52,tuple(mix(a,b,.55) for a,b in zip(SOIL2,SOIL))),(.70,SOIL)],"LINEAR")
    st=g.noise(x*1.2+ox,y*1.2,z*7.,1.4,2.,.5); side=g.ramp(st,[(.0,CUT2),(.45,CUT),(.62,tuple(c*1.25 for c in CUT))])
    mx=g.n("ShaderNodeMix"); mx.data_type="RGBA"; g.link(nz.step(.55,.75) if not rock else nz.step(.2,.6)*.8,mx.inputs[0]); g.link(side.outputs[0],mx.inputs[6]); g.link(top.outputs[0],mx.inputs[7])
    b=g.n("ShaderNodeBsdfPrincipled"); g.link(mx.outputs[2],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.9; b.inputs["Specular IOR Level"].default_value=.12
    o=g.n("ShaderNodeOutputMaterial")
    if rock: g.link(b.outputs[0],o.inputs[0]); return g.m
    lo=(z*-1).step(.10,.46)*heat*(1.-nz.step(.5,.7)); hr=g.ramp((lo+(n2-.5)*.25*lo).clamp(),[(0,(0,0,0)),(.22,hexc("#8a2608",.55)),(.55,hexc("#f0641a",1.5)),(.95,hexc("#ffb35c",3.))],"LINEAR")
    g.link(hr.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=1.
    wx,wy,_z=g.geo("Position"); dd=(wx*wx+wy*wy)._m("SQRT").step(10.,40.)
    em=g.n("ShaderNodeEmission"); em.inputs[0].default_value=HOR+(1,); ms=g.n("ShaderNodeMixShader"); g.link(dd,ms.inputs[0]); g.link(b.outputs[0],ms.inputs[1]); g.link(em.outputs[0],ms.inputs[2]); g.link(ms.outputs[0],o.inputs[0]); return g.m
def glowmat(name,kind):
    """pit (R heat) or surface crack (R reveal radius, G heat)"""
    g=G(name,cull=False); p=g.params(); x,y,z=g.coord(); r=(x*x+y*y)._m("SQRT"); n=g.noise(x,y,z,2.6,2.,.5)
    if kind=="pit": h=(p[0]*(.98-r*.12)+(n-.5)*.7*p[0]).clamp(); a=r*0.+1.
    else:
        h=(p[1]*(1.35-r*.13)+(n-.5)*.6*p[1]).clamp(); a=(p[0]-r+(n-.5)*.3).step(0.,.03)
        if kind=="hot": a=a*(h-.10-(n-.5)*.12).step(0.,.04)
    c=g.ramp(h,[(0,hexc("#24150c")),(.18,hexc("#5e1a08")),(.42,hexc("#e2500f",1.5)),(.75,hexc("#ff9030",3.)),(1.,hexc("#ffd79a",5.))],"LINEAR")
    return g.finish(c.outputs[0],a,1.)
soil=earth("soil"); rockm=earth("rock",True)
def setm(o,m): o.data.materials.clear(); o.data.materials.append(m)
setm(Q["qground"],soil); setm(Q["pit"],glowmat("pit","pit")); PL=[]
for i,inf in enumerate(J["info"]):
    o=Q[f"plate{i}"]; setm(o,soil); c=V((inf["c"][0],inf["c"][1],0)); r=inf["r"]
    if r<.35: K=dict(z=-.17,tilt=0,hop=0)
    elif r<.95: K=dict(z=U(-.17,-.10),tilt=U(8,15),hop=.05)
    elif r<1.6: K=dict(z=U(-.03,.09),tilt=U(14,24),hop=U(.12,.30))
    elif r<2.35: K=dict(z=U(.14,.40),tilt=U(18,38),hop=U(.22,.55))
    else: K=dict(z=U(-.03,.07),tilt=U(-3,9),hop=U(.05,.16))
    K.update(o=o,c=c,r=r,ta=TH+max(0,r-.3)/WAVE,yaw=U(-7,7),roll=U(-7,7),sh=U(.955,.985),d=U(.0,.10) if r>.9 else 0); PL.append(K)
crkm=glowmat("crk","crk"); hotm=glowmat("hotc","hot"); CR=[Q[f"crk{i}"] for i in range(J["ncrk"])]; HC=[Q[f"hot{i}"] for i in range(J["ncrk"])]
for o in CR: setm(o,crkm); o.visible_shadow=False
for o in HC: setm(o,hotm); o.visible_shadow=False
for i in range(7): Q[f"rock{i}"].hide_render=True
# ---------- mannequins
mats=dict(dark=lit("dark",hexc("#2c3342")),top=lit("top",hexc("#c9c2b2")),belt=lit("belt",hexc("#222630")),skin=lit("skin",hexc("#c99f7f")),hair=lit("hair",hexc("#191a20")),wrap=lit("wrap",hexc("#e6e0d2")),steel=lit("st",(.5,.5,.5)),hilt=lit("h",(.1,.1,.1)))
mats["skin"]=mats["skin"]; fig["hair"]=fig["hair2"]; hero=Man(fig,mats)
dm=lit("dummy",hexc("#8b909a")); dmd=lit("dummyd",hexc("#646a76")); fm=dict(dark=dmd,top=dm,belt=dmd,skin=dm,hair=dmd,wrap=dm,steel=dm,hilt=dm)
foes=[(Man(fig,fm),V((-3.05,-1.15,0)),.10),(Man(fig,fm),V((2.75,-2.05,0)),.12)]
for f,_,_ in foes: f.o["hair"].hide_render=True
YAW=math.radians(64); FW=V((math.cos(YAW),math.sin(YAW),0)); LF=V((-FW.y,FW.x,0)); ROOT=-(FW*.50-LF*.10)
b=dict(pyaw=0,plean=6,cyaw=-10,clean=4,hyaw=0,hpit=6,pel=(0,0,.90),hR=(.22,-.24,1.0),hL=(.30,.20,1.12),eR=(-.6,-1,-.4),eL=(-.5,1,-.5),fR=(-.20,-.15,0),fL=(.18,.13,0),tR=(-24,0),tL=(8,0),flap=0)
def P(**k): d=dict(b); d.update(k); return d
crouch=P(pel=(-.05,0,.66),plean=30,clean=14,hR=(-.18,-.42,.62),hL=(.38,.25,.78),cyaw=-28,hpit=4,tR=(-24,14))
apex=P(pel=(0,0,.98),plean=-6,clean=-14,cyaw=-34,hpit=16,hR=(-.20,-.40,1.86),hL=(.46,.24,1.30),eR=(-1,-.5,0),fR=(-.42,-.13,.32),fL=(.16,.13,.22),tR=(-10,58),tL=(6,30),flap=14)
drive=P(pel=(.0,0,.74),plean=26,clean=10,cyaw=2,hpit=16,hR=(.36,-.18,.95),hL=(-.05,.48,1.05),eR=(-.8,-.6,.3),fR=(-.45,-.15,.06),fL=(.36,.17,.02),tR=(-10,40),tL=(8,0),flap=20)
slam=P(pel=(-.06,0,.47),plean=40,clean=20,cyaw=20,hpit=14,hR=(.50,-.10,.155),hL=(-.34,.52,.98),eR=(-.5,-1,.2),eL=(-1,.6,-.2),fR=(-.52,-.16,.03),fL=(.40,.22,0),tR=(-10,52),tL=(10,0),flap=-14)
rest=P(**{**slam,"pel":(-.05,0,.50),"plean":37,"hpit":4,"hL":(-.22,.50,.72),"flap":0})
HK=[(0,b,None),(.24,crouch,None),(.50,apex,None),(TH-.045,drive,None),(TH,slam,1),(TH+.5,slam,None),(TH+1.0,rest,None)]
f0=dict(pyaw=0,plean=0,cyaw=0,clean=2,hyaw=0,hpit=0,pel=(0,0,.93),hR=(.10,-.27,.80),hL=(.10,.27,.80),eR=(-1,-.4,0),eL=(-1,.4,0),fR=(.06,-.13,0),fL=(-.06,.13,0),tR=(-14,0),tL=(14,0),flap=0)
f1=dict(f0,pel=(-.24,.02,.80),plean=-24,clean=-14,cyaw=-20,hpit=-14,hR=(.42,-.46,1.10),hL=(.36,.54,1.20),fR=(.14,-.16,.12),fL=(-.42,.20,.0),tR=(-14,-20),tL=(24,0),flap=-8)
f2=dict(f0,pel=(-.36,.0,.66),plean=26,clean=16,cyaw=-10,hpit=10,hR=(.26,-.30,.52),hL=(.18,.42,.62),fR=(-.06,-.18,0),fL=(-.70,.20,0),tL=(24,10),flap=0)
f3=dict(f2,pel=(-.34,0,.72),plean=20)
# ---------- dust
B1,B2,B3,B4=hexc("#93663f"),hexc("#b98a5c"),hexc("#d9b384"),hexc("#f3dfbd")
band=slash_mat("band",[(0,B1),(.30,B2),(.62,B3),(.86,B4)],su=.8,sv=9,tear=.7,strands=.75,tip=.25,L=15,inner=.10,seed=2.)
band2=slash_mat("band2",[(0,B2),(.35,B3),(.70,B4)],su=.8,sv=8,tear=.7,strands=.9,tip=.25,L=17,inner=.38,seed=6.)
white=slash_mat("white",[(0,hexc("#e8d5b8",1.)),(.35,tuple(2.2*c for c in hexc("#fff8ec")))],su=.5,sv=4,tear=.4,strands=.5,tip=.1,L=16,inner=.12,seed=8.)
jet=slash_mat("jet",[(0,B2),(.34,B3),(.7,B4)],su=1.2,sv=6,tear=.5,strands=.9,tip=.3,L=4,inner=.0,seed=4.)
puffm=puff_mat("puff",[(0,hexc("#6d4a30")),(.40,hexc("#8f6543")),(.64,hexc("#b28559")),(.86,hexc("#d3ab7d"))],light=(.62,.42,.66),scale=1.25)
hot=flat_mat("hot",hexc("#fffaf0"),7.); ember=flat_mat("ember",hexc("#ffa648"),4.); pale=flat_mat("pale",hexc("#f2ebdd"),1.3)
def inst(src,mat):
    o=src.copy(); o.data=src.data.copy(); setm(o,mat); o.hide_render=False; o.visible_shadow=False; s.collection.objects.link(o); return o
def many(srcs,mat,n):
    bs=[inst(k,mat) for k in srcs]; r=list(bs)
    while len(r)<n: c=bs[len(r)%len(bs)].copy(); s.collection.objects.link(c); r.append(c)
    return r[:n]
SH=[]  # obj, r0,r1, start,life, ease, z-scale, spin, tailspeed, alpha
for k,m,r0,r1,t0,life,zs,sp,al in (("sh0",band,.3,2.75,.0,.62,1.0,.9,1.),("sh1",band,.5,3.55,.015,.78,1.0,.6,1.),("sh2",band2,.4,4.0,.02,.60,1.,.5,.95),("sh3",band2,.7,4.35,.05,.72,1.,.8,.9),("sh4",white,.5,4.2,.0,.24,1.,.4,1.)):
    fx(Q[k],m); SH.append((Q[k],r0,r1,TH+t0,life,zs,sp,al))
sh5=inst(Q["sh1"],band2); SH.append((sh5,.3,3.1,TH+.05,.85,.9,-.5,.9)); sh6=inst(Q["sh3"],white); SH.append((sh6,.3,3.1,TH+.0,.17,.6,.9,1.))
fx(Q["thinr"],white)
JT=[]
for i,o in enumerate(many([Q["spike"]],hot,13)): JT.append((o,2*math.pi*(i+U(-.3,.3))/13,U(.25,.5),U(.75,1.75),U(.8,1.5),U(0,.012),U(.085,.12),0))
for i,o in enumerate(many([Q["spike"]],jet,22)): JT.append((o,2*math.pi*(i+U(-.35,.35))/22,U(.8,1.9),U(.7,1.7),U(1.0,2.2),U(.02,.07),U(.26,.42),1))
Q["spike"].hide_render=True
puffs=[]
for i,o in enumerate(many([bits[f"billow{k}"] for k in range(3)],puffm,50)):
    a=2*math.pi*i*.381966+U(-.2,.2); d=V((math.cos(a),math.sin(a),0))
    if i<34: p,v,sz,life,b0=d*U(1.1,1.8),d*U(4.,9.0)+V((0,0,U(.1,.8))),U(.24,.56),U(.55,1.05),TH+U(.0,.06)
    else: p,v,sz,life,b0=d*U(.5,1.6)-V((0,.5,0)),d*U(.4,2.)+V((0,0,U(1.4,4.2))),U(.26,.52),U(.6,1.05),TH+U(.01,.08)
    puffs.append((o,p+V((0,0,.1)),v,sz,life,b0))
rocks=[]
rb=[inst(Q[f"rock{i}"],rockm) for i in range(7)]
for i in range(96):
    o=rb[i] if i<7 else rb[i%7].copy()
    if i>=7: s.collection.objects.link(o)
    o.visible_shadow=True; a=U(0,2*math.pi); d=V((math.cos(a),math.sin(a),0)); r=U(.9,2.5); big=i<26
    sz=U(.17,.36) if big else U(.045,.15); vz=U(2.6,5.6) if big else U(3.,8.4); vr=U(.5,2.0) if big else U(.8,3.4)
    if d.y>.55: vr*=.75
    G0=15.; t1=2*vz/G0+.02; p1=d*(r+vr*t1); vz2=vz*U(.18,.3); t2=2*vz2/G0; p2=p1+d*vr*.4*t2; zr=sz*.26+(0.0 if (r+vr*t1)>2.95 else U(.02,.12))
    ax=V((U(-1,1),U(-1,1),U(-.4,.4))).normalized(); q0=Quaternion(V((U(-1,1),U(-1,1),U(-1,1))).normalized(),U(0,6)); w=U(5,13)
    rocks.append((o,d*r,d*vr,vz,t1,p1,vz2,t2,p2,zr,sz,ax,q0,w,TH+max(0,r-.3)/WAVE+U(0,.02),G0))
sparks=[]
for i,o in enumerate(many([bits["needle"]],ember,70)):
    a=U(0,2*math.pi); d=V((math.cos(a),math.sin(a),0)); r=U(.3,2.6); sparks.append((o,d*r,d*U(.5,4.2)+V((0,0,U(2.5,8.5))),U(.35,.95),U(.6,1.3),TH+r/WAVE+U(0,.10)))
star=inst(bits["star"],hot); star2=inst(bits["star"],hot); halo=inst(bits["star"],flat_mat("halo",hexc("#ffd9a0",1.1),1.))
beams=many([bits["ribbon"]],hot,5); BM=[(U(-.35,.35),U(1.4,3.2),U(.02,.05),U(0,.02)) for _ in beams]
fall=many([bits["ribbon"]],pale,9); FL=[(U(-.42,.42),U(-.35,.35),U(.7,1.5),U(.010,.022),U(-.05,.03),U(.5,1.9)) for _ in fall]
def ball(p,v,t,drag,g=0.): return p+v*((1-math.exp(-drag*t))/drag)+V((0,0,-.5*g*t*t))
def heatf(a): return 0 if a<0 else lin(0,.03,a)*(math.exp(-max(a-.06,0)*6.5)*(1-ss(.30,.55,a)))
def update(t):
    a0=t-TH; hopz=0
    if .27<t<TH: q=(t-.27)/(TH-.27); hopz=.62*(1-((q-.52)/.52)**2) if q<.52 else .62*(1-((q-.52)/.48)**2.2)
    sink=-.13*lin(TH,TH+.05,t); hero.pose(ROOT+V((0,0,max(hopz,0)+sink)),YAW,lerp_pose(HK,t))
    for f,p,dl in foes:
        ta=TH+dl; k=lin(ta,ta+.45,t); y=math.atan2(-p.y,-p.x); bk=p.normalized()*.55*out(k,2.2); hz=.20*math.sin(math.pi*lin(ta,ta+.24,t))
        f.pose(p+bk+V((0,0,hz)),y,lerp_pose([(0,f0,None),(ta,f0,None),(ta+.14,f1,2),(ta+.46,f2,None),(ta+1.1,f3,None)],t))
    sh=math.exp(-max(a0,0)*7.5)*(a0>=0); e=ss(0,2.6,t); pre=ss(.2,.62,t)*(1-ss(TH,TH+.25,t))
    pos=V((mix(1.5,.3,e),mix(9.9,9.3,e)-.35*pre,mix(4.35,4.0,e))); tg=V((-.05,-.25,.80+.10*pre))+V((math.sin(t*88)*.07,0,math.cos(t*107)*.11))*sh
    look(cam,pos,tg,.016*math.sin(t*93)*sh,35)
    # plates
    for K in PL:
        a=t-K["ta"]; o=K["o"]; c=K["c"]; h=heatf(a-.0); o.color=(h,0,0,1)
        if a<=0: o.matrix_world=Matrix(); continue
        k=out(lin(0,.13,a),2.5); ov=1+.28*math.sin(math.pi*lin(.02,.30,a))*(1-lin(.02,.34,a)); hq=lin(0,.32,a); z=K["z"]*k+K["hop"]*4*hq*(1-hq); set2=-.03*ss(.34,.5,a)*(K["tilt"]>12)
        d=c.normalized() if K["r"]>.3 else V((1,0,0)); tan=V((-d.y,d.x,0)); q=Quaternion(tan,-math.radians(K["tilt"]*k*ov))@Quaternion(d,math.radians(K["roll"]*k*ov))@Quaternion((0,0,1),math.radians(K["yaw"]*k))
        sc=mix(1,K["sh"],k); o.matrix_world=Matrix.Translation(c+d*K["d"]*k+V((0,0,z+set2)))@q.to_matrix().to_4x4()@Matrix.Scale(sc,4)@Matrix.Translation(-c)
    Q["pit"].color=(heatf(a0),0,0,1)
    rr=0 if a0<0 else 2.2+3.6*out(lin(.05,.34,a0),2.2)
    for o in CR: o.color=(rr,0,0,1); hide(o,a0<=0)
    hh=heatf(a0-.02)
    for o in HC: o.color=(rr-.12,hh,0,1); hide(o,a0<=0 or hh<=.01)
    # shells
    for o,r0,r1,b0,life,zs,sp,al in SH:
        a=lin(b0,b0+life,t); r=mix(r0,r1,out(a,3.2)); hide(o,a<=0 or a>=1); trs(o,(0,0,.012),Quaternion((0,0,1),sp*out(a,2)),(r,r,mix(.6,1.5,out(a,2))*zs*min(1.6,.5+r*.35)))
        o.color=(1.3,.75*lin(.30,1,a)**1.3,-.35+1.45*lin(.12,1,a)**1.25,al)
    a=lin(TH,TH+.20,t); o=Q["thinr"]; hide(o,a<=0 or a>=1); r=mix(.6,4.7,out(a,2.4)); trs(o,(0,0,.03),None,(r,r,1)); o.color=(1.3,0,-.4+1.5*lin(.45,1,a),1)
    # crown and dust jets
    for o,an,r,h,w,dl,life,kind in JT:
        a=lin(TH-.008+dl,TH+dl+life,t); hide(o,a<=0 or a>=1); d=V((math.cos(an),math.sin(an),0)); g=out(lin(0,.35 if kind else .3,a),2.5)
        ww=w*(1-lin(.25,1,a)**1.4) if not kind else w*(.6+.7*a); p=d*(r+(.5+.7*a if kind else .35*a)*g)
        q=Quaternion((0,0,1),an)@Quaternion((0,1,0),math.radians(18 if kind else 14)); trs(o,p+V((0,0,-.02)),q,(h*g*(1.2 if kind else 1.),max(ww,.01),h*g)); o.color=(1.3,1.05*lin(.25,1,a),-.35+1.4*lin(.2,1,a),1) if kind else (0,0,0,1)
    for o,(x,h,w,dl) in zip(beams,BM):
        a=lin(TH+dl,TH+dl+.11,t); hide(o,a<=0 or a>=1); H=h*(.5+.8*out(a,2)); cq=math.atan2(cam.location.y,cam.location.x)-math.pi/2
        trs(o,(x,0,H*.42),Quaternion((0,0,1),cq)@Quaternion((0,1,0),math.radians(90+x*40)),(H,1,w*1.6*(1-a)))
    for o,(x,y,L,w,dl,z) in zip(fall,FL):
        a=lin(TH-.10+dl,TH+.045+dl,t); hide(o,a<=0 or a>=1); p=ROOT+V((x,y,z+.9-.8*a)); trs(o,p,Quaternion((0,1,0),math.radians(90)),(L*math.sin(math.pi*min(1,a+.05)),1,w)); o.color=(0,0,0,.95)
    # flash
    cp=cam.matrix_world.translation; hp=V((0,.15,.22)); hp=hp+(cp-hp).normalized()*.9; cq=cam.matrix_world.to_quaternion()@Quaternion((1,0,0),math.radians(-90))
    f=lin(TH-.02,TH+.005,t)*(1-lin(TH+.02,TH+.115,t))**1.4*(t>=TH-.018)
    for o,sx,sz,rot,bk in ((star,1.55,1.35,.08,0),(star2,.85,.85,.08+math.pi/4,0),(halo,2.1,1.8,.08,.12)): trs(o,hp-(cp-hp).normalized()*bk,cq@Quaternion((0,1,0),rot),(max(sx*f,.001),1,max(sz*f,.001))); o.color=(0,0,0,1); hide(o,f<.02)
    # rocks: launch, land, one short bounce, stay as rubble
    for o,p,v,vz,t1,p1,vz2,t2,p2,zr,sz,ax,q0,w,b0,G0 in rocks:
        a=t-b0
        if a<=0: hide(o,True); continue
        hide(o,False); an=w*min(a,t1)
        if a<t1: pp=p+v*a; pp.z=vz*a-.5*G0*a*a+zr*lin(0,t1,a)
        elif a<t1+t2: u=a-t1; pp=p1+(p2-p1)*(u/t2); pp.z=zr+vz2*u-.5*G0*u*u; an+=w*.45*u
        else: pp=p2.copy(); pp.z=zr; an+=w*.45*t2
        trs(o,pp,Quaternion(ax,an)@q0,sz*(1.05+.0*a))
    for o,p,v,life,sz,b0 in sparks:
        a=t-b0
        if a<=0 or a>=life: hide(o,True); continue
        q=a/life; pp=ball(p,v,a,1.6,11.); vv=v*math.exp(-1.6*a)+V((0,0,-11*a)); L=(.045+vv.length*.022)*sz; w=.22*sz*(1-q**2); hide(o,pp.z<.01); trs(o,pp,align_x(vv),(L,w*.5,w*.5)); o.color=(0,0,0,1)
    for o,p,v,sz,life,b0 in puffs:
        a=t-b0
        if a<=0 or a>=life: hide(o,True); continue
        q=a/life; pp=ball(p,v,a,4.6); r=sz*(.35+1.1*out(q,2.4)); pp.z=max(pp.z,r*.32)+.18*q; hide(o,False)
        trs(o,pp,Quaternion((0,0,1),math.atan2(v.y,v.x)+q*.5)@Quaternion((0,1,0),q*1.1),(r*1.35,r*1.1,r*.74)); o.color=(max(0,q-.10)/.90,.08*(1-q)-.02,0,1)
    flash.location=(0,.6,1.3); flash.data.color=(1,.93,.82); flash.data.energy=900*lin(TH-.02,TH,t)*math.exp(-max(a0-.02,0)*16)
    flash2.location=(0,.1,.35); flash2.data.color=(1,.45,.14); flash2.data.shadow_soft_size=1.; flash2.data.energy=240*heatf(a0)
    hit=lin(TH-.02,TH-.005,t)*math.exp(-max(a0-.02,0)*28); return dict(white=.03*hit,wcol=[1,.95,.86],exp=1+.4*hit,bloom=.7,sat=1.06)
if __name__=="__main__": run("quake",update,168)


