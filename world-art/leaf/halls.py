"""Walk-in main buildings of the Leaf (2026-12-22, owner request): academy2 (star-watch dome, wings, teal gatehouse), kagehall (round base, gabled hall), nightkettle noodle shop, shop2, swing. All Kurai's own designs.
gentle_blender -Script halls.py <names,comma|all> [export] : draws chk_<name>_*.jpg, with 'export' also writes hallkit.glb + pos_halls.json. Front = -Y. No village logo."""
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from detail import *
import random
TILE.update(mk_star=1,mk_scroll=1,mk_kettle=1,mk_ink=1,ochre=12,gdoor=8,redwall=22,sign=8,signg=8,horn=22,linen2=4)
def merge(k,src,dx=0,dy=0,dz=0):
    o=V((dx,dy,dz))
    for m,L in src.m.items():
        for p in L: k.m.setdefault(m,[]).append(([q+o for q in p[0]],*p[1:]))
def disk(k,mat,R,z,up=True,hole=None,step=2.4,col=1.0,c=(0,0)):
    """plank floor or ceiling clipped to a circle, with an optional rectangular hole (x0,x1,y0,y1)"""
    ys={-R+2*R*i/round(2*R/step) for i in range(round(2*R/step)+1)}
    if hole: ys|={hole[2],hole[3]}
    ys=sorted(ys); w=lambda y:math.sqrt(max(0,R*R-y*y))
    for a,b in zip(ys,ys[1:]):
        if b-a<1e-3: continue
        runs=[(-w(a),w(a),-w(b),w(b))]
        if hole and a>=hole[2]-1e-3 and b<=hole[3]+1e-3: runs=[(-w(a),hole[0],-w(b),hole[0]),(hole[1],w(a),hole[1],w(b))]
        for a0,a1,b0,b1 in runs:
            q=[(c[0]+a0,c[1]+a,z),(c[0]+a1,c[1]+a,z),(c[0]+b1,c[1]+b,z),(c[0]+b0,c[1]+b,z)]; k.quad(mat,q if up else q[::-1],col,grain=(1,0,0))
def rwall(k,mat,R0,R1,z0,z1,gaps=(),zg=None,t=.7,seg=56,rep=22,inner=True,zi=None,icol=.92,imat=None):
    """round wall leaning from R0 to R1; gaps = [(deg0,deg1)] are open up to zg; inner face up to zi"""
    f=lambda z:R0+(R1-R0)*(z-z0)/(z1-z0); zi=zi or z1; imat=imat or mat
    def arc(a,b,za,zb,ca,cb):
        s=max(2,round(seg*(b-a)/360)); A,B=math.radians(a),math.radians(b); ur=max(1,round((B-A)*R0/rep)) if b-a>300 else (B-A)*R0/rep
        k.ring(mat,[(f(za),za),(f(min(za+1.8,zb-.1)),min(za+1.8,zb-.1)),(f(zb),zb)],s,(0,0),ur,[ca,1,cb],A,B)
        zz=min(zb,zi)
        if inner and zz>za: k.ring(imat,[(f(zz)-t,zz),(f(za)-t,za)],s,(0,0),ur,[icol*.8,icol],A,B)
    if gaps:
        g=sorted(gaps); [arc(g[i][1],g[(i+1)%len(g)][0]+(360 if i==len(g)-1 else 0),z0,zg,.7,1) for i in range(len(g))]
        arc(0,360,zg,z1,1,.65)
        for a,b in g:
            for q in(a,b): A=math.radians(q); k.box('timber',cyl_at(f(z0)-t/2,A,(z0+zg)/2),(1.7,1.1,zg-z0),(0,0,q),.08)
            m=math.radians((a+b)/2); L=2*f(zg)*SIN(math.radians(b-a)/2)+2.4; k.box('timber',cyl_at(f(zg)*COS(math.radians(b-a)/2)-t/2+.25,m,zg+.3),(1.9,L,1.0),(0,0,(a+b)/2),.1)
    else: arc(0,360,z0,z1,.7,.65)
def through(k,R,z,a,w,h,mat='paper',t=.7,**kw):
    """arched window seen from both sides of a round wall"""
    q=Kit('q'); arched(q,R,z,a,w,h,mat,**kw); Rm=R-t/2
    for m,L in q.m.items():
        for pts,uv,col in L:
            k.m.setdefault(m,[]).append((pts,uv,col)); P=[]
            for p in pts: r=math.hypot(p.x,p.y); f=(2*Rm-r)/r; P.append(V((p.x*f,p.y*f,p.z)))
            k.m[m].append((P[::-1],uv[::-1],col[::-1]))
def win2(k,p,d,n,u,z,w,h,pane='paper',shut=False,bars=2,cross=1):
    k.window(p,d,n,u,z,w,h,pane,shut,True,bars,cross); C=lambda x,o,zz:p+d*(u+x)+n*o+UPZ*zz; R=Matrix.Rotation(math.atan2(d.y,d.x),3,'Z')
    k.quad(pane,[C(-w/2,-.4,z),C(w/2,-.4,z),C(w/2,-.4,z+h),C(-w/2,-.4,z+h)][::-1],.95); [k.box('timber',C(-w/2+w*(i+1)/(bars+1),-.5,z+h/2),(.17,.2,h),R) for i in range(bars)]; [k.box('timber',C(0,-.5,z+h*(i+1)/(cross+1)),(w,.18,.17),R) for i in range(cross)]
    for zz in(z-.1,z+h+.1): k.box('timber',C(0,-.8,zz),(w+.9,.35,.4),R,0)
    for s in(-1,1): k.box('timber',C(s*(w/2+.15),-.8,z+h/2),(.4,.3,h),R,0)
def stroke(k,c,s,pts,w0,w1,mat='pane',y=0):
    """flat brush stroke on a sign facing -Y; pts in -1..1 units"""
    P=[V((c[0]+x*s,c[1]+y,c[2]+z*s)) for x,z in pts]; n=len(P)
    def off(i): t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized(); return V((-t.z,0,t.x))*s*(w0+(w1-w0)*i/(n-1))/2
    for i in range(n-1):
        q=[P[i]-off(i),P[i+1]-off(i+1),P[i+1]+off(i+1),P[i]+off(i)]; nn=(q[1]-q[0]).cross(q[3]-q[0]); k.poly(mat,q if nn.y<0 else q[::-1],[(0,0)]*4,1)
def starmark(k,c,s,mat='pane'):
    """Kurai's own emblem: four-point throwing star"""
    for a in range(0,360,90): b=math.radians(a); stroke(k,c,s,[(0,0),(COS(b)*.45,SIN(b)*.45),(COS(b)*1.1,SIN(b)*1.1)],.62,.03,mat)
def mark(k,n,c,s):
    """brush mark as a flat patch facing -Y (texture from marks.py)"""
    k.poly(n,[(c[0]-s,c[1],c[2]-s),(c[0]+s,c[1],c[2]-s),(c[0]+s,c[1],c[2]+s),(c[0]-s,c[1],c[2]+s)],[(0,0),(1,0),(1,1),(0,1)])
def markround(k,n,x,y,z,r,s,seg=8):
    """the same mark wrapped around a lantern"""
    for i in range(seg):
        u=[i/seg,(i+1)/seg]; q=[(2*v-1)*s/r for v in u]; P=[(x+math.sin(a)*r,y-math.cos(a)*r) for a in q]
        k.poly(n,[(*P[0],z-s),(*P[1],z-s),(*P[1],z+s),(*P[0],z+s)],[(u[0],0),(u[1],0),(u[1],1),(u[0],1)])
def ironstar(k,c,s,h=.42):
    """hammered iron star, four ridged points, slightly uneven"""
    c=V(c); T=[(0,1.12),(.93,.02),(.02,-1.08),(-.95,-.02)]; N=[(.23,.25),(.25,-.22),(-.24,-.24),(-.22,.23)]; w=lambda p,y: c+V((p[0]*s,-y,p[1]*s))
    for i in range(4):
        for n in(N[i],N[i-1]):
            q=[w((0,0),h),w(T[i],.10),w(n,.06)]; nn=(q[1]-q[0]).cross(q[2]-q[0]); q=q if nn.y<0 else q[::-1]; k.poly('iron',q,[(0,0)]*3,[1,.8,.62])
    for x,z in((.36,.36),(.37,-.35),(-.36,-.37),(-.35,.36)): k.disc('iron',(c.x+x*s*1.5,c.y-.06,c.z+z*s*1.5),(0,-1,0),.17,.2,7,.7)
def board(k,c,w,h,mat='timber'):
    """carved sign board: three uneven planks in a dark frame"""
    x,y,z=c; W3=[w*.34,w*.31,w*.35]; x0=x-w/2
    for i,q in enumerate(W3): k.box(mat,(x0+q/2,y+(.04,-.05,.02)[i],z+(.08,-.06,.05)[i]),(q-.06,.5,h),bev=.08,grain=(0,0,1),col=(.92,.8,.88)[i]); x0+=q
    for q in(-1,1): k.box('trim',(x,y-.12,z+q*(h/2+.12)),(w+1.0,.72,.5),bev=.12,grain=(1,0,0)); k.box('trim',(x+q*(w/2+.1),y-.08,z),(.42,.66,h+.2),bev=.1,grain=(0,0,1))
def openbook(k,c,s,mat='paper'):
    """academy mark: open book under a small star"""
    for q in(-1,1): stroke(k,c,s,[(0,-.62),(q*.45,-.42),(q*.95,-.56)],.13,.13,mat); stroke(k,c,s,[(0,.02),(q*.45,.2),(q*.95,.06)],.13,.13,mat); stroke(k,c,s,[(q*.93,.1),(q*.93,-.6)],.13,.13,mat); stroke(k,c,s,[(q*.22,-.24),(q*.5,-.14),(q*.74,-.2)],.08,.08,mat)
    stroke(k,c,s,[(0,.06),(0,-.66)],.13,.13,mat); starmark(k,(c[0],c[1],c[2]+.62*s),.3*s,mat)
def hang(k,x,y,z,L=2.4,s=1.5):
    """hanging paper lantern"""
    k.beam('iron',(x,y,z),(x,y,z-L),.07,.07,0); b=z-L; k.ring('paper',[(.35*s,b-1.7*s),(.75*s,b-1.4*s),(.9*s,b-.85*s),(.75*s,b-.3*s),(.35*s,b)],12,(x,y),1,[.85,.95,1,.95,.85]); [k.ring('timber',[(0,b+q),(.42*s,b+q),(.42*s,b+q+.16),(0,b+q+.18)],10,(x,y),1,[.6]*4) for q in(-.05,-1.8*s)]
def books(k,c,w,rows,rz,z0=0):
    """bookcase with scrolls and books; front faces local -Y turned by rz"""
    R=Matrix.Rotation(math.radians(rz),3,'Z'); C=lambda x,y,z:V(c)+R@V((x,y,z)); h=rows*2.2+.6; k.box('timber',C(0,.55,h/2),(w,.15,h),R,0,.6)
    for s in(-1,1): k.box('timber',C(s*w/2,0,h/2),(.3,1.3,h),R,.04)
    for i in range(rows+1): k.box('timber',C(0,0,.2+i*2.2),(w,1.2,.25),R,.03)
    for i in range(rows):
        x=-w/2+.4
        while x<w/2-.6:
            if random.random()<.3: [k.tube('linen2',[C(x+.35,-.35,.62+i*2.2+q),C(x+.35,.4,.62+i*2.2+q)],.26,6,.9) for q in(0,.5)]; x+=.75
            else: bw=U(.24,.42); bh=U(1.1,1.6); k.box(random.choice(('trim','cloth','linen2','timber')),C(x+bw/2,-.02,.33+i*2.2+bh/2),(bw,.85,bh),R,0,U(.7,1)); x+=bw+.03
def papers(k,x,y,z,n=5): [k.box('linen2',(x+U(-.05,.05),y+U(-.05,.05),z+.09+i*.16),(1.1,1.5,.13),(0,0,U(-9,9)),0,U(.85,1)) for i in range(n)]
# ------------------------------------------------------------------ academy
AC=-4.0   # centre of the round tower (y)
IN={}
# classroom plan, shared with the seats and colliders in Studio: benches at x, desk 2.55 further towards the board, two students each
CL_X=(24.2,30.6,37.0); CL_Y=(-1.5,10.5,22.5); CL_W=8.4
def classroom(k,s,Y0,Y1):
    """tiered feeling through long low desks: bench top 1.75 over the floor, desk top 3.35, 1.3 free above the legs, aisles of 3.6"""
    f=1.0; ym=(Y0+Y1)/2; B=lambda *a,**q:k.box(*a,**q)
    for i,x in enumerate(CL_X):
        for y in CL_Y:
            d=x+2.75; L=CL_W
            B('timber',(s*x,y,f+1.6),(1.7,L,.3),bev=.06,grain=(0,1,0)); B('timber',(s*(x-.78),y,f+3.25),(.24,L,.95),(0,-s*8,0),.05,.9,grain=(0,1,0))
            for b in(-1,0,1): B('timber',(s*x,y+b*(L/2-.5),f+.75),(1.35,.35,1.5),bev=.04,col=.8); B('timber',(s*(x-.74),y+b*(L/2-.5),f+2.4),(.26,.35,2.0),bev=.03,col=.8)
            B('timber',(s*d,y,f+3.2),(2.3,L,.28),bev=.06,grain=(0,1,0)); B('trim',(s*(d+.98),y,f+1.95),(.2,L-.5,2.2),bev=.03,grain=(0,1,0))
            for b in(-1,1): B('timber',(s*(d+.05),y+b*(L/2-.3),f+1.55),(1.9,.32,3.05),bev=.05,col=.85)
            for b in(-1,1):
                yy=y+b*L*.25; r=random.random()
                if r<.62: papers(k,s*(d+.1),yy+U(-.5,.5),f+3.32,random.choice((1,2,2,3)))
                if r>.35: k.ring('dark',[(0,f+3.35),(.2,f+3.35),(.24,f+3.75),(0,f+3.74)],8,(s*(d+.55),yy+b*1.2),1); k.beam('timber',(s*(d+.55),yy+b*1.2,f+3.6),(s*(d+.75),yy+b*1.35,f+4.35),.07,.07,0)
                if .3<r<.5: k.tube('linen2',[(s*(d-.3),yy-1.1,f+3.5),(s*(d-.3),yy-.1,f+3.55)],.17,6)
    # board with a chalk drawing, teacher's step and desk
    B('timber',(s*44.6,ym,f+.2),(6.0,24,.45),bev=.06,grain=(0,1,0)); B('pane',(s*47.2,ym,7.6),(.25,18,5.6)); [B('timber',(s*47.05,ym,z),(.6,18.9,.45),bev=.05) for z in(4.6,10.6)]; [B('timber',(s*47.05,ym+a,7.6),(.5,.45,6.0),bev=.04) for a in(-9.2,0,9.2)]; B('timber',(s*46.7,ym,4.95),(.9,17.6,.18))
    B('timber',(s*43.6,ym-6.4,f+2.1),(2.0,5.4,3.3),bev=.08); B('timber',(s*43.6,ym-6.4,f+3.85),(2.6,6.0,.28),bev=.07); papers(k,s*43.5,ym-8,f+4,4); papers(k,s*43.7,ym-5,f+4,2)
    # shelves on the back wall, cupboard by the door, lanterns, hanging scrolls
    [books(k,(s*x,Y1-1.3,1),7.0,1,0) for x in(25.6,33.4,41.2)]
    for x in(26.5,34.6,42.4): [hang(k,s*x,y,13.6,2.2,1.6) for y in(1,20)]
    for y in(-4.6,25.4): B('linen2',(s*47.35,y,7.4),(.1,2.8,5.6)); B('timber',(s*47.3,y,10.3),(.3,3.2,.3),bev=.04); B('timber',(s*47.3,y,4.5),(.3,3.2,.3),bev=.04); [B('dark',(s*47.27,y+U(-.3,.3),9.2-i*.9),(.04,U(1.0,1.8),.34)) for i in range(5)]
def academy2():
    k=Kit('academy2'); d=Kit('d'); di=Kit('di'); ki=IN['academy2']=Kit('academy2in'); X0,X1,Y0,Y1=-48,48,-8,29
    # round tower: white wall, then plank bands and tiled skirts, getting narrower
    k_=d; d.ring('stone',[(21,-1.5),(21,.8),(20,.98)],48,(0,0),None,[.7,1,1])
    rwall(d,'plaster',20,19.6,1,22.4,[(-101,-79),(8.6,30),(150,171.4)],10.6,zi=13.6)
    skirt(d,21.8,24.4,18.6,3.4)
    band=lambda R,a,b,seg=44:(d.ring('trim',[(R-.4,a),(R+.75,a+.25),(R+.4,b-.3),(R-.3,b)],seg,(0,0),max(1,round(2*math.pi*R/8)),[.6,1,1,.75]),d.ring('timber',[(R+.55,a+(b-a)*.5),(R+.85,a+(b-a)*.5+.05),(R+.85,a+(b-a)*.5+.45),(R+.55,a+(b-a)*.5+.5)],seg,(0,0),None,[.7,1,1,.9]))
    band(18.8,24.6,32.4); skirt(d,31.8,23,14.8,4.0)
    d.ring('timber',[(15.6,35.0),(15.8,35.2),(15.8,35.9),(0,36)],40,(0,0),None,[.7,.9,1,.9])
    for i in range(20): a,b=[2*math.pi*(i+q)/20 for q in(0,1)]; k0,k1=cyl_at(15.2,a,36),cyl_at(15.2,b,36); d.beam('timber',k0,k0+UPZ*3,.45,.45,.05); [d.beam('timber',k0+UPZ*q,k1+UPZ*q,.25,.3,.03) for q in(1.5,2.9)]
    rwall(d,'plaster',11.4,11.2,36,42,inner=False,seg=40); hoop(d,11.3,40.9,1.1,.6,seg=40); [arched(d,11.3,37.2,-90+36*i,2.6,2.6,'paper' if i%3 else 'pane',depth=.35) for i in range(10)]
    dome=[(11.7*COS(t),42+11.0*SIN(t)) for t in[math.pi/2*i/9 for i in range(9)]]+[(0,53)]; d.ring('tile',dome,40,(0,0),9,[.75]+[1]*9)
    for i in range(10): a=2*math.pi*(i+.5)/10; d.tube('bronze',[cyl_at(r+.1,a,z+.05) for r,z in dome[:-1]],.24,6)
    # open slit with the telescope, facing the court
    d.tube('dark',[(0,-10.9,45.6),(0,-9.0,49.4),(0,-5.6,52.0)],1.5,8); [d.tube('timber',[(q*1.7,-11.3,45.2),(q*1.7,-9.4,49.6),(q*1.7,-5.6,52.5)],.32,6) for q in(-1,1)]
    d.tube('bronze',[(0,-7,47.4),(0,-15.4,51.2)],1.0,14); d.tube('bronze',[(0,-14.6,50.85),(0,-16.4,51.65)],1.3,14); d.tube('iron',[(0,-10.6,49),(0,-11.2,49.3)],1.16,14); d.tube('iron',[(0,0,52.6),(0,0,57)],[.3,.07],8); d.ring('bronze',[(0,54),(.8,54.6),(0,55.3)],10,(0,0),1)
    [through(d,19.75,15.2,a,2.6,2.6,'paper') if False else arched(d,19.75,15.2,a,2.6,2.6,'paper',depth=.4) for a in(-128,-66)]
    # small bay window with its own roof, wandering pipe
    f=rnd_(20,-43,0); d.box('plaster',f(0,.9,9.6),(4.2,2.4,4.6),f.R,.06); d.quad('paper',[f(-1.5,2.14,8.4),f(1.5,2.14,8.4),f(1.5,2.14,11),f(-1.5,2.14,11)],1); [d.box('timber',f(x,2.18,9.7),(.25,.2,2.8),f.R) for x in(-1.5,-.5,.5,1.5)]; [d.box('timber',f(0,2.2,z),(3.4,.25,.25),f.R,.03) for z in(8.35,9.7,11.05)]; d.slope(f(-2.7,3.3,12.0),f(-2.7,-.2,13.8),f.d,5.4,.2); [d.beam('timber',f(s*1.6,-.1,5.2),f(s*1.6,1.9,7.2),.4,.4,.04) for s in(-1,1)]; d.box('timber',f(0,.95,7.25),(4.6,2.7,.35),f.R,.05); d.box('timber',f(0,.95,11.85),(4.5,2.6,.3),f.R,.05)
    d.tube('iron',[cyl_at(20.6,math.radians(a),z) for a,z in((-57,.6),(-57,8),(-56,9.6),(-52.5,11.2),(-52,13),(-52,16),(-54,18),(-57,19.4),(-57.5,22))],.42,8); [d.box('iron',cyl_at(20.4,math.radians(a),z),(1.2,1.3,.4),(0,0,a)) for a,z in((-57,4),(-52,14.5))]
    # gatehouse
    P=[d.wall('redwall',(-7.5,-32),0,15,1,10,[(4,11,1,10)],back=True),d.wall('redwall',(7.5,-32),90,13.6,1,10),d.wall('redwall',(-7.5,-18.4),270,13.6,1,10)]
    d.box('stone',(0,-25.6,-.2),(15.8,14,1.9),bev=.12); d.box('timber',(0,-25.3,.95),(14.4,13.4,.2),grain=(0,1,0)); d.box('timber',(0,-20,.98),(7,3.6,.2),grain=(0,1,0)); [d.box('stone',(0,-33.7-i*1.5,.42-i*.42),(11-0*i,1.7,.6),bev=.1) for i in range(2)]
    d.quad('timber',[(-7,-31.6,10.95),(-7,-18.6,10.95),(7,-18.6,10.95),(7,-31.6,10.95)],.6,grain=(1,0,0)); [d.beam('timber',(-7.2,y,10.6),(7.2,y,10.6),.6,.8,.06,.8) for y in(-28.5,-25,-21.5)]
    for s in(-1,1):
        q=[(s*7.5,-32,11),(s*7.5,-18.4,11),(s*7.5,-18.4,14.9)]; q=q if s>0 else [q[1],q[0],q[2]]; d.poly('redwall',q,[(p[1]/22,p[2]/22) for p in q],[1,1,.8])
        d.beam('timber',(s*3.9,-32.1,1),(s*3.9,-32.1,10),.9,1.1,.1); d.box('trim',(s*3.55,-29.7,5.4),(.3,3.5,8.7),bev=.04,grain=(0,0,1)); [d.box('iron',(s*3.36,-29.7,z),(.12,3.4,.4)) for z in(3,7.6)]; d.disc('iron',(s*3.3,-28.6,5.2),(1,0,0),.4,.2,10)
        [d.box('trim',(s*7.62,-31.2+i*1.75,10.1),(.45,.95,.95),bev=.05,col=.7) for i in range(8)]; lamp(d,FRONT(s*5.9,-32,8.3),.2)
    d.beam('timber',(-4.9,-32.15,10.1),(4.9,-32.15,10.1),.9,1.1,.1); [d.box('trim',(-6.9+i*1.725,-32.35 if abs(-6.9+i*1.725)>5 else -32.6,10.35),(.95,.45,.95),bev=.05,col=.7) for i in range(9)]
    d.slope((-9.4,-34.3,11.3),(-9.4,-18.6,15.4),(1,0,0),18.8,.4)
    # round sign hung in a timber frame
    y=-33.7
    for q in(-1,1): d.beam('timber',(q*4.6,y+.4,11.2),(q*4.6,y+.4,19.8),.8,.8,.1); d.beam('timber',(q*4.6,y+.4,18.4),(q*4.6,-27,13.2),.45,.45,.05); d.beam('iron',(q*1.6,y,18.2),(q*1.6,y,19.4),.12,.12,0)
    d.beam('timber',(-5.8,y+.4,19.7),(5.8,y+.4,19.7),.8,.9,.1); d.gable(-5.4,5.4,y-.9,y+1.7,20.2,1.9,.9,.6)
    board(d,(0,y-.1,15.2),7.0,5.6); mark(d,'mk_scroll',(0,y-.44,15.2),2.75)
    # hall inside the tower
    do,d=d,di
    disk(d,'timber',19.7,1.08); disk(d,'timber',19.6,13.5,False,col=.6)
    for a in(45,90,135,-45,-135): b=math.radians(a); d.beam('timber',cyl_at(15,b,1),cyl_at(15,b,13.4),1.1,1.1,.12); d.beam('timber',cyl_at(19,b,13),cyl_at(2,b,13),.7,.9,.06,.85)
    [hang(d,8*COS(a),8*SIN(a),12.9) for a in(.8,2.4,3.9,5.5)]
    d.box('timber',(0,2.6,2.6),(8,2,3),bev=.08); d.box('timber',(0,2.6,4.25),(8.8,2.8,.3),bev=.06); papers(d,-2.6,2.6,4.4); papers(d,2.4,2.8,4.4,3); [books(d,(14.6*COS(math.radians(a)),14.6*SIN(math.radians(a)),1),5.4,4,a-90) for a in(68,112)]
    [d.box('timber',(s*12.4,-10.4,2.3),(1.6,6,.3),(0,0,-s*38),.05) for s in(-1,1)]; [d.box('timber',(s*12.4+a*SIN(math.radians(s*38)),-10.4+a*COS(math.radians(s*38)),1.7),(1.4,.4,1.2),(0,0,-s*38)) for s in(-1,1) for a in(-2.2,2.2)]
    d=do; merge(k,d,0,AC); merge(ki,di,0,AC)
    # wings (own kit: keeps every mesh under 20k triangles)
    main,k=k,Kit('academy2w'); IN['wings']=k
    footing(k,X0,X1,Y0,Y1); wx=(25.6,33.4,41.2)
    for s in(-1,1):
        p=(19.2,Y0) if s>0 else(X0,Y0); w=28.8; us=[(x-19.2) for x in wx] if s>0 else [48-x for x in wx[::-1]]
        A=k.wall('plaster',p,0,w,1,13,[(u-2.3,u+2.3,4.2,9.4) for u in us]); [win2(k,*A,u,4.2,4.6,5.2,bars=2,cross=2) for u in us]
        k.beam('timber',(s*19.4,Y0-.1,13.4),(s*48,Y0-.1,13.4),.6,.9,.07); [k.beam('timber',(s*x,Y0-.05,1),(s*x,Y0-.05,13),.6,.45,.05) for x in(21.4,29.5,37.3,45.4)]; [k.beam('timber',(s*48,y,1),(s*48,y,33),1,1,.1) for y in(Y0,Y1)]
        k.box('timber',(s*28,(Y0+Y1)/2,.85),(39.6,Y1-Y0-.6,.3),grain=(1,0,0)); k.quad('timber',[(s*28-20,Y0,13.8),(s*28-20,Y1,13.8),(s*28+20,Y1,13.8),(s*28+20,Y0,13.8)],.6,grain=(1,0,0)); [k.beam('timber',(s*x,Y0+.4,13.2),(s*x,Y1-.4,13.2),.7,.9,.06,.8) for x in(22.5,28.5,34.5,40.5,45.5)]
        A=k.wall('plaster',(X1,Y0) if s>0 else(X0,Y1),90 if s>0 else 270,Y1-Y0,1,13)
        # classroom
        ko,k=k,ki
        classroom(k,s,Y0,Y1)
        k=ko; pent(k,17.6 if s>0 else-49.2,49.2 if s>0 else-17.6,Y0,14.9,4.4,1.9); pent(k,17.6 if s>0 else-49,49 if s>0 else-17.6,Y0,24.7,3.6,1.5)
        chimney(k,s*31,17,34,45.4); climb(k,lambda x,z,s=s:(V((s*48,x+3,z)),V((s,0,0))),11,17,46); [fbox(k,FRONT(s*x,Y0-.35,17.35),4.4) for x in wx]; k.tube('iron',[(s*46.6,Y0-.7,.6),(s*46.6,Y0-.7,12.6)],.3,8)
    bx=[-41.2,-33.4,-25.6,25.6,33.4,41.2]; A=k.wall('plaster',(X1,Y1),180,96,1,13,[(48-x-2.3,48-x+2.3,4.2,9.4) for x in bx[::-1]]); [win2(k,*A,48-x,4.2,4.6,5.2) for x in bx]
    for z,h in((15.4,8.4),(25.4,7.6)):
        k.box('trim',(0,(Y0+Y1)/2,z-.7),(96.8,Y1-Y0+.8,1.5),bev=.12); F_=[(48+x-2.1,48+x+2.1,z+2.3,z+6.3) for x in bx]; Bk=[(48-x-2.1,48-x+2.1,z+2.3,z+6.3) for x in(-41,-33,-25,-17,-9,9,17,25,33,41)][::-1]; Sd=[(5,9,z+2.3,z+6.3),(16.5,20.5,z+2.3,z+6.3),(28,32,z+2.3,z+6.3)]
        s=shell(k,X0,X1,Y0,Y1,z,h,{'F':F_,'B':Bk,'R':Sd,'L':Sd},studs=False)
        for S,L in(('F',F_),('B',Bk),('R',Sd),('L',Sd)): [k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],4,'pane' if(i+int(z))%3==0 else 'paper',shut=False) for i,o in enumerate(L)]
        k.box('trim',(0,(Y0+Y1)/2,z+h-.55),(96.7,Y1-Y0+.7,1.1),bev=.1)
    k.gable(X0,X1,Y0,Y1,33,9.4,2.8,1.8); return main
# ------------------------------------------------------------------ main hall
def kagehall():
    """wide round hall of the village head: four low tiers, side towers, round sign, pale curved ribs on top. Ground hall + stairs + office"""
    k=Kit('kagehall'); ki=IN['kagehall']=Kit('kagehallin'); k.ring('stone',[(40.6,-2),(40.6,.5),(38,.98)],60,(0,0),None,[.7,1,1]); door=[(-98.2,-81.8)]
    rwall(k,'plaster',38.4,37,1,18,door,12,seg=64,zi=16.7,imat='horn'); hoop(k,37.7,13.2,1.1,.8,seg=64)
    for i in range(18):
        a=-90+20*i
        if i in(0,8,9,10) or abs(math.cos(math.radians(a)))>.93: continue
        through(k,37.95,5,a,4.2,4.2,'paper' if i%3 else 'pane')
    skirt(k,16.2,44.5,31.4,5.8,36)
    rwall(k,'plaster',31.6,30.4,17.2,33.6,seg=56,zi=30.6,imat='horn'); hoop(k,31.4,21.8,.8,.5,seg=56); hoop(k,30.7,29.8,1,.7,seg=56)
    for i in range(16):
        a=-90+22.5*i; through(k,31.0,23.2,a,3.8 if i%2 else 4.6,3.6,'paper' if i%4 or i==0 else 'pane')
    skirt(k,32.8,36.8,23.6,5.2,32)
    base,k=k,Kit('kagehallw'); IN['up']=k   # own kit: keeps every mesh under 20k triangles
    g={'F':[(4,8.5,38.6,44),(12.5,17,38.6,44),(27,31.5,38.6,44),(35.5,40,38.6,44)],'B':[(6,10.5,38.6,44),(19.8,24.2,38.6,44),(33.5,38,38.6,44)],'R':[(7,12,38.6,44),(24,29,38.6,44)],'L':[(7,12,38.6,44),(24,29,38.6,44)]}
    u=shell(k,-22,22,-18,18,33.6,14.4,g)
    for S,L in g.items(): [k.window(*u[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],5.4,'paper' if (i+len(S))%3 else 'pane') for i,o in enumerate(L)]
    k.box('trim',(0,0,47.4),(45,37,1.1),bev=.12); k.gable(-22,22,-18,18,48,13.5,4,3)
    t={'F':[(3,6.4,60.4,64),(8.6,12,60.4,64)],'B':[(3,6.4,60.4,64),(8.6,12,60.4,64)],'R':[(4.8,8.2,60.4,64)],'L':[(4.8,8.2,60.4,64)]}; u=shell(k,-7.5,7.5,-6.5,6.5,55.5,10,t)
    for S,L in t.items(): [k.window(*u[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],3.6,'paper') for o in L]
    k.box('trim',(0,0,65.2),(16,14,.9),bev=.1); k.gable(-7.5,7.5,-6.5,6.5,65.6,6.2,2.6,2); k.tube('iron',[(0,0,71),(0,0,76)],[.3,.08],8); k.ring('bronze',[(0,72.4),(1,73.2),(0,74.1)],12,(0,0),1)
    # star sign over the porch
    k.box('timber',(0,-18.5,42),(9.6,.8,10.4),bev=.12,grain=(0,0,1)); board(k,(0,-19.1,42),8.6,8.6); ironstar(k,(0,-19.45,42),3.5,.6)
    k=base
    # side towers
    for s in(-1,1):
        q=Kit('q'); rwall(q,'plaster',10.2,9.6,-.5,24,inner=False,seg=32); hoop(q,10.1,6,.8,.5,seg=32); hoop(q,9.8,17.6,.8,.5,seg=32); q.cone((0,0),23.6,13.4,.3,11,seg=24); q.tube('iron',[(0,0,34),(0,0,38)],[.28,.07],6); [arched(q,9.9,z,(-90 if s<0 else -90)+a,2.6,2.8,m) for z,a,m in((9,0,'paper'),(9,-s*-55,'pane'),(19,0,'pane'),(19,s*55,'paper'))]; merge(k,q,s*39.4,-3)
    # porch
    for x in(-8.6,8.6): k.beam('trim',(x,-46,-.4),(x,-46,14.6),1.7,1.7,.18); k.box('stone',(x,-46,.5),(3,3,2.2),bev=.22); k.beam('timber',(x,-47.6,15),(x,-37,15),1.2,1.3,.1)
    k.beam('timber',(-11.4,-46,16),(11.4,-46,16),1.5,1.6,.14); k.slope((-13,-49.6,17),(-13,-36.6,22),(1,0,0),26,.45); [k.box('stone',(0,-40.6-i*1.5,.5-i*.42),(16,1.7,.7),bev=.1) for i in range(2)]; k.box('stone',(0,-38.6,.2),(13,3.4,1.6),bev=.08); [lamp(k,FRONT(s*7.4,-38.3,10.4),.2) for s in(-1,1)]
    for s in(-1,1): k.box('trim',(s*5.3,-34.6,6.6),(.35,5,10.8),(0,0,-s*8),.04,grain=(0,0,1)); [k.box('iron',(s*5.05,-34.6,z),(.15,4.8,.5),(0,0,-s*8)) for z in(3.4,9.6)]
    for a0,a1,r,z0,z1 in((-122,-116,38.5,1,15.5),(-58,-64,38.5,1,15.5)):
        A,B=math.radians(a0),math.radians(a1); zm=(z0+z1)/2; k.tube('iron',[cyl_at(r,A,z0),cyl_at(r,A,zm-1.4)]+[cyl_at(r,A+(B-A)*i/4,zm) for i in range(5)]+[cyl_at(r-.6,B,zm+1.4),cyl_at(r-1,B,z1)],.5,8)
    # ground hall
    ko,k=k,ki
    H=(-6,13.4,16.8,24.2); disk(k,'timber',37.4,1.04,step=3); disk(k,'timber',36.6,16.6,False,H,3,.6); disk(k,'timber',30.8,17.2,True,H,3)
    q=[(H[0],H[2]),(H[1],H[2]),(H[1],H[3]),(H[0],H[3])]
    for i in range(4): a,b=q[i],q[(i+1)%4]; k.quad('timber',[(*a,16.6),(*b,16.6),(*b,17.2),(*a,17.2)][::-1],.8);
    for i in range(10):
        b=2*math.pi*(i+.5)/10; x,y=26*COS(b),26*SIN(b)
        if (y>12 and -16<x<16) or (y<-20 and abs(x)<4): continue   # stairs, and the line from the door
        k.beam('timber',(x,y,1),(x,y,16.5),1.5,1.5,.16); k.box('stone',(x,y,1.4),(2.4,2.4,.9),bev=.14); k.beam('timber',(x,y,16),(x*1.38,y*1.38,16),.8,1,.06,.85); hang(k,x*.7,y*.7,16.4,3.2,1.8)
    [k.beam('timber',(-w,y,16.1),(w,y,16.1),.9,1,.06,.8) for y,w in((-24,27),(-12,34),(0,36),(12,34))]
    k.box('cloth',(0,-14.5,1.1),(8,40,.1)); [k.box('bronze',(s*4,-14.5,1.12),(.3,40,.1)) for s in(-1,1)]
    k.box('timber',(0,9,2.8),(14,2.4,3.5),bev=.1); k.box('timber',(0,9,4.7),(15,3.4,.35),bev=.08); papers(k,-4.6,9,4.9); papers(k,4.4,9.2,4.9,4); papers(k,1.2,8.8,4.9,2)
    for a in(-20,-160,14,166): books(k,(32.6*COS(math.radians(a)),32.6*SIN(math.radians(a)),1),6.4,4,a-90)
    for s in(-1,1): k.box('timber',(s*15,-22,2.4),(2,8,.35),(0,0,s*-24),.06); [k.box('timber',(s*15+s*a*SIN(math.radians(24)),-22+a*COS(math.radians(24)),1.75),(1.8,.5,1.3),(0,0,s*-24)) for a in(-3,3)]
    # stairs along the back, up to the first floor
    n=18
    for i in range(n): x=-12.6+26*(i+.5)/n; z=1+16.2*(i+1)/n; k.box('timber',(x,20.5,z-.18),(26/n+.25,7,.36),bev=.05,grain=(0,1,0)); k.box('timber',(x-26/n/2+.1,20.5,z-.6),(.15,6.8,.9),col=.7,grain=(0,1,0))
    for y in(17.05,23.95): k.beam('timber',(-12.8,y,.9),(13.4,y,17.1),.5,1.5,.05,.85); k.beam('timber',(-12.4,y,4.4),(11.5,y,19.6),.35,.4,.06) if y<20 else None; [k.beam('timber',(-12.4+26*i/9,y,1+16.2*i/9),(-12.4+26*i/9,y,4.5+16*i/9),.35,.35,.05) for i in range(6)] if y<20 else None
    k.rail((H[0]-.3,H[2]-.3),(H[1],H[2]-.3),17.2,3.4); k.rail((H[0]-.3,H[2]-.3),(H[0]-.3,H[3]+.3),17.2,3.4); k.rail((H[0]-.3,H[3]+.3),(H[1],H[3]+.3),17.2,3.4)
    # first floor: landing at the back, office at the front with windows over the village
    disk(k,'timber',30.2,30.4,False,None,3,.6); W=29.2
    for ang,p in((0,(-W,6)),(180,(W,6.7))): k.wall('horn',p,ang,2*W,17.2,13.2,[(W-3,W+3,17.2,26.2)],back=False)
    [k.box('timber',(s*3.2,6.35,21.7),(.7,1.1,9),bev=.08) for s in(-1,1)]; k.box('timber',(0,6.35,26.6),(8,1.2,.9),bev=.1); [k.beam('timber',(-W,y,17.9),(W,y,17.9),.3,1.1,.04) if False else None for y in(5.9,)]; [k.box('timber',(s*(W/2+1.8),y,z),(W-4.6,.25,h),bev=.03,col=.85) for s in(-1,1) for y in(5.92,6.78) for z,h in((17.8,1.2),(29.8,.8))]
    [k.beam('timber',(-w,y,29.9),(w,y,29.9),.8,1,.06,.8) for y,w in((-20,22),(-8,28.5),(14,25.5))]
    disk(k,'cloth',10,17.26,c=(0,-11),step=2.5); [hang(k,x,y,30.2,3.4,1.9) for x,y in((-11,-10),(11,-10),(0,15))]
    k.box('timber',(0,-16,20.6),(13,.6,.4)) if False else None; k.box('timber',(0,-15.6,20.75),(14,4.4,.4),bev=.1); k.box('timber',(0,-13.8,19),(13.2,.35,3.2),grain=(1,0,0)); [k.box('timber',(s*5.6,-15.8,19),(2,3.6,3.3),bev=.06) for s in(-1,1)]; papers(k,-5,-15.4,20.95,8); papers(k,-3.4,-16,20.95,4); papers(k,4.8,-15.2,20.95,6); k.tube('linen2',[(1.2,-15.6,21.2),(3.2,-15.2,21.2)],.26,8)
    k.box('timber',(0,-20.4,19.2),(3.4,3,.5),bev=.12); k.box('cloth',(0,-21.8,21.6),(3.4,.6,5),bev=.15); [k.box('timber',(a,b,18.2),(.4,.4,1.8)) for a in(-1.4,1.4) for b in(-21.6,-19.2)]; [k.box('timber',(s*1.8,-20.4,20.6),(.4,2.8,.35),bev=.06) for s in(-1,1)]
    for a in(-8,-172,8 if False else-28,-152): books(k,(28.4*COS(math.radians(a)),28.4*SIN(math.radians(a)),17.2),5.6,4,a-90) if abs(COS(math.radians(a)))>.95 else None
    for s in(-1,1): k.box('cloth',(s*15,1.4,18.6),(7,2.4,.9),bev=.2); k.box('cloth',(s*15,2.8,19.8),(7,.7,2.4),bev=.18); k.box('timber',(s*15,1.6,17.8),(7.2,2.6,.9),bev=.06); k.box('timber',(s*15,-2.4,18.5),(4.6,2,.3),bev=.06); [k.box('timber',(s*15+a,-2.4,17.8),(.3,1.6,1.2)) for a in(-1.9,1.9)]; pot(k,s*21,-15,17.2,1.1,True)
    return ko
def swing():
    """rope swing on a long low branch; hangs at the origin, trunk side = -X"""
    k=Kit('swing'); k.tube('bark',[(-10,0,10.5),(-6.5,0,13),(-2,.1,14),(3,0,13.8),(6.6,-.2,14.6)],[1.15,.95,.72,.52,.25],10)
    for s in(-1.45,1.45): k.tube('rope',[(s,0,14.1),(s,0,8),(s,0,2.3)],.11,6,1); k.ring('rope',[(.62,13.0),(.8,13.3),(.8,14.4),(.62,14.7)],8,(s,0),1); k.ring('rope',[(0,2.0),(.24,2.1),(.24,2.5),(.05,2.7)],6,(s,0),1)
    k.box('timber',(0,0,2.25),(3.8,1.3,.28),bev=.06); return k
def spin(k,src,deg,dx=0,dy=0,dz=0):
    R=Matrix.Rotation(math.radians(deg),3,'Z'); o=V((dx,dy,dz))
    for m,L in src.m.items():
        for q in L: k.m.setdefault(m,[]).append(([R@p_+o for p_ in q[0]],q[1],q[2],*([[R@n for n in q[3]]] if len(q)>3 else [])))
def curve(P,n=5):
    """smooth brush path through points"""
    out=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for j in range(n): t=j/n; out.append(tuple(.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3) for q in(0,1)))
    return out+[P[-1]]
def kettle(k,c,s,mat='paper'):
    """painted kettle with three curls of steam"""
    stroke(k,c,s,[(-.62,.05),(-.55,-.45),(-.25,-.72),(0,-.72),(.25,-.72),(.55,-.45),(.62,.05)],.17,.17,mat); stroke(k,c,s,[(-.74+1.48*i/8,.08) for i in range(9)],.15,.15,mat); stroke(k,c,s,[(.6,-.3),(.86,-.12),(.95,.12)],.15,.08,mat)
    for x in(-.34,0,.34): stroke(k,c,s,[(x,.28),(x+.1,.46),(x-.08,.66),(x+.05,.9)],.05,.10,mat)
def biglamp(k,x,y,z,R=1.45,H=4.2):
    """tall shop lantern with the kettle mark, front = -Y"""
    k.ring('paper',[(.5*R,z-H),(.86*R,z-H+.35),(R,z-H+.9),(R,z-.9),(.86*R,z-.35),(.5*R,z)],18,(x,y),1,[.85,.95,1,1,.95,.85]); [k.ring('timber',[(0,z+q),(.56*R,z+q),(.56*R,z+q+.22),(0,z+q+.24)],12,(x,y),1,[.6]*4) for q in(-.04,-H-.2)]; k.beam('iron',(x,y,z),(x,y,z+1.2),.1,.1,0)
    markround(k,'mk_ink',x,y,z-H/2,R+.05,.92*R)
def bowl(k,x,y,z,r=.55): k.ring('cloth',[(0,z),(r*.45,z),(r*.5,z+.12),(r,z+.55),(r*.9,z+.55),(r*.6,z+.3),(0,z+.3)],10,(x,y),None,[.6,.7,.8,1,1,.7,.7])
def stool(k,x,y,z=1): k.disc('cloth',(x,y,z+1.95),(0,0,1),.85,.36,14); k.disc('timber',(x,y,z+1.68),(0,0,1),.8,.2,14,.8); k.disc('iron',(x,y,z+.85),(0,0,1),.16,1.6,8); k.disc('iron',(x,y,z+.1),(0,0,1),.62,.16,12)
def nightkettle():
    """The Night Kettle, a noodle shop of our own: weathered planks, dark green roofs, four indigo curtains with a kettle, counter with stools, kitchen behind"""
    k=Kit('nightkettle'); I=IN['nightkettle']=Kit('nightkettlein'); x0,x1,y0,y1=-12,12,-9,9; W='ochre'
    footing(k,x0,x1,y0,y1); k.box('stone',(-3,-10.2,.2),(17,1.7,.7),bev=.1); k.box('stone',(8.2,-10.2,.2),(5,1.7,.7),bev=.1)
    f={'F':[(.9,17,1,9.6),(18.2,22.6,1,8.9)],'R':[(9,13,4.4,7.8)],'L':[(9,13,4.4,7.8)],'B':[(5,9,4.4,7.8),(15,19,4.4,7.8)]}
    s=shell(k,x0,x1,y0,y1,1,10,f,back=True,mat=W)
    for S in'RLB':
        for o in f[S]: k.window(*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'paper')
    for x in(-11.1,5.05): k.box('timber',(x,-9,5.3),(.7,1.1,8.8),bev=.08)
    for x in(6.2,10.6): k.box('timber',(x,-9,5),(.45,1.0,8.2),bev=.06)
    k.box('timber',(-3,-9.05,9.75),(17,1.1,.6),bev=.08); k.box('timber',(8.4,-9.05,9.05),(5,1.0,.5),bev=.06)
    # curtains
    k.beam('timber',(-11.6,-9.95,9.45),(5.6,-9.95,9.45),.2,.2,.03); pw=16.2/4
    for i in range(4): x=-11.1+pw*(i+.5); k.box('linen2',(x,-9.95,8.15),(pw-.3,.08,2.4),(0,0,U(-1.2,1.2))); mark(k,'mk_kettle',(x,-10.1,8.12),1.12)
    noren(k,FRONT(8.4,-9.5,8.7),4.2,1.9,3,'linen'); biglamp(k,-13.2,-10.4,9.4,1.7,4.8); biglamp(k,12.9,-10.4,8.4,.95,2.9)
    # lower roof, terrace, upper floor
    k.slope((-13.9,-12.6,10.15),(-13.9,-2.4,13.9),(1,0,0),27.8,.3,.4); k.beam('timber',(-13.4,-11.9,9.75),(13.4,-11.9,9.75),.45,.5); [k.beam('timber',(-13+26*i/9,-9,10.7),(-13+26*i/9,-12.3,9.75),.28,.36,0,.7) for i in range(10)]; [k.beam('timber',(x,-9.1,7.6),(x,-11.8,9.6),.36,.36) for x in(-11.9,5.6,11.9)]
    for x,sg in((-12,1),(12,-1)): q=[(x,-9,10.9),(x,-2.4,10.9),(x,-2.4,13.6),(x,-9,11.2)]; k.quad(W,q[::-1] if sg>0 else q,.8,grain=(0,0,1))
    [(k.box(W,(q*11,3.3,12.1),(2,11.6,2.2),grain=(0,0,1)),k.box('timber',(q*11.2,3.3,13.3),(2.6,12,.35),grain=(0,1,0))) for q in(-1,1)]
    g={'F':[(2.5,6.5,14.2,17.6),(8,12,14.2,17.6),(13.5,17.5,14.2,17.6)],'R':[(4,8,14.2,17.6)],'L':[(4,8,14.2,17.6)],'B':[(8,12,14.2,17.6)]}; u=shell(k,-10,10,-2.4,9,11,8.4,g)
    for S,L in g.items():
        for o in L: k.window(*u[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2],'paper' if S=='F' else 'pane',shut=S=='F')
    k.gable(-10,10,-2.4,9,19.4,6.4,2.6,1.6)
    # chimney drum, pipes, gas bottles, papers
    chimney(k,6,5.6,20,28)
    for x in(6.0,): [k.ring('iron',[(0,.55),(.62,.55),(.66,1),(.66,4.0),(.5,4.5),(.2,4.65),(.2,5.0),(0,5.0)],12,(x+3.9*0+dx,-10.1),1,[.6,.7,1,1,1,1,.8,.8]) for dx in(5.6,)]
    k.tube('iron',[(11.6,-10.1,5),(11.6,-9.8,5.8),(11.6,-9.3,7),(11.6,-9.3,9.6)],.1,6); [k.box('linen2',(x,-9.42,z),(w,.05,h),(0,r,0)) for x,z,w,h,r in((11.35,7.9,.7,1.3,4),(5.55,7.3,.55,1.5,-5),(5.6,5.3,.6,1.2,6))]
    cooler(k,Fr((12,-4.4,7),(1,0,0))); meter(k,Fr((12,6.2,6),(1,0,0)),5); wood(k,Fr((-12.1,4,.4),(-1,0,0)),6.4,4); vent(k,-11,6,13.4)
    # inside
    I.quad('timber',[(x0,y0,1.03),(x1,y0,1.03),(x1,y1,1.03),(x0,y1,1.03)],.8,grain=(1,0,0)); I.quad('timber',[(x0,y0,10.75),(x1,y0,10.75),(x1,y1,10.75),(x0,y1,10.75)][::-1],.55,grain=(0,1,0)); [I.beam('timber',(x,-8.6,10.4),(x,8.6,10.4),.5,.6,.05,.75) for x in(-8,-4,0,4,8)]
    I.box('timber',(-3.4,-4.4,4.1),(16.4,2.2,.4),bev=.08,grain=(1,0,0)); I.box(W,(-3.4,-4.1,2.45),(16,.5,2.9),grain=(0,0,1)); I.box('timber',(-3.4,-3.1,4.9),(16.4,.9,.3),bev=.06,grain=(1,0,0)); I.box(W,(-3.4,-3.1,3),(16.2,.7,3.7),grain=(0,0,1),col=.8); I.box('timber',(5.0,-6.4,5.2),(.5,5.2,8.4),bev=.05); I.quad(W,[(4.7,-8.8,1),(4.7,-3.6,1),(4.7,-3.6,9.4),(4.7,-8.8,9.4)][::-1],.8,grain=(0,0,1)); I.quad(W,[(5.3,-8.8,1),(5.3,-3.6,1),(5.3,-3.6,9.4),(5.3,-8.8,9.4)],.8,grain=(0,0,1))
    [stool(I,x,-6.6) for x in(-10,-7,-4,-1,2)]; [bowl(I,x,-4.6,4.3) for x in(-7,-1)]; bowl(I,-3.3,-3.1,5.05,.45)
    for x in(-8.6,-2.4,3.2): I.ring('foil',[(0,4.3),(.24,4.3),(.26,5.0),(.18,5.0),(0,4.5)],8,(x,-3.75),1); [I.beam('timber',(x,-3.75,4.5),(x+a,-3.75+b,5.6),.05,.05,0) for a,b in((.12,.05),(-.1,.08),(.03,-.1))]
    I.box('stone',(-5.4,2,2.6),(11.4,3.4,3.2),bev=.12); I.box('iron',(-5.4,2,4.28),(11.2,3.2,.2)); [I.box('dark',(x,.28,2.4),(1.7,.1,1.2)) for x in(-9,-5.4,-1.8)]
    for x,r,h in((-9,1.35,2.5),(-5.4,1.25,1.9),(-1.8,1.05,1.4)): I.ring('foil',[(0,4.4),(r,4.4),(r,4.4+h),(r+.12,4.4+h),(r+.12,4.55+h),(r-.12,4.55+h),(r-.12,4.1+h),(0,4.1+h)],18,(x,2),1,[.6,.75,1,1,1,1,.6,.8]); [I.box('iron',(x+q*(r+.2),2,4+h),(.4,.7,.14)) for q in(-1,1)]
    I.tube('foil',[(-9.6,4.4,4),(-9.6,4.4,9),(-8.6,2,10.4),(-6.4,-.4,10.6)],.5,10); I.box('foil',(-5.4,2,9.6),(11,3.6,.7),bev=.2)
    for z in(5.6,7.6): I.box('timber',(-1,8.3,z),(8.4,1.1,.2),col=.8); [bowl(I,-4.4+i*1.25,8.2,z+.1,.48) for i in range(6)]
    books(I,(10.9,3,1),5,3,-90); I.box('timber',(6.6,7.6,2.5),(5,1.8,3),bev=.08); [I.ring('stone',[(0,4),(.5,4),(.7,4.5),(.6,5.2),(.35,5.4),(0,5.4)],10,(x,7.6),1,[.6,.7,1,1,.9,.8]) for x in(5,6.5,8)]
    for i in range(7): I.box('linen2',(-10.2+i*2.0,-2.9+.0,9.0),(1.1,.05,2.0)); [stroke(I,(-10.2+i*2.0,-2.96,9.0),.42,[(U(-.7,-.3),z),(U(.3,.8),z+U(-.1,.1))],.16,.1,'sign') for z in(1.4,.7,0,-.7,-1.4)]
    I.beam('timber',(-11.8,-2.85,10.05),(4.4,-2.85,10.05),.16,.16,0); [hang(I,x,-5.6,10.4,1.0,.9) for x in(-9,-3.4,2.2)]
    return k
def shop2():
    """market shop you can walk into; same outside as shop()"""
    k=Kit('shop2'); I=IN['shop2']=Kit('shop2in'); x0,x1,y0,y1=-12,12,-9,9; h=10.5; footing(k,x0,x1,y0,y1); k.box('stone',(7.6,-10.3,.2),(6,1.7,.7),bev=.1)
    f={'F':[(2,15,4.2,9.2),(17.2,22,1,9)],'R':[(7,10.5,4,7.8)],'L':[(7,10.5,4,7.8)],'B':[(10,14,4,7.8)]}; s=shell(k,x0,x1,y0,y1,1,h,f,back=True)
    for S in'RLB': o=f[S][0]; win2(k,*s[S][:3],(o[0]+o[1])/2,o[2],o[1]-o[0],o[3]-o[2])
    for x in(5.2,10): k.box('timber',(x,-9,5),(.5,1.1,8.2),bev=.06)
    k.box('timber',(7.6,-9,9.15),(5.3,1.1,.5),bev=.06); k.box('timber',(-3.5,-9.1,4.0),(13.8,3.0,.45),bev=.08,grain=(1,0,0)); k.box('trim',(-3.5,-9.25,2.4),(13.4,.3,2.9),grain=(0,0,1)); [k.box('timber',(x,-9.1,6.7),(.6,1.0,5.4),bev=.07) for x in(-10.2,3.2)]; k.box('timber',(-3.5,-9.1,9.5),(14.4,1.1,.7),bev=.08)
    pent(k,x0-.8,x1+.8,-9.1,12.3,5.2,1.9,4,0); z=1+h; k.box('trim',(0,-9.2,z+1.1),(24.8,.4,.9),bev=.08); f2={'F':[(4,8,z+2.4,z+5.4),(16,20,z+2.4,z+5.4)]}; s=shell(k,x0,x1,y0,y1,z,6.5,f2)
    for o in f2['F']: k.window(*s['F'][:3],(o[0]+o[1])/2,o[2],4,3,'paper',shut=True)
    k.gable(x0,x1,y0,y1,z+6.5,7.2,2.8,1.8)
    I.quad('timber',[(x0,y0,1.03),(x1,y0,1.03),(x1,y1,1.03),(x0,y1,1.03)],.8,grain=(1,0,0)); I.quad('timber',[(x0,y0,11.3),(x1,y0,11.3),(x1,y1,11.3),(x0,y1,11.3)][::-1],.6,grain=(0,1,0)); [I.beam('timber',(x,-8.6,10.95),(x,8.6,10.95),.55,.65,.05,.75) for x in(-8,-4,0,4,8)]
    panel(I,Fr((0,8.65,1.05),(0,-1,0)),23.2,2.6,'trim'); [panel(I,Fr((q*11.65,0,1.05),(-q,0,0)),17,2.6,'trim') for q in(-1,1)]
    I.box('timber',(-3.6,-2.6,4.2),(11,2.2,.4),bev=.08,grain=(1,0,0)); I.box('trim',(-3.6,-2.6,2.5),(10.6,1.7,3),grain=(0,0,1)); papers(I,-6.6,-2.5,4.4,4); I.box('timber',(-1,-2.6,4.9),(1.8,1.2,1),bev=.08); I.disc('iron',(-1,-2.6,5.5),(0,0,1),.3,.25,10)
    books(I,(-8.4,7.6,1),6,4,180-180); books(I,(8.2,7.6,1),6,4,0); books(I,(10.9,-1.5,1),5.4,3,-90)
    for i in range(3): I.box('timber',(-10.2,-6.6+i*.0,1.8+i*1.62),(2.4-i*.3,2.4-i*.3,1.6),(0,0,i*9),.06,.9)
    for i in range(16): zz=4.25; x=-9.3+i*.77; r=U(.26,.42); H=U(.6,1.2); I.ring('foil' if i%3 else 'cloth',[(r*.7,zz),(r,zz+H*.4),(r*.8,zz+H*.8),(r*.4,zz+H),(0,zz+H)],8,(x,-8.9+U(-.5,.6)),1,[.6,.8,.85,.8,.7])
    I.box('timber',(0,8.1,6.2),(8.6,1.2,.2),col=.8) if False else None
    [hang(I,x,y,10.6,1.2,1.0) for x,y in((-5,1.5),(6,1))]
    I.box('linen2',(4,3.2,1.09),(7,5,.08)); I.box('cloth',(4,3.2,1.12),(6.2,4.2,.08))
    return k
def nightkettlein(): return IN['nightkettle']
def shop2in(): return IN['shop2']
def stargate():
    """village gate of our own: two leaning timber watchtowers, covered bridge between them, tall red doors with a cream star. Outside = -Y, opening 27 wide, 22 high"""
    k=Kit('stargate'); f=Kit('f'); W='ochre'
    for s in(-1,1):
        x=s*20.5; k.box('stone',(x,0,2.6),(14.6,15,7.4),bev=.3); k.box(W,(x,0,17.2),(11.8,12,22),grain=(0,0,1))
        for a in(-1,1):
            for b in(-1,1): k.beam('timber',(x+a*7,b*7.2,5.6),(x+a*5.9,b*6,28.4),1.3,1.3,.12)
        for z in(12,20): k.box('timber',(x,0,z),(13.6,13.8,.8),bev=.1)
        k.box('timber',(x,0,28.7),(17,17,.9),bev=.12); [k.rail((x-8,y),(x+8,y),29.1,2.8) for y in(-8,8)]; [k.rail((x+a,-8),(x+a,8),29.1,2.8) for a in(-8,8)]
        for a in(-1,1):
            for b in(-1,1): k.beam('timber',(x+a*6.4,b*6.4,29),(x+a*6.4,b*6.4,36.6),.9,.9,.1)
        k.box('trim',(x,0,36.4),(14.4,14.4,.8),bev=.1); k.gable(x-7,x+7,-7,7,36.8,6.4,3,2.2); hang(k,x,0,36,2.4,2.0)
        # low side wall that meets the village wall
        k.box('stone',(s*32.6,0,1.4),(10.4,8.4,4.8),bev=.2); k.box('plaster',(s*32.6,0,11),(10,7,14.6)); k.box('timber',(s*32.6,0,17.8),(10.4,7.6,.8),bev=.1); k.gable(min(s*27.8,s*37.4),max(s*27.8,s*37.4),-3.6,3.6,18.2,3.2,1.8,.4)
    # covered bridge
    k.box('timber',(0,0,23.4),(29,9.6,1.8),bev=.15,grain=(1,0,0)); [k.beam('timber',(s*13.6,y,16.5),(s*8.6,y,22.6),1,1,.1) for s in(-1,1) for y in(-3.4,3.4)]
    g={'F':[(2.2,6.2,27,30.6),(21.8,25.8,27,30.6)],'B':[(2.2,6.2,27,30.6),(21.8,25.8,27,30.6)]}; u=shell(k,-14,14,-4,4,24.3,8.4,g,skip='RL')
    for S,L in g.items(): [k.window(*u[S][:3],(o[0]+o[1])/2,o[2],4,3.6,'paper') for o in L]
    k.gable(-14,14,-4,4,32.7,5.4,2.6,.6)
    board(f,(0,-5.3,25.6),6.6,5.8); ironstar(f,(0,-5.66,25.6),2.45); spin(k,f,0); spin(k,f,180)
    [hang(k,x,0,22.4,1.8,1.7) for x in(-6.5,6.5)]
    # doors, standing open
    for s in(-1,1):
        d=Kit('d'); w=12.6; c=s*w/2; d.box('gdoor',(c,.3,10.9),(w,.6,21),grain=(0,0,1))
        for z in(1.2,20.6): d.box('timber',(c,-.12,z),(w,.6,1.2),bev=.08,grain=(1,0,0))
        for x in(.55,w-.55): d.box('timber',(s*x,-.12,10.9),(1.1,.6,20.8),bev=.08,grain=(0,0,1))
        d.beam('timber',(s*1.2,.75,2),(s*(w-1.2),.75,19.8),.5,.9,.05)
        for z in(4,17.6): d.box('iron',(s*3.4,-.45,z),(6.8,.2,.9),bev=.05); [d.disc('iron',(s*(1+i*1.4),-.58,z),(0,-1,0),.2,.16,8) for i in range(5)]; d.disc('iron',(0,.1,z),(0,0,1),.5,1.5,10)
        mark(d,'mk_star',(c,-.10,10.9),5.35)
        spin(k,d,-62*s,s*13.7,-8.4,.3)
    return k
def ruin():
    """old watch fort on the hill: broken round tower, tumbled ring wall, half an arch, burnt beams. Path side = +X"""
    k=Kit('ruin'); COL=[]; rnd=random.Random(5); n=lambda a: .5+.5*math.sin(a*1.7+.6)*math.cos(a*.9+2)
    def col(x,y,a,L,d,n_,base=0):
        """one column of rough blocks, n_ courses high, turned by a (degrees)"""
        z=base-1.2
        for c in range(n_+1):
            h=rnd.uniform(1.5,1.9); w=L*rnd.uniform(.94,1.0); o=(L*.12 if c%2 else -L*.12) if n_>1 else 0; q=math.radians(a)
            if c==n_ and rnd.random()<.35: w*=.55
            k.box('stone',(x+COS(q)*o,y+SIN(q)*o,z+h/2),(w,d*rnd.uniform(.9,1.06),h-.05),(rnd.uniform(-1.5,1.5),rnd.uniform(-1.5,1.5),a+rnd.uniform(-2.5,2.5)),bev=.16,col=rnd.uniform(.72,1),grain=(0,0,1)); z+=h
        COL.append([round(v,2) for v in(x,y,a,L,d,z-base)])
    N=16; r=8.6; cx,cy=-9,7
    for i in range(N):
        a=2*math.pi*i/N
        if i in(0,15): continue   # doorway
        top=int(3+8*n(a)+rnd.uniform(-.6,.6)); col(cx+COS(a)*r,cy+SIN(a)*r,math.degrees(a)+90,3.5,1.9,max(2,top))
    def run(x0,y0,x1,y1,hs):
        L=math.hypot(x1-x0,y1-y0); m=len(hs); a=math.degrees(math.atan2(y1-y0,x1-x0))
        for i,h in enumerate(hs):
            if h: t=(i+.5)/m; col(x0+(x1-x0)*t,y0+(y1-y0)*t,a,L/m+.15,1.7,h)
    run(20,-21,20,-7,[4,3,2,1]); run(20,6,20,20,[2,3,3,2]); run(20,20,-4,22,[2,1,0,2,3,2]); run(-22,2,-21,-20,[3,2,0,1,2,2]); run(-21,-21,20,-21,[3,3,2,1,0,0,1,2,3,4])
    # gate: two piers, half an arch still standing
    for y,h in((-5.2,6),(5.2,4)): col(20,y,90,3.2,3.2,h)
    for i in range(4): a=math.radians(172-i*20); k.box('stone',(20,COS(a)*4.8,9.6+SIN(a)*4.2),(2.4,2.2,1.7),(math.degrees(a)-90,0,0),bev=.16,col=.85)
    # floor slabs, fallen blocks, burnt beams
    for i in range(22): x,y=rnd.uniform(-15,16),rnd.uniform(-17,17); k.box('stone',(x,y,.02),(rnd.uniform(2.4,4),rnd.uniform(2,3.2),.5),(0,0,rnd.uniform(0,90)),bev=.1,col=rnd.uniform(.6,.85))
    for i in range(26):
        a=rnd.uniform(0,6.28); q=rnd.uniform(10,25); k.box('stone',(COS(a)*q,SIN(a)*q,.5),(rnd.uniform(1.2,2.8),rnd.uniform(1.1,2),rnd.uniform(1,1.7)),(rnd.uniform(-30,30),rnd.uniform(-30,30),rnd.uniform(0,180)),bev=.16,col=rnd.uniform(.65,.95))
    for p,q,w in(((-14,4,.4),(-4,12,9.5),.95),((-10,0,.4),(-9,13,6.6),.85),((-3,3,.4),(-15,10,10.8),.8),((4,-14,.5),(15,-10,.8),.9),((8,-18,.5),(11,-7,1.6),.8),((14,12,.4),(19,19,5.4),.8)): k.beam('timber',p,q,w,w,.12,.24)
    json.dump(COL,open(D_+'/col_ruin.json','w')); return k
def academy2in(): return IN['academy2']
def academy2w(): return IN['wings']
def kagehallw(): return IN['up']
def kagehallin(): return IN['kagehall']
HALLS=dict(academy2=academy2,academy2w=academy2w,academy2in=academy2in,kagehall=kagehall,kagehallin=kagehallin,kagehallw=kagehallw,swing=swing,ruin=ruin,stargate=stargate,nightkettle=nightkettle,nightkettlein=nightkettlein,shop2=shop2,shop2in=shop2in); ALL.update(HALLS)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; names=list(HALLS) if a[0]=='all' else a[0].split(','); bpy.ops.wm.read_factory_settings(use_empty=True); M=mats3()
    for m in('ochre','gdoor'): M[m]=M['trim'].copy(); M[m].name='M_'+m
    for m in('redwall','horn'): M[m]=M['plaster'].copy(); M[m].name='M_'+m
    for m,c in(('sign',(.62,.05,.03)),('signg',(.10,.27,.10))): q=M['lamp'].copy(); q.name='M_'+m; q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1); M[m]=q
    for m,f,c in(('mk_star','star',(.72,.62,.44)),('mk_scroll','scroll',(.76,.66,.46)),('mk_kettle','kettle',(.20,.03,.02)),('mk_ink','kettle',(.03,.025,.03))):
        q=bpy.data.materials.new('M_'+m); q.use_nodes=True; nt=q.node_tree; bs=nt.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value=(*c,1); bs.inputs['Roughness'].default_value=.95; n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(D_+'/marks/'+f+'.png'); nt.links.new(n.outputs[1],bs.inputs['Alpha']); M[m]=q
    for m in('linen','linen2'): M[m]=M['timber'].copy(); M[m].name='M_'+m
    for im in bpy.data.images:
        h=im.filepath.replace('/tex/','/hd/').replace('\\tex\\','\\hd\\')
        if h!=im.filepath and os.path.exists(bpy.path.abspath(h)): im.filepath=h
    R=make(names,M); obs=[o for n in names for o in R[n]]; say('built'); P={}
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()})
    if 'export' in a:
        for o in obs: v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(D_+'/pos_halls.json','w')); export(obs,D_+'/hallkit.glb',False); say('exported')
    if 'nopics' in a: sys.exit(0)
    tint(M,dict(trim=(.12,.24,.27),timber=(.52,.38,.28),tile=(.62,.31,.19),plaster=(.93,.90,.82),stone=(.8,.78,.74),redwall=(.66,.47,.30),ochre=(.78,.48,.27),gdoor=(.42,.11,.09),horn=(.92,.86,.72),linen=(.2,.3,.5),linen2=(.9,.85,.72)))
    def shot(n,out,cam,look,lens=28):
        for q in R:
            for o in R[q]: o.hide_render=q not in(n,n+'in',n+'w')
        preview(f'{D_}/{out}',cam,look,lens,(1400,800)); say('picture',out)
    if 'academy2' in names: shot('academy2','chk_academy2_out.jpg',(34,-112,24),(0,0,26),30); shot('academy2','chk_academy2_front.jpg',(7,-64,8),(0,-20,14),28)
    if 'kagehall' in names: shot('kagehall','chk_kagehall_out.jpg',(60,-150,34),(0,0,32),30)
    if 'nightkettle' in names: M['ochre'].name; shot('nightkettle','chk_nightkettle.jpg',(-20,-46,8),(0,-3,10),30)
    if 'shop2' in names: shot('shop2','chk_shop2.jpg',(16,-40,8),(0,-3,9),30)
    if 'stargate' in names: shot('stargate','chk_stargate.jpg',(16,-88,10),(0,0,19),30); shot('stargate','chk_stargate_back.jpg',(-22,74,16),(0,0,19),30)
    if 'ruin' in names: shot('ruin','chk_ruin.jpg',(58,-44,24),(0,0,4),30)
    if 'inside' in a:
        def room(n,out,cam,look,lamps):
            L=[]
            for p,e in lamps: q=bpy.data.lights.new('l','POINT'); q.energy=e; q.color=(1,.82,.6); q.shadow_soft_size=1; o=bpy.data.objects.new('l',q); o.location=p; bpy.context.scene.collection.objects.link(o); L.append(o)
            shot(n,out,cam,look,18); [bpy.data.objects.remove(o) for o in L]
        if 'academy2' in names: room('academy2','chk_academy2_hall.jpg',(0,-20,6),(3,8,5),[((0,-4,9),4000),((30,3,10),4000),((-30,3,10),4000)]); room('academy2','chk_academy2_class.jpg',(20.8,-5.5,8.6),(40,14,3.5),[((28,0,10),4500),((38,20,10),4500)]); shot('academy2','chk_academy2_back.jpg',(70,100,40),(0,10,20),30)
        if 'kagehall' in names: room('kagehall','chk_kagehall_hall.jpg',(-10,-30,7),(4,12,7),[((0,-14,11),9000),((0,14,11),6000)]); room('kagehall','chk_kagehall_office.jpg',(6,4,24),(-3,-18,21),[((0,-6,26),7000),((-14,-6,26),3000)])
        if 'nightkettle' in names: room('nightkettle','chk_nightkettle_in.jpg',(4,-16,6.5),(-5,0,5.5),[((-3,-6,9),2500),((-3,0,9),2500)])
        if 'shop2' in names: room('shop2','chk_shop2_in.jpg',(8.5,-8,6.5),(-3,5,5),[((-4,1,9),3500),((6,0,9),2500)])
