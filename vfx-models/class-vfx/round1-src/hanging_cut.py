"""Kenjutsu: Hanging Cut. Three cuts stay in the air as hair-thin lines; sheathing the sword closes them."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rkit import *
W=(1.5,1.5,1.5); ICE=(.42,.72,1.25); STEEL=(.10,.24,.60); NAVY=(.012,.022,.060)
CLICK,END=1.80,2.9; C=(.95,.0,1.18); AL=-45.6; UP=Matrix.Translation(C)@Matrix.Rotation(math.radians(AL),4,"Z")
# the three cuts in the plane of the fence: angle, offset (u,w), time, length
CUT=[(56,(-.05,.02),.30,3.3),(-31,(.05,.16),.47,3.5),(9,(.0,-.38),.64,3.3)]
def cells2d():
    """the air between the lines: a rough round pane, cut by the three lines"""
    n=14; r=random.Random(5); P=[[(1.32*r.uniform(.86,1.05)*math.cos(TAU*i/n),1.12*r.uniform(.88,1.05)*math.sin(TAU*i/n)) for i in range(n)]]
    for a,o,_,_ in CUT:
        d=(math.cos(math.radians(a)),math.sin(math.radians(a))); f=lambda p:-(p[0]-o[0])*d[1]+(p[1]-o[1])*d[0]; Q=[]
        for poly in P:
            for sg in(1,-1):
                out=[]
                for p,q in zip(poly,poly[1:]+poly[:1]):
                    a_,b_=f(p)*sg,f(q)*sg
                    if a_>=0: out.append(p)
                    if (a_>=0)!=(b_>=0): k=a_/(a_-b_); out.append((p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k))
                if len(out)>2: Q.append(out)
        P=Q
    return P
PANES=cells2d()
def meshes():
    M={}; g=Geo("neon"); spike(g,(0,0,0),(1,0,0),.5,.0105,.5); spike(g,(0,0,0),(-1,0,0),.5,.0105,.5); M["hair"]=g      # both halves start at the middle
    M["cut"]=lens(3.4,.17,.10); M["slash"]=lens(4.9,.30,.0,28)
    for i,p in enumerate(PANES): c=(sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p)); g=Geo(); n=len(p); g.add([(q[0]-c[0],0,q[1]-c[1]) for q in p],[(0,k,k+1) for k in range(1,n-1)],[(q[0]/2.9+.5,q[1]/2.9+.5) for q in p]); M["pane%d"%(i+1)]=g
    g=Geo("neon"); r=random.Random(2)
    for i in range(9): a=TAU*i/9+r.uniform(-.2,.2); spike(g,(math.cos(a)*.05,0,math.sin(a)*.05),(math.cos(a),0,math.sin(a)),r.uniform(.3,.9),.022)
    M["prick"]=g
    bl=[(0,-.013),(.55,-.022),(.92,-.004),(.99,.022),(.90,.024),(.5,.004),(0,.015)]; M["x_blade"]=extrude(bl,-.004,.004,.001,g=Geo("solid"))
    M["x_grip"]=extrude([(-.24,-.016),(0,-.016),(0,.016),(-.24,.016)],-.014,.014,.004); g=extrude([(-.012,-.04),(.012,-.04),(.012,.04),(-.012,.04)],-.034,.034,.004); M["x_guard"]=g
    M["x_case"]=extrude([(0,-.026),(.55,-.035),(1.0,-.012),(1.01,.030),(.5,.018),(0,.024)],-.016,.016,.006); return M
RT=lambda a:(0,-a,AL)
def at(u,w,y=0.): return tuple(UP@Vector((u,y,w)))
def build():
    P_=[];E=[]
    for i,(a,o,t0,L) in enumerate(CUT):
        fl=180 if i==1 else 0; c=at(*o,-.03*i)
        stroke(P_,"cut%d"%(i+1),"cut",t0,t0+.34,[(0,W),(.06,W),(.12,ICE),(.19,STEEL),(.25,NAVY)],t0+.10,pos=c,rot=(0,-(a+fl),AL),scale=[(t0,(.35,1,.8)),(t0+.06,(1.,1,1.),"out"),(t0+.34,(1.08,1,.8))],edge=(W,ICE))
        # the line that stays: thin, dead still; a light runs along it now and then
        wd=[(t0+.04,5.),(t0+.20,1.,"out"),(CLICK-.035,.75),(CLICK,9.,"in"),(CLICK+.05,14.),(CLICK+.16,.4,"in2")]
        P_.append(Piece("line%d"%(i+1),"hair",t0+.04,CLICK+.16,pos=c,rot=RT(a),scale=lambda t,wd=wd,L=L,t0=t0:(L*(1+.45*ramp(t,CLICK,CLICK+.04))*eo(ramp(t,t0,t0+.08)),ev(wd,t),ev(wd,t)),color=[(t0,(1,1,1)),(t0+.35,(.72,.88,1)),(CLICK-.05,(.72,.88,1)),(CLICK,(1,1,1))]))
        for k,ts in enumerate((.92+.11*i,1.38+.07*i)):
            d=Vector((math.cos(math.radians(a)),0,math.sin(math.radians(a))))
            def run_(t,ts=ts,d=d,o=o,i=i): q=Vector((o[0],-.03*i-.01,o[1]))+d*lerp(-1.5,1.5,sm(ramp(t,ts,ts+.26))); return tuple(UP@q)
            P_.append(Piece("shine%d%s"%(i+1,"ab"[k]),"hair",ts,ts+.26,pos=run_,rot=RT(a),scale=lambda t,ts=ts:(.55*math.sin(PI*ramp(t,ts,ts+.26)),3.2,3.2),color=(1,1,1)))
        # click: every line opens into a full stroke
        t1=CLICK+.02*i; stroke(P_,"slash%d"%(i+1),"slash",t1,t1+.52,[(0,W),(.10,W),(.17,ICE),(.27,STEEL),(.35,NAVY)],t1+.17,pos=c,rot=(0,-(a+fl),AL),scale=[(t1,(.75,1,.35)),(t1+.05,(1.,1,1.15),"out"),(t1+.52,(1.10,1,.80))],edge=(W,ICE))
    # the pane of air slides apart along the cuts
    r=random.Random(4)
    for i,p in enumerate(PANES):
        c=Vector((sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p))); d=c.normalized() if c.length>.05 else Vector((0,-1)); k=r.uniform(.62,.98); t0=CLICK+.05; dl=r.uniform(.0,.12); t1=min(END,t0+.62+dl); sp=r.uniform(-35,35)
        def ps(t,c=c,d=d,k=k,t0=t0,dl=dl): x=t-t0; y=max(0,x-.16-dl); return tuple(UP@Vector((c.x+d.x*k*.55*eo(x/.22),-.10-.5*y,c.y+d.y*k*.45*eo(x/.22)-4.6*y*y)))
        P_.append(Piece("pane%d"%(i+1),"pane%d"%(i+1),t0,t1,pos=ps,rot=lambda t,sp=sp,t0=t0,dl=dl:(sp*1.2*max(0,t-t0-.16-dl),sp*max(0,t-t0-.1)*1.6,AL),scale=[(t0,1.),(t1-.2,.96),(t1,.55,"in2")],color=[(t0,W),(t0+.08,(.80,.92,1.)),(t0+.4,(.34,.58,1.))],a=[(t0,.9),(t0+.1,.62),(t1-.15,.5),(t1,.0)],tex="glass"))
    P_.append(Piece("click","prick",CLICK,CLICK+.12,pos=(-1.58,-.62,1.02),rot=(0,0,20),scale=[(CLICK,.2),(CLICK+.04,.62,"out"),(CLICK+.12,(.8,.8,.25))],color=[(CLICK,(1,1,1)),(CLICK+.12,(.6,.8,1))]))
    P_.append(Piece("hit","prick",CLICK+.03,CLICK+.16,pos=(1.42,-.55,1.25),rot=(0,0,AL),scale=[(CLICK+.03,.4),(CLICK+.08,1.25,"out"),(CLICK+.16,(1.5,1.,.5))],color=[(CLICK+.03,(1,1,1)),(CLICK+.16,(.45,.7,1))]))
    E.append(Emit("glints","glint",CLICK+.05,7,(1.0,-.5,1.3),box=(1.6,.8,1.4),spread=180,speed=(.2,.9),acc=(0,0,-1),life=(.16,.42),size=[(0,.08),(.3,.42),(1,0)],color=(1.,1.,1.),rot=(0,0),seed=3))
    return P_,E
# ---------------------------------------------------------------- mannequins
SHE=dict(pelvis=(14,0,-26),chest=(16,0,-22),head=(-20,0,34),uparmL=(34,-14,0),loarmL=(-62,0,-18),uparmR=(-30,0,38),loarmR=(-66,0,46),thighL=(-52,0,-6),shinL=(56,0,0),footL=(-8,0,0),thighR=(18,0,12),shinR=(30,0,0),footR=(-40,0,0))
C1=dict(pelvis=(8,0,20),chest=(6,0,34),head=(-6,0,-40),uparmL=(30,-24,0),loarmL=(-50,0,0),uparmR=(-150,34,0),loarmR=(-14,0,0),thighL=(-50,0,-6),shinL=(48,0,0),footL=(-6,0,0),thighR=(22,0,12),shinR=(22,0,0),footR=(-36,0,0))
C2=dict(pelvis=(16,0,-16),chest=(18,0,-34),head=(-18,0,40),uparmL=(36,-34,0),loarmL=(-40,0,0),uparmR=(-60,-10,50),loarmR=(-10,0,0),thighL=(-58,0,-6),shinL=(58,0,0),footL=(-8,0,0),thighR=(22,0,12),shinR=(26,0,0),footR=(-38,0,0))
C3=dict(pelvis=(10,0,26),chest=(8,0,46),head=(-8,0,-54),uparmL=(20,-40,0),loarmL=(-60,0,0),uparmR=(-84,62,0),loarmR=(-6,0,0),thighL=(-46,0,-6),shinL=(46,0,0),footL=(-6,0,0),thighR=(20,0,12),shinR=(20,0,0),footR=(-34,0,0))
SLW=dict(pelvis=(0,0,-8),chest=(4,0,-14),head=(14,0,8),uparmL=(16,-8,0),loarmL=(-58,0,-16),uparmR=(-34,6,34),loarmR=(-62,0,40),thighL=(-12,0,-5),shinL=(10,0,0),footL=(0,0,0),thighR=(4,0,6),shinR=(8,0,0),footR=(-6,0,0))
RUN1=dict(pelvis=(16,0,10),chest=(10,0,-14),head=(-18,0,0),uparmL=(40,-8,0),loarmL=(-80,0,0),uparmR=(-60,8,0),loarmR=(-80,0,0),thighL=(-66,0,0),shinL=(60,0,0),footL=(0,0,0),thighR=(26,0,0),shinR=(40,0,0),footR=(-20,0,0))
STOP=dict(pelvis=(-10,0,6),chest=(-8,0,-4),head=(4,0,0),uparmL=(-24,-30,0),loarmL=(-54,0,0),uparmR=(-10,34,0),loarmR=(-60,0,0),thighL=(-34,0,-5),shinL=(20,0,0),footL=(24,0,0),thighR=(12,0,6),shinR=(34,0,0),footR=(-30,0,0))
JOLT=dict(pelvis=(-20,0,4),chest=(-26,0,0),head=(-24,0,0),uparmL=(-40,-56,0),loarmL=(-24,0,0),uparmR=(-30,56,0),loarmR=(-20,0,0),thighL=(-20,0,-5),shinL=(40,0,0),footL=(0,0,0),thighR=(0,0,6),shinR=(40,0,0),footR=(-20,0,0))
KNEE=dict(pelvis=(6,0,4),chest=(26,0,0),head=(34,0,0),uparmL=(-14,-8,0),loarmL=(-20,0,0),uparmR=(-14,8,0),loarmR=(-20,0,0),thighL=(-12,0,-8),shinL=(98,0,0),footL=(40,0,0),thighR=(-8,0,8),shinR=(94,0,0),footR=(40,0,0))
HERO=[(0,SHE),(.24,SHE),(.33,C1,"out"),(.42,C1),(.51,C2,"out"),(.59,C2),(.68,C3,"out"),(.88,C3),(1.24,SLW),(2.9,SLW)]
FOE=[(0,GUARD),(.70,GUARD),(.86,RUN1),(1.02,mirror(RUN1)),(1.18,RUN1),(1.34,STOP,"out"),(CLICK+.02,STOP),(CLICK+.12,JOLT,"out"),(CLICK+.32,JOLT),(CLICK+.62,KNEE),(END,KNEE)]
if __name__=="__main__":
    R=main("hanging_cut",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero=Figure(look_mats(),"hero"); foe=Figure(foe_mats(),"foe"); steel,dark=m_solid(),m_solid(); PR={k:inst(pl.proto["x_"+k],k,steel if k=="blade" else dark,True) for k in("blade","grip","guard","case")}
        for k,c in(("blade",(.80,.84,.92)),("grip",(.10,.10,.14)),("guard",(.42,.36,.24)),("case",(.07,.07,.11))): P(PR[k],cr=c[0],cg=c[1],cb=c[2],a=1)
        def update(t,f):
            sh=[shake(t,x,.014,.12) for x in(.30,.47,.64)]+[shake(t,CLICK,.05,.3)]; sx,sz=sum(q[0] for q in sh),sum(q[1] for q in sh); k=sm(ramp(t,.9,CLICK))
            look(cam,(-2.9+sx,-6.9+.55*k,1.95+sz-.1*k),(.30+.14*k+sx*.5,0,1.10+sz*.5),35)
            yaw=lerp(90,-40,sm(ramp(t,.86,1.24))); hero.pose(poses(HERO,t),(-1.55+.18*sm(ramp(t,.24,.33))-.12*sm(ramp(t,.86,1.24)),-.35,0),math.radians(yaw))
            fx=lerp(4.3,1.72,sm(ramp(t,.66,1.34))*.7+.3*ramp(t,.66,1.34)) if t<CLICK+.02 else 1.72+.42*eo(ramp(t,CLICK+.02,CLICK+.4)); foe.pose(poses(FOE,t),(fx,.10,0),math.radians(-90)); foe.param(flash=.95 if CLICK+.03<=t<CLICK+.10 else 0)
            H=hero.M["pelvis"]@Matrix.Translation((.20,-.13,.05))@Matrix.Rotation(math.radians(-28),4,"X")@Matrix.Rotation(math.radians(90),4,"Z")      # scabbard mouth, x runs down its length
            if t<.24 or t>=CLICK: B=H
            elif t<1.10: B=hero.M["handR"]@Matrix.Translation((0,-.02,-.07))@Matrix.Rotation(math.radians(-90),4,"Z")@Matrix.Rotation(math.radians(24),4,"Y")
            else:
                sl=lerp(-.98,-.10,sm(ramp(t,1.22,1.62))) if t<CLICK-.04 else -.10*(1-ramp(t,CLICK-.04,CLICK)); T=H@Matrix.Translation((sl,0,0)); B0=hero.M["handR"]@Matrix.Translation((0,-.02,-.07))@Matrix.Rotation(math.radians(-90),4,"Z")@Matrix.Rotation(math.radians(24),4,"Y"); q=sm(ramp(t,1.10,1.22)); B=Matrix.LocRotScale(B0.translation.lerp(T.translation,q),B0.to_quaternion().slerp(T.to_quaternion(),q),None)
            PR["case"].matrix_world=H
            for n in("blade","grip","guard"): PR[n].matrix_world=B
            show(PR["blade"],.24<=t<CLICK); pl.update(t,cam)
            for n in PR: show(PR[n],n!="blade" or .24<=t<CLICK)
        run(s,update,a,FPS)
