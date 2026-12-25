import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
a=args(); s=scene(pct=a.get("pct",50),samples=a.get("spp",16)); bloom(s,float(a.get("bloom",.35)),.90)
g,sun,cam=stage(s,ground=(.250,.248,.300),dark=(.160,.158,.205),haze=(.235,.235,.37),sky=(.042,.048,.12)); fx=load("fx.glb")
for o in fx.values(): o.hide_render=True
outward_only(fx["strip"].data)
LIL=(.66,.56,1.0); CYA=(.42,.80,.92); PALE=(1.05,1.0,1.25); DEEP=(.20,.15,.42)
mats=dict(top=cloth("top",(.80,.76,.70),(.66,.62,.60),(.33,.31,.38)),leg=cloth("leg",(.46,.47,.54),(.36,.37,.44),(.17,.17,.24)),skin=cloth("skin",(.80,.62,.50),(.68,.50,.41),(.35,.24,.25)),trim=cloth("trim",(.24,.25,.33),(.18,.19,.26),(.09,.09,.14)))
fig=Figure(mats); DUR=3.85
def gmat(name,light,mid,dark):
    """illusion surface: same clothes seen through cold silk. tint 0..1, a opacity, gone 0..1 unravels from the feet up"""
    n=NT(name,True); n.mat.use_transparency_overlap=False
    f,v=n.toon(.10,.24,.60); c=n.mix(n.m("MULTIPLY",f,2.,clamp=True),dark,mid); c=n.mix(n.m("MULTIPLY_ADD",f,2.,-1.,clamp=True),c,light)
    p=n.xy(n.n("ShaderNodeTexCoord").outputs["Object"]); x,z=p[0],p[2]; T=n.attr("t")
    lw=n.n("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.4; fc=lw.outputs[1]
    c=n.mix(n.mul(n.attr("tint"),.52),c,n.mix(f,DEEP,LIL)); c=n.mix(n.mul(n.step(fc,.52,.30),n.mul(n.attr("tint"),.85)),c,PALE)
    band=n.m("SINE",n.add(n.mul(z,21.),n.mul(T,-5.))); c=n.mix(n.mul(n.step(band,.90,.08),n.mul(n.attr("tint"),.30)),c,PALE)
    ns=n.img("noise.png",n.vec(n.add(n.mul(x,.42),n.mul(T,.05)),n.mul(z,1.9)),"REPEAT")[0]; q=n.add(n.mul(ns,.42),n.mul(n.m("DIVIDE",z,1.85),.58)); dd=n.sub(q,n.sub(n.mul(n.attr("gone"),1.12),.06)); alive=n.step(dd,0.,.03); edge=n.mul(n.sub(1.,n.step(dd,.02,.10)),n.step(n.attr("gone"),0.,.05)); c=n.mix(edge,c,PALE)
    fr=n.step(n.add(n.sub(1.,fc),n.mul(ns,.55)),n.mul(n.attr("fray"),.62),.08)
    return n.emit(c,n.add(1.,n.mul(edge,.4)),n.mul(n.mul(n.attr("a"),alive),fr))
GM=[gmat("g_top",(.80,.76,.70),(.66,.62,.60),(.33,.31,.38)),gmat("g_skin",(.80,.62,.50),(.68,.50,.41),(.35,.24,.25)),gmat("g_leg",(.46,.47,.54),(.36,.37,.44),(.17,.17,.24)),gmat("g_trim",(.24,.25,.33),(.18,.19,.26),(.09,.09,.14))]
def emat(name,col):
    n=NT(name,True); n.mat.use_transparency_overlap=False; lw=n.n("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.4; p=n.xy(n.n("ShaderNodeTexCoord").outputs["Object"]); ns=n.img("noise.png",n.vec(n.mul(p[0],.35),n.mul(p[2],2.4)),"REPEAT")[0]
    return n.emit(col,1.,n.mul(n.attr("a"),n.mul(n.add(.35,n.mul(n.step(lw.outputs[1],.35,.4),.65)),n.step(ns,n.attr("fray"),.12))))
copy=Ghost(fig,"copy",GM); E_L=emat("eL",LIL); E_C=emat("eC",CYA)
ECH=[Ghost(fig,"echo%d"%i,[[E_L,E_C][i%2]]) for i in range(6)]
# ---- poses. right arm leads, the copy answers with its left
CALM=dict(pelvis=(0,0,0),chest=(-3,0,4),head=(6,0,-2),uparmR=(-46,0,18),loarmR=(-112,0,28),uparmL=(4,-7,0),loarmL=(-16,0,0),thighL=(-7,-4,0),shinL=(9,0,0),footL=(-2,4,0),thighR=(3,4,0),shinR=(7,0,0),footR=(-10,-4,0))
OPEN=dict(CALM,uparmR=(-14,9,0),loarmR=(-34,0,10),chest=(-5,0,0),head=(8,0,0))
STEP=dict(OPEN,thighR=(-6,16,0),shinR=(22,0,0),footR=(-12,-10,0),thighL=(2,-10,0),pelvis=(-2,4,0))
WIND=dict(pelvis=(-8,0,26),chest=(-10,0,30),head=(12,0,-44),uparmR=(-66,0,64),loarmR=(-74,0,20),uparmL=(18,-14,0),loarmL=(-58,0,0),thighL=(-32,-6,0),shinL=(46,0,0),footL=(-12,4,0),thighR=(10,10,0),shinR=(34,0,0),footR=(-40,0,0))
HITS=dict(pelvis=(-12,0,-24),chest=(-12,0,-36),head=(14,0,36),uparmR=(-92,0,-52),loarmR=(-6,0,0),uparmL=(26,-28,0),loarmL=(-66,0,0),thighL=(-44,-4,10),shinL=(52,0,0),footL=(-6,2,0),thighR=(30,14,0),shinR=(18,0,0),footR=(-36,0,0))
WT,ST=1.62,1.84
def pose_at(t,step=1.):
    if t<.42: return CALM
    if t<WT:
        p=pmix(CALM,OPEN,sm(ramp(t,.42,.85))); k=math.sin(PI*ramp(t,.62,1.18))**2*step; return pmix(p,STEP,k)
    if t<ST: return pmix(OPEN,WIND,sm(ramp(t,WT,ST-.02)))
    if t<2.20: return pmix(WIND,HITS,back(ramp(t,ST,ST+.13),1.1))
    return pmix(HITS,OPEN,sm(ramp(t,2.20,2.80)))
def smooth(x): x=np.clip(x,0,1); return x*x*x*(x*(6*x-15)+10)
XC,XG=-.86,.92; P0,P1=.55,1.30
def cx(t): return XC*sm(ramp(t,.60,1.22))
def gx(tt): return XG*smooth((tt-P0)/(P1-P0))
FY=-.10
def copyverts(t,calm=1.):
    """the copy lags the caster by a few frames and answers mirrored"""
    tl=t-.075*sm(ramp(t,1.2,1.5)); m=sm(ramp(t,1.30,1.62)); p=pose_at(tl,0.); p=pmix(p,mirror(p),m) if m>0 else p
    v=copy.verts(p,(0,FY*ramp(t,.6,1.2),0),0.); z=v[:,2]
    lag=.20*np.sin(np.clip(z/1.8,0,1)*PI*.5)+.05*np.sin(z*7+1); x=gx(t-lag*1.0+.03)
    env=bump(t,.42,1.75,.75); w=env*(.030*np.sin(z*8.5-t*12)+.013*np.sin(z*23+t*19))
    v[:,0]+=x+w+.006*np.sin(z*6-t*4); v[:,2]+=.012*np.sin(t*3.1)*sm(ramp(t,1.1,1.5)); return v
# ---- strips
def smat(name,file,col,lo=.35,w=.2,st=1.2):
    n=NT(name,True); u,v,_=n.xy(n.uv())[:3]; c=n.img(file,n.uv())[0]; ns=n.img("noise.png",n.vec(n.add(n.mul(u,1.4),n.attr("t")),n.mul(v,.7)),"REPEAT")[0]
    return n.emit(col,st,n.mul(n.mul(n.step(c,lo,w),n.attr("a")),n.step(n.sub(ns,n.sub(n.mul(n.attr("gone"),1.15),.1)),0.,.08)))
SW=smat("sw","streak.png",(1.5,1.5,1.6)); SL=smat("sl","streak.png",LIL); SP=smat("sp","streak.png",PALE); SVE=smat("sve","veil.png",LIL,.25,.5,1.); LINE=solid("line",PALE,1.1); LINL=solid("linl",LIL,1.)
r=random.Random(5)
VEIL=[(Band(fx["strip"],"veil%d"%i,SVE),r.uniform(.10,1.72),r.uniform(.16,.34),r.uniform(-.09,.12),r.uniform(0,TAU),r.uniform(0,.16)) for i in range(11)]
SILK=[(Band(fx["strip"],"silk%d"%i,[SP,SL][i%2]),r.uniform(.12,1.70),r.uniform(.012,.034),r.uniform(-.16,.16),r.uniform(0,TAU),r.uniform(0,.20)) for i in range(13)]
RIP=[(Band(fx["strip"],"rip%d"%i,[LINE,LINL][i%2]),)+q for i,q in enumerate(((.16,0,.95,1.0),(.30,0,1.25,1.0),(.62,1,.80,.8),(.78,1,.85,.8),(.95,1,.95,.8),(1.12,1,1.05,.9),(2.46,1,1.15,1.0),(2.72,1,.9,1.1)))]
WFT=[(Band(fx['strip'],'wft%d'%i,[SP,SL][i%2]),2.58+.075*i,.18+.165*i,r.uniform(.014,.032)) for i in range(9)]
ARC=[]
for i in range(12): ARC.append((Band(fx["strip"],"arc%d"%i,SP),r.uniform(0,TAU),r.uniform(.75,1.45),r.uniform(.04,.22),r.uniform(.15,1.75),r.uniform(.5,1.2),r.choice([-1,1]),r.uniform(.012,.03)))
def slashset(mw,ml,tag): return [Band(fx["strip"],tag+"0",mw),Band(fx["strip"],tag+"1",ml),Band(fx["strip"],tag+"2",mw),Band(fx["strip"],tag+"3",ml),Band(fx["strip"],tag+"4",mw)]
A1=slashset(SW,SW,"sa"); A2=slashset(SP,SL,"sb"); 
SLV=[]
for i in range(74): SLV.append((inst(fx["drop"],"slv",[LINE,LINL][i%2]),r.uniform(0,1),r.uniform(-.24,.26),r.uniform(-.12,.12),r.uniform(.35,.95),r.uniform(.06,.20),r.uniform(0,TAU),r.uniform(.45,.85)))
def flat(name,mat):
    o=inst(fx["disc"],name,mat,own=True); L=o.data.uv_layers[0] if o.data.uv_layers else o.data.uv_layers.new()
    for l in o.data.loops: v=o.data.vertices[l.vertex_index].co; L.data[l.index].uv=(v.x*.5+.5,v.y*.5+.5)
    return o
D1=flat("d1",smat("dw","wisp.png",(.50,.49,.62),.3,.3,1.)); D2=flat("d2",smat("dl","wisp.png",(.42,.36,.66),.3,.3,1.))
def update(t,f):
    sway=sm(t/DUR); az=math.radians(-90+lerp(7,-5,sway)); d=lerp(5.8,5.35,sm(t/2.1)); look(cam,(math.cos(az)*d,math.sin(az)*d,1.62),(lerp(0,.03,sm(ramp(t,.6,1.3))),0,.90),39)
    dim=sm(ramp(t,.15,.6))*(1-sm(ramp(t,3.0,3.6))); sun.data.energy=3.2-.85*dim
    # illusion
    on=t>=.55 and t<3.42; show(copy.o,on); gone=ramp(t,2.52,3.40)
    if on:
        v=copyverts(t); z=v[:,2]
        if gone>0:
            fr=gone*1.12*1.85-.30; k=np.clip((fr+.75-z)/.75,0,1)**2; v[:,0]+=k*(.30+.26*np.sin(z*31+t*7))+.05*k*np.sin(z*77); v[:,2]+=.10*k
        copy.set(v); P(copy.o,a=lerp(.55,.95,sm(ramp(t,.9,1.4))),tint=lerp(lerp(.85,.40,sm(ramp(t,1.05,1.65))),.85,sm(ramp(t,2.45,2.75))),gone=gone,t=t,fray=.55*bump(t,.5,1.6,.8)+.22+.3*gone)
    for i,e in enumerate(ECH):
        if i<2: # the outline doubles before anything moves
            q=ramp(t,.30,.95); on=0<q<1; show(e.o,on)
            if on:
                v=copy.verts(pose_at(t),(cx(t),0,0)); sg=-1 if i else 1; z=v[:,2]; am=(.035+.085*math.sin(q*TAU*1.5+i)**2)*math.sin(PI*q)**.7; v[:,0]+=sg*am*(1+.5*np.sin(z*5+t*9))+.012*np.sin(z*26-t*22); v[:,1]+=.06; e.set(v); P(e.o,a=.62*math.sin(PI*q)**.6,fray=.02+.12*q)
        else:
            k=i-1; on=.62<t<1.62 or ST+.06<t<ST+.42; show(e.o,on)
            if on:
                v=copyverts(t-.045*k); v[:,1]+=.05*k; e.set(v); al=bump(t,.62,1.62,.8) if t<1.63 else .9*(1-ramp(t,ST+.06,ST+.42)); P(e.o,a=al*(.50-.085*k),fray=.10+.06*k)
    fig.pose(pose_at(t),(cx(t),0,0)); fig.param(flash=0)
    # silk between the two bodies: stretches, thins, parts in the middle
    for S,veil in((VEIL,1),(SILK,0)):
        for b,z0,w,y0,ph,dl in S:
            x=ramp(t,.64+dl*.8,1.44+dl); show(b.o,0<x<1)
            if 0<x<1:
                xa=cx(t)+.10; xb=float(gx(t-.10*z0))-.08; sp=max(.02,xb-xa); half=ramp(x,.48,1.)
                def pth(u,xa=xa,sp=sp,z0=z0,y0=y0,ph=ph,x=x):
                    zz=z0+.075*np.sin(u*6.5+ph-t*7)*np.sin(PI*u)*(1+x)-.10*np.sin(PI*u)*x; return np.c_[xa+sp*u,FY*u+y0+.10*np.sin(u*5+ph+t*5)*np.sin(PI*u),zz],np.array([[0,-1.,.15]])*np.ones((len(u),1))
                if veil: b.shape(pth,lambda s_,u,w=w:w*(1-.45*np.sin(PI*u)*x)); P(b.o,a=.34*math.sin(PI*x**.7),gone=ramp(x,.40,1.),t=-t*.55)
                else:
                    left=ph>PI; u0,u1=(0,1-.62*half) if left else (.62*half,1); b.shape(pth,lambda s_,u,w=w:w*(1-.5*x)+0*u,u1 if not left else u0,u0 if not left else u1); P(b.o,a=.95*math.sin(PI*x**.6)**.7,gone=0,t=0)
    for b,t0,h,w in WFT: # loose threads that lift away as the copy unravels
        x=ramp(t,t0,t0+.75); show(b.o,0<x<1)
        if 0<x<1:
            xs=XG-.12+.55*eo(x,1.6)
            b.shape(lambda u,h=h,x=x,xs=xs:(np.c_[xs+.75*u,FY+.12*np.sin(u*4+h*9),h+.34*eo(x,1.5)*(.4+u)+.07*np.sin(u*6.5-t*8+h*13)],np.array([[0,-1.,.15]])*np.ones((len(u),1))),lambda s_,u,w=w:w*(1-.5*x)+0*u,min(1,x*3),max(0,x*1.3-.35)); P(b.o,a=.9*math.sin(PI*x**.7),gone=0,t=0)
    # ripples under the feet, as if the floor were water
    for b,t0,wh,r1,du in RIP:
        x=ramp(t,t0,t0+du); show(b.o,0<x<1)
        if 0<x<1: X=float(gx(t0+.12)) if wh else 0.; q=lerp(.12,r1,eo(x,2.2)); b.shape(arcpath((X,FY*wh,.014),q,0,TAU*.9999),lambda s_,u:.030*(1-x)**1.1+.004+0*u); P(b.o,a=.85*(1-ei(x,1.5)))
    for o,X,t0,du,r1,sp,al in((D1,0,.40,1.15,1.75,1.1,.40),(D2,XG,ST+.09,.55,1.35,-1.4,.50)):
        if o is D1 and t>ST: X,t0,du,r1,sp,al=XC,ST+.02,.55,1.45,1.6,.55
        if o is D2 and t>2.5: X,t0,du,r1,sp,al=XG,2.56,1.0,1.25,.9,.42
        x=ramp(t,t0,t0+du); show(o,0<x<1); q=lerp(.35,r1,eo(x,2.4)); place(o,(X,0,.010),(0,0,sp*eo(x,1.6)),(q,q,1)); P(o,a=al*min(1,x*9),gone=x,t=.2*t)
    # thin arcs gather round the caster
    for b,an,r0,dl,h,sp,sg,w in ARC:
        x=ramp(t,dl,dl+.42); show(b.o,0<x<1)
        if 0<x<1: q=lerp(r0,.30,ei(x,1.7)); b.shape(arcpath((0,0,h),q,an+sg*2.2*x,sp*sg),lambda s_,u:w*(1.1-.6*x)+0*u); P(b.o,a=.8*math.sin(PI*x**.8),gone=0,t=0)
    # the strike and its reflection
    for A,X,sg,t0,al in((A1,XC,1,ST-.012,1.),(A2,XG,-1,ST+.062,.85)):
        x=ramp(t,t0,t0+.40); head=eo(ramp(t,t0,t0+.11),1.5); tail=ei(ramp(t,t0+.05,t0+.38),1.25)
        for j,b in enumerate(A):
            show(b.o,0<x<1 and head>tail)
            if 0<x<1 and head>tail:
                rr,ww,dz,da,aa=((.94,.28,0,0,1.),(1.05,.05,.03,.10,1.),(.76,.09,-.05,-.18,.8),(1.12,.026,.08,.22,.8),(.88,.045,.13,-.05,.9))[j]
                rr+=.10*eo(x); ex=(sg*1.,0,.0); ey=(0,.93,.30); tilt=.20*sg
                c=(X,FY*(sg<0)-.02,1.34+dz)
                def fz(u): return 1.
                pth=arcpath(c,rr,math.radians(12)+da,math.radians(-205),(sg*.98,0,-.16),(0,.98,.12))
                b.shape(pth,lambda s_,u,ww=ww:ww*(1-.55*x)*np.sin(PI*np.clip(s_*.92+.06,0,1))**.45,head,tail); P(b.o,a=al*aa*(1-ei(x,3)),gone=(.0 if sg>0 else .25)+.8*ei(x,1.5),t=0)
    # slivers of the copy drift off as it comes apart
    for o,h,dx,dy,sp,sz,ph,lf in SLV:
        t0=2.56+.72*h+.05*math.sin(ph); x=(t-t0)/lf; show(o,0<x<1)
        if 0<x<1:
            e=eo(x,1.5); p=Vector((XG+dx+sp*e*.95,FY+dy+.10*math.sin(ph+3*x),.05+1.65*h+.30*e*sp+.05*math.sin(ph+x*8))); dr=Vector((1,.1*math.sin(ph),.22+.5*math.cos(ph+x*8)*.4)); L=sz*math.sin(PI*x**.55); place(o,p,dr.to_track_quat("Z","Y"),(L*.16,L*.16,L)); P(o,a=.9)
run(s,update,a)
