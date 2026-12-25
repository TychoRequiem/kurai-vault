"""Special places inside the walls (2026-12-23): graveyard, clan yard walls + gate, shrine yard, stone garden, plaza inlay, climbing wall, playground.
interiors-style kit: blender grounds.py prev|export [names] -> chk_g_*.jpg / groundkit.glb + pos_groundkit.json. Front = -Y, ground z=0."""
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import fields
from fields import *
import halls, interiors
from halls import stroke, spin, merge
def slab(k,m,x,y,z,s,r=(0,0,0),b=.1,c=1.0): k.box(m,(x,y,z),s,r,b,c)
def moss(k,x,y,z,r): ball(k,'veg2',x,y,z,r,.25,7)
def grave(k,x,y,kind,rot=0,fl=True):
    g=Kit('g'); w=U(.92,1.08); slab(g,'stone',0,0,.25,(2.6*w,2.6,.6),(0,0,U(-2,2)),.12); slab(g,'stone',0,.15,.8,(1.9*w,1.8,.55),(0,0,U(-2,2)),.1,1.05)
    if kind==0: slab(g,'stone',0,.2,2.45,(1.05,.95,2.9),(U(-2,2),U(-2,2),U(-3,3)),.14,1.1)
    elif kind==1: g.ring('stone',[(.85,1.0),(.9,2.4),(.78,3.0),(.45,3.35),(0,3.45)],10,(0,.2),2,[.8,1.05,1.1,1.1,1.1])
    elif kind==2: slab(g,'stone',0,.2,2.0,(1.7,.5,2.2),(U(-3,1),0,U(-3,3)),.2,1.08); slab(g,'stone',0,.2,3.2,(2.0,.75,.35),(0,U(-3,3),0),.12,.95)
    else: slab(g,'stone',0,.2,1.7,(1.2,1.1,1.3),(0,0,3),.12,1.05); slab(g,'stone',0,.2,2.6,(1.9,1.7,.4),(0,0,3),.14,.95); g.ring('stone',[(.6,2.8),(.62,3.3),(.25,3.75),(0,3.95)],8,(0,.2),2)
    if kind in(0,2): y0=-.29 if kind==0 else -.07; [slab(g,'cutd',0,y0,2.9-i*.45,(.42-.1*(i%2),.04,.12)) for i in range(3)]
    if fl:
        for s in(-1,1): g.ring('stone',[(.16,.95),(.2,1.45),(0,1.45)],7,(s*.72,-.75),1); [g.tube('veg',[(s*.72,-.75,1.4),(s*.72+a,-.75+b,2.0)],[.04,.02],4) for a,b in((-.12,0),(.1,.08))]; [ball(g,m,s*.72+a,-.75+b,2.05+c,.13,.8,6) for a,b,c,m in((-.13,0,.02,'cloth2'),(.12,.08,-.03,('bloomr','fruit_b','cloth2')[random.randrange(3)]))]
        g.ring('bronze',[(.18,.95),(.28,1.2),(.24,1.2),(0,1.1)],9,(0,-.75),1); [g.tube('trimcloth',[(a,-.75,1.15),(a*1.3,-.75,1.65)],.018,3) for a in(-.06,.05)]
    for _ in range(2): moss(g,U(-1.3,1.3),U(-1.2,1.2),.45,U(.2,.4))
    spin(k,g,rot,x,y,0)
def graveyard():
    k=Kit('graveyard'); random.seed(61)
    for r in range(3):
        for i in range(5):
            if (r,i) in((0,2),(1,2),(2,2)): continue
            grave(k,-9.6+i*4.8+U(-.3,.3),-2.2+r*5.2+U(-.3,.3),(r*2+i*3)%4,U(-5,5),(r+i)%3!=1)
    for i in range(7): slab(k,'stone',U(-.25,.25),-9.6+i*2.15,.12,(3.0+U(-.4,.4),1.9,.35),(0,0,U(-5,5)),.12,U(.9,1.08))
    # tall old memorial at the end of the path
    slab(k,'stone',0,8.6,.5,(6.2,4.2,1.1),(0,0,1),.18); slab(k,'stone',0,8.8,1.4,(4.6,3.0,.8),(0,0,-1),.16,1.05); slab(k,'stone',0,9.0,5.0,(2.8,1.1,6.6),(-1,0,1),.3,1.1); stroke(k,(0,8.38,6.1),1.1,[(-.1,-1.0),(-.7,-.45),(-.8,.1),(-.45,.65),(.55,1.05)],.14,.1,'cutd'); stroke(k,(0,8.38,6.1),1.1,[(.55,1.05),(.75,.35),(.6,-.3),(-.1,-1.0)],.1,.14,'cutd'); stroke(k,(0,8.38,6.1),1.1,[(-.3,-1.45),(-.1,-1),(.4,.75)],.14,.07,'cutd'); [slab(k,'cutd',a,8.40,3.9-.4*j,(.7,.04,.1)) for a in(-.65,.65) for j in range(5)]
    k.tube('rope',[(-1.5,8.3,7.55),(0,8.15,7.25),(1.5,8.3,7.55)],[.14,.2,.14],7); [k.poly('cloth2',[V((a,8.1,7.25)),V((a+.35,8.1,7.25)),V((a+.45,8.05,6.5)),V((a+.1,8.05,6.5))],[(0,0)]*4,1) for a in(-1.0,-.15,.7)]
    for s in(-1,1): k.ring('stone',[(.9,0),(.95,.5),(.45,.8),(.4,2.4),(.9,2.9),(.95,3.1)],8,(s*4.4,7.2),2); slab(k,'stone',s*4.4,7.2,3.75,(1.3,1.3,1.2),b=.1); slab(k,'paper',s*4.4,7.2,3.75,(1.34,.7,.7)); slab(k,'paper',s*4.4,7.2,3.75,(.7,1.34,.7)); k.ring('stone',[(1.35,4.3),(1.3,4.55),(.4,5.1),(.2,5.4),(0,5.55)],8,(s*4.4,7.2),2)
    # low fence and entrance posts
    P=[(-2.6,-9.8),(-12.4,-9.8),(-12.4,11.4),(12.4,11.4),(12.4,-9.8),(2.6,-9.8)]
    for (a,b) in zip(P,P[1:]):
        n=max(1,round(math.dist(a,b)/3.5)); pts=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n+1)]
        for x,y in pts: slab(k,'stone',x,y,.95,(.6,.6,2.1),(0,0,U(-6,6)),.1)
        for z in(.95,1.65): k.beam('timber',(*a,z),(*b,z+U(-.05,.05)),.2,.24,.04)
    for s in(-1,1): k.beam('timber',(s*2.6,-9.8,-.4),(s*2.6,-9.8,7.2),.6,.6,.08)
    k.beam('timber',(-3.8,-9.8,6.6),(3.8,-9.8,6.6),.5,.6,.08); k.beam('tile',(-4.2,-9.8,7.4),(4.2,-9.8,7.4),1.8,.35,.12); k.beam('trim',(-4.0,-9.8,7.08),(4.0,-9.8,7.08),1.1,.3,.06)
    # washing stand with ladles and buckets
    slab(k,'stone',9.2,-7.0,.9,(3.4,1.8,1.8),b=.2); slab(k,'water',9.2,-7.0,1.83,(2.7,1.2,.08)); [bucket(k,6.6,-7.4+i*1.3,0,.5,.8) for i in range(2)]; [k.tube('bamboo',[(8.3+i*1.2,-7.7,1.95),(8.6+i*1.2,-6.2,2.0)],.06,5) for i in range(2)]; return k
def cap(k,x0,x1,z,d=1.9):
    k.box('timber',((x0+x1)/2,0,z),(x1-x0,1.3,.3),bev=.05,grain=(1,0,0))
    for s in(-1,1): k.quad('tile',[(x0,s*d/2,z+.12),(x1,s*d/2,z+.12),(x1,0,z+.95),(x0,0,z+.95)][::-s],1); k.quad('tile',[(x0,s*d/2,z+.02),(x1,s*d/2,z+.02),(x1,s*.5,z+.12),(x0,s*.5,z+.12)][::s],.7)
    k.tube('tile',[(x0,0,z+1.0),(x1,0,z+1.0)],.2,8); [k.tube('tile',[(x0+.4+i*(x1-x0-.8)/max(1,round((x1-x0)/1.5)),s*d/2-s*.02,z+.18),(x0+.4+i*(x1-x0-.8)/max(1,round((x1-x0)/1.5)),0,z+1.02)],.13,6) for s in(-1,1) for i in range(round((x1-x0)/1.5)+1)]
    for x in(x0,x1): q=[V((x,-d/2,z+.05)),V((x,d/2,z+.05)),V((x,0,z+.97))]; k.poly('tile',q if x==x1 else q[::-1],[(0,0)]*3,.7)
def cwall():
    k=Kit('cwall'); random.seed(62); L=12; k.box('stone',(0,0,.6),(L,1.4,1.9),bev=.12); k.box('plaster',(0,0,3.2),(L-.1,.9,3.6)); [k.box('timber',(x,0,3.2),(.45,1.15,3.7),bev=.06) for x in(-L/2+.25,0,L/2-.25)]; k.box('trim',(0,0,2.0),(L-.5,1.02,.25),grain=(1,0,0)); cap(k,-L/2,L/2,5.05); return k
def cgate():
    k=Kit('cgate'); random.seed(63)
    for s in(-1,1): k.box('stone',(s*3.6,0,.35),(1.7,1.9,.9),bev=.15); k.beam('timber',(s*3.6,0,.5),(s*3.6,0,9.6),.95,.95,.1); k.beam('timber',(s*3.6,1.9,.0),(s*3.6,1.9,7.6),.6,.6,.08); k.beam('timber',(s*3.6,0,6.9),(s*3.6,1.9,6.9),.4,.5,.05); k.beam('timber',(s*3.6,-2.0,9.2),(s*3.6,2.6,9.2),.45,.6,.06)
    k.beam('timber',(-4.9,0,8.4),(4.9,0,8.4),.7,.9,.1); k.beam('timber',(-4.6,0,9.7),(4.6,0,9.7),.6,.6,.08); k.box('trim',(0,-.38,9.0),(6.2,.25,1.0),bev=.05,grain=(1,0,0))
    for s in(-1,1):
        q=[(-5.8,s*3.2,9.5),(5.8,s*3.2,9.5),(5.8,0,12.0),(-5.8,0,12.0)]; k.quad('tile',q[::-s] if s<0 else q,1) if False else k.quad('tile',q if s<0 else q[::-1],1); q2=[(x,y,z-.35) for x,y,z in q]; k.quad('timber',q2[::-1] if s<0 else q2,.7)
        [k.tube('tile',[(-5.6+i*1.4,s*3.22,9.6),(-5.6+i*1.4,0,12.05)],.17,6) for i in range(9)]; k.beam('timber',(-5.8,s*3.15,9.3),(5.8,s*3.15,9.3),.2,.35,.04)
        for x in(-5.8,5.8): q3=[V((x,s*3.2,9.15)),V((x,s*3.2,9.5)),V((x,0,12)),V((x,0,11.6))]; k.poly('trim',q3 if (s<0)==(x<0) else q3[::-1],[(0,0)]*4,1)
    for x in(-5.75,5.75): q=[V((x,-2.6,9.6)),V((x,2.6,9.6)),V((x,0,11.7))]; k.poly('plaster',q if x>0 else q[::-1],[(0,0)]*3,1)
    k.tube('tile',[(-6.1,0,12.1),(6.1,0,12.1)],.34,9); [k.disc('tile',(s*6.1,0,12.1),(s,0,0),.55,.25,10) for s in(-1,1)]
    k.disc('trim',(0,-.62,8.95),(0,-1,0),1.15,.2,20); k.ring  # round plate with the family mark: three pine needles over water
    [stroke(k,(0,-.75,8.95),.85,[(0,-.2),(a*.5,.35),(a*.75,.85)],.13,.05,'cloth2') for a in(-1,0,1)]; stroke(k,(0,-.75,8.95),.85,[(-.8,-.45),(-.4,-.3),(0,-.48),(.4,-.3),(.8,-.45)],.12,.12,'cloth2'); stroke(k,(0,-.75,8.95),.85,[(-.55,-.8),(-.2,-.66),(.15,-.82),(.55,-.68)],.1,.1,'cloth2')
    for s in(-1,1):  # open door leaves
        g=Kit('d'); [g.box('timber',(-1.55+.62*i-.0,0,4.4),(.6,.28,7.2),bev=.05,grain=(0,0,1),col=U(.85,1.05)) for i in range(6)]; [g.box('iron',(0,-.18,z),(3.6,.1,.35),bev=.03) for z in(1.8,6.9)]; spin(k,g,s*82,s*3.05,2.0,0)
        lantern(k,s*2.4,-.9,7.2,.8); k.tube('iron',[(s*2.4,-.9,8.2),(s*2.4,-.3,8.5)],.05,5)
    k.box('stone',(0,-.2,.1),(6.0,3.6,.35),bev=.1); return k
def shrineyard():
    k=Kit('shrineyard'); random.seed(64)
    for s in(-1,1): k.ring('stone',[(.95,0),(.95,.6),(.7,.8)],10,(s*4.2,0),2); k.tube('trimcloth',[(s*4.3,0,.4),(s*4.0,0,11.6)],[.55,.46],12)
    k.beam('trimcloth',(-5.2,0,9.0),(5.2,0,9.0),.55,.7,.06); k.beam('trimcloth',(-6.2,0,11.7),(6.2,0,11.7),.75,.8,.08); k.tube('cutd',[(-7.0,0,12.75),(-3.5,0,12.35),(0,0,12.25),(3.5,0,12.35),(7.0,0,12.75)],[.38,.45,.48,.45,.38],8); k.box('cutd',(0,-.1,10.35),(1.2,.7,2.2),bev=.06); k.box('bronze',(0,-.47,10.35),(.7,.06,1.2))
    P=[(-3.9,-.45,8.1),(-2,-.6,7.3),(0,-.65,7.0),(2,-.6,7.3),(3.9,-.45,8.1)]; k.tube('rope',P,[.16,.32,.42,.32,.16],9)
    for x,z in((-2.4,7.2),(-.8,6.75),(.8,6.75),(2.4,7.2)): q=[(0,0),(.4,-.5),(.05,-.5),(.45,-1.05),(.1,-1.05),(.5,-1.6)]; [k.poly('cloth2',[V((x+a,-.75,z+b)),V((x+a+.3,-.75,z+b)),V((x+c+.3,-.78,z+d)),V((x+c,-.78,z+d))],[(0,0)]*4,1) for (a,b),(c,d) in((q[0],q[1]),(q[2],q[3]),(q[4],q[5]))]
    for i in range(6): slab(k,'stone',U(-.2,.2),1.6+i*1.9,.1,(4.2+U(-.4,.4),1.7,.32),(0,0,U(-4,4)),.12,U(.9,1.08))
    for s in(-1,1):   # two sitting stone hounds
        x,y=s*4.6,8.2; slab(k,'stone',x,y,.8,(2.0,2.4,1.7),(0,0,s*3),.18); k.ring('stone',[(.75,1.6),(.85,2.1),(.62,3.0),(.45,3.6),(0,3.8)],10,(x,y+.25),1,[.85,1,1.05,1.05,1.05]); ball(k,'stone',x,y-.1,4.05,.55,1,10); k.tube('stone',[(x,y-.35,3.95),(x,y-.95,3.85)],[.33,.2],8); [k.tube('stone',[(x+a*.28,y+.05,4.4),(x+a*.42,y+.1,5.0)],[.2,.04],6) for a in(-1,1)]; [k.tube('stone',[(x+a*.36,y-.35,3.1),(x+a*.38,y-.7,1.65)],[.24,.2],7) for a in(-1,1)]; k.tube('stone',[(x,y+.9,1.8),(x,y+1.25,2.6),(x-s*.2,y+1.1,3.3)],[.3,.32,.1],7); k.tube('trimcloth',[(x+.52*COS(a),y-.05+.5*SIN(a),3.55) for a in[2*math.pi*i/12 for i in range(13)]],.12,6); k.poly('trimcloth',[V((x-.42,y-.62,3.5)),V((x+.42,y-.62,3.5)),V((x,y-.72,2.75))],[(0,0)]*3,1)
    x,y=-9.4,6.6  # rack with wooden wish plaques
    for s in(-1,1): k.beam('timber',(x+s*2.9,y,-.3),(x+s*2.9,y,6.0),.4,.4,.05)
    k.beam('tile',(x-3.6,y,6.4),(x+3.6,y,6.4),1.9,.3,.1); k.beam('timber',(x-3.2,y,6.05),(x+3.2,y,6.05),.6,.35,.05)
    for j in range(3): z=5.1-j*1.35; k.beam('timber',(x-2.9,y,z),(x+2.9,y,z),.16,.18,.02); [(k.poly('cutl',[V((x-2.4+i*.72+dx,y-.14-.06*(i%2),z+dz)) for dx,dz in((-.3,-1.0),(.3,-1.0),(.3,-.42),(0,-.2),(-.3,-.42))],[(0,0)]*5,U(.85,1.08)),k.poly('cutl',[V((x-2.4+i*.72+dx,y-.09-.06*(i%2),z+dz)) for dx,dz in((-.3,-1.0),(.3,-1.0),(.3,-.42),(0,-.2),(-.3,-.42))][::-1],[(0,0)]*5,.7),k.tube('trimcloth',[(x-2.4+i*.72,y-.12,z-.24),(x-2.4+i*.72,y-.1,z+.1)],.03,3)) for i in range(7) if (i*3+j*5)%8!=0]
    slab(k,'stone',9.0,6.6,.95,(3.8,2.4,1.9),b=.25); slab(k,'water',9.0,6.6,1.92,(3.0,1.6,.08)); k.tube('bamboo',[(10.9,7.4,3.4),(9.3,6.8,2.8)],.17,8); k.beam('timber',(10.9,7.4,-.2),(10.9,7.4,3.9),.35,.35,.05); [k.tube('bamboo',[(8.0+i*.6,5.5,2.0),(8.2+i*.6,7.5,2.05)],.055,5) for i in range(3)]; return k
def zen():
    k=Kit('zen'); random.seed(65); A,B=13,9
    k.box('linen2',(0,0,.12),(2*A-.6,2*B-.6,.3)) if False else None
    k.box('gravel',(0,0,.1),(2*A-.8,2*B-.8,.36))
    R=[(-6.5,2.2,2.3),(4.8,-2.6,2.6),(8.2,4.2,1.7)]
    for (x,y,r) in R:
        for j in range(4): q=r+.55+j*.55; k.ring('gravel2',[(q,.27),(q+.14,.36),(q+.28,.27)],30,(x,y),1)
        n=random.randrange(3,5)
        for i in range(n): a=i*2.4+U(-.3,.3); s=r*U(.38,.62); hh=U(1.0,2.4) if i else 3.4*r/2.3; k.ring('stone',[(s*1.05,.0),(s*1.1,hh*.3),(s*.85,hh*.75),(s*.4,hh),(0,hh*1.02)],8,(x+(COS(a)*r*.45 if i else 0),y+(SIN(a)*r*.45 if i else 0)),2,[.75,.95,1.05,1.1,1.1])
        [ball(k,'veg2',x+r*.95*COS(a),y+r*.95*SIN(a),.28,U(.35,.6),.45,8) for a in(0.6,2.2,3.9)]
    for i in range(14):
        y=-B+1.0+i*1.23; seg=[]; x=-A+.9
        while x<=A-.9:
            if all(math.dist((x,y),(a,b))>r+2.85 for a,b,r in R): seg.append(x)
            else:
                if len(seg)>2: k.box('gravel2',((seg[0]+seg[-1])/2,y,.29),(seg[-1]-seg[0],.22,.1))
                seg=[]
            x+=.4
        if len(seg)>2: k.box('gravel2',((seg[0]+seg[-1])/2,y,.29),(seg[-1]-seg[0],.22,.1))
    for a,b in(((-A,-B),(A,-B)),((A,-B),(A,B)),((A,B),(-A,B)),((-A,B),(-A,-B))):
        n=round(math.dist(a,b)/2.4)
        for i in range(n): t=(i+.5)/n; hor=a[1]==b[1]; slab(k,'stone',a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,.3,((2.3,.8,.85) if hor else (.8,2.3,.85)),(0,0,U(-3,3)),.14,U(.88,1.08))
    k.box('timber',(-1,-B-1.9,1.55),(9,1.7,.3),bev=.08,grain=(1,0,0)); [k.box('timber',(-1+x,-B-1.9,.7),(.4,1.4,1.5),bev=.05) for x in(-3.6,0,3.6)]
    x,y=-10.6,-6.2; k.ring('stone',[(1.3,0),(1.4,.9),(1.15,1.0),(1.0,.75),(0,.7)],12,(x,y),2); k.disc('water',(x,y,.85),(0,0,1),1.05,.05,12); [k.beam('timber',(x+s*.35+1.9,y,-.2),(x+s*.35+1.9,y,2.2),.18,.18,.03) for s in(-1,1)]; k.tube('bamboo',[(x+3.1,y,2.35),(x+.5,y,1.35)],.2,9); k.tube('bamboo',[(x+3.0,y+.02,-.2),(x+3.0,y+.02,3.4)],.16,8); k.tube('bamboo',[(x+3.05,y,3.1),(x+2.3,y,2.75)],.12,7); return k
def inlay():
    """leaf mark of the village laid in the plaza, flush with the paving"""
    k=Kit('inlay'); random.seed(66); n=40
    for r0,r1,m,c in((13.2,14.6,'stone',.75),(11.6,13.1,'plinth',1.0)):
        for i in range(n):
            a,b=2*math.pi*(i+.03)/n,2*math.pi*(i+.97)/n; P=[V((r*COS(t),r*SIN(t),.2)) for r,t in((r0,a),(r1,a),(r1,b),(r0,b))]; k.poly(m,P,[(p.x/4,p.y/4) for p in P],c*U(.88,1.08)); Q=[V((r1*COS(a),r1*SIN(a),.2)),V((r1*COS(a),r1*SIN(a),-.4)),V((r1*COS(b),r1*SIN(b),-.4)),V((r1*COS(b),r1*SIN(b),.2))]; k.poly(m,Q,[(0,0),(0,.2),(.4,.2),(.4,0)],.7)
    def ring(r,c):
        for i in range(n): a,b=2*math.pi*i/n,2*math.pi*(i+1)/n; P=[V((0,0,.17)),V((r*COS(a),r*SIN(a),.17)),V((r*COS(b),r*SIN(b),.17))]; k.poly('trimstone',P,[(p.x/5,p.y/5) for p in P],c)
    ring(13.2,1.0)
    def band(P,w0,w1,z=.21):
        L=halls.curve([(*p,0) for p in P],7) if False else P
        N=[]; 
        for i in range(len(L)): d=V((L[min(i+1,len(L)-1)][0]-L[max(i-1,0)][0],L[min(i+1,len(L)-1)][1]-L[max(i-1,0)][1],0)).normalized(); w=w0+(w1-w0)*i/(len(L)-1); N.append((V((L[i][0]-d.y*w,L[i][1]+d.x*w,z)),V((L[i][0]+d.y*w,L[i][1]-d.x*w,z))))
        for (a,b),(c,d) in zip(N,N[1:]): k.poly('plaster',[b,d,c,a],[(p.x/4,p.y/4) for p in(b,d,c,a)],U(.93,1.03))
    s=8.6; A=[(-.1,-1.0),(-.42,-.78),(-.68,-.48),(-.82,-.12),(-.76,.22),(-.5,.58),(-.1,.85),(.55,1.05)]; B=[(.55,1.05),(.72,.7),(.77,.35),(.72,0),(.55,-.4),(.28,-.75),(-.1,-1.0)]; C=[(-.38,-1.32),(-.1,-1.0),(-.02,-.6),(.08,-.1),(.24,.35),(.42,.75)]
    f=lambda P:[(x*s,y*s+1) for x,y in P]; band(f(A),.75,.6); band(f(B),.6,.75); band(f(C),.95,.35,.215); band(f([(-.03,-.6),(-.25,-.32),(-.5,-.12)]),.4,.2,.212); band(f([(.02,-.4),(.25,-.22),(.45,-.1)]),.4,.2,.212); band(f([(.1,.0),(-.12,.25),(-.35,.4)]),.35,.18,.212); band(f([(.18,.2),(.35,.3),(.5,.33)]),.35,.18,.212); return k
def climb():
    k=Kit('climb'); random.seed(67); W,H=14,15
    for x in(-W/2,0,W/2): k.beam('timber',(x,.6,-.6),(x,.6,H+.8),.75,.75,.08); k.beam('timber',(x,6.2,-.4),(x,1.0,H*.72),.5,.5,.06)
    for i in range(12): k.box('timber',(0,0,.7+i*1.22),(W+.6,.45,1.18),(0,0,0),.06,U(.82,1.06),grain=(1,0,0))
    k.beam('trim',(-W/2-.8,.4,H+.6),(W/2+.8,.4,H+.6),1.7,.4,.08)
    for i in range(30): x,z=-6.4+(i*4.7)%12.8,1.6+(i*.47)%13; s=U(.28,.5); k.ring('stone',[(s,0),(s*.8,.3),(0,.42)],7,(0,0),1) if False else k.disc('stone' if i%3 else 'trim',(x,-.4,z),(0,-1,0),s,.45,7,U(.85,1.1))
    for x in(-4.6,3.8): fields.coil(k,x,-.0,.45,H-.6,3,.24); k.tube('rope',[(x,-.42,H-.8),(x+.1,-.65,H*.5),(x-.05,-.7,1.2)],.13,7); [ball(k,'rope',x+.03,-.62,z,.24,1,7) for z in(3,5.4,7.8,10.2)]
    for i in range(5): slash(k,-1.5+i*.9,-.0,.24,-1.57,6+i*1.6,.7,.4 if i%2 else -.5)
    [k.box('straw',(x,-2.3,.45),(4.4,3.2,.9),(0,0,r),.25,c) for x,r,c in((-4.9,2,1),(-.2,-3,.94),(4.6,1,1.03))]; k.box('cloth2',(0,-.28,H-1.0),(2.6,.06,1.5)); [k.box('trimcloth',(0,-.33,H-1.0),(1.4,.04,.18),(0,q,0)) for q in(45,-45)]; return k
def play():
    k=Kit('play'); random.seed(68)
    k.beam('timber',(-6,0,-.5),(-6,0,1.7),.5,.5,.06); k.beam('timber',(-5.2,.0,-.5),(-5.2,0,1.7),.5,.5,.06); k.tube('iron',[(-6.4,0,1.6),(-4.8,0,1.6)],.1,7); k.beam('trim',(-5.6,-5.0,.35),(-5.6,5.0,2.9),1.0,.25,.08); [(k.beam('timber',(-6.2,s*4.0,1.63+s*1.02+.0),(-5.0,s*4.0,1.63+s*1.02),.12,.12,.03),k.beam('timber',(-5.6,s*3.9,1.6+s*1.0),(-5.6,s*3.9,2.5+s*1.0),.14,.14,.03)) for s in(-1,1)]
    [slab(k,'timber',3+dx,1+dy,.45,s_,(0,0,0),.1) for dx,dy,s_ in((0,-3.4,(8,.7,.9)),(0,3.4,(8,.7,.9)),(-4,0,(.7,7.4,.9)),(4,0,(.7,7.4,.9)))]; k.box('sand',(3,1,.3),(7.4,6.4,.3)); k.ring('sand',[(1.6,.4),(1.2,1.1),(.5,1.7),(0,1.8)],10,(3.6,1.8),2); [k.ring('sand',[(.7,.4),(.55,1.1),(.5,1.15),(0,1.15)],9,q,2) for q in((1.2,-.6),(1.9,.5))]; bucket(k,5.7,-.9,.42,.4,.6,False); k.beam('timber',(1.0,1.7,.55),(2.2,2.2,.6),.1,.1,0); k.box('trim',(2.4,2.3,.6),(.5,.35,.06),(0,0,20))
    for i,(x,y,h) in enumerate(((-1.6,5.6,1.2),(.4,6.2,1.9),(2.4,5.9,2.7),(4.4,6.3,3.4),(6.4,5.8,2.4))): stumpy(k,x,y,h,.62)
    k.ring('trimcloth',[(0,.02),(.45,.18),(.6,.6),(.45,1.02),(0,1.18)],12,(-2.4,-2.2),1); k.beam('timber',(-9.6,3.0,-.3),(-9.6,3.0,3.8),.3,.3,.04); k.beam('timber',(-9.6,-3.0,-.3),(-9.6,-3.0,3.8),.3,.3,.04); k.tube('timber',[(-9.6,-3.3,3.5),(-9.6,3.3,3.5)],.13,8); k.beam('timber',(-9.6,0,-.3),(-9.6,0,2.6),.3,.3,.04); k.tube('timber',[(-9.6,0,2.4),(-9.6,3.0,2.4)],.12,8); return k
N=dict(graveyard=graveyard,cwall=cwall,cgate=cgate,shrineyard=shrineyard,zen=zen,inlay=inlay,climb=climb,play=play); ALL.update(N); env.ALL.update(N); fields.ALL.update(N)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats6()
    for n_,c_ in dict(linen=(.10,.16,.33),water=(.25,.55,.6),bamboo=(.62,.6,.32),fruit_b=(.85,.5,.15),gravel=(.72,.68,.6),gravel2=(.6,.56,.49),plinth=(.6,.55,.5),trimstone=(.36,.2,.17),sand=(.76,.6,.38),veg2=(.25,.35,.14)).items():
        if n_ not in M: q=bpy.data.materials.new('M_'+n_); q.use_nodes=True; q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c_,1); M[n_]=q; TILE.setdefault(n_,8)
    names=[n for n in a[1:] if n in N] or list(N); R=make(names,M); P={}
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    obs=[o for n in names for o in R[n]]
    if a[0]=='export':
        for o in obs: v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(D_+'/pos_groundkit.json','w')); export(obs,D_+'/groundkit.glb',False)
    else:
        tint(M,dict(trim=(.45,.24,.19),timber=(.5,.36,.27),stone=(.8,.78,.74),tile=(.66,.36,.25),plaster=(.95,.91,.82)))
        for i,n in enumerate(names):
            for o in R[n]: o.location=(i*80,0,0)
        bpy.context.view_layer.update()
        V_=dict(graveyard=(18,-30,17,0,1,2,28),cwall=(8,-16,8,0,0,3,28),cgate=(9,-22,9,0,0,6,28),shrineyard=(12,-22,11,0,4,4,26),zen=(16,-26,16,0,0,1,28),inlay=(0,-14,30,0,-1,0,28),climb=(14,-24,11,0,0,7,28),play=(10,-20,12,-1,1,1,28))
        for i,n in enumerate(names): v=V_[n]; preview(D_+f'/chk_g_{n}.jpg',(i*80+v[0],v[1],v[2]),(i*80+v[3],v[4],v[5]),v[6],(1000,620))
