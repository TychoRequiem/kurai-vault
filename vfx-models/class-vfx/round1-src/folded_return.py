"""Ninjutsu: Folded Return. A sheet of chakra folds round an enemy jutsu, becomes a swallow and flies back."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rkit import *
W=(1.5,1.5,1.5); COB=(.13,.40,1.0); SKY=(.40,.72,1.0); BLUE=(.06,.20,.85); DEEP=(.02,.05,.26); FIRE=(1.4,.52,.06); EMB=(.85,.17,.015); INK=(.010,.010,.018)
OPEN,CATCH,SHUT,HATCH,HIT,END=.36,.78,.86,1.26,1.72,2.75; H=.78
nrm=Vector((math.cos(math.radians(28)),-math.sin(math.radians(28)),0)); up=Vector((0,0,1)); side=up.cross(nrm)
FR=Matrix((side,up,nrm)).transposed().to_4x4(); S0=Vector((-1.10,-.05,1.22))
def tri_geo(L,g=None):
    """facets, each with its own right-angled piece of the panel sheet"""
    g=g or Geo()
    for t in L: g.add(t,[(0,1,2)],[(.035,.035),(.90,.035),(.035,.90)])
    return g
def meshes():
    M={"panel":tri_geo([[(0,0,0),(1,0,0),(0,1,0)]])}
    B,T,U,K,L,R=(.58,0,0),(-.36,0,.02),(.06,0,.11),(.02,0,-.10),(.04,.10,0),(.04,-.10,0)
    M["body"]=tri_geo([[U,B,L],[U,R,B],[U,L,T],[U,T,R],[K,L,B],[K,B,R],[K,T,L],[K,R,T]]+[[(-.52,.05*s,.02),(-.26,.02*s,.02),(-1.02,.24*s,.05)] for s in(1,-1)])
    for n,s in(("wingL",1),("wingR",-1)): M[n]=tri_geo([[(-.14,0,0),(.24,0,0),(.19,.52*s,.05)],[(-.03,.47*s,.03),(-.14,0,0),(.19,.52*s,.05)],[(-.03,.47*s,.03),(.19,.52*s,.05),(-.42,1.18*s,-.04)]])
    M["tail"]=ribbon(lambda t:(-2.1*(1-t),0,.10*math.sin(PI*t)-.10*(1-t)**2),lambda t:(0,.02,.03+.11*math.sin(PI*min(1,t*.98))**.8),20,2,cells=(1,8)); M["bolt"]=lens(2.2,.20,.12)
    g=Geo("neon"); r=random.Random(4)
    for i in range(11): a=TAU*i/11+r.uniform(-.2,.2); spike(g,(0,0,0),(math.cos(a),r.uniform(-.4,.4),math.sin(a)),r.uniform(.45,1.05),r.uniform(.03,.06))
    M["star"]=g; g=Geo("neon"); P=[(0,0,1),(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,-1)]; g.add(P,[(0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)],[(.5,.5)]*6); M["ember"]=g
    b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=2,radius=1); g=Geo("neon"); b.verts.ensure_lookup_table(); g.add([v.co[:] for v in b.verts],[tuple(v.index for v in f.verts) for f in b.faces],[(.5,.5)]*len(b.verts)); b.free(); M["x_orb"]=g; M["x_tail"]=M["tail"]
    return M
def frame(t):
    """matrix of the sheet / packet: stands, gives way on the catch, then turns and shrinks"""
    p=S0+nrm*(-.05-.30*bump(t,CATCH,CATCH+.34,.35))+Vector((.30,0,.10))*sm(ramp(t,1.02,HATCH)); k=1-.42*ei(ramp(t,1.04,HATCH),2)
    return Matrix.Translation(p)@FR@Matrix.Rotation(math.radians(-405*ei(ramp(t,1.02,HATCH+.02),2.2)),4,"Z")@Matrix.Scale(k,4)
def fold(t,q):
    """corner angle: 0 open, 180 folded to the front"""
    o=OPEN+.05*q; c=SHUT+.05*q
    if t<CATCH: return 178*(1-back(ramp(t,o,o+.11),1.1))
    if t<c: return -34*bump(t,CATCH,CATCH+.30,.35)
    x=ramp(t,c,c+.12); return lerp(-20,174,ei(x,1.6)) if x<1 else 174-10*math.exp(-(t-c-.12)*22)*math.cos((t-c-.12)*60)
def corner(q):
    def M(t):
        a=Matrix.Rotation(q*PI/2,4,"Z"); h=Vector((H,0,0)); ax=Vector((-1,1,0)).normalized(); R=Matrix.Translation(h)@Matrix.Rotation(-math.radians(fold(t,q)),4,ax)@Matrix.Translation(-h)
        return frame(t)@a@R@Matrix.Translation((H,H,.004))@Matrix.Rotation(PI,4,"Z")
    return M
def inner(q): return lambda t:frame(t)@Matrix.Rotation(q*PI/2,4,"Z")
def bird(t):
    x=ramp(t,HATCH,HIT); e=x**1.35; p0=S0+Vector((.30,0,.10)); p1=Vector((2.62,0,1.28)); f=lambda e:p0.lerp(p1,e)+Vector((0,-.55*math.sin(PI*e),.62*math.sin(PI*e**.8)))
    d=(f(min(1,e+.02))-f(max(0,e-.02))).normalized(); q=d.to_track_quat("X","Z"); return Matrix.LocRotScale(f(e),q@Quaternion((1,0,0),math.radians(24+34*math.sin(PI*e))),None)@Matrix.Scale(lerp(.35,1.22,eo(ramp(t,HATCH,HATCH+.09))),4)
def build():
    P_=[];E=[]
    col=[(OPEN,W),(OPEN+.22,COB),(CATCH-.01,COB),(CATCH,W),(CATCH+.06,W),(CATCH+.16,COB),(1.0,COB),(1.12,(1.0,.72,.62)),(HATCH-.03,W)]
    for q in range(4):
        P_.append(Piece("inner%d"%(q+1),"panel",OPEN,HATCH+.02,parent=inner(q),scale=H,color=col,a=.96,tex="panel"))
        P_.append(Piece("corner%d"%(q+1),"panel",OPEN,HATCH+.02,parent=corner(q),scale=H,color=[(t,tuple(x*(.86 if q%2 else 1.) for x in c)) for t,c in col],a=.96,tex="panel"))
    # what it caught shines out of the closed packet
    P_.append(Piece("ember","ember",CATCH+.02,HATCH+.04,parent=lambda t:frame(t)@Matrix.Translation((0,0,.16)),scale=lambda t:tuple(k*(1+.10*math.sin(t*60)) for k in((.34,.34,.24) if t<1.02 else (.30,.30,.16))),color=[(CATCH,(1,.85,.55)),(CATCH+.2,(1,.42,.04))]))
    P_.append(Piece("catch","star",CATCH,CATCH+.13,pos=tuple(S0+nrm*.18),rot=(0,0,-28),scale=[(CATCH,.3),(CATCH+.05,1.05,"out"),(CATCH+.13,(1.25,.6,1.25))],color=[(CATCH,(1,1,1)),(CATCH+.06,(1,1,1)),(CATCH+.13,(.35,.6,1))]))
    # swallow
    P_.append(Piece("hatch","star",HATCH-.03,HATCH+.10,pos=tuple(S0+Vector((.32,-.05,.10))),rot=(0,20,-28),scale=[(HATCH-.03,.25),(HATCH+.03,.92,"out"),(HATCH+.10,(1.,.4,.5))],color=[(HATCH-.03,(1,1,1)),(HATCH+.04,(1,1,1)),(HATCH+.10,(1,.5,.06))]))
    bc=[(HATCH,W),(HATCH+.08,COB)]
    P_.append(Piece("body","body",HATCH,HIT+.02,parent=bird,color=[(HATCH,W),(HATCH+.08,(1.,.60,.10))],tex="panel"))
    for n,s in(("wingL",1),("wingR",-1)):
        fl=lambda t,s=s:(s*lerp(78,(26*math.cos((t-HATCH)*TAU*4.6)+8)*(1-.75*ramp(t,1.5,HIT)),eo(ramp(t,HATCH,HATCH+.08))),0,-s*16*ramp(t,1.5,HIT))
        P_.append(Piece(n,n,HATCH,HIT+.02,pos=(0,.06*s,.02),rot=fl,parent=bird,color=bc,tex="panel"))
    for n,y,k,c0,c1 in(("trail_l",.62,.8,SKY,COB),("trail_r",-.62,.8,SKY,COB),("trail_c",0,1.1,W,FIRE)):
        P_.append(Piece(n,"tail",HATCH+.07,HIT+.01,pos=(-.25 if y else -.7,y,0),parent=bird,scale=lambda t,k=k:(k*(.35+1.0*ramp(t,HATCH+.07,1.52)),1.,k*.72),color=[(HATCH+.07,W),(HATCH+.14,c0),(HIT-.1,c1)],tex="brush_fill",grid=(1,8)))
    # the hit: two crossed strokes in the colour of the caught element, folded scraps in the caster's colour
    P_.append(Piece("hit","star",HIT,HIT+.14,pos=(2.62,-.15,1.28),scale=[(HIT,.4),(HIT+.05,1.45,"out"),(HIT+.14,(1.7,1.,1.5))],color=[(HIT,(1,1,1)),(HIT+.06,(1,1,1)),(HIT+.14,(1,.42,.04))]))
    for i,(a,k,dx) in enumerate(((24,1.05,.25),(-38,.95,.15),(82,.75,.05))):
        t0=HIT+.01*i; stroke(P_,"bolt%d"%(i+1),"bolt",t0,t0+.46,[(0,W),(.06,W),(.12,FIRE),(.22,EMB),(.30,INK)],t0+.14,pos=[(t0,(2.55,-.12-.03*i,1.25)),(t0+.12,(2.62+dx,-.12-.03*i,1.30),"out")],rot=(0,-a,0),scale=[(t0,(.45,1,.7)),(t0+.06,(k,1,1.15),"out"),(t0+.46,(k*1.12,1,.8))],edge=(W,FIRE))
    E.append(Emit("scraps","panel",HIT+.02,15,(2.62,-.1,1.3),box=(.3,.3,.5),dir=(.35,-.1,1),spread=62,speed=(1.6,3.6),acc=(0,0,-3.6),drag=2.2,life=(.6,1.0),size=[(0,.10),(.12,.25),(.75,.20),(1,0)],color=[(0,(1.4,1.4,1.4)),(.12,(1.,.6,.2)),(.35,COB),(1,BLUE)],spin=(-320,320),seed=5))
    E.append(Emit("glints","glint",HATCH,5,tuple(S0+Vector((.35,-.2,.1))),box=(.6,.3,.8),spread=180,speed=(.2,1.),acc=(0,0,0),life=(.14,.3),size=[(0,.06),(.3,.36),(1,0)],rot=(0,0),seed=6))
    # film only: the enemy jutsu
    def orb(t): x=ramp(t,.22,CATCH); return Vector((2.55,-.05,1.30)).lerp(S0+nrm*.12,x**1.2)+Vector((0,0,.12*math.sin(PI*x)))
    for n,k,c in(("x_orb1",1.,(1,.30,.02)),("x_orb2",.72,(1,.75,.25)),("x_orb3",.45,(1,1,.9))): P_.append(Piece(n,"x_orb",.10,CATCH+.02,pos=lambda t,k=k:tuple(orb(t)+Vector((0,-.3*(1-k),0))),scale=lambda t,k=k:.24*k*eo(ramp(t,.10,.24))*(1+.07*math.sin(t*70+k*9)),color=c))
    for i,(z,k,c) in enumerate(((.0,.85,FIRE),(.10,.6,EMB),(-.10,.62,EMB))): P_.append(Piece("x_tail%d"%i,"x_tail",.26,CATCH+.02,pos=lambda t,z=z:tuple(orb(t)+Vector((.02,.03,z))),rot=(0,0,180),scale=lambda t,k=k:(k*ramp(t,.26,.45),1,k),color=c,cell=lambda t,i=i:int(t*30+i)%3,tex="brush_fill",grid=(1,8)))
    return P_,E
# ---------------------------------------------------------------- mannequins
READY=dict(GUARD)
PALM=dict(pelvis=(8,0,-8),chest=(8,0,-14),head=(-10,0,14),uparmL=(20,-24,0),loarmL=(-70,0,0),uparmR=(-84,4,8),loarmR=(-8,0,0),handR=(-70,0,0),thighL=(8,0,-6),shinL=(26,0,0),footL=(-32,0,0),thighR=(-48,0,8),shinR=(44,0,0),footR=(-4,0,0))
PUSH=dict(pelvis=(-4,0,-10),chest=(-4,0,-18),head=(-2,0,18),uparmL=(-60,-14,0),loarmL=(-60,0,0),uparmR=(-74,4,8),loarmR=(-38,0,0),handR=(-50,0,0),thighL=(18,0,-6),shinL=(30,0,0),footL=(-44,0,0),thighR=(-38,0,8),shinR=(24,0,0),footR=(8,0,0))
SIGN=dict(pelvis=(4,0,0),chest=(6,0,0),head=(-4,0,0),uparmL=(-52,8,-22),loarmL=(-86,0,-26),uparmR=(-52,-8,22),loarmR=(-86,0,26),thighL=(-24,0,-5),shinL=(26,0,0),footL=(-8,0,0),thighR=(10,0,8),shinR=(22,0,0),footR=(-28,0,0))
SEND=dict(pelvis=(12,0,10),chest=(14,0,24),head=(-18,0,-28),uparmL=(-88,-30,0),loarmL=(-6,0,0),uparmR=(34,30,0),loarmR=(-30,0,0),thighL=(-54,0,-6),shinL=(50,0,0),footL=(-8,0,0),thighR=(24,0,10),shinR=(18,0,0),footR=(-40,0,0))
THROW=dict(pelvis=(12,0,8),chest=(12,0,20),head=(-16,0,-20),uparmL=(26,-26,0),loarmL=(-50,0,0),uparmR=(-88,10,0),loarmR=(-10,0,0),thighL=(-50,0,-6),shinL=(48,0,0),footL=(-8,0,0),thighR=(20,0,10),shinR=(20,0,0),footR=(-36,0,0))
BLOWN=dict(pelvis=(-34,0,8),chest=(20,0,0),head=(20,0,0),uparmL=(-70,-50,0),loarmL=(-24,0,0),uparmR=(-64,54,0),loarmR=(-20,0,0),thighL=(-46,0,-8),shinL=(30,0,0),footL=(20,0,0),thighR=(-20,0,10),shinR=(40,0,0),footR=(20,0,0))
LAND=dict(pelvis=(22,0,4),chest=(22,0,0),head=(-20,0,0),uparmL=(-40,-10,0),loarmL=(-30,0,0),uparmR=(-10,30,0),loarmR=(-30,0,0),thighL=(-100,0,-10),shinL=(100,0,0),footL=(-20,0,0),thighR=(-66,0,12),shinR=(108,0,0),footR=(-56,0,0))
HERO=[(0,READY),(.24,READY),(.42,PALM,"out"),(CATCH,PALM),(CATCH+.07,PUSH,"out"),(1.0,PUSH),(1.12,SIGN,"out"),(HATCH-.03,SIGN),(HATCH+.09,SEND,"out"),(2.0,SEND),(2.4,REST)]
FOE=[(0,GUARD),(.10,GUARD),(.24,THROW,"out"),(1.2,THROW),(1.5,GUARD),(HIT,GUARD),(HIT+.08,BLOWN,"out"),(HIT+.30,BLOWN),(HIT+.46,LAND),(END,LAND)]
if __name__=="__main__":
    R=main("folded_return",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero=Figure(look_mats(),"hero"); foe=Figure(foe_mats(),"foe")
        def update(t,f):
            sh=[shake(t,CATCH,.035,.22),shake(t,HIT,.05,.28)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,1.1,1.8))
            look(cam,(1.75+.45*k+sx,-7.2,1.85+sz),(.42+.45*k+sx*.5,0,1.20+sz*.5),35)
            hero.pose(poses(HERO,t),(-2.0-.12*eo(ramp(t,CATCH,CATCH+.15)),0,0),math.radians(80)); x=ramp(t,HIT,HIT+.42); foe.pose(poses(FOE,t),(2.95+.75*eo(x,2),0,.55*4*x*(1-x)*.8),math.radians(-90),ground=not 0<x<.92); foe.param(flash=.95 if HIT<=t<HIT+.06 else 0); pl.update(t,cam)
        run(s,update,a,FPS)
