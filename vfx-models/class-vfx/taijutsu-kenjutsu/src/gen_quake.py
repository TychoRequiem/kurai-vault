"""Sculta models for Quake: ground broken into real plates, hole, radial cracks, rocks, dust shells, crown."""
import math, json, os, random
import numpy as np
from scipy.spatial import Voronoi
from gen_common import *
rnd=random.Random(21); R=[(0.0,1),(.62,6),(1.22,10),(1.95,14),(2.75,17),(3.6,20),(4.6,20)]
seeds=[]; keep=[]
for r,n in R:
    for i in range(n):
        a=2*math.pi*(i+rnd.uniform(-.27,.27)+r*.37)/n; q=r*rnd.uniform(.90,1.10)
        seeds.append((q*math.cos(a),q*math.sin(a))); keep.append(r<3)
V=Voronoi(np.array(seeds)); cache={}
def edge(i,j):
    """jagged shared edge i->j, identical for both neighbours"""
    a,b=min(i,j),max(i,j)
    if (a,b) not in cache:
        A,B=V.vertices[a],V.vertices[b]; L=np.linalg.norm(B-A); n=max(1,int(L/.28)); N=np.array([-(B-A)[1],(B-A)[0]])/max(L,1e-6); r=random.Random(a*977+b)
        cache[(a,b)]=[tuple(A+(B-A)*(k+r.uniform(-.2,.2))/n+N*r.uniform(-.055,.055)*min(1,L)) for k in range(1,n)]
    m=cache[(a,b)]; return m if i<j else m[::-1]
def area(P): return .5*sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))
plates=[]; ecount={}
for s,k in enumerate(keep):
    if not k: continue
    reg=V.regions[V.point_region[s]]; P0=[tuple(V.vertices[i]) for i in reg]
    if area(P0)<0: reg=reg[::-1]
    P=[]
    for a,b in zip(reg,reg[1:]+reg[:1]):
        P.append(tuple(V.vertices[a])); P+=edge(a,b); ecount[(a,b)]=1
    plates.append((seeds[s],P))
# outer outline = directed edges whose reverse is unused
nxt={a:b for (a,b) in ecount if (b,a) not in ecount}; st=next(iter(nxt)); out=[]; c=st
while True:
    out.append(tuple(V.vertices[c])); out+=edge(c,nxt[c]); c=nxt[c]
    if c==st: break
src=[]; info=[]
for i,((sx,sy),P) in enumerate(plates):
    cx=sum(p[0] for p in P)/len(P); cy=sum(p[1] for p in P)/len(P); r0=math.hypot(cx,cy); th=rnd.uniform(.26,.42)*(1.25 if 1<r0<2.4 else .9)
    def lay(z,k,j): return f"({f(z)},{pts([(cx+(x-cx)*k*rnd.uniform(1-j,1+j),cy+(y-cy)*k*rnd.uniform(1-j,1+j)) for x,y in P])})"
    src.append(f"plate{i} = loft([{lay(-th,.45,.10)},{lay(-th*.62,.76,.07)},{lay(-th*.25,.93,.03)},(0,{pts(P)})]) | flat()")
    info.append(dict(c=[cx,cy],r=r0,th=th))
sq=[(-80,-80),(80,-80),(80,80),(-80,80)]
src.append(f"qground = extrude2d({pts(sq)},-.7,0,holes=[{pts(out[::-1])}]) | flat()")
src.append("pit = cyl(3.9,.05,segs=48,at=(0,0,-.62))")
# radial cracks running out over the unbroken ground
def crack(a,r0,r1,w,seed,wob=.10):
    q=random.Random(seed); n=int((r1-r0)/.24)+2; C=[]; aa=a
    for i in range(n):
        r=r0+(r1-r0)*i/(n-1); aa+=q.uniform(-wob,wob)*(.9/r**.5); C.append((r*math.cos(aa),r*math.sin(aa)))
    L=[];Rr=[]
    for i,(x,y) in enumerate(C):
        x0,y0=C[max(i-1,0)]; x1,y1=C[min(i+1,n-1)]; d=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/d,(x1-x0)/d; ww=w*(1-i/(n-1))**.8*q.uniform(.55,1.25)+.004
        L.append((x+nx*ww,y+ny*ww)); Rr.append((x-nx*ww,y-ny*ww))
    return Rr+L[::-1],C
k=0
for i in range(13):
    a=2*math.pi*(i+rnd.uniform(-.25,.25))/13; r0=2.75; r1=rnd.uniform(3.9,5.2); r1=min(r1,4.35) if math.sin(a)>.25 else r1; w0=rnd.uniform(.055,.10); P,C=crack(a,r0,r1,w0,i*7+3); H,_=crack(a,r0,r1,w0*.40,i*7+3)
    src.append(f"crk{k} = extrude2d({pts(P)},.003,.007) | flat()"); src.append(f"hot{k} = extrude2d({pts(H)},.008,.011) | flat()"); k+=1
    for b in range(rnd.choice([1,1,2])):
        j=rnd.randint(1,max(2,len(C)//2)); x,y=C[j]; aa=math.atan2(y,x)+rnd.choice([-1,1])*rnd.uniform(.12,.20); rr=math.hypot(x,y)
        # branch is a crack in its own frame, moved onto the parent
        q=random.Random(k*31); n=5; ln=rnd.uniform(.5,1.1); dirn=math.atan2(y,x)+rnd.choice([-1,1])*rnd.uniform(.5,.9); pr=[];pl=[];hr=[];hl=[];w=.045;px,py=x,y
        for m in range(n):
            t=m/(n-1); ww=w*(1-t)**.8+.003; d=dirn+q.uniform(-.35,.35)
            if m: px+=math.cos(d)*ln/(n-1); py+=math.sin(d)*ln/(n-1)
            hr.append((px+math.sin(dirn)*ww*.4,py-math.cos(dirn)*ww*.4)); hl.append((px-math.sin(dirn)*ww*.4,py+math.cos(dirn)*ww*.4)); pr.append((px+math.sin(dirn)*ww,py-math.cos(dirn)*ww)); pl.append((px-math.sin(dirn)*ww,py+math.cos(dirn)*ww))
        src.append(f"crk{k} = extrude2d({pts(pr+pl[::-1])},.003,.0065) | flat()"); src.append(f"hot{k} = extrude2d({pts(hr+hl[::-1])},.008,.0105) | flat()"); k+=1
# rocks: chipped, irregular
for i in range(7):
    s=f"rock{i} = icosphere(.5,subdiv=1) | scale({f(rnd.uniform(1.,1.5))},{f(rnd.uniform(.75,1.05))},{f(rnd.uniform(.55,.85))})"
    for c in range(5):
        a=2*math.pi*(c+rnd.uniform(0,.7))/5; e=rnd.uniform(-.7,.9); q=rnd.uniform(.72,.86)
        s+=f" | cut(box(2,2,2,rot=({f(rnd.uniform(-25,25))},{f(math.degrees(-e))},{f(math.degrees(a))})),at=({f((q*.55+1)*math.cos(a)*math.cos(e))},{f((q*.5+1)*math.sin(a)*math.cos(e))},{f((q*.35+1)*math.sin(e))}))"
    src.append(s+" | flat()")
# crown spike: curved tapered blade, base at origin, rising +Z, leaning +X, unit height
rows=[]
for i in range(15):
    t=i/14; w=.17*(1-t)**.9*(.55+.45*min(1,t*4))+.002; x=.42*t**1.8
    rows.append([(x+.03,-w,t),(x-.05*(1-t),0,t),(x+.03,w,t)])
GR={}; GR["spike"]=rows
# dust shells: crescent bands with a rolled lip, unit radius
def shell(a0,a1,r0,h,curl=.10,n=110,m=10):
    o=[]
    for i in range(n):
        t=i/(n-1); a=math.radians(a0+(a1-a0)*t); k=max(math.sin(math.pi*t),.004)**.55; row=[]
        for j in range(m):
            v=j/(m-1); r=1-(1-r0)*k*(1-v)+curl*k*math.sin(math.pi*v)*0; z=.004+h*k*(v**1.7); row.append((r*math.cos(a),r*math.sin(a),z))
        o.append(row)
    return o
GR["sh0"]=shell(-20,320,.45,.17); GR["sh1"]=shell(140,470,.62,.24); GR["sh2"]=shell(60,300,.80,.10); GR["sh3"]=shell(250,520,.84,.13); GR["sh4"]=shell(10,215,.90,.05); GR["thinr"]=shell(-10,349,.955,.02)
for a,b in GR.items(): src.append(f"{a} = {sheet(b,.003)}")
build("quake","\n".join(src),view="iso",smooth=30)
json.dump(dict(info=info,grid={a:[[list(map(float,p)) for p in r] for r in b] for a,b in GR.items()},ncrk=k),open(os.path.join(M,"quake.json"),"w")); print(len(plates),"plates",k,"cracks")


