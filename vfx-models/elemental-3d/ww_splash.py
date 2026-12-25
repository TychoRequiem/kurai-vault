# SPLASH: real crowns of water (the fluid sheets of water_geo.py) drawn in the look of the water ball: python ww_splash.py <name> [test] [geo]
# geometry is made once per set (work\wwsplash), the drawing takes seconds. Sheet = ingame\wwsrc\<name>.png
import sys,os,math,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); GEO=H+r"\work\wwsplash"; os.makedirs(GEO,exist_ok=True)
O=np.array([0,0,5.0])
def sets(name):
    import water_geo as g
    if name=="waterBurst": # the ball bursts in the air: a bowl that opens up, a ring that flies out, a few threads
        return [g.crown(3,O+[0,0,-.35],(.05,-.12,1),120,13,10.6,9.6,g.T_H,.215,11,g=13,k=2.3,rb=.34,r00=.55,tb=(.66,.40),amp=.62,sf=.70,rd=(.09,.22),keep=.055),
                g.crown(8,O+[0,0,-.1],(.12,-.55,.55),84,11,12.5,4.6,g.T_H,.165,9,g=13,k=2.6,rb=.16,r00=.40,tb=(.52,.28),amp=.75,rd=(.08,.19),keep=.06),
                g.crown(21,O+[0,0,-.3],(-.1,-.3,-1),60,8,8.5,2.4,g.T_H,.15,7,g=10,k=2.6,rb=.3,r00=.5,tb=(.46,.26),amp=.6,rd=(.07,.16),keep=.06)]
    if name=="waterRise": # water thrown up from the ground: a loose crown with long fingers, base at the bottom of the picture
        return [g.crown(47,O+[0,0,-2.5],(.10,-.05,1),120,14,8.2,15.0,g.T_H,.225,8,g=25,k=1.7,rb=.22,r00=.45,tb=(.66,.36),amp=.85,sf=.85,rd=(.09,.22),keep=.05),
                g.crown(52,O+[0,0,-2.5],(-.18,-.1,1),70,9,3.6,17.5,g.T_H+.02,.20,5,g=27,k=1.5,rb=.3,r00=.3,tb=(.56,.32),amp=.9,sf=.9,rd=(.08,.18),keep=.05)]
    if name=="waveCrash": # the wave comes down: one low wide sheet of water jumps up along the lip, higher on one side, and falls back; the ground cuts it off
        L=[g.crown(3,O+[-.9,0,-2.8],(-.22,-.10,1),170,15,10.5,15.5,g.T_H,.17,13,g=22,k=1.7,tb=(.62,.38),amp=.72,rb=.3,r00=.8,keep=.006,rd=(.14,.26)),
           g.crown(8,O+[1.2,.2,-2.8],(.42,-.05,1),130,13,9.0,10.5,g.T_H+.01,.16,10,g=22,k=1.8,tb=(.56,.34),amp=.75,rb=.3,r00=.7,keep=.006,rd=(.13,.24))]
        for j,c in enumerate(L):
            n=len(c["rad"]); f=np.arange(n)/n*6.2832; m=np.ones(n)
            for at,w_,k_ in (((.9,.35,.75),(2.6,.30,.7),(4.3,.40,.8)),((1.7,.4,.75),(3.6,.35,.8),(5.6,.3,.7)))[j]: d=(f-at+math.pi)%6.2832-math.pi; m=m*(1-k_*np.exp(-(d/w_)**2))
            m=m*(1+.18*np.sin(f+j)+.12*np.sin(3*f+2.)); c["V"]=c["V"]*(.35+.65*m)[:,None,None]
        return L
    if name=="waveBreak": # the big wave comes down over its whole width: four crowns side by side, thrown forward and up, highest in the middle, the ends low; the ground cuts it off
        L=[g.crown(3,O+[-1.5,.1,-2.6],(-.16,-.12,1),170,14,11.5,24.0,g.T_H,.17,13,g=34,k=1.7,tb=(.60,.36),amp=.74,rb=.3,r00=.8,keep=.006,rd=(.13,.25)),
           g.crown(8,O+[1.5,.2,-2.6],(.20,-.05,1),150,14,10.5,21.5,g.T_H,.17,11,g=34,k=1.7,tb=(.56,.34),amp=.76,rb=.3,r00=.8,keep=.006,rd=(.13,.24)),
           g.crown(21,O+[-3.9,.1,-2.8],(-.50,-.05,1),110,12,8.5,12.5,g.T_H,.15,9,g=30,k=1.8,tb=(.50,.30),amp=.75,rb=.3,r00=.6,keep=.006,rd=(.11,.21)),
           g.crown(47,O+[3.9,.1,-2.8],(.55,-.05,1),110,12,8.5,11.0,g.T_H,.15,8,g=30,k=1.8,tb=(.50,.30),amp=.75,rb=.3,r00=.6,keep=.006,rd=(.11,.21))]
        for j,c in enumerate(L):                                                               # uneven: every crown is torn open in two or three places
            n=len(c["rad"]); f=np.arange(n)/n*6.2832; m=np.ones(n)
            for at,w_,k_ in (((.9,.35,.75),(2.6,.30,.7),(4.3,.40,.8)),((1.7,.4,.75),(3.6,.35,.8),(5.6,.3,.7)),((.5,.4,.7),(3.0,.4,.8)),((2.2,.4,.75),(4.8,.4,.8)))[j]: d=(f-at+math.pi)%6.2832-math.pi; m=m*(1-k_*np.exp(-(d/w_)**2))
            m=m*(1+.18*np.sin(f+j)+.12*np.sin(3*f+2.)); c["V"]=c["V"]*(.35+.65*m)[:,None,None]
        return L
    if name in("waterFoam","waterShot","waterSpout","waterSpring","waterTear"): return []
    if name=="waterOpen": # the three crowns of the clip the owner liked (water_geo C1-C3), axis along the flight, a good half as big, without the ground
        c1=g.crown(3,O+[0,0,-.05],(-.10,.16,-1),170,15,15.6,8.2,g.T_H,.150,15,g=0.,k=2.9,tb=(.52,.30),amp=.72,rb=.12,keep=.0045,rd=(.15,.27))
        c2=g.crown(8,O+[0,0,-.30],(.10,.22,-1),84,11,6.8,14.2,g.T_H,.135,8,g=0.,k=2.7,tb=(.46,.27),amp=.7,keep=.006,rd=(.13,.24))
        for c,gaps in ((c1,((.55,.34,.8),(2.35,.26,.7),(3.55,.42,.9),(5.2,.24,.75))),(c2,((1.4,.5,.8),(4.4,.6,.9)))):   # where the skin tears first: that leaves 4 uneven sheets
            n=len(c["rad"]); f=np.arange(n)/n*6.2832; m=np.ones(n)
            for at,w_,k_ in gaps: d=(f-at+math.pi)%6.2832-math.pi; m=m*(1-k_*np.exp(-(d/w_)**2))
            ax=np.array([-.10,.16,-1.]); ax/=np.linalg.norm(ax); side=c["rad"][:,0]; fwd=(c["V"]@ax)[...,None]*ax; c["V"]=(c["V"]-fwd)*(.88+.20*side+.12*np.sin(2*f+1.))[:,None,None]+fwd*(1.16-.44*side+.24*np.sin(3*f))[:,None,None]   # one side goes far ahead and stays narrow, the other opens wide: no umbrella
            m=m*(1+.20*np.sin(f+.8)+.12*np.sin(2*f+2.)); c["V"]=c["V"]*(.30+.70*m)[:,None,None]; c["tb"]=c["tb"]*(.42+.62*np.clip(m,0,1))[:,None]; c["r0"]=(c["r0"]*(.75+.35*np.clip(m,0,1)))[:,None]
        return [c1,c2]
RF=np.random.default_rng(77); FOAM=[(RF.uniform(-1.5,1.5),RF.uniform(-.7,.7),RF.uniform(-.8,.8),RF.uniform(1.0,3.6),RF.uniform(.38,.80),RF.uniform(0,.22)) for _ in range(26)]
# the hit of the ball: tongues of water shoot on in the direction of the flight (-z), uneven, three large ones; they neck into a few heavy drops
RT=np.random.default_rng(12)
TONG=[(1.30,.42,.75,7.6,.50,6),(-1.05,.34,1.0,6.3,.45,6),(2.75,.55,.85,5.4,.41,5),(.25,.85,.5,3.7,.27,2),(-2.15,.75,.5,4.1,.29,2),(3.6,1.05,.4,3.0,.22,2),(-.35,1.35,.4,2.7,.20,1),(1.9,1.55,.4,2.5,.18,1)]   # round the axis, off the axis, spread, speed, thickness, strands
TW=[(RT.uniform(0,6.28,4),RT.uniform(-1,1,3),RT.uniform(1.6,2.7)) for _ in TONG]; FLY=[(RT.uniform(0,6.28),RT.uniform(.15,1.25),RT.uniform(2.4,7.2),RT.uniform(.09,.21)) for _ in range(11)]
def shot(o,a,g):
    e=1-math.exp(-3.3*a); s=np.linspace(0,1,22)
    way=lambda th,off:np.array([math.cos(th)*math.sin(off),math.sin(th)*math.sin(off)*.8,-math.cos(off)])
    for (th,off,wide,v,rad,m),(p,w,nb) in zip(TONG,TW):
        d=way(th,off); sd=np.cross(d,[0,1,.2]); sd/=np.linalg.norm(sd); up=np.cross(sd,d); root=.55*g.ss(.22,.75,a); q=root+(1-root)*s
        for k in range(m):
            c=(k-(m-1)/2)/max(1,(m-1)/2) if m>1 else 0.; reach=v*e*(1-.22*c*c-.26*math.sin(p[0]+k*2.4)); far=reach*(.05+.95*q)
            P=O+d*far[:,None]+sd*(c*wide*.30*far*(.55+.45*q)+.13*far*np.sin(q*3.4+p[1]))[:,None]+up*(.20*w[1]*far*q+.10*far*np.sin(q*5+p[2]+k))[:,None]
            body=rad*(1.12-.35*a)*(.70+.30*np.sin(np.pi*np.clip(q*1.05,0,1)))*(1-.30*c*c)*(1-.90*q**1.15)*(1+.24*np.sin(q*10+p[1]+k*1.7)+.13*np.sin(q*23+p[2]*2+k))+rad*.10*np.exp(-((q-.95)/.05)**2); brk=2.1*g.ss(.34,.86,a)
            r=body*np.clip(1-brk*(.5+.5*np.cos(6.283*nb*q+p[3]+k*.9)),0,1)*(1-.75*g.ss(.62,.90,a)); t_=np.clip((q-.45)/.5,0,1); o.chain(P,r,np.clip(.15+.85*t_*t_*(3-2*t_),0,1)*(1-.75*g.ss(.28,.6,a)))
    for th,off,v,rad in FLY:
        if a>.12: d=way(th,off); p=O+d*v*e*1.12; o.add(p,p+d*.22*(1-a),rad*.75*(1-.8*g.ss(.6,.9,a)),rad*(1-.8*g.ss(.6,.9,a)),.12)
# a spout: a twisting column of water that shoots up out of the ground (z=.8), opens at the top like a fountain, thins out from below and comes down in drops
RS=np.random.default_rng(31); SW=[(RS.uniform(0,6.28),RS.uniform(.75,1.12),RS.uniform(.55,1.25),RS.uniform(0,6.28),RS.uniform(1.5,2.6)) for _ in range(9)]
def spout(o,a,g):
    G=.8; up=7.6*(1-math.exp(-8.5*a)); late=g.ss(.40,.95,a); drop=3.4*max(0,a-.34)**2; q=np.linspace(0,1,26); z=G+up*(late*.42+(1-late*.42)*q)
    thin=1-.80*g.ss(.28,.92,a); brk=1.9*g.ss(.42,.92,a); fan=g.ss(.08,.42,a)
    cx=.16*np.sin(q*5-9*a); cy=.12*np.cos(q*4-7*a)
    r=(.60*(1-.42*q)+.42*np.exp(-q*8)*(1-late))*thin*(1+.14*np.sin(q*13-22*a)); r=r*np.clip(1-brk*(.5+.5*np.cos(6.283*2.3*q+1.)),0,1)*np.clip((1-q)/.10,.25,1)
    o.chain(np.stack([cx,cy,z-drop*q],-1),r,np.clip(.10+.35*q+.8*np.exp(-q*14),0,1))
    for k,(p0,ln,ou,p1,nb) in enumerate(SW):                                                  # strands that wind round it and bend outwards at the top
        qq=q*ln; an=p0+3.3*qq-5.0*a; w=np.clip((qq-.52)/.6,0,1); rr=(.52*(1-.35*qq)+.40*np.exp(-qq*7))*(1-.35*late)+ou*2.6*fan*w**1.7
        zz=G+up*(late*.42+(1-late*.42)*qq)-1.7*fan*w**2.4*ou-drop*(1+w)
        b=(.25*(1-.72*q)+.03)*thin*(1+.25*np.sin(q*17+p1)); b=b*np.clip(1-brk*(.5+.5*np.cos(6.283*nb*q+p1)),0,1)
        t_=np.clip((q-.55)/.4,0,1); o.chain(np.stack([cx*np.minimum(qq,1)+rr*np.cos(an),cy+rr*np.sin(an),np.maximum(zz,G)],-1),b,(.12+.85*t_)*(1-.6*late))
    for k in range(9):                                                                        # what is pushed aside at the foot
        p0,ln,ou,p1,_=SW[k]; an=k*.698+.5*math.sin(p1); v=2.3+1.5*ou; e=1-math.exp(-4.5*a); h=np.linspace(.15,1,9); R_=.55+v*e*h*.75; Z=G+np.maximum(0,(2.3*ln*h*e*1.5-6.5*a*a*h)); f=(1-g.ss(.30,.62,a))
        if f>.05: o.chain(np.stack([R_*np.cos(an),R_*np.sin(an),Z],-1),(.24*(1-.7*h)+.03)*f,np.clip(h*1.1,0,1)*.9)
    for p0,ln,ou,p1,nb in SW:
        b=(a-.10)/.8
        if b>0: p=np.array([math.cos(p1)*(.5+2.6*ou*b),math.sin(p1)*(.5+2.2*ou*b),G+up*.8*ln+2.2*b-7.5*b*b]); o.add(p,p+[0,0,.10],.13*(1-.7*g.ss(.6,1,b)),.09,.1) if p[2]>G else None
# WELLSPRING: four strands wound into one rope of water, a wide foot of boiling foam, the head tips over to one side and falls apart in heavy drops
RL=np.random.default_rng(64); BOIL=[(k*2.399+RL.uniform(-.3,.3),RL.uniform(.55,1.75),RL.uniform(.34,.62),RL.uniform(0,6.28),RL.uniform(9,15)) for k in range(22)]
DROP=[(RL.uniform(.0,1.),RL.uniform(-.5,.5),RL.uniform(-.5,.5),RL.uniform(.4,2.6),RL.uniform(-.6,1.4),RL.uniform(.15,.30),RL.uniform(0,.10)) for _ in range(13)]
def spring(o,a,g):
    G=.8; q=np.linspace(0,1,34); L=8.6*(1-math.exp(-7.5*a))*(1+.10*math.sin(2.6*a)); tip=g.ss(.16,.62,a); gone=g.ss(.50,1.02,a)      # the water runs out from below: the foot of the column lets go first
    th=2.55*tip*np.clip((q-.50)/.50,0,1)**1.5+.10*np.sin(q*6-8*a); ds=L/(len(q)-1); X=np.concatenate([[0],np.cumsum(np.sin(th[1:]))*ds]); Z=np.concatenate([[0],np.cumsum(np.cos(th[1:]))*ds])
    ax=np.stack([X,.16*np.sin(q*5-7*a),G+Z-19.*max(0,a-.45)**2*(1.12-.30*q+.10*np.sin(q*17))],-1); tx,tz=np.sin(th),np.cos(th)
    split=g.ss(.40,.80,a); gather=.55+.45*math.sin(5*a+.6)
    wide=.50+1.05*np.exp(-q*7.5)*(1-.4*gone)+.34*np.clip((q-.45)/.55,0,1)**1.5+.10*np.sin(q*11-13*a)+.75*split*q                # waisted in the middle, open at the foot and at the head
    for k,(p0,ln,th_,wh) in enumerate(((0,1.,.40,.0),(1.15,.80,.27,.85),(2.35,.93,.36,.05),(3.55,.70,.24,.80),(4.55,.88,.33,.0),(5.45,.62,.21,.75))):
        u=q*ln; i_=u*(len(q)-1); at=np.stack([np.interp(i_,np.arange(len(q)),ax[:,c]) for c in range(3)],-1); tz_,tx_=np.interp(i_,np.arange(len(q)),tz),np.interp(i_,np.arange(len(q)),tx); wd=np.interp(i_,np.arange(len(q)),wide)*(1+.16*math.sin(k*2.3))
        w=p0+9.5*u**.85-15.*a; e1,e2=np.cos(w)*wd,np.sin(w)*wd; p=at+np.stack([e1*tz_,e2,-e1*tx_],-1); p[:,2]=np.maximum(p[:,2],G-.12)
        r_=th_*(1.25-.35*q)*np.clip((1-q)/.42,0,1)**.62*(1-.45*split)*np.clip((u-gone*.62+.06)/.10,0,1); wv=.5+.5*np.sin(q*(15+2.3*k)+k*1.7); r_=r_*np.clip(1+split*(.42-1.75*wv),0,1.45)*np.clip((p[:,2]-G)/.7*split+1-split,0,1)
        o.chain(p,r_+.012,np.clip(wh*(.55+.45*np.sin(q*15+k))+.45*np.exp(-u*10)+.35*np.clip((q-.8)/.2,0,1)*(k%2),0,1)*(1-.5*gone))
    core=(.40-.12*q)*np.clip((.86-q)/.30,0,1)*np.clip(1-1.6*split,0,1)*np.clip((q-gone*.62+.10)/.12,0,1); o.chain(ax,core+.005,.05*np.ones_like(q))
    out=g.ss(0,.18,a); sink=1-g.ss(.44,.74,a)
    if sink>.04:                                                                             # the foot boils: a closed ring of foam, higher and lower by turns, that sinks back
        f=np.linspace(0,6.2832,41); R=(.55+1.05*out)*(1+.10*a)*(1+.10*np.sin(3*f+2*a)+.06*np.sin(7*f-5*a)); hi=.5+.5*np.sin(5*f+9*a)*np.sin(2*f-4*a+1.)
        o.chain(np.stack([R*np.cos(f),R*np.sin(f),G+.10+.34*hi*sink],-1),(.30+.20*hi)*out*sink,.42+.30*hi)
        for p0,ra,rr_,p1,hz in BOIL[:15]:
            up=.5+.5*math.sin(p1+hz*a); R=(.45+.62*ra*out)*(1+.10*a); rr=rr_*(.45+.50*up)*out*sink; c=np.array([math.cos(p0+.9*a)*R,math.sin(p0+.9*a)*R,G+(.85-.36*ra)*up*sink]); o.add(c,c+[0,0,.10],rr,rr*.7,.40+.30*up)
    H=ax[-1]
    for b0,dx,dy,vx,vz,rad,f0 in DROP:                                                          # heavy drops out of the falling head, blue like the rest
        b=(a-.40-.22*b0)/.62
        if b<=0: continue
        i=int(20+13*b0); s=ax[i]+[dx*.5,dy*.8,0]; p=s+[vx*b*.75,dy*b,vz*b*.8-6.8*b*b]; r=rad*min(1,b*7)*(1-.5*g.ss(.75,1.,b)); v=np.array([vx*.05,0,.10+.34*b])
        if p[2]>G: o.add(p,p+v,r,r*.45,f0)
# the ball tears open: its own skin splits into 4 uneven sheets that go on along the flight (-z), curl outward, get holes with thick rims and pinch into drops
RB=1.40
SHEET=[(.35,1.02,1.00,.02,.52,1.75,1.00),(2.05,.80,.72,.07,.80,1.30,.80),(3.75,1.08,1.16,.00,.62,1.95,1.12),(5.30,.62,.62,.11,.95,1.05,.66)]   # middle, half width, length, opens at, opens to, curl, forward
RW=np.random.default_rng(5); BIG=[(RW.normal(size=3)*1.5,RW.uniform(0,6.28)) for _ in range(9)]; FIN=[(RW.normal(size=3)*4.2,RW.uniform(0,6.28)) for _ in range(9)]
BEND=[(RW.normal(size=3)*k*.7,RW.uniform(0,6.28),RW.normal(size=3)*(.8/k)) for k in (1.3,1.9,2.6,3.6) for _ in range(2)]
def tear(o,a,g):
    ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); NS,NT=54,62; s=np.linspace(0,1,NS); u=np.linspace(-1,1,NT)
    for j,(c0,hw,ln,t0,op,curl,fw) in enumerate(SHEET):
        q=float(np.clip((a-t0)/(1-t0),0,1)); e=1-math.exp(-3.4*q); k=float(ss(0,.42,q)); torn=float(ss(0,.16,q))
        lnv=ln*(1+.16*np.sin(u*3.1+j*2)+.10*np.sin(u*7.3+j)); out=1.35-(1.35-op)*ss(0,.38,s)+curl*ss(.48,1.,s)**1.3
        psi=((np.pi/2-np.pi*s)*(1-k)+out*k)[:,None]; L=np.pi*RB*((1-k)+k*lnv*(.66+.62*e))[None,:]; ds=1/(NS-1)
        x=np.cumsum(np.cos(psi)*L*ds,0)-RB+1.05*fw*e; rr=np.abs(np.cumsum(np.sin(psi)*L*ds,0))+.02
        th=c0+hw*u[None,:]*(1-.18*k*s[:,None])*(1+.06*(1-k))+.35*k*(s[:,None]**2)*math.sin(j*2.4+1)
        X=np.stack([rr*np.cos(th),rr*np.sin(th),-x],-1); d=sum(b*np.sin(X@f+p+2*a)[...,None] for f,p,b in BEND); X=O+X+d*.26*k*(.2+s[:,None,None])
        an=c0+hw*u; S_=np.stack(np.broadcast_arrays(s[:,None]*2.6-.3*a,np.cos(an)*1.5,np.sin(an)*1.5),-1)
        big=sum(np.sin(S_@f+p) for f,p in BIG)/6; fin=sum(np.sin(S_@f+p) for f,p in FIN)/6
        lobe=.5+.5*np.sin(an*8+2*np.sin(an*3)+j)[None,:]
        edge=np.minimum((1-np.abs(u))[None,:]*hw*(.55+.9*s[:,None]),(1-s[:,None])*2.2-.75*float(ss(.18,.5,q))*lobe)
        root=.50*float(ss(.12,.75,q))
        if q>.12: edge=np.minimum(edge,(s[:,None]-root)*2.4+(1-float(ss(.12,.3,q)))*3)
        hole=.80-1.30*float(ss(.16,1.02,q))*(.62+.5*s[:,None])+.62*big+.25*fin
        v=(1-torn)*1.+torn*np.minimum(edge+.22*big+.14*fin,hole)
        rim=(1-ss(.05,.30,v))*torn; thin=.034-.016*float(ss(.1,.6,q)); late=float(ss(.45,.95,q))
        r_=thin+rim*(.052+.055*np.clip(.5+fin,0,1)+.075*late*np.clip(.4+big+.6*fin,0,1)); r_=np.where(v<=0,0,r_)*(1-.8*float(ss(.84,1.,q)))
        fo=np.clip(rim*(.42+.55*fin)+.10,0,1); ok=v>0; m=ok[:-1]&ok[1:]
        if m.any(): o.add(X[:-1][m],X[1:][m],np.maximum(r_[:-1][m],.024),np.maximum(r_[1:][m],.024),((fo[:-1]+fo[1:])/2)[m])
def extra(name,o,a,g):
    if name=="waterTear": tear(o,a,g)
    if name=="waterSpout": spout(o,a,g)
    if name=="waterSpring": spring(o,a,g)
    if name=="waterShot": shot(o,a,g)
    if name=="waterFoam": # a lump of churning foam that boils up, rolls and sinks back
        for x,y,vx,vz,rad,t0 in FOAM:
            b=(a-t0)/(.86-t0)
            if not 0<b<1: continue
            p=O+[x+vx*b*1.1,y,-1.5+vz*b*(1-b)*1.9]; r=rad*math.sin(math.pi*min(1,b*1.02))**.6*(1-.35*b); o.add(p,p+[vx*.12,0,.02],r,r*.8,.62)
    if name=="waterRow": # what is left of the wave: low tongues that jump up along a line and fall flat
        pass
TE=dict(T=.93,a0=.0,R=0,W=10.6,O=8.)
SPEC=dict(waterTear=dict(TE,mid=-.25,fw=(0,1,0)),waterTearOut=dict(TE,mid=0,geo="waterTear",fw=(.0,.17,-.985)),waterOpen=dict(TE,T=.56,R=1.45,mid=-.25,fw=(0,1,0)),waterOpenOut=dict(TE,T=.56,mid=0,geo="waterOpen",fw=(.0,.17,-.985)),waveCrash=dict(T=.56,a0=.06,R=0,W=12.8,mid=1.0),waveBreak=dict(T=.52,a0=.13,R=0,W=15.6,mid=1.6,ha=0.),waterSpring=dict(T=.98,a0=.045,R=0,W=11.2,mid=.75,ha=0.),waterSpout=dict(T=.98,a0=.035,R=0,W=10.4,mid=.55),waterShot=dict(T=.84,a0=.085,R=1.35,W=9.6,mid=-1.75),waterOut=dict(T=.84,a0=.085,R=1.35,W=9.6,mid=0,geo="waterShot",fw=(.10,.16,-1.)),waterBurst=dict(T=.86,a0=.078,R=1.42,W=10.6),waterRise=dict(T=.74,a0=.05,R=0,W=8.8,mid=.95),waterFoam=dict(T=.84,a0=.06,R=0,W=6.4,mid=-.5))
def build(job):
    global O
    name,i,a=job; import water_geo as g; S=SPEC[name]; O=np.array([0,0,8.0 if name in("waterShot","waterTear","waterOpen") else 5.0]); C=sets(name)
    def prims(t):
        o=g.P(); R=S["R"]*(1-(g.ss(.03,.19,a) if name=="waterOpen" else g.ss(.02,.24,a)))
        if R>.05: o.add(O,O+[0,0,.01],R,R,.05)
        for c in C: g.crown_prims(dict(c,r0=c["r0"]*(1-.72*g.ss(.29,.50,a)),r00=c["r00"]+(.30*g.ss(.0,.10,a)*(1-g.ss(.12,.4,a)) if c is C[0] else 0)) if name=="waterOpen" else c,t,o)
        extra(name,o,a,g)
        return o.get()
    g.prims=prims; g.ball=lambda t:(O,0.,1.)
    r=g.field(g.T_H+a,.062)
    if r is None: return i
    F,Q,lo,h=r
    if name in("waveCrash","waveBreak"): F=np.maximum(F,(O[2]-2.7-(lo[2]+h*np.arange(F.shape[2])))[None,None,:])
    if name=="waterSpring": F=np.maximum(F,(.8-(lo[2]+h*np.arange(F.shape[2])))[None,None,:])
    np.savez(f"{GEO}\\{name}{i:02d}.npz",F=np.clip(F,-.6,.6).astype('f4'),Q=np.clip(Q*({"waterOpen":.62,"waveCrash":.58,"waveBreak":1.15}.get(name,1)),0,1).astype('f4'),lo=lo,h=h); return i,F.shape
FS="""
in vec2 uv;uniform vec3 eye,lo,span;uniform mat3 cam;uniform sampler3D vol,tex;uniform float u,h,hal;
float M(vec3 p){vec3 i=floor(p-.5),w=fract(p-.5);w=w*w*w*(w*(w*6.-15.)+10.);return texture(tex,(i+w+1.)/128.).r-.5;}
float S(vec3 p){return M(p)+.5*M(mat3(.00,.8,.60,-.80,.36,-.48,-.60,-.48,.64)*p*2.1+7.7);}
float S3(vec3 p){return S(p)+.27*M(p.zxy*4.3+3.1);}
vec2 F(vec3 p){vec3 q=(p-lo)/span;if(any(lessThan(q,vec3(0)))||any(greaterThan(q,vec3(1))))return vec2(.35,0);return texture(vol,q).rg;}
void main(){vec3 rd=normalize(cam*vec3(uv-.5,3.));vec3 sum=vec3(0);float tr=1.,near=9.;
vec3 t0=(lo-eye)/rd,t1=(lo+span-eye)/rd,a=min(t0,t1),b=max(t0,t1);float t=max(max(a.x,a.y),a.z)-.3,hi=min(min(b.x,b.y),b.z)+.3;
if(t<hi){int layer=0;bool inside=false;
for(int i=0;i<900;i++){if(t>hi||tr<.03||layer>4)break;vec3 p=eye+rd*t;vec2 f=F(p);float d=f.x;near=min(near,d);
 if(!inside&&d<0.){vec2 e=vec2(h*.9,0);vec3 nn=vec3(F(p+e.xyy).x-F(p-e.xyy).x,F(p+e.yxy).x-F(p-e.yxy).x,F(p+e.yyx).x-F(p-e.yyx).x);nn/=max(length(nn),1e-4);
  float th=0.;for(int k=1;k<14;k++)th+=.09*clamp(.5-F(p+rd*float(k)*.09).x/h*.5,0.,1.);
  float ndv=max(0.,-dot(nn,rd)),fine=S3(p*2.3+vec3(0,0,-u*3.)),s=S(p*1.1+vec3(0,0,-u*2.));
  vec3 c=mix(vec3(.025,.36,.98),vec3(.002,.060,.36),smoothstep(.10,.95,th));c+=vec3(.0,.11,.26)*max(0.,nn.z);
  float rim=smoothstep(.62,.86,1.-ndv+.16*fine);
  float foam=smoothstep(.50,.80,f.y+.75*fine+.18*nn.z);
  float line=smoothstep(.035,.0,abs(s+.18*fine))*smoothstep(.12,.4,th)*smoothstep(-.1,.2,S(p*.8+9.));
  vec3 rf=reflect(rd,nn);float hl=smoothstep(.90,.95,dot(rf,normalize(vec3(-.35,.45,.82))));
  vec3 fo=mix(vec3(.42,.95,1.35),vec3(1.9,2.1,2.15),smoothstep(-.45,.35,nn.z*.6-nn.x*.35+.9*fine));
  c=mix(c,fo,clamp(foam*.97,0.,1.));c=mix(c,vec3(1.8,2.05,2.15),clamp(rim*.8*(1.-foam)+line*.13*(1.-foam)+hl,0.,1.));
  float al=clamp(mix(.62,.95,smoothstep(.05,.7,th))+max(rim,max(foam,hl))*.4,0.,1.);
  sum+=tr*al*c;tr*=1.-al;inside=true;layer++;}
 if(inside&&d>.01)inside=false;
 t+=inside?.035:max(.012,d*.75);}}
float ha=hal*exp(-max(near,0.)*9.)*pow(clamp(1.-near/.34,0.,1.),1.5)*(1.-smoothstep(.08,.22,u))*tr;sum+=ha*vec3(1.2,1.7,1.9);tr*=1.-ha;
color=vec4(sum,1.-tr);}
"""
def calm():                                                                              # the owner plays on this machine: low priority, wait while memory is short
    import ctypes
    class M(ctypes.Structure): _fields_=[("n",ctypes.c_ulong),("load",ctypes.c_ulong)]+[(k,ctypes.c_ulonglong) for k in "abcdefg"]
    ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x40)
    for _ in range(60):
        m=M(); m.n=ctypes.sizeof(M); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        if m.b>1.0e9: return
        time.sleep(2)
    sys.exit("memory stays under 1 GB")
if __name__=="__main__":
    calm()
    import multiprocessing as mp
    name=sys.argv[1]; test="test" in sys.argv; S=SPEC[name]; n=16; A=[S["a0"]+(S["T"]-S["a0"])*(i/(n-1))**1.12 for i in range(n)]
    one=[int(q[1:]) for q in sys.argv if q[0]=="#"]; pick=one or ([1,3,5,7,9,11,13,15] if test else list(range(n))); t0=time.time()
    if "geo" in sys.argv or not os.path.exists(f"{GEO}\\{S.get('geo',name)}15.npz"):
        for i in pick: calm(); build((S.get("geo",name),i,A[i]))
        print("geo",round(time.time()-t0,1),"s")
    sys.argv=["x"]; import ww_src as w; from ww_src import ctx,quad,np,cv2; w.ss_=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
    P=ctx.program(vertex_shader=quad,fragment_shader='#version 330\nout vec4 color;\n'+FS); q=ctx.vertex_array(P,[]); P['tex'].value=2; P['vol'].value=3; P['hal'].value=S.get('ha',.05)
    W,mid,px=S.get("W",11.5),S.get("mid",.1),1024; fw=np.array(S.get("fw",(0,1,-.14)),float); fw/=np.linalg.norm(fw); up=np.array([0,1.,0] if "fw" in S and "O" not in S else [0,0,1.]); shape_=S.get("geo",name); O=np.array([0,0,8.0 if shape_ in("waterShot","waterTear","waterOpen") else 5.0]); up-=fw*up.dot(fw); up/=np.linalg.norm(up); rt=np.cross(fw,up); eye=O+up*mid-fw*W*3
    small=lambda g_:cv2.resize(g_,(1800,1800*g_.shape[0]//g_.shape[1]),interpolation=cv2.INTER_AREA); out=[]
    for i in pick:
        z=np.load(f"{GEO}\\{shape_}{i:02d}.npz"); F,Q,lo,h=z["F"],z["Q"],z["lo"],float(z["h"]); sh=F.shape
        T=ctx.texture3d(sh,2,np.stack([F,Q],-1).transpose(2,1,0,3).astype('f4').tobytes(),dtype='f4'); T.filter=(w.gl.LINEAR,)*2; T.repeat_x=T.repeat_y=T.repeat_z=False; T.use(3); w.tex.use(2)
        P['lo'].value=tuple(lo-h*.5); P['span'].value=tuple(np.array(sh)*h); P['h'].value=h; P['u'].value=A[i]; P['eye'].value=tuple(eye); P['cam'].write(np.array([rt,up,fw],'f4').tobytes())
        fb=ctx.simple_framebuffer((px,px),4,dtype='f4'); fb.use(); fb.clear(); q.render(w.gl.TRIANGLE_STRIP,vertices=4); a=np.frombuffer(fb.read(components=4,dtype='f4'),'f4').reshape(px,px,4)[::-1]; fb.release(); T.release()
        a=cv2.resize(a,(512,512),interpolation=cv2.INTER_AREA)
        if "O" in S:                                                                           # begins as the ball of the flight itself; its tail runs into it
            x=A[i]/S["T"]; g_=1-w.ss_(.03,.17,x); a=a*w.ss_(.0,.10,x); back=name.endswith("Out")
            if g_>0:
                w.put('veilK',.16 if back else 1.); b=w.render(3,1024,(.985,-.17,0) if back else (0,0,-1),(0,1,0) if back else (-1,0,0),mid,W,1.2+x*.3,0,turn=6+x*1.5,L=.30)
                if not back: y=(.5-(np.arange(512)+.5)/512)*W+mid; e_=1.+4.6*(1-x/.17); b=b*(1-w.ss_(e_-3.0,e_+.5,y))[:,None,None]
                a=b*g_+a*(1-b[...,3:]*g_)
        out.append(a*(1-max(0,(i-12)/3.4)))
    C,Al=zip(*[w.paint(a) for a in out]); Al=w.soft("Burst",Al)
    if test:
        s=[w.over(c,a,b) for b in (w.SKY,w.SOIL) for c,a in zip(C,Al)]; cv2.imwrite(w.OUT+f"\\{name}_test.jpg",(small(w.grid(s,len(s) if one else 4))*255).astype(np.uint8)[...,::-1])
    else:
        w.save(name,C,Al); s=[w.over(c,a,w.SKY if (i//4+i)%2 else w.SOIL) for i,(c,a) in enumerate(zip(C,Al))]; cv2.imwrite(f"{w.OUT}\\{name}.jpg",(cv2.resize(w.grid(s),(1200,1200),interpolation=cv2.INTER_AREA)*255).astype(np.uint8)[...,::-1])
    print("done",round(time.time()-t0,1))



