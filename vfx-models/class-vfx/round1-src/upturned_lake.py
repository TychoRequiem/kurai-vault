"""Genjutsu: Upturned Lake. Still water above the enemy's head, the caster hangs in it upside down; the real one stands right under his reflection."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rkit import *
W=(1.5,1.5,1.5); LILAC=(.66,.50,1.10); VIO=(.27,.12,.80); NIGHT=(.020,.010,.060); LAKE=(.74,.58,1.0)
SINK,SPREAD,HANG,HIT,FALL,END=.30,.52,.80,1.72,1.92,3.0
ZL=3.88; RX,RY=1.22,.22; LX=.95      # the reflection and the real caster share RX,RY
def meshes():
    M={"lake":plane(2,2),"ring":plane(2,2)}
    M["rim"]=ribbon(lambda t:(math.cos(-.6+5.5*t),math.sin(-.6+5.5*t),.0),lambda t:(math.cos(-.6+5.5*t)*(.015+.11*math.sin(PI*min(1,t*.96+.02))),math.sin(-.6+5.5*t)*(.015+.11*math.sin(PI*min(1,t*.96+.02))),.05),48,2,cells=(1,8))
    M["fall"]=ribbon(lambda t:(.05*math.sin(t*3.1),0,.5-1.0*t),lambda t:(.5*math.sin(PI*min(1,t*.93+.03))**1.1,0,.10*math.sin(PI*t)),24,2,cells=(1,8))
    g=Geo(cells=(1,4)); n=28; P=[[(math.cos(TAU*i/n)*(1+.05*k),math.sin(TAU*i/n)*(1+.05*k),-1+k) for i in range(n+1)] for k in range(2)]; g.add(*grid(P,[[(i/n*3,k) for i in range(n+1)] for k in range(2)])); M["curtain"]=g
    g=Geo(cells=(1,8));
    return M
def build():
    P_=[];E=[]
    def ring(n,t0,t1,p,s0,s1,cols,a=1.,down=False): P_.append(Piece(n,"ring",t0,t1,pos=p,rot=(180 if down else 0,0,0),scale=[(t0,s0),(t1,s1,"out2")],color=[(t0+x,c) for x,c in cols],a=[(t0,a),(t0+(t1-t0)*.45,a),(t1,0)],tex="ripple"))
    C1=[(0,W),(.08,LILAC),(.3,VIO)]
    # the caster sinks into his own shadow
    ring("sink1",SINK-.06,SINK+.62,(-1.95,0,.02),.12,1.02,C1); ring("sink2",SINK+.12,SINK+.70,(-1.95,0,.024),.08,.60,C1)
    # the lake opens overhead: a white stroke runs round the rim, then it lies dead still
    sc=lambda t:1.62*(eo(ramp(t,SPREAD,SPREAD+.30),2.6) if t<FALL else 1-.35*ei(ramp(t,FALL,FALL+.34),2))
    P_.append(Piece("lake","lake",SPREAD,FALL+.34,pos=lambda t:(LX,.10,ZL-.10*math.sin((t-SPREAD)*2.2)*.3-.5*ei(ramp(t,FALL,FALL+.34),2)),rot=lambda t:(180,0,14*(t-SPREAD)),scale=lambda t:(sc(t),sc(t),1),color=[(SPREAD,W),(SPREAD+.10,LAKE),(HIT,LAKE),(HIT+.02,W),(HIT+.12,LAKE)],a=[(FALL+.05,1),(FALL+.34,0)],tex="lake"))
    stroke(P_,"rim","rim",SPREAD+.02,SPREAD+.62,[(0,W),(.08,W),(.15,LILAC),(.26,VIO),(.38,NIGHT)],SPREAD+.26,pos=(LX,.10,ZL-.03),rot=[(SPREAD,(0,0,150)),(SPREAD+.62,(0,0,330),"out")],scale=lambda t:(1.03*max(.05,sc(t)),1.03*max(.05,sc(t)),1.),edge=(W,LILAC),lift=.0)
    # quiet: rings go out from the soles of the reflection, single drops fall the wrong way, up
    for i,t0 in enumerate((HANG,1.12,1.44)): ring("still%d"%(i+1),t0,t0+.62,(RX,RY,ZL-.05-.004*i),.10,.80,[(0,W),(.1,LILAC),(.4,VIO)],.9,True)
    for i,t0 in enumerate((.86,1.10,1.34)): E.append(Emit("up%d"%(i+1),"drop",t0,4,(LX-.1,-.05,.25),box=(1.9,1.0,.1),dir=(0,0,1),spread=3,speed=(1.5,2.6),acc=(0,0,3.2),life=(.62,.85),size=[(0,.0),(.12,.12),(.85,.10),(1,0)],color=[(0,LILAC),(1,(1.2,1.1,1.5))],orient="vel",rot=(180,180),seed=20+i))
    # the blow falls out of the water: one long stroke straight down, a thin one beside it
    fx=.66
    for n,x,l,w,dl,b in (("blow",fx+.10,3.5,.95,0,1),("blow_thin",fx+.62,2.6,.26,.03,-1),("blow_far",fx-.40,1.9,.15,.05,-1)):
        t0=HIT+dl; stroke(P_,n,"fall",t0,t0+.50,[(0,W),(.07,W),(.13,LILAC),(.22,VIO),(.32,NIGHT)],t0+.17,pos=[(t0,(x,-.16,ZL-.10-l*.18)),(t0+.06,(x,-.16,ZL-.15-l*.5),"out"),(t0+.50,(x,-.16,ZL-.35-l*.5))],rot=(0,5*b,0),scale=[(t0,(w*.5,1,l*.35)),(t0+.06,(w,1,l),"out"),(t0+.5,(w*.8,1,l*1.05))],edge=(W,LILAC))
    ring("hit1",HIT+.05,HIT+.62,(fx,0,.03),.25,1.75,[(0,W),(.1,W),(.2,LILAC),(.4,VIO)]); ring("hit2",HIT+.13,HIT+.72,(fx,0,.034),.15,1.10,C1); ring("hit_up",HIT,HIT+.50,(fx+.1,.0,ZL-.07),.15,1.35,C1,1.,True)
    ring("rise",HIT+.08,HIT+.72,(RX,RY,.026),.10,.80,C1)
    # the lake lets go: a curtain of strands drops, last drops ring on the ground
    P_.append(Piece("curtain","curtain",FALL,FALL+.62,pos=lambda t:(LX,.10,ZL-.30-3.9*(t-FALL)**2*1.45-.5*(t-FALL)),rot=lambda t:(0,0,20*(t-FALL)),scale=lambda t:(1.50,1.50,.45+1.5*eo(ramp(t,FALL,FALL+.3),2)),color=[(FALL,W),(FALL+.08,LILAC),(FALL+.30,VIO),(FALL+.55,NIGHT)],cell=er(FALL+.20,FALL+.62,4),tex="curtain",grid=(1,4)))
    P_.append(Piece("curtain_in","curtain",FALL+.05,FALL+.62,pos=lambda t:(LX,.10,ZL-.35-3.9*(t-FALL-.05)**2*1.5-.4*(t-FALL)),rot=lambda t:(0,0,70-20*(t-FALL)),scale=lambda t:(.92,.92,.40+1.25*eo(ramp(t,FALL,FALL+.3),2)),color=[(FALL+.05,W),(FALL+.13,LILAC),(FALL+.33,VIO),(FALL+.55,NIGHT)],cell=er(FALL+.24,FALL+.62,4),tex="curtain",grid=(1,4)))
    E.append(Emit("rain","drop",FALL+.10,22,(LX,.10,3.1),box=(2.9,2.6,.6),dir=(0,0,-1),spread=4,speed=(1.,2.4),acc=(0,0,-9.8),life=(.50,.62),size=[(0,.05),(.2,.16),(.95,.12),(1,0)],color=[(0,(1.2,1.1,1.5)),(.3,LILAC),(1,VIO)],orient="vel",rot=(180,180),seed=31))
    r=random.Random(6)
    for i in range(6): a=r.uniform(0,TAU); q=r.uniform(.5,1.55); t0=FALL+.50+.05*i; ring("drip%d"%(i+1),t0,t0+.42,(LX+q*math.cos(a),.10+q*math.sin(a),.02),.04,r.uniform(.22,.40),[(0,W),(.1,LILAC),(.3,VIO)])
    return P_,E
# ---------------------------------------------------------------- mannequins
CALM=dict(pelvis=(0,0,0),chest=(3,0,0),head=(6,0,0),uparmL=(6,-6,0),loarmL=(-14,0,0),uparmR=(6,6,0),loarmR=(-14,0,0),thighL=(-6,0,-4),shinL=(8,0,0),footL=(-2,0,0),thighR=(4,0,4),shinR=(8,0,0),footR=(-12,0,0))
SIGN=dict(pelvis=(4,0,0),chest=(6,0,0),head=(8,0,0),uparmL=(-52,8,-22),loarmL=(-86,0,-26),uparmR=(-52,-8,22),loarmR=(-86,0,26),thighL=(-12,0,-5),shinL=(14,0,0),footL=(-2,0,0),thighR=(8,0,6),shinR=(14,0,0),footR=(-22,0,0))
HANGP=dict(pelvis=(0,0,0),chest=(4,0,0),head=(-16,0,0),uparmL=(0,-8,0),loarmL=(-8,0,0),uparmR=(0,8,0),loarmR=(-8,0,0),thighL=(-3,0,-3),shinL=(4,0,0),footL=(0,0,0),thighR=(3,0,3),shinR=(4,0,0),footR=(-6,0,0))
DANGLE=dict(pelvis=(0,0,0),chest=(4,0,0),head=(-22,0,0),uparmL=(-160,-10,0),loarmL=(-14,0,0),uparmR=(-166,10,0),loarmR=(-10,0,0),thighL=(-3,0,-3),shinL=(4,0,0),footL=(0,0,0),thighR=(3,0,3),shinR=(4,0,0),footR=(-6,0,0))
REACH=dict(pelvis=(2,0,0),chest=(-6,0,-10),head=(-20,0,0),uparmL=(10,-14,0),loarmL=(-30,0,0),uparmR=(-205,10,0),loarmR=(-60,0,0),thighL=(-6,0,-3),shinL=(8,0,0),footL=(0,0,0),thighR=(4,0,3),shinR=(6,0,0),footR=(-8,0,0))
CHOP=dict(pelvis=(6,0,0),chest=(18,0,16),head=(-22,0,0),uparmL=(26,-20,0),loarmL=(-40,0,0),uparmR=(-158,4,0),loarmR=(-4,0,0),thighL=(-8,0,-3),shinL=(12,0,0),footL=(0,0,0),thighR=(8,0,3),shinR=(12,0,0),footR=(-16,0,0))
LOOKL=dict(GUARD); LOOKL.update(head=(6,0,48),chest=(-6,0,12)); LOOKR=dict(GUARD); LOOKR.update(head=(4,0,-62),chest=(-6,0,-22)); LOOKU=dict(GUARD); LOOKU.update(head=(-40,0,0),chest=(-16,0,0))
DOWN=dict(pelvis=(36,0,4),chest=(34,0,0),head=(30,0,0),uparmL=(-50,-24,0),loarmL=(-20,0,0),uparmR=(-46,26,0),loarmR=(-20,0,0),thighL=(-96,0,-10),shinL=(90,0,0),footL=(-16,0,0),thighR=(-60,0,10),shinR=(104,0,0),footR=(-60,0,0))
ALL4=dict(pelvis=(20,0,4),chest=(34,0,0),head=(20,0,0),uparmL=(-56,-10,0),loarmL=(-8,0,0),uparmR=(-46,14,0),loarmR=(-14,0,0),thighL=(-106,0,-8),shinL=(98,0,0),footL=(-10,0,0),thighR=(-24,0,8),shinR=(98,0,0),footR=(-50,0,0))
HERO=[(0,CALM),(.12,SIGN,"out"),(.6,SIGN)]; REFL=[(SPREAD,HANGP),(1.02,HANGP),(1.36,DANGLE),(1.52,DANGLE),(1.64,REACH),(HIT-.03,REACH),(HIT+.05,CHOP,"out"),(2.2,CHOP)]; BACK=[(HIT,CHOP),(HIT+.35,CHOP),(HIT+.85,CALM),(END,CALM)]
FOE=[(0,GUARD),(.62,GUARD),(.80,LOOKL),(1.02,LOOKL),(1.16,LOOKR),(1.36,LOOKR),(1.56,LOOKU),(HIT,LOOKU),(HIT+.10,DOWN,"out"),(HIT+.35,DOWN),(HIT+.6,ALL4),(END,ALL4)]
if __name__=="__main__":
    R=main("upturned_lake",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero=Figure(look_mats(),"hero"); foe=Figure(foe_mats(),"foe"); vio=Shade("vio",True); ref=Shade("ref",True); fx=.66
        def flat(fig,x,y,k,wide=1.): warp(fig,Matrix.Translation((x,y,0))@Matrix.Diagonal((wide,wide,max(.004,k),1))@Matrix.Translation((-x,-y,0)))
        def update(t,f):
            sh=[shake(t,HIT+.03,.055,.32)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,.15,.62)); q_=sm(ramp(t,.4,1.7)); d=sm(ramp(t,2.0,2.8))
            look(cam,(-.55+.60*q_+sx,-8.5,1.55+sz),(-.25+.50*q_+sx*.5,0,1.55+.50*k-.32*d+sz*.5),34)
            # going down on the left ...
            hero.pose(poses(HERO,t),(-1.95,0,0),math.radians(90)); vis(hero,t<SINK+.04); x=ramp(t,SINK+.06,SPREAD+.04); vio.pose(poses(HERO,t),(-1.95,0,0),math.radians(90)); flat(vio,-1.95,0,1-ei(x,1.8),1+.25*ei(x,3)); vio.on(SINK+.04<=t<SPREAD+.04,(1,1,1) if t<SINK+.08 else (.30,.16,.75))
            # ... hanging from the water on the right, and coming up under it after the blow
            g=back(ramp(t,SPREAD+.14,HANG+.06),1.1) if t<HIT+.16 else 1-ei(ramp(t,HIT+.16,HIT+.34),2); ref.pose(poses(REFL,t),(RX,-RY,0),math.radians(-42)); flat(ref,RX,-RY,g); warp(ref,Matrix.Translation((0,0,ZL-.03))@Matrix.Rotation(PI,4,"X")); ref.on(SPREAD+.14<=t<HIT+.34,(1,1,1) if t<SPREAD+.20 or HIT<=t<HIT+.035 else (.40,.26,.86),trim=(.80,.68,1.) )
            if t>=HIT+.10:
                b=eo(ramp(t,HIT+.10,HIT+.30),2); hero.pose(poses(BACK,t),(RX+.12*sm(ramp(t,HIT+.4,HIT+.9)),RY,0),math.radians(-90)); flat(hero,RX,RY,b); vis(hero,True); hero.param(flash=1-ramp(t,HIT+.18,HIT+.34))
            foe.pose(poses(FOE,t),(fx-.30*eo(ramp(t,HIT+.04,HIT+.5)),0,0),math.radians(-90)); foe.param(flash=.95 if HIT+.03<=t<HIT+.10 else 0); pl.update(t,cam)
        run(s,update,a,FPS)
