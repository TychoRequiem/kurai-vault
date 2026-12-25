"""Ninjutsu: Breath Out. One breath fills a sail of chakra cloth; whatever flies into it is thrown back, but whoever walks goes straight through."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c2b import *
COB=(.10,.26,.95); SKY=(.32,.62,1.); PALE=(.84,.95,1.); DEEP=(.03,.07,.34)
THROW,BREATH,TOUCH,SNAP,WALK,THRU,END=.22,.46,.66,.86,1.40,1.98,2.75
HX=-2.05; SX=-1.00; SC=Vector((SX,0,1.30)); HS=1.18
KN=[(-.42,.38),(.05,.55),(.45,.20),(-.20,-.18),(.30,-.38)]      # where the five knives meet the cloth (y, z in halves)
def depth(k):
    wr=lambda u,v:.030*math.sin(7*u+4*v)+.022*math.sin(9*v-5*u); dome=lambda u,v:max(0,(1-u*u)*(1-v*v))**.62
    if k==0: return lambda u,v:.10*math.sin(4*u+2*v)+2*wr(u,v)
    if k==1: return lambda u,v:.42*dome(u,v)+wr(u,v)-sum(.20*math.exp(-((u-a)**2+(v-b)**2)/.022) for a,b in KN)
    if k==2: return lambda u,v:.70*dome(u,v)+wr(u,v)-sum(.11*math.exp(-((u-a)**2+(v-b)**2)/.022) for a,b in KN)
    if k==3: return lambda u,v:1.12*dome(u,v)+.4*wr(u,v)
    p=(k-4)*1.9; return lambda u,v,p=p:(.17*math.sin(3.4*v+p)+.10*math.sin(5*u-2*v+p*1.3)+.12*dome(u,v))*(.35+.65*(1-v)/1.3)
STAGE=[(0,0),(1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(5,1),(6,1),(4,2),(5,3)]      # (shape, burn cell)
def meshes():
    M={}; n=12
    for i,(k,ce) in enumerate(STAGE):
        f=depth(k); pull=(1.,.95,.92,.86,.95,.95,.95)[k]; P=[];Q=[]
        for a in range(n+1):
            v=a/n*2-1; P.append([]); Q.append([])
            for b in range(n+1): u=b/n*2-1; c=1+.06*(u*u*v*v); P[-1].append((f(u,v)*HS,u*HS*pull*c,v*HS*pull*c+(-.10*(1-u*u) if k>3 and v>.9 else 0))); Q[-1].append(((ce%2+.004+.992*(b/n))/2,(1-ce//2+.004+.992*a/n)/2))
        M["sail_c%d"%i]=Geo().add(*grid(P,Q))
    M["wind"]=strip(1.,.5,n=8,cross=True)
    kn=[(-.02,-.011),(.16,-.030),(.24,-.006),(.24,.006),(.16,.030),(-.02,.011)]; M["x_knife"]=extrude([(.30,0),(.10,.034),(.02,.012),(-.14,.012),(-.14,-.012),(.02,-.012),(.10,-.034)],-.010,.010,.004); return M
def stage(t):
    if t<BREATH+.08: return 0
    if t<TOUCH+.03: return 1
    if t<SNAP-.03: return 2
    if t<SNAP+.20: return 3
    if t<THRU-.06: return 4+int((t-SNAP-.20)*7.5)%3
    return 7+min(3,int((t-THRU+.06)/.09))
def build():
    P_=[];E=[]
    def sp(t):
        x=eo(ramp(t,BREATH,BREATH+.10),2); return tuple(Vector((HX+.35,-.02,1.62)).lerp(SC,x)+Vector((.10*back(ramp(t,SNAP-.05,SNAP+.05))-.10*sm(ramp(t,SNAP+.2,SNAP+.5)),0,-.10*sm(ramp(t,SNAP+.25,THRU)))))
    P_.append(Piece("sail","sail",BREATH,THRU+.30,pos=sp,scale=[(BREATH,(.4,.12,.16)),(BREATH+.10,(1.,1.03,1.03),"out"),(TOUCH,(1,1,1)),(SNAP-.05,(.86,1,1)),(SNAP+.02,(1.08,1.03,1.03),"out"),(SNAP+.2,(1,1,1)),(THRU+.30,(1,1,1))],color=[(BREATH,PALE),(BREATH+.14,COB),(SNAP-.04,COB),(SNAP,SKY),(SNAP+.22,COB),(THRU,COB),(THRU+.08,SKY),(THRU+.3,SKY)],a=[(BREATH,.6),(BREATH+.06,.97),(THRU+.18,.97),(THRU+.30,0)],cell=stage,tex="sail"))
    # the breath itself
    for i,(dy,dz,k) in enumerate(((0,0,1.),(.10,.16,.8),(-.10,-.15,.8))): t0=BREATH-.03+.03*i; P_.append(Piece("breath%d"%(i+1),"wind",t0,t0+.40,pos=[(t0,(HX+.40,-.05+dy*.4,1.58+dz*.3)),(t0+.12,(HX+.85,dy,1.45+dz),"out"),(t0+.4,(HX+1.05,dy*1.5,1.42+dz*1.6))],rot=(40*i,0,0),scale=[(t0,(.3,.12,.12)),(t0+.10,(1.05*k,.40,.40),"out"),(t0+.4,(1.15*k,.5,.5))],color=[(t0,PALE),(t0+.3,SKY)],a=[(t0+.05,.9),(t0+.4,0)],cell=er(t0+.08,t0+.4,4),tex="sweep",grid=(1,4)))
    for i,(y,z,L) in enumerate(((-.62,.95,1.7),(.35,1.65,1.9),(-.10,.42,1.6))): t0=SNAP+.02*i; P_.append(Piece("gust%d"%(i+1),"wind",t0,t0+.40,pos=[(t0,(SX+1.1,y,z)),(t0+.4,(SX+3.1,y*1.15,z),"out")],rot=(25+50*i,0,0),scale=[(t0,(.5,.3,.3)),(t0+.1,(L,.46,.46),"out"),(t0+.4,(L*1.1,.30,.30))],color=[(t0,PALE),(t0+.3,SKY)],a=[(t0+.12,.85),(t0+.4,0)],cell=er(t0+.10,t0+.4,4),tex="sweep",grid=(1,4)))
    E.append(plume("dust_1",BREATH+.04,5,(SX,0,.1),box=(.4,1.8,0),dir=(.6,0,.6),spread=40,speed=(.6,1.6),size=.9,life=(.4,.6))); E.append(plume("dust_2",SNAP+.01,11,(SX+.8,0,.12),box=(.7,2.0,0),dir=(1,0,.12),spread=22,speed=(4.,7.5),size=1.35,life=(.65,1.),seed=7,drag=3.4)); E.append(plume("dust_3",1.16,5,(1.9,0,.1),box=(1.3,1.4,0),spread=60,speed=(.4,1.),size=.6,life=(.3,.5),seed=11))
    E.append(bits("threads",THRU,12,(SX,0,1.2),box=(.3,2.0,2.0),dir=(-.3,0,1),spread=60,speed=(.3,1.1),size=.17,life=(.5,.85),cols=(SKY,COB),acc=(0,0,.5),drag=1.,seed=9));
    # film only: the knives
    r=random.Random(5)
    for i,(a,b) in enumerate(KN):
        t0=THROW+.018*i; hitp=Vector((SX+.34,a*HS,1.30+b*HS)); st=Vector((1.55,-.25,1.45)); back_=Vector((1.55+r.uniform(-.2,1.5),a*2.6+r.uniform(-.2,.2),.10)); tf=SNAP+.30+r.uniform(0,.12); h=r.uniform(.5,1.1); tl=r.uniform(28,60)
        def kp(t,t0=t0,hitp=hitp,st=st,back_=back_,tf=tf,h=h):
            if t<TOUCH: return tuple(st.lerp(hitp,ramp(t,t0,TOUCH)))
            if t<SNAP: return tuple(hitp+Vector((.17*sm(ramp(t,TOUCH,SNAP)),0,0)))
            x=ramp(t,SNAP,tf); p=(hitp+Vector((.17,0,0))).lerp(back_,x); p.z+=h*4*x*(1-x); return tuple(p)
        def kr(t,tf=tf,tl=tl,b=b): return (0,180,0) if t<SNAP else (0,180+ (720+tl)*ramp(t,SNAP,tf)*1. if t<tf else 180+720+tl,0)
        P_.append(Piece("x_knife%d"%i,"x_knife",t0,END,pos=kp,rot=kr,color=(.10,.11,.14)))
    return P_,E
INH=dict(root=(-12,0,0),torso=(-22,0,0),head=(-20,0,0),armL=(-20,-62,0),armR=(-20,62,0),legL=(-10,-9,0),legR=(16,9,0))
EXH=dict(root=(10,0,0),torso=(26,0,0),head=(-20,0,0),armL=(44,-30,0),armR=(44,30,0),legL=(-38,-8,0),legR=(28,8,0))
EMPTY=dict(root=(4,0,0),torso=(22,0,0),head=(-4,0,0),armL=(-14,-8,0),armR=(-14,8,0),legL=(-14,-7,0),legR=(12,7,0))
TH0=dict(root=(4,0,0),torso=(4,0,-36),head=(-4,0,30),armL=(-60,-10,0),armR=(-60,0,70),legL=(-30,-6,0),legR=(24,6,0))
TH1=dict(root=(10,0,0),torso=(12,0,24),head=(-10,0,-20),armL=(20,-26,0),armR=(-88,46,0),legL=(-40,-6,0),legR=(32,6,0))
SHIELD=dict(root=(-8,0,0),torso=(-6,0,8),head=(20,0,0),armL=(-112,0,-36),armR=(-112,0,36),legL=(-24,-9,0),legR=(18,9,0))
WLK=dict(root=(4,0,0),torso=(6,0,-8),head=(2,0,6),armL=(24,-5,0),armR=(-26,5,0),legL=(-30,-2,0),legR=(28,2,0))
PART=dict(WLK,armR=(-96,0,-20),armL=(-70,-20,0))
HERO=[(0,GUARD6),(.12,GUARD6),(.36,INH,"out"),(BREATH-.05,INH),(BREATH+.05,EXH,"out"),(1.10,EXH),(1.5,EMPTY),(1.95,EMPTY),(2.12,GUARD6),(END,GUARD6)]
FOE=[(0,TH0),(THROW-.03,TH0),(THROW+.05,TH1,"out"),(.62,TH1),(.80,GUARD6),(SNAP+.02,GUARD6),(SNAP+.12,SHIELD,"out"),(1.22,SHIELD),(WALK,WLK),(WALK+.18,mirror(WLK)),(WALK+.36,WLK),(WALK+.50,PART),(THRU+.12,PART),(THRU+.30,GUARD6),(END,GUARD6)]
if __name__=="__main__":
    R=main("breath_out",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero,foe=cast(); L,lo=lamp(s,"sail",(.30,.55,1.)); lo.location=(SX+1.,-1.0,1.3)
        def update(t,f):
            sx,sz=many(t,(TOUCH,.02,.12),(SNAP,.055,.32)); k=sm(ramp(t,WALK,THRU)); look(cam,(3.5-.7*k+sx,-7.1+.3*k,2.05+sz),(-.02-.25*k+sx*.5,0,1.12+sz*.5),34)
            hero.pose(poses(HERO,t),(HX-.10*sm(ramp(t,.12,.36))+.16*eo(ramp(t,BREATH-.05,BREATH+.05)),0,0),math.radians(66))
            fx=2.0+.22*eo(ramp(t,SNAP,SNAP+.3),2)-3.02*ramp(t,WALK-.08,THRU+.22); foe.pose(poses(FOE,t),(fx,0,0),math.radians(-76)); L.energy=70*ramp(t,BREATH,BREATH+.1)*(1-ramp(t,THRU,THRU+.3))+300*bump(t,SNAP,SNAP+.4,.15); pl.update(t,cam)
        run(s,update,a,FPS)
