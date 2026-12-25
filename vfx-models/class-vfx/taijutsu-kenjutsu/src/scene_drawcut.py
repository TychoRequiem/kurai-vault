import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fx import *
random.seed(11)
GROUND=hexc("#3d424d"); s,cam,flash=stage(GROUND,hexc("#2b2f38"),hexc("#6f7d92"),hexc("#1c2233"),sun=3.6,sun_dir=(.55,.75,.8),fog=(9,36))
fig=load("figure"); bits=load("bits"); dc=load("drawcut"); GR=json.load(open(os.path.join(M,"drawcut_grid.json")))
LJ=json.load(open(os.path.join(M,"drawcut_line.json"))); LINE=[V(p) for p in LJ["line"]]; LEN=LJ["len"]
for k,o in dc.items(): add_uv(o,GR[k])
for d in (fig,bits):
    for o in d.values(): o.hide_render=True
mats=dict(dark=lit("dark",hexc("#2a2f3d")),top=lit("top",hexc("#b9b4a8")),belt=lit("belt",hexc("#7a2f2c")),skin=lit("skin",hexc("#c99f7f")),hair=lit("hair",hexc("#191a20")),wrap=lit("wrap",hexc("#8d8a84")),steel=lit("steel",hexc("#dfe6ee"),.22,.9),hilt=lit("hilt",hexc("#23242c")))
dm=lit("dummy",hexc("#7f8590")); dmd=lit("dummyd",hexc("#5d636e"))
hero=Man(fig,mats,True); foe=Man(fig,dict(dark=dmd,top=dm,belt=dmd,skin=dm,hair=dmd,wrap=dm,steel=dm,hilt=dm)); foe.o["hair"].hide_render=True
# ---- timing
T0=.62; DD=.17; TC=T0+.035; TH=.775   # dash start, dash length, cut start, hit
X0,X1=-3.6,1.55
# ---- materials: steel-white with a cool shadow side
W=hexc("#f7fbff"); 
main=slash_mat("main",[(0,hexc("#2b3654",1.05)),(.17,hexc("#4a5d86",1.1)),(.33,hexc("#7f97bd",1.12)),(.50,hexc("#adc1dd",1.)),(.67,hexc("#dae4f1",.97)),(.93,tuple(4.*c for c in W))],su=.9,sv=13,tear=.45,strands=.55,tip=.10,L=LEN)
core=slash_mat("core",[(0,hexc("#dfe9f8",3.)),(.3,tuple(8*c for c in W))],su=.7,sv=3,tear=.2,strands=.3,tip=.05,L=LEN)
ink=slash_mat("ink",[(0,hexc("#0b1020")),(.6,hexc("#131b33"))],su=.8,sv=12,tear=.5,strands=.4,tip=.12,L=LEN,inner=.28,seed=3.)
air=slash_mat("air",[(0,hexc("#8fb0d6",.8)),(.5,hexc("#c4d9ef",.95))],su=.6,sv=17,tear=.6,strands=.6,tip=.2,L=LEN,inner=.52,seed=7.)
thin=slash_mat("thin",[(0,hexc("#aebfd8",1.05)),(.4,tuple(3.2*c for c in W))],su=.6,sv=2,tear=.25,strands=.2,tip=.04,L=LEN,seed=5.)
DUST=[(0,hexc("#4a505d")),(.50,hexc("#6e7685")),(.74,hexc("#979fad")),(.92,hexc("#bcc3ce"))]
gst=slash_mat("gst",[(0,hexc("#6d7585")),(.4,hexc("#a3abb9")),(.72,hexc("#dfe4ec"))],su=1.1,sv=9,tear=.6,strands=.9,tip=.2,L=7,inner=.34,seed=9.)
puffm=puff_mat("puff",DUST,light=(.4,.55,.72))
hot=flat_mat("hot",W,7.); warm=flat_mat("warm",hexc("#ffc46b"),3.2); pale=flat_mat("pale",hexc("#dbe7f5"),1.2); dark=flat_mat("darkl",hexc("#10162a"),1.)
S={k:fx(o,m) for k,(o,m) in dict(main=(dc["main"],main),core=(dc["core"],core),ink=(dc["ink"],ink),air=(dc["air"],air),arc1=(dc["arc1"],thin),arc2=(dc["arc2"],thin),arc3=(dc["arc3"],thin),arc4=(dc["arc4"],thin),gst=(dc["gst"],gst),gst2=(dc["gst2"],gst),ringA=(dc["ringA"],gst),ringB=(dc["ringB"],gst)).items()}
def mk(src,mat,n):
    r=[]
    for i in range(n):
        o=bits[src if isinstance(src,str) else src[i%len(src)]].copy(); o.data=o.data
        s.collection.objects.link(o); o.visible_shadow=False; o.material_slots
        r.append(o)
    return r
def inst(src,mat):
    o=bits[src].copy(); o.data=bits[src].data.copy(); o.data.materials.clear(); o.data.materials.append(mat); o.visible_shadow=False; s.collection.objects.link(o); return o
def many(src,mat,n):
    b=[inst(k,mat) for k in (src if isinstance(src,list) else [src])]; r=list(b)
    while len(r)<n: c=b[len(r)%len(b)].copy(); s.collection.objects.link(c); r.append(c)
    return r[:n]
star=inst("star",hot); star2=inst("star",hot); hline=inst("star",hot); star3=inst("star",flat_mat("halo",hexc("#a9c0de",1.),1.)); glint=inst("star",hot)
PUFF=["puff0","puff1","puff2","puff3"]
# ---- particles (all analytic)
sparks=[]
for o in many("needle",warm,30)+many("needle",hot,18):
    a=random.gauss(0,.55); b=random.gauss(.25,.45); base=V((.35,-1.,.55)).normalized()
    d=(base+V((random.gauss(0,.45),random.gauss(0,.4),random.gauss(.1,.4)))).normalized()
    if random.random()<.3: d=(V((1,.5,.3))+V((random.gauss(0,.5),random.gauss(0,.5),random.gauss(0,.4)))).normalized()
    sparks.append((o,V((3.0,1.35,1.55)),d*random.uniform(5,15),random.uniform(.2,.6),random.uniform(.7,1.5),TH+random.uniform(-.01,.03)))
chips=[]
for o in many("needle",hot,54):
    u=random.uniform(.30,.97)**.8; i=int(u*(len(LINE)-2)); p=LINE[i]; t=(LINE[i+1]-LINE[i]).normalized(); n=t.cross(V((0,.36,1)).normalized())
    if n.dot(p-V((1.2,0,1.2)))<0: n=-n
    born=TC+(TH-TC)*u+random.uniform(.02,.16)
    chips.append((o,p+n*random.uniform(-.25,.35),t*random.uniform(1.,5.)+n*random.uniform(.3,1.8)+V((0,0,random.uniform(-.2,.8))),random.uniform(.18,.5),random.uniform(.35,.9),born))
puffs=[]
def addp(n,fn):
    for i,o in enumerate(many(PUFF,puffm,n)): puffs.append((o,)+fn(i,n))
# launch burst: kicked backwards from the push-off foot
addp(20,lambda i,n:(V((X0-.15,random.uniform(-.15,.25),.10)),V((-random.uniform(-.4,2.2),random.uniform(-1.5,1.7),random.uniform(.1,.9))),random.uniform(.16,.40),random.uniform(.26,.48),T0+random.uniform(0,.04)))
# trail along the dash
addp(26,lambda i,n:(V((mix(X0+.3,X1-.3,(i/(n-1))**1.2)+random.uniform(-.25,.25),random.uniform(-.45,.5),.06)),V((-random.uniform(.2,1.4),random.uniform(-.8,.9),random.uniform(.15,.6))),random.uniform(.06,.20),random.uniform(.2,.48),T0+.02+DD*i/n+random.uniform(0,.03)))
# skid: pushed forward past the planted foot
addp(20,lambda i,n:(V((X1+.55,random.uniform(-.3,.25),.09)),V((random.uniform(.6,3.4),random.uniform(-1.8,2.1),random.uniform(.1,.7))),random.uniform(.13,.32),random.uniform(.45,.85),T0+DD-.015+random.uniform(0,.05)))
lines=[]
for i,o in enumerate(many("ribbon",pale,9)+many("ribbon",dark,6)):
    lines.append((o,random.uniform(X0-.2,X0+2.8),random.uniform(-.38,.42),random.uniform(.25,1.65),random.uniform(1.1,2.9),random.uniform(.010,.030)*(1.5 if i>=9 else 1),random.uniform(0,.03)))
# ---- poses
b=dict(pyaw=-16,plean=16,cyaw=14,clean=10,hyaw=0,hpit=6,pel=(-.04,0,.80),hR=(.24,.17,.93),hL=(.10,.24,.90),eR=(.3,-1,-.5),eL=(-1,.6,-.2),fR=(.36,-.10,0),fL=(-.40,.15,0),tR=(0,0),tL=(28,0),sd=(.93,-.12,.30),se=(.3,0,-1),flap=0,inS=1,grip=.03)
def P(**k): d=dict(b); d.update(k); return d
stand=P(); coil=P(pel=(-.10,0,.66),plean=30,clean=16,cyaw=30,hpit=8,hR=(.22,.20,.80),hL=(.06,.25,.77),fR=(.42,-.10,0),fL=(-.50,.17,0),tL=(32,18))
dash=P(pel=(.05,0,.66),plean=44,clean=12,cyaw=26,hpit=12,hR=(.34,.16,.86),hL=(.05,.27,.76),fR=(.50,-.08,.10),fL=(-.78,.12,.20),tL=(10,60),tR=(0,-18),flap=22)
cutm=P(pel=(.08,0,.64),plean=26,clean=8,cyaw=-8,pyaw=-6,hpit=6,hR=(.66,-.04,1.14),hL=(-.10,.40,.86),sd=(.9,.35,.15),se=(.2,-1,-.2),fR=(.62,-.10,0),fL=(-.62,.16,.02),tL=(24,24),tR=(0,0),inS=0,flap=10,eL=(-1,.8,0))
cute=P(pel=(.10,0,.62),plean=17,clean=4,cyaw=-34,pyaw=-18,hyaw=-6,hpit=2,hR=(.26,-.60,1.42),hL=(-.24,.46,.95),sd=(-.10,-.80,.62),se=(-.9,-.1,.1),fR=(.66,-.10,0),fL=(-.68,.18,0),tL=(30,14),tR=(0,0),inS=0,flap=-10,eL=(-1,.8,0),eR=(0,-1,-.6))
sett=P(pel=(.08,0,.66),plean=13,clean=3,cyaw=-28,pyaw=-16,hyaw=-4,hpit=3,hR=(.30,-.58,1.28),hL=(-.20,.44,.92),sd=(.10,-.86,.40),se=(-.6,-.3,-.4),fR=(.66,-.10,0),fL=(-.68,.18,0),tL=(30,14),tR=(0,0),inS=0,flap=0,eL=(-1,.8,0),eR=(0,-1,-.6))
HK=[(0.,stand,None),(.40,coil,None),(T0-.02,P(**{**coil,"pel":(-.13,0,.635)}),None),(T0+.05,dash,2),(T0+.10,cutm,1),(TH-.005,cute,2),(1.05,cute,None),(1.55,sett,None)]
f0=dict(pyaw=0,plean=0,cyaw=0,clean=2,hyaw=0,hpit=0,pel=(0,0,.93),hR=(.10,-.27,.80),hL=(.10,.27,.80),eR=(-1,-.4,0),eL=(-1,.4,0),fR=(.06,-.13,0),fL=(-.06,.13,0),tR=(-14,0),tL=(14,0),sd=(1,0,0),se=(0,0,-1),flap=0)
f1=dict(f0,pel=(-.20,.02,.80),plean=-22,clean=-14,cyaw=-24,hpit=-16,hR=(.42,-.42,1.05),hL=(.40,.50,1.12),fR=(-.10,-.16,.0),fL=(-.42,.20,.0),tR=(-14,-16),tL=(24,0),flap=-8)
f2=dict(f0,pel=(-.30,.0,.74),plean=14,clean=16,cyaw=-10,hpit=20,hR=(.20,-.22,.66),hL=(.24,.26,.70),fR=(-.10,-.16,0),fL=(-.58,.20,0),tL=(24,8))
FK=[(0,f0,None),(TH,f0,None),(TH+.10,f1,3),(TH+.42,f2,None)]
def dashx(t): 
    k=lin(T0,T0+DD,t); return mix(X0,X1,1-(1-k)**1.9)+.16*out(lin(T0+DD-.02,T0+DD+.35,t),3)
def ball(p,v,t,drag,g=0.):
    k=(1-math.exp(-drag*t))/drag; return p+v*k+V((0,0,-.5*g*t*t))
CAMQ=None
def update(t):
    x=dashx(t); hero.pose((x,0,0),0,lerp_pose(HK,t)); fxk=.55*out(lin(TH,TH+.4,t),3); foe.pose((3.05+fxk,0,0),math.pi,lerp_pose(FK,t))
    # camera: gentle push in, drifting along with the dash; small settle on the hit
    e=ss(.1,1.7,t); sh=math.exp(-max(t-TH,0)*13)*(t>=TH); cx=mix(-.10,.92,ss(.30,1.15,t))+.85*ss(.90,1.75,t)
    pos=V((mix(3.0,3.5,e)+cx*.5,mix(8.5,7.9,e)-1.1*ss(.95,1.8,t),mix(2.75,2.6,e)-.25*ss(.95,1.8,t))); tg=V((cx,0,1.16))+V((math.sin(t*95)*.045,0,math.cos(t*120)*.05))*sh
    look(cam,pos,tg,.012*math.sin(t*100)*sh,36.5)
    # ---- the cut
    h=lin(TC,TH,t); H=1.12*(h**.85); go=out(lin(TH-.03,TH+.55,t),3)
    vis=t>=TC
    def sl(k,head,tail,er,al,dr=.30,sc=.05):
        o=S[k]; o.color=(head,tail,er,al); sc=1+sc*go; c=V((1.2,0,1.2)); o.location=c-c*sc+V((dr,-.05,.05))*go; o.scale=(sc,)*3; hide(o,not vis or al<=.003)
    td=lin(TH+.075,TH+.50,t); tail=td**.8*1.06
    sl("main",H,tail,-.35+1.45*lin(TH+.10,TH+.50,t)**1.1,1.)
    sl("core",H+.02,lin(TH+.03,TH+.30,t)*1.1,-.4+1.5*lin(TH+.08,TH+.32,t),1.,.34,.06)
    sl("ink",H-.03,lin(TH+.13,TH+.62,t)*1.02,-.35+1.5*lin(TH+.12,TH+.62,t),1.,.10,.01)
    sl("air",H-.05,lin(TH+.02,TH+.45,t)*1.0,-.3+1.45*lin(TH+.02,TH+.46,t),.5,.05,-.02)
    for k,dl,ln in (("arc1",.012,.34),("arc2",.0,.26),("arc3",.03,.30),("arc4",.02,.24)):
        hh=1.1*lin(TC+dl,TH+dl+.02,t); sl(k,hh,1.08*lin(TH-.02+dl,TH+dl+ln,t)**1.3,-.4,1.,.42,.10)
    # ---- ground strokes
    g=lin(T0+.01,T0+DD+.03,t)
    for k,dl in (("gst",0),("gst2",.03)):
        o=S[k]; o.color=(1.15*g,1.0*lin(T0+.14+dl,T0+.62+dl,t),-.35+1.45*lin(T0+.16+dl,T0+.66+dl,t),.92); hide(o,t<T0 or t>T0+.72)
    for k,p,q,r0,r1,b0,ln in (("ringA",(X0-.1,0,.28),Quaternion((0,1,0),math.radians(-78)),.35,1.05,T0,.26),("ringB",(X1+.75,.05,.04),Quaternion((0,0,1),.4),.4,1.75,T0+DD-.02,.42)):
        a=lin(b0,b0+ln,t); o=S[k]; trs(o,p,q,mix(r0,r1,out(a,3))); o.color=(1.2,a**1.6*.7,-.3+1.45*a**1.3,.85); hide(o,a<=0 or a>=1)
    # ---- glints and flash
    cq=cam.matrix_world.to_quaternion()@Quaternion((1,0,0),math.radians(-90))
    def st(o,p,s0,rot,a): trs(o,p,cq@Quaternion((0,1,0),rot),s0); o.color=(0,0,0,a); hide(o,s0[0]<.01 if isinstance(s0,tuple) else s0<.01)
    gk=lin(.40,.56,t); g1=math.sin(math.pi*gk)**1.5*.34 if 0<gk<1 else 0
    gp=hero.sheathm@V((-.03,0,.02))+ (cam.matrix_world.translation-hero.sheathm.translation).normalized()*.35; st(glint,gp,g1,gk*.5,1)
    hp=V((2.95,.0,1.36)); hp=hp+(cam.matrix_world.translation-hp).normalized()*1.9; k=lin(TH-.02,TH+.02,t); f=(1-lin(TH+.02,TH+.125,t))
    a=k*f**1.5; st(star,hp,(1.25*a,1,1.05*a) if a>0 else 0,.12,1); st(star3,hp-(cam.matrix_world.translation-hp).normalized()*.12,(1.75*a**.7,1,1.45*a**.7) if a>0 else 0,.12,1); st(star2,hp,(.7*a,1,.7*a) if a>0 else 0,.12+math.pi/4,1)
    a=k*(1-lin(TH+.03,TH+.13,t))**2; st(hline,hp,(3.6*(.4+.6*k)*(a>0),1,.10*a) if a>0 else 0,math.radians(-14),1)
    # ---- needles
    cp=cam.matrix_world.translation
    for o,p,v,life,sz,b0 in sparks+chips:
        a=t-b0
        if a<=0 or a>=life: hide(o,True); continue
        q=a/life; pp=ball(p,v,a,5.5,3.2); vv=v*math.exp(-5.5*a)+V((0,0,-3.2*a)); L=(.07+vv.length*.045)*sz; w=.40*sz*(1-q)**.8
        hide(o,pp.z<.01); trs(o,pp,align_x(vv),(L,w*.55,w*.55)); o.color=(0,0,0,1)
    for o,p,v,sz,life,b0 in puffs:
        a=t-b0
        if a<=0 or a>=life: hide(o,True); continue
        q=a/life; pp=ball(p,v,a,4.5); pp.z=max(pp.z,sz*.25)+.10*q; hide(o,False); r=sz*(.35+.85*out(q,3))
        trs(o,pp,Quaternion((0,0,1),math.atan2(v.y,v.x)+(sz*9-2)*.3)@Quaternion((1,0,0),q*.8),(r*1.5,r*1.05,r*.72)); o.color=(max(0,q-.12)/.88,.10*(1-q)-.02,0,1)
    for o,lx,ly,lz,ln,w,dl in lines:
        fr=clamp((lx+ln*.95-X0)/(X1-X0),0,.97); b0=T0+dl*.5+DD*(1-(1-fr)**(1/1.9)); a=lin(b0,b0+.20,t); hide(o,a<=0 or a>=1); L=ln*math.sin(math.pi*min(1,a*1.0+.08))**.7
        trs(o,(lx+ln*.5+.25*out(a,2),ly,lz),None,(max(L,.01),1,w*(1-a)**.6)); o.color=(0,0,0,.95)
    flash.location=(2.4,.9,1.6); flash.data.color=(.82,.91,1); flash.data.energy=520*lin(TC,TH,t)*math.exp(-max(t-TH-.03,0)*11)
    m={}
    hit=lin(TH-.02,TH-.005,t)*math.exp(-max(t-TH-.02,0)*26)
    m["white"]=.03*hit; m["exp"]=1+.45*hit; m["wcol"]=[1,.97,.93]; dk=lin(T0,TC+.02,t)*(1-ss(TH+.05,TH+.45,t)); pass
    m["bloom"]=.75; return m
if __name__=="__main__": run("drawcut",update,150)





