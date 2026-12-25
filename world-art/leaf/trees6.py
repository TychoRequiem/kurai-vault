"""Trees 6 (2026-12-22, owner's picture of a floating crown): every crown clump joined to a branch, trunks run up into the crown, no sawn-off ends, leaves sit on their clump.
Same trees, same random numbers as leaves4/forest; only the joints are new.  heavy.ps1 blender trees6.py <log> prev|export [names]"""
import sys,os
D6=os.path.dirname(os.path.abspath(__file__)); src=open(D6+'/leaves4.py',encoding='utf-8-sig').read(); __file__=D6+'/leaves4.py'
def rep(a,b):
    global src
    assert src.count(a)==1,(src.count(a),a); src=src.replace(a,b)
rep("c=V(c); T=int(","c=V(c); f0=len(k.__dict__.get('fol',[])); T=int(")
rep("    NL=max(6,","    BV=body(k,f0,c); NL=max(6,")
rep("p,N,cr=at(e); d=V(","p,N,cr=at(e); p=sit(BV,c,p,N); d=V(")
from mathutils.bvhtree import BVHTree
def body(k,f0,c):
    vs=[];fs=[]
    for pts,*_ in k.fol[f0:]: fs.append(tuple(range(len(vs),len(vs)+len(pts)))); vs+=[tuple(p) for p in pts]
    b=BVHTree.FromPolygons(vs,fs); z=[v[2] for v in vs]; k.__dict__.setdefault('pads',[]).append(dict(c=c,bv=b,lo=min(z),hi=max(z),f0=f0,nb=len(fs),r=max(((v[0]-c.x)**2+(v[1]-c.y)**2)**.5 for v in vs))); return b
def sit(b,c,p,N):
    d=(p-c); L=d.length
    if L<1e-4: return p
    h=b.ray_cast(c,d/L)
    return h[0]+N*.03 if h[0] is not None else p
i=src.index("want=[x for x in a if x in FN]"); exec(src[:i])
RT=Kit.tube
def tube(s,mat,pts,rad,seg=10,col=1.0,caps=True,urep=None):
    P=[V(p) for p in pts]; R=list(rad) if isinstance(rad,(list,tuple)) else [rad]*len(P); s.__dict__.setdefault('tb',[]).append((mat,P,R,seg)); return RT(s,mat,pts,rad,seg,col,caps,urep)
Kit.tube=tube
def inside(P,x):
    if not (P['lo']-.01<=x.z<=P['hi']+.01): return False
    n=0; o=V(x); d=V((.123,.217,.968)).normalized()
    for _ in range(12):
        h=P['bv'].ray_cast(o,d)
        if h[0] is None: break
        n+=1; o=h[0]+d*1e-3
    return n%2==1
def samples(P,step=.25):
    o=[]
    for a,b in zip(P,P[1:]):
        m=max(1,int((b-a).length/step)); o+=[a.lerp(b,i/m) for i in range(m)]
    return o+[P[-1]]
def pen(k,pd):
    best=0
    for mat,P,R,seg in k.tb:
        if min((x-pd['c']).length for x in P)>pd['r']+14: continue
        best=max(best,sum(inside(pd,x) for x in samples(P))*.25)
    return best
def ends(k):
    """tube ends whose flat cap can be seen outside every clump"""
    o=[]
    for mat,P,R,seg in k.tb:
        e=P[-1]
        if e.z<4 or R[-1]<.16 or any(Q_ is not P and (Q_[0]-e).length<R[-1]*1.2 and S_[0]>=R[-1]*.98 for _m,Q_,S_,_s in k.tb): continue
        d=(P[-1]-P[-2]).normalized(); x=(V((0,0,1)) if abs(d.z)<.8 else V((1,0,0))).cross(d).normalized(); y=d.cross(x)
        ring=[e]+[e+(x*math.cos(j)+y*math.sin(j))*R[-1] for j in(0,1.05,2.1,3.14,4.2,5.25)]
        if any(not any(inside(p,q) for p in k.pads) for q in ring): o.append((P,R,mat,d))
    return o
def rising(k,s,e,r0,r1,n=6,bow=.10):
    L=(e-s).length; P=[s.lerp(e,i/n)+V((0,0,-L*bow*math.sin(math.pi*i/n))) for i in range(n+1)]; k.tube('bark',P,[r0+(r1-r0)*(i/n)**.8 for i in range(n+1)],6,1)
def join(k,n):
    rep=[]; before=[round(pen(k,p),2) for p in k.pads]; e0=len(ends(k)); trunks=[t for t in k.tb if t[0]=='bark' and len(t[1])==10 and t[2][-1]>.5]
    if n=='giant_d': pad(k,trunks[0][1][-1]+V((0,0,9)),17,16,8.5,26,14,tone=1.0)
    for mat,P,R,seg in trunks:
        e=P[-1]; d=(P[-1]-P[-2]).normalized(); up=[p for p in k.pads if p['hi']>e.z+1 and (p['c'].xy-e.xy).length<p['r']*.8]
        if not up: print('NO TOP',n); continue
        pd=min(up,key=lambda p:(p['c'].xy-e.xy).length+abs(p['c'].z-e.z)*.5); c=pd['c']; H=pd['hi']-pd['lo']; t=V((c.x*.7+e.x*.3,c.y*.7+e.y*.3,max(pd['lo']+H*.55,e.z+H*.3))); r=R[-1]
        t.z=min(t.z,pd['hi']-1.2); s=e-d*.7; q=[s,e+d*.25]+[(e+d*.25).lerp(t,f) for f in(.3,.55,.8,1)]; k.tube('bark',q,[r*1.05,r*1.02,r*.80,r*.55,r*.32,.12],seg,1)
        for j in range(3):
            a=j*2.094+.5; b=q[2].lerp(q[3],j*.35); u=V((math.cos(a),math.sin(a),0)); f=b+u*pd['r']*.45+V((0,0,H*.30)); f.z=min(f.z,pd['lo']+H*.62); rising(k,b,f,r*.42,.10)
    for i,pd in enumerate(k.pads):
        if pen(k,pd)>=2.0: continue
        c=pd['c']; H=pd['hi']-pd['lo']; best=None
        for mat,P,R,seg in k.tb:
            for x in samples(P,1.0):
                if x.z<3: continue
                w=(x-c).length+max(0,x.z-pd['lo'])*1.5
                if best is None or w<best[0]: j=min(range(len(P)),key=lambda m:(P[m]-x).length); best=(w,x,R[j])
        _,s,r=best; h=(c-s); h.z=0; h=h.normalized() if h.length>.1 else V((.7,.7,0)); w=min(r*.72,max(.22,pd['r']*.055))
        for q in(.35,.55,.72):
            e=V((c.x,c.y,pd['lo']+H*.55))+h*pd['r']*q; mid=V((c.x,c.y,pd['lo']+H*.42))-h*pd['r']*.25
            if sum(inside(pd,x) for x in samples([s,mid,e]))*.25>=2.6: break
        g=[s,s.lerp(mid,.5)+V((0,0,-.05*(mid-s).length)),mid,mid.lerp(e,.5)+V((0,0,H*.04)),e]; k.tube('bark',g,[w,w*.85,w*.65,w*.4,.07],6,1)
    for P,R,mat,d in ends(k):   # taper every end that is still in sight
        e=P[-1]; r=R[-1]; near=min(k.pads,key=lambda p:(p['c']-e).length); g=(near['c']-e); g=g.normalized() if .3<g.length<near['r']+3 else d; g=(d+g*.6).normalized(); L=max(1.2,r*4); k.tube(mat,[e-d*r*.4,e+d*r*.1,e+g*L*.55,e+g*L],[r*1.03,r*1.02,r*.55,.06],7,1)
    after=[round(pen(k,p),2) for p in k.pads]; lf=bad=0
    for ps in(0,1):
     lf=bad=0
     for pd in k.pads:
        f=pd['f0']+pd['nb']; nxt=min([p['f0'] for p in k.pads if p['f0']>pd['f0']]+[len(k.fol)])
        for x in range(f,nxt-3,4):
            pts=[q for t in k.fol[x:x+4] for q in t[0]]; lf+=1; z=[(0,None) if inside(pd,q) else (lambda n_:(n_[3] or 0,(n_[0]-q)))(pd['bv'].find_nearest(q)) for q in pts]; m=min(z,key=lambda y:y[0])
            if m[0]>.05:
                bad+=1
                if ps==0: mv=m[1]+m[1].normalized()*.15; k.fol[x:x+4]=[([p+mv for p in t[0]],)+tuple(t[1:]) for t in k.fol[x:x+4]]
    print('JOIN',n,'clumps',len(k.pads),'under 2 before',sum(x<2 for x in before),'after',sum(x<2 for x in after),'min',min(after),'caps in sight',e0,'->',len(ends(k)),'leaves',lf,'loose',bad)
a=sys.argv[sys.argv.index('--')+1:]
want=[x for x in a if x in FN] or ['tree_a','tree_b','tree_c','giant_a','giant_b','giant_c','giant_d','jumper','jumper_b','jumper_c']; Rs={}; pos={}
for n in want:
    random.seed(sum(map(ord,n))); Q.seed(sum(map(ord,n))+11); c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); KIND=n; k=FN[n](); join(k,n); strands(k); lf=make_leaf(k,FM); c.objects.link(lf); Rs[n]=k.build(M,c,75)+[lf]
    if n.startswith(('giant','jumper')):
        f=lambda z: 6.5*(lambda t:t*t*(3-2*t))(min(1,max(0,z/7.5)))
        for o in Rs[n]:
            for v in o.data.vertices: v.co.z+=f(v.co.z)
    print('TRI',n,{o.name.split('__')[1]:sum(len(p.vertices)-2 for p in o.data.polygons) for o in Rs[n]})
    for o in Rs[n]:
        v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; q=[(l+h)/2 for l,h in zip(lo,hi)]; pos[o.name]=[round(x,4) for x in(q[0],q[2],-q[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
print('POS',json.dumps(pos)); json.dump(pos,open(D6+'/pos_trees6.json','w'))
if 'export' in a:
    tx.image=bpy.data.images.load(D_+'/tex/puff_over.png'); nt.links.new(tx.outputs[0],bs.inputs['Base Color']); export([o for n in want for o in Rs[n] if n!='x'],D6+'/trees6.glb',False)
else:
    x=0; xs={}
    for n in want: w=max(pos[o.name][3] for o in Rs[n]); x+=w/2; xs[n]=x; [setattr(o,'location',(x,0,0)) for o in Rs[n]]; x+=w/2+4
    h=max(pos[o.name][1]+pos[o.name][4]/2 for n in want for o in Rs[n]); t='_'.join(want[:2]); d=max(x*.95,h*1.5)
    preview(D_+f'/chk_t6_{t}_side.jpg',(x/2-d*.2,-d,h*.45),(x/2,0,h*.5),32); preview(D_+f'/chk_t6_{t}_under.jpg',(xs[want[0]]+20,-60,20),(xs[want[0]]+10,0,h*.72),22)