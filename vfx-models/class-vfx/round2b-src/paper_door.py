"""Fuinjutsu: Paper Door. Ink runs over the street and two doors rise out of it; you step into one and come out of the other, and shut it in the face of whoever follows. Then the paper burns and the doors sink back into the ink."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxkit import *
INKC=(.66,.65,.74); DK=.85; ASH=(.10,.09,.10); DUST=(.62,.55,.46); INKS=(.060,.056,.075)
SLAP,RISEA,RISEB,OPA,IN,OPB,OUT,SLAM,HIT,BURN,SINK,END=.17,.32,.40,.66,.90,.90,1.02,1.27,1.33,1.86,2.14,3.0
DA=dict(p=Vector((-6.9,2.6,0)),y=22.); DB=dict(p=Vector((5.7,3.2,0)),y=-20.)
for D in(DA,DB): D["M"]=Matrix.Translation(D["p"])@Matrix.Rotation(math.radians(D["y"]),4,"Z")@Matrix.Scale(DK,4)
def w(D,x,y,z): return tuple(D["M"]@Vector((x,y,z)))
PW,PH=2.7,6.3
def meshes():
    M={}; post=(0,0,384,1024); beam=(384,0,640,1024); tile=(640,0,1024,512); cord=(640,512,832,1024); strip=(832,512,1024,640); iron=(832,640,1024,1024)
    g=Geo("solid",smooth=40); X=lambda a:Matrix.Rotation(math.radians(a),3,"Y")
    for s in(-1,1):
        abox(g,(s*3.05,0,3.62),(.78,.78,7.25),post,seed=3+s); abox(g,(s*3.05,0,.34),(1.0,1.0,.62),iron,seed=7+s,bev=.07)       # posts in iron shoes
        abox(g,(s*4.4,0,7.62),(2.1,1.0,.60),beam,long=0,rot=X(-s*7),seed=11+s,bev=.07)                                         # beam ends that lift a little
        abox(g,(s*2.35,.0,6.98),(1.25,.42,.30),beam,long=0,rot=X(s*42),seed=15+s)
    abox(g,(0,0,7.55),(7.0,1.02,.62),beam,long=0,seed=1,bev=.07); abox(g,(0,-.52,6.72),(10.9,.36,.52),beam,long=0,seed=2); abox(g,(0,.05,.10),(6.6,.95,.20),beam,long=0,seed=5)
    # little roof of village tiles
    for s in(-1,1):
        P=[[(x*4.35,s*(1.75-1.75*k/3),7.86+1.12*(k/3)**1.25+.20*abs(x)**3) for x in np.linspace(-1,1,9)] for k in range(4)]
        for i in range(8): v_,f_,u_=grid([[P[k][i],P[k][i+1]] for k in range(4)],[[atlas(642+127*(i%3)+e*126,508-506*k/3) for e in(0,1)] for k in range(4)]); g.add(v_,f_ if s<0 else [q[::-1] for q in f_],u_)
        v,f,u=grid(P,[[(i/8,k/3) for i in range(9)] for k in range(4)]); f=f if s<0 else [q[::-1] for q in f]; lo=[(p[0],p[1]*.98,p[2]-.17) for p in v]; g.add(lo,[q[::-1] for q in f],[atlas(400+(a*1024)%200,20+(b*1024)%900) for a,b in u])
        e=[P[0][i] for i in range(9)]; q=[[(a,b,c) for a,b,c in e],[(a,b*.98,c-.17) for a,b,c in e]]; v,f,u=grid(q,[[atlas(400+i*20,40+k*24) for i in range(9)] for k in range(2)]); g.add(v,f if s>0 else [t[::-1] for t in f],u)
    for s in(-1,1): abox(g,(s*2.2,0,9.16),(4.6,.40,.34),tile,den=60.,long=0,rot=X(-s*2.6),bev=.09,seed=20+s)
    for s in(-1,1): g.add([(s*4.33,-1.7,8.02),(s*4.33,1.7,8.02),(s*4.33,0,9.12)],[(0,1,2) if s>0 else (0,2,1)],[atlas(420,900),atlas(620,900),atlas(520,700)])
    # red cord over the front, two knots with tassels, torn strips of paper
    dr=lambda t:(lerp(-3.0,3.0,t),-.86-.10*math.sin(PI*t),7.30-.62*math.sin(PI*t)); acord(g,[dr(i/6) for i in range(7)],lambda t:.13+.08*math.sin(PI*t),cord,8,n=22)
    for s in(-1,1):
        x=s*3.0; acord(g,[(x-.2,-.95,7.45),(x+.1,-1.05,7.30),(x+.18,-.95,7.12),(x-.08,-1.05,7.10),(x,-.95,7.35)],lambda t:.13,cord,6,n=10); acord(g,[(x,-.95,7.2),(x+.05*s,-1.0,6.7),(x+.02*s,-.98,6.05),(x+.10*s,-.98,5.35)],lambda t:.075+.13*max(0,(t-.55)/.45)**.8,cord,6,n=9)
    for t,l in((.24,.95),(.5,1.15),(.76,.9)):
        p=dr(t); q=[(-.20,0),(.20,0),(.23,-l*.5),(.16,-l),(-.02,-l*.90),(-.19,-l*1.04),(-.17,-l*.5)]; v=[(p[0]+a,p[1]-.13-.05*math.sin(b*4),p[2]-.02+b) for a,b in q]; F=[(0,2,1),(0,6,2),(6,5,2),(5,4,2),(4,3,2)]; uv=[atlas(930+a*300,520+(-b)*88) for a,b in q]; g.add(v,F,uv); g.add([(a,b+.012,c) for a,b,c in v],[f[::-1] for f in F],uv)
    M["frame"]=g
    for n,o,x0 in(("panelL",range(0,4),-PW),("panelR",range(4,8),0)):
        g=Geo("shell",cells=(4,2)); P=[[(x0+PW*i/2,0,PH*k/3) for i in range(3)] for k in range(4)]; g.add(*grid(P,[[(i/2,k/3) for i in range(3)] for k in range(4)])); M[n]=g
    for c in range(10):       # the ink behind the door: the same picture turned a step further each time
        g=Geo("solid"); a=math.radians(-12*c); P=[[((i/2-.5)*5.4,0,k/2*6.5) for i in range(3)] for k in range(3)]; g.add(*grid(P,[[(.5+.46*((i-1)*math.cos(a)-(k-1)*math.sin(a))*.70,.5+.46*((i-1)*math.sin(a)+(k-1)*math.cos(a))*.70) for i in range(3)] for k in range(3)])); M["void_c%d"%c]=g
    M["far"]=card(1,1)
    r=random.Random(4)
    M["trail"]=ribbon(lambda t:(t,.05*math.sin(t*9)*(1-t*.3),.0),lambda t:(0,.5,0),14,2,cells=(1,4)); M["pool"]=plane(2,2); M["pool"].cells=(2,2)
    M["drip"]=ribbon(lambda t:(.08*math.sin(t*5),-.06*math.sin(t*PI),-t),lambda t:(.5,0,0),10,2,cells=(1,4))
    M["curl"]=ribbon(lambda t:(1.05*math.sin(t*2.5)+.15*t,-1.0*math.sin(PI*min(1,t*.8+.0))*1.0,1.25*t**1.3),lambda t:(-.18*math.sin(t*2.),.10,.36+.10*math.sin(PI*t)),18,2,cells=(1,4))
    M["jet"]=ribbon(lambda t:(1.*t,-.35*math.sin(PI*t*.6),.28*math.sin(PI*t*.9)),lambda t:(0,.08,.5),14,2,cells=(1,4)); return M
def build():
    P_=[];E=[]; WHT=(1,1,1)
    inkp=lambda n,m,t0,t1,cell,**k:P_.append(Piece(n,m,t0,t1,cell=cell,tex="ink",grid=(1,4),color=INKC,glow=.05,**k))
    c4=lambda t0,t1,a=.18,b=.50:(lambda t:0 if t<t0+(t1-t0)*a else 1 if t<t0+(t1-t0)*b else 2 if t<t0+(t1-t0)*.78 else 3)
    # two streams of ink run from the hand to where the doors will stand
    S0=Vector((-1.35,-2.35,.05))
    for k,(D,t1) in enumerate(((DA,RISEA+.04),(DB,RISEB+.05))):
        d=(D["M"]@Vector((0,-.6,0)))-S0; d.z=0; L=d.length; inkp("run%d"%(k+1),"trail",SLAP,.98,lambda t:1 if t<.62 else 2 if t<.80 else 3,pos=tuple(S0+Vector((0,0,.01*k))),rot=(0,0,math.degrees(math.atan2(d.y,d.x))),scale=lambda t,L=L,t1=t1:(L*(.12+.88*eo(ramp(t,SLAP,t1),1.6)),3.0-1.2*ramp(t,.6,.98),1.),a=[(.84,1),(.98,0)])
    P_.append(Piece("splat","pool",SLAP,.90,pos=(S0.x,S0.y,.03),rot=(0,0,40),scale=[(SLAP,.35),(SLAP+.09,1.9,"out"),(.90,2.0)],color=INKC,cell=lambda t:0 if t<.66 else 2 if t<.78 else 3,tex="pool",grid=(2,2),glow=.05,a=[(.78,1),(.90,0)]))
    for n,D,R0,O0,C0 in(("A",DA,RISEA,OPA,SLAM),("B",DB,RISEB,OPB,1.52)):
        up=lambda t,R0=R0:9.6*((1-back(ramp(t,R0,R0+.27),1.15)) if t<SINK else ei(ramp(t,SINK+(.05 if R0==RISEB else 0),SINK+.62),1.7))
        jolt=lambda t,n=n:(1.8*math.sin((t-HIT)*46)*math.exp(-(t-HIT)*9) if n=="A" and t>HIT else 0)
        at=lambda dx,dy,dz,up=up,D=D:(lambda t:tuple(D["M"]@Vector((dx,dy,dz-up(t))))); ro=lambda t,j=jolt,D=D:(j(t),0,D["y"])
        P_.append(Piece("pool"+n,"pool",R0-.05,END,pos=w(D,0,-1.7,.035),rot=(0,0,D["y"]+(25 if n=="A" else 200)),scale=lambda t,R0=R0:tuple(q*(eo(ramp(t,R0-.05,R0+.16),2)*(1-.18*ramp(t,.8,1.2))+.22*sm(ramp(t,SINK,SINK+.3))) for q in(5.9,4.3))+(1,),color=INKC,cell=lambda t,R0=R0:0 if t<R0+.07 else 1 if t<SINK+.52 else 2 if t<SINK+.68 else 3,tex="pool",grid=(2,2),glow=.05,a=[(END-.12,1),(END,0)]))
        P_.append(Piece("frame"+n,"frame",R0,SINK+.68,pos=at(0,0,0),rot=ro,color=WHT,tex="door"))
        op=lambda t,O0=O0,C0=C0:2.52*eo(ramp(t,O0,O0+.11),2) if t<C0-.06 else 2.52*(1-ei(ramp(t,C0-.06,C0),1.6))+.10*bump(t,C0,C0+.12,.5)
        br=lambda t:min(7,int(max(0,(t-BURN)/.085)))
        for q,s in(("L",-1),("R",1)):
            P_.append(Piece("panel%s%s"%(n,q),"panel"+q,R0,BURN+.72,pos=lambda t,s=s,op=op,D=D,up=up:tuple(D["M"]@Vector((s*op(t),-.47-(.02 if s>0 else 0),.18-up(t)))),rot=ro,color=(.80,.79,.77),cell=lambda t,br=br:br(t),tex="panel"+q,grid=(4,2),glow=lambda t,C0=C0:.25+7*bump(t,C0,C0+.42,.22) if t<BURN else 3.0+3*bump(t,BURN,BURN+.3,.4),shadow=True,a=[(BURN+.60,1),(BURN+.72,0)]))
        P_.append(Piece("void"+n,"void",O0-.02,C0+.01,pos=at(0,.02,.12),rot=(0,0,D["y"]),color=(.60,.59,.62),cell=lambda t,O0=O0:int((t-O0+.02)*13)%10,tex="void",glow=.10))
        P_.append(Piece("far"+n,"far",O0,C0,pos=at(0,-.02,2.3),rot=(0,0,D["y"]),scale=lambda t:(2.1+.12*math.sin(t*30),1,2.9),color=(.96,.88,.74),tex="far",glow=.9,a=lambda t,O0=O0,C0=C0:.9*ramp(t,O0,O0+.08)*(1-ramp(t,C0-.05,C0))))
        # wet ink runs off the wood while the door comes up, and creeps out round the posts while it is open
        for i,(x,z,l,wd) in enumerate(((-3.05,7.2,5.4,1.3),(3.05,7.3,4.6,1.2))):
            t0=R0+.10+.03*i; inkp("drip%s%d"%(n,i+1),"drip",t0,t0+.52,c4(t0,t0+.52,.12,.42),pos=lambda t,x=x,z=z,t0=t0,at=at,up=up,D=D:tuple(D["M"]@Vector((x,-.56 if abs(x)>2 else -.98,z-up(t)-1.6*ei(ramp(t,t0+.12,t0+.52),1.6)))),rot=(0,0,D["y"]),scale=lambda t,l=l,wd=wd,t0=t0:(wd,1,l*(.35+.65*eo(ramp(t,t0,t0+.2)))))
        for i,(s,z,sz,dl) in enumerate(((-1,.9,2.3,0),(1,3.0,2.0,.05))):
            t0=O0+.03+dl; inkp("curl%s%d"%(n,i+1),"curl",t0,t0+.44,c4(t0,t0+.44,.16,.55),pos=w(D,s*1.9,-.15,z),rot=(0 if s>0 else 180,0,D["y"]) if s>0 else (0,0,D["y"]+180),scale=lambda t,sz=sz,t0=t0:sz*(.45+.55*eo(ramp(t,t0,t0+.16))))
        if n=="A": E.append(Emit("dust"+n,"smoke",R0+.02,5,w(D,0,-.5,.5),box=(5.5,1.4,.2),dir=(0,-.2,1),spread=50,speed=(1.0,2.6),acc=(0,0,.6),drag=2.2,life=(.55,.85),size=[(0,3.0),(.35,5.6),(1,6.8)],color=[(0,DUST),(1,DUST)],a=[(0,.0),(.08,.62),(.5,.42),(1,0)],grid=(4,4),flip="life",rot=(-25,25),seed=3+len(E)))
    # shut in his face: ink squirts out of the closing gap, dust jumps off the wood
    for i,(s,z,l,an) in enumerate(((1,4.7,6.0,24),(-1,3.9,5.6,20),(1,1.7,5.0,-6))):
        t0=SLAM-.01+.015*i; inkp("squirt%d"%(i+1),"jet",t0,t0+.50,c4(t0,t0+.50,.10,.62),pos=w(DA,0,-.62,z),rot=(0,-an,DA["y"]) if s>0 else (0,an,DA["y"]+180),scale=lambda t,l=l,t0=t0:(l*(.3+.7*eo(ramp(t,t0,t0+.14))),1.2,3.9))
    E.append(Emit("thud","smoke",HIT-.02,6,w(DA,0,-1.0,2.6),box=(4.6,.5,3.6),dir=tuple(DA["M"].to_3x3()@Vector((0,-1,.25))),spread=65,speed=(1.5,4.0),acc=(0,0,.5),drag=3.,life=(.42,.70),size=[(0,2.6),(.3,5.0),(1,6.2)],color=[(0,(.95,.86,.72)),(1,DUST)],a=[(0,0),(.06,.80),(.45,.55),(1,0)],grid=(4,4),flip="life",rot=(0,360),seed=21))
    # the paper burns from the lock mark outwards
    for n,D in(("A",DA),("B",DB)): E.append(Emit("burnt"+n,"flake",BURN+.12,12,w(D,0,-.7,4.0),box=(4.4,.2,3.2),dir=(.1,-.15,1),spread=35,speed=(1.0,3.2),acc=(.6,0,1.6),drag=1.,life=(.55,.95),size=[(0,.16),(.2,.34),(.8,.20),(1,0)],color=[(0,(3.4,2.0,.45)),(.22,(2.6,.80,.10)),(.45,(1.2,.18,.04)),(.62,(.14,.09,.08)),(1,(.07,.065,.07))],grid=(2,2),spin=(-260,260),seed=33+len(E)))
    for p in P_:      # everything that belongs to a door follows its size
        if p.name[:4] in('fram','pane','void','farA','farB','drip','curl','squi'): p.scale=(lambda s0:(lambda t:tuple(DK*x for x in(lambda q:q if isinstance(q,(tuple,list)) else (q,)*3)(ev(s0,t)))))(p.scale)
    return P_,E
# ---------------------------------------------------------------- characters
IDLE=dict(torso=(4,0,0),head=(0,0,0),armR=(-14,0,8),armL=(-20,0,-8),legR=(8,0,0),legL=(-10,0,0))
SLAPP=dict(torso=(42,0,8),head=(-34,0,-6),armR=(-50,0,4),armL=(34,0,-30),legR=(36,0,6),legL=(-118,0,-8))
RUNA=dict(torso=(20,0,10),head=(-14,0,-8),armR=(58,0,8),armL=(-66,0,-6),legR=(-58,0,0),legL=(48,0,0)); RUNB=dict(torso=(20,0,-10),head=(-14,0,8),armR=(-66,0,6),armL=(58,0,-8),legR=(48,0,0),legL=(-58,0,0))
DIVE=dict(torso=(30,0,0),head=(-26,0,0),armR=(-120,0,-8),armL=(-120,0,8),legR=(-50,0,0),legL=(56,0,0))
STEP=dict(torso=(10,0,-14),head=(-4,0,14),armR=(-38,0,10),armL=(24,0,-14),legR=(26,0,0),legL=(-38,0,0))
SEAL=dict(torso=(-2,0,-30),head=(2,0,46),armR=(-96,0,34),armL=(10,0,-12),legR=(14,0,4),legL=(-14,0,-4))
CALM=dict(torso=(0,0,-22),head=(4,0,44),armR=(-60,0,-30),armL=(-58,0,30),legR=(6,0,4),legL=(-6,0,-4))
SPLAT=dict(torso=(-6,0,0),head=(-20,0,26),armR=(-158,0,22),armL=(-150,0,-26),legR=(-22,0,14),legL=(20,0,-12))
REEL=dict(torso=(-26,0,8),head=(26,0,0),armR=(-70,0,40),armL=(-50,0,-44),legR=(-34,0,8),legL=(12,0,-8))
SIT=dict(torso=(-22,0,4),head=(20,0,-8),armR=(38,0,14),armL=(44,0,-14),legR=(-72,0,10),legL=(-82,0,-10))
def runp(t): return pmix(RUNA,RUNB,.5+.5*math.sin(t*19))
HERO=[(0,IDLE),(SLAP-.03,SLAPP,"in2"),(.50,SLAPP)]
AF=DA["M"]@Vector((0,-2.6,0)); AI=DA["M"]@Vector((0,2.4,0)); BI=DB["M"]@Vector((0,1.3,0)); BF=DB["M"]@Vector((-.6,-3.1,0))
def pose_look(K,t): return poses(K,t)
if __name__=="__main__":
    R=main3("paper_door",build,END,meshes,30)
    if R:
        s,cam,pl,a=R; hero=Actor("hero"); foe=Actor("foe"); H0=Vector((-2.2,-1.4,0)); ya=math.radians(DA["y"]); yb=math.radians(DB["y"])
        def update(t,f):
            sh=[shake(t,RISEA+.12,.10,.25),shake(t,HIT,.22,.32)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,.95,1.5)); j=sm(ramp(t,1.7,2.8))
            look(cam,(-.8+.6*k+sx,-19.4+.8*k,5.7+sz),(-.5+.4*k+sx*.5,3,3.5+sz*.5),30)
            if t<IN+.10:
                if t<.52: hero.pose(poses(HERO,t),H0,math.radians(118))
                else:
                    x=ramp(t,.52,.74); y=ramp(t,.74,IN-.03); p=H0.lerp(AF,sm(x)) if x<1 else AF.lerp(AI,y); hero.pose(pmix(SLAPP,runp(t),ramp(t,.52,.60)),p,lerp(math.radians(-118+0),ya+PI-TAU,sm(ramp(t,.52,.72))) if t>=.52 else 0)
                hero.show(t<IN-.02)
            else:
                x=ramp(t,OUT-.05,1.24); p=BI.lerp(BF,eo(x,1.7)); K=[(OUT-.05,STEP),(1.17,STEP),(SLAM-.03,SEAL,"out"),(1.62,SEAL),(1.84,CALM),(END,CALM)]; hero.pose(poses(K,t),p,yb+math.radians(lerp(0,-6,x))); hero.show(t>=OUT-.05)
            fs=DA["M"]@Vector((.35,-1.02,0)); f0=Vector((13.5,-4.2,0)); f1=DA["M"]@Vector((2.9,-3.4,0))
            if t<HIT:
                x=ramp(t,.30,1.17); p=f0.lerp(f1,x) if x<1 else f1.lerp(fs,ei(ramp(t,1.17,HIT),1.2)); foe.pose(pmix(runp(t+.1),DIVE,sm(ramp(t,1.12,1.24))),(p.x,p.y,.7*math.sin(PI*ramp(t,1.17,HIT+.06))),lerp(math.radians(-86),ya+PI-TAU,sm(ramp(t,1.05,1.22))))
            else:
                back_=DA["M"]@Vector((1.2,-4.6,0)); x=ramp(t,HIT+.16,HIT+.52); p=fs.lerp(back_,eo(x,1.8)); foe.pose(poses([(HIT,SPLAT),(HIT+.14,SPLAT),(HIT+.30,REEL,"out"),(HIT+.52,SIT,"in2"),(END,SIT)],t),(p.x,p.y,.55*(1-ramp(t,HIT+.05,HIT+.2))+.5*math.sin(PI*x)),ya+PI-TAU)
            pl.update(t,cam)
        run(s,update,a,FPS)
