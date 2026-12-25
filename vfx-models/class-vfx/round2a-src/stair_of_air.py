"""Taijutsu: Stair of Air. Three kicks press street dust and air into blocks you run up; the last one comes down on the enemy with you on it."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c2b import *
SAND=(.60,.42,.25); SAND_H=(1.,.56,.20); SAND_D=(.36,.25,.15)
K1,K2,K3,JUMP,DROP,HIT,LAND,END=.20,.48,.76,1.06,1.42,1.47,1.55,2.6; TH=.36
ST=[(-1.10,.62,K1,.60),(.12,1.36,K2,.90),(1.45,2.44,K3,DROP)]      # x, top, kick, leave
def pieces_of(k):
    r=random.Random(20+k); a,b=((.60,.62),(.60,.62),(.78,.70))[k]; cuts=(0.,) if k<2 else (-.28,.25); L=[[(-a,-b),(-a-.05,-b*.3),(-a-.02,b*.4),(-a,b)]]
    for x in cuts: L.append([(x+r.uniform(-.12,.12),y*b) for y in(-1,-.35,.35,1)])
    L.append([(a,-b),(a+.05,-b*.35),(a+.02,b*.3),(a,b)]); return [p[::-1]+q for p,q in zip(L[:-1],L[1:])]
def meshes():
    M={}
    for k in range(3):
        for i,p in enumerate(pieces_of(k)): M["step%d%s"%(k+1,"abc"[i])]=extrude(p,-TH,0,.06,.09,uvs=.62,jit=.035,seed=k*5+i)
    M["swish"]=arc(1.05,-70,38,.26,plane="xz",wt=lambda t:.35+.65*math.sin(PI*min(1,t*.8+.1))); M["fall"]=strip(3.0,.42); M["crack"]=plane(1,1); return M
def stepM(k,i):
    x0,top,tk,tl=ST[k]; ps=pieces_of(k)[i]; cx=sum(p[0] for p in ps)/len(ps); n=len(pieces_of(k)); sg=(i/(n-1)-.5)*2; r=random.Random(k*7+i); w=(r.uniform(-50,50),sg*(170 if k<2 else 0),r.uniform(-30,30))
    def M(t):
        if k==2 and t>=DROP:
            z=lerp(top,TH+.02,ei(ramp(t,DROP,LAND),1.5)); x=t-LAND
            if x>0: d=.26+.05*i; q=cl(x/d); h=(.26,.14,.30)[i]; z=TH+.02+4*h*q*(1-q)-(.08,.02,.10)[i]*q-.50*ei(ramp(t,2.12+.05*i,END-.05),2); an=(-15,5,18)[i]*eo(q,2); return Matrix.Translation((x0+cx+sg*.30*eo(q,2),0,z))@Euler((math.radians((6,-9,-5)[i]*eo(q,2)),math.radians(an),0)).to_matrix().to_4x4()@Matrix.Translation((-cx,0,0))
            return Matrix.Translation((x0,0,z))
        z=top-(.08*bump(t,tl-.22,tl,.4) if k<2 else .08*bump(t,.94,1.06,.4))
        if t>tl and k<2: x=t-tl; z-=5.2*x*x; return Matrix.Translation((x0+cx+sg*.5*x,0,max(z,-.4)))@Euler([math.radians(a*x*1.6) for a in w]).to_matrix().to_4x4()@Matrix.Translation((-cx,0,0))
        return Matrix.Translation((x0,0,z))
    return M
def build():
    P_=[];E=[]
    for k,(x0,top,tk,tl) in enumerate(ST):
        te=tl+.40 if k<2 else END
        for i in range(len(pieces_of(k))):
            col=[(tk,SAND_H),(tk+.08,SAND_H),(tk+.30,SAND),(tl,SAND)]+([(tl+.3,SAND_D)] if k<2 else [(2.1,SAND),(END,SAND_D)])
            P_.append(Piece("step%d%s"%(k+1,"abc"[i]),"step%d%s"%(k+1,"abc"[i]),tk+.03,te,parent=stepM(k,i),scale=[(tk+.03,(.62,.66,2.5)),(tk+.11,(1.06,1.06,.76),"out"),(tk+.19,(1,1,1)),(te-.14,(1,1,1)),(te,(.35,.35,.35) if k<2 else (1,1,1))],color=col,tex="press"))
        P_.append(Piece("swish%d"%(k+1),"swish",tk-.05,tk+.22,pos=(x0-1.02,-.30,top-.55),rot=[(tk-.05,(0,46,0)),(tk+.05,(0,0,0),"out"),(tk+.22,(0,-10,0))],color=[(tk,(1.,.78,.48)),(tk+.22,DUST)],a=[(tk+.06,.95),(tk+.22,.1)],cell=er(tk+.05,tk+.22,4),tex="sweep",grid=(1,4)))
        E.append(blow("blow_%d"%(k+1),tk+.01,(x0-.62,-.45,top-.16),.95)); E.append(plume("dust_%d"%(k+1),tk+.04,5,(x0,0,top-TH*.6),box=(1.1,1.3,.1),spread=88,speed=(1.,2.6),size=.95,life=(.42,.65),seed=3+k))
        if k<2: E.append(plume("dust_%d"%(k+4),tl+.03,5,(x0,0,top-.25),box=(1.,1.1,.3),dir=(0,0,-1),spread=50,speed=(.4,1.4),size=1.05,life=(.5,.75),seed=9+k,acc=(0,0,-1.2)))
    for i,(dx,y,k) in enumerate(((-.55,.30,1.),(.52,.55,1.15))):
        P_.append(Piece("fall%d"%(i+1),"fall",DROP+.02,DROP+.46,pos=[(DROP+.02,(1.45+dx,y,3.1)),(LAND,(1.45+dx,y,1.9),"out"),(DROP+.46,(1.45+dx,y,1.75))],rot=(0,90,0 if i else 180),scale=[(DROP+.02,(.3,1,1)),(LAND,(k,1,1.),"out"),(DROP+.46,(k*.9,1,.7))],color=[(DROP,(1.,.78,.48)),(DROP+.4,DUST)],a=[(LAND+.05,.9),(DROP+.46,0)],cell=er(LAND,DROP+.46,4),tex="sweep",grid=(1,4)))
    P_.append(Piece("crack","crack",LAND,END,pos=(1.45,0,.012),scale=[(LAND,(1.6,1.6,1)),(LAND+.06,(3.6,3.3,1),"out"),(END,(3.6,3.3,1))],color=[(LAND,AMB),(LAND+.35,(.30,.10,.04)),(LAND+.7,(.10,.08,.07))],a=[(2.2,.9),(END,0)],tex="crack"))
    E.append(blow("blow_4",LAND,(1.45,-.75,.35),2.0)); E.append(dust("big",LAND,11,(1.45,0,0),.80,speed=(3.8,5.4),size=1.75)); E.append(bits("bits",LAND,16,(1.45,0,.25),box=(1.6,1.3,.1),spread=48,speed=(2.6,5.4),size=.24))
    return P_,E
HERO=[(0,RUN6),(.09,mirror(RUN6)),(K1,KICK6,"out"),(.28,KICK6),(.40,STEP6),(K2,mirror(KICK6),"out"),(.56,mirror(KICK6)),(.68,mirror(STEP6)),(K3,KICK6,"out"),(.84,KICK6),(.98,CROUCH6,"out"),(JUMP,CROUCH6),(1.20,AXE6,"out"),(1.34,AXE6),(DROP,STAMP6,"in2"),(2.05,STAMP6),(2.4,STAND)]
HP=path([(0,(-3.3,0,0)),(K1,(-2.18,0,0)),(.26,(-2.10,0,0)),(.42,(-1.22,0,.62),.12),(.54,(-.95,0,.62)),(.70,(-.05,0,1.36),.12),(.82,(.20,0,1.36)),(.97,(1.34,0,2.44),.16),(JUMP,(1.45,0,2.40)),(1.26,(1.45,0,3.50),0,"out2"),(DROP,(1.45,0,2.44),0,"in2")])
FOE=[(0,GUARD6),(.60,GUARD6),(.90,LOOKUP6),(1.22,LOOKUP6),(1.36,COVER6,"out"),(HIT,COVER6),(LAND,SQUASH6,"in2"),(LAND+.04,SQUASH6),(LAND+.26,PRONE6,"out"),(END,PRONE6)]
if __name__=="__main__":
    R=main("stair_of_air",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero,foe=cast(); M3=stepM(2,1); L,lo=lamp(s,"slam",(1.,.52,.16)); lo.location=(1.45,-1.2,.5)
        def update(t,f):
            sx,sz=many(t,(K1,.02,.12),(K2,.02,.12),(K3,.025,.14),(LAND,.08,.36)); up=sm(ramp(t,.35,1.0))*(1-sm(ramp(t,DROP,LAND+.25)))
            look(cam,(1.1+.5*t+sx,-9.4,2.0+.5*up+sz),(.05+.15*t+sx*.5,0,1.30+.62*up+sz*.5),34)
            p=HP(t) if t<DROP else (1.45,0,M3(min(t,2.10)).translation.z-.38*sm(ramp(t,2.10,2.45))); hero.pose(poses(HERO,t),p,math.radians(74))
            if t<LAND+.04: foe.pose(poses(FOE,t),(1.66,.0,0),math.radians(-76))
            else: x=ramp(t,LAND+.04,LAND+.30); foe.pose(poses(FOE,t),(1.7+1.35*eo(x,2),-.25*x,lerp(-.10,-.54,x)+.25*4*x*(1-x)),math.radians(-76+160*eo(x,2)),ground=False)
            L.energy=420*bump(t,LAND,LAND+.4,.2); pl.update(t,cam)
        run(s,update,a,FPS)
