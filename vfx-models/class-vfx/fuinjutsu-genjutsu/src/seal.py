import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
a=args(); s=scene(pct=a.get("pct",50),samples=a.get("spp",16)); bloom(s,float(a.get("bloom",.30)))
g,sun,cam=stage(s,ground=(.262,.258,.305),dark=(.168,.165,.208),haze=(.27,.265,.40),sky=(.05,.057,.135)); fx=load("fx.glb"); plates=load("plates.glb")
for o in fx.values(): o.hide_render=True
for k in("strip","flare"): # keep the outward sheet only
    me=fx[k].data; import bmesh; b=bmesh.new(); b.from_mesh(me); b.normal_update()
    if k=="strip": bad=[f for f in b.faces if f.normal.z<.5]
    else: bad=[f for f in b.faces if f.normal.x*f.calc_center_median().x+f.normal.y*f.calc_center_median().y<=0]
    bmesh.ops.delete(b,geom=bad,context="FACES"); b.to_mesh(me); b.free()
HOT=(1.,.115,.025); WHITE=(1.5,1.45,1.42); INK=(.0065,.0055,.010); INK2=(.05,.046,.062)
R=2.3; HIT=.35; TIGHT=.86; BREAK=HIT+1.5; END=2.95
mats=dict(top=cloth("top",(.80,.76,.70),(.66,.62,.60),(.33,.31,.38)),leg=cloth("leg",(.46,.47,.54),(.36,.37,.44),(.17,.17,.24)),skin=cloth("skin",(.80,.62,.50),(.68,.50,.41),(.35,.24,.25)),trim=cloth("trim",(.24,.25,.33),(.18,.19,.26),(.09,.09,.14)))
fig=Figure(mats)
# ---- poses
GUARD=dict(pelvis=(-6,0,14),chest=(-10,0,-10),head=(12,0,-6),uparmL=(-38,0,-16),loarmL=(-88,0,-18),uparmR=(-18,0,12),loarmR=(-100,0,16),thighL=(-30,0,-3),shinL=(34,0,0),footL=(-4,0,0),thighR=(24,0,6),shinR=(22,0,0),footR=(-30,0,0))
HITP=dict(pelvis=(4,0,6),chest=(16,0,-3),head=(-22,0,0),uparmL=(-10,-34,-10),loarmL=(-46,0,-10),uparmR=(-6,34,10),loarmR=(-52,0,10),thighL=(-20,0,-3),shinL=(26,0,0),footL=(-6,0,0),thighR=(14,0,5),shinR=(18,0,0),footR=(-22,0,0))
BOUND=dict(pelvis=(2,0,0),chest=(4,0,0),head=(16,0,0),uparmL=(5,3,0),loarmL=(-7,2,0),uparmR=(5,-3,0),loarmR=(-7,-2,0),thighL=(-6,2,0),shinL=(9,0,0),footL=(-4,0,0),thighR=(-6,-2,0),shinR=(9,0,0),footR=(-4,0,0))
REL=dict(pelvis=(-14,0,4),chest=(-20,0,2),head=(18,0,0),uparmL=(8,-22,0),loarmL=(-30,0,0),uparmR=(4,22,0),loarmR=(-34,0,0),thighL=(-46,0,-4),shinL=(62,0,0),footL=(-17,0,0),thighR=(-20,0,5),shinR=(58,0,0),footR=(-38,0,0))
REST=dict(pelvis=(-4,0,6),chest=(-8,0,0),head=(8,0,0),uparmL=(2,-8,0),loarmL=(-22,0,0),uparmR=(0,8,0),loarmR=(-24,0,0),thighL=(-18,0,-4),shinL=(22,0,0),footL=(-4,0,0),thighR=(6,0,5),shinR=(20,0,0),footR=(-26,0,0))
def bodypose(t):
    if t<HIT: return pmix(GUARD,GUARD,0)
    if t<.60: p=pmix(GUARD,HITP,expo(ramp(t,HIT,.50)))
    elif t<BREAK: p=pmix(HITP,BOUND,back(ramp(t,.70,.93),1.2))
    elif t<BREAK+.40: p=pmix(BOUND,REL,sm(ramp(t,BREAK,BREAK+.36)))
    else: p=pmix(REL,REST,sm(ramp(t,BREAK+.42,BREAK+.95)))
    st=sum(bump(t,x,x+.30,.5) for x in(1.14,1.50))
    if TIGHT<t<BREAK:
        w=math.sin(t*TAU*7)*st; p["chest"]=(p["chest"][0]-7*st,2.2*w,5*w); p["head"]=(p["head"][0]-16*st,0,6*w); p["pelvis"]=(p["pelvis"][0],1.2*w,-2*w)
        for n,q in(("L",-1),("R",1)): u=p["uparm"+n]; p["uparm"+n]=(u[0],u[1]+q*4*st,u[2])
    return p
# ---- body radius lookup for taut wraps
fig.pose(BOUND); V=fig.verts(); ZN=np.linspace(0,1.8,46); AN=np.linspace(0,TAU,73)
def hull(p):
    p=sorted(map(tuple,p)); 
    def h(q):
        o=[]
        for c in q:
            while len(o)>1 and (o[-1][0]-o[-2][0])*(c[1]-o[-2][1])-(o[-1][1]-o[-2][1])*(c[0]-o[-2][0])<=0: o.pop()
            o.append(c)
        return o[:-1]
    return np.array(h(p)+h(p[::-1]))
C0=np.array([0,-.005]); BR=np.zeros((46,73))
for i,z in enumerate(ZN):
    q=V[abs(V[:,2]-z)<.075][:,:2]-C0; h=hull(q); h2=np.roll(h,-1,0)
    for j,an in enumerate(AN):
        dx,dy=math.cos(an),math.sin(an); e=h2-h; den=dx*e[:,1]-dy*e[:,0]; den=np.where(abs(den)<1e-9,1e-9,den); tt=(h[:,0]*e[:,1]-h[:,1]*e[:,0])/den; u=(h[:,0]*dy-h[:,1]*dx)/den
        ok=(tt>0)&(u>=-1e-6)&(u<=1+1e-6); BR[i,j]=tt[ok].min() if ok.any() else .15
def brad(an,z):
    an=np.mod(an,TAU)/TAU*72; z=np.clip(z,0,1.79)/1.8*45; i=z.astype(int); j=an.astype(int)%72; fz=z-i; fa=an-j
    return (BR[i,j]*(1-fz)+BR[i+1,j]*fz)*(1-fa)+(BR[i,j+1]*(1-fz)+BR[i+1,j+1]*fz)*fa
# ---- seal decal
def sealmat(name):
    n=NT(name,True); uv=n.uv(); c,tm,h=n.img("seal.png",uv)[:3]; ns=n.img("noise.png",n.n("ShaderNodeVectorMath",operation="SCALE").outputs[0],"REPEAT")
    vm=[x for x in n.t.nodes if x.type=="VECT_MATH"][0]; n.t.links.new(uv,vm.inputs[0]); vm.inputs[3].default_value=2.6
    rv=n.mul(n.attr("reveal"),1.25); d=n.sub(rv,tm); k=n.step(d,0.,.05); lead=n.mul(k,n.sub(1.,n.step(d,.04,.20)))
    go=n.sub(n.mul(n.attr("gone"),1.2),.1); dd=n.sub(ns[0],go); alive=n.step(dd,0.,.05); edge=n.mul(alive,n.sub(1.,n.step(dd,.05,.13))); edge=n.mul(edge,n.step(n.attr("gone"),0.,.04))
    ink=n.mul(n.mul(c,k),alive); hal=n.mul(n.mul(n.mul(h,k),alive),n.attr("glow"))
    hot=n.clamp(n.add(n.add(n.mul(lead,1.2),edge),n.attr("hot")))
    core=n.mix(n.step(hot,.0,.55),INK,HOT); core=n.mix(n.step(hot,.5,.45),core,WHITE)
    col=n.mix(n.clamp(n.m("MULTIPLY",c,1.6)),HOT,core); al=n.m("MAXIMUM",ink,n.mul(hal,.85)); return n.emit(col,n.add(1.,n.mul(hot,.6)),al)
SM=sealmat("seal")
def planar(me): 
    if not me.uv_layers: me.uv_layers.new()
    L=me.uv_layers[0]
    for l in me.loops: v=me.vertices[l.vertex_index].co; L.data[l.index].uv=(v.x/(2*R)+.5,.5-v.y/(2*R))
import bmesh
seal=inst(fx["disc"],"seal",SM,own=True); seal.data.transform(Matrix.Scale(R,4)); planar(seal.data)
PL=[]; r0=random.Random(4)
for i,(k,o) in enumerate(sorted(plates.items())):
    o.data.transform(Matrix.Translation(o.matrix_world.translation)); o.matrix_world=Matrix.Identity(4); planar(o.data); c=np.mean([v.co[:] for v in o.data.vertices],axis=0); o.data.transform(Matrix.Translation(-Vector(c)))
    b=bmesh.new(); b.from_mesh(o.data); b.normal_update(); bmesh.ops.delete(b,geom=[f for f in b.faces if f.normal.z<.5],context="FACES"); b.to_mesh(o.data); b.free()
    setmat(o,SM); o.visible_shadow=False; PL.append((o,Vector(c),Vector((r0.uniform(-1,1),r0.uniform(-1,1),r0.uniform(-.5,.5))),r0.uniform(.6,1.3),r0.random()))
# ---- ribbon bindings
def ribmat(i):
    n=NT("rib%d"%i); uv=n.uv(); u,v,_=n.xy(uv)[:3]; cov=n.img("rib%d.png"%i,uv)[0]; q=n.img("rib%d.png"%i,n.vec(n.m("FRACT",n.mul(u,2.)),v),"REPEAT"); ns=n.img("noise.png",n.vec(n.mul(u,3.),n.mul(v,.22)),"REPEAT")[0]
    gr=n.attr("grow"); d=n.sub(gr,u); k=n.step(d,0.,.006); tip=n.mul(k,n.sub(1.,n.step(d,.0,.10))); tip=n.mul(tip,n.step(n.sub(1.,gr),.0,.02))
    go=n.sub(n.mul(n.attr("gone"),1.2),.1); dd=n.sub(ns,go); alive=n.step(dd,0.,.02); edge=n.mul(n.sub(1.,n.step(dd,.02,.10)),n.step(n.attr("gone"),0.,.04))
    # travelling pulse through the script
    ph=n.attr("pulse"); pu=n.sub(1.,n.step(n.m("ABSOLUTE",n.sub(u,ph)),.0,.16)); gl=n.mul(q[1],n.step(q[1],.3,.4))
    f,vv=n.toon(.10,.12,.5); base=n.mix(n.mul(n.step(q[2],.50,.22),n.add(.25,n.mul(f,.75))),INK,INK2); rimv=n.mul(n.step(n.m("ABSOLUTE",n.sub(v,.5)),.37,.03),.0)
    scr=n.mix(n.step(pu,0.,.45),(.50,.040,.012),HOT); scr=n.mix(n.step(pu,.45,.4),scr,WHITE); c=n.mix(n.mul(gl,n.attr("script")),base,scr); hot=n.clamp(n.add(n.add(tip,edge),n.attr("hot"))); hc=n.mix(n.step(hot,.35,.5),HOT,WHITE); c=n.mix(n.step(hot,.05,.35),c,hc)
    st=n.add(1.,n.add(n.mul(n.mul(gl,n.attr("script")),n.add(.35,n.mul(pu,.8))),n.mul(hot,.5))); return n.emit(c,st,n.m("GREATER_THAN",n.mul(n.mul(cov,k),alive),.42))
RM=[ribmat(i) for i in range(3)]
class Band:
    def __init__(s,name,mat,shadow=True):
        s.o=inst(fx["strip"],name,mat,shadow,own=True); me=s.o.data; s.n=len(me.vertices); c=np.empty(s.n*3); me.vertices.foreach_get("co",c); c=c.reshape(-1,3); s.s=np.clip(c[:,0],0,1); s.v=c[:,1]
        if not me.uv_layers: me.uv_layers.new()
        L=me.uv_layers[0]
        for l in me.loops: L.data[l.index].uv=(s.s[l.vertex_index],s.v[l.vertex_index]+.5)
        for p in me.polygons: p.use_smooth=True
        try: 
            if "custom_normal" in me.attributes: me.attributes.remove(me.attributes["custom_normal"])
        except Exception: pass
    def shape(s,path,width,u0=0.,u1=1.):
        """path(array s)->pos Nx3, ref normal Nx3; width(array)"""
        q=u0+(u1-u0)*s.s; e=.004; p,nr=path(q); pa,_=path(np.clip(q-e,0,1)); pb,_=path(np.clip(q+e,0,1)); T=pb-pa; T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9
        W=np.cross(T,nr); W/=np.linalg.norm(W,axis=1,keepdims=True)+1e-9; out=p+W*(s.v*width(s.s,q))[:,None]; s.o.data.vertices.foreach_set("co",out.ravel()); s.o.data.update()
ZT=[.33,.62,.95,1.29,1.13]; TILT=[.24,.26,-.30,.15,-.32]; ANCH=[4,3,0,1,2]; DIR=[1,-1,1,-1,1]
# anchor angles run 0,72,144.. (texture is y-flipped): camera sits at -y
def ribpath(i,t):
    A=-TAU*ANCH[i]/5; z0=ZT[i]; dr=DIR[i]; ph=i*1.7
    T0=.79+.012*i; k=ramp(t,T0,T0+.10); k=k*k*(2.2*k-1.2) if k<1 else 1.   # pulls back, then snaps in
    ring=1+ (.10*math.exp(-(t-T0-.10)*16)*math.cos((t-T0-.10)*55) if t>T0+.10 else 0)
    st=sum(bump(t,x,x+.30,.5) for x in(1.14,1.50)); bl=ramp(t,BREAK,BREAK+.55); fly=eo(bl,2.4)
    SPL=.40; turns=1.62*TAU
    def f(s):
        w=np.clip((s-SPL)/(1-SPL),0,1); te=np.clip(s/SPL,0,1); phi0=A+dr*1.38
        an=phi0+dr*w*turns; z=z0+TILT[i]*(w-.5)*1.3; rad=brad(an,z)+.016+.012*w+.012*(i%2); rad=rad*(1+.05*st*np.sin(w*9+t*40)*.5)
        body=np.c_[C0[0]+np.cos(an)*rad,C0[1]+np.sin(an)*rad,z]
        a0=np.array([math.cos(A)*1.60,math.sin(A)*1.60,.006]); r1=float(brad(np.array([phi0]),np.array([z0-TILT[i]*.65]))[0])+.016+.012*(i%2); b0=np.array([C0[0]+math.cos(phi0)*r1,C0[1]+math.sin(phi0)*r1,z0-TILT[i]*.65])
        te2=te; line=a0+(b0-a0)*te2[:,None]; vib=(.030*st*np.sin(t*TAU*13+i)+.05*(ring-1)*10*.25)*np.sin(te*PI); line[:,2]+=vib-.05*np.sin(te*PI)*(1-st)
        tight=np.where((s<SPL)[:,None],line,body)
        # loose: wide rising coil, undulating
        an2=A+dr*(te*1.38+w*turns*.92); r2=1.60-.72*sm_(te)-.10*w+.05*np.sin(s*14-t*17+ph); z2=.006+(z0+.28)*sm_(te*.8+w*.2)*1.05+.22*np.sin(te*PI)+.30*w*(.4+.3*i/4)+.05*np.sin(s*17-t*20+ph)*te
        loose=np.c_[np.cos(an2)*r2,np.sin(an2)*r2,z2]; p=loose+(tight-loose)*k*1.
        if ring!=1: p[:,:2]=np.where((w>0)[:,None],C0+(p[:,:2]-C0)*ring,p[:,:2])
        rd=np.c_[np.cos(an),np.sin(an),0*an]
        if bl>0: # thrown off the body, curling
            o=fly*(.55+.45*np.sin(s*7+ph)**2)*(.35+.65*np.clip(w*3+.3,0,1)); p=p+rd*(o*.95)[:,None]; p[:,2]+=o*(.35*np.sin(s*11+ph))+.25*fly*w-.10*fly*(1-w); p[:,2]=np.maximum(p[:,2],.01)
        m=sm_((te-.45)/.55)[:,None]; nr=np.array([0,0,1.])*(1-m)+np.c_[np.cos(an2 if k<.5 else an),np.sin(an2 if k<.5 else an),0*an]*m
        return p,nr
    return f
def sm_(x): x=np.clip(x,0,1); return x*x*(3-2*x)
RB=[Band("bind%d"%i,RM[i%3]) for i in range(5)]
def streakmat(name="streak",col=WHITE):
    n=NT(name,True); c=n.img("streak.png",n.uv())[0]; return n.emit(col,1.3,n.mul(n.step(c,.35,.2),n.attr("a")))
STK=streakmat(); SB=[Band("wst%d"%i,STK,False) for i in range(5)]
# ---- flash spikes, crowns, rings, dust, drops, glints
MW=solid("white",WHITE,1.25); MH=solid("hotc",HOT,1.5); MK=solid("ink",INK,1.); 
def wispmat(name,col):
    n=NT(name,True); uv=n.uv(); c=n.img("wisp.png",uv); ns=n.img("noise.png",uv,"REPEAT")[0]; al=n.mul(n.step(c[0],.3,.3),n.step(n.sub(ns,n.sub(n.mul(n.attr("gone"),1.1),.05)),0.,.10)); return n.emit(col,1.,n.mul(al,n.attr("a")))
WD=wispmat("wd",(.62,.60,.66)); WK=wispmat("wk",INK2)
def flat(name,mat):
    o=inst(fx["disc"],name,mat,own=True); L=o.data.uv_layers[0] if o.data.uv_layers else o.data.uv_layers.new()
    for l in o.data.loops: v=o.data.vertices[l.vertex_index].co; L.data[l.index].uv=(v.x*.5+.5,v.y*.5+.5)
    return o
W1,W2,W3=flat("w1",WD),flat("w2",WD),flat("w3",WK); disc=inst(fx["star"],"fl",MW)
rs=random.Random(11)
def spikes(n,seed,mat,lo,hi,ew):
    r=random.Random(seed); out=[]
    for i in range(n):
        az=TAU*(i+r.uniform(-.35,.35))/n; el=math.radians(r.uniform(*ew)); d=Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el))); out.append((inst(fx["spike"],"sp",mat),d,r.uniform(lo,hi),r.uniform(.7,1.4),r.random()))
    return out
S1=spikes(20,2,MW,.7,1.75,(12,58)); S2=spikes(7,5,MW,1.2,2.5,(74,89)); S3=spikes(16,8,MK,.45,1.25,(14,50)); S4=spikes(14,9,MW,.5,1.1,(-20,60)); S5=spikes(18,10,MK,.35,1.0,(8,62))
def splmat(name,white):
    n=NT(name,white); uv=n.uv(); u,v,_=n.xy(uv)[:3]; c=n.img("splash.png",uv,"REPEAT")[0]; ns=n.img("noise.png",n.vec(n.mul(u,5.),n.mul(v,.5)),"REPEAT")[0]
    al=n.mul(n.step(c,.42,.1),n.step(n.sub(ns,n.sub(n.mul(n.attr("gone"),1.15),.08)),0.,.03)); al=n.m("MULTIPLY",al,n.m("LESS_THAN",v,.985))
    if white: return n.emit(WHITE,1.25,n.mul(al,n.attr("a")))
    f,vv=n.toon(.1,.12,.5); base=n.mix(n.mul(f,.55),INK,INK2); h=n.attr("hot"); q=n.sub(v,n.mul(n.sub(1.,h),1.1)); base=n.mix(n.mul(n.step(q,-.02,.16),n.step(h,0.,.05)),base,HOT); base=n.mix(n.mul(n.step(q,.30,.12),n.step(h,0.,.05)),base,WHITE); return n.emit(base,1.,al)
def flare(name,mat):
    o=inst(fx["flare"],name,mat,own=True); me=o.data; L=me.uv_layers[0] if me.uv_layers else me.uv_layers.new()
    for p in me.polygons:
        us=[(math.atan2(me.vertices[v].co.y,me.vertices[v].co.x)/TAU)%1 for v in p.vertices]; w=max(us)-min(us)>.5
        for l,u in zip(p.loop_indices,us): L.data[l].uv=(u+1 if w and u<.5 else u,me.vertices[me.loops[l].vertex_index].co.z)
    return o
SPK=splmat("splk",False); SPW=splmat("splw",True); CR=[flare("cr%d"%i,SPK) for i in range(3)]; CW=flare("cw",SPW); CW2=flare("cw2",SPW)
TUG=[(Band('tug%d'%i,STK,False),t0,z) for i,(t0,z) in enumerate(((1.13,.55),(1.15,1.18),(1.49,.80),(1.51,1.30),(1.52,.38)))]
ARC=[]; ra=random.Random(6)
for i in range(16): ARC.append((inst(fx[["cresD","cresB"][i%2]],"arc",MW),ra.uniform(0,TAU),ra.uniform(1.5,2.5),ra.uniform(0,.12),ra.uniform(.02,.55),ra.choice([-1,1])))
SHK=[(Band("shk%d"%i,STK,False),an,r,sp,w,dl) for i,(an,r,sp,w,dl) in enumerate(((-2.5,2.45,1.9,.17,0),(.3,2.62,1.3,.10,.02),(1.7,2.2,2.3,.13,.01),(-.9,2.05,1.0,.07,0),(3.0,2.70,.9,.07,.03)))]
DR=[]; rd_=random.Random(3)
def drops(n,t0,spd,up,rad,zz,size,life,mat,kind="drop",g=9.):
    for i in range(n):
        az=rd_.uniform(0,TAU); r=rad*rd_.uniform(.7,1.15); v=Vector((math.cos(az),math.sin(az),0))*rd_.uniform(*spd)+Vector((0,0,rd_.uniform(*up))); DR.append((inst(fx[kind],"dr",mat),t0+rd_.uniform(0,.05),Vector((math.cos(az)*r,math.sin(az)*r,rd_.uniform(*zz))),v,rd_.uniform(*size),rd_.uniform(*life),g,kind))
drops(46,HIT+.02,(.6,3.2),(2.2,5.0),.9,(0,.1),(.05,.15),(.35,.75),MK)
drops(26,TIGHT+.03,(1.2,3.6),(.2,2.6),.28,(.3,1.4),(.04,.10),(.3,.55),MK)
drops(50,BREAK,(.8,3.6),(.6,3.6),.35,(.2,1.5),(.05,.13),(.35,.8),MK)
drops(9,1.13,(.8,1.9),(.3,1.6),.3,(.3,1.3),(.03,.07),(.25,.4),MK)
drops(9,1.49,(.8,1.9),(.3,1.6),.3,(.3,1.3),(.03,.07),(.25,.4),MK)
drops(20,BREAK,(1.,3.8),(1.0,4.2),.6,(.1,1.2),(.03,.07),(.3,.6),MH)
# slow motes of ink that lift off the seal
MO=[]; rm=random.Random(8)
for i in range(46): MO.append((inst(fx["bead"],"mo",MK if i%4 else MH),rm.uniform(.75,2.2),rm.uniform(0,TAU),rm.uniform(.5,1.95),rm.uniform(.35,.9),rm.uniform(.012,.03),rm.uniform(.5,.95)))
GL=[(inst(fx["glint"],"gl",MW),*q) for q in((.40,(1.25,-1.3,.30),.30),(.42,(-1.7,-.6,.25),.24),(.44,(.4,1.6,.5),.26),(TIGHT+.05,(.34,-.32,1.28),.36),(TIGHT+.08,(-.36,-.25,.95),.26),(TIGHT+.10,(.2,-.4,.42),.24),(BREAK+.01,(-.2,-.5,1.1),.42),(BREAK+.05,(1.3,-.8,.5),.26),(BREAK+.08,(-1.4,-.9,.3),.30),(BREAK+.12,(.7,-.4,1.5),.22))]
fl=bpy.data.lights.new("pt","POINT"); fl.color=(1,.42,.25); fl.shadow_soft_size=.5; fo=bpy.data.objects.new("pt",fl); s.collection.objects.link(fo); fo.location=(0,-.9,.35)
def beam(o,p,d,l,w):
    q=d.to_track_quat("Z","Y"); place(o,p,q,(w,w,l))
def update(t,f):
    # camera: slow push and orbit, kick on the three beats
    sh=[shake(t,HIT+.01,.055,.30),shake(t,TIGHT+.02,.030,.22),shake(t,BREAK,.040,.28)]; sx,sy=sum(q[0] for q in sh),sum(q[1] for q in sh)
    az=math.radians(-90+lerp(-13,-1,sm(t/END))); dist=lerp(6.45,5.95,sm(t/2.0)); look(cam,(math.cos(az)*dist+sx,math.sin(az)*dist,2.35+sy),(sx*.5,0,.58+sy*.5),40)
    fig.pose(bodypose(t)); fig.param(flash=.85*(1 if HIT<=t<HIT+.03 else 0)+.8*(1 if BREAK<=t<BREAK+.03 else 0))
    # seal
    rv=eo(ramp(t,HIT,HIT+.26),1.7); rot=math.radians(-62)*(1-expo(ramp(t,HIT,HIT+.42))); sc=.62+.38*back(ramp(t,HIT,HIT+.24),2.2)
    pl=sum(bump(t,x,x+.42,.45) for x in(TIGHT,1.14,1.50)); show(seal,HIT<=t<BREAK); place(seal,(0,0,.006),(0,0,rot),(sc,sc,1)); P(seal,reveal=rv,gone=0,glow=.42*(1-ramp(t,.45,.8))+.10+.50*pl,hot=.75*(1-ramp(t,HIT+.02,HIT+.12)))
    for o,c,ax,sp,ph in PL:
        x=t-BREAK; show(o,0<=x<.95)
        if 0<=x<.95:
            r=c.length; dl=.05*r/2.3; y=max(0,x-dl); k=eo(ramp(y,0,.75),2.2); out=c.normalized()*(.03+.34*k*sp*(r/2.3+.25)); z=.008+.42*k*sp*(1.15-r/3.2)-.10*k*k; place(o,c+out+Vector((0,0,max(.008,z))),tuple(q*.75*k for q in ax),1-.18*k)
            P(o,reveal=1,gone=cl(.0+ramp(y,.10+.10*ph,.62+.22*ph)),glow=.30*(1-ramp(y,0,.25))+.05,hot=float(x<.052))
    # bindings
    for i,b in enumerate(RB):
        t0=.46+.018*i; gr=sm(ramp(t,t0,t0+.36)) ; on=t>t0 and t<BREAK+.62; show(b.o,on)
        if on:
            pth=ribpath(i,t); b.shape(pth,lambda s_,q:(.150+.012*(i%2))*(1-.25*np.clip((q-.9)/.1,0,1)))
            pu=-.3 
            for x in(TIGHT-.02,1.12,1.48):
                if x<=t<x+.42: pu=lerp(-.15,1.2,ramp(t,x,x+.40))
            P(b.o,grow=gr*1.001,gone=ramp(t,BREAK+.05+.02*i,BREAK+.50),script=.60*ramp(t,.62,.90)+.40*bump(t,TIGHT,TIGHT+.5,.4),pulse=pu,hot=float(TIGHT+.03<=t<TIGHT+.062 or BREAK<=t<BREAK+.045))
        w=SB[i]; g1=eo(ramp(t,t0+.02,t0+.40),1.6); g0=ei(ramp(t,t0+.10,t0+.50),1.3); on=t0+.02<t<t0+.50; show(w.o,on)
        if on:
            pth=ribpath(i,t)
            def out(q,pth=pth):
                p,nr=pth(q); d=p.copy(); d[:,2]=0; p=p+d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-6)*(.10+.08*q)[:,None]; p[:,2]+=.10; return p,nr
            w.shape(out,lambda s_,q:.075+0*q,g1,max(0,g0-.02)); P(w.o,a=.95*(1-ramp(t,t0+.34,t0+.50)))
    # anticipation arcs drawing in on the ground
    for o,an,r,dl,h,sg in ARC:
        x=ramp(t,.04+dl,.34); show(o,0<x<1)
        if 0<x<1: q=lerp(r,.35,ei(x,2.2)); place(o,(0,0,.03+h*(1-x)),(0,0,an+sg*0+1.9*x),(q,q,1)); P(o,a=.85*math.sin(PI*x**.7)**.7)
    # hit burst
    def burst(S,t0,d,org,w0,grow=.35,inner=.10):
        for o,dr,l,w,ph in S:
            x=(t-t0)/(d*(.75+.4*ph)); show(o,0<=x<1)
            if 0<=x<1: e=eo(x,3); L=l*(grow+(1-grow)*e)*(1-ei(x,3)*.55); beam(o,Vector(org)+dr*(inner+l*.55*e*x),dr,L,w0*w*(1-x)**.8*(1.2)); P(o,a=1)
    burst(S1,HIT,.115,(0,0,.05),1.5); burst(S2,HIT+.01,.17,(0,0,.0),.55,.5); burst(S3,HIT+.05,.24,(0,0,.03),1.0,.80,.55)
    burst(S4,TIGHT+.035,.11,(0,-.05,.95),.62,.3,.30); burst(S5,BREAK+.02,.22,(0,0,.75),.85,.80,.25)
    x=t-HIT; show(disc,0<=x<.05); place(disc,(0,0,.012),(0,0,0),(2.0+16*x,2.0+16*x,1)); P(disc,a=.95 if x<.034 else .5)
    for i,(o,t0,d,r0_,r1,h) in enumerate(((CR[0],HIT+.025,.40,.55,1.62,.80),(CR[1],HIT+.05,.46,.30,1.12,1.20),(CR[2],BREAK+.02,.38,.30,1.05,.95))):
        x=(t-t0)/d; show(o,0<x<1)
        if 0<x<1: rr=lerp(r0_,r1,eo(x,3)); hh=h*(expo(x*1.9)*(1-.55*ei(x,2.2))); place(o,(0,0,-.01),(0,0,i*1.9+.35*eo(x)),(rr,rr,max(.01,hh))); P(o,hot=1-ramp(x,.02,.36),gone=ramp(x,.38,1.))
    for o,t0,d,r0_,r1,h in((CW,HIT+.0,.09,.55,1.35,1.15),(CW2,TIGHT+.03,.09,.30,.62,1.5)):
        x=(t-t0)/d; show(o,0<=x<1)
        if 0<=x<1: q=lerp(r0_,r1,eo(x)); place(o,(0,0,0),(0,0,.7),(q,q,h*(.45+.55*eo(x)))); P(o,a=1,gone=ramp(x,.45,1.1))
    for b,an,r,sp,w,dl in SHK:
        t0,mx=(BREAK+.01+dl,.85) if t>=BREAK else (HIT+.02+dl,1.); x=(t-t0)/.42; show(b.o,0<x<1)
        if 0<x<1:
            q=mx*r*lerp(.30,1,eo(x,3.2)); a0=an+1.1*eo(x,2)
            def pth(u,q=q,a0=a0,sp=sp): g=a0+sp*(1-u); return np.c_[np.cos(g)*q,np.sin(g)*q,.022+0*g],np.array([[0,0,1.]])*np.ones((len(u),1))
            b.shape(pth,lambda s_,u:w*(1-.75*x)+0*u); P(b.o,a=1-ei(x,2))
    for o,t0,d,r0_,r1,sp,al in((W1,HIT+.03,.95,.9,2.65,1.5,.48),(W3,HIT+.05,.70,.6,2.45,-1.9,.85),(W2,TIGHT+.03,.60,.4,1.55,2.1,.55)):
        if t>=BREAK and o is W1: t0,d,r1,al=BREAK+.02,.68,2.6,.50
        if t>=BREAK and o is W3: t0,d,r1,al=BREAK+.03,.6,2.2,.7
        if o is W2 and 1.12<t<1.46: t0,d,r1,al=1.13,.40,1.05,.42
        if o is W2 and 1.46<=t<BREAK: t0,d,r1,al=1.49,.36,1.05,.42
        x=(t-t0)/d; show(o,0<x<1); q=lerp(r0_,r1,eo(x,2.8)); place(o,(0,0,.016+.004*(o is W1)),(0,0,sp*eo(x,2)),(q,q,1)); P(o,a=al*min(1,cl(x)*14),gone=ramp(x,.12,1.))
    for b,t0,z in TUG:
        x=ramp(t,t0,t0+.26); show(b.o,0<x<1)
        if 0<x<1:
            def pth(u,z=z,x=x,t0=t0): g=t0*9+5.6*u+1.2*eo(x); q=brad(g,z+0*g)+.02+.42*(1-eo(x,2.6)); return np.c_[C0[0]+np.cos(g)*q,C0[1]+np.sin(g)*q,z+.10*np.sin(g+t0*5)],np.c_[np.cos(g),np.sin(g),0*g]
            b.shape(pth,lambda s_,u:.050*(1-.6*x)+0*u); P(b.o,a=.95*(1-ei(x,2)))
    for o,t0,p,v,sz,lf,gv,kd in DR:
        x=t-t0; q=p+v*x+Vector((0,0,-.5*gv*x*x)); on=0<=x<lf and q.z>-.02; show(o,on)
        if on: vv=v+Vector((0,0,-gv*x)); beam(o,q,-vv if vv.length>0 else Vector((0,0,1)),sz*(1+.22*vv.length)*(1-ei(x/lf,3)),sz*1.15*(1-ei(x/lf,2))); P(o,a=1)
    for o,t0,an,r,h,sz,lf in MO:
        x=(t-t0)/lf; show(o,0<x<1)
        if 0<x<1: place(o,(math.cos(an+.35*x)*r,math.sin(an+.35*x)*r,.02+h*eo(x,1.7)),(0,0,0),(sz,sz,sz*(1+1.6*(1-x)))) ; q=math.sin(PI*x**.6); o.scale=(sz*q,sz*q,sz*q*1.9); P(o,a=1)
    for o,t0,p,sz in GL:
        x=(t-t0)/.20; show(o,0<x<1)
        if 0<x<1: q=sz*math.sin(PI*x**.45); o.matrix_world=Matrix.Translation(Vector(p))@cam.matrix_world.to_3x3().normalized().to_4x4()@Matrix.Rotation(.5*x,4,"Z")@Matrix.Rotation(PI/2,4,"Z")@Matrix.Scale(q,4); P(o,a=1)
    fl.energy=650*(1-ramp(t,HIT,HIT+.14))*(t>=HIT)+260*(1-ramp(t,TIGHT+.03,TIGHT+.2))*(t>=TIGHT+.03)+420*(1-ramp(t,BREAK,BREAK+.16))*(t>=BREAK)
run(s,update,a)


