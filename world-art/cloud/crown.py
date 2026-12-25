"""Mist foliage: the leaf method of Leaf (closed body per clump, solid hanging leaves over it, no cut-out cards), own copy with Mist's cold colours.
pad() = one clump, sprig()/climb() = ivy, make_leaf() = one mesh per model. PAL['kind'] picks the colours; 'cone' also gives hanging tiers."""
import math, random, bmesh
from mkit import *
Q = random.Random(5); u_ = Q.uniform; PAL = dict(kind='pine'); COV = .60
# underside -> middle -> top (sRGB 0-255): blue-green, wet, never yellow
RAMP = dict(pine=((22, 50, 30), (52, 94, 48), (120, 158, 78)), cone=((18, 44, 32), (40, 82, 50), (98, 138, 78)), umb=((32, 66, 32), (80, 126, 54), (152, 184, 92)), bush=((28, 58, 30), (70, 112, 50), (140, 170, 84)), cane=((40, 66, 48), (84, 114, 72), (142, 160, 104)))
def green(t,tone=1.0,w=0.0):
    a,b,c=RAMP[PAL['kind']]; t=max(0,min(1,t)); p,q,f=(a,b,t*2) if t<.5 else (b,c,t*2-1)
    return tuple(max(0,min(1,(x+(y-x)*f)/255*tone*m)) for x,y,m in zip(p,q,(1+w,1+w*.4,1-w*.5)))
def face(k,pts,ns,cs,uv=None): k.__dict__.setdefault('fol',[]).append(([V(p) for p in pts],[V(n) for n in ns],cs,uv or [(.5+.02*i,.5) for i in range(len(pts))]))
def hull(dirs):
    bm=bmesh.new(); [bm.verts.new(d) for d in dirs]; bm.verts.ensure_lookup_table(); bm.verts.index_update()
    bmesh.ops.convex_hull(bm,input=bm.verts); r=[[v.index for v in f.verts] for f in bm.faces]; bm.free(); return r
def body(k,f0,c):
    vs=[];fs=[]
    for pts,*_ in k.fol[f0:]: fs.append(tuple(range(len(vs),len(vs)+len(pts)))); vs+=[tuple(p) for p in pts]
    b=BVHTree.FromPolygons(vs,fs); z=[v[2] for v in vs]; k.__dict__.setdefault('pads',[]).append(dict(c=c,bv=b,lo=min(z),hi=max(z),f0=f0,nb=len(fs),r=max(((v[0]-c.x)**2+(v[1]-c.y)**2)**.5 for v in vs))); return b
def sit(b,c,p,N):
    d=(p-c); L=d.length
    if L<1e-4: return p
    h=b.ray_cast(c,d/L)
    return h[0]+N*.03 if h[0] is not None else p
def pad(k,c,rx,ry,rz,n,size,core=True,tone=1.0):
    f0=len(k.__dict__.setdefault('fol',[]))
    c=V(c); T=int((4*int(n*1.55)+(60 if core else 0))*.93); r0=min(rx,ry); cone=PAL['kind']=='cone' and core
    hz=max(rz*1.3,r0*.38) if not core else (max(rz*1.3,r0*.74) if rx>9 else r0*1.45) if cone else max(rz*1.25,r0*.76); under=(.36 if rx>9 else .80) if cone else .38
    nv=max(15,int(T*(.34 if core else .46)/2)+2); m=0 if not core else 4 if rx<8 else 5 if rx<14 else 6 if rx<22 else 8; o=u_(0,6)
    B=[(V((0,0,.05 if core else 0)),.72 if m else 1,.72 if m else 1,.95)]
    for i in range(m): a=o+2*math.pi*i/m+u_(-.2,.2); g=u_(.40,.50); f=1.0-g; B.append((V((math.cos(a)*f,math.sin(a)*f,u_(-.20,.16))),g,g,u_(.56,.74)))
    def hit(e):
        """outside of the joined lumps along e: distance, outward normal, how deep in a crease (0..1)"""
        L=[]
        for b,x,y,z in B:
            q=V((e.x/x,e.y/y,e.z/z)); w=V((b.x/x,b.y/y,b.z/z)); A=q.dot(q); H=q.dot(w); C=w.dot(w)-1; D=H*H-A*C
            if D>0: L.append(((H+math.sqrt(D))/A,b,x,y,z))
        L.sort(key=lambda s:-s[0]); r,b,x,y,z=L[0]; p=e*r-b; N=V((p.x/x**2/rx,p.y/y**2/ry,p.z/z**2/hz)).normalized()
        N=(N+V((0,0,.42 if N.z<.3 else .15))).normalized(); return r,N,(max(0,1-(r-L[1][0])/.16) if len(L)>1 else 0)
    def at(e,q=1.0):
        r,N,cr=hit(e); r*=q; z=e.z*r; g=1-.48*max(0,z)*(1.6-.6*max(0,z)) if cone else 1; z=z if z>0 else z*under; return c+V((e.x*r*rx*g,e.y*r*ry*g,z*hz)),(N+V((0,0,.25)) if cone else N).normalized(),cr
    lift=u_(-.05,.05); w0=u_(-.10,.12); bot=c.z-hz*under; top=c.z+hz
    def shade(p,N,cr): return max(0,min(1,.06+.60*(p.z-bot)/(top-bot)+.26*N.z+lift-.10*cr))
    TS=max(5.0,min(18.0,r0*1.2)) if r0>2.0 else max(1.6,r0*2.2); fa=u_(0,6.28); ou,ov=u_(0,1),u_(0,1); hm=(rx+hz)*.5
    def fuv(ps,N):
        """leaf pattern per face: from above on top, around the puff on the sides (leaves hang down), from below underneath"""
        qs=[p-c for p in ps]
        if abs(N.z)>.74: return [((x.x*math.cos(fa)+x.y*math.sin(fa))/TS+ou,(x.y*math.cos(fa)-x.x*math.sin(fa))/TS+ov) for x in qs]
        am=math.atan2(N.y,N.x); R_=(rx+ry)/2*.86; w_=lambda a_:(a_+math.pi)%(2*math.pi)-math.pi
        return [((am+w_(math.atan2(x.y,x.x)-am))*R_/TS+ou,x.z*1.18/TS+ov) for x in qs]
    P=[]
    for i in range(nv):
        cz=1-2*(i+.5)/nv; r=math.sqrt(1-cz*cz); a=i*2.39996+u_(-.25,.25); e=V((r*math.cos(a),r*math.sin(a),cz)).normalized(); P.append((e,)+at(e,.95))
    for f in hull([p[0] for p in P]):
        q=[P[i] for i in f]; N=(q[1][1]-q[0][1]).cross(q[2][1]-q[0][1])
        if N.dot(sum((s[0] for s in q),V((0,0,0))))<0: q=[q[0],q[2],q[1]]
        face(k,[s[1] for s in q],[s[2] for s in q],[green(shade(*s[1:])*.86-.05-.10*s[3]+u_(-.02,.02),tone,w0) for s in q],fuv([s[1] for s in q],((q[1][1]-q[0][1]).cross(q[2][1]-q[0][1])).normalized()))
    BV=body(k,f0,c); NL=max(6,(T-(2*nv-4))//4); area=2*math.pi*rx*ry*.8+math.pi*(rx+ry)*hz*.7
    L=math.sqrt(area*COV/NL/.40); L=max(min(1.3,r0*.75),min(L,r0*.62,7.5 if core else 2.6)); sw=u_(.25,.6)*(1 if u_(0,1)>.5 else -1)
    for i in range(NL):
        t=(i+.5)/NL; cz=(.95-.75*t/.4 if t<.4 else .18-.62*(t-.4)/.6) if i%(4 if cone else 6) else u_(-.88,-.50); r=math.sqrt(max(0,1-cz*cz)); a=i*2.39996+u_(-.25,.25); e=V((r*math.cos(a),r*math.sin(a),cz))
        p,N,cr=at(e); p=sit(BV,c,p,N); d=V((math.cos(a),math.sin(a),0)) if r>.25 else V((math.cos(o+i),math.sin(o+i),0)); d=d+V((0,0,-.9 if cone else -.55 if cz>-.2 else .1)); d=d-N*d.dot(N); d=d.normalized() if d.length>.05 else V((1,0,0)); s=N.cross(d); th=sw+u_(-.35,.35); d,s=d*math.cos(th)+s*math.sin(th),s*math.cos(th)-d*math.sin(th)
        l=L*u_(.82,1.2); w=l*u_(.27,.34); R=max(2.0,min(r0*.7,hz*1.3)); up=u_(.02,.10)+(.10 if abs(cz)<.35 else 0); b=u_(-.10,.10)
        pt=lambda x,y,h: p+d*l*x+s*(w*y+l*b*x)+N*(l*(h+up*(x+.45))-(l*x)**2/R*.42)
        O=[pt(-.45,0,-.05),pt(-.12,1,-.01),pt(.36,.80,.0),pt(.58,.05,.0),pt(.36,-.80,.0),pt(-.12,-1,-.01)]; g=shade(p,N,cr); j=u_(-.05,.05)
        cb,cm,ce=(green(g+x+j,tone,w0+j) for x in(-.12,.02,.12)); Nn=[(N+d*x*.35+s*y*.12).normalized() for x,y in((-.5,0),(-.1,1),(.4,.8),(.6,0),(.4,-.8),(-.1,-1))]
        C=[cb,cm,ce,ce,ce,cm]; q_=(ou+i*.37,ov+i*.23); UV=[(q_[0]+y*w/TS,q_[1]-x*l/TS) for x,y in((-.45,0),(-.12,1),(.36,.8),(.58,.05),(.36,-.8),(-.12,-1))]
        for f in((0,5,1),(1,5,4),(1,4,2),(2,4,3)):
            f=f if (O[f[1]]-O[f[0]]).cross(O[f[2]]-O[f[0]]).dot(N)>0 else (f[0],f[2],f[1]); face(k,[O[x] for x in f],[Nn[x] for x in f],[C[x] for x in f],[UV[x] for x in f])
def make_leaf(k,mat):
    bm=bmesh.new(); vs={}; F=[]
    for pts,ns,cs,uv in k.__dict__.get('fol',[]):
        ids=[]
        for p,n,c,t in zip(pts,ns,cs,uv):
            key=tuple(round(x,4) for x in(*p,*n,*t)); v=vs.get(key)
            if v is None: v=vs[key]=(bm.verts.new(p),n,c,t)
            ids.append(v)
        try: bm.faces.new([v[0] for v in ids]); F.append(ids)
        except ValueError: pass
    me=bpy.data.meshes.new(k.name+'__leaf4'); cl=bm.loops.layers.float_color.new('Col'); uvl=bm.loops.layers.uv.new('UV'); nr=[]
    for f,ids in zip(bm.faces,F):
        f.smooth=True
        for l,v in zip(f.loops,ids): l[cl]=(*v[2],1); l[uvl].uv=v[3]; nr.append(v[1])
    bm.to_mesh(me); bm.free(); me.normals_split_custom_set(nr); me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0; me.materials.append(mat); return bpy.data.objects.new(me.name,me)
def sprig(k,p,d,N,l,w,g,hang=.25,tone=1.0,w0=0.0,TS=3.2):
    """one rounded solid leaf (4 triangles) showing a few painted leaves"""
    d=d.normalized(); s=N.cross(d).normalized(); N=d.cross(s).normalized(); pt=lambda x,y,h:p+d*l*x+s*w*y+N*(l*h)
    O=[pt(0,0,0),pt(.32,1,.10),pt(.74,.8,.10),pt(1,.05,-.02*hang),pt(.74,-.8,.10),pt(.32,-1,.10)]; o=(u_(0,1),u_(0,1)); UV=[(o[0]+y*w/TS,o[1]-x*l/TS) for x,y in((0,0),(.32,1),(.74,.8),(1,.05),(.74,-.8),(.32,-1))]
    cb,cm,ce=green(g-.16,tone,w0),green(g,tone,w0),green(g+.16,tone,w0); C=[cb,cm,ce,ce,ce,cm]; n=(N+V((0,0,.35))).normalized()
    for f in((0,1,5),(1,4,5),(1,2,4),(2,3,4)):
        f=f if (O[f[1]]-O[f[0]]).cross(O[f[2]]-O[f[0]]).dot(N)>0 else (f[0],f[2],f[1]); face(k,[O[x] for x in f],[(n+d*.3*(x in(2,3,4))).normalized() for x in f],[C[x] for x in f],[UV[x] for x in f])
def climb(k,F,w,h,n=34):
    """ivy: overlapping leaves that hang down the wall, wide at the foot"""
    for i in range(int(n*2.3)):
        t=(i+.5)/(n*2.3); z=.5+h*t**.85*u_(.88,1); x=u_(-.5,.5)*w*(1.05-.7*t); p,nr=F(x,z); sd=nr.cross(V((0,0,1))).normalized(); d=(V((0,0,-1))+sd*u_(-.75,.75)+nr*u_(.10,.45)).normalized(); l=u_(1.9,2.8)*(1.1-.35*t); nn=(nr+V((0,0,.45))).normalized(); nn=(nn-d*nn.dot(d)).normalized()
        sprig(k,p+nr*u_(.05,.22)-d*l*.3,d,nn,l,l*u_(.36,.46),u_(.35,.72)+.12*t,w0=u_(-.06,.08))
