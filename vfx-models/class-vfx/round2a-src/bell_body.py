"""Taijutsu: Bell Body. You stand still and take the blow; your body answers as a bronze bell, a breath later."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c2b import *
BRZ=(.50,.25,.085); BRZ_D=(.30,.14,.045); STONEC=(.40,.36,.30)
RISE,HIT,DONG,DONG2,CRACK,END=.30,.50,1.10,1.44,1.84,2.8; X0=-.62; H=2.28
PROF=[(0,1.06),(.035,1.075),(.09,1.0),(.2,.90),(.42,.83),(.64,.79),(.78,.75),(.87,.66),(.94,.49),(.985,.25),(1,.10)]
def prof(q):
    q=cl(q)
    for a,b in zip(PROF[:-1],PROF[1:]):
        if q<=b[0]: x=(q-a[0])/(b[0]-a[0]); return lerp(a[1],b[1],x)
    return PROF[-1][1]
def tube(g,pts,r,n=8):
    pts=[Vector(p) for p in pts]; V=[];F=[]; m=len(pts)
    for i,p in enumerate(pts):
        d=(pts[min(m-1,i+1)]-pts[max(0,i-1)]).normalized(); a=Vector((0,1,0)); b=d.cross(a).normalized(); a=b.cross(d); rr=r(i/(m-1)) if callable(r) else r; V+=[p+(a*math.cos(TAU*k/n)+b*math.sin(TAU*k/n))*rr for k in range(n)]
    for i in range(m-1):
        for k in range(n): j=(k+1)%n; F+=[(i*n+k,i*n+j,i*n+n+j),(i*n+k,i*n+n+j,i*n+n+k)]
    c=len(V); V+=[pts[0],pts[-1]]; F+=[(c,(k+1)%n,k) for k in range(n)]+[(c+1,(m-1)*n+k,(m-1)*n+(k+1)%n) for k in range(n)]; return g.add(V,F,[(.3,.02)]*len(V))
def uvb(th,q):
    """sheet: u 0 at -x .. 1 at +x, the same on both halves"""
    u=(th%TAU)/PI; return ((1-u) if u<=1 else (u-1)),q
RW=[0,.40,.80,1.]; NC=(5,4,1)
def zr(k,th): return RW[k]+(.055*math.sin(th*3+k*2)+.035*math.sin(th*7+k) if 0<k<3 else 0)
def tk(r,k,b): n=NC[r]; j=random.Random(r*31+(k%n)*7+3); a=[j.uniform(-.13,.13) for _ in range(5)]; i=min(3,int(b*4)); f=b*4-i; return TAU*k/n+.5*r+lerp(a[i],a[i+1],f)*(1.2 if n>1 else 0)
def shard(r,k,n=6,th_=.075):
    """piece of the bell wall with thickness"""
    g=Geo("solid"); O=[];I=[];UO=[]; m=n if r<2 else 16
    for i in range(n+1):
        b=i/n; O.append([]);I.append([]);UO.append([])
        for j in range(m+1):
            th=lerp(tk(r,k,b),tk(r,k+1,b) if NC[r]>1 else tk(r,k,b)+TAU,j/m); q=lerp(zr(r,th),zr(r+1,th),b); R=prof(q); O[-1].append((R*math.cos(th),R*math.sin(th),q*H)); I[-1].append(((R-th_)*math.cos(th),(R-th_)*math.sin(th),q*H-(.03 if q>.95 else 0))); u,v=uvb(th,cl(q,.01,.99)); UO[-1].append((u,v))
    a,b_,c=grid(O,UO); g.add(a,b_,c); a,b_,c=grid(I,[[(u*.2+.4,.52+.05*v) for u,v in q] for q in UO]); g.add(a,[f[::-1] for f in b_],c)
    ring=[(0,j) for j in range(m+1)]+[(i,m) for i in range(1,n+1)]+[(n,j) for j in range(m-1,-1,-1)]+[(i,0) for i in range(n-1,0,-1)]
    for (a,b),(c_,d) in zip(ring,ring[1:]+ring[:1]):
        if (Vector(O[a][b])-Vector(O[c_][d])).length<1e-4: continue
        g.add([O[a][b],I[a][b],I[c_][d],O[c_][d]],[(0,1,2),(0,2,3)],[(.05,.94),(.05,.92),(.08,.92),(.08,.94)])
    return g
def meshes():
    M={}
    for nm,s in(("front",-1),("back",1)):
        P=[];Q=[]
        for a in range(17): q=(a/16)**.92; r=prof(q); P.append([(-r*math.cos(PI*i/20),s*r*math.sin(PI*i/20),q*H) for i in range(21)]); Q.append([(.004+.992*i/20,.004+.992*q) for i in range(21)])
        M["bell_"+nm]=Geo().add(*grid(P,Q)); M["glow_"+nm]=Geo(cells=(2,2)).add(*grid(P,Q))
    g=Geo("solid",smooth=50); tube(g,[(.20*math.cos(a),0,.05+.22*math.sin(a)) for a in [PI*k/10 for k in range(11)]],lambda q:.045+.022*math.sin(PI*q)); tube(g,[(0,0,-.02),(0,0,.05),(0,0,.08)],.13); M["crown"]=g
    for r in range(3):
        for k in range(NC[r]): M["shard%d"%(sum(NC[:r])+k+1)]=shard(r,k)
    for w in range(3):      # loose grit between the paving stones, in three rings
        g=Geo("solid"); r=random.Random(60+w); n=(15,19,22)[w]
        for i in range(n):
            a=TAU*(i+r.uniform(-.35,.35))/n; R=(1.38,1.98,2.62)[w]+r.uniform(-.16,.16); s=r.uniform(.022,.052)*(1.15-.12*w); m=5; cx,cy=R*math.cos(a),R*math.sin(a); extrude([(cx+s*r.uniform(.7,1.2)*math.cos(TAU*q/m),cy+s*r.uniform(.7,1.2)*math.sin(TAU*q/m)) for q in range(m)],0,s*1.3,s*.3,s*.2,g=g,uvs=.9,seed=i)
        M["grit%d"%(w+1)]=g
    P=[];Q=[]      # one veil of trembling air
    for k in range(9): q=k/8; r=lerp(1.10,.82,q); P.append([(r*math.cos(TAU*i/36),r*math.sin(TAU*i/36),q*2.1) for i in range(37)]); Q.append([(2*i/36,q) for i in range(37)])
    M["veil"]=Geo().add(*grid(P,Q)); return M
def swing(t):
    if t<HIT: return 0
    if t<DONG: x=t-HIT; return -5.*math.exp(-x*7)*math.sin(x*TAU*3.2)      # knocked once, then dead still
    x=t-DONG; return 5.5*math.exp(-x*3.0)*math.sin(x*TAU*2.7)
def bellM(t):
    sh=.016*math.sin(t*TAU*15)*(1.2*bump(t,DONG,DONG+.5,.25)+.8*bump(t,DONG2,DONG2+.35,.25)); k=1+.055*bump(t,DONG,DONG+.22,.3)-.045*ei(ramp(t,DONG-.12,DONG),2)*(t<DONG)+.03*bump(t,DONG2,DONG2+.16,.3)
    return Matrix.Translation((X0+sh,0,H+.02))@Matrix.Rotation(math.radians(swing(t)),4,"Y")@Matrix.Translation((0,0,-H))@Matrix.Diagonal((k,k,2-k,1))
def shardM(n):
    r=0 if n<5 else 1 if n<9 else 2; k=n-(0,5,9)[r]; rn=random.Random(80+n); th=(tk(r,k,.5)+tk(r,k+1,.5))/2 if r<2 else 0; q=(.20,.60,.9)[r]; R=prof(q); c=Vector((R*math.cos(th),R*math.sin(th),q*H)) if r<2 else Vector((0,0,q*H)); out=Vector((math.cos(th),math.sin(th),0)); ax=Vector((-math.sin(th),math.cos(th),0)); t0=CRACK+(.10,.05,0)[r]+rn.uniform(0,.06); tw=rn.uniform(-25,25)
    def M(t):
        if t<t0: return bellM(t)
        x=t-t0; rest=(.10,.12,.30)[r]; fall=math.sqrt(2*(c.z-rest)/9.5); y=min(x,fall); bnc=.10*math.sin(PI*ramp(x,fall,fall+.20)); d=(.62,.95,0)[r]*(1-math.exp(-x*3.2)); an=(84,96,100)[r]*(ei(ramp(x,0,fall*1.05),1.6)); sink=-.45*ei(ramp(t,END-.45,END-.03),2); off=Vector((-1.0*eo(ramp(x,0,.6),2),.75*eo(ramp(x,0,.6),2),0)) if r==2 else Vector((0,0,0))
        return Matrix.Translation(Vector((X0,0,0))+c+out*d+off+Vector((0,0,-(4.75*y*y)+bnc+sink)))@Matrix.Rotation(math.radians(an),4,ax if r<2 else Vector((-.8,-.6,0)))@Matrix.Rotation(math.radians(tw*ramp(x,0,.4)),4,out if r<2 else Vector((0,0,1)))@Matrix.Translation(-c)
    return M
def build():
    P_=[];E=[]
    for nm in("back","front"):
        # solid, see-through for the moment of the blow, solid again
        aa=[(RISE,0),(RISE+.10,.98),(HIT-.02,.98),(HIT,.30 if nm=="front" else .80),(HIT+.13,.30 if nm=="front" else .80),(HIT+.27,.98,"io"),(CRACK,.98)]
        P_.append(Piece("bell_"+nm,"bell_"+nm,RISE,CRACK,parent=bellM,scale=[(RISE,(1,1,.05)),(RISE+.12,(1,1,1.04),"out"),(RISE+.17,(1,1,1))],color=[(RISE,GOLD),(RISE+.18,BRZ),(DONG-.02,BRZ),(DONG,(.80,.42,.13)),(DONG+.4,BRZ)],a=aa,tex="bell"))
        P_.append(Piece("glow_"+nm,"glow_"+nm,HIT,CRACK+.02,parent=lambda t:bellM(t)@Matrix.Translation((0,0,-.006))@Matrix.Scale(1.006,4),color=[(HIT,GOLD),(HIT+.14,AMB),(DONG-.12,EMBER),(DONG,GOLD),(DONG+.20,AMB),(DONG2-.04,EMBER),(DONG2,GOLD),(DONG2+.2,AMB),(CRACK-.1,EMBER),(CRACK,GOLD)],a=[(HIT,1),(HIT+.20,.55),(HIT+.42,0),(DONG-.14,0),(DONG,1,"in2"),(DONG+.18,.75),(DONG2-.04,.30),(DONG2,.75),(CRACK-.12,.18),(CRACK,1)],cell=lambda t:0 if t<DONG-.15 else 1 if t<CRACK-.10 else 2,tex="glow",grid=(2,2)))
    P_.append(Piece("crown","crown",RISE+.08,CRACK+.30,parent=lambda t:(shardM(9)(t) if t>CRACK else bellM(t))@Matrix.Translation((0,0,H-.03)),scale=[(RISE+.08,(.3,.3,.3)),(RISE+.17,1.,"back"),(CRACK+.20,1.),(CRACK+.30,.2)],color=(.27,.13,.045),tex="bell"))
    for i in range(10): P_.append(Piece("shard%d"%(i+1),"shard%d"%(i+1),CRACK,END,parent=shardM(i),color=[(CRACK,(.60,.29,.085)),(CRACK+.25,(.36,.17,.055)),(END,(.28,.13,.045))],tex="bell"))
    # the tone runs over the paving: grit hops ring after ring
    for w in range(3):
        def hop(t,w=w):
            z=0
            for t0,h in((HIT,.05*(w==0)),(DONG,.34),(DONG2,.20)):
                if not h: continue
                x=t-t0-.055-.085*w; d=.26*math.sqrt(h/.2); z=max(z,4*h*(1-.22*w)*(x/d)*(1-x/d) if 0<x<d else 0); x2=x-d; d2=d*.5; z=max(z,4*h*.2*(x2/d2)*(1-x2/d2) if 0<x2<d2 else 0)
            return (X0,0,.004+z)
        P_.append(Piece("grit%d"%(w+1),"grit%d"%(w+1),RISE,END,pos=hop,rot=lambda t,w=w:(0,0,5*(1+w)*math.sin(ramp(t,DONG,DONG+.8)*PI*.5)),color=STONEC,tex="bell",scale=[(RISE,(1,1,1)),(END-.25,(1,1,1)),(END,(1,1,.05))]))
    P_.append(Piece("veil","veil",DONG,DONG+.42,pos=(X0,0,0),scale=[(DONG,(1.02,1.02,1)),(DONG+.42,(2.05,2.05,1.10),"out")],color=[(DONG,(1.,.86,.62)),(DONG+.4,(.90,.84,.74))],a=[(DONG,.0),(DONG+.06,.50),(DONG+.42,0)],tex="veil"))
    E.append(blow("blow",HIT,(X0+1.0,-.25,1.20),1.05))
    for n,t0,num in(("1",DONG,11),("2",DONG2,6),("3",CRACK+.42,7)): E.append(roll("dust_"+n,t0,num,(X0,0,0),1.05,size=1.7,speed=(3.6,5.2) if n!="3" else (1.0,2.0),seed=int(n)))
    E.append(bits("bits",CRACK,12,(X0,0,1.3),box=(1.5,1.5,1.3),spread=80,speed=(.5,1.8),size=.15,life=(.45,.75),cols=((.95,.50,.15),BRZ_D),acc=(0,0,-9),seed=8)); return P_,E
BRACE=dict(root=(4,0,0),torso=(16,0,0),head=(10,0,0),armL=(-92,0,-52),armR=(-108,0,50),legL=(-26,-10,0),legR=(24,12,0))
BRACE2=dict(BRACE,root=(-4,0,0),torso=(8,0,0),head=(22,0,0))
GIVE=dict(root=(4,0,0),torso=(-6,0,0),head=(-10,0,0),armL=(10,-5,0),armR=(10,5,0),legL=(-20,-12,0),legR=(18,12,0))
WIND=dict(root=(6,0,0),torso=(2,0,-34),head=(-4,0,30),armR=(-60,6,10),armL=(58,-26,0),legR=(-34,4,0),legL=(30,-4,0))
PUNCH=dict(root=(10,0,0),torso=(8,0,30),head=(-10,0,-26),armR=(30,20,0),armL=(-96,0,-26),legR=(-42,4,0),legL=(38,4,0))
STUCK=dict(root=(4,0,0),torso=(2,0,26),head=(4,0,-20),armR=(-34,40,0),armL=(-94,0,-24),legR=(-32,4,0),legL=(32,4,0))
FLY=dict(BACK6,root=(-52,0,10),torso=(14,0,0),armR=(-120,40,0),armL=(-100,-46,0),legR=(-40,10,0),legL=(-14,-10,0))
HERO=[(0,GUARD6),(RISE-.04,BRACE,"out"),(HIT-.01,BRACE),(HIT+.06,BRACE2,"out"),(DONG,BRACE2),(DONG+.1,GIVE,"out"),(2.2,GIVE),(2.5,STAND)]
FOE=[(0,RUN6),(.15,mirror(RUN6)),(.32,WIND,"out"),(HIT-.05,WIND),(HIT,PUNCH,"in2"),(.72,PUNCH),(.90,STUCK),(DONG,STUCK),(DONG+.08,FLY,"out"),(DONG+.36,FLY),(DONG+.54,SIT6,"out"),(END,SIT6)]
if __name__=="__main__":
    R=main("bell_body",build,END,meshes)
    if R:
        s,cam,pl,a=R; hero,foe=cast(); L,lo=lamp(s,"bell",(1.,.52,.16)); lo.location=(X0+.2,-1.3,1.1)
        def update(t,f):
            sx,sz=many(t,(HIT,.030,.16),(DONG,.05,.34),(DONG2,.02,.2)); k=sm(ramp(t,DONG,DONG+.7)); look(cam,(.8+.20*k+sx,-7.2,2.05+sz),(.42+.32*k+sx*.5,0,1.22+sz*.5),34)
            hero.pose(poses(HERO,t),(X0-.05*bump(t,HIT,HIT+.3,.3),0,0),math.radians(68)); x=ramp(t,DONG+.01,DONG+.48)
            fx=lerp(3.8,1.10,sm(ramp(t,0,.36))) if t<HIT else 1.04 if t<DONG else 1.04+2.0*eo(x,1.8); jit=.010*math.sin(t*TAU*17)*bump(t,HIT,HIT+.35,.2)
            foe.pose(poses(FOE,t),(fx+jit,0,.62*4*x*(1-x)*.8),math.radians(-78)); L.energy=140*bump(t,HIT,HIT+.35,.2)+240*bump(t,DONG,DONG+.5,.18)+90*bump(t,DONG2,DONG2+.3,.2); pl.update(t,cam)
        run(s,update,a,FPS)
