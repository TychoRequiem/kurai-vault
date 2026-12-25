"""Genjutsu: Paper Crowd. You unfold into a chain of paper people, hand in hand, who dance round the enemy. From where he stands they all look real; from the side you see they are paper. The real one is the one who is missing from the chain."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxkit import *
LILAC=(.80,.66,1.); VIO=(.42,.24,.92); NIGHT=(.08,.05,.22); PALE=(1.,.95,1.); WHT=(1,1,1); PAP=(.93,.90,.95)
CLAP,OPEN,WHIRL,POKE,IN_,HIT,FALL,END=.16,.24,.70,1.34,1.62,1.76,1.84,3.0
FO=Vector((1.6,1.0,0)); H0=Vector((-5.4,1.4,0)); RR=4.15; NC=5; CW,CH=6.0,6.0
def meshes():
    M={}
    for c,(fx,fy) in enumerate(((0,1),(1,1),(0,0))):       # two dolls and the torn one; the back is always the plain cell
        g=Geo("shell",smooth=0); g.single=True; n=6
        for side in(0,1):
            P=[[(CW*(i/n-.5),(.10*abs(i/n-.5)*2+.05*math.sin(k*1.1))*1.+(.0 if side==0 else .015),CH*k/4-.0) for i in range(n+1)] for k in range(5)]; u0,v0=(fx,fy) if side==0 else(1,0); U=[[(u0*.5+.5*(i/n if side==0 else i/n),v0*.5+.5*k/4) for i in range(n+1)] for k in range(5)]; v,f,u=grid(P,U); g.add(v,f if side==0 else [q[::-1] for q in f],u)
        M["doll_c%d"%c]=g
    M["swirl"]=ringband(0,4.8,.16,34,True,cells=(1,4)); M["trail"]=ribbon(lambda t:(t,0,.12*math.sin(PI*t)),lambda t:(0,.04,.5),14,2,cells=(1,4)); return M
OFF=.25      # the dolls stand .25 below the picture edge (picture 6 high, feet at .25)
def turn(t): return -150+230*sm(ramp(t,WHIRL,IN_))+12*ramp(t,IN_,HIT)
def slot(i,t):
    """place in the ring; slot 0 is the real one"""
    a=math.radians(turn(t)+60*i); r=RR-1.2*bump(t,IN_-.02,HIT+.10,.6); return FO+Vector((math.cos(a),math.sin(a),0))*r,math.degrees(a)-90
def row(i,t):
    """unfolding next to him like a paper garland, first folded up, zigzag"""
    o=ramp(t,OPEN,OPEN+.36); o=back(o,1.3); k=(1,-1,2,-2,3)[i-1]; y=-62.; d=Vector((math.cos(math.radians(y)),math.sin(math.radians(y)),0)); fold=78*(1-.70*o)*(1 if k%2 else -1); return H0+Vector((.6,0,0))+d*k*(.5+2.9*o)*(.85 if k%2 else 1.),y+0+fold
def place_(i,t):
    x=sm(ramp(t,WHIRL-.04+.03*i,WHIRL+.36+.03*i)); (p,y),(q,z)=row(i,t),slot(i,t); z=y+((z-y+180)%360-180); hop=.55*abs(math.sin(t*11+i*PI/2))*(t>OPEN+.3)*(t<IN_); return p.lerp(q,x)+Vector((0,0,hop+1.2*math.sin(PI*x)*(0<x<1))),lerp(y,z,x)
def build():
    P_=[];E=[]; r=random.Random(5); L=[]
    for i in range(1,NC+1):
        p1,y1=place_(i,FALL); d=(p1-FO); d.z=0; d.normalize(); w0,w1,tw,dl=r.uniform(2.6,4.2),r.uniform(.8,2.0),r.uniform(-60,60),.03*i
        def ps(t,i=i,p1=p1,d=d,w0=w0,dl=dl):
            if t<FALL: return tuple(place_(i,t)[0]+Vector((0,0,-OFF)))
            x=ramp(t,FALL+dl,FALL+.62+dl); return tuple(p1+d*w0*eo(x,2)+Vector((0,0,-OFF+(.33+.012*i)*x+1.5*math.sin(PI*x)*(1-x))))
        def ro(t,i=i,y1=y1,tw=tw,dl=dl):
            if t<FALL:
                y=place_(i,t)[1]; ln=16*math.sin(PI*ramp(t,IN_-.06,HIT+.14))+6*math.sin(t*11+i*1.7)*(OPEN+.3<t<IN_); rl=7*math.sin(t*11+i*PI/2)*(OPEN+.3<t<IN_)
                return (ln+(26*bump(t,POKE,POKE+.36,.35) if i==POKED else 0),rl,y)
            x=ramp(t,FALL+dl,FALL+.62+dl); return (-88*sm(x)-10*math.sin(x*9)*(1-x),18*math.sin(x*7+i)*(1-x),y1+tw*sm(x))
        cell=lambda t,i=i:2 if i==POKED and t>=POKE else (i+int(t*5.5)*(OPEN+.3<t<IN_))%2
        P_.append(Piece("doll%d"%i,"doll",OPEN+.02*abs((i+1)//2-1),END,pos=ps,rot=ro,cell=cell,tex="people",scale=lambda t:(max(.05,eo(ramp(t,OPEN,OPEN+.22))),1,1+.05*math.sin(t*22)*(OPEN+.3<t<IN_)),color=[(FALL+.3,PAP),(END,(.70,.62,.86))],glow=.06,shadow=True,a=[(END-.36,1),(END-.04,0)]))
    c4=lambda t0,t1,a=.18,b=.55:(lambda t:0 if t<t0+(t1-t0)*a else 1 if t<t0+(t1-t0)*b else 2 if t<t0+(t1-t0)*.78 else 3)
    P_.append(Piece("swirl_a","swirl",CLAP,CLAP+.48,cell=c4(CLAP,CLAP+.48),tex="silk",grid=(1,4),glow=.7,color=[(CLAP,PALE),(CLAP+.15,LILAC),(CLAP+.48,VIO)],pos=[(CLAP,tuple(H0+Vector((0,0,.3)))),(CLAP+.48,tuple(H0+Vector((0,0,4.2))),"out2")],rot=lambda t:(6,4,(t-CLAP)*560),scale=[(CLAP,.9),(CLAP+.2,2.1,"out"),(CLAP+.48,2.5)]))
    P_.append(Piece("swirl_b","swirl",WHIRL+.1,IN_+.1,cell=c4(WHIRL+.1,IN_+.1,.12,.72),tex="silk",grid=(1,4),glow=.45,color=[(WHIRL,LILAC),(IN_,VIO)],a=.75,pos=tuple(FO+Vector((0,0,.12))),rot=lambda t:(0,0,turn(t)-40),scale=[(WHIRL+.1,3.6),(WHIRL+.3,4.9,"out"),(IN_+.1,4.6)]))
    E.append(Emit("bits","flake",POKE,8,tuple(slot(POKED,POKE)[0]+Vector((0,0,3.0))),box=(.8,.8,1.),dir=tuple((slot(POKED,POKE)[0]-FO).normalized()+Vector((0,0,.5))),spread=40,speed=(1.5,4.5),acc=(0,0,-5.),drag=1.6,life=(.6,.95),size=[(0,.3),(.7,.34),(1,0)],color=[(0,(1,.97,1)),(1,(.72,.62,.92))],grid=(2,2),spin=(-300,300),seed=6))
    E.append(Emit("burst","flake",HIT,14,tuple(FO+Vector((0,0,3.0))),box=(3.,3.,2.6),dir=(0,0,1),spread=85,speed=(1.5,5.),acc=(0,0,-4.),drag=1.6,life=(.8,1.1),size=[(0,.3),(.7,.36),(1,0)],color=[(0,(1,.97,1)),(1,VIO)],grid=(2,2),spin=(-300,300),seed=9))
    E.append(Emit("puff","smoke",HIT,4,tuple(FO+Vector((.2,-.6,3.))),box=(.6,.5,1.2),dir=(1,-.2,.2),spread=45,speed=(1.5,3.6),acc=(0,0,.3),drag=3.,life=(.4,.6),size=[(0,1.2),(.3,2.6),(1,3.2)],color=[(0,(.88,.82,.98)),(1,(.52,.46,.68))],a=[(0,0),(.08,.55),(.5,.35),(1,0)],grid=(4,4),flip="life",rot=(0,360),seed=19)); return P_,E
POKED=5
# ---------------------------------------------------------------- characters
GUARDP=dict(torso=(4,0,-16),head=(-4,0,10),armR=(-58,0,6),armL=(-88,0,-6),legR=(24,0,6),legL=(-26,0,-6)); CLAPP=dict(torso=(6,0,0),head=(6,0,0),armR=(-92,0,38),armL=(-92,0,-38),legR=(10,0,5),legL=(-12,0,-5)); DOLL=dict(armR=(0,58,0),armL=(0,-58,0),legR=(0,8,0),legL=(0,-8,0)); DOLL2=dict(armR=(0,66,0),armL=(0,-50,0),legR=(0,26,0),legL=(0,-4,0),head=(0,8,0),torso=(0,-6,0))
KICK=dict(torso=(-24,0,-10),head=(20,0,8),armR=(30,0,26),armL=(-40,0,-34),legR=(-84,0,4),legL=(28,0,-4)); BOW=dict(torso=(40,0,0),head=(10,0,0),armR=(-30,0,50),armL=(38,0,-20),legR=(-30,0,4),legL=(-36,0,-4))
LOOKA=lie(GUARDP,head=(0,0,50)); LOOKB=lie(GUARDP,head=(0,0,-50),torso=(2,0,14)); PUNCH=dict(torso=(16,0,34),head=(-10,0,-26),armR=(-94,0,4),armL=(30,0,-20),legR=(36,0,6),legL=(-44,0,-6)); HUH=dict(torso=(-8,0,20),head=(18,0,-16),armR=(-100,0,4),armL=(-30,0,-50),legR=(16,0,6),legL=(-18,0,-6)); COVER=dict(torso=(20,0,0),head=(24,0,0),armR=(-150,0,-28),armL=(-150,0,28),legR=(-10,0,6),legL=(-24,0,-6)); FLY=dict(torso=(44,0,0),head=(-20,0,0),armR=(-140,0,20),armL=(-140,0,-20),legR=(30,0,10),legL=(10,0,-10)); PRONE=dict(torso=(86,0,0),head=(-20,0,16),armR=(-140,0,30),armL=(-60,0,-40),legR=(2,0,8),legL=(-8,0,-8))
if __name__=="__main__":
    R=main3("paper_crowd",build,END,meshes,30)
    if R:
        s,cam,pl,a=R; hero=Actor("hero"); foe=Actor("foe"); hs,hy=slot(0,HIT-.06); hd=(FO-hs).normalized()
        def update(t,f):
            sh=[shake(t,HIT,.15,.26)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,.35,1.2)); look(cam,(-1.4+2.2*k+sx,-19.2+.6*k,7.0+1.6*k+sz),(-1.6+2.8*k+sx*.5,1.4,2.9-.2*k+sz*.5),30)
            if t<OPEN+.1: hero.pose(poses([(0,GUARDP),(CLAP,CLAPP,"out"),(OPEN,CLAPP),(OPEN+.1,DOLL,"out")],t),H0,math.radians(lerp(80,28,ramp(t,OPEN,OPEN+.1))))
            elif t<IN_:
                x=sm(ramp(t,WHIRL-.04,WHIRL+.36)); q,z=slot(0,t); z0=28.; z=z0+((z-z0+180)%360-180); hop=.55*abs(math.sin(t*11))*(t>OPEN+.3); hero.pose(DOLL if int(t*5.5)%2 else DOLL2,H0.lerp(q,x)+Vector((0,0,hop+1.2*math.sin(PI*x))),math.radians(lerp(z0,z,x)))
            else:
                q,z=slot(0,IN_); hero.pose(poses([(IN_,DOLL),(HIT,KICK,"in2"),(HIT+.22,KICK),(HIT+.46,GUARDP),(2.35,GUARDP),(2.62,BOW),(END,BOW)],t),q.lerp(FO-hd*2.0,ei(ramp(t,IN_,HIT)))+Vector((0,0,1.0*math.sin(PI*ramp(t,IN_+.02,HIT+.16)))),math.atan2(hd.y,hd.x)+PI/2)
            pk=slot(POKED,POKE)[0]-FO; ay=math.degrees(math.atan2(pk.y,pk.x))+90; f0=-92.
            if t<HIT: foe.pose(poses([(0,GUARDP),(.72,GUARDP),(.86,LOOKA),(1.02,LOOKB),(POKE-.10,GUARDP),(POKE+.01,PUNCH,"in2"),(POKE+.12,PUNCH),(POKE+.22,HUH),(IN_,HUH),(IN_+.08,COVER,"out"),(HIT,COVER)],t),FO,math.radians(f0+((ay-f0+180)%360-180)*sm(ramp(t,1.05,POKE-.02))))
            else: x=ramp(t,HIT,HIT+.42); fa=math.atan2(hd.y,hd.x); foe.pose(poses([(HIT,COVER),(HIT+.08,FLY,"out"),(HIT+.42,PRONE),(END,PRONE)],t),FO+hd*3.4*eo(x,2)+Vector((0,0,1.3*math.sin(PI*x))),fa+PI/2)
            pl.update(t,cam)
        run(s,update,a,FPS)
