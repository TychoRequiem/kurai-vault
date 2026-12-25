"""Old Sand village positions (offset from its hall, old studs) -> new layout at 62 % (the new buildings are about that size). Writes layout.json + layout.png.
World frame: x east, z south, hall at 0,0 facing the east avenue. Entry = [kind, x, z, faceX, faceZ, scale, tint]"""
import math, json, random, os
D=os.path.dirname(os.path.abspath(__file__)); random.seed(7); K=.62
OLD=dict(
 tower_a=[(162,269),(142,415),(-632,16),(313,-361),(-314,323),(-720,435),(299,-222),(501,249)],
 jar=[(268,46),(-83,-202),(299,146),(215,-214),(102,-251),(361,-291),(-642,204)],
 tower_b=[(-503,328),(-463,5),(-188,-454),(-115,324),(493,-270),(239,-167)],
 drum_big=[(-83,264),(-420,319),(87,187),(316,332),(141,-451),(-226,90),(228,377),(178,-146),(360,-108),(460,360),(70,-306)],
 terrace=[(-526,432),(152,-327),(-642,318),(426,-221),(-53,437),(433,121),(-167,445),(393,335),(339,79),(-181,-290)],
 twin=[(37,-191),(240,245),(-201,342),(76,303),(-59,-473),(-368,84)],
 sshop=[(488,122),(368,39),(488,-42),(488,-125),(368,-42),(488,39),(255,-56),(-297,-97),(-188,-142)])
RAD=dict(tower_a=19,jar=22,tower_b=22,drum_big=26.5,terrace=27,twin=34,sshop=19); SC=dict(tower_a=1.18,jar=1.12,tower_b=1.12)
SP=[45,105,255,315]                                      # walkway spokes (deg)
ROCKS=[('rock_c',-196,128,0,1.0),('rock_c',-225,-150,40,.9)]   # rocks standing inside the west half, as before
FIX=[(x,z,60*s) for _,x,z,_,s in ROCKS]+[(-150,-5,46)]    # and the west training yard
def ok_push(x,z,r):
    """vector that moves a circle out of streets, walls and cliffs"""
    dx=dz=0; R=math.hypot(x,z) or 1; ux,uz=x/R,z/R
    if R<114+r: dx+=ux*(114+r-R); dz+=uz*(114+r-R)
    if R>338-r: dx-=ux*(R-338+r); dz-=uz*(R-338+r)
    a,b=240-r,258+r                                       # ring road 240..258
    if a<R<b: t=(a if (R-a<b-R and a-r>=112) else b)-R; dx+=ux*t; dz+=uz*t
    if x>0 and abs(z)<17+r: dz+=(1 if z>=0 else -1)*(17+r-abs(z))
    for s in SP:
        c,q=math.cos(math.radians(s)),math.sin(math.radians(s)); al=x*c+z*q; pr=-x*q+z*c
        if 90<al<285 and abs(pr)<12+r: t=(1 if pr>=0 else -1)*(12+r-abs(pr)); dx+=-q*t; dz+=c*t
    for fx,fz,fr in FIX:
        d=math.hypot(x-fx,z-fz) or 1
        if d<fr+r+3: dx+=(x-fx)/d*(fr+r+3-d); dz+=(z-fz)/d*(fr+r+3-d)
    return dx,dz
def solve():
    P=[[k,x*K,z*K,RAD[k]*(1)] for k,L in OLD.items() for x,z in L]
    for p in P: R=math.hypot(p[1],p[2]); f=min(1,(330-p[3])/R); p[1]*=f; p[2]*=f
    def bad(i): p=P[i]; q=ok_push(*p[1:4]); return math.hypot(*q)+sum(max(0,p[3]+o[3]+3-math.hypot(p[1]-o[1],p[2]-o[2])) for j,o in enumerate(P) if j!=i)
    while True:
        for it in range(1500):
            for i,p in enumerate(P):
                dx,dz=ok_push(*p[1:4]); p[1]+=dx*.5; p[2]+=dz*.5
                for q in P[i+1:]:
                    d=math.hypot(p[1]-q[1],p[2]-q[2]) or .1; m=p[3]+q[3]+4-d
                    if m>0: u,v=(p[1]-q[1])/d,(p[2]-q[2])/d; p[1]+=u*m*.25; p[2]+=v*m*.25; q[1]-=u*m*.25; q[2]-=v*m*.25
        w=max(range(len(P)),key=bad)
        if bad(w)<1.2: return P
        print('drop',P[w][0],round(bad(w),1)); P.pop(w)
if __name__=='__main__':
    P=solve(); B=[]
    for n,(k,x,z,r) in enumerate(P):
        R=math.hypot(x,z)
        if x>0 and abs(z)<17+r+14: f=(x,0)                                   # front onto the avenue
        elif R<240: f=(x*1.4,z*1.4) if R+r>200 else (0,0)                     # onto the ring road, or in to the plaza
        else: f=(0,0)
        B.append([k,round(x,1),round(z,1),round(f[0],1),round(f[1],1),SC.get(k,1),n%3])
    W=[['ringwall',100*math.cos(math.radians(a)),100*math.sin(math.radians(a)),0,0] for a in range(30,360,30)]; q=100/math.cos(math.radians(15))
    W+=[['wallpost',q*math.cos(math.radians(a)),q*math.sin(math.radians(a)),0,0] for a in range(15,375,30)]
    for s in SP:
        c,v=math.cos(math.radians(s)),math.sin(math.radians(s))
        for i in(0,1): R=q+33.8+67.6*i; W.append(['ringwall',R*c,R*v,R*c-v*9,R*v+c*9]); W.append(['wallpost',(R+33.8)*c,(R+33.8)*v,0,0])
    st=[(a,q) for a in(165,195)]
    for a,R0 in st: c,v=math.cos(math.radians(a)),math.sin(math.radians(a)); R=R0+23.2; W.append(['wallstair',R*c,R*v,R*c+v*9,R*v-c*9])   # +X of the stair (its top) points to the hall
    W=[[w[0]]+[round(t,2) for t in w[1:]] for w in W]
    C=[]; n=15
    for i in range(1,n): a=2*math.pi*i/n; k=('rock_a','rock_b')[i%2]; R=(396,388)[i%2]; C.append([k,round(R*math.cos(a),1),round(R*math.sin(a),1),0,0,round(random.uniform(1.0,1.14),2)])
    for i in range(1,12): a=2*math.pi*(i)/12; C.append(['rock_b',round(486*math.cos(a),1),round(486*math.sin(a),1),0,0,round(random.uniform(1.35,1.6),2)])
    for s in(-1,1): C+=[['rock_a',415,s*92,415,0,1.0],['rock_b',560,s*88,560,0,1.0],['rock_a',500,s*185,500,0,1.15]]
    C+=[[k,x,z,x+math.cos(math.radians(a)),z+math.sin(math.radians(a)),s] for k,x,z,a,s in ROCKS]
    C+=[['rockarch',398,0,0,0,.92],['rockarch',596,0,0,0,.98],['spire',700,-95,0,0,1.2],['spire',760,120,0,300,1],['spire',800,-160,0,0,1.5],['rock_c',735,-215,0,0,1],['rock_c',770,245,0,0,1.1]]
    json.dump(dict(B=B,W=W,C=C),open(D+'/layout.json','w')); print(len(B),'buildings',len(W),'walls',len(C),'rocks')
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(1000,800),(222,196,150)); d=ImageDraw.Draw(im); X=lambda x,z:((x+480)*.72,(z+555)*.72); ci=lambda x,z,r,c:d.ellipse([*X(x-r,z-r),*X(x+r,z+r)],outline=c,width=2)
    for r in(107,240,258,338): ci(0,0,r,(160,120,80))
    ci(0,0,47,(120,0,0)); d.rectangle([*X(107,-13),*X(690,13)],outline=(160,120,80))
    for k,x,z,*_ in B: ci(x,z,RAD[k],(40,60,140)); d.text(X(x-14,z-6),k[:7],fill=(0,0,0))
    for w in W: ci(w[1],w[2],8,(140,60,20))
    for c in C: ci(c[1],c[2],dict(rock_a=60,rock_b=48,rock_c=42).get(c[0],14)*c[5],(90,90,90))
    im.save(D+'/layout.png')
