"""Own insides for the five walk-in shops (2026-12-23): weapon smith, herbalist with a sick bed, tea and pottery room, weaver, noodle kitchen extras.
heavy.ps1 blender interiors.py <log> prev|export [names] -> chk_i_*.jpg / inkit.glb + pos_inkit.json. Shop space: front = -Y, floor z 1.03, room x -11.6..11.6, y -8.6..8.5."""
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import fields
from fields import *
import halls
F=1.04
def boards(k,m='trim'):
    """thicker wainscot on both side walls, hides the ends of the firewood stacked outside"""
    for q in(-1,1):
        k.box(m,(q*11.5,0,2.45),(.5,17,2.85),bev=.05,grain=(0,1,0)); k.box('timber',(q*11.42,0,3.95),(.75,17,.22),bev=.05,grain=(0,1,0)); [k.box('timber',(q*11.3,y,2.4),(.3,.35,2.75),bev=.04) for y in(-6,-2,2,6)]
def sword(k,x,y,z,L=4.6,m='trimcloth'):
    a=x-L/2; g=x+L/2-1.35; k.tube(m,[(a,y,z-.10),(a+.12,y,z-.09),((a+g)/2,y,z+.06),(g,y,z)],[.06,.12,.14,.14],8); k.disc('bronze',(g+.05,y,z),(1,0,0),.27,.08,10); k.tube('rope',[(g+.1,y,z),(g+.7,y,z-.01),(g+1.3,y,z-.05)],[.12,.10,.115],8,1); k.disc('iron',(g+1.32,y,z-.05),(1,0,0),.12,.08,8); k.tube('rope',[(g-.5,y-.14,z),(g-.45,y-.17,z-.35),(g-.7,y-.14,z-.75)],[.05,.05,.03],5)
def star(k,x,y,z,r=.36,ax=0):
    c=V((x,y,z))
    for i in range(4):
        a=i*math.pi/2+.4; d=lambda t,q:c+V((0,q*COS(t),q*SIN(t))); P=[d(a-.75,r*.32),d(a,r),d(a+.75,r*.32),c]; k.poly('iron',P,[(0,0)]*4,[.8,1.2,.8,.7])
    k.disc('bronze',(x+.03,y,z),(1,0,0),.07,.05,8)
def in_weapon():
    k=Kit('in_weapon'); random.seed(41); boards(k)
    k.box('trim',(0,8.3,6.4),(9.6,.3,6.2),bev=.06,grain=(1,0,0)); [k.box('timber',(0,8.15,z),(10,.4,.35),bev=.06,grain=(1,0,0)) for z in(3.35,9.5)]; [k.box('timber',(x,8.15,6.4),(.35,.42,6.3),bev=.06) for x in(-4.9,4.9)]
    for i in range(6):
        z=4.15+i*.92; sword(k,(-.12,.1)[i%2],7.62,z,(5.4,4.6,5.0)[i%3],('trimcloth','iron','cloth2','trimcloth','iron','cutd')[i]); [k.beam('timber',(x,8.2,z-.22),(x,7.45,z-.12),.18,.18,.03) or k.box('timber',(x,7.42,z+.02),(.16,.1,.3),bev=.02) for x in(-1.7,1.0)]
    k.box('timber',(-11.1,1.4,6.6),(.3,7.4,4.4),bev=.06,grain=(0,1,0))
    for r in range(2):
        for i in range(8): kunai(k,(-10.86,-1.6+i*.86,5.1+r*1.75),(0,0,1),.85); k.beam('iron',(-10.95,-1.6+i*.86,5.75+r*1.75),(-10.75,-1.6+i*.86,5.75+r*1.75),.06,.06,0)
    [star(k,-10.9,-1.3+i*1.08,8.35) for i in range(6)]
    x,y=-8.0,2.6; k.disc('stone',(x,y,3.35),(1,0,0),1.25,.55,18,1); k.disc('iron',(x,y,3.35),(1,0,0),.22,1.7,8); [(k.beam('timber',(x+s*.62,y-1.1,F-.05),(x+s*.62,y-.1,3.5),.26,.3,.05),k.beam('timber',(x+s*.62,y+1.1,F-.05),(x+s*.62,y+.1,3.5),.26,.3,.05),k.box('timber',(x+s*.62,y,3.35),(.3,.6,.5),bev=.05)) for s in(-1,1)]; k.box('timber',(x,y,1.75),(1.0,2.9,.7),bev=.08); k.box('pane',(x,y,2.02),(.75,2.6,.2)); k.beam('iron',(x+.85,y,3.35),(x+.85,y+.5,2.8),.12,.12,.02); k.tube('timber',[(x+.85,y+.5,2.8),(x+1.4,y+.5,2.8)],.11,8)
    x,y=-4.0,3.6; stumpy(k,x,y,2.55,.95); k.box('iron',(x,y,2.75),(1.1,.85,.4),bev=.08); k.box('iron',(x,y,3.1),(.7,.55,.4),bev=.05); k.box('iron',(x,y,3.5),(1.7,.8,.45),bev=.06); k.tube('iron',[(x+.8,y,3.5),(x+1.3,y,3.56),(x+1.75,y,3.62)],[.3,.2,.05],8); k.beam('timber',(x-.7,y-.15,3.85),(x+.5,y+.25,3.85),.13,.13,.03); k.box('iron',(x-.75,y-.17,3.93),(.35,.75,.4),(0,0,18),.05)
    barrel(k,10.0,4.0,F,1.0,2.5,False)
    for i in range(6): a=i*1.05; k.beam('timber' if i%2 else 'cutl',(10+.35*COS(a),4+.35*SIN(a),1.6),(10+.95*COS(a),4+.85*SIN(a),6.2+.4*(i%3)),.17,.24,.05)
    x,y=4.0,3.2; k.box('timber',(x,y,1.35),(2.6,2.6,.45),bev=.08); k.box('timber',(x,y,1.35),(3.4,.6,.5),bev=.06); k.ring('straw',[(0,1.6),(.55,1.65),(.62,2.6),(.58,4.2),(.62,5.6),(.5,5.9),(0,5.95)],14,(x,y),2,[.6,.75,1,.95,1,.9,.8]); [coil(k,x,y,.6,z,1,.2) for z in(2.2,3.6,5.0)]; [slash(k,x,y,.62,a,z,1.2,t) for a,z,t in((-1.5,4.3,.6),(-1.8,3.0,-.5),(-1.1,5.4,.4))]
    k.box('cloth2',(-4.2,-2.6,4.44),(3.2,1.7,.06),(0,0,3)); [kunai(k,(-5.2+i*.66,-2.75,4.58),(0,1,0),.8) for i in range(4)]; return k
def in_herb():
    k=Kit('in_herb'); random.seed(42); boards(k); k.box('timber',(0,7.85,5.3),(9.6,1.2,8.5),bev=.08,grain=(0,0,1)); k.box('timber',(0,7.75,9.65),(10.2,1.6,.3),bev=.06,grain=(1,0,0))
    for i in range(7):
        for j in range(7): x=-3.99+i*1.33; z=1.9+j*1.08; k.box('trim',(x,7.2,z),(1.2,.16,.95),bev=.03,grain=(1,0,0),col=U(.85,1.1)); ball(k,'bronze',x,7.05,z-.05,.1,1,6); k.box('cloth2',(x,7.1,z+.25),(.5,.03,.26))
    k.beam('timber',(-10.5,4.9,10.0),(4.6,4.9,10.0),.22,.22,.04); [k.tube('rope',[(x,4.9,10.0),(x,4.9,11.2)],.05,5) for x in(-10,-3,4)]
    for i in range(11):
        x=-9.8+i*1.32; m=('veg','straw','veg','bloomr','veg')[i%5]; L=U(1.2,1.9); k.tube('rope',[(x,4.9,10.05),(x,4.9,9.55)],[.05,.09],5); [k.tube(m,[(x,4.9,9.6),(x+.18*COS(a),4.9+.18*SIN(a),9.6-L*.5),(x+U(.3,.5)*COS(a),4.9+U(.3,.5)*SIN(a),9.6-L)],[.07,.16,.05],5,U(.8,1.1)) for a in(0,1.05,2.1,3.14,4.2,5.2)]
    x,y=8.9,3.0; k.box('timber',(x,y,1.75),(3.9,6.9,.4),bev=.08,grain=(0,1,0)); [k.box('timber',(x+a*1.7,y+b*3.2,1.6),(.4,.4,1.2),bev=.05) for a in(-1,1) for b in(-1,1)]; k.box('timber',(x,y+3.4,2.7),(3.9,.3,2.0),bev=.07,grain=(1,0,0)); k.box('cloth2',(x,y,2.2),(3.6,6.5,.6),bev=.16); k.box('straw',(x,y+2.5,2.72),(2.3,1.2,.5),bev=.18); k.box('linen',(x,y-1.5,2.58),(3.8,3.3,.24),(0,0,1.5),.1); k.box('cloth2',(x,y+.15,2.64),(3.82,.6,.2),(0,0,1.5),.08)
    for i in range(3):
        a=(-14,16,-12)[i]; c=V((6.2,.7+i*2.05,3.95)); k.box('cloth2',c,(.06,1.85,5.0),(0,0,a),0,.97); [k.box('timber',c+V((0,0,z)),(.16,2.05,.2),(0,0,a),.03) for z in(-2.75,-1.2,2.6)]; [k.box('timber',c+V((-s*.98*SIN(RAD(a)),s*.98*COS(RAD(a)),0)),(.17,.17,5.7),(0,0,a),.03) for s in(-1,1)]
    k.box('timber',(-6.0,3.0,2.75),(5.2,2.4,.3),bev=.07,grain=(1,0,0)); [k.box('timber',(-6+a*2.2,3+b*.9,1.85),(.35,.35,1.6),bev=.04) for a in(-1,1) for b in(-1,1)]
    k.ring('stone',[(0,2.9),(.5,2.9),(.55,3.05),(.42,3.15),(.75,3.6),(.78,3.85),(.62,3.85),(.45,3.45),(0,3.35)],14,(-6.6,3),1,[.6,.7,.9,.85,1,1,.8,.6,.55]); k.tube('timber',[(-6.7,3,3.45),(-6.25,2.7,4.7)],[.17,.10],8); [halls.bowl(k,x_,y_,2.9,.42) for x_,y_ in((-5.3,2.4),(-4.6,3.4),(-7.9,2.4))]; [k.box('cloth2',(-4.6+i*.1,2.4+i*.05,2.95+i*.09),(.9,.7,.08),(0,0,i*7)) for i in range(4)]; k.tube('veg',[(-8.3,3.4,2.98),(-7.4,3.7,3.0)],[.12,.05],5); k.tube('straw',[(-8.2,3.8,2.98),(-7.3,3.5,3.0)],[.10,.05],5)
    [jar(k,-10.5,-1.0+i*1.55,F,.62+.08*(i%2),1.5+.3*(i%3),('foil','cloth','bronze')[i%3]) for i in range(4)]; basket(k,-9.8,6.0,F,.95,1.0,'veg'); bucket(k,4.9,6.3,F,.7,1.1); halls.stool(k,-2.4,3.6,F-.6); return k
def in_tea():
    k=Kit('in_tea'); random.seed(43); boards(k); X0,X1,Y0,Y1=-4.9,9.2,2.2,6.8
    k.box('timber',((X0+X1)/2,4.7+.6,1.4),(X1-X0,6.2,.75),bev=.08,grain=(1,0,0)); 
    for i in range(4): x=X0+1.78+i*3.52; k.box('straw',(x,4.6,1.84),(3.4,4.5,.14),bev=.03,col=U(.93,1.03)); [k.box('linen',(x+s*1.62,4.6,1.87),(.18,4.5,.12)) for s in(-1,1)]
    k.box('trim',(2.1,4.6,2.75),(4.6,2.5,.25),bev=.08,grain=(1,0,0)); [k.box('timber',(2.1+a*1.9,4.6+b*.9,2.3),(.35,.35,.8),bev=.05) for a in(-1,1) for b in(-1,1)]
    [cushion(k,x,y,1.9,'cloth',1.9,r) for x,y,r in((-1.3,4.6,4),(5.5,4.7,-5),(2.0,2.75,2))]
    x,y,z=2.2,4.7,2.88; k.box('timber',(x,y,z+.06),(1.9,1.2,.1),bev=.03); k.ring('cloth',[(0,z+.12),(.3,z+.12),(.48,z+.4),(.42,z+.7),(.2,z+.82),(.08,z+.86),(.08,z+.95),(0,z+.97)],12,(x-.3,y),1); k.tube('cloth',[(x+.1,y,z+.42),(x+.45,y,z+.72)],[.11,.06],6); k.tube('straw',[(x-.65,y,z+.7),(x-.5,y,z+1.15),(x-.1,y,z+1.15),(x+.05,y,z+.7)],.045,6); [k.ring('cloth2',[(0,z+.02),(.15,z+.02),(.22,z+.3),(.17,z+.3),(0,z+.1)],10,(x+a,y+b),1) for a,b in((1.3,.2),(1.6,-.5),(-1.7,.3),(-1.5,-.6),(.6,-.8))]
    SX=3.45; k.box('cloth2',(SX,8.32,6.6),(2.3,.08,5.2)); [k.box('trimcloth',(SX,8.3,z_),(2.5,.12,.35)) for z_ in(4.1,9.0)]; k.tube('timber',[(SX-1.4,8.25,9.3),(SX+1.4,8.25,9.3)],.12,8); k.tube('timber',[(SX-1.4,8.25,3.85),(SX+1.4,8.25,3.85)],.14,8)
    for a,b,c in((SX-.6,4.6,.35),(SX,4.6,.05),(SX+.5,4.6,-.25)): k.tube('veg',[(a+.1,8.24,b),(a+.1+c*.5,8.24,b+2),(a+.1+c,8.24,b+3.9)],[.07,.055,.03],5,.8); [k.poly('veg',[V((a+.1+c*t,8.22,b+3.9*t)),V((a+.1+c*t+s*.35,8.22,b+3.9*t-.12)),V((a+.1+c*t+s*.7,8.22,b+3.9*t-.45)),V((a+.1+c*t+s*.3,8.22,b+3.9*t-.28))][::1 if s<0 else -1],[(0,0)]*4,.75) for t,s in((.45,1),(.6,-1),(.75,1),(.9,-1))]
    k.ring('bronze',[(0,1.8),(.35,1.8),(.6,2.3),(.5,2.9),(.22,3.2),(.3,3.4),(.2,3.4),(0,2.6)],12,(-3.6,7.5),1); [k.tube('timber',[(-3.6,7.5,3.1),(-3.6+a,7.5-.1,4.3),(-3.6+b,7.4,5.2)],[.07,.05,.02],5) for a,b in((.3,.9),(-.2,-.7))]; [ball(k,'bloomr',-3.6+a,7.4,z_,.13,1,6) for a,z_ in((.9,5.2),(.55,4.7),(-.7,5.1),(-.45,4.7),(.25,4.2),(.75,5.0))]
    x,y=-8.4,2.4; k.disc('timber',(x,y,1.6),(0,0,1),1.35,.3,18); k.disc('timber',(x,y,2.3),(0,0,1),.18,1.6,8); k.disc('timber',(x,y,3.1),(0,0,1),.85,.2,18); k.ring('straw',[(0,3.2),(.38,3.2),(.55,3.6),(.42,4.1),(.5,4.35),(.42,4.35),(.34,4.0),(0,3.6)],14,(x,y),2,[.6,.7,.8,.8,.85,.7,.5,.45]); halls.stool(k,x,y+2.2,F-.6); bucket(k,x+1.9,y-.4,F,.6,.9); ball(k,'straw',x-1.7,y+.4,F+.45,.65,.8)
    for z_ in(5.4,7.4): k.box('timber',(-10.9,1.6,z_),(1.3,6.6,.2),bev=.04,grain=(0,1,0)); [k.beam('timber',(-11.4,y_,z_-.9),(-10.5,y_,z_-.1),.18,.2,.03) for y_ in(-1,4.2)]; [jar(k,-10.85,-1.1+i*.92,z_+.1,.32+.06*(i%3),.7+.2*((i*2)%3),('cloth','foil','bronze','cloth2')[(i+int(z_))%4],i%2==0) for i in range(7)]
    return k
def in_cloth():
    k=Kit('in_cloth'); random.seed(44); boards(k); x,y=-7.0,3.4
    for s in(-1,1): [k.beam('timber',(x+s*2.2,y+q,F-.05),(x+s*2.2,y+q,h),.36,.36,.06) for q,h in((-1.7,3.6),(1.7,6.6))]; k.beam('timber',(x+s*2.2,y-1.9,3.4),(x+s*2.2,y+1.9,3.4),.32,.36,.05); k.beam('timber',(x+s*2.2,y-1.6,3.5),(x+s*2.2,y+1.7,6.3),.22,.26,.04)
    [k.tube('timber',[(x-2.4,y+q,z),(x+2.4,y+q,z)],r,10) for q,z,r in((-1.7,3.6,.34),(1.7,3.7,.4),(1.7,6.5,.22),(.4,5.0,.16),(.4,3.0,.16))]
    for i in range(30): q=x-1.75+i*.12; k.box(('cloth2','cloth2','linen','cloth2','cloth')[i%5],(q,y+.55,3.85),(.045,2.3,.05))
    k.box('linen',(x,y-1.0,3.93),(3.6,1.5,.07)); [k.box('cloth2',(x,y-1.5+i*.42,3.97),(3.6,.13,.05)) for i in range(4)]; k.box('timber',(x,y+.4,4.0),(4.0,.12,1.9),bev=.03); k.box('timber',(x,y-2.8,2.2),(3.2,1.0,.25),bev=.06); [k.box('timber',(x+s*1.3,y-2.8,1.6),(.25,.8,1.1),bev=.04) for s in(-1,1)]
    k.tube('timber',[(-4.6,7.6,9.3),(4.8,7.6,9.3)],.14,8); [k.beam('timber',(a,8.5,9.6),(a,7.5,9.25),.2,.24,.03) for a in(-4.4,.1,4.6)]
    for i,m in enumerate(('linen','cloth2','cloth','bloomr','cloth2','linen')):
        a=-3.7+i*1.52; L=(5.6,4.7,6.0,5.0,5.8,4.6)[i]; n=6; P=[(a-.66+1.32*j/n,7.6+(.13 if j%2 else -.13)) for j in range(n+1)]
        for (xa,ya),(xb,yb) in zip(P,P[1:]):
            for sg in(1,-1): q=[V((xa,ya,9.35-L)),V((xb,yb,9.35-L)),V((xb,yb*.0+7.6-.14,9.42)),V((xa,7.6-.14,9.42))]; k.poly(m,q[::sg],[(0,0)]*4,.95)
        if i%2==0: k.box('cloth2' if m!='cloth2' else 'linen',(a,7.42,9.35-L+.7),(1.34,.05,.35))
    for i,m in enumerate(('linen','cloth','straw')):
        a,b=9.6,1.8+i*2.1; barrel(k,a,b,F,.95,1.9,False); k.disc(m,(a,b,F+1.75),(0,0,1),.86,.06,14); k.tube('timber',[(a-.3,b,F+1.6),(a+.5,b+.4,F+3.2)],.08,6)
    k.box('timber',(4,3.2,3.1),(4.6,2.6,.3),bev=.07,grain=(1,0,0)); [k.box('timber',(4+a*1.9,3.2+b*.95,2.05),(.35,.35,2.0),bev=.05) for a in(-1,1) for b in(-1,1)]; k.box('cloth',(3.7,3.2,3.29),(3.2,1.9,.07),(0,0,-4)); k.tube('cloth',[(5.1,2.2,3.55),(5.1,4.2,3.55)],.3,10); [k.beam('iron',(3.0,2.9,3.38),(3.9,3.2+q,3.38),.09,.05,0) for q in(-.12,.12)]; [k.ring('iron',[(.09,3.35),(.17,3.35),(.17,3.42),(.09,3.42)],8,(2.85,2.8+q),1) for q in(-.05,.22)]; k.box('timber',(2.5,4.0,3.4),(1.8,.25,.05))
    k.box('timber',(-11.1,-2.6,7),(.25,5.6,4.0),bev=.05,grain=(0,1,0))
    for r in range(4):
        for i in range(6): p=(-10.75,-4.7+i*.86,5.6+r*.95); m=('linen','cloth','cloth2','straw','bloomr','veg')[(i+r*2)%6]; k.disc(m,p,(1,0,0),.3,.42,10); k.disc('cutl',(p[0]+.24,p[1],p[2]),(1,0,0),.36,.08,10)
    return k
def in_noodle():
    k=Kit('in_noodle'); random.seed(45); boards(k,'timber'); w=Kit('w'); w.box('timber',(7.4,1.2,3.9),(4.4,2.6,.35),bev=.08,grain=(1,0,0)); [w.box('timber',(7.4+a*1.8,1.2+b*.9,2.4),(.4,.4,2.8),bev=.05) for a in(-1,1) for b in(-1,1)]; w.box('cutl',(6.4,1.0,4.18),(1.9,1.4,.24),bev=.05); w.box('iron',(6.2,.8,4.33),(1.0,.35,.05),(0,0,20)); w.beam('timber',(6.7,.98,4.36),(7.2,1.16,4.36),.12,.1,.02)
    [w.tube('veg',[(6.0+i*.1,1.5+i*.14,4.4),(7.1+i*.1,1.3+i*.14,4.4),(7.5+i*.12,1.35+i*.16,4.42)],[.06,.08,.13],6) for i in range(3)]; w.box('timber',(8.6,1.2,4.15),(1.9,1.9,.12)); [ball(w,'cloth2',8.0+.58*(i%3),.65+.55*(i//3),4.42,.27,.7,8) for i in range(9)]
    c0=Kit('c0'); halls.merge(c0,w,-7.4,-1.2,0); halls.spin(k,c0,-90,10.3,4.6,0)
    for i in range(4): z=4.1+i*.72; k.ring('straw',[(.9,z),(.98,z),(.98,z+.62),(.9,z+.62)],16,(-10.4,6.6),2,[.7,1,1,.8]); k.ring('rope',[(.98,z+.2),(1.04,z+.25),(1.04,z+.36),(.98,z+.4)],16,(-10.4,6.6),2)
    k.disc('straw',(-10.4,6.6,7.05),(0,0,1),1.0,.14,16); k.box('timber',(-10.2,6.6,2.5),(2.6,2.6,3.0),bev=.08); sack(k,-7.8,7.0,F,1.0); sack(k,-6.3,7.4,F,.85)
    k.beam('iron',(-9.6,4.4,8.4),(-.6,4.4,8.4),.12,.12,.02); [k.tube('iron',[(x,4.4,10.7),(x,4.4,8.4)],.05,5) for x in(-7,-3,-.8)]
    for i in range(6): x=-7.6+i*1.25; k.tube('iron',[(x,4.4,8.4),(x,4.35,6.7)],.05,5); (k.ring('iron',[(0,6.25),(.3,6.35),(.4,6.7),(.34,6.7),(0,6.4)],10,(x,4.35),1) if i%2 else k.ring('straw',[(.1,6.0),(.36,6.7),(.42,6.7),(.16,5.95)],10,(x,4.35),1))
    return k
def room(k):
    """bare room of the shop shell: floor, ceiling, beams, lamps"""
    k.quad('timber',[(-12,-9,1.03),(12,-9,1.03),(12,9,1.03),(-12,9,1.03)],.8,grain=(1,0,0)); k.quad('timber',[(-12,-9,11.3),(12,-9,11.3),(12,9,11.3),(-12,9,11.3)][::-1],.6,grain=(0,1,0)); [k.beam('timber',(x,-8.6,10.95),(x,8.6,10.95),.55,.65,.05,.75) for x in(-8,-4,0,4,8)]
    boards(k); k.box('trim',(0,8.5,2.45),(23,.5,2.85),bev=.05,grain=(1,0,0)); k.box('timber',(0,8.42,3.95),(23,.75,.22),bev=.05,grain=(1,0,0)); [halls.hang(k,x,y,10.6,1.2,1.0) for x,y in((-5,-1.5),(6,-2))]
def tatami(k,x0,x1,y0,y1,z,n):
    w=(x1-x0)/n; k.box('timber',((x0+x1)/2,(y0+y1)/2,(z+F)/2),(x1-x0,y1-y0,z-F),bev=.08,grain=(1,0,0))
    for i in range(n): x=x0+w*(i+.5); k.box('straw',(x,(y0+y1)/2+.1,z+.07),(w-.1,y1-y0-.4,.14),bev=.03,col=U(.93,1.03)); [k.box('linen',(x+s*(w/2-.14),(y0+y1)/2+.1,z+.1),(.18,y1-y0-.4,.12)) for s in(-1,1)]
def futon(k,x,y,z,m,rot=0):
    k.box('cloth2',(x,y,z+.25),(3.5,6.2,.5),(0,0,rot),.16); k.box(m,(x,y-1.1,z+.62),(3.8,4.2,.38),(0,0,rot+1),.14); k.box('cloth2',(x,y+.85,z+.72),(3.82,.6,.32),(0,0,rot+1),.1); k.box('straw',(x,y+2.4,z+.72),(1.9,1.0,.5),(0,0,rot),.2)
def andon(k,x,y,z,h=2.6):
    k.box('timber',(x,y,z+.1),(1.2,1.2,.2),bev=.04); [k.box('timber',(x+a*.48,y+b*.48,z+h/2),(.12,.12,h)) for a in(-1,1) for b in(-1,1)]; k.box('paper',(x,y,z+h*.56),(.86,.86,h*.72)); [k.box('timber',(x,y,z+q),(1.06,1.06,.1)) for q in(h*.2,h*.93)]
def in_inn():
    k=Kit('in_inn'); random.seed(51); room(k); z=1.85; tatami(k,-11.2,11.2,1.2,8.2,z,6); futon(k,-8.7,4.7,z+.14,'linen',2); futon(k,-3.4,4.7,z+.14,'cloth',-3)
    for i in range(3): a=(16,-14,15)[i]; c=V((-6.1,2.2+i*2.05,z+2.7)); k.box('cloth2',c,(.06,1.85,4.6),(0,0,a),0,.97); [k.box('timber',c+V((0,0,q)),(.16,2.05,.2),(0,0,a),.03) for q in(-2.4,-.9,2.4)]; [k.box('timber',c+V((-s*.98*SIN(RAD(a)),s*.98*COS(RAD(a)),0)),(.17,.17,5.1),(0,0,a),.03) for s in(-1,1)]
    k.box('timber',(9.5,7.0,z+2.2),(3.4,2.1,4.2),bev=.08,grain=(1,0,0)); [(k.box('trim',(9.5+a*.83,5.92,z+.75+j*.98),(1.55,.14,.86),bev=.03,grain=(1,0,0)),k.box('iron',(9.5+a*.83,5.82,z+.78+j*.98),(.45,.1,.12),bev=.02)) for a in(-1,1) for j in range(4)]; jar(k,9.0,6.8,z+4.3,.5,1.1,'cloth',False)
    k.box('trim',(4.0,4.6,z+1.05),(3.6,2.4,.24),bev=.07,grain=(1,0,0)); [k.box('timber',(4+a*1.5,4.6+b*.9,z+.55),(.3,.3,.9),bev=.04) for a in(-1,1) for b in(-1,1)]; [cushion(k,x,y,z+.1,'cloth',1.7,r) for x,y,r in((1.4,4.6,4),(6.5,4.5,-6),(4,2.7,2))]; k.ring('iron',[(0,z+1.18),(.4,z+1.2),(.52,z+1.5),(.36,z+1.8),(.1,z+1.86),(.1,z+1.95),(0,z+1.97)],12,(3.6,4.7),1); [k.ring('cloth2',[(0,z+1.18),(.16,z+1.18),(.22,z+1.45),(.17,z+1.45),(0,z+1.25)],10,q,1) for q in((4.6,4.2),(4.9,5.1),(2.8,4.0))]
    andon(k,-10.6,1.9,z+.1); andon(k,6.9,7.4,z+.1)
    k.box('timber',(-11.1,-3.4,6.9),(.24,5.0,3.4),bev=.05,grain=(0,1,0)); [(k.beam('iron',(-10.98,-5.3+i*.95,5.8+j*1.2),(-10.75,-5.3+i*.95,5.85+j*1.2),.07,.07,0),k.box('cutl',(-10.8,-5.3+i*.95,5.4+j*1.2),(.1,.42,.72),bev=.03)) for i in range(5) for j in range(2) if (i,j)!=(3,1)]
    k.box('timber',(-4.2,-3.4,3.95),(9.4,2.0,.35),bev=.08,grain=(1,0,0)); k.box('trim',(-4.2,-3.4,2.4),(9.0,1.6,2.8),grain=(0,0,1)); k.box('cloth2',(-3.4,-3.5,4.18),(1.9,1.3,.1),(0,0,6)); k.tube('timber',[(-2.2,-3.6,4.2),(-2.1,-3.5,5.0)],.06,5); k.ring('bronze',[(.5,4.13),(.55,4.3),(.3,4.75),(0,4.85)],12,(-6.6,-3.3),1); ball(k,'bronze',-6.6,-3.3,4.92,.12)
    k.box('timber',(11.0,-3.6,2.0),(1.5,6.4,.18),bev=.03,grain=(0,1,0)); k.box('timber',(11.0,-3.6,3.1),(1.5,6.4,.18),bev=.03,grain=(0,1,0)); [k.box('timber',(11.0,y,2.1),(1.5,.2,2.1),bev=.03) for y in(-6.8,-3.6,-.4)]
    for i in range(6):
        y=-6.2+i*1.02+(.35 if i>2 else 0); zz=2.12 if i%2 else 3.22; [(k.box('straw',(10.9,y+s*.2,zz+.06),(.95,.32,.1),bev=.03),k.tube('cutd',[(10.7,y+s*.2-.13,zz+.1),(10.95,y+s*.2,zz+.27),(10.7,y+s*.2+.13,zz+.1)],.03,4)) for s in(-1,1)]
    k.box('timber',(7.6,.4,1.4),(4.4,1.3,.7),bev=.08,grain=(1,0,0)); return k
def in_bath():
    k=Kit('in_bath'); random.seed(52); room(k)
    # wall painting above the tub: far hills, pines, a lake; hand-cut layers
    k.box('pane2',(-3.6,7.8,7.0),(14.2,.08,5.4)); k.box('timber',(-3.6,8.0,9.85),(14.9,.95,.3),bev=.05); k.box('timber',(-3.6,8.0,4.2),(14.9,.95,.3),bev=.05); [k.box('timber',(x,8.0,7),(.3,.95,5.6),bev=.05) for x in(-10.8,3.6)]
    def hill(m,P,y,c): [k.poly(m,[V((P[i][0],y,4.4)),V((P[i+1][0],y,4.4)),V((P[i+1][0],y,P[i+1][1])),V((P[i][0],y,P[i][1]))],[(0,0)]*4,c) for i in range(len(P)-1)]
    hill('linen',[(-10.6,6.2),(-8.8,7.0),(-6.4,8.9),(-5.6,9.15),(-4.9,8.8),(-2.6,6.9),(-.4,6.1),(3.4,5.9)],7.74,1.15); T=[(-7.0,8.42),(-6.4,8.9),(-5.6,9.17),(-4.9,8.82),(-4.1,8.2)]; B=[(-7.0,8.38),(-6.4,8.1),(-5.6,8.45),(-4.9,7.9),(-4.1,8.16)]; [k.poly('cloth2',[V((B[i][0],7.73,B[i][1])),V((B[i+1][0],7.73,B[i+1][1])),V((T[i+1][0],7.73,T[i+1][1])),V((T[i][0],7.73,T[i][1]))],[(0,0)]*4,1) for i in range(4)]
    hill('veg',[(-10.6,6.5),(-9.6,6.6),(-8.0,5.9),(-6.6,5.2),(-5.2,4.8)],7.72,.8); hill('veg',[(-1.0,4.8),(.6,5.5),(1.8,6.2),(3.4,6.6)],7.72,.9); k.disc('trimcloth',(.7,7.72,8.5),(0,-1,0),.55,.03,18)
    for x,z in((-9.9,6.3),(-8.9,6.1),(2.6,6.2),(1.6,5.9)): k.box('cutd',(x,7.7,z+.5),(.12,.03,1.1)); [k.disc('veg',(x+a,7.69,z+b),(0,-1,0),r,.03,9,.65) for a,b,r in((-.25,.9,.36),(.28,1.15,.38),(0,1.5,.34))]
    X0,X1,Y0,Y1=-11.1,3.4,2.6,8.1; zt=3.3
    for c,d in(((X0+X1)/2,Y0),(X1-X0,.55)),(((X0+X1)/2,Y1-.1),(X1-X0,.55)),((X0+.25,(Y0+Y1)/2),(.55,Y1-Y0)),((X1-.25,(Y0+Y1)/2),(.55,Y1-Y0)): k.box('trim',(*c,(F+zt)/2),(*d,zt-F),grain=(0,0,1)); k.box('timber',(*c,zt),(d[0]+.25,d[1]+.25,.3),bev=.08,grain=(1,0,0) if d[0]>1 else (0,1,0))
    k.box('water',((X0+X1)/2,(Y0+Y1)/2,2.85),(X1-X0-.6,Y1-Y0-.6,.1)); k.box('stone',(-3.8,1.7,1.3),(10.0,1.3,.55),bev=.12); k.tube('bamboo',[(-10.9,6.9,5.0),(-9.9,6.7,4.7),(-9.2,6.55,4.45)],.2,9); k.tube('water',[(-9.2,6.55,4.4),(-9.05,6.5,3.8),(-9.0,6.5,2.9)],[.12,.1,.13],7); k.box('timber',(-10.95,6.9,4.5),(.4,.7,1.5),bev=.05)
    [k.disc('ochre',(x,y,2.93),(0,0,1),.2,.2,8) for x,y in((-5,5.6),(-1.4,6.6),(-2.6,4.3),(.8,5.2))]
    # changing side: basket shelves, bench, scales, screen
    for z in(1.9,3.7,5.5,7.3): k.box('timber',(9.4,7.6,z),(4.6,1.5,.2),bev=.04,grain=(1,0,0))
    [k.box('timber',(x,7.6,4.6),(.25,1.6,7.0),bev=.04) for x in(7.05,9.4,11.75)]
    for i in range(3):
        for j in range(4): x=(7.75,8.75,10.1,11.1)[j]; z=2.0+i*1.8; k.ring('straw',[(0,z),(.36,z),(.46,z+.75),(.4,z+.75),(.32,z+.2),(0,z+.2)],12,(x,7.4),1,[.6,.75,1,.9,.6,.5]); (i+j)%2 and k.box(('cloth2','linen','cloth')[(i+j)%3],(x,7.4,z+.65),(.55,.5,.3),(0,0,i*20),.08)
    for i in range(3): c=V((4.6+i*1.75,3.0,4.0)); a=(12,-12,12)[i]; k.box('bamboo',c,(1.7,.12,5.6),(0,0,a),.02,.95); [k.tube('bamboo',[c+V((-.8+.23*j,-.1,-2.8)),c+V((-.8+.23*j,-.1,2.8))],.1,5,U(.85,1.1)) for j in range(8)]; [k.box('timber',c+V((0,0,z)),(1.85,.24,.2),(0,0,a),.03) for z in(-2.7,0,2.75)]
    k.box('timber',(9.6,.9,2.6),(3.6,1.2,.25),bev=.06,grain=(1,0,0)); [k.box('timber',(9.6+a*1.4,.9,1.75),(.3,1.0,1.5),bev=.04) for a in(-1,1)]; [k.box('cloth2',(8.7+i*.05,.9,2.78+i*.16),(1.1,.8,.14),(0,0,i*6),.05) for i in range(4)]
    k.box('timber',(-4.4,-3.2,4.55),(6.0,2.2,.35),bev=.08,grain=(1,0,0)); k.box('trim',(-4.4,-3.2,2.7),(5.6,1.8,3.4),grain=(0,0,1)); k.box('timber',(-2.6,-3.2,5.0),(1.3,.9,.55),bev=.06); k.box('cutd',(-2.6,-3.2,5.29),(.7,.12,.04)); [k.tube(m,[(-6.7+i*.55,-3.9,4.9),(-6.7+i*.55,-2.6,4.9)],.24,9) for i,m in enumerate(('cloth2','linen','cloth2','cloth'))]
    for i in range(3):
        for j in range(3-i): bucket(k,-10.2+i*.0,-1.6-j*1.5-i*.75,F+i*1.1,.62,1.0,False)
    [halls.stool(k,x,y,F-.6) for x,y in((-8.6,.4),(1.4,.2))]; return k
def out_bath():
    k=Kit('out_bath'); random.seed(53); k.box('stone',(9.0,10.6,3.0),(4.6,3.2,6.4),bev=.25); k.box('iron',(9.0,12.25,2.4),(1.9,.15,1.7),bev=.05); k.box('ember',(9.0,12.2,2.2),(1.3,.12,.7)); k.ring('stone',[(1.45,6.0),(1.3,12),(1.12,20),(1.05,26.0),(1.4,26.1),(1.4,27.0),(.85,27.0),(.8,25.5),(0,25.5)],14,(9.0,10.6),3,[.8,.95,1,.9,1,.95,.5,.3,.2]); [k.ring('iron',[(r,z),(r+.1,z),(r+.1,z+.35),(r,z+.35)],14,(9.0,10.6),1) for r,z in((1.33,10.8),(1.2,17.0),(1.1,23.0))]
    for i in range(3):
        for j in range(5-i): log(k,(4.0-.0,9.7+j*.62+i*.31,.35+i*.55),(6.4,9.75+j*.62+i*.31,.37+i*.55),.3,7)
    k.tube('timber',[(4.9,-9.75,8.75),(10.3,-9.75,8.75)],.12,8)
    for i in range(4):
        x=5.6+i*1.33; n=4; P=[(x-.62+1.24*j/n,-9.75+(.09 if j%2 else -.09)) for j in range(n+1)]
        for (xa,ya),(xb,yb) in zip(P,P[1:]): q=[V((xa,ya,6.0)),V((xb,yb,6.0)),V((xb,-9.75,8.8)),V((xa,-9.75,8.8))]; k.poly('linen',q,[(0,0)]*4,1); k.poly('linen',[v+V((0,.03,0)) for v in q[::-1]],[(0,0)]*4,.8)
    for j in range(3): halls.stroke(k,(7.6,-9.92,7.3+j*.0),1.0,[(-.75+j*.75,-.45),(-.95+j*.75,-.05),(-.6+j*.75,.25),(-.8+j*.75,.7)],.16,.08,'cloth2')
    k.box('timber',(-13.3,-9.7,8.2),(.3,.5,.3)) ; bucket(k,-11.6,-10.9,0,.8,1.2); bucket(k,-9.9,-11.2,0,.7,1.0,False); return k
def out_inn():
    k=Kit('out_inn'); random.seed(54); [lantern(k,x,-10.2,7.9,1.0) for x in(4.6,10.6)]
    for x,m in((-6,'linen'),(6,'cloth')): k.box('cloth2',(x,-9.75,14.15),(3.3,1.5,.4),bev=.15); k.box('cloth2',(x,-10.35,13.1),(3.3,.4,2.3),bev=.14); k.box(m,(x,-10.62,13.2),(2.7,.2,1.9),bev=.08); 
    c=(0,-10.0,15.6); k.box('timber',(0,-9.6,15.6),(2.6,.35,4.0),bev=.1,grain=(0,0,1)); [k.box('trim',(0,-9.62,15.6+q*2.1),(3.1,.6,.35),bev=.08) for q in(-1,1)]; P=[(-.15,.95),(-.75,.6),(-.95,0),(-.75,-.6),(-.1,-.95),(.55,-.75)]; halls.stroke(k,(0.15,-9.82,16.1),1.0,P,.42,.12,'cloth2'); halls.stroke(k,(0,-9.82,14.4),.8,[(-.9,0),(-.3,.18),(.3,-.1),(.9,.1)],.12,.1,'cloth2')
    k.box('timber',(-10.6,-11.4,1.75),(3.6,1.2,.25),bev=.06,grain=(1,0,0)); [k.box('timber',(-10.6+a*1.4,-11.4,.85),(.3,1.0,1.7),bev=.04) for a in(-1,1)]; return k
def in_hall():
    """furnishing for the round ground floor of the leader's tower: marks of the village on long hangings, map table, council corner"""
    k=Kit('in_hall'); random.seed(55)
    def hanging():
        q=Kit('q'); R=35.3; q.tube('timber',[(-3.2,R,15.2),(3.2,R,15.2)],.2,8); [q.beam('timber',(x,R+1.8,15.35),(x,R-.1,15.2),.25,.3,.04) for x in(-2.4,2.4)]; q.box('trimcloth',(0,R-.05,9.8),(5.2,.12,10.8),col=1); [q.box('bronze',(x,R-.09,9.8),(.22,.12,10.8)) for x in(-2.5,2.5)]; q.box('bronze',(0,R-.09,4.5),(5.2,.14,.3)); [q.tube('rope',[(x,R-.05,4.4),(x,R-.05,3.5)],[.09,.15],5) for x in(-2.2,-1.1,0,1.1,2.2)]
        c=(0,R-.24,10.6); s=1.75; halls.stroke(q,c,s,[(-.1,-1.0),(-.7,-.45),(-.8,.1),(-.45,.65),(.55,1.05)],.14,.1,'cloth2'); halls.stroke(q,c,s,[(.55,1.05),(.75,.35),(.6,-.3),(-.1,-1.0)],.1,.14,'cloth2'); halls.stroke(q,c,s,[(-.35,-1.5),(-.1,-1.0),(.1,-.1),(.4,.75)],.16,.07,'cloth2'); halls.stroke(q,c,s,[(.0,-.45),(-.45,.05)],.09,.05,'cloth2'); halls.stroke(q,c,s,[(.05,-.35),(.45,.0)],.09,.05,'cloth2'); return q
    def bench():
        q=Kit('q'); q.box('timber',(0,31.6,2.7),(8,1.7,.3),bev=.08,grain=(1,0,0)); [q.box('timber',(x,31.6,1.8),(.4,1.4,1.6),bev=.05) for x in(-3.2,0,3.2)]; [cushion(q,x,31.6,2.8,'cloth',1.6,r) for x,r in((-2.4,4),(0,-5),(2.4,2))]; return q
    for a in(38,-38,142,-142): halls.spin(k,hanging(),a)
    for a in(142,-142): halls.spin(k,bench(),a)
    x,y=-13.5,-3.0; k.box('timber',(x,y,3.7),(9.0,6.4,.45),bev=.1,grain=(1,0,0)); [k.box('timber',(x+a*3.7,y+b*2.5,2.3),(.6,.6,2.6),bev=.08) for a in(-1,1) for b in(-1,1)]; k.box('trim',(x,y,1.7),(6.8,.35,.4),bev=.05); k.box('cloth2',(x,y,3.96),(8.2,5.6,.08)); [k.box('bronze',(x,y+s*2.85,3.98),(8.4,.14,.14)) for s in(-1,1)]; k.ring('stone',[(2.05,4.0),(2.05,4.22),(1.93,4.22),(1.93,4.0)],22,(x,y),3)
    for i in range(22): a=U(0,6.28); r=U(.5,1.65); k.box(('trim','timber')[i%2],(x+r*COS(a),y+r*SIN(a),4.13),(.26,.22,.26),(0,0,U(0,90))); 
    k.ring('trim',[(.3,4.0),(.3,4.6),(.36,4.62),(0,4.85)],12,(x,y+1.2),1); [ball(k,'veg',x+U(-3.7,3.7),y+q*U(2.2,2.6),4.08,U(.13,.22),1,6) for q in(-1,1) for _ in range(10)]; [ball(k,'veg',x+q*U(2.4,3.9),y+U(-1.9,1.9),4.08,U(.13,.22),1,6) for q in(-1,1) for _ in range(9)]; k.ring('stone',[(1.0,4.0),(.6,4.5),(.25,4.85),(0,4.95)],8,(x+.2,y+2.5),2)
    [(k.beam('iron',(x+a,y+b,4.0),(x+a+.05,y+b,4.75),.05,.05,0),ball(k,m,x+a,y+b,4.78,.1,1,6)) for a,b,m in((-2.9,.8,'trimcloth'),(3.0,-1.2,'trimcloth'),(2.6,1.7,'linen'),(-2.6,-1.6,'linen'))]
    x,y=13.5,-3.0; k.box('timber',(x,y,1.35),(12,10,.6),bev=.1,grain=(1,0,0)); [(k.box('straw',(x-4.4+i*2.93,y,1.7),(2.85,9.6,.12),bev=.03,col=U(.93,1.03)),[k.box('linen',(x-4.4+i*2.93+s*1.33,y,1.72),(.18,9.6,.12)) for s in(-1,1)]) for i in range(4)]
    k.box('trim',(x,y,2.95),(5.4,3.4,.3),bev=.09,grain=(1,0,0)); [k.box('timber',(x+a*2.2,y+b*1.3,2.3),(.4,.4,1.1),bev=.05) for a in(-1,1) for b in(-1,1)]; [cushion(k,x+a,y+b,1.75,'cloth',1.9,r) for a,b,r in((-4.1,0,3),(4.1,0,-4),(-1.6,3.2,5),(1.6,3.2,-3),(-1.6,-3.2,-2),(1.6,-3.2,4))]
    k.box('cloth2',(x-.6,y+.1,3.14),(2.2,1.3,.06),(0,0,7)); k.tube('cloth2',[(x+1.4,y-.9,3.25),(x+1.5,y+.7,3.25)],.15,8); k.ring('cloth',[(0,3.1),(.35,3.1),(.5,3.4),(.4,3.7),(.1,3.8),(0,3.9)],12,(x+.6,y+.9),1); [k.ring('cloth2',[(0,3.1),(.15,3.1),(.22,3.38),(.17,3.38),(0,3.2)],10,(x+a,y+b),1) for a,b in((-2.2,.4),(2.2,-.5),(-1.4,1.2))]
    for s in(-1,1):
        x,y=s*9.5,14.5; k.ring('cloth',[(0,1.05),(1.0,1.05),(1.4,1.9),(1.5,2.9),(1.3,2.9),(1.2,2.6),(0,2.6)],14,(x,y),1); k.disc('soil',(x,y,2.6),(0,0,1),1.2,.1,12); k.tube('bark',[(x,y,2.5),(x+.5*s,y,3.7),(x-.3*s,y,4.8),(x+.4*s,y,5.9)],[.34,.27,.2,.1],8); k.tube('bark',[(x+.2*s,y,4.0),(x+1.5*s,y-.2,4.7)],[.16,.08],6); [ball(k,'veg',x+a*s,y+b,z,r,.5,10) for a,b,z,r in((.4,0,6.1,1.15),(1.7,-.2,4.95,.9),(-.8,.1,5.0,.85),(.2,.5,5.4,.8))]
    return k
N=dict(in_inn=in_inn,in_bath=in_bath,out_bath=out_bath,out_inn=out_inn,in_hall=in_hall,in_weapon=in_weapon,in_herb=in_herb,in_tea=in_tea,in_cloth=in_cloth,in_noodle=in_noodle); ALL.update(N); env.ALL.update(N); fields.ALL.update(N)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats6()
    if 'linen' not in M:
        q=bpy.data.materials.new('M_linen'); q.use_nodes=True; q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.10,.16,.33,1); M['linen']=q; TILE.setdefault('linen',8)
    for n_,c_ in dict(water=(.25,.55,.6),pane2=(.72,.82,.86),bamboo=(.62,.6,.32),ochre=(.85,.5,.15),fruit_b=(.85,.5,.15),ember=(1,.4,.1),soil=(.2,.14,.1)).items():
        if n_ not in M: q=bpy.data.materials.new('M_'+n_); q.use_nodes=True; q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c_,1); M[n_]=q; TILE.setdefault(n_,8)
    names=[n for n in a[1:] if n in N] or list(N); R=make(names,M); P={}
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    obs=[o for n in names for o in R[n]]
    if a[0]=='export':
        for o in obs: v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(D_+'/pos_inkit.json','w')); export(obs,D_+'/inkit.glb',False)
    else:
        tint(M,dict(trim=(.45,.24,.19),timber=(.5,.36,.27),stone=(.8,.78,.74)))
        for i,n in enumerate(names):
            for o in R[n]: o.location=(i*60,0,0)
            n!='in_hall' and preview(D_+f'/chk_i_{n}.jpg',(i*60+1,-19,8.5),(i*60,3,4.6),26,(1100,620)) if n[:3]=='in_' else preview(D_+f'/chk_i_{n}.jpg',(i*60+22,-42 if n!='out_bath' else -40,16),(i*60,0,11),30,(1100,620)); n=='in_hall' and preview(D_+'/chk_i_in_hall.jpg',(i*60,-30,14),(i*60,6,5),20,(1100,620))
