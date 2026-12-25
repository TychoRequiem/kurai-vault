"""Medical: Shed Skin. Badly hurt, you split your own skin down the back and slip out of it healed. The husk stays standing in your last pose, wounds and all; the enemy's blow lands on something hollow."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxkit import *
MINT=(.42,1.0,.66); JADE=(.10,.72,.42); LEAF=(.03,.34,.20); HOT=(.86,1.15,.92); HORN=(1,1,1); DRY=(.80,.72,.58); DEAD=(.30,.24,.18); K0=(1,1,1); K1=(.72,.92,.80); K2=(.34,.62,.48); BLOOD=(.75,.05,.03); DUST=(.60,.56,.46)
SEAM,SPLIT,OUTT,HIT,DROP,END=.34,.50,.84,1.14,1.26,2.9
P0=Vector((.4,0,0)); YAW=math.radians(66)
HURT=dict(torso=(18,0,6),head=(16,0,4),armR=(-58,0,36),armL=(-104,0,-10),legR=(20,0,5),legL=(-34,0,-6))
def limbs():
    """R6 pose -> matrices of the six body parts (same maths as Actor.pose)"""
    a=Actor.__new__(Actor); a.o=[]; a.pose(HURT,P0,YAW); return a.M
def shellbox(g,M,hx,hy,hz,gap=0.,n=14,m=6,rep=(1.,1.),curl=.0,seed=0):
    """rounded hollow box round a body part; gap = opening down the back, its lips curl outwards"""
    r=random.Random(seed); P=[];U=[]; so=.5+gap/2
    for k in range(m+1):
        z=-1+2*k/m; e=(1-abs(z)**6)**(1/6) if abs(z)<1 else 0; e=max(e,.72); row=[];ur=[]
        for i in range(n+1):
            t=lerp(so-1,1-so+.0,i/n) if gap else i/n; an=TAU*t-PI/2 if False else TAU*t+PI/2; c,s=math.cos(an),math.sin(an); q=(abs(c)**5+abs(s)**5)**(-1/5); x,y=c*q*hx*e,s*q*hy*e
            if gap: d=min(i,n-i)/n; lip=max(0,1-d/.16)*curl*(1-.5*abs(z)); y+=lip*1.0; x+=lip*.55*(1 if c>0 else -1)
            w=.018*math.sin(9*z+seed)+r.uniform(-.012,.012); row.append(M@Vector((x*(1+w),y*(1+w),z*hz))); ur.append((((i/n)*rep[0]+seed*.13)%1. if False else (i/n)*.96+.02,(k/m)*.96+.02))
        P.append(row); U.append(ur)
    return g.add(*grid(P,U))
def meshes():
    M={}; L=limbs(); top=Geo("shell",cells=(2,2)); leg=Geo("shell",cells=(2,2)); K=1.10; O=Matrix.Translation(-P0)
    # Actor matrices carry a half turn: the back of the body is -y there
    fl=Matrix.Rotation(PI,4,"Z"); m=lambda k:O@L[k]@fl
    shellbox(top,m("Torso"),1.0*K,.5*K+.05,1.04,gap=.20,n=20,m=7,curl=.55,seed=1); shellbox(top,m("Head")@Matrix.Translation((0,0,.1)),.66,.66,.66,gap=.12,n=14,m=6,curl=.22,seed=2)
    for i,k in enumerate(("Right Arm","Left Arm")): shellbox(top,m(k),.5*K,.5*K,1.03,n=12,m=6,seed=3+i)
    for i,k in enumerate(("Right Leg","Left Leg")): shellbox(leg,m(k),.5*K,.5*K,1.03,n=12,m=6,seed=5+i)
    H_=m("Head")@Matrix.Translation((0,0,.1)); r=random.Random(3)
    for a,b,l_ in((-.42,.1,.7),(-.15,-.2,.95),(.2,.15,.85),(.45,-.1,.65),(0,.45,.6),(-.3,.4,.6),(.3,-.45,.7)):   # the hair is left behind too
        n0=len(top.uv); b0=Vector((a,b,.52)); d=Vector((a*.9,b*.9-.15,1.)).normalized(); s0=d.orthogonal().normalized(); s1=d.cross(s0); P=[[H_@(b0+(s0*math.cos(TAU*k/5)+s1*math.sin(TAU*k/5))*.24*(1-q)+d*l_*q) for k in range(6)] for q in(0,.55,1)]; top.add(*grid(P,[[(.05+.18*k,.1+.4*q) for k in range(6)] for q in(0,1,2)]))
    M["husk_top"]=top; M["husk_legs"]=leg
    M["seam"]=ribbon(lambda t:(.10*math.sin(t*9),.0,t),lambda t:(.5,0,0),16,2,cells=(1,4)); M["strand"]=ribbon(lambda t:(t,0,.22*math.sin(PI*t)),lambda t:(0,.05,.5*(1-.35*math.sin(PI*t))),16,2,cells=(1,4))
    M["ring"]=ringband(0,2.9,.26,28,True,cells=(1,4)); M["gash"]=card(1,1,z0=-.5); return M
def hero_x(t): return P0.lerp(Vector((-5.6,-.9,0)),eo(ramp(t,SPLIT+.04,OUTT),2.0))
def build():
    P_=[];E=[]; W1=(1,1,1); L=limbs(); c4=lambda t0,t1,a=.16,b=.52:(lambda t:0 if t<t0+(t1-t0)*a else 1 if t<t0+(t1-t0)*b else 2 if t<t0+(t1-t0)*.78 else 3)
    bk=Matrix.Rotation(YAW,4,"Z")
    # wounds, first on him, then left behind on the husk
    fr=lambda x,y,z:tuple(P0+bk.to_3x3()@Vector((x,y,z)))
    for i,(x,z,l,a) in enumerate(((.25,3.5,2.0,38),(-.30,2.9,1.6,30))):
        P_.append(Piece("wound%d"%(i+1),"gash",0,HIT+.06,tex="cut",glow=.02,color=[(SPLIT,(1,1,1)),(OUTT,(.55,.42,.34))],pos=fr(x,-1.12-.12*i,z),rot=(0,a,math.degrees(YAW)),scale=(l*.80,1,l*.62)))
    # light climbs up the back and round the body
    P_.append(Piece("seam","seam",SEAM,OUTT-.06,cell=c4(SEAM,OUTT-.06,.10,.62),tex="wisp",grid=(1,4),glow=1.6,color=[(SEAM,K0),(SPLIT,K0),(OUTT,K1)],pos=fr(0,.75,.4),rot=(6,0,math.degrees(YAW)+180),scale=lambda t:(1.0+1.3*bump(t,SPLIT-.04,OUTT,.4),1,5.0*(.2+.8*eo(ramp(t,SEAM,SPLIT))))))
    for i,(z0,z1,r_) in enumerate(((.3,4.9,1.75),(.2,3.0,1.9))):
        t0=SEAM+.07*i; P_.append(Piece("climb%d"%(i+1),"ring",t0,t0+.40,cell=c4(t0,t0+.40,.14,.55),tex="wisp",grid=(1,4),glow=1.4,color=[(t0,K0),(t0+.14,K0),(t0+.40,K1)],pos=lambda t,z0=z0,z1=z1,t0=t0:tuple(P0+Vector((0,0,lerp(z0,z1,eo(ramp(t,t0,t0+.36),1.6))))),rot=lambda t,t0=t0,i=i:(9-14*i,6,(t-t0)*620+150*i),scale=[(t0,r_*.8),(t0+.14,r_,"out"),(t0+.40,r_*1.18)]))
    # the husk: whole, cracked, breaking, shreds
    hc=lambda t:0 if t<HIT else 1 if t<HIT+.07 else 2 if t<DROP+.22 else 3; gl=lambda t:2.4*(1-ramp(t,SPLIT,OUTT+.1))+.10+3.2*bump(t,HIT,HIT+.45,.25)
    col=[(SPLIT-.04,(.75,1.,.82)),(SPLIT+.10,(.85,1.,.86)),(OUTT,HORN),(HIT,HORN),(DROP+.3,DRY),(2.4,DEAD)]
    tr=lambda t:1.4*math.sin((t-SPLIT)*26)*math.exp(-(t-SPLIT)*5)+(5*ramp(t,HIT,HIT+.06))
    def top(t):
        if t<DROP: return tuple(P0+Vector((-.25*eo(ramp(t,HIT,HIT+.10)),0,0)))
        x=t-DROP; return tuple(P0+Vector((-.25-1.7*x/(1+.9*x),0,-min(2.0,7.5*x*x))))
    P_.append(Piece("husk_top","husk_top",SPLIT-.04,2.5,cell=hc,tex="husk",grid=(2,2),glow=gl,color=col,pos=top,rot=lambda t:(0,-tr(t)-(52*sm(ramp(t,DROP,DROP+.50)) if t>DROP else 0),0),scale=lambda t:(1+.02*bump(t,SPLIT,OUTT),)*2+(1-.58*sm(ramp(t,DROP+.10,DROP+.52)),),shadow=True,a=[(2.1,1),(2.5,0)]))
    P_.append(Piece("husk_legs","husk_legs",SPLIT-.04,2.5,cell=lambda t:0 if t<HIT+.05 else 1 if t<DROP+.12 else 2 if t<DROP+.40 else 3,tex="husk",grid=(2,2),glow=gl,color=col,pos=lambda t:tuple(P0),rot=lambda t:(0,-tr(t)*.4-10*sm(ramp(t,DROP,DROP+.5)),0),scale=lambda t:(1+.18*sm(ramp(t,DROP,DROP+.5)),1+.18*sm(ramp(t,DROP,DROP+.5)),1-.80*ei(ramp(t,DROP,DROP+.55),1.6)),shadow=True,a=[(2.2,1),(2.5,0)]))
    # threads of light between the split and the one who slips out; they stretch and let go
    for i,(z,dl,w) in enumerate(((3.9,0,1.5),(2.9,.03,1.9),(1.7,.06,1.2))):
        t0=SPLIT+.05+dl
        def ab(t,z=z): a=P0+Vector((-.75,.2,z)); b=hero_x(t)+Vector((.7,-.1,z*.80)); return a,b-a
        P_.append(Piece("pull%d"%(i+1),"strand",t0,OUTT+.16,cell=c4(t0,OUTT+.16,.10,.58),tex="wisp",grid=(1,4),glow=1.4,color=[(t0,K0),(t0+.14,K0),(OUTT+.16,K2)],pos=lambda t,ab=ab:tuple(ab(t)[0]),rot=lambda t,ab=ab:(0,-math.degrees(math.atan2(ab(t)[1].z,-ab(t)[1].x)),180),scale=lambda t,ab=ab,w=w:(max(.1,ab(t)[1].length),1,w*(1-.55*ramp(t,SPLIT+.2,OUTT+.16)))))
    E.append(Emit("slip","mote",SPLIT+.04,10,fr(0,.9,2.8),box=(1.2,1.0,3.6),dir=(-1,0,.35),spread=26,speed=(2.,7.),acc=(0,0,.5),drag=3.,life=(.35,.65),size=[(0,.15),(.2,.50),(1,0)],color=[(0,HOT),(.4,MINT),(1,JADE)],grid=(2,2),seed=4))
    # the blow meets nothing: chips of husk fly out on the far side, dry dust comes out of it
    E.append(Emit("chips","flake",HIT,18,tuple(P0+Vector((-.2,-.3,3.2))),box=(1.6,1.0,2.2),dir=(-1,-.25,.35),spread=42,speed=(3.,10.),acc=(0,0,-15.),drag=1.4,life=(.5,.85),size=[(0,.35),(.7,.42),(1,0)],color=[(0,(1.1,1.15,.7)),(.2,HORN),(1,DRY)],grid=(2,2),spin=(-400,400),seed=8))
    E.append(Emit("dry","smoke",HIT+.02,6,tuple(P0+Vector((-.3,-.5,2.6))),box=(1.6,.8,2.4),dir=(-1,0,.3),spread=50,speed=(1.5,4.),acc=(0,0,.4),drag=2.6,life=(.55,.85),size=[(0,1.8),(.3,3.6),(1,4.6)],color=[(0,(.86,.84,.66)),(1,DUST)],a=[(0,0),(.08,.55),(.45,.38),(1,0)],grid=(4,4),flip="life",rot=(0,360),seed=12))
    # he stands up healed: one last ring of light sinks into the ground at his feet
    P_.append(Piece("whole","ring",OUTT+.02,OUTT+.62,cell=c4(OUTT+.02,OUTT+.62,.10,.45),tex="wisp",grid=(1,4),glow=1.2,color=[(OUTT,K0),(OUTT+.18,K0),(OUTT+.62,K2)],pos=[(OUTT+.02,(-5.6,-.9,3.6)),(OUTT+.62,(-5.6,-.9,.12),"in2")],rot=lambda t:(5,0,(t-OUTT)*380),scale=[(OUTT+.02,1.5),(OUTT+.62,2.4)]))
    return P_,E
# ---------------------------------------------------------------- characters
SWAY=lie(HURT,torso=(26,0,10),head=(24,0,2)); ARCH=lie(HURT,torso=(-10,0,6),head=(-26,0,0),armR=(-20,0,34),armL=(-30,0,-34)); SLIP=dict(torso=(-30,0,0),head=(22,0,0),armR=(-86,0,16),armL=(-80,0,-16),legR=(-30,0,5),legL=(-52,0,-5)); LANDP=dict(torso=(34,0,0),head=(-30,0,0),armR=(-34,0,22),armL=(30,0,-30),legR=(30,0,8),legL=(-86,0,-8)); TALL=dict(torso=(-4,0,-10),head=(2,0,8),armR=(-8,0,12),armL=(-70,0,40),legR=(8,0,4),legL=(-8,0,-4)); READY=dict(torso=(6,0,-18),head=(-4,0,14),armR=(-50,0,8),armL=(-96,0,-4),legR=(26,0,6),legL=(-28,0,-6))
RUNA=dict(torso=(22,0,10),head=(-16,0,-8),armR=(58,0,8),armL=(-66,0,-6),legR=(-58,0,0),legL=(48,0,0)); RUNB=dict(torso=(22,0,-10),head=(-16,0,8),armR=(-66,0,6),armL=(58,0,-8),legR=(48,0,0),legL=(-58,0,0))
RAISE=dict(torso=(-16,0,26),head=(8,0,-20),armR=(-190,0,10),armL=(-50,0,-20),legR=(28,0,6),legL=(-34,0,-6)); BLOW=dict(torso=(34,0,-24),head=(-20,0,18),armR=(-74,0,-6),armL=(40,0,-24),legR=(40,0,6),legL=(-74,0,-8)); STUCK=dict(torso=(12,0,-6),head=(-8,0,-14),armR=(-84,0,6),armL=(-20,0,-26),legR=(20,0,5),legL=(-28,0,-6)); LOOKP=dict(torso=(2,0,10),head=(8,0,30),armR=(-62,0,10),armL=(-6,0,-16),legR=(12,0,5),legL=(-16,0,-6))
HERO=[(0,HURT),(.17,SWAY),(SEAM,HURT),(SPLIT-.02,ARCH,"in2"),(SPLIT+.10,SLIP,"out"),(OUTT-.05,SLIP),(OUTT+.09,LANDP,"out"),(1.25,LANDP),(1.62,TALL),(2.05,TALL),(2.35,READY),(END,READY)]
if __name__=="__main__":
    R=main3("shed_skin",build,END,meshes,32)
    if R:
        s,cam,pl,a=R; hero=Actor("hero"); foe=Actor("foe"); hl=bpy.data.lights.new("h","POINT"); hl.color=(.45,1,.68); hl.shadow_soft_size=1.; ho=bpy.data.objects.new("h",hl); s.collection.objects.link(ho)
        def update(t,f):
            sh=[shake(t,HIT,.16,.28)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,.4,1.0)); j=sm(ramp(t,1.3,2.3)); look(cam,(-.2-.5*k+sx,-18.2+.3*j,5.0+sz),(.4-1.1*k+sx*.5,1,3.2+sz*.5),32)
            q=hero_x(t); up=.9*math.sin(PI*ramp(t,SPLIT+.04,OUTT)); hero.pose(poses(HERO,t),(q.x,q.y,up),lerp(YAW,math.radians(78),ramp(t,SPLIT,OUTT)))
            x=ramp(t,.10,.86); fp=pmix(RUNA,RUNB,.5+.5*math.sin(t*19)) if x<1 else poses([(.86,RUNA),(1.0,RAISE,"out"),(HIT-.07,RAISE),(HIT+.02,BLOW,"in2"),(1.50,BLOW),(1.75,STUCK),(2.1,LOOKP),(END,LOOKP)],t); foe.pose(fp,(lerp(11.5,5.2,x)-1.7*sm(ramp(t,.98,HIT+.02)),-.2,0),math.radians(-88))
            hl.energy=900*bump(t,SEAM,OUTT+.15,.6); ho.location=P0+Vector((-1.2,-.6,3.2)); pl.update(t,cam)
        run(s,update,a,FPS)
