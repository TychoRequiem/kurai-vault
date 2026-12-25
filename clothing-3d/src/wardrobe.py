from pieces import *
HEAD=(0,0,.6,.6);HR=.59;AP=perim(.5,.5,.1);S1=.5+0   # limb: outer side centre u=+1.0 (left limb)
def folds_leg(seed,z0,z1,n,amp,ang=(15,50)):return Folds(seed,AP).scatter(n,(z0,z1),ang,L=(.45,1.0),w=(.045,.085),amp=amp,bend=.5)
def hem(part,z,off,hp,w=.07,mat='dleather',t=.045,flat=(2,2),f=None):return (band(part,lambda s:0*s+z,w,off,hp,t=t,flat=flat,disp=None if f is None else (lambda u,zz,h:f(u,0*u+z,1. if h else 1.6))),mat)
def tail(p0,dirz,L,w0,w1,hp,seed=0,out=(0,1,0),side=(1,0,0),curl=.1,t=.025,sway=0.,fast=False):
    """hanging cloth tail as a wavy sheet"""
    n=(16,46) if hp else (2,7);G=[];out=np.array(out,float);side=np.array(side,float);p0=np.array(p0,float)
    for v in np.linspace(0,1,n[1]+1):
        row=[];w=w0+(w1-w0)*v
        for q in np.linspace(-1,1,n[0]+1):
            wv=(.03*np.sin(q*4.+seed+v*3)+.022*np.sin(q*8+v*5+seed*2))*(.3+v) if hp else .03*np.sin(q*4+seed+v*3)*(.3+v)
            row.append(p0+side*(q*w/2+sway*v)+out*(curl*(np.sin(min(v*7,1.57)) if fast else np.sin(v*2.6))+.06*np.sin(v*7+seed)*v+wv)+np.array([0,0,-L*v-.05*w*q*v]))
        G.append(row)
    return sheet(G,t)+(' | subsurf(levels=1)' if hp else '')
def ring(rad,z0,z1,bul,hp,seed=0,nf=9,amp=.035,tilt=0.,sq=(1.0,1.0),t=.05,nu=None):
    """soft wrapped cloth ring around the neck (rolled cross-section)"""
    U,V=(150,28) if hp else (16,4);U=nu or U;R=np.random.default_rng(seed);fo=[(R.uniform(0,6.28),R.uniform(.1,.9),R.uniform(.5,1.4),R.uniform(.05,.10),R.uniform(-.7,.7)) for _ in range(nf)];G=[]
    for v in np.linspace(0,1,V+1):
        row=[]
        for i in range(U):
            th=2*np.pi*i/U;d=0
            if hp:
                for (c,vv,L,w,sl) in fo:
                    a=(th-c+np.pi)%(2*np.pi)-np.pi;d+=amp*np.clip(1-(a/L)**2,0,1)*np.exp(-((v-vv-sl*a*.45)/w)**2)
            f=rad+bul*np.sin(np.pi*v)**.7+d;row.append((f*sq[0]*np.cos(th),f*sq[1]*np.sin(th),z0+(z1-z0)*v+tilt*np.sin(th)))
        G.append(row)
    return sheet(G,t,True)
# ---------------- shared ----------------
@piece('inner_torso','Torso',keep='top',tint='secondary',px=1.)
def _(hp):
    f=Folds(11,PT).scatter(14,(2.1,3.7),(20,60),amp=(.012,.026))
    return [(shell(T,[(4.06,0),(4.055,.02),(4.0,.035),(3,.035),(2.0,.04),(1.97,.02)],hp,f if hp else None,lz=None if hp else[4.06,4.02,3,1.97]),'dark_T')]
@piece('sleeve_long','LeftArm',keep='top',tint='secondary',mirror=True,cage=.14)
def _(hp):
    f=Folds(5,AP).scatter(9,(3.10,3.42),(5,30),L=(.5,1.1),w=(.05,.085),amp=(.03,.055)).scatter(6,(3.40,3.7),(30,60),amp=(.02,.035)).scatter(6,(2.4,2.75),(0,18),amp=(.018,.03),w=(.035,.05))
    return [(shell(ARM,[(4.07,.0),(4.065,.02),(4.0,.045),(3.6,.065),(3.25,.085),(3.02,.055),(2.45,.045),(2.33,.05),(2.31,.02)],hp,f,lz=None if hp else[4.07,4.03,3.6,3.4,3.22,3.06,2.7,2.31]),'dark_T'),hem(ARM,2.36,.055,hp,.07,'dark_T',.03,f=f)]
@piece('glove','LeftArm',mirror=True)
def _(hp):
    o=[(shell(ARM,[(2.45,.055),(2.42,.06),(2.2,.05),(2.13,.045),(2.12,.01)],hp,Folds(2,AP).scatter(7,(2.18,2.38),(0,25),amp=(.008,.018),w=(.03,.04)) if hp else None,lz=None if hp else[2.45,2.42,2.13,2.12]),'dleather')]
    o.append((band(ARM,lambda s:0*s+2.40,.085,.075,hp,t=.03),'leather'))
    o.append((patch(ARM,rectp(.68,1.32,2.17,2.35),.10,hp,(30,16),(2,1),t=.03,edge=.2,puff=.5),'metal'))
    if hp:o+=[p for u in(.75,1.25) for p in putall([("cyl(.022,.025,segs=14,axis=y) | bevel(all,.006,segs=2)",'brass')],ARM,u,2.26,.115)]
    return o
@piece('belt','Torso',px=1.1)
def _(hp):
    o=[(band(T,lambda s:0*s+2.10,.17,.195,hp,t=.045,flat=(2,1)),'leather')]
    o+=putall(buckle(.30,.24,hp,.04,.04),T,.02,2.10,.235)
    for u,w,h in((-.70,.36,.40),(.68,.30,.34),(BK-.62,.40,.40)):o+=putall(pouch(w,h,.20,hp,.46),T,u,2.02,.225)
    if hp:
        for z in(2.045,2.155):o+=[(e,'thread') for e in stitches([(-1.2,z),(1.2,z)],T,.222,L=.06,gap=.06,w=.016)]
        o+=[p for k in range(5) for p in putall([("cyl(.018,.02,segs=12,axis=y)",'dleather')],T,.24+.075*k,2.10,.215)][:2]
    return o
@piece('holster','LeftLeg',mirror=True)
def _(hp):
    o=[(band(LEG,lambda s:0*s+z,.075,.20,hp,t=.035),'dleather') for z in(1.62,1.38)]
    o+=putall(pouch(.44,.50,.17,hp,.36),LEG,1.0,1.46,.20)
    if hp:o+=putall(buckle(.12,.12,hp),LEG,.38,1.62,.23)+putall(buckle(.12,.12,hp),LEG,.38,1.38,.23)
    return o
# headband: cloth band, curved plate, knot and tails
@piece('headband','Head',tint='accent',px=1.35,cage=.14)
def _(hp):
    def wob(u,z,h):return .010*np.sin(u*5+z*30)+.008*np.sin(u*11-z*22) if h else 0
    zf=lambda s:4.77+.035*np.cos(2*np.pi*(s-.5))*-1
    o=[(band(HEAD,zf,.23,.050,hp,t=.035,r=HR,flat=(1,1),cor=5,disp=wob),'cloth_T')]
    pl=patch(HEAD,rectp(-.36,.36,4.695,4.925),.088,hp,(50,24),(6,1),t=.04,r=HR,edge=.10,puff=.35);o.append((pl,'metal'))
    if hp:
        for u in(-.31,.31):o+=[p for z in(4.74,4.88) for p in putall([("cyl(.020,.025,segs=14,axis=y) | bevel(all,.007,segs=2)",'brass')],HEAD,u,z,.10,r=HR)]
    o.append((f"sphere(.10,segs={24 if hp else 6},rings={16 if hp else 4}) | scale(1.15,.75,1.0) | move(0,.73,4.76)",'cloth_T'))
    for m,L,sd in((1,.92,1),(-1,.74,3)):o.append((tail((m*.07,.72,4.78),-1,L,.13,.22,hp,sd,side=(1,.0,0),curl=.27,sway=m*.24,fast=True),'cloth_T'))
    return o
# ---------------- academy student ----------------
@piece('tunic','Torso',keep='top',tint='primary',px=1.1,cage=.14)
def _(hp):
    f=Folds(21,PT).scatter(12,(2.45,3.1),(55,88),L=(.4,.8),w=(.05,.08),amp=(.025,.05)).scatter(8,(3.2,3.8),(20,60),amp=(.02,.035)).scatter(14,(1.98,2.1),(75,90),L=(.3,.5),w=(.05,.08),amp=(.03,.05))
    o=[(shell(T,[(4.085,0),(4.08,.03),(4.02,.075),(3.4,.095),(2.6,.115),(2.3,.10),(1.98,.15),(1.94,.15),(1.92,.05)],hp,f,lz=None if hp else[4.085,4.05,3.4,2.75,2.4,2.1,1.92],flat=(3,2)),'cloth_T')]
    o.append((patch(T,lambda A,B:(-.42+.84*B*0+.70*(1-B)-.0-.10+.12*A-.0,2.35+1.70*B),.125,hp,(8,80),(1,4),t=.03,edge=.3),'dleather'))
    for k,z in enumerate((3.55,3.05)):
        u=-.42+.70*(1-(z-2.35)/1.7)-.04
        o+=putall([(f"box(.26,.05,.05) | bevel(all,.018,segs={3 if hp else 1})",'cord'),(f"sphere(.05,segs={16 if hp else 6},rings={10 if hp else 4}) | move(.10,-.03,0)",'cord')],T,u,z,.16)
    o.append((patch(T,rectp(-.90,-.45,3.10,3.5),.135,hp,(30,30),(1,1),t=.02,edge=.1),'cloth_T'))
    return o
@piece('sleeve_short','LeftArm',keep='top',tint='primary',mirror=True,cage=.14)
def _(hp):
    f=Folds(23,AP).scatter(11,(3.1,3.7),(50,85),L=(.5,.9),w=(.05,.08),amp=(.03,.055))
    return [(shell(ARM,[(4.095,0),(4.09,.03),(4.02,.08),(3.6,.10),(3.15,.16),(3.05,.17),(3.03,.15),(3.03,.05)][:7]+[(3.10,.02)][:0],hp,f,lz=None if hp else[4.095,4.05,3.6,3.3,3.03]),'cloth_T'),hem(ARM,3.08,.18,hp,.085,'dleather',.045,f=f)]
@piece('sash','Torso',tint='accent',px=1.1,cage=.14)
def _(hp):
    f=Folds(31,PT).scatter(26,(2.12,2.42),(0,9),L=(.8,1.8),w=(.022,.035),amp=(.02,.04),bend=.08)
    o=[(shell(T,[(2.47,.08),(2.46,.14),(2.36,.18),(2.18,.18),(2.07,.15),(2.06,.08)],hp,f if hp else None,lz=None if hp else[2.47,2.36,2.16,2.06],step=.016),'cloth_T')]
    o.append((f"sphere(.15,segs={28 if hp else 7},rings={18 if hp else 5}) | scale(1.1,.7,1) | move(.55,-.74,2.26)",'cloth_T'))
    for m,L,sd in((1,.95,1),(-1,.75,4)):o.append((tail((.55+m*.08,-.76,2.24),-1,L,.17,.27,hp,sd,out=(0,-1,0),curl=.05,sway=m*.10),'cloth_T'))
    return o
@piece('shorts','LeftLeg',tint='secondary',mirror=True,cage=.14)
def _(hp):
    f=folds_leg(33,1.0,1.8,13,(.03,.055),(45,85))
    return [(shell(LEG,[(2.08,.02),(2.06,.05),(1.6,.09),(1.0,.17),(.93,.18),(.90,.16),(.90,.03)][:6],hp,f,lz=None if hp else[2.08,1.7,1.35,1.1,.90]),'dark_T'),hem(LEG,.955,.19,hp,.085,'dleather',.045,f=f)]
@piece('sandal','LeftLeg',mirror=True)
def _(hp):
    B=lambda e,n:e+(f' | bevel(all,{n},segs={4 if hp else 1})')
    o=[(B("box(1.14,1.30,.12,at=(.5,-.06,.03))",.045),'sole'),(B("box(1.10,1.24,.05,at=(.5,-.06,.105))",.02),'leather')]
    o.append((band(LEG,lambda s:0*s+.50,.15,.05,hp,t=.045),'dleather'));o.append((band(LEG,lambda s:.20+.10*np.cos(2*np.pi*(s-.5))+0*s,.16,.055,hp,t=.045),'dleather'))
    o.append((patch(LEG,rectp(-.10,.10,.14,.52),.10,hp,(12,30),(1,2),t=.03,edge=.25),'leather'))
    o+=putall(buckle(.15,.17,hp),LEG,.95,.50,.09)
    return o
@piece('satchel','Torso',px=1.1,cage=.12)
def _(hp):
    k=.20;pts=[(1.22,0,2.30),(1.21,.45,2.34),(1.0,.5+k+.02,2.48),(.2,.5+k,3.10),(-.55,.5+k,3.75),(-.72,.5+k-.05,4.05),(-.78,.25,4.16),(-.78,-.25,4.16),(-.72,-.5-k+.05,4.05),(-.55,-.5-k,3.75),(.2,-.5-k,3.02),(1.0,-.5-k-.02,2.40),(1.21,-.45,2.32),(1.22,0,2.30)]
    n=[(1,0,0),(1,.3,0),(.3,1,0),(0,1,0),(0,1,0),(0,.7,.7),(0,.1,1),(0,-.1,1),(0,-.7,.7),(0,-1,0),(0,-1,0),(.3,-1,0),(1,-.3,0),(1,0,0)]
    o=[(strap(pts,n,.15,.035,hp),'leather')]
    o+=[(f"({e}) | rot(0,0,180) | move(.35,.72,2.42)",m) for e,m in pouch(1.0,.78,.32,hp,.62,mat='leather')]
    o+=[(f"({e}) | rot(0,0,180) | move(.35,1.075,2.34)",m) for e,m in buckle(.16,.2,hp)]
    o.append((f"cyl(.10,.95,segs={28 if hp else 8},axis=x,at=(.35,.86,2.92)) | bevel(all,.03,segs={3 if hp else 1})",'paper'))
    for x in(.05,.65):o.append((f"torus(.10,.028,segs={24 if hp else 8},rings={10 if hp else 4}) | rot(0,90,0) | move({x},.86,2.92)",'dleather'))
    return o
@piece('kerchief','Torso',tint='accent',cage=.14)
def _(hp):
    o=[(ring(.66,3.97,4.20,.09,hp,41,12,.03,tilt=.02,sq=(1.03,.98)),'cloth_T')]
    G=[];n=(26,26) if hp else (4,3)
    for v in np.linspace(0,1,n[1]+1):
        w=.52*(1-v)+.03;G.append([(q*w,-.70-.03*np.sin(v*3)-.02*(1-abs(q))-(.018*np.sin(q*7+v*4) if hp else 0),4.10-.62*v-.05*abs(q)*(1-v)*-1) for q in np.linspace(-1,1,n[0]+1)])
    o.append((sheet(G,.03),'cloth_T'));return o
# ---------------- genin ----------------
@piece('jacket','Torso',keep='top',tint='primary',px=1.2)
def _(hp):
    f=Folds(51,PT).scatter(12,(2.35,3.0),(35,75),L=(.5,.9),w=(.05,.08),amp=(.025,.05)).scatter(9,(3.1,3.8),(20,60),amp=(.02,.04))
    o=[(shell(T,[(4.085,0),(4.08,.05),(4.02,.10),(3.5,.115),(2.7,.11),(2.25,.10),(1.98,.14),(1.95,.12)],hp,f,lz=None if hp else[4.085,4.05,3.5,2.9,2.5,2.2,1.95],flat=(3,2)),'canvas_T')]
    # V opening with dark under-layer, crossed left over right, thick facing
    o.append((patch(T,lambda A,B:((-.02-.42*B)+(.84*B+.04)*A,3.0+1.04*B),.125,hp,(30,40),(2,3),t=.02,edge=.02),'cloth'))
    wR=lambda z:np.interp(z,[2.1,3.0,4.05],[.55,.02,-.44]);wL=lambda z:np.interp(z,[2.1,2.6,3.0,4.05],[-.02,-.01,.02,.46])
    o.append((patch(T,lambda A,B:(wL(2.95+1.1*B)-.07+.15*A,2.95+1.1*B),.165,hp,(12,60),(1,3),t=.035,edge=.25),'dleather'))
    o.append((patch(T,lambda A,B:(wR(2.2+1.85*B)-.08+.16*A,2.2+1.85*B),.185,hp,(12,90),(1,4),t=.035,edge=.25),'dleather'))
    for z in(2.40,2.62):o+=putall([(f"box(.30,.04,.06) | bevel(all,.015,segs={3 if hp else 1})",'cord'),(f"torus(.05,.02,segs={16 if hp else 6},rings={8 if hp else 4}) | rot(90,0,0) | move(.16,-.01,0)",'cord')],T,float(wR(z))+.10,z,.205)
    for m in(1,-1):   # raised shoulder seam pads
        o.append((patch(T,rectp(m*.95-.16 if m>0 else -.98-.0,m*.95+.03 if m>0 else -.79,3.30,3.98),.155,hp,(16,50),(1,2),t=.03,edge=.12),'dleather'))
    return o
@piece('jacket_skirt','LeftLeg',tint='primary',mirror=True,cage=.14)
def _(hp):
    f=Folds(53,AP).scatter(12,(1.5,1.9),(65,90),L=(.4,.7),w=(.05,.09),amp=(.03,.05))
    n=(120,40) if hp else (10,3)
    o=[]
    for a0,a1 in((-.40,2.42),):
        o.append((patch(LEG,lambda A,B:(a0+(a1-a0)*A,1.38+.72*B),0,hp,(150,40),(11,3),t=.035,edge=.02,puff=0,disp=lambda U,Z,A,B,h:.13+.12*(1-B)**1.3+(f(U,Z,1. if h else 1.6))),'canvas_T'))
        o.append((patch(LEG,lambda A,B:(a0+(a1-a0)*A,1.36+.085*B),0,hp,(150,6),(11,1),t=.05,edge=.3,puff=0,disp=lambda U,Z,A,B,h:.265+f(U,Z*0+1.42,1. if h else 1.6)),'dleather'))
    return o
@piece('trousers_crop','LeftLeg',tint='secondary',mirror=True,cage=.14)
def _(hp):
    f=folds_leg(55,.95,1.7,16,(.03,.055),(15,60))
    o=[(shell(LEG,[(2.08,.02),(2.06,.05),(1.6,.08),(1.1,.13),(.92,.14),(.82,.09),(.76,.085),(.74,.04)],hp,f,lz=None if hp else[2.08,1.7,1.4,1.15,.95,.82,.74]),'dark_T')]
    for z in(.83,.79):o.append((band(LEG,lambda s:0*s+z,.05,.10,hp,t=.04) if hp or z>.8 else band(LEG,lambda s:0*s+.8,.05,.09,hp,t=.02),'cord'))
    return o
def wraps(part,z0,z1,n,off,hp,seed):
    R=np.random.default_rng(seed);o=[];st=(z1-z0)/n
    if not hp:return [(shell(part,[(z1,off*.4),(z1-.02,off+.035),(z0+.02,off+.035),(z0,off*.4)],hp,lz=[z1,z1-.02,z0+.02,z0]),'wrap')]
    o.append((shell(part,[(z1,off*.3),(z1-.02,off+.004),(z0+.02,off+.004),(z0,off*.3)],True),'wrap'))
    for i in range(n):
        zc=z0+st*(i+.5);a=R.uniform(.035,.07)*(1 if i%2 else -1);p=R.uniform(-.4,.4);w=st*1.25;q=R.uniform(0,6.28)
        o.append((band(part,lambda s:zc+a*np.sin(2*np.pi*(s-p)),w,off+.026*(i%2)+R.uniform(0,.012),hp,t=.028,disp=lambda u,z,h:.007*np.sin(u*9+z*40+q)+.006*np.sin(u*23+q)),'wrap'))
    return o
@piece('arm_wrap','LeftArm',mirror=True,cage=.14)
def _(hp):
    o=wraps(ARM,2.30,3.14,7,.04,hp,61);o.append((band(ARM,lambda s:0*s+3.12,.05,.075,hp,t=.035),'cord'));return o
@piece('shin_wrap','LeftLeg',mirror=True,cage=.14)
def _(hp):return wraps(LEG,.36,.86,4,.075,hp,63)
@piece('scarf','Torso',tint='accent',px=1.2,cage=.14)
def _(hp):
    o=[(ring(.67,3.90,4.20,.17,hp,71,16,.05,tilt=.02,sq=(1.05,1.0),t=.05),'cloth_T'),(ring(.65,4.10,4.40,.12,hp,72,14,.045,tilt=.05,sq=(1.03,1.0),t=.05),'cloth_T')]
    o.append((tail((-.42,.80,4.20),-1,1.75,.34,.50,hp,2,curl=.22,sway=-.16,t=.035),'cloth_T'));return o
@piece('pack','Torso',px=.9)
def _(hp):
    o=[(f"({e}) | rot(0,0,180) | move(.18,.62,2.92)",m) for e,m in pouch(.98,.86,.34,hp,.5,mat='leather')]
    o+=[(f"({e}) | rot(0,0,180) | move({.18+x},.95,2.74)",m) for x in(-.27,.27) for e,m in pouch(.32,.34,.12,hp,.45,mat='dleather')]
    o.append((f"cyl(.17,1.25,segs={32 if hp else 9},axis=x,at=(.18,.80,3.50)) | bevel(all,.05,segs={4 if hp else 1})",'wrap'))
    if hp:
        for sx in(-1,1):o.append((f"torus(.09,.016,segs=24,rings=8) | rot(0,90,0) | move({.18+sx*.625},.80,3.50)",'dleather'))
    for x in(-.2,.56):o.append((f"torus(.175,.032,segs={28 if hp else 9},rings={10 if hp else 4}) | rot(0,90,0) | move({x},.80,3.50)",'leather'))
    for m in(1,-1):
        o.append((strap([(m*.72,.66,2.55),(m*.72,.66,3.7),(m*.72,.60,4.03),(m*.72,.28,4.14),(m*.72,-.28,4.14),(m*.72,-.64,4.03),(m*.72,-.695,3.7),(m*.72,-.69,3.0),(m*.70,-.70,2.12)],[(0,1,0),(0,1,0),(0,.7,.7),(0,.1,1),(0,-.1,1),(0,-.7,.7),(0,-1,0),(0,-1,0),(0,-1,0)],.15,.04,hp),'leather'))
        o+=putall(buckle(.19,.15,hp),T,m*.72,3.55,.23)
    return o
# ---------------- chunin ----------------
@piece('shoulder_flap','LeftArm',keep='top',tint='primary',mirror=True,px=1.1)
def _(hp):
    o=[]
    for z1,z0,of in((3.80,3.36,.125),(4.12,3.66,.175)):
        top=z1>4;pr=([(z1,.0),(z1-.005,.06),(z1-.06,of-.03)] if top else [(z1,.05)])+[(z0+.2,of),(z0+.03,of+.02),(z0,of-.02)]
        q=lambda u,z,h:(.022*np.abs(np.sin(np.pi*(u-.1)/.36))**.6 if h else .015)
        o.append((shell(ARM,pr,hp,extra=q,lz=None if hp else ([z1,z1-.06,z0] if top else [z1,z0])),'canvas_T'));o.append(hem(ARM,z0+.035,of+.02,hp,.075,'dleather',.045))
    if hp:
        for u in(.55,1.0,1.45):o+=putall([("cyl(.03,.035,segs=16,axis=y) | bevel(all,.009,segs=2)",'brass')],ARM,u,3.88,.205)
    return o
@piece('armguard','LeftArm',mirror=True)
def _(hp):
    f=Folds(81,AP).scatter(6,(2.6,2.95),(0,20),amp=(.008,.015))
    o=[(shell(ARM,[(3.02,.05),(3.01,.125),(2.75,.12),(2.50,.105),(2.49,.05)],hp,f if hp else None,lz=None if hp else[3.02,3.01,2.50,2.49]),'leather')]
    o.append((patch(ARM,quadp((.62,2.53),(1.38,2.53),(1.44,2.98),(.56,2.98)),.165,hp,(40,30),(2,1),t=.035,edge=.12,puff=.5),'metal'))
    for z in(2.60,2.90):
        o.append((band(ARM,lambda s:0*s+z,.07,.145,hp,t=.05),'dleather'));o+=putall(buckle(.12,.12,hp),ARM,0.,z,.175) if hp else []
    return o
@piece('trousers','LeftLeg',tint='secondary',mirror=True,px=1.1,cage=.14)
def _(hp):
    f=folds_leg(91,.65,1.25,17,(.035,.065),(8,40)).scatter(8,(1.4,1.85),(30,70),amp=(.025,.045))
    o=[(shell(LEG,[(2.08,.02),(2.06,.05),(1.7,.08),(1.2,.10),(.92,.15),(.76,.15),(.68,.11),(.66,.04)],hp,f,lz=None if hp else[2.08,1.75,1.45,1.2,1.0,.85,.74,.66]),'dark_T')]
    return o
@piece('boot','LeftLeg',mirror=True)
def _(hp):
    f=Folds(93,AP).scatter(7,(.30,.55),(0,20),amp=(.012,.025),w=(.03,.05));sg=4 if hp else 1
    o=[(shell(LEG,[(.66,.05),(.65,.09),(.58,.095),(.3,.085),(.08,.09),(.05,.05)],hp,f if hp else None,lz=None if hp else[.66,.05]),'dleather')]
    o.append((f"box(1.26,1.42,.13,at=(.5,-.07,.03)) | bevel(all,.045,segs={sg})",'sole'))
    o.append((f"box(1.10,.36,.30,at=(.5,-.58,.22)) | bevel(all,.11,segs={5 if hp else 1})",'dleather'))
    for z in(.32,.52):
        o.append((band(LEG,lambda s:0*s+z,.085,.13,hp,t=.035),'leather'));o+=putall(buckle(.14,.14,hp),LEG,.55,z,.16) if hp or z>.5 else []
    o.append(hem(LEG,.64,.095,hp,.05,'leather',.04));return o
@piece('scroll_back','Torso',tint='accent',px=1.1)
def _(hp):
    y=1.0;z=2.62;sg=40 if hp else 10
    o=[(f"cyl(.215,1.36,segs={sg},axis=x,at=(0,{y},{z})) | bevel(all,.02,segs={2 if hp else 1})",'paper')]
    for m in(1,-1):
        o.append((f"cyl(.25,.10,segs={sg},axis=x,at=({m*.70},{y},{z})) | bevel(all,.03,segs={3 if hp else 1})",'dleather'));o.append((f"cyl(.10,.20,segs={sg//2 if hp else 7},axis=x,at=({m*.83},{y},{z})) | bevel(all,.035,segs={3 if hp else 1})",'brass'))
        o.append((f"cyl(.238,.11,segs={sg},axis=x,at=({m*.40},{y},{z}))"+(" | bevel(all,.012,segs=2)" if hp else ''),'leather'))
        o.append((strap([(m*.40,.66,z+.62),(m*.40,.70,z+.30),(m*.40,.80,z+.22)],[(0,1,0),(0,1,.1),(0,.8,.6)],.11,.04,hp),'leather'))
        if hp:o+=[(f"({e}) | rot(0,0,180) | move({m*.40},{y+.245},{z+.02})",k) for e,k in buckle(.15,.15,hp)]
    o.append((f"cyl(.232,.26,segs={sg},axis=x,at=(0,{y},{z}))"+(" | bevel(all,.01,segs=2)" if hp else ''),'cloth_T'))
    if hp:
        for x in(-.09,.09):o.append((f"torus(.236,.014,segs=40,rings=8) | rot(0,90,0) | move({x},{y},{z})",'thread'))
        for m in(1,-1):
            for k in range(8):t=k*np.pi/4;o.append((f"box(.05,.03,.03) | move({m*.77},{y+.19*np.cos(t):.4f},{z+.19*np.sin(t):.4f})",'brass'))
    return o
# ---------------- jonin ----------------
@piece('coat','Torso',keep='top',tint='primary',px=1.35)
def _(hp):
    f=Folds(101,PT).scatter(12,(2.3,3.0),(25,65),L=(.5,.9),w=(.05,.08),amp=(.022,.045)).scatter(8,(3.1,3.8),(20,60),amp=(.02,.035))
    o=[(shell(T,[(4.085,0),(4.08,.05),(4.02,.10),(3.5,.13),(2.8,.10),(2.35,.075),(2.0,.12),(1.96,.10)],hp,f,lz=None if hp else[4.085,4.05,3.5,2.9,2.4,2.15,1.96],flat=(3,2)),'canvas_T')]
    # laced lamellar breastplate, five overlapping rows
    for k in range(5):
        z0=2.42+.215*k;w=.60+.05*k;row=.20-.012*k*0+.02*(k%1)
        o.append((patch(T,lambda A,B:(-w+2*w*A,z0+.255*B),.185+.0*k,hp,(110,20),(4,1),t=.04,edge=.16,puff=.5,disp=(lambda U,Z,A,B,h:.045*(1-B)-.030*np.exp(-((((U+w)/(2*w/6))%1-.5)/.055)**2*0-((np.minimum(((U+w)/(2*w/6))%1,1-((U+w)/(2*w/6))%1))/.045)**2)) if hp else (lambda U,Z,A,B,h:.045*(1-B))),'metal'))
        if hp:
            for i in range(6):
                u=-w+2*w*(i+.5)/6
                for dx in(-.035,.035):o+=putall([("box(.026,.03,.10) | bevel(all,.009,segs=2)",'cord')],T,u+dx,z0+.185,.225)
    o.append((patch(T,lambda A,B:(-.86+1.72*A,3.50+.085*B),.235,hp,(80,8),(4,1),t=.04,edge=.25),'dleather'))
    # wide lapels
    for m in(1,-1):
        o.append((patch(T,(lambda A,B:(m*((.10+.36*B)+(.10+.26*np.sin(np.pi*np.clip(B*.9+.12,0,1)))*A),3.56+.50*B)) ,.19,hp,(40,40),(2,3),t=.045,edge=.08,puff=.5),'cloth_T'))
        o.append((patch(T,rectp(m*.86-.055,m*.86+.055,2.38,3.62),.165,hp,(10,60),(1,3),t=.035,edge=.3),'leather'));o+=putall(buckle(.18,.16,hp),T,m*.86,3.05,.20)
        o.append((patch(T,rectp(BK+m*.42-.05,BK+m*.42+.05,2.2,4.0),.15,hp,(10,60),(1,3),t=.03,edge=.3),'dleather'))
    # high winged collar
    nu,nv=(100,26) if hp else (14,3);G=[]
    for v in np.linspace(0,1,nv+1):
        row=[]
        for q in np.linspace(-1,1,nu+1):
            th=np.pi/2+q*np.pi*.80;bk=1-abs(q);h=.58+.10*np.cos(q*np.pi*.8)-.0;wing=.16*smooth(.6,1,abs(q))
            f_=.665+.15*v**1.6+wing*v;row.append(((f_+.03)*np.cos(th),f_*np.sin(th),3.99+h*v))
        G.append(row)
    o.append((sheet(G,.07)+(' | subsurf(levels=1)' if hp else ''),'canvas_T'))
    if hp:
        rim=[tuple(np.array(p)+np.array([0,0,.01])) for p in G[-1][::2]];o.append(("tube(["+','.join(pt(p) for p in rim)+"],r=.045)",'dleather'))
    return o
def coatpanel(u0,u1,seed,hp,L=1.50,flare=.20):
    f=Folds(seed,PT);R=f.rng
    for i in range(7):f.add(u0+(u1-u0)*(i+.5)/7+R.uniform(-.05,.05),1.15+R.uniform(-.15,.15),90+R.uniform(-7,7),1.9,R.uniform(.06,.10),R.uniform(.04,.075),0)
    n=(90,90) if hp else (7,6);dz=2.12
    D=lambda U,Z,B,h:.19+flare*(1-B)**1.15+f(U,Z,1. if h else 1.5)*smooth(1.0,.70,B)
    sz=lambda A,B:(u0+(u1-u0)*A+((A-.5)*.10*(1-B)),dz-L*(1-B))
    o=[(patch(T,sz,0,hp,n,(7,6),t=.04,edge=.02,puff=0,disp=lambda U,Z,A,B,h:D(U,Z,B,h)),'canvas_T')]
    if not hp:return o
    o.append((patch(T,lambda A,B:(lambda U,_:(U,dz-L+.10*B-.015))(*sz(A,B*.06)),0,hp,(90,6),(7,1),t=.06,edge=.3,puff=0,disp=lambda U,Z,A,B,h:D(U,Z,B*.06,h)),'dleather'))
    for a in((0,.07),(.93,1.)):o.append((patch(T,lambda A,B:sz(a[0]+(a[1]-a[0])*A,B),0,hp,(8,90),(1,6),t=.055,edge=.3,puff=0,disp=lambda U,Z,A,B,h:D(U,Z,B,h)),'dleather'))
    return o
@piece('coattail_front','Torso',tint='primary',mirror=True,cage=.14)
def _(hp):return coatpanel(.10,1.42,111,hp,1.28,.24)
@piece('coattail_back','Torso',tint='primary',mirror=True,cage=.14)
def _(hp):return coatpanel(1.50,BK-.03,113,hp,1.62,.26)
@piece('pauldron','LeftArm',keep='top',tint='primary',mirror=True,px=1.2)
def _(hp):
    o=[]
    for i,(z1,z0,of) in enumerate(((3.62,3.22,.15),(3.90,3.48,.215),(4.20,3.74,.28))):
        top=i==2;pr=([(z1,.0),(z1-.02,.12),(z1-.09,of-.06)] if top else [(z1,of-.08)])+[(z0+.2,of),(z0+.03,of+.04),(z0,of)]
        seg=lambda u,z,h:-.028*np.exp(-((((u-.1)/.25)%1-.5)/.10)**2) if h else 0
        o.append((shell(ARM,pr,hp,extra=seg,lz=None if hp else([z1,z1-.05,z1-.12,z0] if top else[z1,z0])),'canvas_T' if i!=1 else 'canvas_T'))
        o.append((band(ARM,lambda s:0*s+z0+.03,.075,of+.035,hp,t=.045,flat=(2,2)),'metal'))
        if hp:
            for u in np.arange(.225,4*.93,.25):
                for dx in(-.03,.03):o+=putall([("box(.024,.03,.13) | bevel(all,.009,segs=2)",'cord')],ARM,u+dx,z0+.16,of+.012)
    return o
@piece('bracer','LeftArm',mirror=True)
def _(hp):
    o=[(shell(ARM,[(3.12,.05),(3.11,.115),(2.75,.10),(2.45,.085),(2.44,.05)],hp,lz=None if hp else[3.12,2.44]),'leather')]
    for k in range(3):
        z0=2.46+.215*k;o.append((patch(ARM,lambda A,B:(.32+1.36*A,z0+.26*B),.135+.018*k,hp,(70,20),(5,1),t=.04,edge=.14,puff=.5,disp=lambda U,Z,A,B,h:.03*B),'metal'))
    for z in(2.56,2.98):
        o.append((band(ARM,lambda s:0*s+z,.07,.118,hp,t=.035),'dleather'));o+=putall(buckle(.13,.13,hp),ARM,-.25,z,.15) if hp else []
    return o
@piece('greave','LeftLeg',mirror=True)
def _(hp):
    o=[(patch(LEG,lambda A,B:(-.62+1.24*A,.62+.62*B),.215,hp,(60,40),(4,2),t=.05,edge=.08,puff=.5,disp=lambda U,Z,A,B,h:.05*(1-np.abs(2*A-1))),'metal')]
    o.append((patch(LEG,lambda A,B:(-.36+.72*A,1.16+(.36*B)*(1-.35*np.abs(2*A-1)**2)),.25,hp,(40,30),(4,2),t=.05,edge=.12,puff=.6,disp=lambda U,Z,A,B,h:.07*np.sin(np.pi*B)*(1-np.abs(2*A-1)**2)),'metal'))
    for z in(.76,1.10):o.append((band(LEG,lambda s:0*s+z,.08,.20,hp,t=.035),'dleather'))
    if hp:
        for u in(-.5,.5):o+=[p for z in(.70,.93,1.16) for p in putall([("cyl(.026,.03,segs=14,axis=y) | bevel(all,.008,segs=2)",'brass')],LEG,u,z,.25)]
    return o
@piece('cordbelt','Torso',tint='accent',px=1.1)
def _(hp):
    o=[];
    for z,of in((2.24,.17),(2.12,.18)):
        P_=PT;s=np.arange(240)/240 if hp else lp_s(T,.1,(2,1),2);g=surf(T,s,0*s+z,of,.1);g=np.vstack([g,g[:1]]);o.append(("tube(["+','.join(pt(p) for p in g)+f"],r={.075 if hp else .07},segs={14 if hp else 5})",'cord_T'))
    o+=putall([(f"cyl(.19,.07,segs={36 if hp else 10},axis=y) | bevel(all,.025,segs={3 if hp else 1})",'brass')]+([("torus(.13,.018,segs=32,rings=8) | rot(90,0,0) | move(0,-.04,0)",'metal'),("cyl(.05,.05,segs=20,axis=y,at=(0,-.04,0)) | bevel(all,.015,segs=2)",'metal')] if hp else []),T,0,2.18,.26)
    for m,L in((1,.85),(-1,.70)):
        q=np.linspace(0,1,20 if hp else 4);o.append(("tube(["+','.join(pt((.14+m*.05+m*.05*v,-.80-.03*np.sin(v*3),2.06-L*v)) for v in q)+f"],r=.045,segs={12 if hp else 5})",'cord_T'));o.append((f"cone(.085,.05,.20,segs={18 if hp else 6}) | move({.14+m*.10},-.80,{2.0-L})",'cord_T'))
    return o
@piece('blade_back','Torso',tint='accent',px=1.0)
def _(hp):
    e=[];sg=4 if hp else 1
    e.append((f"box(.20,.13,2.0,at=(0,0,-.55)) | bevel(all,.045,segs={sg})",'dleather'));e.append((f"box(.225,.155,.22,at=(0,0,-1.47)) | bevel(all,.04,segs={sg})",'brass'));e.append((f"box(.225,.155,.16,at=(0,0,.38)) | bevel(all,.03,segs={sg})",'brass'))
    e.append((f"cyl(.19,.06,segs={32 if hp else 8},at=(0,0,.50)) | bevel(all,.018,segs={2 if hp else 1})",'metal'));e.append((f"box(.15,.12,.85,at=(0,0,.95)) | bevel(all,.045,segs={sg})",'cloth_T'));e.append((f"box(.17,.14,.09,at=(0,0,1.40)) | bevel(all,.03,segs={sg})",'brass'))
    if hp:
        for k in range(9):
            for a in(38,-38):e.append((f"box(.20,.14,.035) | bevel(all,.012,segs=2) | rot(0,{a},0) | move(0,0,{.60+.087*k:.3f})",'cord'))
    for z in(-.1,-.9):e.append((f"box(.24,.17,.12,at=(0,0,{z})) | bevel(all,.03,segs={sg})",'leather'))
    o=[(f"({x}) | rot(0,-38,0) | move(.05,.80,3.02)",m) for x,m in e]
    o.append((strap([(1.05,-.60,2.55),(.6,-.735,2.9)],[(0,-1,0),(0,-1,0)],.12,.03,hp),'leather')) if False else None
    return o
# ---------------- mannequin-only props ----------------
def chunk(b,d0,d1,L,w,h=.6):     # one thick, blunt, faceted lock
    b=np.array(b,float);d0=np.array(d0,float);d1=np.array(d1,float);p=[b+(d0*t+(d1-d0)*t*t*.5)*L for t in np.linspace(0,1,5)]
    prof='['+','.join(pt((w*x,w*h*y)) for x,y in((1,0),(.45,1),(-.45,1),(-1,0),(-.45,-1),(.45,-1)))+']';return f"sweep({prof},[{','.join(pt(q) for q in p)}],scale_end=.22) | flat()"
def haircap():
    a=[(0,4.50),(.632,4.50)]+[(.632-.26+.26*np.cos(t),4.88+.26*np.sin(t)) for t in np.linspace(0,np.pi/2,7)];a[-1]=(0,5.14)
    return [("revolve(["+','.join(pt(p) for p in a)+"],segs=40) | cut(box(1.5,.9,.9,at=(0,-.62,4.50)))",'hair')]
@piece('hair_a','-')
def _(hp):
    o=haircap()
    for i in range(6):
        t=np.pi*(.06+.88*i/5);c,s_=np.cos(t),np.sin(t);o.append((chunk((c*.50,s_*.50,4.62),(c*.7,s_*.7,-.7),(c*.3,s_*.4,-1.3),.42,.24),'hair'))
    for i in range(7):
        t=2*np.pi*i/7+np.pi/2;c,s_=np.cos(t),np.sin(t);f=.5+.5*s_;o.append((chunk((c*.36,s_*.36,4.98),(c*.8,s_*.8+.1,.55),(c*.8,s_*.8+.5,.35),.36+.10*f,.27),'hair'))
    o.append((chunk((0,.05,5.05),(0,.4,.8),(0,1.1,.6),.42,.28),'hair'));return o
@piece('hair_b','-')
def _(hp):
    o=haircap()
    for i in range(6):
        t=np.pi*(.06+.88*i/5);c,s_=np.cos(t),np.sin(t);o.append((chunk((c*.50,s_*.50,4.66),(c*.6,s_*.6,-.8),(c*.2,s_*.3,-1.3),.46,.24),'hair'))
    for x,L in((-.42,.42),(-.15,.36),(.14,.40),(.42,.46)):o.append((chunk((x,-.42,5.02),(x*.4,-.55,-.2),(x*.3+.08,-.2,-1.5),L+.08,.21),'hair'))
    return o
# ---------------- original village emblems (own shared atlas "emblems") ----------------
def circ(x,y,r,n=28,a0=0,a1=360):return [(x+r*np.cos(np.radians(a)),y+r*np.sin(np.radians(a))) for a in np.linspace(a0,a1,n+(a1-a0<360))[:n+(a1-a0<360)]]
def arc(x,y,r,w,a0,a1,n=26):return circ(x,y,r+w/2,n,a0,a1)+circ(x,y,r-w/2,n,a0,a1)[::-1]
def rotp(P,a,c=(0,0)):a=np.radians(a);return [(c[0]+x*np.cos(a)-y*np.sin(a),c[1]+x*np.sin(a)+y*np.cos(a)) for x,y in P]
def cres(r,k,a,ph=52,n=26):   # crescent opening towards angle a
    f=np.radians(ph);ex,ey=r*np.cos(f),r*np.sin(f);ri=np.hypot(ex-k,ey);g=np.arctan2(ey,ex-k)
    return rotp([(r*np.cos(t),r*np.sin(t)) for t in np.linspace(f,2*np.pi-f,n)]+[(k+ri*np.cos(t),ri*np.sin(t)) for t in np.linspace(2*np.pi-g,g,n)[1:-1]],a)
def dune(y,w,p):
    X_=np.linspace(-.46,.46,25);top=[(x,y+.10*np.sin(4.2*x+p)) for x in X_];return [(x,yy-w*np.sqrt(max(.004,1-(x/.47)**2))) for x,yy in top]+top[::-1]
EMB=dict(
 leaf=[[(-.035,-.46),(.05,-.44),(.035,-.20),(-.03,-.20)]]+[[(.0+.10*np.cos(np.radians(a0)),-.26+.10*np.sin(np.radians(a0)))]+[(rr_*np.cos(np.radians(a)),-.26+rr_*np.sin(np.radians(a))) for a,rr_ in zip(np.linspace(a0,a1,7),(.60+k,.655+k,.68+k,.685+k,.68+k,.655+k,.60+k))]+[(.10*np.cos(np.radians(a1)),-.26+.10*np.sin(np.radians(a1)))] for a0,a1,k in((22,52,-.06),(56,86,.03),(94,124,.03),(128,158,-.06))],
 sand=[circ(.06,.24,.19,30),dune(-.02,.13,.4),dune(-.25,.12,1.0)],
 mist=[cres(.44,.14,0),cres(.27,.09,180),circ(0,0,.075,18)],
 stone=[[(-.44,-.30),(-.14,.36),(.02,.06),(.12,.20),(.44,-.30),(.30,-.30),(.11,.0),(.01,-.14),(-.13,.12),(-.31,-.30)],[(-.44,-.40),(.44,-.40),(.40,-.34),(-.40,-.34)]],
 cloud=[[(0,.46),(.09,-.10),(0,-.42),(-.09,-.10)],arc(0,-.02,.30,.075,-60,65),arc(0,-.02,.30,.075,115,240),arc(0,-.02,.44,.05,-35,38),arc(0,-.02,.44,.05,142,215)],
 sound=[[(-.05,-.44),(.05,-.44),(.05,-.12),(-.05,-.12)],arc(0,.10,.22,.09,178,362),[(-.265,.10),(-.175,.10),(-.175,.42),(-.265,.42)],[(.175,.10),(.265,.10),(.265,.42),(.175,.42)],arc(0,.10,.42,.05,-38,38),arc(0,.10,.42,.05,142,218)],
 rain=[rotp([(0,.44),(.085,.24),(.10,.15),(.06,.07),(0,.045),(-.06,.07),(-.10,.15),(-.085,.24)],a) for a in(0,120,240)]+[rotp([(-.02,.16),(.02,.16),(.02,.40),(-.02,.40)],a) for a in(60,180,300)],
 snow=[rotp([(0,.46),(.10,.30),(.03,.20),(.03,.04),(-.03,.04),(-.03,.20),(-.10,.30)],a) for a in range(0,360,60)],
 waterfall=[[(-.36,.40-k),(0,.18-k),(.36,.40-k),(.36,.26-k),(0,.04-k),(-.36,.26-k)] for k in(0,.25,.50)],
 whirlpool=[rotp([(x*.60+.03,y*.60+.21) for x,y in cres(.42,.16,-60)],a) for a in(0,120,240)],
 rogue=[arc(0,0,.36,.10,60,215),arc(0,0,.36,.10,245,395),rotp([(-.035,-.50),(.035,-.50),(.035,.50),(-.035,.50)],-35)])
def emb(v,s,d,hp):
    o=[]
    for P in EMB[v]:
        A=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)));P=P if A>0 else P[::-1]
        o.append(f"extrude2d([{','.join(pt((x*s,y*s)) for x,y in P)}],0,{d}) | rot(90,0,0)")
    return o
for _v in EMB:
    def _mk(v):
        @piece('badge_'+v,'Head',px=1.6)
        def _(hp):
            y=-.725;o=[(f"box(.34,.03,.225,at=(0,{y},4.81)) | bevel(all,.012,segs={3 if hp else 1})",'metal')]
            if hp:o+=[(f"({e}) | move(0,{y-.013},4.81)",'dleather') for e in emb(v,.225,.012,hp)]
            return o
        @piece('patch_'+v,'Torso',tint='primary',px=1.0)
        def _(hp):
            y=.665;z=3.50;o=[(f"cyl(.29,.05,segs={64 if hp else 16},axis=y,at=(0,{y},{z})) | bevel(all,.014,segs={3 if hp else 1})",'dark_T')]
            if hp:
                o+=[(f"({e}) | rot(0,0,180) | move(0,{y+.022},{z})",'wrap') for e in emb(v,.42,.020,hp)]
                o.append((f"torus(.262,.012,segs=64,rings=8) | rot(90,0,0) | move(0,{y+.026},{z})",'thread'))
            return o
    _mk(_v)
if __name__=='__main__':main(sys.argv[1:],view='iso')



