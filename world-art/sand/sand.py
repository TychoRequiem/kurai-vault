"""Sand village kit (2026-12-22): round stacked clay towers with slit-window rows, on the old map's layout. Own designs, Leaf timber, cloth and lanterns.
gentle_blender sand.py prev <names,comma|all> | export <file> <names>   Front = -Y, units = studs."""
import sys, os
S_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,S_+'/../leaf')
import halls, lib
from halls import *
sys.path.insert(0,S_) if S_ not in sys.path else None
from finish import hole,cut,seat
S_=os.path.dirname(os.path.abspath(__file__))
_tube0=lib.Kit.tube
def _tube(s,mat,pts,rad,seg=10,col=1.0,caps=True,urep=None):
    """caps with flat texture coordinates in their own plane; the shared version gives a zero-area map on sideways ends, which renders black"""
    _tube0(s,mat,pts,rad,seg,col,False,urep)
    if not caps: return
    pts=[V(q) for q in pts]; n=len(pts); R=rad if isinstance(rad,(list,tuple)) else [rad]*n; C=col if isinstance(col,(list,tuple)) else [col]*n; t=lib.TILE[mat]; x=None
    T=[(pts[min(i+1,n-1)]-pts[max(i-1,0)]).normalized() for i in range(n)]; x=V((1,0,0)) if abs(T[0].x)<.8 else V((0,1,0))
    for i in range(n):
        x=(x-T[i]*x.dot(T[i])).normalized(); y=T[i].cross(x)
        if i not in (0,n-1): continue
        A=[2*math.pi*k/seg for k in range(seg)]; O=[((x*math.cos(a)+y*math.sin(a)),(R[i](a) if callable(R[i]) else R[i]),a) for a in A]
        if i==0: O=O[::-1]
        for k in range(seg):
            q=[O[k],O[(k+1)%seg]]; s.poly(mat,[pts[i]]+[pts[i]+d*r for d,r,_ in q],[(.5,.5)]+[(.5+r*math.cos(a)/t,.5+r*math.sin(a)/t) for _,r,a in q],C[0 if i==0 else -1])
lib.Kit.tube=_tube
TILE.update(clayr=20,clayo=20,adobe=22,strata=48,dune=18,linen=4,ochre=12)
pi=math.pi
def fq(k,mat,pts,n,col=1.0,grain=None):
    p=[V(q) for q in pts]; m=(p[1]-p[0]).cross(p[2]-p[0])+(p[2]-p[0]).cross(p[3]-p[0]); c=col if isinstance(col,(list,tuple)) else [col]*4
    k.quad(mat,p if m.dot(V(n))>0 else p[::-1],list(c) if m.dot(V(n))>0 else list(c)[::-1],grain)
def pot(k,x,y,z,s=1.0,tall=False):
    """roof jar"""
    m=random.choice(('clayr','clayo','adobe')); k.ring(m,[(0,z-.1),(.6*s,z-.1),(1.1*s,z+1.0*s),(1.15*s,z+1.7*s),(.8*s,z+2.5*s),(.5*s,z+2.8*s),(.7*s,z+3.1*s),(.45*s,z+3.1*s),(.4*s,z+2.7*s),(0,z+2.5*s)],14,(x,y),1,[.4,.6,.95,1,1,.8,1,.9,.4,.3])
class Tw:
    """tower built upwards from profile pieces, with its radius known at every height"""
    def __init__(s,k,r,c=(0,0),seg=40,z=-1.5,mat='adobe'): s.k,s.c,s.seg,s.mat=k,c,seg,mat; s.p=[(r+.9,z),(r+.8,max(z+.4,1.2)),(r+.25,max(z+.8,2.2))]; s.col=[.55,.8,.95]; s.cy=[]; k.cyl=getattr(k,'cyl',[]); k.bx=getattr(k,'bx',[])
    @property
    def z(s): return s.p[-1][1]
    @property
    def r(s): return s.p[-1][0]
    def add(s,r,z,c=1.0): s.p.append((r,z)); s.col.append(c); return s
    def body(s,r1,h,bulge=0,n=5,rnd=.8):
        r0,z0=s.p[-1]; s.cy.append([max(r0,r1)+max(0,bulge)*.8,z0-1.5 if len(s.cy) else -1.5,z0+h])
        for i in range(1,n+1): t=i/n; zz=z0+(h-rnd)*t; s.add(r0+(r1-r0)*t+bulge*math.sin(pi*t),zz)
        s.add(r1-rnd*.3,z0+h-rnd*.3); s.add(r1-rnd,z0+h); return s
    def lip(s,out=1.1,h=1.7):
        r,z=s.p[-1]; s.col[-1]=.62; s.add(r+out*.8,z+.15,.7); s.add(r+out,z+.45); s.add(r+out,z+h-.4); s.add(r+out*.7,z+h); s.add(r+out-1.4,z+h,.95); return s
    def band(s,z,h=.8,o=.22,mat='trim'):
        """painted band; stops at walk-in openings made by shell()"""
        R=s.at(z)+o; H=sorted((math.radians(q0),math.radians(q1)) for q0,q1 in getattr(s,'holes',[])); pr=[(R-.5,z),(R,z+.05),(R,z+h-.05),(R-.5,z+h)]
        if not H: s.k.ring(mat,pr,s.seg,s.c,None,[.7,1,1,.9])
        for j in range(len(H)): q0,q1=H[j][1],H[(j+1)%len(H)][0]+(2*pi if j==len(H)-1 else 0); s.k.ring(mat,pr,max(3,round((q1-q0)/(2*pi)*s.seg)),s.c,None,[.7,1,1,.9],q0,q1)
        return s
    def step(s,r): s.add(r+.5,s.z+.02,.95); s.add(r,s.z+.35,.66); s.add(r,s.z+1.0,.95); return s
    def dome(s,rise,n=6):
        r,z=s.p[-1]
        for i in range(1,n+1): a=pi/2*i/n; s.add(r*math.cos(a) if i<n else 0,z+rise*math.sin(a))
        return s
    def flat(s,par=2.2,t=1.3):
        r,z=s.p[-1]; s.add(r,z+par-.4); s.add(r-.4,z+par); s.add(r-t+.3,z+par); s.add(r-t,z+par-.4,.9); s.add(r-t,z+.1,.6); s.roof=z+.1; s.rr=r-t; s.add(0,z+.12,.92); return s
    def colon(s,rc,h,n=18,rs=None,slab=2.0,w=.75):
        """open gallery: dark core, posts, overhanging slab"""
        r,z=s.p[-1]; rs=rs or r+1.2; s.add(r-.2,z+.02); s.add(rc,z+.05,.6); s.add(rc,z+h*.5,.55); s.add(rc,z+h,.35); s.add(rs-.5,z+h+.05,.5); s.add(rs,z+h+.4,.85); s.add(rs,z+h+slab-.4); s.add(rs-.5,z+h+slab)
        for i in range(n): a=2*pi*(i+.5)/n; x,y=s.c[0]+(r-1.1)*math.cos(a),s.c[1]+(r-1.1)*math.sin(a); s.k.beam('trim',(x,y,z-.1),(x,y,z+h+.3),w,w,.1)
        return s
    def at(s,z):
        b=0
        for (r0,z0),(r1,z1) in zip(s.p,s.p[1:]):
            if min(z0,z1)-1e-3<=z<=max(z0,z1)+1e-3 and abs(z1-z0)>.02: b=max(b,r0+(r1-r0)*(z-z0)/(z1-z0))
        return b or s.r
    def done(s,z0=None):
        if z0 is None: s.k.ring(s.mat,s.p,s.seg,s.c,None,s.col)
        for r,a,b in s.cy:
            if z0 is None or b>z0: s.k.cyl.append((*s.c,r,a if z0 is None else max(a,z0),b))
        return s
    def shell(s,holes,zt,ri,zc,floor='adobe',ceil='timber'):
        """walk-in ground room: openings (deg,deg) up to height zt, inner radius ri, ceiling zc"""
        s.holes=holes; k=s.k; pr=list(zip(s.p,s.col)); i=next(i for i in range(len(pr)-1) if pr[i][0][1]<=zt<pr[i+1][0][1]); (r0,z0),(r1,z1)=pr[i][0],pr[i+1][0]; rt=r0+(r1-r0)*(zt-z0)/(z1-z0); lo=pr[:i+1]+[((rt,zt),1)]; hi=[((rt,zt),1)]+pr[i+1:]
        k.ring(s.mat,[q for q,_ in hi],s.seg,s.c,None,[c for _,c in hi]); H=[(math.radians(a),math.radians(b)) for a,b in sorted(holes)]; T=TILE[s.mat]
        for j in range(len(H)):
            a,b=H[j][1],H[(j+1)%len(H)][0]+(2*pi if j==len(H)-1 else 0); sg=max(3,round((b-a)/(2*pi)*s.seg)); u=max(1,round((b-a)*ri/T)); k.ring(s.mat,[q for q,_ in lo],sg,s.c,u,[c for _,c in lo],a,b); k.ring(s.mat,[(ri,0),(ri,2),(ri,zt)],sg,s.c,u,[.5,.75,.75],b,a)
            n=max(2,round((b-a)*ri/7)); m=(b-a)/n
            for q in range(n): g=a+m*(q+.5); rm=(ri+rt)/2; k.bx.append((s.c[0]+rm*math.cos(g),s.c[1]+rm*math.sin(g),zc/2-.5,rt-ri+.5,2*rm*math.tan(m/2)+.1,zc+1,math.degrees(g)))
        u=max(1,round(2*pi*ri/T)); k.ring(s.mat,[(ri,zt),(ri,zc)],s.seg,s.c,u,[.75,.45],2*pi,0)
        P=lambda r,g,z:V((s.c[0]+r*math.cos(g),s.c[1]+r*math.sin(g),z))
        for a,b in H:
            for g,sg in((a,1),(b,-1)): n=V((-math.sin(g),math.cos(g),0))*sg; [fq(k,s.mat,[P(ri,g,z),P(r,g,z),P(R,g,Z),P(ri,g,Z)],n,.72) for ((r,z),_),((R,Z),_) in zip(lo,lo[1:])]
            m=max(2,int((b-a)*rt/3)); [fq(k,s.mat,[P(ri,a+(b-a)*q/m,zt),P(rt,a+(b-a)*q/m,zt),P(rt,a+(b-a)*(q+1)/m,zt),P(ri,a+(b-a)*(q+1)/m,zt)],(0,0,-1),.5) for q in range(m)]
        k.ring(floor,[(ri+.2,.22),(0,.24)],s.seg,s.c,1,[.7,.95]); k.ring('adobe',[(0,zc-.02),(ri+.2,zc)],s.seg,s.c,None,[.45,.35]); return s.done(zc)
    def fr(s,a,z,o=0): f=rnd_(s.at(z)+o,a,z); f.p=f.p+V((s.c[0],s.c[1],0)); return f
    # --- openings
    def slits(s,a,z,n=6,w=1.25,h=2.0,gap=.75,framed=True):
        """row of narrow windows in a rounded clay frame, centred at angle a (deg)"""
        R=s.at(z+h/2); tot=n*w+(n-1)*gap; A=lambda x:math.radians(a)+x/R; sg=max(3,int(tot/2)); k=s.k; e=.55
        for zz in((z-e,z),(z+h,z+h+e)): k.ring('adobe' if framed else 'trim',[(R-.2,zz[0]),(R+.42,zz[0]+.1),(R+.42,zz[1]-.1),(R-.2,zz[1])],sg,s.c,None,[.65,1,1,.8],A(-tot/2-.6),A(tot/2+.6))
        for i in range(n): f=rnd_(R,math.degrees(A(-tot/2+w/2+i*(w+gap))),z); f.p=f.p+V((*s.c,0)); hole(k,f,-w/2,w/2,0,h)
        return s
    def slitrow(s,z,groups=5,n=5,a0=0,**kw): [s.slits(a0+360*i/groups,z,n,**kw) for i in range(groups)]; return s
    def ports(s,z,n=12,r=.8,a0=0,skip=()):
        for i in range(n):
            if i in skip: continue
            f=s.fr(a0+360*i/n,z); P=lambda q,o,b:f(q*math.cos(b),o,q*math.sin(b)); g=10
            for j in range(g): b0,b1=2*pi*j/g,2*pi*(j+1)/g; fq(s.k,'pane',[P(0,.1,b0),P(r,.1,b0),P(r,.1,b1),P(0,.1,b1)],f.n,.7); fq(s.k,'trim',[P(r,.62,b0),P(r+.38,.62,b0),P(r+.38,.62,b1),P(r,.62,b1)],f.n); fq(s.k,'trim',[P(r+.38,.62,b0),P(r+.38,-.2,b0),P(r+.38,-.2,b1),P(r+.38,.62,b1)],f.d*math.cos(b0)+UPZ*math.sin(b0),.8); fq(s.k,'trim',[P(r,.62,b0),P(r,.05,b0),P(r,.05,b1),P(r,.62,b1)],-(f.d*math.cos(b0)+UPZ*math.sin(b0)),.6)
        return s
def arch(w,h,n=8): r=w/2; return [(-r,0)]+[(-r*math.cos(pi*i/n),h-r+r*math.sin(pi*i/n)) for i in range(n+1)]+[(r,0)]
def portal(k,f,w=5.5,h=9,t=1.3,out=1.5,leaf=True,cloth=None,hood=False,light=True):
    """thick clay arch around a plank door; Leaf-style curtain, lantern and tiled hood as options"""
    I,O=arch(w,h),arch(w+2*t,h+t); mid=f(0,0,h/2)
    for i in range(len(I)-1):
        a,b,c,d=I[i],I[i+1],O[i+1],O[i]; fq(k,'adobe',[f(a[0],out,a[1]),f(b[0],out,b[1]),f(c[0],out,c[1]),f(d[0],out,d[1])],f.n)
        m=f.d*((c[0]+d[0])/2)+UPZ*((c[1]+d[1])/2-h*.45); fq(k,'adobe',[f(d[0],out,d[1]),f(c[0],out,c[1]),f(c[0],-2.2,c[1]),f(d[0],-2.2,d[1])],m,[1,1,.75,.75]); m=f.d*((a[0]+b[0])/2)+UPZ*((a[1]+b[1])/2-h*.45); fq(k,'adobe',[f(a[0],out,a[1]),f(b[0],out,b[1]),f(b[0],-.6,b[1]),f(a[0],-.6,a[1])],-m,[.85,.85,.45,.45])
        if leaf: fq(k,'trim',[f(a[0],.35,a[1]),f(b[0],.35,b[1]),f(b[0],.35,0),f(a[0],.35,0)],f.n,.8,(0,0,1))
    if leaf:
        for q in(.2,.62): k.box('iron',f(0,.42,h*q),(w-.2,.14,.42),f.R,.03)
        k.ring('iron',[(.0,0)],3) if False else k.box('iron',f(w*.28,.55,h*.42),(.28,.3,.9),f.R,.06)
    k.box('adobe',f(0,out*.5+.2,.25),(w+2*t+.8,out+2.2,.5),f.R,.12,.8)
    if cloth: noren(k,Fr(f(0,out-.35,h-.9),f.n),w+.6,2.7,4,cloth)
    if light: lamp(k,Fr(f(w/2+t+.9,.1,h*.78),f.n))
    if hood:
        a=math.atan2(f.d.y,f.d.x); x0=-(w/2+t+1.6); e=f(x0,out+3.4,h+t+.3); r=f(x0,-.3,h+t+2.4); k.slope(e,r,f.d,-2*x0,.25,.3); [k.beam('timber',f(q,.2,h+t-1.6),f(q,out+2.6,h+t+.3),.4,.45,.05) for q in(x0+.8,-x0-.8)]
def torons(k,t,z,n=14,a0=0,L=1.9,r=.3,arc=360):
    for i in range(n): f=t.fr(a0+arc*(i+.5)/n,z); k.tube('timber',[f(0,-.4,0),f(0,L*U(.8,1.1),U(-.05,.05))],r,6,.85,True,1)
def balcony(k,t,a,z,span=60,out=3.6,rail=2.8):
    R=t.at(z+1); a0,a1=math.radians(a-span/2),math.radians(a+span/2); sg=max(4,int(span/9)); k.ring('timber',[(R-.3,z-.35),(R+out,z-.35),(R+out,z),(R-.3,z)],sg,t.c,None,[.5,.6,.9,1],a0,a1)
    P=lambda b,q,zz:V((t.c[0]+q*math.cos(b),t.c[1]+q*math.sin(b),zz))
    for i in range(sg+1): b=a0+(a1-a0)*i/sg; k.beam('timber',P(b,R-.2,z-2.6),P(b,R+out-.4,z-.4),.32,.36,.04,.75); k.beam('timber',P(b,R+out-.25,z),P(b,R+out-.25,z+rail),.32,.32,.04)
    for h in(rail,rail*.5): k.tube('timber',[P(a0+(a1-a0)*i/(sg*2),R+out-.25,z+h) for i in range(sg*2+1)],.16,5,1,True,1)
    for e in(a0,a1): [k.beam('timber',P(e,R,z+h),P(e,R+out-.25,z+h),.26,.26,.03) for h in(rail,rail*.5)]
def ballcap(k,c,z,r,seg=24): k.ring('adobe',[(r*.98,z-.4),(r*1.02,z+.5),(r*.80,z+.9),(r*.62,z+1.0)],seg,c,None,[.7,1,.95,.6]); n=10; k.ring('adobe',[(r*math.sin(pi*(.24+.76*i/n)),z+1.0+r*.72-r*math.cos(pi*(.24+.76*i/n))) for i in range(n+1)],seg,c,None,[.62,.85]+[1]*(n-1))
def catcher(k,x,y,z,w=5,h=13,rot=0):
    """wind catcher: square clay shaft, tall slots, timber rungs"""
    R=Matrix.Rotation(math.radians(rot),3,'Z'); P=lambda a,b,c:V((x,y,z+c))+R@V((a,b,0)); k.box('adobe',P(0,0,h*.29),(w,w,h*.58),R,.25); k.box('adobe',P(0,0,h*.6),(w+.8,w+.8,.7),R,.2); k.box('dark',P(0,0,h*.76),(w*.62,w*.62,h*.3),R); k.box('adobe',P(0,0,h*.95),(w+.9,w+.9,1.0),R,.28)
    for i in range(4):
        q=Matrix.Rotation(math.radians(rot+90*i),3,'Z'); Q=lambda a,b,c:V((x,y,z+c))+q@V((a,b,0))
        for j in range(4): k.box('adobe',Q(-w/2+.4+(w-.8)*j/3,-w/2+.45,h*.77),(.72,.8,h*.32),q,.1)
        k.beam('timber',Q(-w/2-1.3,-w/2+.7,h*.70),Q(w/2+1.3,-w/2+.7,h*.70),.32,.32,.05)
def flagcloth(k,f,w,h,mat='ochre'):
    """long hanging banner"""
    k.beam('timber',f(-w/2-.5,.55,0),f(w/2+.5,.55,0),.3,.3,.04); [k.beam('timber',f(s*(w/2+.2),-.4,.0),f(s*(w/2+.2),.6,.0),.26,.26,.03) for s in(-1,1)]
    m,g=6,3; T=TILE[mat]; P=lambda a,b:f(-w/2+w*a/g,.6+.16*math.sin(a*2+b*.9)*(b/m),-h*b/m-(1.2*(1-abs(2*a/g-1)) if b==m else 0))
    for a in range(g):
        for b in range(m): q=[P(a,b+1),P(a+1,b+1),P(a+1,b),P(a,b)]; uv=[(a*w/g/T,-h*(b+1)/m/T),((a+1)*w/g/T,-h*(b+1)/m/T),((a+1)*w/g/T,-h*b/m/T),(a*w/g/T,-h*b/m/T)]; k.poly(mat,q,uv,1); k.poly(mat,q[::-1],uv[::-1],.75)
def wob(k,am=.42,f=.05):
    """hand-made: the whole building leans and swells a little, windows included"""
    cut(k)
    d=lambda p:V((NZ.noise(p*f+V((3,0,0))),NZ.noise(p*f+V((0,7,0))),.25*NZ.noise(p*f+V((0,0,11)))))*am*2*min(1,max(0,p.z/6)); k.m={m:[([V(q)+d(V(q)) for q in P[0]],*P[1:]) for P in L] for m,L in k.m.items()}; return k
# ================= buildings
def drum_big():
    """wide two-drum house, dome and ball; sizes from the old village's large round houses"""
    k=Kit('drum_big'); t=Tw(k,24); t.body(23.6,14,1.2).lip(1.4,2.2).step(21.6).body(21,22,1.6).lip(1.3,2.4).flat(1.4); t.done(); u=Tw(k,9.5,(-3,3),32,t.roof-.6); u.body(9.2,5.5,.2,3).lip(.8,1.3).dome(1.2,3); u.done()
    t.band(2.6,.9); t.slits(-150,8,5); t.slits(-30,8,5); t.slits(40,9,7); t.slits(150,8.5,6); t.slitrow(25.5,4,8,a0=-100); t.ports(34.4,20,.7,8); t.band(37.0,.7,.25)
    portal(k,t.fr(-90,0),6,9.2,cloth='ochre',hood=True); balcony(k,t,-52,20.4,44,3.4); ballcap(k,(-3,3),u.z-1.0,6.2)
    catcher(k,13,-8,t.roof-.3,4.6,12,30); return wob(k)
def jar():
    """swelling tower with an open gallery under a slab, like a stoppered jar"""
    k=Kit('jar'); t=Tw(k,17); t.body(16.4,11,.6).lip(1.0,1.6).step(16.6).body(15,26,3.4,8).lip(.9,1.4).step(13.4).body(13,6,.2,3).colon(9.6,5.4,16,15.4,2.4); t.flat(1.6); t.done()
    t.band(2.6,.9); t.slits(-150,7,4); t.slits(20,7,5); t.slits(130,7.2,4); t.slitrow(20,4,6,a0=-60); t.slitrow(30,3,8,a0=-100,h=1.6); t.ports(43.4,12,.7); portal(k,t.fr(-90,0),5.2,8.6,cloth='linen'); torons(k,t,37.2,16)
    flagcloth(k,t.fr(-118,27.5),3.6,12,'cloth'); k.ring('trim',[(1.1,t.roof),(1.0,t.roof+2.6),(.2,t.roof+3)],10,(0,0),1); return wob(k)
def tower_a():
    """tall three-tier tower, gallery and flat slab"""
    k=Kit('tower_a'); t=Tw(k,14); t.body(13,16,.7).lip(1.1,1.7).step(12.8).body(11.6,17,.8).lip(.9,1.4).step(10.8).body(10,11,.3,4).colon(7.2,5.2,14,12.4,2.6).flat(1.5); t.done()
    t.band(2.6,.8); t.slits(-20,8,4); t.slits(150,9,4); t.slits(60,8,3); t.slitrow(25,4,5,a0=-90); t.ports(12.6,10,.7,18,(7,8)); t.slitrow(40,3,5,a0=-90,h=1.7); t.band(46.0,.8,.3); portal(k,t.fr(-90,0),5,8.4,hood=True); balcony(k,t,-90,19.6,70,3.2); torons(k,t,34,14); return wob(k)
def tower_b():
    """slim tower, dome top and a side turret"""
    k=Kit('tower_b'); t=Tw(k,12.6); t.body(11.4,22,1.2,6).lip(1.0,1.6).step(10.4).body(9.6,18,.5).lip(1.2,2.0).step(7.4).body(7,6,.2,3).lip(.6,1.0).dome(4.6); t.done()
    s=Tw(k,7.2,(10.5,6),26); s.body(6.4,29,.5).lip(.8,1.3).dome(4.4); s.done(); s.slits(-10,12,3); s.slits(-15,23,3); s.band(2.6,.8)
    t.band(2.6,.8); t.slitrow(12,3,5,a0=-90); t.slitrow(30,4,4,a0=-90); t.slits(-90,37,5,h=1.5); t.ports(48.6,10,.6); portal(k,t.fr(-90,0),5,8.4,cloth='cloth'); torons(k,t,21,12); return wob(k)
def rr(w,d,r,n=5,step=9):
    """rounded rectangle outline, counter-clockwise: (x,y,nx,ny)"""
    P=[]; cs=[(w/2-r,-d/2+r,-90),(w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180)]
    for i,(cx,cy,a) in enumerate(cs):
        for j in range(n+1): b=math.radians(a+90*j/n); P.append((cx+r*math.cos(b),cy+r*math.sin(b),math.cos(b),math.sin(b)))
        nx,ny=cs[(i+1)%4][0],cs[(i+1)%4][1]; b=math.radians(a+90); q=(nx+r*math.cos(b),ny+r*math.sin(b)); l=math.hypot(q[0]-P[-1][0],q[1]-P[-1][1]); m=int(l/step); p0=P[-1]
        for j in range(1,m): P.append((p0[0]+(q[0]-p0[0])*j/m,p0[1]+(q[1]-p0[1])*j/m,p0[2],p0[3]))
    return P
def loft(k,mat,out,prof,c=(0,0),cols=None):
    """outline swept through (offset,z) steps"""
    cum=[0]
    for a,b in zip(out,out[1:]+out[:1]): cum.append(cum[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    T=TILE[mat]; f=max(1,round(cum[-1]/T))/(cum[-1]/T); v=[0]; cols=cols or [1]*len(prof)
    for a,b in zip(prof,prof[1:]): v.append(v[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    G=lambda i,j:V((c[0]+out[i%len(out)][0]+out[i%len(out)][2]*prof[j][0],c[1]+out[i%len(out)][1]+out[i%len(out)][3]*prof[j][0],prof[j][1]))
    for j in range(len(prof)-1):
        for i in range(len(out)): k.poly(mat,[G(i,j),G(i+1,j),G(i+1,j+1),G(i,j+1)],[(cum[i]/T*f,v[j]/T),(cum[i+1]/T*f,v[j]/T),(cum[i+1]/T*f,v[j+1]/T),(cum[i]/T*f,v[j+1]/T)],[cols[j],cols[j],cols[j+1],cols[j+1]])
def capf(k,mat,out,o,z,c=(0,0),col=.92):
    T=TILE[mat]; P=[V((c[0]+p[0]+p[2]*o,c[1]+p[1]+p[3]*o,z)) for p in out]; m=V((c[0],c[1],z))
    for a,b in zip(P,P[1:]+P[:1]): k.poly(mat,[m,a,b],[(q.x/T,q.y/T) for q in(m,a,b)],col)
def blockh(k,w,d,h,r=5,c=(0,0),z=0,par=2.4,base=True):
    """round-cornered flat-roofed block, walls leaning in; returns roof height"""
    o=rr(w,d,r); b=h*.03; pf=[(.8,z-1.5),(.7,z+1.2),(.2,z+2.2)] if base else [(.1,z-.3),(0,z+.8),(0,z+1.4)]; cl=[.55,.8,.95] if base else [.6,.8,1]
    pf+=[(-b*.5,z+h*.5),(-b,z+h),(.45-b,z+h+.2),(.6-b,z+h+.6),(.6-b,z+h+1.4),(-b,z+h+1.6),(-b,z+h+par+1.4),(-b-.4,z+h+par+1.8),(-b-1.1,z+h+par+1.8),(-b-1.4,z+h+par+1.4),(-b-1.4,z+h+1.0)]; cl+=[1,.75,.8,1,1,.7,1,1,1,.9,.6]; loft(k,'adobe',o,pf,c,cl); capf(k,'adobe',o,-b-1.4,z+h+1.0,c); return z+h+1.0
def side(w,d,h,a,x,z,c=(0,0)):
    """frame on a block wall: a = 0 front, 90 right, 180 back, 270 left; x along the wall"""
    b=h*.03*min(1,max(0,z/h)); q=math.radians(a-90); n=V((math.cos(q),math.sin(q),0)); return Fr(V((c[0],c[1],z))+n*((d if a%180==0 else w)/2-b)+V((-n.y,n.x,0))*x,n)
def slitf(k,f,n=5,w=1.25,h=2.0,gap=.75):
    tot=n*w+(n-1)*gap; [k.box('adobe',f(0,.12,z),(tot+1.6,.72,.5),f.R,.12) for z in(-.25,h+.25)]; [hole(k,f,-tot/2+i*(w+gap),-tot/2+i*(w+gap)+w,0,h) for i in range(n)]
def terrace():
    """square corner house: roof terrace with cloth shade, a round tower grown out of the back corner"""
    k=Kit('terrace'); w,d,h=40,34,17; z=blockh(k,w,d,h,6); c=(-7,5); z2=blockh(k,22,20,12,5,c,z,2.0,False); t=Tw(k,8,(12.5,8),28,z-.5); t.p=[(8,z-.5),(8,z+2)]; t.col=[.7,1]; t.body(7.2,17,.4).lip(.9,1.5).step(5.6).body(5.3,4,.1,2).lip(.5,.9).dome(3.4); t.done()
    k.bx=getattr(k,'bx',[])+[(0,0,h/2-.5,w,d,h+3,0),(c[0],c[1],z+6,22,20,13,0)]; k.bx+=[(0,s_*(d/2-.7),z+1.4,w-8,1.3,2.8,0) for s_ in(-1,1)]+[(s_*(w/2-.7),0,z+1.4,1.3,d-8,2.8,0) for s_ in(-1,1)]
    portal(k,side(w,d,h,0,-7,0),6,9.2,cloth='ochre',hood=True); [slitf(k,side(w,d,h,a,x,9.5),n) for a,x,n in((0,9,6),(90,-6,5),(90,8,4),(180,-8,6),(180,9,5),(270,0,8))]; [slitf(k,side(22,20,12,a,0,z+5,c) if a!=0 else side(22,20,12,0,3.5,z+5,c),5) for a in(0,180,270)]
    for a in(0,90,180,270):
        n=7; L=(w if a%180==0 else d)-13
        for i in range(n): f=side(w,d,h,a,-L/2+L*i/(n-1),h-1.6); k.tube('timber',[f(0,-.4,0),f(0,1.8,0)],.3,6,.85,True,1)
    portal(k,side(22,20,12,0,-5,z,c),4.4,7.6,1.0,1.0,light=False); t.slits(-60,z+11,4); t.ports(z+17,8,.55); k.box('trim',(0,-d/2+.1,h-3.4),(w-11,.5,.7),bev=.1)
    X=[(4,-13.4),(17,-13.4),(17,-3.5),(4,-3.5)]; [k.beam('timber',(x,y,z),(x,y,z+(8.2 if y<-8 else 9.4)),.45,.45,.06) for x,y in X]; sail(k,[V((x,y,z+(8.2 if y<-8 else 9.4))) for x,y in X],'ochre',.9); [pot(k,x,y,z,s) for x,y,s in((-16,-12.5,1.2),(-13.8,-13.2,.9))]; return wob(k,.35)
def sail(k,P,mat='ochre',sag=1.4,n=6):
    """square of cloth hung by its four corners"""
    T=TILE[mat]; G=lambda i,j:(P[0]*(1-i/n)+P[1]*(i/n))*(1-j/n)+(P[3]*(1-i/n)+P[2]*(i/n))*(j/n)-UPZ*(sag*math.sin(pi*i/n)**.7*math.sin(pi*j/n)**.7+sag*.25*(math.sin(pi*i/n)+math.sin(pi*j/n))*0)
    L0,L1=(P[1]-P[0]).length/T,(P[3]-P[0]).length/T
    for i in range(n):
        for j in range(n): q=[G(i,j),G(i+1,j),G(i+1,j+1),G(i,j+1)]; uv=[(i/n*L0,j/n*L1),((i+1)/n*L0,j/n*L1),((i+1)/n*L0,(j+1)/n*L1),(i/n*L0,(j+1)/n*L1)]; k.poly(mat,q,uv,1); k.poly(mat,q[::-1],uv[::-1],.72)
# ---- walk-in shop
def sshop():
    """round walk-in shop: goods counter on the left (takes Leaf's goods_a..d), door on the right"""
    k=Kit('sshop'); t=Tw(k,15,(0,4.6)); t.body(14.4,15.5,.5).lip(1.1,1.8).flat(1.8); u=Tw(k,7.6,(-3.5,8),28,t.roof-.5); u.body(7.2,8,.4).lip(.8,1.3).dome(3); u.done(); t.shell([(-132,-81),(-70,-48)],10.4,13,14.6)
    k.box('adobe',(-3.6,-9.0,1.7),(14.4,3.4,5.0),bev=.35); k.box('timber',(-3.6,-9.2,4.08),(15,4.0,.28),bev=.06,grain=(1,0,0)); k.bx.append((-3.6,-9.0,2.1,14.6,3.6,4.2,0)); f=Fr((-3.6,-10.0,10.3),(0,-1,0)); noren(k,f,12.6,2.6,6,'ochre')
    sail(k,[V((-11.5,-15.6,8.6)),V((4.6,-15.6,8.6)),V((5.6,-9.6,12.2)),V((-12,-7.2,12.2))],'ochre',.7); [(k.beam('timber',(x,-15.6,-1),(x,-15.6,8.8),.5,.5,.07)) for x in(-11.5,4.6)]; g=t.fr(-59,0); lamp(k,Fr(t.fr(-41,8)(0,0,0),t.fr(-41,8).n)); noren(k,Fr(g(0,-.1,10.2),g.n),5.6,2.7,3,'cloth')
    u.slits(-70,t.roof+4.5,3); u.slits(200,t.roof+4.5,3); t.slits(20,8,5); t.slits(170,8,5); t.slits(95,8,5); torons(k,t,13.4,9,130,arc=230); pot(k,9,2.2,t.roof,1.3); pot(k,10.4,4.6,t.roof,1.0)
    k.beam('timber',(1.8,-13.2,11.2),(1.8,-9.6,12.8),.35,.35,.04); I=Kit('sshopin'); c=(0,4.6)
    for a in(60,90,120):
        r=math.radians(a); p=V((c[0]+11.6*math.cos(r),c[1]+11.6*math.sin(r),0)); F=Fr(p,(-math.cos(r),-math.sin(r),0)); [I.box('timber',F(s*2.7,0,4.2),(.3,1.6,8.4),F.R,.05) for s in(-1,1)]; [I.box('timber',F(0,0,z),(5.4,1.6,.22),F.R,.03) for z in(1.2,3.6,6,8.3)]
        for z in(1.32,3.72,6.12):
            for i in range(5):
                x=-2.1+i*1.05; q=F(x,.1,z)
                if (i+int(z)+a)%4==0: I.box('cloth',q+UPZ*.35,(.9,1.1,.7),F.R,.08,U(.8,1))
                else: rr_=U(.32,.42); I.ring(('horn','clayr','clayo')[(i+a//30)%3],[(0,q.z),(rr_*.7,q.z),(rr_,q.z+.45),(rr_*.8,q.z+.9),(rr_*.4,q.z+1.1),(rr_*.5,q.z+1.3),(0,q.z+1.3)],10,(q.x,q.y),1,[.5,.7,1,1,.9,.9,.6])
    I.ring('cloth',[(5.2,.24),(5.2,.32),(4.4,.34)],28,(1,6),2,[.8,1,1]); I.ring('ochre',[(4.4,.34),(0,.36)],28,(1,6),1); I.beam('timber',(0,4.6,14.5),(0,4.6,12.4),.12,.12,0); I.ring('paper',[(.4,10.4),(.8,10.9),(.9,11.5),(.7,12.1),(.35,12.4)],12,(0,4.6),1,[.85,1,1,1,.9]); [I.beam('timber',(-12.4*math.cos(q),4.6-12.4*math.sin(q),14.1),(12.4*math.cos(q),4.6+12.4*math.sin(q),14.1),.6,.7,.08,.7) for q in(.3,1.35,2.4)]
    I.box('timber',(-8.6,-3.2,1.2),(3,2.4,2.2),(0,0,20),.08); pot(I,-9.6,1.4,.2,1.4); IN['sshop']=I; return wob(k,.3)
def twin():
    """two joined drums, one low and wide, one tall"""
    k=Kit('twin'); t=Tw(k,20,(-13,0)); t.body(19.4,17,1.0).lip(1.3,2.2).flat(1.8); t.done(); u=Tw(k,14.5,(15,3),36); u.body(13.6,18,.8).lip(1.1,1.7).step(12.6).body(12,14,.9).lip(1,1.6).step(8.4).body(8,5,.2,3).lip(.6,1).dome(3.2); u.done(); t.band(2.6,.8); u.band(2.6,.8)
    portal(k,t.fr(-90,0),6,9.2,cloth='ochre',hood=True); portal(k,u.fr(-80,0),5,8.4); t.slits(-140,9,6); t.slits(-48,9,4); t.slits(170,9,6); t.slits(100,9,7); u.slits(-30,9,4); u.slits(60,9,5); u.slitrow(27,4,6,a0=-90); u.ports(38.2,10,.6); s=t.roof
    [k.beam('timber',(x,y,s),(x,y,s+8.5),.45,.45,.06) for x,y in((-24,-9),(-9,-13),(-5,3),(-22,7))]; sail(k,[V((-24,-9,s+8.5)),V((-9,-13,s+8.5)),V((-5,3,s+8.5)),V((-22,7,s+8.5))],'cloth',1.2); catcher(k,-22,10.5,s-.2,4.2,11,20); return wob(k)
def ringwall_g(): return ringwall(4)   # outer rail 4 short at both ends: landing of the wall stairs
def ringwall_e(): return ringwall(4,(1,))   # opening at one end only: where a wall spur branches off
def ringwall(cut=0,ends=(-1,1)):
    """53 long clay gallery wall with two arched passages; its top is a walkway, so rooftops connect"""
    k=Kit('ringwall' if not cut else 'ringwall_g' if len(ends)>1 else 'ringwall_e'); L=53.6; h=19; w=6.6; T=TILE['adobe']; ar=[(-13.4,7.2,14),(13.4,7.2,14)]
    def b(x):
        for c,r,H in ar:
            if abs(x-c)<r-1e-6: return H-r*.85+.85*math.sqrt(r*r-(x-c)**2)
        return -1.5
    xs=sorted({-L/2,L/2,0,*[c+r*math.cos(pi*i/10)*(1 if i not in(0,10) else 1) for c,r,H in ar for i in range(11)],*[c+s*(r-1e-3) for c,r,H in ar for s in(-1,1)],*[c+s*(r+5) for c,r,H in ar for s in(-1,1) if abs(c+s*(r+5))<L/2],*([e*(L/2-cut) for e in ends] if cut else [])})
    top=[(w,h-2),(w+.7,h-1.7),(w+.9,h-.4),(w+.9,h+2),(w+.3,h+2.8),(w-.7,h+2.8),(w-1.2,h+2.2),(w-1.2,h)]
    for a,c in zip(xs,xs[1:]):
        m=(a+c)/2; A,C=b(a+1e-4),b(c-1e-4)
        for s in(-1,1):
            Q=lambda x,z:V((x,s*(w+.03*(h-max(z,0))),z)); zs=[0,.33,.66,1]
            for z0,z1 in zip(zs,zs[1:]): fq(k,'adobe',[Q(a,A+(h-2-A)*z0),Q(c,C+(h-2-C)*z0),Q(c,C+(h-2-C)*z1),Q(a,A+(h-2-A)*z1)],(0,s,0),[.6 if A<0 and z0==0 else 1,.6 if C<0 and z0==0 else 1,.75 if z1==1 else 1,.75 if z1==1 else 1])
            tp=[(w,h-2),(w+.7,h-1.7),(w+.9,h-.4),(w+.9,h),(w-1.2,h)] if cut and s>0 and abs(m)>L/2-cut and (1 if m>0 else -1) in ends else top
            for (y0,z0),(y1,z1) in zip(tp,tp[1:]): fq(k,'adobe',[V((a,s*y0,z0)),V((c,s*y0,z0)),V((c,s*y1,z1)),V((a,s*y1,z1))],(0,s*(z1-z0),-(y1-y0)) if (y1-y0) or (z1-z0) else (0,0,1),.95 if z0<h+2 else 1)
        fq(k,'adobe',[(a,-w+1.2,h),(c,-w+1.2,h),(c,w-1.2,h),(a,w-1.2,h)],(0,0,1),.92)
        if A>0 or C>0: fq(k,'adobe',[(a,-w-.6,A),(c,-w-.6,C),(c,w+.6,C),(a,w+.6,A)],(0,0,-1),.5)
    for c,r,H in ar:
        for s in(-1,1): z=H-r*.85; [fq(k,'adobe',[(c+s*r,-w-.6,q0),(c+s*r,w+.6,q0),(c+s*r,w+.6,q1),(c+s*r,-w-.6,q1)],(-s,0,0),.6) for q0,q1 in((-1.5,z*.5),(z*.5,z+.13))]
        for s in(-1,1):   # raised clay ring round each arch
            for i in range(12): a0,a1=pi*i/12,pi*(i+1)/12; P=lambda q,o,e:V((c+q*math.cos(e),s*(w+.35+o),H-r*.85+q*.85*math.sin(e))); fq(k,'adobe',[P(r,.3,a0),P(r+1.1,.3,a0),P(r+1.1,.3,a1),P(r,.3,a1)],(0,s,0)); fq(k,'adobe',[P(r+1.1,.3,a0),P(r+1.1,-.4,a0),P(r+1.1,-.4,a1),P(r+1.1,.3,a1)],(math.cos(a0),0,math.sin(a0)),.8)
    if cut:
        for e in ends: X=e*(L/2-cut); R=[(w+.9,h),(w+.9,h+2),(w+.3,h+2.8),(w-.7,h+2.8),(w-1.2,h+2.2),(w-1.2,h)]; fq(k,'adobe',[(X,R[0][0],R[0][1]),(X,R[1][0],R[1][1]),(X,R[4][0],R[4][1]),(X,R[5][0],R[5][1])],(e,0,0),.8); fq(k,'adobe',[(X,R[1][0],R[1][1]),(X,R[2][0],R[2][1]),(X,R[3][0],R[3][1]),(X,R[4][0],R[4][1])],(e,0,0),.9)
    for x in(-22,-4.6,4.6,22): [slitf(k,Fr((x,s*(w+.25),12.4),(0,s,0)),3,1.0,1.7,.6) for s in(-1,1)]
    k.bx=[(0,0,h-1.6,L,2*w,3.2,0)]+[(0,s*(w+.2),h+1.4,L,1.6,2.8,0) for s in(-1,1)]+[(x,0,8,q,2*w,18,0) for x,q in((-23.7,6.2),(0,12.4),(23.7,6.2))]+[(c+s*6.2,0,15.2,3.4,2*w,5,0) for c in(-13.4,13.4) for s in(-1,1)]; return wob(k,.25)
def wallpost():
    """drum where wall pieces meet; flat top level with the walkway"""
    k=Kit('wallpost'); t=Tw(k,8.6,(0,0),32); t.p=[(9.8,-1.5),(9.7,1.2),(9.1,2.2)]; t.body(8.5,16.0,.3); t.add(8.6,19.0); t.add(0,19.05,.92); t.done(); t.band(2.8,.8); return wob(k,.2)
def wallstair():
    """straight outside stair up to the walkway, 28 long, climbs towards -X"""
    k=Kit('wallstair'); n=24; L=30; h=19
    for i in range(n): x=L/2-L*(i+.5)/n; z=h*(i+1)/n; k.box('adobe',(x,0,z/2-.8),(L/n+.02,6.4,z+1.6),bev=0,skip='zX' if i else 'z',col=U(.88,1))
    for s in(-1,1):
        P=[V((L/2+1,s*3.5,1.6)),V((-L/2,s*3.5,h+2.4))]; k.beam('adobe',P[0],P[1],1.1,1.6,.3)
    k.bx=[('w',0,0,h/2-.0,L,6.6,h)]; return k
def dial(k,f,r,o,mat='horn',n=20):
    """flat round face with an even texture"""
    P=lambda i:f(r*math.cos(2*pi*i/n/2),o,r*math.sin(2*pi*i/n/2)); [fq(k,mat,[f(0,o,0),P(i),P(i+1),P(i+2)],f.n) for i in range(0,2*n,2)]; [fq(k,mat,[P(i),P(i+1),P(i+1)-f.n*.8,P(i)-f.n*.8],P(i)-f(0,o,0),.8) for i in range(2*n)]
def hall():
    """the leader's hall: three swelling clay drums, an open gallery, a crown of wind blades; walk-in ground hall"""
    k=Kit('hall'); t=Tw(k,46,(0,0),64); t.body(44.6,20,1.6,6).lip(2.2,3.4).step(40.5).body(36,40,6.5,10).lip(1.8,2.8).step(32).colon(27,8,28,34.5,3.2,1.1).step(27).body(25,14,1.8,5).lip(1.6,2.4).step(17).body(16,8,.4,3).lip(1.1,1.8).dome(7,7)
    t.shell([(-101.5,-78.5)],14.5,40,19); t.band(3.2,1.2,.3); t.slitrow(9.5,6,8,a0=-60,w=1.5,h=2.8); t.slitrow(33.5,6,10,a0=-90,w=1.5,h=2.6); [t.slits(-90+30*q,46.5,6,w=1.4,h=2.4) for q in range(1,12)]; t.slitrow(56.5,7,6,a0=-90,w=1.3,h=2.0); t.ports(62.5,30,1.0,6); t.slitrow(85.5,5,8,a0=-90,w=1.4,h=2.6); torons(k,t,65.0,34,L=2.8,r=.42)
    k.beam('timber',(0,0,t.z-1),(0,0,t.z+13),.9,.9,.1); [k.ring('bronze',[(.2,t.z+q),(r,t.z+q+r*.7),(.2,t.z+q+r*1.4)],14,(0,0),1,[.7,1,1]) for q,r in((1,2.0),(4.6,1.4),(7.4,.9))]
    for a,R0,H in((-28,15,46),(152,17,54),(66,13,38)):   # side towers grown into the main drum
        b=math.radians(a); u=Tw(k,R0,(43*math.cos(b),43*math.sin(b)),36); u.body(R0-1,H*.55,1.2,6).lip(1.1,1.8).step(R0-3).body(R0-3.6,H*.45,.8,5).colon(R0-6.4,4.6,12,R0-1.6,2.2); u.flat(1.4); u.done(); u.band(2.8,.9); u.slits(a,10,5); u.slits(a+52,10,4); u.slits(a-52,10,4); u.slitrow(H*.35,3,5,a0=a); u.slitrow(H*.78,3,5,a0=a)
    # porch: thick arch, slab roof on four clay columns, banners, steps
    F=Fr((0,-46.2,0),(0,-1,0)); portal(k,F,13,13.2,2.6,3.2,False,light=False); k.ring('adobe',[(16.2,18.4),(17.4,18.8),(17.4,21.0),(16.2,21.6),(0,21.7)],40,(0,-48),None,[.6,.8,1,1,.95]); k.ring('adobe',[(0,18.35),(16.2,18.4)],40,(0,-48),None,[.4,.6])
    for x,y in((-13.4,-54.5),(13.4,-54.5),(-7.2,-61),(7.2,-61)): k.ring('adobe',[(2.5,-1),(2.4,1.6),(1.7,2.4),(1.75,9),(1.5,16.6),(2.5,18.2),(2.5,18.5)],18,(x,y),None,[.6,.9,.9,1,.9,.8,.6]); k.ring('trim',[(1.7,3),(2.0,3.05),(2.0,3.9),(1.7,3.95)],18,(x,y),None); k.cyl.append((x,y,1.9,-1,18.4))
    k.cyl.append((0,-48,17,18.4,21.6)); [flagcloth(k,t.fr(-90+s*18,39.5),6.5,13,'cloth') for s in(-1,1)]; [lamp(k,Fr((x_,-56.15,11.5),(0,-1,0)),.5) for x_ in(-13.4,13.4)]
    for i in range(3): k.ring('adobe',[(21-i*1.6,-1),(21-i*1.6,.25+i*.0),(0,.26+i*.0)],40,(0,-48),None,[.6,.95,.95]) if i==0 else None
    f=t.fr(-90,49); k.disc('trim',f(0,.6,0),f.n,8.2,1.4,40,.9); dial(k,f,7.3,1.75)   # round sign, the Sand mark goes on it
    halli(); return wob(k,.55,.03)
def halli():
    """ground hall: ring of clay columns, sunken map of sand in the middle, leader's seat at the back"""
    I=Kit('hallin'); n=12
    for i in range(n):
        a=2*pi*(i+.5)/n; x,y=29*math.cos(a),29*math.sin(a); I.ring('adobe',[(2.3,0),(2.2,1.4),(1.5,2.2),(1.5,12),(2.4,16),(3.4,19)],16,(x,y),None,[.6,.9,.9,.8,.6,.4]); I.ring('trim',[(1.5,2.6),(1.8,2.65),(1.8,3.5),(1.5,3.55)],16,(x,y),None); b=2*pi*(i+1.5)/n; I.beam('timber',(x,y,17.4),(29*math.cos(b),29*math.sin(b),17.4),1.1,1.3,.12,.6); I.beam('timber',(x,y,18.0),(0,0,18.4),.9,1.0,.1,.5)
        if i%2==0: q=V((25.8*math.cos(a),25.8*math.sin(a),0)); f=Fr(q+UPZ*9.5,(-math.cos(a),-math.sin(a),0)); lamp(I,Fr(V((x,y,9.5))+f.n*1.5,f.n))
    I.ring('trim',[(12.4,.2),(12.4,1.7),(11.2,1.8),(11.0,1.0)],48,(0,0),None,[.7,1,1,.6]); I.ring('dune',[(11.1,1.0),(6,1.25),(3,1.0),(0,1.5)],40,(0,0),4,[.85,1,.95,1])
    for x,y,r,h in((3.5,2.8,2.4,1.5),(-4.6,-1.6,3,1.9),(-1.5,5.6,1.8,1.1),(5.2,-4.2,2,1.0)): I.ring('dune',[(r,.95),(r*.55,.95+h*.6),(0,.95+h)],14,(x,y),1)
    I.box('adobe',(0,31.5,.9),(22,9,1.8),bev=.3); I.box('adobe',(0,33,2.2),(15,6,1.2),bev=.3); I.box('timber',(0,29.8,3.4),(9,2.6,.35),bev=.08); [I.box('timber',(s*3.9,29.8,2.6),(.5,2.2,1.6),bev=.05) for s in(-1,1)]; I.box('trim',(0,34.4,5.6),(4.2,.9,6.2),bev=.2); I.box('ochre',(0,33.2,3.3),(3.8,2.6,.8),bev=.25); [flagcloth(I,Fr((x,38.2,16),(0,-1,0)),4.6,12,m) for x,m in((-9,'cloth'),(0,'ochre'),(9,'cloth'))]
    I.ring('cloth',[(0,.3),(0,.3)],3) if False else I.box('cloth',(0,-24,.32),(9,26,.14)); [I.box('ochre',(s*4.7,-24,.34),(.5,26,.14)) for s in(-1,1)]
    A0,A1=math.radians(-76.5),math.radians(256.5); W=lambda a,r=39.7:Fr(V((r*math.cos(math.radians(a)),r*math.sin(math.radians(a)),0)),(-math.cos(math.radians(a)),-math.sin(math.radians(a)),0))
    I.ring('trim',[(39.3,.2),(39.3,4.4),(39.0,4.5),(39.0,5.0),(40.1,5.05)],56,(0,0),round(2*pi*39.3/TILE['trim']),[.6,.9,1,1,1],A1,A0); I.ring('adobe',[(39.1,.2),(39.1,1.0),(39.6,1.05)],56,(0,0),round(2*pi*39.3/TILE['adobe']),[.6,.95,1],A1,A0)
    
    for r0,r1,n in((13.4,18.4,22),(18.5,23.7,28),(24.4,30.0,34),(30.1,36.3,40)):   # fired tiles, laid in rings
        for i in range(n):
            b0,b1=2*pi*(i+.5*(n%4==2))/n+.05/r1,2*pi*(i+1+.5*(n%4==2))/n-.05/r1; P=lambda r,b:V((r*math.cos(b),r*math.sin(b),.275)); fq(I,'clayo' if random.random()<.12 else 'clayr',[P(r0,b0),P(r1,b0),P(r1,b1),P(r0,b1)],(0,0,1),U(.72,1.0))
    [I.ring('trim',[(r+.35,.24),(r+.3,.31),(r-.3,.31),(r-.35,.24)],56,(0,0),None,.0 or [.7,.9,.9,.7]) for r in(36.6,24.0,13.2)]
    for a in(18,52,128,162,198,342):   # scroll racks let into the wall
        F=W(a,38.9); [I.box('timber',F(s*4.6,.5,5.2),(.45,1.9,10.0),F.R,.06) for s in(-1,1)]; [I.box('timber',F(0,.5,z),(9.2,1.9,.26),F.R,.04) for z in(1.3,3.5,5.7,7.9,10.1)]; I.box('trim',F(0,.5,10.5),(10.2,2.3,.5),F.R,.1); I.box('timber',F(0,-.35,5.2),(9.2,.15,9.6),F.R,0,.45)
        for z in(1.43,3.63,5.83,8.03):
            x=-4.0
            while x<3.9:
                q=U(0,1)
                if q<.62: n=random.choice((2,3)); [I.tube(random.choice(('linen','horn','linen','ochre')),[F(x+.32*j,-.1,z+.17),F(x+.32*j,1.15,z+.17)],.16,6,U(.75,1),True,1) for j in range(n)]; I.tube('linen',[F(x+.16,-.1,z+.45),F(x+.16,1.1,z+.45)],.16,6,U(.8,1),True,1); x+=.32*n+.35
                elif q<.82: I.box(random.choice(('trim','cloth')),F(x+.6,.45,z+.42),(1.1,1.2,.8),F.R,.08,U(.8,1)); x+=1.6
                else: r_=.42; c=F(x+.5,.5,0); I.ring('clayo',[(.25,z),(r_,z+.35),(r_*.9,z+.75),(.2,z+1.0),(.28,z+1.15),(0,z+1.15)],9,(c.x,c.y),1,[.7,1,1,.8,1,.6]); x+=1.3
    for a in(35,70,110,145,180,215,325,0):   # tall jars and standing lamps between them
        c=W(a,36.6)(0,0,0); s=U(1.0,1.35); m='clayr' if a%2 else 'clayo'; I.ring(m,[(.7*s,.2),(1.3*s,1.6*s),(1.35*s,2.4*s),(.9*s,3.5*s),(.5*s,3.9*s),(.72*s,4.3*s),(.45*s,4.3*s),(.4*s,3.7*s),(0,3.5*s)],14,(c.x,c.y),1,[.5,.95,1,1,.8,1,.8,.4,.3])
    for a in(90-54,90+54,200,340): f=W(a,39.6); f.p=f.p+UPZ*16.4; flagcloth(I,f,3.6,8.5,'cloth' if a in(200,340) else 'ochre')
    # ring lamp over the sand map
    I.tube('timber',[V((7.5*math.cos(2*pi*i/24),7.5*math.sin(2*pi*i/24),12.6)) for i in range(25)],.34,8,1,False,8); [I.beam('iron',(7.5*math.cos(b),7.5*math.sin(b),12.7),(1.0*math.cos(b),1.0*math.sin(b),18.2),.12,.12,0) for b in[pi/4+pi/2*i for i in range(4)]]; I.ring('timber',[(0,17.3),(1.3,17.4),(1.3,18.4)],12,(0,0),1,.0 or [.6,.8,.8])
    for i in range(8): b=2*pi*i/8; c=(7.5*math.cos(b),7.5*math.sin(b)); I.beam('iron',(*c,12.5),(*c,11.8),.07,.07,0); I.ring('paper',[(.3,10.2),(.55,10.5),(.62,11.0),(.52,11.5),(.3,11.8)],10,c,1,[.85,1,1,1,.9]); [I.ring('timber',[(0,z),(.36,z),(.36,z+.12),(0,z+.13)],8,c,1,[.6]*4) for z in(10.1,11.75)]
    # low tables with cushions, letters and cups
    for x,y,r in((21,-9,70),(-21,-9,-70),(20,9,110),(-20,9,-110)):
        F=Fr(V((x,y,.27)),(math.cos(math.radians(r-90)) ,math.sin(math.radians(r-90)),0)); I.box('timber',F(0,0,1.75),(6.2,2.8,.3),F.R,.08); [I.box('timber',F(s*2.6,q*1.0,.85),(.35,.35,1.6),F.R,.04) for s in(-1,1) for q in(-1,1)]
        for s in(-1,1): [I.box(random.choice(('cloth','ochre')),F(u,s*2.7,.3),(1.9,1.8,.55),F.R,.22) for u in(-1.6,1.6)]
        I.box('linen',F(-1.2,.2,1.93),(1.5,1.1,.05),F.R,0,.95); I.tube('linen',[F(.6,-.4,2.05),F(1.9,-.2,2.05)],.14,6,1,True,1); c=F(2.4,.6,0); I.ring('clayr',[(.2,2.17),(.28,2.55),(.2,2.52),(0,2.3)],8,(c.x,c.y),1)
    # the map of sand: walls, houses and pennants
    for x,y,s in((0,0,1.0),(1.5,.9,.6),(-1.2,1.0,.5),(.6,-1.6,.55),(-1.7,-.8,.6),(2.4,-.9,.45)): I.ring('adobe',[(.55*s,.9),(.5*s,1.9+.5*s),(.3*s,2.3+.7*s),(0,2.45+.8*s)],10,(x,y),1,[.8,1,1,1])
    for x,y,m in((6.8,2.2,'cloth'),(-6.6,4.0,'ochre'),(2.0,-7.0,'cloth'),(-3.4,-6.6,'ochre'),(7.6,-3.6,'linen')): I.tube('timber',[(x,y,.95),(x,y,3.0)],.06,5); [I.poly(m,q,[(0,0)]*3,.95) for q in([V((x,y,3.0)),V((x,y,2.3)),V((x+1.0,y,2.65))],[V((x,y,3.0)),V((x+1.0,y,2.65)),V((x,y,2.3))])]
    # dais: steps, side screens
    [I.box('clayr',(0,26.2-1.0*i,.55-.24*i),(16+2*i,1.4,.5),bev=.08) for i in range(2)]; [I.box('trim',(s*8.6,33.4,4.6),(4.4,.3,5.6),(0,0,-s*28),.06) for s in(-1,1)]; [I.box('linen',(s*8.6-s*.09,33.4-.18,4.7),(3.6,.12,4.6),(0,0,-s*28),0,.95) for s in(-1,1)]
    IN['hall']=I
# ---- land
def rock(name,sd,rx,ry,h,seg=52,steps=2,lean=0):
    """sandstone mass: ridged buttresses with deep clefts, set-back ledges, sand banked at the foot, broken crest"""
    k=Kit(name); T=TILE['strata']; r_=random.Random(sd); beds=[]; z=-12
    while z<h: t=r_.uniform(7,19); beds.append((z,min(h,z+t),r_.uniform(-1,1))); z+=t
    led=sorted(h*(q+r_.uniform(-.06,.06)) for q in([.42,.74][:steps] if steps>1 else [.6][:steps])); R=(rx+ry)/2; am=min(1,R/50)
    def bed(z): b=next((b for b in beds if b[0]<=z<=b[1]),beds[-1]); u=(z-b[0])/max(.1,b[1]-b[0]); return b[2]*1.5+1.3*math.sin(pi*min(1,max(0,u)))
    zs=sorted({q for b in beds for q in(b[0]+.02,b[0]+(b[1]-b[0])*.55,b[1]-.7)}|{q+e for q in led for e in(-.3,.3)}|{4.0}); zs=[q for i,q in enumerate(zs) if i==0 or q-zs[i-1]>.35]
    def P(i,z):
        a=2*pi*(i%seg)/seg; c,s=math.cos(a),math.sin(a); e=(abs(c)**2.7+abs(s)**2.7)**(-1/2.7); t=max(0,z)/h
        big=1-abs(NZ.noise(V((c*1.9+sd*3.1,s*1.9,z*.004))))*2.6; mid=1-abs(NZ.noise(V((c*4.6+sd,s*4.6+9,z*.009))))*2.4; fine=NZ.noise(V((c*13,s*13+sd,z*.03)))
        inset=sum((5.5+4.5*NZ.noise(V((c*2.3+q,s*2.3,sd))))*am for q in led if z>q); foot=max(0,1-max(0,z+4)/(h*.16+8))**2*13*am
        o=(big*9+mid*4.5+fine*1.6-9)*am+bed(z)*am-inset+foot-5*t*am; crest=(NZ.noise(V((c*1.7+sd*2,s*1.7,1.5)))*.10+NZ.noise(V((c*5,s*5,sd)))*.05)*h*t**4
        return V((c*(rx*e+o)+lean*t,s*(ry*e+o),z+crest+NZ.noise(V((c*3,s*3,sd+z*.03)))*1.5))
    G=[[P(i,z) for z in zs] for i in range(seg)]; ct=[[0]*len(zs) for _ in range(seg)]; ax=V((0,0,0))
    for i in range(seg):
        for j in range(len(zs)): d=lambda q:math.hypot(q.x,q.y); ct[i][j]=max(.58,min(1.08,.98+(d(G[i][j])-(d(G[i-2][j])+d(G[(i+2)%seg][j]))/2)*.05-(.10 if j and zs[j]-zs[j-1]<1 else 0)))
    for i in range(seg):
        u0,u1=[2*pi*q/seg*R/T for q in(i,i+1)]; I=(i+1)%seg
        for j in range(len(zs)-1):
            q=[G[i][j],G[I][j],G[I][j+1],G[i][j+1]]; n=(q[1]-q[0]).cross(q[3]-q[0]); fl=n.length>1e-6 and n.normalized().z>.72; m='dune' if fl or q[0].z<1.5 else 'strata'; tt=18 if m=='dune' else T
            k.poly(m,q,[(p.x/18,p.y/18) for p in q] if m=='dune' else [(u0,q[0].z/T),(u1,q[1].z/T),(u1,q[2].z/T),(u0,q[3].z/T)],[ct[i][j],ct[I][j],ct[I][j+1],ct[i][j+1]] if m=='strata' else 1)
    top=[G[i][-1] for i in range(seg)]; m=sum(top,V())/seg+UPZ*2; mid=[p.lerp(m,.45)+UPZ*(1.5+2*NZ.noise(p*.05)) for p in top]
    for i in range(seg):
        I=(i+1)%seg
        for q in([top[i],top[I],mid[I],mid[i]],[mid[i],mid[I],m]): k.poly('dune',q,[(p.x/18,p.y/18) for p in q],1)
    k.cyl=[]; k.bx=[(lean*.4,0,h/2-4,rx*1.78,ry*1.78,h,0)]; return k
def rockarch():
    """natural arch that spans the narrow way in"""
    k=Kit('rockarch'); T=TILE['strata']; n=26; seg=18; pts=[]
    for i in range(n+1): a=pi*i/n; pts.append((V((-44*math.cos(a),4*math.sin(a*2),-10+88*abs(math.sin(a))**.72)),12-4.5*math.sin(a)))
    R=[]
    for i,(p,r) in enumerate(pts): t=(pts[min(n,i+1)][0]-pts[max(0,i-1)][0]).normalized(); y=V((0,1,0)); x=y.cross(t).normalized(); R.append([p+(x*math.cos(b)*1.0+y*math.sin(b)*1.25)*r*(1+.16*NZ.noise(V((p.x*.05+math.cos(b)*1.4,p.z*.05,math.sin(b)*1.4)))+.05*math.sin(p.z*.9+x.z*math.cos(b)*r*.9)) for b in[2*pi*j/seg for j in range(seg)]])
    for i in range(n):
        for j in range(seg): q=[R[i][j],R[i][(j+1)%seg],R[i+1][(j+1)%seg],R[i+1][j]]; k.poly('strata',q,[((p.x*.3+p.y)/T,p.z/T) for p in q],[.92 if p.z>4 else .7 for p in q])
    k.cyl=[]; k.bx=[(s*43,0,26,22,28,74,0) for s in(-1,1)]; return k
def boul(name,sd,r):
    k=boulder(name,sd,r); k.m['strata']=k.m.pop('stone'); k.cyl=[(0,0,r*.8,-1,r*1.0)]; k.bx=[]; return k
def blade(k,p,d,w,L,droop,mat='leafa',seg=4,col=1.0):
    """folded solid leaf blade"""
    d=V(d).normalized(); s=d.cross(UPZ).normalized(); prev=None
    for i in range(seg+1):
        t=i/seg; c=V(p)+d*L*t+UPZ*(-droop*t*t*L); q=w*(math.sin(pi*min(.98,.12+t*.88))**.8)/2; cur=(c-s*q-UPZ*q*.45,c,c+s*q-UPZ*q*.45)
        if prev:
            for a,b in((0,1),(1,2)): f=[prev[a],prev[b],cur[b],cur[a]]; f=f if (f[1]-f[0]).cross(f[3]-f[0]).z>0 else f[::-1]; k.poly(mat,f,[(0,0)]*4,col*(.82+.18*t)*(1 if a else .9)); k.poly(mat,f[::-1],[(0,0)]*4,col*.6)
        prev=cur
def palm(name='palm',H=24,lean=5,n=15):
    """leaning trunk with old leaf bases; broad fronds, each side a folded, notched sheet of leaflets"""
    k=Kit(name); pts=[V((lean*(i/8)**1.7,0,-1+H*i/8)) for i in range(9)]; k.tube('bark',pts,[1.25,1.0,.85,.8,.76,.74,.72,.78,.95],9,[.6,.9]+[1]*7); top=pts[-1]
    for i in range(14): z=1+i*(H-2)/14; t=(z+1)/H; x=lean*t**1.7; k.ring('bark',[(.80-.1*t,z),(1.10-.18*t,z+.6),(.80-.1*t,z+.75)],8,(x,0),1,[.7,1,.6])
    for i in range(n):
        a=2.399*i+.3; q_=i/(n-1); e=.95-1.25*q_; D=V((math.cos(a),math.sin(a),0)); sd=D.cross(UPZ).normalized(); L=U(11.5,13.5)*(1-.1*q_); m=12
        rib=[top+UPZ*.7+D*L*(j/m)*(1-.10*(j/m))+UPZ*(L*e*(j/m)-L*(.62+.2*(1-q_))*(j/m)**2) for j in range(m+1)]; k.tube('leafb',rib,[.22*(1-.85*j/m)+.02 for j in range(m+1)],4,1.05,False,1); tone=.74+.34*(1-q_)
        for j in range(m):
            w0=4.6*math.sin(pi*min(.97,.16+.80*j/m))**.8; b=rib[j]; c=rib[j+1]
            for s_ in(-1,1): d=(sd*s_+D*.85-UPZ*(.42+.25*j/m)).normalized(); tip=b.lerp(c,.6)+d*w0; f=[b,c,tip+(c-b)*.22,tip-(c-b)*.30]; f=f if (f[1]-f[0]).cross(f[3]-f[0]).z>0 else [f[0],f[3],f[2],f[1]]; mt='leafa' if i%3 else 'leafb'; cl=[tone*.8 if (v-b).length<1e-4 or (v-c).length<1e-4 else tone*1.12 for v in f]; k.poly(mt,f,[(0,0)]*4,cl); k.poly(mt,f[::-1],[(0,0)]*4,[x*.62 for x in cl[::-1]])
    for i in range(7): a=2*pi*i/7; k.ring('fruit_b',[(0,top.z-1.7),(.42,top.z-1.4),(.45,top.z-1.0),(0,top.z-.6)],7,(top.x+1.0*math.cos(a),1.0*math.sin(a)),1)
    k.cyl=[(0,0,1.1,-1,H*.45),(lean*.5,0,1.0,H*.45,H)]; k.bx=[]; return k
def puff(k,c,rx,rz,n=60,w=1.9,L=2.9):
    """soft leaf cushion: rounded body with overlapping leaf tongues lying down its sides, light on top, deep below"""
    c=V(c); mats_=('leafa','leafb'); sh=lambda z:.58+.5*max(0,min(1,(z+rz*.7)/(rz*1.7)))
    pf=[(rx*.62*math.sin(pi*i/6)**.8 if 0<i<6 else 0,c.z-rz*.62*math.cos(pi*i/6)) for i in range(7)]; k.ring('leafa',pf,12,(c.x,c.y),1,[sh(z-c.z)*.42 for _,z in pf])
    for i in range(n):
        t=(i+.5)/n; ph=math.acos(1-1.62*t); a=2.399*i+U(-.15,.15); N=V((math.sin(ph)*math.cos(a),math.sin(ph)*math.sin(a),math.cos(ph))); p=c+V((N.x*rx*.86,N.y*rx*.86,N.z*rz*.86)); dn=V((math.cos(a)*math.cos(ph),math.sin(a)*math.cos(ph),-math.sin(ph))); d=(dn+N*.42).normalized(); sd=N.cross(d).normalized(); m=mats_[i%5==0]; prev=None; l=L*U(.8,1.15); ww=w*U(.85,1.15)
        for q in range(5):
            u=q/4; o=p+d*l*u-N*(.9*u*u); hw=ww/2*(.62,1.0,.98,.66,.12)[q]; cur=(o-sd*hw-N*.18*hw,o+N*.10,o+sd*hw-N*.18*hw)
            if prev:
                for x,y in((0,1),(1,2)): f=[prev[x],prev[y],cur[y],cur[x]]; f=f if (f[1]-f[0]).cross(f[3]-f[0]).dot(N)>0 else f[::-1]; cc=[sh(v.z-c.z)*(.86+.2*u) for v in f]; k.poly(m,f,[(0,0)]*4,cc); None
            prev=cur
def drytree():
    """umbrella thorn: bent trunk, flat cushions of leaves at three heights"""
    k=Kit('drytree'); p=[V((0,0,-1)),V((.6,.2,4)),V((2.2,.4,9)),V((2.0,0,14)),V((3.0,-.4,18))]; k.tube('bark',p,[2.0,1.5,1.25,1.05,.7],10,[.6,1,1,1,1])
    for a,z,l,u,r in((.4,2,11,8,6.2),(2.5,2,12,6.5,6.8),(4.3,3,9.5,6,6.0),(5.5,3,7,8.5,5.2),(1.4,4,3.5,5.5,6.4)):
        b=p[z]; e=b+V((math.cos(a)*l,math.sin(a)*l,u)); limb(k,b,e,.75,.3,.12,7,5); puff(k,e+UPZ*1.0,r,2.7,120,1.0,1.7)
    k.cyl=[(1,0,1.4,-1,15)]; k.bx=[]; return k
def bush():
    k=Kit('bush'); puff(k,(0,0,1.5),2.9,2.4,84,1.15,1.7); puff(k,(2.6,.9,1.0),1.9,1.7,56,.95,1.4); k.cyl=[]; k.bx=[]; return k
def scrub():
    k=Kit('scrub')
    for i in range(22): a=2.4*i; r=U(.1,1.2); blade(k,(r*math.cos(a),r*math.sin(a),-.1),(math.cos(a)*.7,math.sin(a)*.7,U(.6,1.5)),.42,U(2,3.8),.45,('leafb','leafc')[i%2],3,U(.8,1.05))
    k.cyl=[]; k.bx=[]; return k
def agave():
    k=Kit('agave')
    for i in range(20): a=2.399*i; e=.25+1.3*i/20; blade(k,(.3*math.cos(a),.3*math.sin(a),.1),(math.cos(a),math.sin(a),e),1.15,3.6-1.2*i/20,.18,'leafa' if i%2 else 'leafc',4,.8+.25*i/20)
    k.cyl=[]; k.bx=[]; return k
def jars():
    k=Kit('jars'); PR=((0,-.2),(.55,-.2),(.88,.35),(1.11,.9),(1.21,1.5),(1.16,2.0),(.99,2.45),(.74,2.8),(.54,3.05),(.5,3.2),(.66,3.36),(.7,3.45),(.57,3.5),(.43,3.3),(0,2.9)); [k.ring(m,[(r*s,q*s if q>0 else q) for r,q in PR],22,(x,y),1,[.4,.55,.8,.95,1,1,.98,.92,.82,.85,.95,1,.9,.4,.25]) for x,y,s,m in((0,0,1.25,'adobe'),(2.7,.5,1.0,'clayr'),(1.2,-2.2,.8,'adobe'),(-2.1,-1.0,.7,'clayo'))]; k.cyl=[(0,0,1.5,-1,4),(2.7,.5,1.2,-1,3.3)]; k.bx=[]; return k
def shade():
    """street shade: cloth on four leaning poles"""
    k=Kit('shade'); P=[V((-9,-6,10)),V((9,-6,11.4)),V((9,6,10.2)),V((-9,6,11.8))]; [k.beam('timber',(p.x*1.05,p.y*1.08,-1),p+UPZ*.4,.5,.5,.06) for p in P]; sail(k,P,'ochre',1.5,8); k.cyl=[(p.x,p.y,.4,-1,10) for p in P]; k.bx=[]; return k
def lines():
    """long cloth strip that hangs between two roofs, 40 long"""
    k=Kit('lines'); P=[V((-20,-4.5,0)),V((20,-4.5,0)),V((20,4.5,0)),V((-20,4.5,0))]; sail(k,P,'ochre',3.4,12); [k.tube('rope',[(-23,y,.6),(-20,y,0)]+[(-20+40*i/12,y,-3.4*0-.0) for i in range(1,12)]+[(20,y,0),(23,y,.6)],.1,5,1,False,1) for y in(-4.5,4.5)]; k.cyl=[]; k.bx=[]; return k
def lampost():
    k=Kit('lampost'); k.ring('adobe',[(1.3,-.6),(1.2,1.6),(.8,2.1),(0,2.15)],12,(0,0),1,[.6,.9,1,1]); k.beam('timber',(0,0,1.8),(0,0,11.5),.55,.55,.08); k.beam('timber',(-.6,0,10.8),(3.0,0,10.8),.35,.35,.05); k.beam('timber',(0,0,8.8),(1.8,0,10.7),.25,.25,.03); lamp(k,Fr((2.6,.9,10.3),(0,-1,0)),.3); k.cyl=[(0,0,.9,-1,11)]; k.bx=[]; return k
def basin():
    """village well: round clay basin with a wind-lifted bucket"""
    k=Kit('basin'); k.ring('adobe',[(7.4,-1),(7.2,2.4),(7.4,2.9),(6.9,3.2),(6.2,3.2),(5.8,2.7),(5.8,1.4)],36,(0,0),None,[.6,.95,1,1,1,.8,.4]); k.ring('pane',[(5.85,1.6),(0,1.6)],36,(0,0),1); [k.beam('timber',(s*6.6,0,2),(s*5.4,0,12),.6,.6,.08) for s in(-1,1)]; k.beam('timber',(-6.4,0,11.8),(6.4,0,11.8),.6,.7,.08); k.tube('rope',[(0,0,11.6),(0,0,4.6)],.1,5); k.ring('timber',[(0,3.4),(.7,3.4),(.95,4.8),(.8,4.8),(.6,3.7)],12,(0,0),1); k.cyl=[(0,0,7.2,-1,3)]; k.bx=[]; return k
SAND=dict(sshop=sshop,sshopin=lambda:IN['sshop'],twin=twin,ringwall=ringwall,ringwall_g=ringwall_g,ringwall_e=ringwall_e,wallpost=wallpost,wallstair=wallstair,hall=hall,hallin=lambda:IN['hall'],rock_a=lambda:rock('rock_a',3,92,44,176),rock_b=lambda:rock('rock_b',8,74,40,136),rock_c=lambda:rock('rock_c',12,44,38,92,40,1),spire=lambda:rock('spire',21,14,12,64,24,1,3),rockarch=rockarch,rock_s=lambda:boul('rock_s',5,5),palm=palm,palm_b=lambda:palm('palm_b',17,-4,11),drytree=drytree,scrub=scrub,bush=bush,agave=agave,jars=jars,shade=shade,lines=lines,lampost=lampost,basin=basin,drum_big=drum_big,jar=jar,tower_a=tower_a,tower_b=tower_b,terrace=terrace); ALL.update(SAND)
CK={}
def split(k,M,cap=17000):
    """Roblox takes at most 20k triangles per mesh: cut long material lists into <mat>2, <mat>3"""
    for m,L in list(k.m.items()):
        if sum(len(p[0])-2 for p in L)<=cap: continue
        parts=[[]]; t=0
        for p in L:
            if t>cap: parts.append([]); t=0
            parts[-1].append(p); t+=len(p[0])-2
        for i,q in enumerate(parts):
            n=m if i==0 else m+str(i+1); k.m[n]=q; M[n]=M[m]; TILE[n]=TILE[m]
# ================= output
def mats():
    M=mats3(); M.setdefault('horn',M['plaster'].copy())
    for m,c in(('leafa',(.16,.25,.07)),('leafb',(.25,.32,.09)),('leafc',(.36,.36,.14))): k=bpy.data.materials.new('M_'+m); k.use_nodes=True; k.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1); M[m]=k; TILE[m]=8
    for m in('adobe','strata','dune','linen','ochre'):
        k=bpy.data.materials.new('M_'+m); k.use_nodes=True; nt=k.node_tree; bs=nt.nodes['Principled BSDF']; M[m]=k
        def tx(f,cs): n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(f'{S_}/tex/{m}_{f}.png' if m in('adobe','strata','dune') else f'{S_}/../leaf/hd/linen_{f}.png',check_existing=True); n.image.colorspace_settings.name=cs; return n
        nt.links.new(tx('color','sRGB').outputs[0],bs.inputs['Base Color']); nt.links.new(tx('roughness','Non-Color').outputs[0],bs.inputs['Roughness']); nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tx('normal','Non-Color').outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],bs.inputs['Normal'])
    for c in('clayr','clayo'): M[c]=M['adobe'].copy()
    return M
COL=dict(clayr=(.56,.29,.2),clayo=(.8,.48,.26),adobe=(1.0,.80,.52),strata=(.98,.76,.56),trim=(.42,.19,.14),timber=(.5,.35,.25),tile=(.66,.36,.25),stone=(.86,.74,.58),ochre=(.80,.36,.10),linen=(.95,.88,.72),plaster=(.95,.88,.74),horn=(.95,.9,.78))
LAST={}
def run():
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats(); names=list(SAND) if a[-1]=='all' else a[-1].split(','); used=set(); R={}
    for n in names:
        random.seed(sum(map(ord,n))); k=cut(SAND[n]()); (k.name.startswith(('rock','spire','scree','mesa','span')) or seat(k,LAST.get(n[:-2]) if n.endswith('in') else None)); LAST[n]=k; c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); CK[n]=(getattr(k,'cyl',[]),getattr(k,'bx',[])); split(k,M); R[n]=k.build(M,c,24 if n in('rockarch','rock_s') else 38)
    for n in names: t=tris(R[n]); print('TRI',n,sum(t.values()),{q.split('__')[1]:v for q,v in t.items()}); used|={q.split('__')[1] for q in t}
    print('MATS',sorted(used))
    if a[0]=='export':
        P={}
        for n in names:
            for o in R[n]: v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; P[o.name]=[round(x,4) for x in(c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
        json.dump(P,open(f'{S_}/pos_{a[1]}.json','w')); json.dump({n:dict(cyl=[[round(x,2) for x in c] for c in CK[n][0]],bx=[[x if isinstance(x,str) else round(x,2) for x in c] for c in CK[n][1]]) for n in names},open(f'{S_}/col_{a[1]}.json','w')); export([o for n in names for o in R[n]],f'{S_}/{a[1]}.glb',False); return
    tint(M,{m:c for m,c in COL.items() if M[m].node_tree.nodes['Principled BSDF'].inputs['Base Color'].links})
    X=0; W=[]
    for n in names:
        lo=min((o.matrix_world@V(b)).x for o in R[n] for b in o.bound_box); hi=max((o.matrix_world@V(b)).x for o in R[n] for b in o.bound_box); X+=-lo+(5 if W else 0)
        for o in R[n]: o.location=(X,0,0)
        W.append(X); X+=hi
    k=Kit('floor'); k.quad('dune',[(-200,-200,0),(X+200,-200,0),(X+200,200,0),(-200,200,0)]); k.build(M); m=X/2-W[0]
    preview(f'{S_}/chk_{a[1]}.jpg',(m-X*.12,-X*.92-20,float(a[2]) if len(a)>3 else 34),(m,0,float(a[3]) if len(a)>4 else 24),30,(1700,900)); preview(f'{S_}/chk_{a[1]}_near.jpg',*(lambda c:((W[0]+c[0],c[1],c[2]),(W[0]+c[3],c[4],c[5])))([float(q) for q in os.environ.get('CAM','-12,-52,7,4,-15,11').split(',')]),26,(1300,850))
if __name__=='__main__': run()
