"""Fuinjutsu: Hanging Scroll. A tall scroll drops behind the enemy and he is drawn into it as an ink painting; tearing the paper frees him."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rkit import *
W=(1.5,1.5,1.5); PAPER=(.80,.66,.43); RED=(.80,.035,.012); HOT=(1.4,.13,.02); INK=(.010,.008,.010); WOOD=(.20,.045,.03)
DROP,OPENED,SUCK,FLAT,STAMP,TEAR,END=.40,.60,.74,.90,1.10,1.92,3.0
CX,CY,TOP,BOT,PW=.95,.34,3.12,.24,1.62; PH=TOP-BOT; YAW=-14.
BASE=Matrix.Translation((CX,CY,0))@Matrix.Rotation(math.radians(YAW),4,"Z")      # paper plane: x across, z up, front looks at -y
_r=random.Random(9)
def torn():
    """the ragged line down the middle, z 0..1 -> x"""
    n=17; return [(.10*_r.uniform(-1,1)*(1 if 0<i<n-1 else .3)+.06*math.sin(i*.9),i/(n-1)) for i in range(n)]
TL=torn()
def sway(t): return .9*math.sin((t-OPENED)*TAU*.9)*math.exp(-(t-OPENED)*.9) if t>OPENED else 0
def meshes():
    M={}; g=Geo(); n=12     # paper: hangs from its top edge (z 0 .. -1), light curl at the foot
    curve=lambda v:-.05*math.sin(v*PI)+.10*max(0,v-.86)**1.*2
    P=[[(PW*(u/6-.5),curve(v/n),-v/n) for u in range(7)] for v in range(n+1)]; U=[[(u/6,1-v/n) for u in range(7)] for v in range(n+1)]; g.add(*grid(P,U)); M["paper"]=g
    for k,s in(("halfL",-1),("halfR",1)):        # torn halves, origin at their outer top corner
        g=Geo(); P=[];U=[]
        for x,v in TL:
            v_=1-v; o=s*PW/2; e=x+s*.012; P.append([(lerp(o,e,i/4)-o,curve(v_),-v_) for i in range(5)]); U.append([(lerp(o,e,i/4)/PW+.5,v) for i in range(5)])
        g.add(*grid(P,U)); M[k]=g
    g=Geo("solid",smooth=50); m=10; prof=[(-1.02,.004),(-1.02,.055),(-.90,.062),(-.89,.040),(.89,.040),(.90,.062),(1.02,.055),(1.02,.004)]; P=[[(x*PW/2*1.02,r*math.cos(TAU*k/m),r*math.sin(TAU*k/m)) for k in range(m+1)] for x,r in prof]; v,f,uv=grid(P,[[(.5,.5)]*(m+1)]*len(prof)); g.add(v,f,uv); M["roller"]=g
    M["painting"]=ribbon(lambda t:(0,0,1.235*(2*t-1)),lambda t:(.64,0,0),2,2,cells=(2,2,4))
    # ribbon keeps u along the path: turn it so the picture stands upright
    g=M["painting"]; g.uv=[(v_,u_) for u_,v_ in g.uv]
    M["stamp"]=Geo().add([(-.5,0,-.5),(.5,0,-.5),(.5,0,.5),(-.5,0,.5)],[(0,1,2),(0,2,3)],[(0,0),(1,0),(1,1),(0,1)])
    M["swirl"]=ribbon(lambda t:(math.cos(2.6-3.6*t)*(1-.72*t),-.45*t*(1-t),math.sin(2.6-3.6*t)*(1-.72*t)*1.25),lambda t:(math.cos(2.6-3.6*t)*(.03+.17*math.sin(PI*min(1,t*.95+.02))),0,math.sin(2.6-3.6*t)*(.03+.17*math.sin(PI*min(1,t*.95+.02)))),30,2,cells=(1,8))
    M["flick"]=lens(1.,.22,.06)
    g=Geo("neon"); r=random.Random(8)
    for i in range(13): a=TAU*i/13+r.uniform(-.2,.2); spike(g,(math.cos(a)*.12,0,math.sin(a)*.12),(math.cos(a),r.uniform(-.35,.0),math.sin(a)),r.uniform(.4,1.05),r.uniform(.03,.06))
    M["star"]=g; return M
def face(dx,dy,z): return tuple(BASE@Vector((dx,dy,z)))
def build():
    P_=[];E=[];
    # an ink stroke across the sky, the top roller comes out of it, the paper drops
    stroke(P_,"sky","flick",.30,.84,[(0,W),(.05,W),(.11,HOT),(.18,INK)],.52,pos=face(0,-.02,TOP+.02),rot=(0,0,YAW),scale=[(.30,(.5,1,1.)),(.38,(2.5,1,1.5),"out"),(.84,(2.75,1,1.2))],edge=(W,HOT))
    def fall(t): return cl(ei(ramp(t,DROP,OPENED-.02),2.2)) if t<OPENED else 1+.030*math.sin((t-OPENED)*38)*math.exp(-(t-OPENED)*11)
    rz=lambda t:TOP-PH*fall(t)
    lean=lambda t:(sway(t)+(2.2*bump(t,SUCK,SUCK+.3,.3) if t<STAMP else 0)+sum(1.6*bump(t,x,x+.22,.4) for x in(1.36,1.62)),0,YAW)
    P_.append(Piece("roller_top","roller",.38,END-.35,pos=lambda t:face(0,0,TOP) if t<TEAR+.10 else tuple(Vector(face(0,0,TOP))+Vector((0,-.35*(t-TEAR-.1),-5.5*(t-TEAR-.1)**2)) if TOP-5.5*(t-TEAR-.1)**2>.06 else Vector((*(BASE@Vector((0,-.26,0)))[:2],.06))),rot=lambda t:(0,38*bump(t,TEAR+.10,TEAR+1.0,.8),YAW),scale=lambda t:(back(ramp(t,.38,.46),1.5) if t<TEAR else 1-ei(ramp(t,END-.6,END-.35),2),1,1),color=WOOD))
    P_.append(Piece("paper","paper",DROP,TEAR,pos=face(0,0,TOP),rot=lean,scale=lambda t:(1,1,max(.01,PH*fall(t))),color=[(DROP,W),(OPENED+.02,W),(OPENED+.12,PAPER)],tex="paper"))
    P_.append(Piece("roller_foot","roller",DROP,END-.35,pos=lambda t:tuple(Matrix.Translation(face(0,0,TOP))@Euler([math.radians(x) for x in lean(t)]).to_matrix().to_4x4()@Vector((0,-.02,-PH*fall(t)))) if t<TEAR else tuple(Vector(face(0,-.03,BOT))+Vector((0,-.55*eo(ramp(t,TEAR,TEAR+.5)),(.062-BOT)*ei(ramp(t,TEAR,TEAR+.2),2)))),rot=lambda t:((t-DROP)*1500 if t<OPENED else 0,0,YAW),scale=lambda t:1 if t<END-.6 else (1-ei(ramp(t,END-.6,END-.35),2),1,1),color=WOOD))
    # he is pulled in: two ink strokes wind round him into the paper
    for k,(dl,s_,ro) in enumerate(((0,1.15,0),(.05,.95,150))):
        t0=SUCK-.10+dl; stroke(P_,"swirl%d"%(k+1),"swirl",t0,t0+.42,[(0,W),(.05,W),(.10,HOT),(.16,INK)],t0+.20,pos=[(t0,face(0,-.75,1.22)),(t0+.26,face(0,-.06,1.30),"in2")],rot=[(t0,(0,ro-70,YAW)),(t0+.42,(0,ro+95,YAW),"out")],scale=[(t0,1.25*s_),(t0+.26,.85*s_,"in2"),(t0+.42,1.05*s_)],edge=(W,HOT))
    PZ=1.70; pj=lambda t:(face(0,-.075,PZ),lean(t))
    pc=lambda t:0 if t<FLAT+.07 else (1 if t<1.34 or 1.46<t<1.60 or t>1.72 else 2)
    P_.append(Piece("painting","painting",FLAT-.02,TEAR,pos=lambda t:pj(t)[0],rot=lean,scale=[(FLAT-.02,.55),(FLAT+.05,1.12,"out"),(FLAT+.12,1.,"out2"),(1.34,1.),(1.38,1.03),(1.46,1.),(1.60,1.),(1.64,1.04),(1.72,1.)],color=[(FLAT-.02,HOT),(FLAT+.04,INK)],cell=pc,tex="painting",grid=(2,2)))
    P_.append(Piece("stamp","stamp",STAMP,TEAR,pos=face(.50,-.10,.78),rot=lambda t:(lean(t)[0],-7,YAW),scale=[(STAMP,1.05),(STAMP+.06,.40,"in2"),(STAMP+.10,.44),(1.4,.42)],color=[(STAMP,W),(STAMP+.05,W),(STAMP+.13,HOT),(STAMP+.3,RED)],tex="stamp"))
    P_.append(Piece("thud","star",STAMP+.05,STAMP+.15,pos=face(.50,-.12,.78),rot=(0,0,YAW),scale=[(STAMP+.05,.2),(STAMP+.09,.50,"out"),(STAMP+.15,(.55,.3,.55))],color=[(STAMP+.05,(1,1,1)),(STAMP+.15,(1,.10,.02))]))
    for k,(x,ro,l) in enumerate(((-.95,180,1.5),(.95,0,1.7))):      # air pressed out left and right when the foot roller lands
        t0=OPENED-.02+.01*k; stroke(P_,"foot%d"%(k+1),"flick",t0,t0+.40,[(0,W),(.05,W),(.11,HOT),(.17,INK)],t0+.13,pos=[(t0,face(x*.5,-.12,.14)),(t0+.40,face(x*1.25,-.20,.16),"out")],rot=(0,ro+(5 if k else -5),YAW),scale=[(t0,(.4,1,.7)),(t0+.07,(l,1,1.15),"out"),(t0+.40,(l*1.05,1,.7))],edge=(W,HOT))
    # torn open: two halves swing away and slide down, scraps and ink fly, the seal goes out
    P_.append(Piece("rip","star",TEAR,TEAR+.13,pos=face(0,-.2,1.62),rot=(0,0,YAW),scale=[(TEAR,(.25,.6,.6)),(TEAR+.05,(.8,1,1.75),"out"),(TEAR+.13,(.5,1,1.95))],color=[(TEAR,(1,1,1)),(TEAR+.07,(1,1,1)),(TEAR+.13,(1,.12,.02))]))
    for n,s in(("halfL",-1),("halfR",1)):
        def ps(t,s=s): x=t-TEAR; y=max(0,x-.10); q=Vector(face(s*PW/2,0,TOP))+(BASE.to_3x3()@Vector((s*.55*eo(x/.7),-.30*eo(x/.7),0))); q.z=max(TOP-4.2*y*y,.05); return tuple(q)
        def ro(t,s=s): x=t-TEAR; y=ramp(x,.34,.72); return (-14*eo(x/.4)-74*sm(y),s*(-9*eo(x/.35))*(1-y),YAW+s*26*eo(x/.5))
        P_.append(Piece(n,n,TEAR,END-.05,pos=ps,rot=ro,scale=lambda t:(1-.75*ei(ramp(t,END-.45,END-.05),2),1.,PH*(1-.55*sm(ramp(t,TEAR+.42,TEAR+.8)))),color=[(TEAR,W),(TEAR+.05,W),(TEAR+.12,PAPER),(2.5,PAPER),(END-.1,(.30,.20,.12))],a=[(END-.35,1),(END-.05,0)],tex="paper"))
    for k,(a,l,dz) in enumerate(((74,1.9,.1),(-52,1.25,.35),(28,1.2,-.35))):
        t0=TEAR+.015*k; stroke(P_,"rush%d"%(k+1),"flick",t0,t0+.44,[(0,W),(.05,W),(.11,HOT),(.18,INK)],t0+.16,pos=[(t0,face(0,-.15,1.5+dz)),(t0+.44,face(.1*(1-k),-.55,1.42+dz),"out")],rot=(0,-a,YAW),scale=[(t0,(l*.4,1,.8)),(t0+.07,(l,1,1.5),"out"),(t0+.44,(l*1.1,1,1.))],edge=(W,HOT))
    E.append(Emit("scraps","scraps",TEAR,18,face(0,-.15,1.7),box=(.4,.1,2.0),dir=tuple(BASE.to_3x3()@Vector((0,-1,.55))),spread=65,speed=(1.2,3.6),acc=(0,0,-3.2),drag=2.,life=(.6,1.05),size=[(0,.07),(.1,.20),(.8,.17),(1,0)],color=[(0,W),(.15,PAPER),(1,PAPER)],grid=(2,2),spin=(-300,300),seed=4))
    E.append(Emit("ink_in","glint",FLAT,3,face(0,-.25,1.7),box=(.7,.1,1.),spread=180,speed=(.1,.4),acc=(0,0,0),life=(.12,.25),size=[(0,.05),(.3,.40),(1,0)],color=(1,1,1),rot=(0,0),seed=9))
    return P_,E
# ---------------------------------------------------------------- mannequins
SIGN=dict(pelvis=(4,0,0),chest=(6,0,0),head=(-4,0,0),uparmL=(-52,8,-22),loarmL=(-86,0,-26),uparmR=(-52,-8,22),loarmR=(-86,0,26),thighL=(-24,0,-5),shinL=(26,0,0),footL=(-8,0,0),thighR=(10,0,8),shinR=(22,0,0),footR=(-28,0,0))
SLAM=dict(pelvis=(16,0,8),chest=(16,0,16),head=(-22,0,-18),uparmL=(18,-30,0),loarmL=(-50,0,0),uparmR=(-62,8,0),loarmR=(-10,0,0),thighL=(-54,0,-6),shinL=(54,0,0),footL=(-8,0,0),thighR=(20,0,10),shinR=(24,0,0),footR=(-40,0,0))
CLAP=dict(pelvis=(0,0,0),chest=(4,0,6),head=(-2,0,-6),uparmL=(-60,4,-12),loarmL=(-50,0,-30),uparmR=(-74,-4,12),loarmR=(-20,0,20),thighL=(-24,0,-5),shinL=(24,0,0),footL=(-4,0,0),thighR=(10,0,8),shinR=(20,0,0),footR=(-28,0,0))
DRAG=dict(pelvis=(-24,0,0),chest=(26,0,0),head=(20,0,0),uparmL=(-84,-34,0),loarmL=(-14,0,0),uparmR=(-96,38,0),loarmR=(-14,0,0),thighL=(-60,0,-8),shinL=(20,0,0),footL=(20,0,0),thighR=(-40,0,10),shinR=(34,0,0),footR=(20,0,0))
STUM=dict(pelvis=(26,0,6),chest=(24,0,0),head=(10,0,0),uparmL=(-60,-20,0),loarmL=(-20,0,0),uparmR=(-50,24,0),loarmR=(-20,0,0),thighL=(-74,0,-8),shinL=(50,0,0),footL=(-6,0,0),thighR=(10,0,8),shinR=(44,0,0),footR=(-50,0,0))
KNEEL=dict(pelvis=(20,0,4),chest=(26,0,0),head=(14,0,0),uparmL=(-60,-8,0),loarmL=(-10,0,0),uparmR=(-40,14,0),loarmR=(-20,0,0),thighL=(-104,0,-8),shinL=(96,0,0),footL=(-10,0,0),thighR=(-26,0,8),shinR=(98,0,0),footR=(-50,0,0))
HERO=[(0,GUARD),(.14,SIGN,"out"),(.32,SIGN),(DROP+.02,SLAM,"out"),(.70,SLAM),(FLAT,CLAP,"out"),(1.0,SIGN),(STAMP+.02,CLAP),(STAMP+.08,SLAM,"out"),(1.5,SLAM),(1.9,GUARD)]
FOE=[(0,GUARD),(SUCK-.10,GUARD),(SUCK+.02,DRAG,"out"),(FLAT,DRAG),(TEAR,DRAG),(TEAR+.22,STUM,"out"),(TEAR+.52,KNEEL),(END,KNEEL)]
if __name__=="__main__":
    R=main("hanging_scroll",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero=Figure(look_mats(),"hero"); foe=Figure(foe_mats(),"foe"); ink=Shade("ink")
        def update(t,f):
            sh=[shake(t,OPENED,.030,.22),shake(t,STAMP+.05,.030,.2),shake(t,TEAR,.05,.3)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,.7,1.8))
            look(cam,(-.55+.35*k+sx,-7.9+.5*k,1.85+sz),(-.10+.14*k+sx*.5,0,1.52+sz*.5),35)
            hero.pose(poses(HERO,t),(-2.0,-.25,0),math.radians(82)); x=ramp(t,SUCK,FLAT); p=(BASE@Vector((0,-.80,0))); on=t<FLAT or t>=TEAR
            if t<FLAT:
                q=p.lerp(BASE@Vector((0,-.10,0)),ei(x,2)); foe.pose(poses(FOE,t),(q.x,q.y,.45*ei(x,1.5)),math.radians(-90)); D=1-.94*ei(x,2.2); Mw=BASE@Matrix.Translation((0,-.10,0))@Matrix.Diagonal((1.,D,1,1))@(BASE@Matrix.Translation((0,-.10,0))).inverted()
                warp(foe,Mw); blk=t>=SUCK+.07
                if blk: ink.pose(poses(FOE,t),(q.x,q.y,.45*ei(x,1.5)),math.radians(-90)); warp(ink,Mw)
            else:
                y=ramp(t,TEAR,TEAR+.40); q=(BASE@Vector((0,-.15,0))).lerp(BASE@Vector((-.35,-1.05,0)),eo(y,2)); foe.pose(poses(FOE,t),(q.x,q.y,.42*(1-ei(y,2))),math.radians(-90),ground=y>=1 or y<=0); blk=TEAR<=t<TEAR+.14
                if blk: ink.pose(poses(FOE,t),(q.x,q.y,.42*(1-ei(y,2))),math.radians(-90),ground=y>=1 or y<=0)
            vis(foe,on and not blk); ink.on(on and blk,(1,1,1) if (SUCK+.07<=t<SUCK+.10 or TEAR<=t<TEAR+.035) else (.008,.007,.009)); pl.update(t,cam)
        run(s,update,a,FPS)
