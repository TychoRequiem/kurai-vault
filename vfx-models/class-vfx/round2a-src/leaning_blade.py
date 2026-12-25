"""Kenjutsu: Leaning Blade. The sword goes into the paving, you hang on to it and swing round it with both feet; the ring of cut air stays until you pull the blade out."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from blade import *
PLANT,S0,S1,H1,H2,PULL,END=.27,.40,1.06,.56,.74,1.66,2.6; ZR=1.08; TURN=560.; A0=100.      # A0: where the feet start (degrees, 0 = +x, camera side = -90)
def ang(t): return A0-TURN*sm(ramp(t,S0,S1))**.92      # feet go clockwise seen from above
def lean(t):
    """the sword leans away from the feet, and quivers when it is let go"""
    if t<S0: return Vector((0,0,0))
    a=math.radians(ang(t)); k=.20*(sm(ramp(t,S0,S0+.1))-sm(ramp(t,S1-.05,S1+.05)))+.05*math.sin((t-S1)*TAU*9)*math.exp(-(t-S1)*6)*(t>S1); return Vector((-math.cos(a)*k,-math.sin(a)*k,0))
def meshes():
    M=sword_meshes({}); M["sweep"]=arc(1.80,-170,0,.24,tilt=20,n=40,wt=lambda t:.35+.65*t); M["gust"]=arc(1.45,-150,0,.42,tilt=8,n=30,wt=lambda t:.4+.6*t); M["crack"]=plane(1,1); return M
def build():
    P_=[];E=[]
    P_.append(Piece("crack","crack",PLANT,END,pos=(0,0,.012),scale=[(PLANT,(.7,.7,1)),(PLANT+.05,(1.9,1.8,1),"out")],color=[(PLANT,ICE),(PLANT+.3,(.10,.10,.12))],a=[(2.2,.9),(END,0)],tex="crack"))
    # what the feet do to the air: two layers that run with them
    rot=lambda o:(lambda t:(0,0,ang(t)+o))
    for n,o,z,k,c0,c1,aa in(("a",0,ZR-.02,1.,WHITE,ICE,.72),):
        P_.append(Piece("sweep_"+n,"sweep",S0+.05,S1+.30,pos=(0,0,z),rot=lambda t,o=o:(180,0,ang(min(t,S1+.02))+o-40*eo(ramp(t,S1,S1+.3))),scale=[(S0+.05,(.72,.72,.7)),(S0+.16,(k,k,1),"out"),(S1+.3,(k*1.10,k*1.10,.8))],color=[(S0,c0),(S1-.1,c0),(S1+.2,c1)],a=[(S0+.05,0),(S0+.12,aa),(S1,aa),(S1+.30,0)],cell=lambda t:int(t*22)%2 if t<S1 else 2 if t<S1+.14 else 3,tex="sweep",grid=(1,4)))
    P_.append(Piece("gust","gust",S0+.10,S1+.34,pos=(0,0,.16),rot=lambda t:(180,0,ang(min(t,S1+.02))+18-60*eo(ramp(t,S1,S1+.34))),scale=[(S0+.1,.8),(S1+.34,1.22,"out2")],color=[(S0,DUST),(S1+.3,DUST_D)],a=[(S0+.1,0),(S0+.2,.75),(S1,.75),(S1+.34,0)],cell=lambda t:int(t*18)%2 if t<S1 else 2 if t<S1+.14 else 3,tex="sweep",grid=(1,4)))
    # the cut that stays in the air: a closed ring, quiet, until the blade comes out
    E.append(blow("blow_1",PLANT,(0,-.15,.12),.9,(WHITE,ICE,STEEL))); E.append(blow("blow_2",H1,(1.62,-.35,1.12),1.35,(WHITE,ICE,STEEL))); E.append(blow("blow_3",H2,(-1.62,-.35,1.12),1.35,(WHITE,ICE,STEEL))); E.append(blow("blow_4",PULL,(0,-.2,.35),.8,(WHITE,ICE,STEEL),rot=60))
    E.append(dust("dust_1",PLANT,6,(0,0,0),.25,speed=(1.4,2.2),size=1.0,life=(.5,.75))); E.append(dust("dust_2",S0+.22,8,(0,0,0),1.2,speed=(2.2,3.4),size=1.0,life=(.5,.75)))
    E.append(bits("grit",PLANT,8,(0,0,.05),box=(.3,.3,.05),spread=40,speed=(1.8,3.6),size=.13,cols=((.45,.42,.38),(.30,.27,.24)))); E.append(Emit("glints","glint",PULL,6,(0,-.3,1.1),box=(.5,.3,1.2),spread=180,speed=(.1,.5),acc=(0,0,-.6),life=(.16,.36),size=[(0,.06),(.3,.34),(1,0)],color=WHITE,rot=(0,0),seed=4)); return P_,E
DRAW=dict(root=(6,0,0),torso=(-14,0,0),head=(16,0,0),armL=(-168,0,-22),armR=(-168,0,22),legL=(-30,-6,0),legR=(26,6,0))
STAB=dict(root=(16,0,0),torso=(40,0,0),head=(-20,0,0),armL=(-66,0,-34),armR=(-66,0,34),legL=(-44,-8,0),legR=(22,8,0))
FLAT=dict(root=(86,0,0),torso=(-6,0,0),head=(-34,0,0),armL=(-168,0,-20),armR=(-168,0,20),legL=(-10,-5,0),legR=(14,5,0))
LAND6=dict(root=(18,0,0),torso=(28,0,-10),head=(-26,0,6),armL=(-48,-34,0),armR=(-40,26,0),legL=(-56,-10,0),legR=(26,10,0))
HOLD6=dict(root=(4,0,0),torso=(6,0,-20),head=(-4,0,16),armL=(20,-12,0),armR=(-72,0,14),legL=(-14,-6,0),legR=(12,6,0))
RAISE=dict(root=(-4,0,0),torso=(-6,0,-12),head=(4,0,10),armL=(18,-14,0),armR=(-136,24,0),legL=(-10,-6,0),legR=(12,6,0))
HERO=[(0,DRAW),(.20,DRAW),(PLANT,STAB,"in2"),(.36,STAB),(S0+.10,FLAT,"out"),(S1-.04,FLAT),(S1+.12,LAND6,"out"),(1.34,LAND6),(1.52,HOLD6),(PULL-.04,HOLD6),(PULL+.14,RAISE,"out"),(END,RAISE)]
if __name__=="__main__":
    R=main("leaning_blade",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero,foe=cast(); foe2=R6("foe2"); sw=Sword(pl); L,lo=lamp(s,"ring",(.55,.75,1.)); lo.location=(0,-1.2,1.3); down=Vector((0,0,-1))
        def grip(t): return Vector((0,0,.98))+lean(t)
        def foes(fig,t,th,side):
            """rushes in, is kicked over, stays down"""
            if t<th: x=lerp(3.7,1.90,sm(ramp(t,.0,th-.02))); fig.pose(poses([(0,RUN6),(.14,mirror(RUN6)),(.28,RUN6),(.42,mirror(RUN6)),(th-.05,GUARD6),(th,GUARD6)],t),(side*x,.0,0),math.radians(-80*side)); return
            x=ramp(t,th,th+.42); fig.pose(poses([(th,GUARD6),(th+.07,HURT6,"out"),(th+.30,SUPINE6),(END,SUPINE6)],t),(side*(1.90+1.25*eo(x,1.8)),-.15*x,-.54*sm(ramp(t,th+.04,th+.36))+.55*4*x*(1-x)*.8),math.radians(-80*side),ground=False)
        def update(t,f):
            sx,sz=many(t,(PLANT,.03,.18),(H1,.04,.2),(H2,.04,.2),(PULL,.015,.12)); k=sm(ramp(t,1.0,1.7))
            look(cam,(.7-.4*k+sx,-8.0+.5*k,2.35+sz),(0+sx*.5,0,1.02+sz*.5),34)
            for g,th,sd in((foe,H1,1),(foe2,H2,-1)): foes(g,t,th,sd); g.param(flash=.10*bump(t,th,th+.14,.2))
            pose=poses(HERO,t)
            if S0<=t<S1+.04:
                b=math.radians(ang(t)); hang(hero,pose,grip(t)+Vector((math.cos(b)*.06,math.sin(b)*.06,.06)),b+PI/2+PI); hang(hero,pose,grip(t)+Vector((0,0,.05)),b-PI/2)
            else:
                e=math.radians(ang(S1)); q=Vector((math.cos(e)*.78,math.sin(e)*.78,0)); p=lerp(0,1,ramp(t,S1+.04,S1+.14)); near=Vector((0,.62,0)) if t<S0 else q; yaw=0. if t<S0 else e-PI/2; hero.pose(pose,(near.x,near.y,.55*(1-p)*(t>S1)),yaw+(math.radians(-8) if t<S0 else 0))
            tip=.42
            if t<PLANT-.0: h=(hero.fist["L"]+hero.fist["R"])/2; x=ramp(t,.20,PLANT); M=along(h+Vector((0,0,.0)),(0,-.35*(1-x),-1),90)
            elif t<PULL: g=grip(t); base=Vector((0,0,-.02)); M=along(g-Vector((0,0,.12))*0+(g-base).normalized()*0,(base-g),90)
            else: M=in_hand(hero,"R",up=lerp(-60,30,eo(ramp(t,PULL,PULL+.16))))
            sw.put(M@Matrix.Translation((.05,0,0))); sw.case(hero.M["torso"]@Matrix.Translation((.42,-.10,.05))@Matrix.Rotation(math.radians(62),4,"X")@Matrix.Rotation(math.radians(90),4,"Z")@Matrix.Rotation(math.radians(0),4,"X"))
            L.energy=180*bump(t,PLANT,PLANT+.3,.2)+240*bump(t,H1,H2+.3,.2)+200*bump(t,PULL,PULL+.3,.2); pl.update(t,cam)
        run(s,update,a,FPS)
