"""Medical: Lifeline Stitch. A needle sews through the air to a wounded friend, closes the wound, and one tug pulls the friend out of danger."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rkit import *
W=(1.5,1.5,1.5); MINT=(.45,1.0,.72); JADE=(.05,.72,.38); LEAF=(.015,.30,.17); DARK=(.006,.035,.024); RED=(.62,.02,.02)
THROW,ARRIVE,SEWN,TUG,LANDT,END=.30,.86,1.16,1.34,1.72,2.8
A=Vector((-1.72,-.12,1.22)); B=Vector((1.92,-.16,.82)); N=7; Yb=-.12
def knot(i):
    """points where the thread goes through the air, 0 .. N"""
    p=A.lerp(B,i/N); p.z+=.10*math.sin(PI*i/N); return p
def hop(i): return .46 if i%2==0 else -.40          # stitches go over and under in turn
def st(i): return THROW+(ARRIVE-THROW)*(i/N)
def meshes():
    M={}
    # one stitch: a half loop of cord, 1 long, 1 high, a little thicker in the middle
    g=Geo("solid",smooth=60); n,m=14,6; P=[];U=[]
    for i in range(n+1):
        t=i/n; c=Vector((t,0,math.sin(PI*t)**.85)); d=(Vector((min(1,t+.02),0,math.sin(PI*min(1,t+.02))**.85))-Vector((max(0,t-.02),0,max(0,math.sin(PI*max(0,t-.02)))**.85))).normalized(); u=Vector((0,1,0)); v=d.cross(u); r=.030+.018*math.sin(PI*t)
        P.append([c+u*(r*math.cos(TAU*k/m)*1.0)+v*(r*math.sin(TAU*k/m)*1.0) for k in range(m+1)]); U.append([(t*3,k/m) for k in range(m+1)])
    v,f,uv=grid(P,U); g.add(v,f,uv); M["stitch"]=g
    # the taut thread, 1 long along x
    g=Geo("solid",smooth=60); P=[[(i/8,.022*math.cos(TAU*k/m),.022*math.sin(TAU*k/m)) for k in range(m+1)] for i in range(9)]; v,f,uv=grid(P,[[(i*2.2,k/m) for k in range(m+1)] for i in range(9)]); g.add(v,f,uv); M["cord"]=g
    # needle: long four-sided spindle with an eye (gap) near the back
    g=Geo("neon"); spike(g,(-.16,0,0),(1,0,0),.62,.026,.18)
    for s in(1,-1): spike(g,(-.33,0,0),(1,0,s*.16),.21,.012,.5); spike(g,(-.13,0,0),(-1,0,s*.16),.21,.012,.5)
    M["needle"]=g
    M["swish"]=ribbon(lambda t:(t,0,.0),lambda t:(0,0,.5*math.sin(PI*min(1,t*.96+.02))**.7),16,2,cells=(1,8)); M["pull"]=lens(1.,.5,.10)
    M["wound"]=lens(1.,.13,.06,12)
    g=Geo("neon"); r=random.Random(7)
    for i in range(10): a=TAU*i/10+r.uniform(-.2,.2); spike(g,(math.cos(a)*.10,0,math.sin(a)*.10),(math.cos(a),r.uniform(-.3,.3),math.sin(a)),r.uniform(.3,.85),r.uniform(.018,.034))
    M["prick"]=g; M["petal"]=Geo().add([(0,0,0),(.30,-.16,.06),(.62,-.10,.05),(1,0,-.05),(.62,.10,.05),(.30,.16,.06)],[(0,1,5),(1,2,4),(1,4,5),(2,3,4)],[(.02,.5),(.3,.1),(.62,.2),(.98,.5),(.62,.8),(.3,.9)]); return M
def hero_pull(t): return eo(ramp(t,TUG,TUG+.10),2)
def friend_pos(t):
    x=ramp(t,TUG+.03,LANDT); e=sm(x)*.55+.45*eo(x,2); return Vector((lerp(2.0,-.62,e),lerp(0,-.42,x),.62*4*x*(1-x)))
def chest(t): p=friend_pos(t); return p+Vector((-.08,-.16,lerp(.82,1.12,sm(ramp(t,TUG,TUG+.12))) if t<LANDT else 1.0))
def build():
    P_=[];E=[]
    # stitches: each jumps up as the needle passes, all flatten when the thread is pulled taut
    for i in range(N):
        a,b=knot(i),knot(i+1); d=b-a; L=d.length; an=-math.degrees(math.atan2(d.z,d.x)); t0=st(i); h=abs(hop(i)); dn=hop(i)<0
        P_.append(Piece("stitch%d"%(i+1),"stitch",t0,TUG+.01,pos=tuple(a),rot=(180 if dn else 0,an,0),scale=lambda t,L=L,h=h,t0=t0:(L*eo(ramp(t,t0,t0+.07)),1.,h*back(ramp(t,t0,t0+.11),2.4)*(1-.93*ei(ramp(t,TUG-.11,TUG),2))+.004),color=[(t0,(1,1,1)),(t0+.10,(1,1,1)),(t0+.24,MINT if not dn else JADE),(TUG-.08,JADE if not dn else LEAF),(TUG,(1,1,1))],tex="thread"))
        # brush swish along every jump of the needle
        P_.append(Piece("swish%d"%(i+1),"swish",t0,t0+.27,pos=tuple(a+Vector((0,.05,hop(i)*.62))),rot=(0,an-(18 if not dn else -18),0),scale=lambda t,L=L,t0=t0:(L*1.15,1,.20*(1-.4*ramp(t,t0+.08,t0+.27))),color=[(t0,W),(t0+.07,MINT),(t0+.15,JADE),(t0+.24,LEAF)],cell=er(t0+.08,t0+.27),tex="brush_fill",grid=(1,8)))
    def npos(t):
        if t<ARRIVE: x=(t-THROW)/(ARRIVE-THROW)*N; i=min(N-1,int(x)); f=x-i; f=sm(cl(f*1.15)); return knot(i).lerp(knot(i+1),f)+Vector((0,-.03,hop(i)*math.sin(PI*f)))
        c=chest(t); k=(t-ARRIVE)/(SEWN-ARRIVE)*TAU*3; return c+Vector((-.26+.52*ramp(t,ARRIVE,SEWN),-.10,.16*math.sin(k)))
    def nrot(t): d=npos(t+.008)-npos(t-.008); return Euler((0,-math.atan2(d.z,d.x),0)).to_quaternion()
    P_.append(Piece("needle","needle",THROW-.02,SEWN+.10,pos=lambda t:tuple(npos(t)),rot=nrot,scale=[(THROW-.02,.3),(THROW+.05,1.15,"out"),(ARRIVE,1.1),(ARRIVE+.06,.62),(SEWN,.62),(SEWN+.10,.05,"in2")],color=[(THROW,(1,1,1)),(1.0,(.82,1,.92))]))
    # the wound: red cut, sewn shut by three small cross stitches that turn jade
    rel=lambda dx,dz,dy=-.02:(lambda t:tuple(chest(t)+Vector((dx,dy,dz))))
    P_.append(Piece("wound","wound",0,SEWN+.22,pos=rel(0,0),rot=(0,26,0),scale=[(ARRIVE,(.36,1,.62)),(SEWN,(.34,1,.26)),(SEWN+.18,(.30,1,.08))],color=[(ARRIVE,RED),(SEWN,RED),(SEWN+.10,JADE)],a=[(SEWN+.08,1),(SEWN+.22,0)],cell=0,tex="brush_fill",grid=(1,8)))
    for i in range(4):
        t0=ARRIVE+.05+.07*i; x=-.20+.13*i; P_.append(Piece("sew%d"%(i+1),"stitch",t0,2.45,pos=rel(x*.62-.04,-.30*x-.07,-.03),rot=(0,-62,0),scale=lambda t,t0=t0:(.15*eo(ramp(t,t0,t0+.06)),.45,.04),color=[(t0,(1,1,1)),(t0+.15,MINT),(TUG,(1,1,1)),(TUG+.2,MINT),(2.0,JADE),(2.4,LEAF)],a=[(2.2,1),(2.45,0)],tex="thread"))
    P_.append(Piece("sewn","prick",SEWN,SEWN+.13,pos=rel(0,0,-.10),scale=[(SEWN,.3),(SEWN+.05,.95,"out"),(SEWN+.13,(1.1,1,.4))],color=[(SEWN,(1,1,1)),(SEWN+.13,(.25,1,.62))]))
    # the tug: one straight taut cord that gets shorter as the friend flies in
    hand=lambda t:A+Vector((-.34*hero_pull(t),0,-.10*hero_pull(t)))
    def cm(t): a,b=hand(t),chest(t)+Vector((0,-.02,0)); d=b-a; return a,d
    P_.append(Piece("cord","cord",TUG-.01,LANDT-.04,pos=lambda t:tuple(cm(t)[0]),rot=lambda t:cm(t)[1].to_track_quat("X","Z"),scale=lambda t:(cm(t)[1].length,1.15+.45*bump(t,TUG,TUG+.25,.3),1.15+.45*bump(t,TUG,TUG+.25,.3)),color=[(TUG,(1,1,1)),(TUG+.09,(1,1,1)),(TUG+.2,MINT)],tex="thread"))
    P_.append(Piece("twang","pull",TUG,TUG+.16,pos=tuple((A+B)/2+Vector((-.1,.02,.0))),rot=(0,6,0),scale=[(TUG,(2.6,1,.10)),(TUG+.05,(4.5,1,.40),"out"),(TUG+.16,(4.9,1,.05),"in2")],color=[(TUG,W),(TUG+.08,W),(TUG+.16,MINT)],cell=0,tex="brush_fill",grid=(1,8)))
    for k,(dz,ln,wd,dl) in enumerate(((.12,2.7,.32,0),(-.34,2.0,.20,.03),(.50,1.5,.15,.05))):
        t0=TUG+.06+dl; stroke(P_,"pull%d"%(k+1),"pull",t0,t0+.46,[(0,W),(.07,W),(.13,MINT),(.21,JADE),(.31,DARK)],t0+.15,pos=lambda t,dz=dz,ln=ln:tuple(friend_pos(min(t,LANDT-.05))+Vector((.38*ln,.10,.85+dz))),rot=(0,186 if k!=1 else 178,0),scale=[(t0,(ln*.35,1,wd*.7)),(t0+.12,(ln,1,wd),"out"),(t0+.46,(ln*1.05,1,wd*.6))],edge=(W,MINT))
    # what is left of the thread falls as leaf-shaped dashes; a few flat petals mark the landing
    E.append(Emit("dashes","dash",TUG+.16,16,(.2,-.12,1.15),box=(3.2,.2,.3),dir=(0,0,1),spread=70,speed=(.3,1.1),acc=(0,0,-1.5),drag=1.5,life=(.6,1.05),size=[(0,.05),(.12,.24),(.7,.20),(1,0)],color=[(0,W),(.15,MINT),(.5,JADE),(1,LEAF)],grid=(2,2),spin=(-200,200),seed=5))
    for i in range(6):
        a=TAU*i/6+.3; t0=LANDT-.02+.012*i; P_.append(Piece("petal%d"%(i+1),"petal",t0,t0+.72,pos=[(t0,(-.62+.15*math.cos(a),-.42+.15*math.sin(a),.03)),(t0+.18,(-.62+.52*math.cos(a),-.42+.52*math.sin(a),.05),"out"),(t0+.72,(-.62+.66*math.cos(a),-.42+.66*math.sin(a),.03))],rot=[(t0,(0,-55,math.degrees(a))),(t0+.22,(0,-8,math.degrees(a)),"out"),(t0+.72,(0,2,math.degrees(a)+16))],scale=[(t0,.15),(t0+.12,.78,"out"),(t0+.5,.78),(t0+.72,(.55,.15,.4),"in2")],color=[(t0,W),(t0+.08,MINT),(t0+.25,JADE),(t0+.7,LEAF)],cell=None,tex="petal"))
    E.append(Emit("glints","glint",SEWN,4,tuple(chest(1.)+Vector((0,-.2,0))),box=(.6,.1,.5),spread=180,speed=(.1,.6),acc=(0,0,.4),life=(.18,.36),size=[(0,.05),(.3,.32),(1,0)],color=(1,1,1),rot=(0,0),seed=2))
    # film only: the enemy blow that comes too late
    for k,(dz,dl) in enumerate(((.95,0),(.55,.03))): t0=1.50+dl; P_.append(Piece("x_blow%d"%k,"pull",t0,t0+.30,pos=(1.95,-.1,dz),rot=(0,-62,0),scale=[(t0,(.7,1,.3)),(t0+.07,(2.1-.6*k,1,.62-.2*k),"out")],color=[(t0,(.8,.8,.85)),(t0+.12,(.16,.17,.22)),(t0+.25,(.03,.03,.04))],cell=er(t0+.10,t0+.30),tex="brush_fill",grid=(1,8)))
    return P_,E
# ---------------------------------------------------------------- mannequins
WIND=dict(pelvis=(0,0,-14),chest=(-4,0,-30),head=(4,0,40),uparmL=(-60,-10,0),loarmL=(-30,0,0),uparmR=(-60,60,0),loarmR=(-110,0,0),thighL=(-26,0,-5),shinL=(24,0,0),footL=(-2,0,0),thighR=(14,0,8),shinR=(24,0,0),footR=(-34,0,0))
CASTT=dict(pelvis=(10,0,10),chest=(10,0,22),head=(-16,0,-28),uparmL=(20,-24,0),loarmL=(-70,0,0),uparmR=(-92,6,0),loarmR=(-6,0,0),thighL=(-46,0,-5),shinL=(44,0,0),footL=(-8,0,0),thighR=(22,0,8),shinR=(18,0,0),footR=(-38,0,0))
PULL=dict(pelvis=(-24,0,-20),chest=(-10,0,-34),head=(10,0,50),uparmL=(-50,-10,0),loarmL=(-64,0,0),uparmR=(20,34,0),loarmR=(-112,0,0),thighL=(-20,0,-5),shinL=(14,0,0),footL=(26,0,0),thighR=(4,0,8),shinR=(56,0,0),footR=(-36,0,0))
CATCHP=dict(pelvis=(4,0,0),chest=(8,0,4),head=(-4,0,0),uparmL=(-70,-10,0),loarmL=(-24,0,0),uparmR=(-60,14,0),loarmR=(-40,0,0),thighL=(-34,0,-6),shinL=(36,0,0),footL=(-6,0,0),thighR=(14,0,8),shinR=(24,0,0),footR=(-34,0,0))
HURT=dict(pelvis=(8,0,4),chest=(30,0,0),head=(18,0,0),uparmL=(-30,6,-20),loarmL=(-86,0,-40),uparmR=(-16,16,0),loarmR=(-14,0,0),thighL=(-94,0,-8),shinL=(92,0,0),footL=(-4,0,0),thighR=(-6,0,8),shinR=(92,0,0),footR=(-50,0,0))
YANK=dict(pelvis=(26,0,0),chest=(-20,0,0),head=(-12,0,0),uparmL=(30,-40,0),loarmL=(-24,0,0),uparmR=(24,42,0),loarmR=(-20,0,0),thighL=(20,0,-8),shinL=(50,0,0),footL=(26,0,0),thighR=(-6,0,8),shinR=(66,0,0),footR=(26,0,0))
OKAY=dict(pelvis=(8,0,4),chest=(12,0,0),head=(-10,0,0),uparmL=(-24,-14,0),loarmL=(-50,0,0),uparmR=(-14,18,0),loarmR=(-50,0,0),thighL=(-60,0,-8),shinL=(68,0,0),footL=(-14,0,0),thighR=(-10,0,8),shinR=(60,0,0),footR=(-46,0,0))
SMASH1=dict(pelvis=(-6,0,0),chest=(-20,0,0),head=(10,0,0),uparmL=(-170,-10,0),loarmL=(-40,0,0),uparmR=(-170,10,0),loarmR=(-40,0,0),thighL=(-44,0,-5),shinL=(40,0,0),footL=(0,0,0),thighR=(14,0,8),shinR=(30,0,0),footR=(-30,0,0))
SMASH2=dict(pelvis=(28,0,0),chest=(40,0,0),head=(-20,0,0),uparmL=(-58,-6,0),loarmL=(-8,0,0),uparmR=(-58,6,0),loarmR=(-8,0,0),thighL=(-76,0,-5),shinL=(54,0,0),footL=(-6,0,0),thighR=(-4,0,8),shinR=(40,0,0),footR=(-60,0,0))
HERO=[(0,GUARD),(.16,WIND,"out"),(.24,WIND),(THROW+.03,CASTT,"out"),(1.10,CASTT),(1.24,CASTT),(TUG+.08,PULL,"out"),(1.56,PULL),(LANDT,CATCHP),(2.2,OKAY),(END,OKAY)]
PAL=[(0,HURT),(TUG,HURT),(TUG+.10,YANK,"out"),(LANDT-.12,YANK),(LANDT+.06,LAND_:=dict(pelvis=(22,0,4),chest=(22,0,0),head=(-20,0,0),uparmL=(-40,-10,0),loarmL=(-30,0,0),uparmR=(-10,30,0),loarmR=(-30,0,0),thighL=(-100,0,-10),shinL=(100,0,0),footL=(-20,0,0),thighR=(-66,0,12),shinR=(108,0,0),footR=(-56,0,0)),"out"),(2.0,LAND_),(2.35,REST)]
FOE=[(0,GUARD),(.75,GUARD),(1.0,SMASH1),(1.44,SMASH1),(1.54,SMASH2,"in2"),(END,SMASH2)]
if __name__=="__main__":
    R=main("lifeline_stitch",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero=Figure(look_mats(),"hero"); pal=Figure(look_mats(.82,"p"),"pal"); foe=Figure(foe_mats(),"foe")
        def update(t,f):
            sh=[shake(t,TUG,.040,.25),shake(t,1.53,.02,.2)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,TUG,2.2))
            look(cam,(.25-.35*k+sx,-7.4+.2*k,1.95+sz),(.42-.40*k+sx*.5,0,1.02+sz*.5),35)
            hero.pose(poses(HERO,t),(-2.10-.10*hero_pull(t),0,0),math.radians(90)); q=friend_pos(t); pal.pose(poses(PAL,t),(q.x,q.y,q.z),math.radians(lerp(-90,-60,ramp(t,LANDT,2.3))),ground=not TUG+.03<t<LANDT-.01)
            foe.pose(poses(FOE,t),(lerp(4.0,2.72,sm(ramp(t,.55,1.45))),.12,0),math.radians(-90)); pal.param(flash=.9 if SEWN<=t<SEWN+.034 else 0); pl.update(t,cam)
        run(s,update,a,FPS)
