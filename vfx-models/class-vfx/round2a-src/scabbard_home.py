"""Kenjutsu: Scabbard Home. You plant the scabbard and fight on without it; the sword then flies home into it and takes you along. Everything on that line is cut."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from blade import *
PLANT,D0,D1,LINE,PULL,CUT,CLICK,END=.20,.32,.62,.74,1.20,1.26,1.36,2.7
CD=Vector((-math.cos(math.radians(38)),0,-math.sin(math.radians(38)))); MOUTH=Vector((-2.15,0,.92)); HAND=Vector((2.05,0,1.18)); LV=MOUTH-HAND; LEN=LV.length; MID=(MOUTH+HAND)/2; TILT=math.degrees(math.atan2(LV.z,-LV.x))
def meshes():
    M=sword_meshes({}); M["line"]=strip(1.,.5,cross=True,n=6); M["wound"]=strip(1.,.5,n=22,bow=.03); M["scar"]=plane(1,1); M["crack"]=M["scar"]; M["sweep"]=strip(1.,.5,n=10); return M
def build():
    P_=[];E=[]; ry=(0,TILT,0)
    # the taut line between hilt and mouth
    P_.append(Piece("line","line",LINE,CLICK+.03,pos=lambda t:tuple(HAND.lerp(MOUTH,.5*eo(ramp(t,LINE,LINE+.12)))) if t<PULL else tuple(MID),rot=ry,scale=lambda t:(LEN*max(.02,eo(ramp(t,LINE,LINE+.12))),)+((.17+.06*bump(t,LINE+.1,LINE+.3,.3)+.12*ei(ramp(t,PULL-.12,PULL),2),)*2),color=[(LINE,WHITE),(LINE+.2,ICE),(PULL-.05,ICE),(PULL,WHITE)],a=[(LINE,1),(LINE+.25,.80),(PULL-.1,.80),(PULL,1)],cell=lambda t:0 if LINE+.30<t<PULL-.10 else int(t*30)%2,tex="beam",grid=(1,4)))
    # the way home: driven air behind the body, then the cut opens
    P_.append(Piece("rush","sweep",PULL+.02,CLICK+.26,pos=lambda t:tuple(HAND.lerp(MOUTH,.12+.44*ramp(t,PULL,CLICK))+Vector((0,-.10,.18))),rot=(0,TILT,180),scale=lambda t:(LEN*(.35+.65*ramp(t,PULL,CLICK)),1,.62*(1-.5*ramp(t,CLICK,CLICK+.26))),color=[(PULL,WHITE),(CLICK+.2,ICE)],a=[(PULL,.9),(CLICK+.05,.8),(CLICK+.26,0)],cell=lambda t:0 if t<CLICK else er(CLICK,CLICK+.26,4)(t),tex="sweep",grid=(1,4)))
    P_.append(Piece("wound","wound",CLICK,CLICK+.62,pos=tuple(MID+Vector((0,-.06,0))),rot=ry,scale=[(CLICK,(LEN*.98,1,.16)),(CLICK+.06,(LEN*1.05,1,.62),"out"),(CLICK+.30,(LEN*1.06,1,.52)),(CLICK+.62,(LEN*1.07,1,.10),"in2")],color=[(CLICK,WHITE),(CLICK+.12,ICE),(CLICK+.5,(.40,.58,.92))],a=[(CLICK+.45,1),(CLICK+.62,0)],cell=lambda t:2 if t<CLICK+.34 else 3,tex="beam",grid=(1,4)))
    P_.append(Piece("scar","scar",CUT,END,pos=(MID.x,0,.012),scale=[(CUT,(LEN*.4,.8,1)),(CLICK+.02,(LEN*.98,1.25,1),"out")],color=[(CUT,WHITE),(CLICK+.35,(.55,.50,.44))],a=[(2.3,.95),(END,0)],tex="scar"))
    P_.append(Piece("crack","crack",PLANT,END,pos=(MOUTH.x+CD.x*1.42,0,.014),scale=[(PLANT,(.5,.5,1)),(PLANT+.05,(1.25,1.15,1),"out")],color=[(PLANT,ICE),(PLANT+.25,(.12,.12,.13))],a=[(2.3,.9),(END,0)],tex="crack"))
    cb=(WHITE,ICE,STEEL); E.append(blow("blow_1",PLANT,(MOUTH.x-1.05,-.2,.12),.6,cb)); E.append(blow("blow_2",CUT,(.15,-.55,1.10),1.5,cb)); E.append(blow("blow_3",CLICK,tuple(MOUTH+Vector((0,-.25,0))),1.25,cb,rot=50))
    E.append(plume("dust_1",PLANT,4,(MOUTH.x-1.08,0,.1),box=(.2,.2,0),spread=80,speed=(.8,1.8),size=.8,life=(.35,.55))); E.append(plume("dust_2",D1-.10,5,(2.0,0,.12),box=(.7,.5,0),dir=(.7,0,.5),spread=40,speed=(1.2,2.6),size=1.0,life=(.45,.7),seed=8))
    E.append(plume("dust_3",CLICK-.02,11,(MID.x,0,.12),box=(LEN*.92,.15,0),spread=50,speed=(.9,2.2),size=1.15,life=(.6,.95),seed=12))
    E.append(Emit("glints","glint",CLICK+.02,7,tuple(MID+Vector((0,-.3,.1))),box=(LEN*.9,.3,.5),spread=180,speed=(.1,.6),acc=(0,0,-.5),life=(.16,.40),size=[(0,.06),(.3,.34),(1,0)],color=WHITE,rot=(0,0),seed=4)); return P_,E
PL0=dict(root=(4,0,0),torso=(4,0,18),head=(4,0,-14),armL=(-120,-10,0),armR=(-20,16,0),legL=(-20,-6,0),legR=(18,6,0))
PL1=dict(root=(18,0,0),torso=(30,0,-12),head=(-18,0,10),armL=(-58,-6,0),armR=(26,22,0),legL=(-46,-8,0),legR=(22,8,0))
DASH=dict(root=(34,0,0),torso=(14,0,16),head=(-38,0,-12),armL=(52,-22,0),armR=(58,20,0),legL=(-58,-3,0),legR=(46,3,0))
SKID=dict(root=(-10,0,0),torso=(22,0,-22),head=(-10,0,16),armL=(-40,-34,0),armR=(-60,18,0),legL=(-52,-12,0),legR=(30,12,0))
AIM=dict(root=(6,0,0),torso=(8,0,24),head=(-8,0,-20),armL=(-46,-20,0),armR=(-90,0,-16),legL=(-38,-10,0),legR=(30,10,0))
AIMB=dict(AIM,root=(-8,0,0),torso=(2,0,30),legL=(-46,-10,0))
PULLED=dict(root=(80,0,0),torso=(4,0,0),head=(-52,0,0),armL=(30,-24,0),armR=(-166,4,0),legL=(10,-7,0),legR=(-6,7,0))
HOME=dict(root=(16,0,0),torso=(34,0,-20),head=(-10,0,14),armL=(40,-30,0),armR=(-78,0,16),legL=(-62,-12,0),legR=(48,10,0))
TURN=dict(GUARD6,torso=(4,0,-50),head=(-4,0,-50),armL=(-50,-30,0),armR=(-30,30,0))
DODGE=dict(root=(-10,0,0),torso=(-8,0,20),head=(0,0,-10),armL=(-90,-24,0),armR=(-70,24,0),legL=(-26,-6,0),legR=(16,6,0))
HERO=[(0,PL0),(.12,PL0),(PLANT,PL1,"in2"),(D0-.04,PL1),(D0+.06,DASH,"out"),(D1-.08,DASH),(D1+.04,SKID,"out"),(LINE+.08,AIM),(PULL-.10,AIMB),(PULL+.03,PULLED,"out"),(CLICK-.02,PULLED),(CLICK+.05,HOME,"out"),(END,HOME)]
FOE=[(0,GUARD6),(.36,GUARD6),(.46,DODGE,"out"),(.62,DODGE),(.95,TURN),(CUT,TURN),(CUT+.06,HURT6,"out"),(CUT+.34,HURT6),(CUT+.66,KNEE6),(1.98,KNEE6),(2.25,PRONE6,"in2"),(END,PRONE6)]
if __name__=="__main__":
    R=main("scabbard_home",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero,foe=cast(); sw=Sword(pl); L,lo=lamp(s,"line",(.55,.75,1.)); lo.location=(0,-1.1,1.1)
        def update(t,f):
            sx,sz=many(t,(PLANT,.02,.14),(CUT,.02,.1),(CLICK,.06,.34)); k=sm(ramp(t,LINE,PULL))
            look(cam,(.5+sx,-8.3+.5*k,1.85+sz),(-.05+sx*.5,0,1.05+sz*.5),34)
            x=-1.35+.0*t if t<D0 else lerp(-1.35,2.45,sm(ramp(t,D0,D1+.04))); pose=poses(HERO,t); swing=.95*math.sin(PI*ramp(t,D0,D1))
            if t<LINE-.04: yw=lerp(74,74-180,sm(ramp(t,D1-.06,LINE-.04))) if t>D1-.06 else (-74 if t<PLANT+.06 else lerp(-74,82,sm(ramp(t,PLANT+.06,D0+.02)))); hero.pose(pose,(x,-swing*.85,0),math.radians(yw))
            elif t<PULL: hero.pose(pose,(2.45+.10*ramp(t,PULL-.1,PULL),0,0),math.radians(-74))
            else:
                g=HAND.lerp(MOUTH,ei(ramp(t,PULL,CLICK),1.6))
                if t<CLICK: hang(hero,pose,tuple(g+Vector((.28,-.05,.02))),math.radians(-90),both=False)
                else: hero.pose(pose,(-1.42,-.34,0),math.radians(-78))
            fx=.15; foe.pose(poses(FOE,t),(fx+.12*sm(ramp(t,.38,.5)),.22*sm(ramp(t,.38,.5))-.22*sm(ramp(t,.9,1.1)),-.54*sm(ramp(t,1.98,2.25))),math.radians(-80),ground=t<1.98); foe.param(flash=.10*bump(t,CUT,CUT+.16,.2))
            # scabbard: in the left hand, planted, stays
            cm=along(MOUTH,CD,90)
            if t<PLANT: h=hero.fist["L"]; q=ei(ramp(t,.12,PLANT),2); cm=along(h.lerp(MOUTH,q)+Vector((0,0,.10*(1-q))),(-.5,0,-1),90)
            sw.case(cm)
            if t<LINE: M=in_hand(hero,"R",up=10)
            elif t<PULL: M=along(hero.fist["R"],LV,90)
            elif t<CLICK: M=along(HAND.lerp(MOUTH,ei(ramp(t,PULL,CLICK),1.6)),LV,90)
            else: M=along(MOUTH-CD*.02,CD,90)
            sw.put(M,blade=t<CLICK); L.energy=60*ramp(t,LINE,LINE+.1)*(t<CLICK)+520*bump(t,CLICK,CLICK+.5,.15); pl.update(t,cam)
        run(s,update,a,FPS)
