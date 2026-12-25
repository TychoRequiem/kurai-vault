"""Eight squares around the Leaf (2026-12-22): red way gates, stone stairs, hill shrine, tea house, watchtower, rope bridges, bamboo, hollow giant log, giant stump arena, giant broken weapons, scarred stones, path edging.
gentle_blender -Script wild.py <names,comma|all> [export] : chk_wild_<name>.jpg ; 'export' writes wildkit.glb + pos_wild.json + col_wild.json. Front = -Y. Kurai's own designs."""
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from halls import *
import env
from mathutils import noise as NN
TILE.update(red=8,bleaf=8,cane=8,steel=8,wrap=4,mk_tea=1)
RAD=math.radians; COLS={}
ROT=lambda x=0,y=0,z=0:(Matrix.Rotation(RAD(z),3,'Z')@Matrix.Rotation(RAD(y),3,'Y')@Matrix.Rotation(RAD(x),3,'X'))
def solid(k,c,d,R=None):
    """box collider, stored in Roblox axes: centre, size, right vector, up vector"""
    R=R if isinstance(R,Matrix) else ROT(*R) if R else Matrix.Identity(3); f=lambda v:[round(v.x,4),round(v.z,4),round(-v.y,4)]
    COLS.setdefault(k.name,[]).append([f(V(c)),[round(d[0],3),round(d[2],3),round(d[1],3)],f(R@V((1,0,0))),f(R@V((0,0,1)))])
def solidbeam(k,p0,p1,w,h=None):
    p0,p1=V(p0),V(p1); d=p1-p0; L=d.length; z=d/L; up=V((0,0,1)) if abs(z.z)<.95 else V((0,1,0)); x=up.cross(z).normalized(); y=z.cross(x); solid(k,(p0+p1)/2,(w,h or w,L),Matrix((x,y,z)).transposed())
def hip(k,c,X,Y,z0,x,y,z1,lift=1.5,sag=.7,ns=8,nt=5,mat='tile'):
    """curved roof skirt: eave rectangle X,Y (half sizes) at z0 up to x,y at z1, corners swept up"""
    cx,cy=c; T=TILE['tile']
    def side(sx,sy):
        def P(u,t):
            hx=X+(x-X)*t; hy=Y+(y-Y)*t; out=1+.035*abs(u)**4*(1-t)**2; z=z0+(z1-z0)*t-sag*math.sin(math.pi*t)*(1-.35*t)+lift*abs(u)**3.2*(1-t)**2
            return V((cx+(u*hx*out if sy else sx*hx*out),cy+(u*hy*out if sx else sy*hy*out),z))
        return P
    for sx,sy in((0,-1),(1,0),(0,1),(-1,0)):
        P=side(sx,sy); W=X if sy else Y; w=x if sy else y; fl=1 if (sy==-1 or sx==1) else -1; L=math.hypot((Y-y) if sy else (X-x),z1-z0)
        for i in range(ns):
            u0,u1=-1+2*i/ns,-1+2*(i+1)/ns
            for j in range(nt):
                t0,t1=j/nt,(j+1)/nt; q=[P(u0,t0),P(u1,t0),P(u1,t1),P(u0,t1)]; uv=[((u*((1-t)*W+t*w))/T,t*L/T) for u,t in((u0,t0),(u1,t0),(u1,t1),(u0,t1))]; cc=[.92 if t==0 else .85 if t==1 else 1 for t in(t0,t0,t1,t1)]
                if fl<0: q=q[::-1]; uv=uv[::-1]; cc=cc[::-1]
                k.poly(mat,q,uv,cc); k.quad('timber',[p-V((0,0,.55)) for p in q][::-1],.5,grain=(0,1,0) if sy else (1,0,0))
            a,b=P(u0,0),P(u1,0); q=[a-V((0,0,.55)),b-V((0,0,.55)),b,a]; k.quad('timber',q if fl>0 else q[::-1],.85,grain=(1,0,0) if sy else (0,1,0))
        N=max(3,round(2*W/2.0))
        for i in range(N): p=P(-1+2*(i+.5)/N,0); k.disc(mat,p+V((0,0,.05)),V((sx,sy,0)),.42,.3,6)
        N=max(3,round(2*W/2.8))
        for i in range(N): u=(-1+2*(i+.5)/N)*.96; k.beam('timber',P(u,.02)-V((0,0,.8)),P(u,.98)-V((0,0,.8)),.3,.4,0,.6)
    P=side(0,-1); Q=side(0,1)
    for S,u in((P,-1),(P,1),(Q,-1),(Q,1)):
        pts=[S(u,t/5)+V((0,0,.25)) for t in range(6)]; k.tube(mat,pts,.42,7,.9,True,1); e=pts[0]; d=(pts[0]-pts[1]).normalized(); k.tube(mat,[e,e+d*.9+V((0,0,.35)),e+d*1.5+V((0,0,1.1))],[.45,.38,.16],7,.85,True,1)
def saddle(k,c,X,Y,z,rise,over=1.6,mat='tile'):
    """upper gable with a curved ridge line that ends in horns; X = half length of the ridge, Y = half depth"""
    cx,cy=c; T=TILE['tile']; n=8; m=5; up=lambda u:1.3*abs(u)**3; L=math.hypot(Y,rise)
    def P(u,t,s): return V((cx+u*(X+over),cy+s*Y*(1-t),z+rise*t-.9*math.sin(math.pi*t)*(1-.3*t)+up(u)))
    for s in(-1,1):
        for i in range(n):
            for j in range(m):
                u0,u1=-1+2*i/n,-1+2*(i+1)/n; t0,t1=j/m,(j+1)/m; q=[P(u0,t0,s),P(u1,t0,s),P(u1,t1,s),P(u0,t1,s)]; uv=[(u*(X+over)/T,t*L/T) for u,t in((u0,t0),(u1,t0),(u1,t1),(u0,t1))]
                if s>0: q=q[::-1]; uv=uv[::-1]
                k.poly(mat,q,uv,1); k.quad('timber',[p-V((0,0,.5)) for p in q][::-1],.5,grain=(0,1,0))
        for u in(-1,1):
            for j in range(m): k.beam('timber',P(u,j/m,s)-V((0,0,.3)),P(u,(j+1)/m,s)-V((0,0,.3)),.35,1.1,.05)
    for u in(-1,1):
        x=cx+u*X; q=[V((x,cy-Y*.86,z-.2)),V((x,cy+Y*.86,z-.2)),V((x,cy,z+rise-.6))]; q=q if u>0 else q[::-1]; k.poly('plaster',q,[(p.y/22,p.z/22) for p in q],[1,1,.75]); k.beam('timber',(x+u*.15,cy-Y*.8,z+.2),(x+u*.15,cy+Y*.8,z+.2),.5,.6); k.beam('timber',(x+u*.15,cy,z),(x+u*.15,cy,z+rise-1),.5,.5)
    pts=[V((cx+(X+over)*u,cy,z+rise+.35+up(u))) for u in[-1+2*i/10 for i in range(11)]]; k.tube(mat,pts,.62,8,.9,True,1); k.tube(mat,[p+V((0,0,.75)) for p in pts],.42,8,1,True,1)
    for u in(-1,1): e=pts[0 if u<0 else -1]; k.tube(mat,[e+V((-u*.6,0,.4)),e+V((u*.7,0,1.2)),e+V((u*1.1,0,2.6))],[.75,.6,.12],8,.85,True,1)
def rope_swag(k,p0,p1,sag,r=.28,n=10,tassels=3):
    p0,p1=V(p0),V(p1); h=lambda t:sag*(1-(2*t-1)**2); k.tube('rope',[p0.lerp(p1,i/n)-V((0,0,h(i/n))) for i in range(n+1)],[r*(.6+.8*(1-(2*i/n-1)**2)) for i in range(n+1)],7,1)
    for i in range(tassels): t=(i+1)/(tassels+1); c=p0.lerp(p1,t); z=c.z-h(t)-r; k.ring('linen2',[(.05,z-1.9),(.34,z-1.8),(.16,z-.5),(.2,z)],7,(c.x,c.y),1,[.7,.9,1,.8])
# ------------------------------------------------------------------ way gates
def vgate(name='vgate',broken=False):
    """red way gate: leaning round posts, upswept beam under a narrow tile cap, bell rope. Opening ~12"""
    k=Kit(name)
    for s in(-1,1):
        h=17.5; k.ring('stone',[(1.75,-2),(1.75,.5),(1.45,1.1),(0,1.1)],12,(s*7,0),2,[.7,1,1,.9]); k.tube('red',[(s*7,0,.8),(s*6.75,0,h*.5),(s*6.45,0,h)],[1.05,.95,.86],12,[.75,1,.95]); k.ring('dark',[(1.12,1.1),(1.16,1.2),(1.12,3.2),(1.04,3.3)],12,(s*6.99,0),1); solid(k,(s*6.75,0,8),(2,2,18),(0,-s*1.8,0))
    k.beam('red',(-8.6,0,13.2),(8.6,0,13.2),.85,1.3,.12); [k.box('timber',(s*7.95,0,13.25),(.5,1.3,.7),(0,s*8,0),.08) for s in(-1,1)]
    if broken:
        k.beam('red',(-10.5,0,18.6),(2.2,.1,17.7),1.5,1.5,.15,.9); k.beam('red',(3.6,-3.4,.5),(12.8,-1.0,1.7),1.5,1.5,.15,.7); solidbeam(k,(3.6,-3.4,.5),(12.8,-1,1.7),1.5); [k.box('tile',(U(1,10),U(-5,-1.5),.25),(U(1,2),U(.8,1.4),.3),(U(-9,9),U(-9,9),U(0,90)),.06,.8) for _ in range(9)]
        k.box('tile',(-4.4,0,19.7),(12,2.7,.5),(0,4,0),.12); k.tube('rope',[(-3.5,.0,12.6),(-3.3,.1,9.5),(-3.6,.1,6.2)],.24,6,1); return k
    P=lambda u:V((u*11.2,0,18.0+1.7*abs(u)**2.6)); n=10
    for i in range(n): a,b=P(-1+2*i/n),P(-1+2*(i+1)/n); k.beam('red',a,b+(b-a)*.04,1.35,1.5,.06); k.beam('timber',a+V((0,0,1)),b+(b-a)*.04+V((0,0,1)),1.9,.55,.05)
    for s in(-1,1):
        for i in range(n):
            a,b=P(-1+2*i/n)+V((0,0,2.5)),P(-1+2*(i+1)/n)+V((0,0,2.5)); o=V((0,s*2.0,-1.2)); q=[a+o,b+o,b,a]; uv=[((-1+2*(i+w)/n)*1.25,v) for w,v in((0,0),(1,0),(1,.27),(0,.27))]
            if s>0: q=q[::-1]; uv=uv[::-1]
            k.poly('tile',q,uv,[.95]*4); k.quad('timber',[p-V((0,0,.25)) for p in q][::-1],.5,grain=(0,1,0)); e=[a+o-V((0,0,.25)),b+o-V((0,0,.25)),b+o,a+o]; k.quad('tile',e if s<0 else e[::-1],.7)
    k.tube('tile',[P(-1+2*i/n)+V((0,0,2.65)) for i in range(n+1)],.36,7,.9,True,1); [k.tube('tile',[P(s)+V((0,0,2.6)),P(s)+V((s*.8,0,3.1)),P(s)+V((s*1.3,0,4.2))],[.45,.36,.1],7,.85,True,1) for s in(-1,1)]
    k.box('timber',(0,-.1,15.6),(2.7,.7,3.5),bev=.12); k.box('ochre',(0,-.42,15.6),(2.1,.2,2.9),bev=.05,grain=(0,0,1))
    rope_swag(k,(-5.9,-.75,12.7),(5.9,-.75,12.7),1.7); k.ring('bronze',[(0,9.2),(.62,9.2),(.66,9.4),(.46,10.2),(.2,10.5),(0,10.5)],10,(0,-.75),1); return k
def vgate_b(): return vgate('vgate_b',True)
# ------------------------------------------------------------------ stairs, 14 wide, rises 10 over 22 toward +Y
def steps():
    k=Kit('steps'); r=random.Random(4)
    for i in range(10):
        x=-7
        while x<6.9:
            w=min(r.uniform(3,5.4),7-x); w=7-x if 7-x-w<1.6 else w; k.box('stone',(x+w/2,i*2.2+1.25+r.uniform(-.1,.1),i+r.uniform(-.06,.06)),(w-.08,2.75,2.05),(r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.8,.8)),.17,r.uniform(.78,1.02),grain=(0,0,1)); x+=w
    for s in(-1,1):
        for i in range(6): t=(i+.5)/6; k.box('stone',(s*7.9,t*22,t*10+.55),(1.7,3.9,2.6),(24.4+r.uniform(-2,2),r.uniform(-3,3),r.uniform(-3,3)),.25,r.uniform(.7,.95),grain=(0,1,0))
    a=math.atan2(10,22); L=math.hypot(22,10); c=V((0,11,5)); n=V((0,-math.sin(a),math.cos(a))); solid(k,c+n*(.95-1.5),(16.6,L,3),(math.degrees(a),0,0)); [solid(k,c+n*.6+V((s*7.9,0,0)),(1.7,L,3),(math.degrees(a),0,0)) for s in(-1,1)]; return k
def kerb():
    """row of sunken edge stones along a path, 14 long on X"""
    k=Kit('kerb'); r=random.Random(12); x=-7
    while x<6.8: w=r.uniform(1.4,3.1); w=min(w,7-x); k.box('stone',(x+w/2,r.uniform(-.25,.25),r.uniform(-.25,.1)),(w-.12,r.uniform(1.1,1.7),1.9),(r.uniform(-7,7),r.uniform(-5,5),r.uniform(-9,9)),.24,r.uniform(.72,1),grain=(0,0,1)); x+=w
    return k
def slabs():
    """worn flagstones, 14 x 14, almost level with the ground"""
    k=Kit('slabs'); r=random.Random(21); y=-7
    while y<6.5:
        h=r.uniform(2.4,3.6); h=min(h,7-y); x=-7+r.uniform(0,1)
        while x<6:
            w=min(r.uniform(2.6,5),7-x)
            if r.random()>.09: k.box('stone',(x+w/2,y+h/2,-.35+r.uniform(-.08,.08)),(w-.35,h-.35,1.1),(r.uniform(-1.6,1.6),r.uniform(-1.6,1.6),r.uniform(-3,3)),.2,r.uniform(.72,1),grain=(0,0,1))
            x+=w
        y+=h
    return k
# ------------------------------------------------------------------ shrine
def shrine():
    """hill shrine: stone base, raised hall on red posts, two swept roofs, bell rope and offering box"""
    k=Kit('shrine'); k.box('stone',(0,0,1),(46,38,5),bev=.35); solid(k,(0,0,1),(46,38,5))
    for i in range(3): k.box('stone',(0,-19.6-1.6*(2-i),.3+i*1.1-.6),(15,1.9,1.4),bev=.15); solid(k,(0,-19.6-1.6*(2-i),.3+i*1.1-.6),(15,1.9,1.4))
    k.box('timber',(0,0,6.1),(37,29,.8),bev=.1,grain=(1,0,0)); solid(k,(0,0,5.0),(37,29,3)); [k.box('dark',(0,0,4.6),(34,26,2.2))]
    for x in(-17.6,-10.6,-3.6,3.6,10.6,17.6):
        for y in(-13.6,13.6): k.ring('stone',[(1.1,3.4),(1.1,3.9),(.9,4.1),(0,4.1)],10,(x,y),1); k.tube('red',[(x,y,3.8),(x,y,17.6)],[.82,.74],12,[.8,1]); solid(k,(x,y,11),(1.5,1.5,14))
    for y in(-6.8,0,6.8):
        for x in(-17.6,17.6): k.tube('red',[(x,y,3.8),(x,y,17.6)],[.82,.74],12,[.8,1]); solid(k,(x,y,11),(1.5,1.5,14))
    for i in range(4): k.box('timber',(0,-15.2-1.7*(3-i),3.7+i*.72),(10.6,2.0,.5),bev=.08,grain=(1,0,0)); solid(k,(0,-15.2-1.7*(3-i),3.45+i*.72),(10.6,2.0,1))
    for x0,x1 in((-17.6,-5.6),(5.6,17.6)): k.rail((x0,-13.6),(x1,-13.6),6.5,3.0,1.5,'red'); solid(k,((x0+x1)/2,-13.6,8.2),(x1-x0,.5,3.4))
    for s in(-1,1): k.rail((s*17.6,-13.6),(s*17.6,13.6),6.5,3.0,1.5,'red'); solid(k,(s*17.6,0,8.2),(.5,27.2,3.4))
    k.rail((-17.6,13.6),(17.6,13.6),6.5,3.0,1.5,'red'); solid(k,(0,13.6,8.2),(35.2,.5,3.4))
    f={'F':[(2,7.2,7.6,14.6),(17.8,23,7.6,14.6)],'R':[(3,14,9,13.6)],'L':[(3,14,9,13.6)]}; u=shell(k,-12.5,12.5,-8.5,8.5,6.5,11,f); solid(k,(0,0,12),(25,17,11))
    for o in f['F']: k.window(*u['F'][:3],(o[0]+o[1])/2,o[2],5.2,7,'paper',bars=4,cross=4)
    for S in'RL': k.window(*u[S][:3],8.5,9,11,4.6,'paper',bars=9,cross=1)
    k.box('red',(0,-8.7,11.2),(8.4,.5,9.4),grain=(0,0,1)); [k.box('timber',(x,-9.05,11.2),(.5,.5,9.4),bev=.05) for x in(-4.2,0,4.2)]; [k.box('bronze',(x,-9.0,z),(3.6,.2,.6),bev=.05) for x in(-2.1,2.1) for z in(8.2,14)]
    for y in(-13.6,13.6): k.beam('red',(-19.2,y,16.6),(19.2,y,16.6),.9,1.3,.12); k.beam('timber',(-18.6,y,17.9),(18.6,y,17.9),1.2,.8,.1)
    for x in(-17.6,17.6): k.beam('red',(x,-15.2,16.6),(x,15.2,16.6),.9,1.3,.12); k.beam('timber',(x,-14.6,17.9),(x,14.6,17.9),1.2,.8,.1)
    for x in(-17.6,-10.6,-3.6,3.6,10.6,17.6):
        for s in(-1,1): k.box('timber',(x,s*14.6,18.3),(.8,3.4,.7),bev=.1); k.box('timber',(x,s*15.6,18.9),(.7,3.6,.6),bev=.1)
    hip(k,(0,0),24.5,20.5,19.0,12.4,8.8,26.8,2.3,1.0,10,5); k.box('plaster',(0,0,28),(23.4,16.4,5)); [k.box('timber',(0,0,z),(24,17,.6),bev=.08) for z in(26.9,30.2)]; [k.beam('timber',(x,s*8.35,26.5),(x,s*8.35,30.5),.5,.4) for x in(-9,-4.5,0,4.5,9) for s in(-1,1)]
    hip(k,(0,0),17.5,13.6,30.2,11.2,7.2,34.2,1.7,.6,8,4); saddle(k,(0,0),10.4,8.2,33.8,7.6,1.4)
    rope_swag(k,(-9.6,-14.5,15.7),(9.6,-14.5,15.7),2.4,.62,12,4); k.ring('bronze',[(0,13.8),(.8,13.8),(.95,14.2),(.95,15),(.5,15.6),(0,15.7)],12,(0,-11.8),1); k.tube('linen',[(0,-11.8,13.8),(.1,-11.8,10.6),(0,-11.8,8.8)],[.24,.28,.34],7,1)
    k.box('timber',(0,-11.4,7.5),(5,2.3,2),bev=.12,grain=(1,0,0)); [k.box('trim',(-2.1+i*.6,-11.4,8.55),(.22,2.2,.22)) for i in range(8)]; solid(k,(0,-11.4,7.5),(5,2.3,2))
    [hang(k,x,-14.6,16.0,1.2,1.7) for x in(-14.1,14.1)]; return k
# ------------------------------------------------------------------ tea house and parasol
def teahouse():
    """roadside tea house: raised open front room, paper screens, one swept roof with a small gable"""
    k=Kit('teahouse'); x0,x1,y0,y1=-15,15,-10,10; k.box('stone',(0,0,-.2),(33,23,2.4),bev=.25); solid(k,(0,0,-.2),(33,23,2.4))
    k.box('timber',(0,0,1.6),(31,21,.7),bev=.08,grain=(1,0,0)); solid(k,(0,0,1.4),(31,21,1.1)); k.box('stone',(-4,-12.6,.1),(9,2.2,1.6),bev=.2); solid(k,(-4,-12.6,.1),(9,2.2,1.6))
    for x in(-14.6,-7.2,.6,7.6,14.6): k.beam('timber',(x,-9.7,1.8),(x,-9.7,12.6),.85,.85,.1); solid(k,(x,-9.7,7),(.85,.85,11))
    f={'F':[(3,9,2,9.6),(21,27,5,9.4)],'R':[(3,8,5,9.2)],'L':[(3,8,5,9.2)],'B':[(6,12,5,9.2),(18,24,5,9.2)]}; s=shell(k,x0,x1,-.5,y1,1.9,10.7,f); solid(k,(0,4.75,7.2),(30,10.5,10.8))
    k.door(*s['F'][:3],6,1.9,6,7.6,'slide',False); k.window(*s['F'][:3],24,5,6,4.4,'paper',bars=3,cross=2); [k.window(*s[S][:3],5.5,5,5,4.2,'paper',bars=3,cross=1) for S in'RL']; [k.window(*s['B'][:3],u,5,6,4.2,'paper',bars=3,cross=1) for u in(9,21)]
    k.box('timber',(0,-9.7,12.4),(31,.9,1),bev=.1); [k.box('timber',(q*14.8,-5,12.4),(.8,10,1),bev=.1) for q in(-1,1)]; [k.beam('timber',(q*14.6,-9.7,4.6),(q*14.6,-.5,4.6),.4,.4,.05) for q in(-1,1)]; [solid(k,(q*14.6,-5.1,3.4),(.5,9.2,3)) for q in(-1,1)]; [k.beam('timber',(q*14.6,y,1.9),(q*14.6,y,4.6),.25,.25,0) for q in(-1,1) for y in(-8,-6.4,-4.8,-3.2,-1.7)]
    k.box('ochre',(6.5,-3.6,3.6),(13,2.4,3.4),bev=.08,grain=(0,0,1)); k.box('timber',(6.5,-3.6,5.5),(13.8,3,.4),bev=.08,grain=(1,0,0)); solid(k,(6.5,-3.6,3.8),(13.8,3,3.8))
    for x,q in((3,1),(9.4,.8)): k.ring('iron',[(0,5.7),(.8*q,5.7),(1.05*q,6.3),(.9*q,7),(.35*q,7.4),(.2*q,7.7),(0,7.7)],12,(x,-3.6),1,[.6,.8,1,1,1,.9,.8]); k.tube('iron',[(x+.9*q,-3.6,6.4),(x+1.6*q,-3.6,7.1)],[.2,.1],6)
    [bowl(k,x,-4.2,5.7,.42) for x in(5,6.2,7.4)]
    for x,y in((-10,-5),(-3.4,-5.6)): k.box('timber',(x,y,3.4),(4.6,3,.35),bev=.08,grain=(1,0,0)); [k.box('timber',(x+a*1.9,y+b*1.1,2.6),(.35,.35,1.4)) for a in(-1,1) for b in(-1,1)]; solid(k,(x,y,2.7),(4.6,3,1.8)); [k.box('cloth',(x,y+a*2.6,2.1),(2,1.7,.35),bev=.12) for a in(-1,1)]; bowl(k,x-.8,y,3.6,.36); k.ring('foil',[(0,3.6),(.45,3.6),(.55,4.1),(.3,4.5),(0,4.6)],9,(x+.7,y),1)
    hip(k,(0,0),19.6,14.8,13.0,9.6,5.6,19.0,2.0,.9,10,5); saddle(k,(0,0),9.4,6.6,18.2,6.0,1.4)
    k.beam('timber',(-14.2,-9.95,11.5),(7.2,-9.95,11.5),.18,.18,.03)
    for i in range(6): x=-12.6+i*3.55; k.box('linen',(x,-10.3,10.25),(3.3,.09,2.3),(0,0,U(-1.2,1.2)))
    for x in(-9.05,-1.95): mark(k,'mk_tea',(x,-10.42,10.2),1.05)
    k.beam('timber',(18.6,-14.5,-2),(18.6,-14.5,9.4),.6,.6,.08); solid(k,(18.6,-14.5,4),(.7,.7,12)); k.beam('timber',(18.6,-14.5,8.8),(22.2,-14.5,8.8),.4,.5,.06); board(k,(20.6,-14.5,6.2),2.8,3.6,'ochre'); mark(k,'mk_tea',(20.6,-14.82,6.2),1.2); [k.beam('iron',(x,-14.5,8.1),(x,-14.5,8.7),.08,.08,0) for x in(19.8,21.4)]
    [hang(k,x,-12.2,12.9,.9,1.5) for x in(-11,11)]; return k
def parasol():
    k=Kit('parasol'); k.tube('timber',[(0,0,-1),(0,0,11.4)],[.22,.18],8,1); solid(k,(0,0,5),(.5,.5,12)); n=16
    for i in range(n):
        a,b=[2*math.pi*(i+q)/n for q in(0,1)]; q=[V((COS(a)*6.4,SIN(a)*6.4,8.7)),V((COS(b)*6.4,SIN(b)*6.4,8.7)),V((COS(b)*3.2,SIN(b)*3.2,10.4)),V((COS(a)*3.2,SIN(a)*3.2,10.4))]; k.poly('cloth',q,[(0,0)]*4,[.9,.9,1,1]); k.poly('cloth',[p-V((0,0,.06)) for p in q[::-1]],[(0,0)]*4,.65); t=[q[3],q[2],V((0,0,11.3))]; k.poly('cloth',t,[(0,0)]*3,1); k.poly('cloth',[p-V((0,0,.06)) for p in t[::-1]],[(0,0)]*3,.6); k.beam('timber',(0,0,8.0),(COS(a)*3.2,SIN(a)*3.2,10.2),.1,.1,0)
    k.disc('timber',(0,0,11.5),(0,0,1),.4,.6,8); return k
# ------------------------------------------------------------------ watchtower
def wtower():
    """deserted watchtower: stone foot, four legs with a stair inside, plank room with half its roof gone. Climbable to the top floor"""
    k=Kit('wtower'); r=random.Random(7); H=[0,10,20,30]; w=9.5
    for i in range(20):
        a=i*2*math.pi/20
        if i in(14,15,16): continue
        for c in range(3 if i%5 else 2): R=16; k.box('stone',(R*COS(a),R*SIN(a),c*1.7-.4),(5.1,2.4,1.75),(r.uniform(-3,3),r.uniform(-3,3),math.degrees(a)+90+r.uniform(-4,4)),.2,r.uniform(.72,1),grain=(0,0,1))
        solid(k,(16*COS(a),16*SIN(a),.6),(5.1,2.4,5.4 if i%5 else 3.7),(0,0,math.degrees(a)+90))
    for a in(-1,1):
        for b in(-1,1): k.beam('timber',(a*(w+1),b*(w+1),-3),(a*(w+.6),b*(w+.6),41 if (a,b)!=(1,1) else 35),1.5,1.5,.16); solid(k,(a*(w+.8),b*(w+.8),18),(1.6,1.6,42))
    for z in H[1:]:
        q=w+.8; [k.beam('timber',(-q-1,s*q,z-1),(q+1,s*q,z-1),1,1.1,.1) for s in(-1,1)]; [k.beam('timber',(s*q,-q-1,z-1),(s*q,q+1,z-1),1,1.1,.1) for s in(-1,1)]
    for z in(0,10,20):
        for s in(-1,1):
            if z>0 or s>0: k.beam('timber',(-w*s,s*(w+.8),z+.5),(w*s,s*(w+.8),z+8.5),.6,.8,.06,.85); solidbeam(k,(-w*s,s*(w+.8),z+.5),(w*s,s*(w+.8),z+8.5),.6,.8)
            if r.random()<.8: k.beam('timber',(s*(w+.8),-w*s,z+8.5),(s*(w+.8),w*s,z+.5),.6,.8,.06,.85); solidbeam(k,(s*(w+.8),-w*s,z+8.5),(s*(w+.8),w*s,z+.5),.6,.8)
    for fi,z in enumerate(H[1:]):
        sg=1 if fi%2==0 else -1; d=sg   # stair arriving here lies on side sg
        for i in range(12):
            x=-w+.8+i*(2*w-1.6)/11
            if x*sg>w-6.2: [k.box('timber',(x,s*(w-1.6),z-.2),(1.66,3.2,.4),(0,r.uniform(-1,1),0),.05,r.uniform(.7,1)) for s in(-1,1)]
            else: k.box('timber',(x,0,z-.2),(1.66,2*w-r.uniform(0,.6),.4),(0,r.uniform(-1,1),0),.05,r.uniform(.7,1))
        solid(k,(-sg*3.0,0,z-.4),(2*w-6,2*w,.8)); [solid(k,(sg*(w-3),s*(w-1.6),z-.4),(6,3.2,.8)) for s in(-1,1)]
        a=V((sg*(w-3),d*(-w+1.4),z-10)); b=V((sg*(w-3),d*(w-3.2),z)); n=13
        for i in range(n): p=a.lerp(b,(i+.75)/n); k.box('timber',p-V((0,0,.12)),(4.4,1.3,.3),bev=.05,col=r.uniform(.75,1),grain=(1,0,0))
        [k.beam('timber',a+V((s*2.3,0,-.3)),b+V((s*2.3,0,-.3)),.45,1.1,.05,.8) for s in(-1,1)]; solidbeam(k,a+V((0,0,-.35)),b+V((0,0,-.35)),4.6,.7)
    z=30; q=10.8; k.box('ochre',(0,q,z+4.5),(2*q,.5,8.6),grain=(0,0,1)); [k.beam('timber',(x,q+.3,z),(x,q+.3,z+9),.5,.4) for x in(-q,-3.5,3.5,q)]; solid(k,(0,q,z+4.5),(2*q,.7,8.6))
    k.box('ochre',(-q,3,z+4.5),(.5,2*q-6,8.6),grain=(0,0,1)); solid(k,(-q,3,z+4.5),(.7,2*q-6,8.6)); [k.rail((x0,y0),(x1,y1),z,3) for x0,y0,x1,y1 in((-q,-q,q,-q),(q,-q,q,q))]; solid(k,(0,-q,z+1.6),(2*q,.5,3.2)); solid(k,(q,0,z+1.6),(.5,2*q,3.2))
    m=Kit('m'); hip(m,(0,0),15.5,15.5,z+9.6,1.2,1.2,z+18.5,2.2,1.1,8,5)
    for mt,L in m.m.items():
        for p in L:   # roof torn open toward +X/+Y
            c=sum(p[0],V())/len(p[0])
            if mt=='tile' and c.x+c.y*.9>6+2.2*math.sin(c.x*1.3+c.z): continue
            if mt!='tile' and c.x+c.y*.9>12+3*math.sin(c.y*2): continue
            k.m.setdefault(mt,[]).append(p)
    k.beam('timber',(0,0,z+10),(0,0,z+20.5),.8,.8,.1); k.beam('timber',(-q,-q,z+9.4),(q,-q,z+9.4),.8,.9,.1); k.beam('timber',(-q,-q,z+9.4),(-q,q,z+9.4),.8,.9,.1); k.beam('timber',(-q,q,z+9.4),(q*.6,q,z+9.4),.8,.9,.1); [k.beam('timber',(-q,-q*s,z+9.6),(0,0,z+10.4),.6,.7,.08) for s in(-1,1)]
    for i in range(16): a=r.uniform(0,6.28); R=r.uniform(18.5,24); k.box('tile' if i%3 else 'timber',(R*COS(a),R*SIN(a),.0),(r.uniform(1,3.4),r.uniform(.8,1.4),.35),(r.uniform(-12,12),r.uniform(-12,12),r.uniform(0,180)),.06,.75)
    q=[(-11.3,-1,z+8),(-11.3,-4.4,z+8),(-11.3,-4.2,z-1.5),(-11.3,-1.6,z-3.2)]; k.poly('cloth',q,[(0,0)]*4,.8); k.poly('cloth',q[::-1],[(0,0)]*4,.8); return k
# ------------------------------------------------------------------ rope bridges, along Y, origin = middle, ends at z=0
def rbridge(name,L,sag,seed):
    k=Kit(name); r=random.Random(seed); Z=lambda y:-sag*(1-(2*y/L)**2); n=round(L/1.75); W=7.4
    for i in range(n):
        y=-L/2+L*(i+.5)/n; a=math.degrees(math.atan2(Z(y+.5)-Z(y-.5),1)); k.box('timber',(r.uniform(-.25,.25),y,Z(y)-.16),(W+r.uniform(-.5,.4),1.42,.34),(a+r.uniform(-2,2),5 if i%9==5 else r.uniform(-1.6,1.6),r.uniform(-2,2)),.06,r.uniform(.68,1.02),grain=(1,0,0))
    N=16
    for s in(-1,1):
        P=lambda y,h:V((s*(W/2-.35),y,Z(y)+h)); ys=[-L/2+L*i/N for i in range(N+1)]
        k.tube('rope',[P(y,-.45) for y in ys],.24,6,.8); k.tube('rope',[P(y,3.5)+V((s*.35,0,0)) for y in ys],.24,6,1); k.tube('rope',[P(y,1.7)+V((s*.2,0,0)) for y in ys],.13,5,.9)
        for y in ys[1:-1]: k.tube('rope',[P(y,-.4),P(y,3.5)+V((s*.35,0,0))],.1,4,.9,False)
        for e in(-1,1):
            y=e*(L/2+.4); x=s*(W/2+.1); k.tube('timber',[(x,y,-6),(x,y,5.6)],[.72,.62],9,[.7,1]); [k.ring('rope',[(.70,h),(.92,h+.12),(.92,h+.75),(.70,h+.9)],9,(x,y),2) for h in(-.7,1.4,3.1)]; k.ring('timber',[(.7,5.5),(.8,5.7),(.5,6.2),(0,6.35)],9,(x,y),1); k.tube('rope',[(x,y,3.7),(x+s*1.6,y+e*6,-.6)],.18,5,.9); k.box('timber',(x+s*1.6,y+e*6,-.6),(.6,.6,2.6),(e*-18,0,0),.08); solid(k,(x,y,0),(1.4,1.4,12))
    for i in range(10): y0,y1=-L/2+L*i/10,-L/2+L*(i+1)/10; solidbeam(k,(0,y0-.2,Z(y0)-.42),(0,y1+.2,Z(y1)-.42),W,.8)
    return k
def rb96(): return rbridge('rb96',96,7.5,3)
def rb72(): return rbridge('rb72',72,5.5,5)
# ------------------------------------------------------------------ bamboo
def bamboo(name,seed,n,H,spread):
    k=Kit(name); r=random.Random(seed)
    for c in range(n):
        a=c*2.4+r.uniform(-.4,.4); q=spread*math.sqrt((c+.4)/n); h=H*r.uniform(.74,1.08); R=r.uniform(.42,.62); la=a+r.uniform(-.7,.7); lean=r.uniform(3,9); o=V((math.cos(a)*q,math.sin(a)*q,-1)); solid(k,o+V((math.cos(la)*.3,math.sin(la)*.3,9)),(1.1,1.1,18))
        at=lambda t:o+V((math.cos(la)*lean*t**2.3,math.sin(la)*lean*t**2.3,(h+1)*(t-.05*t**4))); pts=[];rad=[];cl=[]; m=11; tone=r.uniform(.8,1.05)
        for i in range(m): t=i/m; rr=R*(1-.72*t**1.4); pts+=[at(t),at(t+.006),at(t+.012)]; rad+=[rr*.96,rr*1.24,rr*.96]; cl+=[tone*.8,tone*1.15,tone*(.72 if i<2 else .95)]
        pts.append(at(1)); rad.append(.05); cl.append(tone); k.tube('cane',pts,rad,6,cl,False)
        for i in range(5,12):
            t=min(.985,i/m+.006); b0=i*2.6+c
            for g in range(2 if i<11 else 3):
                b=b0+g*math.pi+r.uniform(-.5,.5); d=V((math.cos(b),math.sin(b),.35)).normalized(); l=r.uniform(3,5.5)*(1.15-.35*t); p0=at(t); p1=p0+d*l; k.tube('cane',[p0,p0+d*l*.55+V((0,0,.25)),p1-V((0,0,.5))],[.1,.07,.03],3,tone*.9,False)
                for j in range(9):
                    f=.25+.75*(j+.5)/9; p=p0.lerp(p1,f)-V((0,0,.5*f*f)); s=1 if j%2 else -1; side=V((-d.y,d.x,0)); v=(d*r.uniform(.5,1)+side*s*r.uniform(.3,1)+V((0,0,r.uniform(-.75,-.1)))).normalized(); Lf=r.uniform(2.6,4.2); w=Lf*.125; x=v.cross(V((0,0,1))).normalized(); tn=r.uniform(.72,1.12)
                    k.poly('bleaf',[p,p+v*Lf*.35-x*w,p+v*Lf-V((0,0,.1*Lf)),p+v*Lf*.35+x*w],[(0,0)]*4,[tn*.8,tn,tn*1.08,tn])
    return k
def bamboo_a(): return bamboo('bamboo_a',1,9,56,7.5)
def bamboo_b(): return bamboo('bamboo_b',2,6,46,5)
def bamboo_c(): return bamboo('bamboo_c',3,11,64,9.5)
# ------------------------------------------------------------------ hollow giant log, along X, 170 long
def fallen():
    k=Kit('fallen'); L=170; r=random.Random(9); S=26; N=34; T=TILE['bark']; prof=lambda t:15.5-4.2*t; inner=.80
    nz=lambda a,t:1+.075*NN.noise(V((math.cos(a)*1.6,math.sin(a)*1.6,t*7)))+.045*math.cos(a*7+t*3)
    ax=lambda t:V((-L/2+L*t,3.2*math.sin(t*2.6),1.8*math.sin(t*3.4+.5)))
    def P(i,j,f):
        a=2*math.pi*j/S; t=i/N; e=(.030*NN.noise(V((math.cos(a)*2.4,math.sin(a)*2.4,3)))+.012*math.sin(a*5)) if i in(0,N) else 0; t2=t+e*(1 if i==0 else 1.6); R=prof(t)*nz(a,t)*f; return ax(t2)+V((0,math.cos(a)*R,math.sin(a)*R))
    hole=lambda i,j:(21<=i<=24 and 5<=j%S<=9) or (9<=i<=10 and 9<=j%S<=11)
    for i in range(N):
        for j in range(S):
            if hole(i,j): continue
            uv=[((j+u)/S*6,(i+v)*L/N/T) for v,u in((0,0),(1,0),(1,1),(0,1))]; top=.5+.5*math.sin(2*math.pi*(j+.5)/S); q=[P(i,j,1),P(i+1,j,1),P(i+1,j+1,1),P(i,j+1,1)]; k.poly('bark',q,uv,.72+.3*top); q=[P(i,j,inner),P(i+1,j,inner),P(i+1,j+1,inner),P(i,j+1,inner)]; k.poly('bark',q[::-1],uv[::-1],.45)
            for (a0,b0),(a1,b1),(i2,j2) in(((i,j),(i,j+1),(i-1,j)),((i+1,j+1),(i+1,j),(i+1,j)),((i+1,j),(i,j),(i,j-1)),((i,j+1),(i+1,j+1),(i,j+1))):
                if i2<0 or i2>=N or hole(i2,j2): q=[P(a0,b0,inner),P(a1,b1,inner),P(a1,b1,1),P(a0,b0,1)]; uv2=[(0,0),(.3,0),(.3,.2),(0,.2)]; k.poly('bark',q,uv2,.62); k.poly('bark',q[::-1],uv2[::-1],.62)
    for i in range(N):
        a,b=ax(i/N+(.02 if i==0 else 0)),ax((i+1)/N-(.02 if i==N-1 else 0)); w0,w1=[prof(t)*inner*.86 for t in(i/N,(i+1)/N)]; z0,z1=[-prof(t)*inner*.55 for t in(i/N,(i+1)/N)]; k.quad('dirt',[a+V((0,-w0,z0)),b+V((0,-w1,z1)),b+V((0,w1,z1)),a+V((0,w0,z0))],.8,grain=(1,0,0))
    for i in range(11):
        a=2*math.pi*i/11+r.uniform(-.15,.15); c=ax(0)+V((1.5,math.cos(a)*13,math.sin(a)*13)); d=V((-.35,math.cos(a),math.sin(a))); s=V((0,-math.sin(a),math.cos(a))); l=r.uniform(12,22)*(.55 if math.sin(a)<-.3 else 1); k.tube('bark',[c+V((7,0,0)),c+V((.5,0,0))+d*2.6,c+d*l*.55+s*r.uniform(-3,3)+V((-1.5,0,0)),c+d*l+s*r.uniform(-6,6)+V((-5,0,0))],[2.0,2.7,1.4,.2],7,[.8,1,1,.9]); solidbeam(k,c+d*2,c+d*l*.7,2.4)
    for t,a,l in((.42,60,17),(.62,118,14),(.80,75,11)): c=ax(t)+V((0,math.cos(RAD(a))*prof(t)*.9,math.sin(RAD(a))*prof(t)*.9)); d=V((.45,math.cos(RAD(a)),math.sin(RAD(a)))).normalized(); k.tube('bark',[c-d*1.5,c+d*l*.5,c+d*l*.9+V((1,0,1)),c+d*l+V((1.3,0,1))],[2.4,1.8,1.4,.4],9,1); solidbeam(k,c,c+d*l,3)
    for i in range(10):
        t=(i+.5)/10; c=ax(t); R0=prof(t)
        for a in range(0,360,45):
            if a==90 and i==6: continue
            solid(k,c+V((0,math.cos(RAD(a))*R0*.90,math.sin(RAD(a))*R0*.90)),(L/10+.6,R0*.80,R0*.20),(a-90,0,0))
        solid(k,c+V((0,0,-R0*inner*.55-.6)),(L/10+.6,R0*1.36,1.2))
    return k
def stump():
    """stump of a felled giant, 104 across, flat top 16 above the ground: fighting stage. Two roots are ramps (+X and -Y -X side)"""
    k=Kit('stump'); S=84; R=52; r=random.Random(3); T=TILE['bark']; H=16; rf=lambda a:1+.035*math.sin(a*9+1)+.05*NN.noise(V((math.cos(a)*2,math.sin(a)*2,5)))+.02*math.sin(a*23)
    pr=[(1.30,-6),(1.17,-1),(1.07,4),(1.02,9),(1.0,14.2),(.985,15.6),(.965,16)]
    G=lambda i,a:V((math.cos(a)*R*pr[i][0]*rf(a)*(1+(.05*math.sin(a*9+1) if i<3 else 0)),math.sin(a)*R*pr[i][0]*rf(a)*(1+(.05*math.sin(a*9+1) if i<3 else 0)),pr[i][1]))
    for j in range(S):
        a,b=2*math.pi*j/S,2*math.pi*(j+1)/S
        for i in range(len(pr)-1): k.poly('bark',[G(i,a),G(i,b),G(i+1,b),G(i+1,a)],[(j/S*20,pr[i][1]/T),((j+1)/S*20,pr[i][1]/T),((j+1)/S*20,pr[i+1][1]/T),(j/S*20,pr[i+1][1]/T)],[(.6,.75,.95,1,1,.85,.8)[i]]*2+[(.6,.75,.95,1,1,.85,.8)[i+1]]*2)
        rs=[.965,.93]+[.93-.0465*q for q in range(1,20)]+[0]
        for q in range(len(rs)-1):
            f=lambda s,an:V((math.cos(an)*R*s*(1+(rf(an)-1)*s)+(1-s)*4,math.sin(an)*R*s*(1+(rf(an)-1)*s)-(1-s)*3,H)); c0=[.55,.62][0] if q==0 else (.62 if q%2 else 1.0)+.05*math.sin(q*2.3); c1=(.62 if (q+1)%2 else 1.0)+.05*math.sin((q+1)*2.3)
            p=[f(rs[q],a),f(rs[q],b),f(rs[q+1],b),f(rs[q+1],a)]; uv=[(v.x/22,v.y/22) for v in p]; cc=[c0,c0,c1,c1]
            if q==len(rs)-2: p,uv,cc=p[:3],uv[:3],cc[:3]
            k.poly('ringwood',p,uv,cc)
    for i in range(5):  # old cracks filled with dark
        a=r.uniform(0,6.28); L=r.uniform(16,34); p0=V((math.cos(a)*48,math.sin(a)*48,H+.03)); p1=V((math.cos(a)*(48-L),math.sin(a)*(48-L),H+.03)); s=V((-math.sin(a),math.cos(a),0)); q=[p0-s*.8,p0+s*.8,p1]; k.poly('dark',q if (q[1]-q[0]).cross(q[2]-q[0]).z>0 else q[::-1],[(0,0)]*3,1)
    for i in range(13):
        a=2*math.pi*i/13; ramp=i in(0,8); q=88 if ramp else r.uniform(68,92); h=15.2 if ramp else r.uniform(8,13); w=6 if ramp else r.uniform(3.2,5); bend=0 if ramp else r.uniform(-.22,.22); at=lambda f,z,b=0:V((math.cos(a+bend*b)*f,math.sin(a+bend*b)*f,z))
        if ramp:
            k.tube('bark',[at(46,h-5.6),at(54,h-5.4),at(66,h-9.6),at(80,h-14.6),at(90,-6.5)],[6,6,5.6,5,3.2],11,[.9,1,1,.95,.8]); solidbeam(k,at(49,h-.2-.9),at(89,-1.6),8,2)
        else: k.tube('bark',[at(46,h-3),at(56,h*.55,.2),at(66,h*.2,.55),at(q*.95,-.4,.9),at(q+6,-4,1.2)],[w*1.1,w,w*.8,w*.55,w*.3],9,[.8,1,1,.95,.8]); solidbeam(k,at(52,h*.66-1,.1),at(q*.92,-1.2,.85),w*1.5,w*1.3)
    for i in range(8): solid(k,(0,0,H/2-3),(2*R*1.0,2*R*.2,H+6),(0,0,i*22.5))
    return k
# ------------------------------------------------------------------ giant weapons + scarred stones
def gstar():
    """giant throwing star, flat in the XZ plane, centre at 0, radius 17"""
    k=Kit('gstar'); R=17; a4=[(0,1.06),(1.0,.0),(0,-1.0),(-1.03,.0)]; nk=[(.27,.27),(.27,-.27),(-.27,-.27),(-.27,.27)]; seg=16
    for sd in(-1,1):
        w=lambda p,y:V((p[0]*R,sd*y,p[1]*R))
        def put(q,c,want): nn=(q[1]-q[0]).cross(q[-1]-q[0]); q2,c2=(q,c) if nn.dot(want)>0 else (q[::-1],c[::-1]); k.poly('steel',q2,[(p.x/8,p.z/8) for p in q2],c2)
        for i in range(4):
            T=a4[i]; m=(T[0]*.24,T[1]*.24); mid=(T[0]*.6,T[1]*.6)
            for n in(nk[i],nk[i-1]):
                f=(n[0]*.52,n[1]*.52); half=(T[0]*.5+n[0]*.5,T[1]*.5+n[1]*.5)
                for q,c in(([w(m,1.15),w(mid,.75),w(half,.10),w(n,.12)],[.8,1,.62,.6]),([w(mid,.75),w(T,.08),w(half,.10)],[1,.8,.62]),([w(m,1.15),w(n,.12),w(f,1.0)],[.8,.6,.75])): put(q,c,V((0,sd,0)))
        ring=lambda q,y:[V((math.cos(2*math.pi*i/seg)*q*R,sd*y,math.sin(2*math.pi*i/seg)*q*R)) for i in range(seg+1)]; A,B,C_,D0=ring(.13,1.35),ring(.255,1.35),ring(.265,.7),ring(.13,0)
        for i in range(seg):
            c=(B[i]+B[i+1])/2; o=V((c.x,0,c.z)); put([A[i],B[i],B[i+1],A[i+1]],[.85]*4,V((0,sd,0))); put([B[i],C_[i],C_[i+1],B[i+1]],[.6]*4,o); put([D0[i],A[i],A[i+1],D0[i+1]],[.45]*4,-o)
    [solid(k,(COS(RAD(a))*R*.52,0,SIN(RAD(a))*R*.52),(R*.86,1.6,R*.3),(0,-a,0)) for a in(0,90,180,270)]; return k
def gsword():
    """giant broken sword, point down at the origin, 58 high"""
    k=Kit('gsword'); w,th=3.3,.85; Z=[-3,6,14,22,30,36,40]; ed=lambda z:w*(.45+.55*min(1,(z+3)/12)); nick={14:.55,30:.8}
    for i in range(len(Z)-1):
        a,b=Z[i],Z[i+1]; wa,wb=ed(a),ed(b); na,nb=wa*(1-.32*nick.get(a,0)),wb*(1-.32*nick.get(b,0))
        for sd in(-1,1):
            F=lambda z,x,y:V((x,sd*y,z)); rows=[(-na,-nb,.05),(-wa*.45,-wb*.45,th),(wa*.6,wb*.6,th*.9),(wa,wb,.45)]
            for (p0,p1,y0),(q0,q1,y1) in zip(rows,rows[1:]): q=[F(a,p0,y0),F(a,q0,y1),F(b,q1,y1),F(b,p1,y0)]; nn=(q[1]-q[0]).cross(q[3]-q[0]); c=[.55 if y0<.1 else .8,.9,.95,.6 if y0<.1 else .85]; q,c=(q,c) if nn.y*sd>0 else (q[::-1],c[::-1]); k.poly('steel',q,[(p.x/8,p.z/8) for p in q],c)
        k.poly('steel',[V((wa,-.45,a)),V((wa,.45,a)),V((wb,.45,b)),V((wb,-.45,b))],[(0,0)]*4,.7)
    k.ring('bronze',[(0,40),(5.2,40),(5.6,40.5),(5.2,41.2),(0,41.2)],14,(0,0),2,[.6,.8,1,1,.9]); k.tube('wrap',[(0,0,41),(0,.1,50),(.2,0,57)],[1.5,1.35,1.45],10,[.7,1,.9]); k.ring('bronze',[(1.4,56.6),(1.9,56.9),(1.9,58),(.8,58.8),(0,58.9)],12,(0,0),1)
    for i in range(7): z=42+i*2.1; [k.beam('linen2',(-1.35,sd*.95,z),(1.35,sd*.95,z+1.9),.3,.16,0,.8) for sd in(-1,1)]
    k.tube('cloth',[(1.2,-1,55),(3.2,-1.6,50),(3.0,-1.2,45),(4.0,-1.5,41.5)],[.35,.6,.45,.1],6,.9); solid(k,(0,0,20),(5.6,1.6,42)); solid(k,(0,0,40.6),(9.6,9.6,1.4)); solid(k,(0,0,50),(2.8,2.8,18)); return k
def scar(name,sd,H,Rx,Ry,cuts):
    """standing stone with deep blade cuts on the -Y side"""
    k=Kit(name); S,N=64,46; T=30
    def P(i,j):
        a=2*math.pi*i/S; v=j/N; z=-3+(H+3)*v; tp=(1-.32*v**2.2)*(1 if v<.93 else max(.02,math.sqrt(max(0,1-((v-.93)/.07)**2)))); c,s=math.cos(a),math.sin(a); sq=(abs(c)**3.2+abs(s)**3.2)**(-1/3.2); q=V((c*2+sd,s*2,z*.14)); R=sq*tp*(1+.16*NN.noise(q)+.05*NN.noise(q*4)); x,y=c*Rx*R,s*Ry*R
        if s<.15:
            for cx,cz,an,L,dp in cuts:
                u=(x-cx)*COS(RAD(an))+(z-cz)*SIN(RAD(an)); w=-(x-cx)*SIN(RAD(an))+(z-cz)*COS(RAD(an))+.006*u*u
                if abs(u)<L: y+=dp*math.exp(-(w/.34)**2)*(1-(u/L)**2)**.5
        return V((x+z*.05,y,z))
    G=[[P(i%S,j) for j in range(N+1)] for i in range(S+1)]
    for i in range(S):
        for j in range(N): q=[G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]]; k.poly('cliff',q,[((i+a)/S*max(1,round(math.pi*(Rx+Ry)/T)),(j+b)*H/N/T) for a,b in((0,0),(1,0),(1,1),(0,1))],[.72+.3*min(1,(p.z+3)/10) for p in q])
    solid(k,(0,0,H*.32),(Rx*1.75,Ry*1.75,H*.8)); solid(k,(H*.035,0,H*.78),(Rx*1.35,Ry*1.35,H*.36)); return k
def scar_a(): return scar('scar_a',3,17,5.4,3.2,[(-.6,9.5,38,6.5,1.5),(.9,7.6,38,6,1.3),(-.4,12.6,-22,4.5,1.0)])
def scar_b(): return scar('scar_b',8,11,6.4,3.6,[(0,5.6,-32,6,1.5),(-.5,6.5,41,5.5,1.4),(1.8,3.0,-30,4,.9)])
def waylamp():
    """leaning lamp post for the forest ways"""
    k=Kit('waylamp'); k.tube('timber',[(0,0,-2),(0,0,5),(.1,0,10.4)],[.5,.42,.36],8,[.7,1,1]); k.box('stone',(0,0,.1),(1.9,1.9,1.3),(0,0,14),.2); solid(k,(0,0,5),(.9,.9,12)); k.beam('timber',(-.9,0,9.7),(3.2,0,9.7),.36,.42,.05); k.beam('timber',(.1,0,7.6),(1.9,0,9.6),.26,.3,.04)
    for s in(-1,1): q=[(-1.4,s*1.1,10.2),(3.8,s*1.1,10.2),(3.8,0,11.1),(-1.4,0,11.1)]; k.quad('tile',q if s<0 else q[::-1],1,grain=(0,-s,.6)); k.quad('timber',[(a,b,c-.15) for a,b,c in(q if s>0 else q[::-1])],.6,grain=(1,0,0))
    k.beam('timber',(-1.5,0,11.1),(3.9,0,11.1),.4,.3,.05); k.beam('iron',(2.5,0,9.6),(2.5,0,9.1),.07,.07,0); b=9.1; s=1.3; k.ring('paper',[(.35*s,b-1.7*s),(.75*s,b-1.4*s),(.9*s,b-.85*s),(.75*s,b-.3*s),(.35*s,b)],12,(2.5,0),1,[.85,.95,1,.95,.85]); [k.ring('timber',[(0,b+q),(.42*s,b+q),(.42*s,b+q+.16),(0,b+q+.18)],10,(2.5,0),1,[.6]*4) for q in(-.05,-1.8*s)]; return k
TILE.update(ringwood=22)
WILD=dict(vgate=vgate,vgate_b=vgate_b,steps=steps,kerb=kerb,slabs=slabs,shrine=shrine,teahouse=teahouse,parasol=parasol,wtower=wtower,rb96=rb96,rb72=rb72,bamboo_a=bamboo_a,bamboo_b=bamboo_b,bamboo_c=bamboo_c,fallen=fallen,stump=stump,gstar=gstar,gsword=gsword,scar_a=scar_a,scar_b=scar_b,waylamp=waylamp); env.ALL.update(WILD)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; names=list(WILD) if a[0]=='all' else a[0].split(','); bpy.ops.wm.read_factory_settings(use_empty=True); M=mats3()
    for m in('red','ochre'): M[m]=M['trim'].copy(); M[m].name='M_'+m
    for m in('linen','linen2','wrap','ringwood'): M[m]=M['timber'].copy(); M[m].name='M_'+m
    for m,c,mt in(('steel',(.30,.31,.33),.6),('cane',(.34,.42,.14),0),('bleaf',(.30,.46,.10),0),('mk_tea',(.8,.75,.6),0)):
        q=bpy.data.materials.new('M_'+m); q.use_nodes=True; nt=q.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.7; b.inputs['Metallic'].default_value=mt; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[6].default_value=(*c,1); nt.links.new(vc.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],b.inputs['Base Color']); q.use_backface_culling=m!='bleaf'; M[m]=q
    R=env.make(names,M); obs=[o for n in names for o in R[n]]; P={}
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()},'col',len(COLS.get(n,[])))
    if 'export' in a:
        for o in obs: v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,3) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(D_+'/pos_wild.json','w')); json.dump(COLS,open(D_+'/col_wild.json','w')); export(obs,D_+'/wildkit.glb',False)
    else:
        tint(M,dict(red=(.62,.16,.10),timber=(.42,.32,.26),tile=(.34,.42,.44),plaster=(.93,.90,.82),stone=(.72,.76,.68),ochre=(.62,.45,.32),linen=(.2,.3,.5),linen2=(.9,.85,.72),wrap=(.25,.14,.12),ringwood=(.75,.6,.45)))
        VIEW=dict(vgate=((14,-34,7),(0,0,9)),vgate_b=((14,-34,7),(0,0,8)),steps=((24,-26,16),(0,9,4)),kerb=((4,-12,6),(0,0,0)),slabs=((8,-18,12),(0,0,0)),shrine=((44,-78,20),(0,0,18)),teahouse=((-30,-48,14),(0,0,8)),parasol=((10,-24,7),(0,0,6)),wtower=((52,-66,26),(0,0,24)),rb96=((30,-70,16),(0,0,-3)),rb72=((9,-46,6),(0,0,-3)),bamboo_a=((20,-70,20),(0,0,28)),bamboo_b=((16,-34,8),(0,0,28)),bamboo_c=((20,-80,20),(0,0,32)),fallen=((-130,-120,50),(0,0,0)),stump=((70,-150,70),(0,0,0)),gstar=((14,-44,8),(0,0,0)),gsword=((20,-80,24),(0,0,28)),scar_a=((8,-34,10),(0,0,8)),scar_b=((8,-28,8),(0,0,5)),waylamp=((8,-20,6),(1,0,6)))
        for n in names:
            for q in R:
                for o in R[q]: o.hide_render=q!=n
            preview(f'{D_}/chk_wild_{n}.jpg',*VIEW[n],30,(640,480))
