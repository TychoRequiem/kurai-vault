"""Ninjutsu: Trade with the Bolt. Your bolt misses; you fold yourself into its place behind the enemy, and the bolt now flies from where you stood."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c2b import *
COB=(.06,.20,.92); SKY=(.30,.62,1.); PALE=(.86,.96,1.); DEEP=(.02,.05,.30); LEM=(1.,.86,.36)
THROW,PASS,SWAP,OPEN,GO,HIT,END=.30,.56,.80,1.02,1.40,1.58,2.7
A=Vector((-2.05,0,1.10)); B=Vector((2.55,0,1.15)); FX=.45      # A: where you stood, B: where the bolt was
def eight(s):
    """half of the figure of eight between A and B; s = 1 over then under, -1 under then over"""
    def f(u): p=A.lerp(B,u); w=math.sin(TAU*u); return p+Vector((0,-.42*s*w,.62*s*w*(1 if s*w>0 else .72)))
    return f
def meshes():
    M={}; M["comet"]=strip(1.,.5,cross=True,n=14,back=True)
    for n,s in(("eight_a",1),("eight_b",-1)):
        f=eight(s); M[n]=ribbon(lambda t,f=f:f(t) if s>0 else f(1-t),lambda t:(0,.05,.21),44,2,cells=(1,4))
    # folded packet: eight facets, each its own tone of paper; ears like a folded bolt
    P=[(0,0,1.),(.62,0,.05),(0,.42,.05),(-.62,0,.05),(0,-.42,.05),(0,0,-1.)]; g=Geo()
    for k,(i,j,l) in enumerate(((0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4))): c=(1,2,0,1,3,2,1,2)[k]; o=((c%2)*.5,.5-(c//2)*.5); g.add([P[i],P[j],P[l]],[(0,1,2)],[(o[0]+.45,o[1]+.02),(o[0]+.02,o[1]+.02),(o[0]+.02,o[1]+.45)])
    M["packet"]=g
    for q in range(4): g=Geo(); a=PI/2*q+PI/4; c,s=math.cos(a),math.sin(a); o=((q%2)*.5,.5-(q//2)*.5); g.add([(0,0,0),(-s*.55+c*.10,c*.55+s*.10,.42),(c*.16,s*.16,1.05)],[(0,1,2)],[(o[0]+.02,o[1]+.02),(o[0]+.46,o[1]+.02),(o[0]+.02,o[1]+.46)]); g.add([(0,0,0),(c*.16,s*.16,1.05),(s*.55+c*.10,-c*.55+s*.10,.42)],[(0,1,2)],[(o[0]+.02,o[1]+.02),(o[0]+.02,o[1]+.46),(o[0]+.46,o[1]+.02)]); M["leaf%d"%(q+1)]=g
    return M
def bolt(t):
    """head of the bolt and its direction"""
    if t<SWAP: x=ramp(t,THROW,SWAP-.06); return A.lerp(B,.10+.90*x**.92)+Vector((.10,-.10*math.sin(PI*x),.10*math.sin(PI*x)-.05)),1
    x=ramp(t,GO,HIT); return (A+Vector((.30-.16*bump(t,GO-.16,GO,.6),0,.04*math.sin(t*22)))).lerp(Vector((FX-.18,0,1.15)),ei(x,1.5)),1
def build():
    P_=[];E=[]
    def cm(t,k=1.): p,d=bolt(t); st=1.35 if t<SWAP else lerp(.70,1.6,ramp(t,GO,GO+.08)); return p,st*k
    ap=[(THROW-.10,0),(THROW-.02,1),(SWAP-.06,1),(SWAP,0),(OPEN-.02,0),(OPEN+.10,1),(HIT,1)]
    for n,k,w,c,aa in(("glow",1.,.62,COB,1.),("core",.62,.30,PALE,.95)):
        P_.append(Piece("bolt_"+n,"comet",THROW-.10,HIT+.01,pos=lambda t,k=k:tuple(cm(t)[0]+Vector((.10 if k<1 else .16,-.03 if k<1 else 0,0))),rot=lambda t:(t*200%360,0,0),scale=lambda t,k=k,w=w:(cm(t,k)[1],w*(.55+.45*ramp(t,THROW-.1,THROW)),w*(.55+.45*ramp(t,THROW-.1,THROW))),color=c,a=[(q,v*aa) for q,v in ap],cell=lambda t:int(t*24)%2,tex="flow",grid=(1,4)))
    # the trade: two ribbons cross
    for n,s in(("a",1),("b",-1)): P_.append(Piece("eight_"+n,"eight_"+n,SWAP,OPEN+.26,color=[(SWAP,PALE),(SWAP+.12,SKY if s>0 else COB),(OPEN+.2,COB if s>0 else DEEP)],a=[(SWAP,.2),(SWAP+.05,1),(OPEN,1),(OPEN+.26,0)],cell=lambda t:int(t*24)%2 if t<OPEN-.02 else 2 if t<OPEN+.12 else 3,tex="flow",grid=(1,4)))
    # both ends fold up into a packet of chakra paper and open again as four leaves
    for n,p in(("a",A),("b",B)):
        c=Vector((p.x,-.02,1.02)); fr=lambda t,c=c:Matrix.Translation(c)@Matrix.Rotation(math.radians(30+220*ei(ramp(t,SWAP-.10,OPEN),1.5)),4,"Z")
        P_.append(Piece("packet_"+n,"packet",SWAP-.08,OPEN+.02,parent=fr,scale=[(SWAP-.08,(1.7,1.7,1.25)),(SWAP+.02,(1.05,1.05,1.05),"out"),(SWAP+.12,(.62,.62,.78),"in2"),(OPEN-.04,(.80,.80,.95)),(OPEN+.02,(1.25,1.25,1.1),"out")],color=[(SWAP-.08,PALE),(SWAP+.03,SKY),(SWAP+.12,COB),(OPEN,PALE)],a=[(SWAP-.08,.25),(SWAP,1),(OPEN-.01,1),(OPEN+.02,0)],tex="fold"))
        for q in range(4):
            a_=PI/2*q+PI/4+math.radians(250); ax=Vector((-math.sin(a_),math.cos(a_),0))
            def lf(t,c=c,a_=a_,ax=ax,q=q): x=ramp(t,OPEN,OPEN+.30); return Matrix.Translation(c+Vector((math.cos(a_)*.18,math.sin(a_)*.18,-.98-.02*x)))@Matrix.Rotation(math.radians(4+88*eo(x,2)+4*math.sin(t*30+q)*(1-x)),4,ax)@Matrix.Rotation(math.radians(250),4,"Z")
            P_.append(Piece(f"leaf_{n}{q+1}","leaf%d"%(q+1),OPEN,OPEN+.50,parent=lf,scale=[(OPEN,(1.1,1.1,1.45)),(OPEN+.28,(1.15,1.15,1.0)),(OPEN+.50,(.7,.7,.35))],color=[(OPEN,PALE),(OPEN+.08,SKY),(OPEN+.4,COB)],a=[(OPEN+.25,.95),(OPEN+.50,0)],tex="fold"))
    # both blows at once
    cb=(PALE,SKY,COB); E.append(blow("blow_1",THROW,tuple(A+Vector((.45,-.3,.1))),.9,cb)); E.append(blow("blow_2",HIT,(FX-.25,-.50,1.15),1.9,cb)); E.append(blow("blow_3",HIT+.02,(FX+.42,-.45,1.25),1.2,(LEM,GOLD,AMB),rot=55))
    for i,(an,sx) in enumerate(((16,-1),(-24,-1),(150,1))):
        t0=HIT+.01*i; P_.append(Piece("burst%d"%(i+1),"comet",t0,t0+.44,pos=[(t0,(FX+.1*sx,-.18,1.18)),(t0+.44,(FX+sx*-1.0*math.cos(math.radians(an))*(-.9),-.18,1.18+.5*math.sin(math.radians(an if sx<0 else 180-an))),"out")],rot=(0,-an if sx<0 else -an,0),scale=[(t0,(.5,.3,.3)),(t0+.08,(1.35,.66,.66),"out"),(t0+.44,(1.7,.40,.40))],color=[(t0,PALE),(t0+.10,SKY),(t0+.35,COB)],a=[(t0+.25,1),(t0+.44,0)],cell=lambda t,t0=t0:int(t*24)%2 if t<t0+.14 else 2 if t<t0+.28 else 3,tex="flow",grid=(1,4)))
    E.append(bits("scraps_1",OPEN,7,tuple(A),box=(.6,.6,1.2),spread=70,speed=(.8,2.),size=.20,life=(.5,.8),cols=(PALE,COB),acc=(0,0,-2.4),drag=1.5)); E.append(bits("scraps_2",OPEN,7,tuple(B),box=(.6,.6,1.2),spread=70,speed=(.8,2.),size=.20,life=(.5,.8),cols=(PALE,COB),acc=(0,0,-2.4),drag=1.5,seed=8)); E.append(bits("scraps_3",HIT,9,(FX,-.1,1.2),box=(.3,.3,.5),spread=75,speed=(1.6,3.4),size=.22,life=(.5,.9),cols=(PALE,COB),acc=(0,0,-3.),drag=1.6,seed=10))
    E.append(dust("dust_1",OPEN+.02,6,(A.x,0,0),.35,speed=(1.6,2.4),size=1.0,life=(.5,.75))); E.append(dust("dust_2",HIT+.36,8,(FX+.2,0,0),.45,speed=(1.8,2.8),size=1.1,life=(.5,.8),seed=9)); return P_,E
WINDT=dict(root=(4,0,0),torso=(2,0,34),head=(-2,0,-30),armL=(-70,-8,-8),armR=(48,24,0),legL=(-30,-5,0),legR=(26,5,0))
THROWN=dict(root=(8,0,0),torso=(12,0,-26),head=(-10,0,22),armL=(28,-24,0),armR=(-96,0,20),legL=(-40,-5,0),legR=(34,5,0))
SIGN6=dict(root=(0,0,0),torso=(8,0,0),head=(6,0,0),armL=(-74,0,-40),armR=(-74,0,40),legL=(-10,-8,0),legR=(10,8,0))
DUCK=dict(root=(-26,0,16),torso=(-10,0,20),head=(14,0,-14),armL=(-70,-50,0),armR=(-40,44,0),legL=(-40,-10,0),legR=(4,10,0))
LOOKB=dict(root=(0,0,0),torso=(-4,0,-40),head=(-2,0,-62),armL=(-40,-34,0),armR=(-20,34,0),legL=(-16,-8,0),legR=(14,8,0))
FROZE=dict(root=(-6,0,0),torso=(-10,0,10),head=(-6,0,24),armL=(-70,-46,0),armR=(-60,46,0),legL=(-18,-9,0),legR=(14,9,0))
COIL=dict(root=(8,0,0),torso=(16,0,34),head=(-10,0,-30),armL=(-60,-10,0),armR=(40,30,0),legL=(-40,-8,0),legR=(28,8,0))
PALM=dict(root=(14,0,0),torso=(14,0,-30),head=(-14,0,26),armL=(30,-24,0),armR=(-98,0,28),legL=(-50,-8,0),legR=(38,8,0))
DOWN=dict(SQUASH6)
HERO=[(0,WINDT),(THROW-.06,WINDT),(THROW+.03,THROWN,"out"),(.52,THROWN),(SWAP-.12,SIGN6,"out"),(OPEN,SIGN6),(OPEN+.10,COIL,"out"),(HIT-.10,COIL),(HIT,PALM,"in2"),(2.05,PALM),(2.4,STAND)]
FOE=[(0,GUARD6),(.38,GUARD6),(.50,DUCK,"out"),(.70,DUCK),(SWAP+.02,LOOKB),(OPEN+.06,LOOKB),(OPEN+.20,FROZE,"out"),(HIT,FROZE),(HIT+.05,HURT6,"out"),(HIT+.22,HURT6),(HIT+.42,KNEE6),(END,KNEE6)]
if __name__=="__main__":
    R=main("trade_bolt",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero,foe=cast(); L,lo=lamp(s,"bolt",(.30,.55,1.)); L2,l2=lamp(s,"end",(.35,.6,1.))
        def update(t,f):
            sx,sz=many(t,(THROW,.02,.12),(OPEN,.02,.14),(HIT,.07,.34)); look(cam,(.75+sx,-8.0,1.9+sz),(.25+sx*.5,0,1.12+sz*.5),34)
            inside=SWAP+.0<=t<OPEN; hero.vis(not inside)
            if t<SWAP: hero.pose(poses(HERO,t),(A.x,0,0),math.radians(74))
            else: hero.pose(poses(HERO,t),(lerp(B.x-.15,FX+1.02,ei(ramp(t,HIT-.16,HIT),1.6)),0,0),math.radians(-74))
            x=ramp(t,HIT+.22,HIT+.42); foe.pose(poses(FOE,t),(FX+.0,.42*sm(ramp(t,.38,.50))-.42*sm(ramp(t,.86,1.1)),.16*4*ramp(t,HIT,HIT+.2)*(1-ramp(t,HIT,HIT+.2))),math.radians(-80)); foe.param(flash=.08*bump(t,HIT,HIT+.16,.2))
            p,_=bolt(t); on=THROW-.05<t<SWAP or OPEN<t<HIT; lo.location=tuple(p+Vector((0,-.7,.1))); L.energy=90*on+640*bump(t,HIT,HIT+.45,.15); l2.location=(B.x if t<OPEN+.2 else FX+.4,-.9,1.2); L2.energy=240*bump(t,SWAP-.05,OPEN+.4,.4)
            if t>=HIT: lo.location=(FX,-1.1,1.2)
            pl.update(t,cam)
        run(s,update,a,FPS)
