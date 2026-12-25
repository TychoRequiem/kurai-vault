"""Medical: Second Heart. A cord pulled from your own chest ties itself into a heart that hangs in the air; every beat gets a fallen friend further up. Its loose end is the weak spot: one tug and the knot comes undone."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fxkit import *
MINT=(.42,1.0,.66); JADE=(.10,.72,.42); LEAF=(.03,.34,.20); HOT=(.86,1.15,.92); WHT=(1,1,1); K0=(1,1,1); K1=(.72,.92,.80); K2=(.34,.62,.48)
DRAW,TIE,TIED,GRAB,YANK,END=.14,.42,.70,2.16,2.36,3.0
B=(.88,1.38,1.88); DUB=.13; HC=Vector((.9,.5,6.55)); HS=2.45; HX=-5.6; FX=1.2; FY=-.2
KP=[(.30,.03,-.72),(.20,.05,-.52),(-.02,.07,-.30),(-.34,.02,-.02),(-.52,-.05,.30),(-.38,-.08,.56),(-.14,-.05,.50),(.05,.06,.20),(.02,.09,-.02),(-.09,0,.02),(-.07,-.09,.20),(.14,-.05,.50),(.38,.04,.56),(.52,.05,.30),(.34,-.03,-.02),(.02,-.08,-.30),(-.20,-.05,-.52),(-.30,-.03,-.72)]
CV=crom(KP,96); KR=lambda t:.045+.072*math.sin(PI*min(1,t*.98+.01))**.45
TAIL=crom([(.36,-.03,-.68),(.50,-.05,-.84),(.42,-.05,-1.00),(.54,-.05,-1.16),(.50,-.05,-1.28)],14)
def meshes():
    M={}
    for i,n in enumerate((18,36,54,75)): M["knot%d"%(i+1)]=tube(CV[:n+1:2] if n%2==0 else CV[:n+1:3],lambda t,n=n:KR(t*n/96),8,rep=1.25)
    M["knot"]=tube(CV,KR,9,rep=1.25); g=tube(TAIL,lambda t:.050-.008*t,7,rep=1.25); e=TAIL[-1]; tube([e+Vector((0,0,.06-.26*k/6)) for k in range(7)],lambda t:.02+.085*math.sin(PI*min(1,.08+t*.9)),7,rep=1.25,g=g); M["tail"]=g
    M["cord"]=tube([Vector((i/12,0,0)) for i in range(13)],lambda t:.10,7,rep=1.25)
    # light: a strand that leaves the heart, bows outwards and comes down; one that circles the heart
    M["fall"]=ribbon(lambda t:(math.sin(PI*min(1,t*.86))*1.0-.12*t,-.10*math.sin(PI*t),.30*math.sin(PI*min(1,t*2.2))*(t<.46)-1.0*t**1.7),lambda t:(.02,.05+.10*math.sin(PI*t),.16*math.sin(PI*min(1,t*.95+.05))**.6*(1-.5*t)+.02),22,2,cells=(1,4))
    M["orbit"]=ringband(.4,2.3,.30,26,cells=(1,4)); M["floor"]=plane(2,2); M["floor"].cells=(2,2); return M
def beat(t):
    s=1.
    for b in B: s+=-.11*math.sin(PI*ramp(t,b-.10,b))+.26*bump(t,b,b+.18,.45)+.13*bump(t,b+DUB,b+DUB+.24,.45)
    return s
def pulse(t): return max([0]+[max(bump(t,b,b+.34,.3),.6*bump(t,b+DUB,b+DUB+.30,.3)) for b in B])
def build():
    P_=[];E=[]; yank=lambda t:eo(ramp(t,YANK,YANK+.10)); sway=lambda t:2.4*math.sin((t-TIED)*3.1)
    hp=lambda t:tuple(HC+Vector((0,0,.5*(1-eo(ramp(t,TIE,TIED)))+.10*math.sin((t-TIED)*2.4)))+Vector((.7,0,-.35))*yank(t)); chest=Vector((HX+.45,-.35,3.4))
    c4=lambda t0,t1,a=.16,b=.50:(lambda t:0 if t<t0+(t1-t0)*a else 1 if t<t0+(t1-t0)*b else 2 if t<t0+(t1-t0)*.76 else 3)
    hand=lambda t:Vector((HX+.8+1.0*eo(ramp(t,DRAW,.34)),-.6,3.5+2.6*eo(ramp(t,.28,.44))))
    def tw(t):
        a=chest if t<TIE+.06 else chest.lerp(HC+Vector((-1.2,0,-2.2)),eo(ramp(t,TIE+.06,TIED-.02),2)); b=hand(t) if t<TIE-.04 else hand(t).lerp(HC+Vector((-.8,0,-2.0)),eo(ramp(t,TIE-.04,TIE+.05),2)); return a,b-a
    gl=lambda t:.35+2.6*pulse(t)+1.2*(1-ramp(t,TIED,TIED+.25))*(t<TIED+.25)+2.*bump(t,YANK-.01,YANK+.4,.3)
    P_.append(Piece("drawn","cord",DRAW+.02,TIED-.02,pos=lambda t:tuple(tw(t)[0]),rot=lambda t:tw(t)[1].to_track_quat("X","Z"),scale=lambda t:(max(.05,tw(t)[1].length),1.5,1.5),color=WHT,tex="cord",glow=2.2))
    for i in range(4): t0=TIE+.055*i; P_.append(Piece("tie%d"%(i+1),"knot%d"%(i+1),t0,t0+.055,pos=hp,rot=(0,(3-i)*-14,0),scale=HS*1.10,color=WHT,tex="cord",glow=2.2))
    T1=TIE+.22; ks=lambda t:(HS*beat(t)*(1+.35*yank(t)),HS*beat(t),HS*beat(t)*(1-.45*yank(t))) if t>TIED else HS*(1.10-.10*ramp(t,T1,TIED)-.12*math.sin(PI*ramp(t,T1,TIED)))
    P_.append(Piece("knot","knot",T1,YANK+.09,pos=hp,rot=lambda t:(0,sway(t)*(t>TIED),14*math.sin((t-TIED)*2.)*(t>TIED)),scale=ks,color=WHT,tex="cord",glow=gl))
    P_.append(Piece("tail","tail",TIED-.03,YANK+.05,pos=lambda t:tuple(Vector(hp(t))+Vector((0,-.06,0))),rot=lambda t:(0,sway(t)*1.6+9*math.sin((t-TIED)*5)*math.exp(-(t-TIED)*2),0),scale=lambda t:(HS,HS,HS*(.25+.75*back(ramp(t,TIED-.03,TIED+.12),1.6)+.10*ramp(t,GRAB,YANK))),color=WHT,tex="cord",glow=lambda t:.4+1.8*ramp(t,GRAB,YANK)))
    for i in range(3):
        t0=YANK+.09+.05*i; k=(3,2,1)[i]; P_.append(Piece("undo%d"%(i+1),"knot%d"%(k+1),t0,t0+.05,pos=lambda t:tuple(Vector(hp(t))+Vector((1.0,-.15,-.9))*ramp(t,YANK+.09,YANK+.24)),rot=(0,12+14*i,0),scale=(HS*1.35,HS,HS*(.72-.12*i)),color=WHT,tex="cord",glow=1.6))
    # every beat: strands of light spring out of the heart, bow and come down on the friend; a soft ring runs over the street
    for i,b in enumerate(B):
        for j,(s,rz,k,dl) in enumerate(((1,0,1.,0),(-1,0,1.06,.02),(1,64,.9,.04))):
            t0=b+dl; P_.append(Piece("fall%d%d"%(i+1,j+1),"fall",t0,t0+.46,cell=c4(t0,t0+.46),tex="wisp",grid=(1,4),glow=1.35,color=[(t0,K0),(t0+.10,K0),(t0+.28,K1),(t0+.46,K2)],pos=tuple(HC+Vector((0,.1-.5*(j==2),.4))),rot=(0,0,(180 if s<0 else 0)+rz*(-1)),scale=lambda t,t0=t0,k=k:(2.3*k*(.55+.45*eo(ramp(t,t0,t0+.14))),2.4,(HC.z-1.0)*(.35+.65*eo(ramp(t,t0,t0+.20),2)))))
        P_.append(Piece("orbit%d"%(i+1),"orbit",b,b+.36,cell=c4(b,b+.36,.12,.45),tex="wisp",grid=(1,4),glow=1.4,color=[(b,K0),(b+.12,K0),(b+.36,K1)],pos=tuple(HC+Vector((0,.5,0))),rot=[(b,(8,120*i,12)),(b+.36,(8,120*i+75,12),"out")],scale=[(b,1.1),(b+.12,1.9,"out"),(b+.36,2.15)]))
        P_.append(Piece("floor%d"%(i+1),"floor",b+.13,b+.60,cell=lambda t,b=b:0 if t<b+.20 else 1 if t<b+.36 else 2 if t<b+.48 else 3,tex="spread",grid=(2,2),glow=1.1,color=[(b+.13,K0),(b+.22,K0),(b+.6,K1)],pos=(FX,FY,.06+.01*i),rot=(0,0,115*i),scale=[(b+.13,(.8,.8,1)),(b+.30,(3.3,3.3,1),"out"),(b+.60,(4.0,4.0,1))],a=[(b+.45,1),(b+.60,0)]))
        E.append(Emit("seeds%d"%(i+1),"mote",b+.14,8,(FX,FY,.5),box=(3.6,1.8,.8),dir=(0,0,1),spread=14,speed=(1.6,4.2),acc=(0,0,.8),drag=1.2,life=(.45,.80),size=[(0,.10),(.2,.42),(1,0)],color=[(0,HOT),(.4,MINT),(1,JADE)],grid=(2,2),rot=(180,180),seed=7+i))
    # undone: the light goes out of it, the loose end whips after the hand that pulled
    for k,(dz,l,a) in enumerate(((0,5.2,-34),(-.8,3.8,-20))):
        t0=YANK+.03+.03*k; P_.append(Piece("whip%d"%(k+1),"orbit",t0,t0+.44,cell=c4(t0,t0+.44),tex="wisp",grid=(1,4),glow=1.3,color=[(t0,K0),(t0+.12,K0),(t0+.44,K2)],pos=tuple(HC+Vector((1.3,-.3,-1.6+dz))),rot=[(t0,(0,a+150,0)),(t0+.44,(0,a+235,0),"out")],scale=[(t0,.8),(t0+.14,l*.42,"out"),(t0+.44,l*.5)]))
    E.append(Emit("scatter","mote",YANK+.10,16,tuple(HC+Vector((.8,-.2,-.4))),box=(3.4,.6,2.4),dir=(.3,0,-.3),spread=80,speed=(.8,3.4),acc=(0,0,-5.),drag=1.6,life=(.40,.62),size=[(0,.2),(.15,.55),(1,0)],color=[(0,HOT),(.3,MINT),(1,LEAF)],grid=(2,2),seed=15))
    return P_,E
# ---------------------------------------------------------------- characters
HOLD=dict(torso=(16,0,8),head=(14,0,0),armR=(-74,0,42),armL=(10,0,-12),legR=(16,0,4),legL=(-26,0,-4)); PULLT=dict(torso=(-4,0,-20),head=(0,0,16),armR=(-96,0,10),armL=(20,0,-14),legR=(20,0,4),legL=(-18,0,-4))
THROWT=dict(torso=(-12,0,10),head=(-22,0,-6),armR=(-162,0,4),armL=(34,0,-20),legR=(26,0,4),legL=(-14,0,-4)); KEEP=dict(torso=(2,0,8),head=(-18,0,-4),armR=(-92,0,4),armL=(16,0,-14),legR=(14,0,4),legL=(-16,0,-4)); KEEPB=lie(KEEP,torso=(-8,0,10),armR=(-114,0,4),head=(-22,0,-4))
OUCH=dict(torso=(30,0,0),head=(-4,0,0),armR=(-84,0,44),armL=(-60,0,-40),legR=(-10,0,6),legL=(-52,0,-6))
FLATP=dict(torso=(90,0,0),head=(-10,0,40),armR=(-150,0,24),armL=(-24,0,-30),legR=(-3,0,8),legL=(4,0,-8)); JERK=lie(FLATP,torso=(76,0,4),head=(-38,0,8),armR=(-92,0,20),armL=(-76,0,-20)); PUSH=dict(torso=(52,0,0),head=(-36,0,0),armR=(-60,0,10),armL=(-56,0,-10),legR=(34,0,6),legL=(20,0,-6))
KNEE=dict(torso=(16,0,0),head=(-20,0,0),armR=(-20,0,12),armL=(-58,0,-6),legR=(58,0,6),legL=(-92,0,-8)); GUARDP=dict(torso=(4,0,-16),head=(-4,0,10),armR=(-58,0,6),armL=(-88,0,-6),legR=(24,0,6),legL=(-26,0,-6))
RUNA=dict(torso=(20,0,10),head=(-16,0,-8),armR=(58,0,8),armL=(-66,0,-6),legR=(-58,0,0),legL=(48,0,0)); RUNB=dict(torso=(20,0,-10),head=(-16,0,8),armR=(-66,0,6),armL=(58,0,-8),legR=(48,0,0),legL=(-58,0,0))
GRABP=dict(torso=(2,0,6),head=(-10,0,0),armR=(-98,0,2),armL=(26,0,-16),legR=(22,0,4),legL=(-20,0,-4)); YANKP=dict(torso=(26,0,-26),head=(-14,0,20),armR=(-46,0,-6),armL=(-40,0,-30),legR=(14,0,8),legL=(-74,0,-8))
HERO=[(0,HOLD),(DRAW,HOLD),(.28,PULLT,"out"),(.32,PULLT),(TIE+.02,THROWT,"out"),(TIED,THROWT),(B[0]-.04,KEEP)]
for b in B: HERO+=[(b,KEEP),(b+.05,KEEPB,"out"),(b+.36,KEEP)]
HERO+=[(YANK,KEEP),(YANK+.12,OUCH,"out"),(END,OUCH)]
PAL=[(0,FLATP),(B[0]+.16,FLATP),(B[0]+.24,JERK,"out"),(B[0]+.44,PUSH),(B[1]+.14,PUSH),(B[1]+.27,KNEE,"out"),(B[2]+.12,KNEE),(B[2]+.28,GUARDP,"out"),(END,GUARDP)]
if __name__=="__main__":
    R=main3("second_heart",build,END,meshes,30)
    if R:
        s,cam,pl,a=R; hero=Actor("hero"); pal=Actor("pal"); foe=Actor("foe"); hl=bpy.data.lights.new("h","POINT"); hl.color=(.45,1,.68); hl.shadow_soft_size=1.2; ho=bpy.data.objects.new("h",hl); s.collection.objects.link(ho)
        def update(t,f):
            sh=[shake(t,b,.05,.14) for b in B]+[shake(t,YANK,.14,.28)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,.3,.8)); j=sm(ramp(t,1.7,2.5))
            look(cam,(-.4+1.*j+sx,-18.4+.5*k,5.2+sz),(-.4+1.*j+sx*.5,2,3.9+.2*k+sz*.5),30)
            hero.pose(poses(HERO,t),(HX-.4*eo(ramp(t,YANK,YANK+.2)),0,0),math.radians(74)); w=sm(ramp(t,B[1]+.14,B[2]+.20)); lay=1-sm(ramp(t,B[1]+.10,B[1]+.27))
            pal.pose(poses(PAL,t),(FX+1.2*lay,FY,0),math.radians(lerp(-82,70,w)))
            x=ramp(t,1.50,GRAB-.02); fx=lerp(14.,4.35,eo(x,1.3)); fp=pmix(RUNA,RUNB,.5+.5*math.sin(t*19)) if x<1 else poses([(GRAB-.02,RUNA),(GRAB+.07,GRABP,"out"),(YANK-.02,GRABP),(YANK+.08,YANKP,"out"),(END,YANKP)],t)
            foe.pose(fp,(fx+.5*eo(ramp(t,YANK,YANK+.1)),-.3,0),math.radians(-88)); hl.energy=(120+900*pulse(t))*(TIED<=t<YANK+.1); ho.location=HC+Vector((0,-1.2,0)); pl.update(t,cam)
        run(s,update,a,FPS)
