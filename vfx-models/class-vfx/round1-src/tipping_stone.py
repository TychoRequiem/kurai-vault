"""Taijutsu: Tipping Stone. Stomp one end of a paving slab, the far end flings the enemy up."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rkit import *
import tipping_shape as T
WHITE=(1.5,1.42,1.30); AMBER=(1.35,.50,.045); DEEP=(.75,.17,.012); INK=(.012,.009,.010); DUST=(.60,.53,.45); STONE=(.60,.575,.60)
STOMP,FLING,SLAM,END=.33,.43,1.27,2.5; UP=33.; HIP=-.55      # HIP: x of the tipping point
def meshes():
    M={}
    for i,p in enumerate(T.chunks()): M["slab%d"%(i+1)]=extrude(p,-T.TH,0,.035,.10,uvs=.42,jit=.03,seed=i)
    L=T.X1-T.X0; M["seam"]=ribbon(lambda t:(T.X0+L*t,0,.012),lambda t:(0,T.W*.56,0),6,1,cells=(1,8))
    M["pit"]=plane(1,1)
    # sweep: the path of the far end, 150 degrees of arc that swells to the head
    R=3.02; W=lambda t:.06+.50*math.sin(PI*min(1,t*.90))**1.25
    def pt(t): a=math.radians(-8+112*t); return Vector((math.cos(a)*R,0,math.sin(a)*R))
    M["sweep"]=ribbon(lambda t:pt(t)*(1-.10*t)+Vector((0,.16*math.sin(PI*t),0)),lambda t:pt(t).normalized()*W(t),34,2,cells=(1,8))
    # gust: a long shallow stroke that is pressed out from under one long side; its outer edge curls up
    M["gust"]=ribbon(lambda t:(L*1.02*(t-.5),-.42*math.sin(PI*t)**.8,.05+.07*math.sin(PI*t)),lambda t:(0,-.26-.14*math.sin(PI*t),.045+.07*math.sin(PI*t)),24,2,cells=(1,8))
    g=Geo("neon"); r=random.Random(3)
    for i in range(13):
        a=math.radians(r.uniform(-14,194) if i%3 else r.uniform(60,120)); d=Vector((math.cos(a),r.uniform(-.55,.35),abs(math.sin(a))*.95+.05)); spike(g,d.normalized()*.12,d,r.uniform(.55,1.15),r.uniform(.035,.075))
    M["burst"]=g
    g=Geo("neon")
    for i in range(7): x,y=r.uniform(-.42,.42),r.uniform(-.30,.30); spike(g,(x,y,r.uniform(-.7,.5)),(0,0,1),r.uniform(1.1,2.2),r.uniform(.012,.028),.75)
    M["lines"]=g
    for k in range(3):
        n=6; q=random.Random(40+k); M["rock%d"%(k+1)]=extrude([(.16*q.uniform(.7,1.1)*math.cos(TAU*i/n),.13*q.uniform(.7,1.1)*math.sin(TAU*i/n)) for i in range(n)],-.10,.09,.045,.06,uvs=.8,jit=.012,seed=k)
    return M
def tilt(t):
    if t<FLING: return -1.2*bump(t,STOMP,FLING,.5)
    if t<1.08: x=t-FLING; return UP*(1-math.exp(-x*26)*math.cos(x*30))+.9*math.sin(x*17)*math.exp(-x*3)
    if t<SLAM: return lerp(UP,0,ei(ramp(t,1.06,SLAM),2.3))
    return 0.
def slabM(t): return Matrix.Translation((HIP,0,.02+.13*ramp(t,FLING,FLING+.06)*(1-ramp(t,SLAM-.03,SLAM))))@Matrix.Rotation(-math.radians(tilt(t)),4,"Y")@Matrix.Translation((-HIP,0,0))
def build():
    P_=[];E=[]; W,A,D,I=WHITE,AMBER,DEEP,INK
    P_.append(Piece("pit","pit",FLING-.001,END-.1,pos=((T.X0+T.X1)/2,0,.018),scale=[(FLING,(4.9,1.2,1)),(FLING+.07,(5.2,1.95,1),"out"),(1.80,(5.2,1.95,1)),(END-.1,(4.6,.02,1),"in2")],color=(.022,.018,.022),tex="pit"))
    r=random.Random(9)
    for i,c in enumerate(T.chunks()):
        cx=sum(p[0] for p in c)/len(c); h=(.20,.10,.16,.34,.46)[i]; ry=(9,-7,8,-12,17)[i]; rx=(-6,5,-9,7,-8)[i]; dx=(-.10,-.03,.02,.07,.20)[i]; sink=1.72+.05*i
        def mt(t,cx=cx,h=h,ry=ry,rx=rx,dx=dx,sink=sink):
            if t<SLAM: return slabM(t)
            x=t-SLAM; d=.34*math.sqrt(h/.3); k=cl(x/d); z=4*h*k*(1-k)+(.05*4*cl((x-d)/.13)*(1-cl((x-d)/.13)) if x>d else 0)-.42*ei(ramp(t,sink,sink+.55),2)
            return Matrix.Translation((cx+dx*eo(k,2),0,.02+z+.05*eo(k)))@Euler((math.radians(rx*eo(k,2)),math.radians(ry*eo(k,2)*(1+.6*math.sin(PI*k))),0)).to_matrix().to_4x4()@Matrix.Translation((-cx,0,0))
        P_.append(Piece("slab%d"%(i+1),"slab%d"%(i+1),FLING-.001,END-.05,parent=mt,color=STONE,tex="stone"))
    P_.append(Piece("seam","seam",STOMP,SLAM+.20,parent=slabM,pos=(0,0,.004),color=[(STOMP,W),(FLING+.03,W),(FLING+.14,A,"out"),(.95,D),(SLAM-.02,A),(SLAM,W),(SLAM+.05,W),(SLAM+.2,A)],cell=lambda t:min(4,int((t-STOMP)/.022)) if t<SLAM+.04 else 5+int((t-SLAM-.04)/.055),tex="seam",grid=(1,8),a=[(.55,1),(.9,.62),(SLAM-.05,.7),(SLAM,1)]))
    # stomp and fling
    P_.append(Piece("stomp","burst",STOMP,STOMP+.12,pos=(-1.22,-.05,.03),scale=[(STOMP,.35),(STOMP+.05,.85,"out"),(STOMP+.12,(1.05,1.05,.55))],color=[(STOMP,(1,1,1)),(STOMP+.05,(1,1,1)),(STOMP+.12,(1,.55,.08))]))
    P_.append(Piece("flash","burst",FLING,FLING+.13,pos=(1.75,-.05,.25),scale=[(FLING,.5),(FLING+.045,1.45,"out"),(FLING+.13,(1.6,1.6,1.9))],color=[(FLING,(1,1,1)),(FLING+.06,(1,1,1)),(FLING+.13,(1,.45,.04))],a=[(FLING+.08,1),(FLING+.13,.6)]))
    P_.append(Piece("lines","lines",FLING+.02,FLING+.34,pos=[(FLING,(1.62,0,1.2)),(FLING+.34,(1.50,0,3.1),"out")],scale=[(FLING,(1,1,.5)),(FLING+.08,(1,1,1.1),"out"),(FLING+.34,(.35,.35,.35),"in2")],color=[(FLING,(1,1,1)),(FLING+.15,(1,.95,.8)),(FLING+.34,(1,.5,.08))]))
    # the big stroke that follows the far end: ink under, colour over, worn edge on top
    er=lambda a,b,n=8:(lambda t:int(n*cl((t-a)/(b-a))*.999))
    s0,s1=FLING,FLING+.56; sr=[(s0,(0,58,0)),(s0+.13,(0,-6,0),"out"),(s1,(0,-22,0),"out2")]; sc=[(s0,(.80,.8,.80)),(s0+.13,1.0,"out"),(s1,1.05)]; sc=[(t,v if isinstance(v,tuple) else (v,)*3,*e) for t,v,*e in sc]
    P_.append(Piece("sweep_ink","sweep",s0,s1,pos=(HIP,.05,.0),rot=sr,scale=sc,color=[(s0,W),(s0+.10,W),(s0+.17,A),(s0+.27,D),(s0+.35,I)],cell=er(s0+.22,s1),tex="brush_fill",grid=(1,8)))
    P_.append(Piece("sweep_hot","sweep",s0+.03,s0+.30,pos=(HIP,-.03,.0),rot=[(s0,(0,64,0)),(s0+.15,(0,4,0),"out"),(s0+.30,(0,-8,0))],scale=(.86,.86,.86),color=[(s0,W),(s0+.16,W),(s0+.30,A)],cell=er(s0+.12,s0+.31),tex="brush_fill",grid=(1,8)))
    P_.append(Piece("sweep_edge","sweep",s0+.22,s1,pos=(HIP,-.02,.0),rot=sr,scale=sc,color=[(s0+.2,W),(s0+.38,A),(s1,D)],cell=er(s0+.22,s1),tex="brush_edge",grid=(1,8)))
    # air pressed out from under both long sides, at the fling and at the slam
    X=(T.X0+T.X1)/2
    for n,y,fl,t0,k in (("f1",-.62,1,FLING,.9),("b1",.62,-1,FLING+.01,.9),("f2",-.70,1,SLAM,1.1),("b2",.70,-1,SLAM+.01,1.1)):
        t1=t0+.46; po=[(t0,(X,y,.0)),(t1,(X,y*(1.75 if k<1 else 2.1),.0),"out")]; sc_=[(t0,(.72,.5,.5)),(t0+.08,(1.,k,k),"out"),(t1,(1.06,1.15*k,.75*k))]
        P_.append(Piece("gust_"+n,"gust",t0,t1,pos=po,rot=(0,0,0 if fl>0 else 180),scale=sc_,color=[(t0,W),(t0+.06,W),(t0+.14,A),(t0+.23,D),(t0+.30,I)],cell=er(t0+.13,t1),tex="brush_fill",grid=(1,8)))
        if fl>0: P_.append(Piece("gust_"+n+"_edge","gust",t0+.13,t1,pos=[(a_,(p[0],p[1]-.01,.012),*e) for a_,p,*e in po],scale=sc_,color=[(t0+.13,W),(t0+.28,A),(t1,D)],cell=er(t0+.13,t1),tex="brush_edge",grid=(1,8)))
    P_.append(Piece("slamflash","burst",SLAM,SLAM+.10,pos=(2.55,-.1,.05),scale=[(SLAM,.4),(SLAM+.045,(1.0,1.,.8),"out"),(SLAM+.10,(1.15,1.1,.5))],color=[(SLAM,(1,1,1)),(SLAM+.05,(1,1,1)),(SLAM+.10,(1,.5,.06))]))
    # stones that are thrown up, and three that slide down the slope while it stands
    for i in range(7):
        x0=r.uniform(-.2,2.4); y0=r.choice((-1,1))*r.uniform(.45,.85); v=Vector((r.uniform(-.6,1.),y0*r.uniform(.8,1.8),r.uniform(3.6,6.2))); t0=FLING+.01 if i<5 else SLAM; z=.05; sz=r.uniform(.7,1.35); w=[r.uniform(-500,500) for _ in "xyz"];
        if i>=5: v.z*=.7
        fl=(v.z+math.sqrt(v.z**2+2*14*z))/14
        def ps(t,x0=x0,y0=y0,v=v,t0=t0,fl=fl): x=min(t-t0,fl); q=Vector((x0,y0,.05))+v*x+Vector((0,0,-7*x*x)); q.z=q.z-.22*ei(ramp(t,t0+fl+.35,t0+fl+.75),2); return tuple(q)
        P_.append(Piece("stone%d"%(i+1),"rock%d"%(i%3+1),t0,min(END,t0+fl+.75),pos=ps,rot=lambda t,w=w,t0=t0,fl=fl:tuple(a*min(t-t0,fl) for a in w),scale=sz,color=(.44,.415,.44),tex="stone"))
    for i in range(3):
        a=.62+.09*i
        def sl(t,i=i,a=a): return slabM(t)@Vector((2.3-.35*i-1.9*ei(ramp(t,a,a+.62),1.7),-.35+.33*i,.05))
        P_.append(Piece("slider%d"%(i+1),"rock%d"%(i+1),FLING+.03,SLAM,pos=lambda t,sl=sl:tuple(sl(t)),rot=lambda t,a=a,i=i:(0,-tilt(t)-520*ei(ramp(t,a,a+.62),1.7),40*i),scale=.55+.12*i,color=(.52,.49,.51),tex="stone"))
    E.append(Emit("chips_fling","chips",FLING,16,(1.0,0,.1),box=(3.2,1.3,0),spread=28,speed=(3.5,7.5),acc=(0,0,-15),life=(.45,.8),size=[(0,.13),(.7,.11),(1,0)],color=(.50,.46,.46),grid=(2,2),spin=(-400,400),seed=4))
    E.append(Emit("chips_slam","chips",SLAM,14,(.8,0,.1),box=(4.2,1.5,0),spread=45,speed=(2.,4.8),acc=(0,0,-15),life=(.35,.6),size=[(0,.11),(.7,.09),(1,0)],color=(.50,.46,.46),grid=(2,2),spin=(-400,400),seed=6))
    E.append(Emit("glints","glint",FLING+.05,5,(1.6,-.2,1.2),box=(1.2,.4,1.6),spread=180,speed=(.2,.8),acc=(0,0,0),life=(.14,.26),size=[(0,.1),(.35,.62),(1,0)],color=(1.5,1.4,1.2),rot=(0,0),seed=8))
    return P_,E
# ---------------------------------------------------------------- mannequins (reference for the R6 animations)
LIFT=dict(pelvis=(-10,0,-8),chest=(2,0,10),head=(6,0,0),uparmL=(20,-34,0),loarmL=(-60,0,0),uparmR=(-50,30,0),loarmR=(-70,0,0),thighL=(-96,0,0),shinL=(80,0,0),footL=(-6,0,0),thighR=(8,0,4),shinR=(12,0,0),footR=(-10,0,0))
STMP=dict(pelvis=(16,0,10),chest=(24,0,-6),head=(-22,0,0),uparmL=(40,-40,0),loarmL=(-30,0,0),uparmR=(46,36,0),loarmR=(-34,0,0),thighL=(-70,0,-6),shinL=(50,0,0),footL=(4,0,0),thighR=(6,0,8),shinR=(34,0,0),footR=(-52,0,0))
HOLD=dict(pelvis=(6,0,18),chest=(8,0,-8),head=(-20,0,-6),uparmL=(-62,-10,-12),loarmL=(-70,0,-10),uparmR=(10,16,8),loarmR=(-88,0,12),thighL=(-50,0,-10),shinL=(42,0,0),footL=(2,0,0),thighR=(12,0,14),shinR=(26,0,0),footR=(-40,0,0))
HOP=dict(pelvis=(-14,0,0),chest=(22,0,0),head=(0,0,0),uparmL=(-40,-44,0),loarmL=(-30,0,0),uparmR=(-36,44,0),loarmR=(-34,0,0),thighL=(-70,0,-8),shinL=(84,0,0),footL=(10,0,0),thighR=(-44,0,8),shinR=(80,0,0),footR=(14,0,0))
FLY=dict(pelvis=(-22,8,0),chest=(26,0,8),head=(24,0,0),uparmL=(-60,-46,0),loarmL=(-30,0,0),uparmR=(-86,40,0),loarmR=(-24,0,0),thighL=(-40,0,-8),shinL=(58,0,0),footL=(26,0,0),thighR=(-6,0,10),shinR=(50,0,0),footR=(32,0,0))
HANG=dict(pelvis=(-66,10,0),chest=(-18,0,-6),head=(-16,0,0),uparmL=(-128,-40,0),loarmL=(-16,0,0),uparmR=(-112,48,0),loarmR=(-20,0,0),thighL=(-22,0,-8),shinL=(46,0,0),footL=(24,0,0),thighR=(10,0,10),shinR=(30,0,0),footR=(26,0,0))
CROUCH=dict(pelvis=(24,0,6),chest=(24,0,0),head=(-24,0,0),uparmL=(-34,-14,0),loarmL=(-40,0,0),uparmR=(-10,26,0),loarmR=(-24,0,0),thighL=(-108,0,-10),shinL=(104,0,0),footL=(-20,0,0),thighR=(-72,0,12),shinR=(110,0,0),footR=(-52,0,0))
HERO=[(0,GUARD),(.20,LIFT,"out"),(.26,LIFT),(STOMP,STMP,"in2"),(.55,STMP),(.80,HOLD),(1.04,HOLD),(1.18,HOP),(1.42,CROUCH,"out"),(1.9,GUARD)]
FOE=[(0,GUARD),(FLING,GUARD),(FLING+.09,FLY,"out"),(.95,HANG),(1.35,HANG),(1.64,HOP),(1.76,CROUCH,"out"),(2.0,CROUCH),(2.4,REST)]
def foe_pos(t):
    if t<FLING: return (1.95,0,.02)
    x=t-FLING; q=min(1,x/.42); z=2.05*(1-(1-q)**2.2)+.10*math.sin(PI*ramp(x,.42,.9)); f=ramp(t,1.30,1.68); z=z*(1-f*f)
    return (1.95+.25*eo(x/.8)+1.15*sm(ramp(t,1.2,1.7)),0,max(0,z))
def hero_pos(t):
    if t<FLING: return (-1.30,0,.0 if t<STOMP else .02)
    if t<1.05: p=slabM(t)@Vector((-1.12,0,.0)); return (p.x,0,max(.02,p.z+.38*0)) if p.z>0 else (p.x-.0,0,max(-.52,p.z))
    x=ramp(t,1.05,1.42); a=slabM(1.05)@Vector((-1.12,0,0)); return (lerp(a.x,-2.25,sm(x)),0,lerp(a.z,0,x)+.75*4*x*(1-x)*.5)
if __name__=="__main__":
    R=main("tipping_stone",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero=Figure(look_mats(),"hero"); foe=Figure(foe_mats(),"foe")
        def update(t,f):
            sh=[shake(t,STOMP,.035,.2),shake(t,FLING,.05,.25),shake(t,SLAM,.06,.3)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); up=sm(ramp(t,FLING,FLING+.35))*(1-sm(ramp(t,1.45,1.85)))
            look(cam,(-.7+sx+.30*t,-8.0,2.75+sz),(.72+sx*.5,0,1.22+.28*up+sz*.5),33)
            hero.pose(poses(HERO,t),hero_pos(t),math.radians(90)); foe.pose(poses(FOE,t),foe_pos(t),math.radians(-90),ground=t<FLING or t>1.68)
            hero.param(flash=.0); foe.param(flash=.9 if FLING<=t<FLING+.034 else 0); pl.update(t,cam)
        run(s,update,a,FPS)
