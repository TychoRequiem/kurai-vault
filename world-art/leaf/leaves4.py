"""Crowns 4 (2026-12-22, owner's two reference pictures: soft round puffs built from overlapping rounded leaf tongues). Own geometry, style only.
Solid meshes, no alpha; one opaque texture of leaf tongues (leaftex4.py): a lumpy smooth body per cushion with rounded tongues lying over it in one direction; normals come from the puff, light-to-dark in the vertex colour.
gentle_blender leaves4.py prev|export [names]  -> chk_l4_*.jpg / leaves4.glb + pos_leaves4.json.  Trunks and branches are not exported: they stay as they are in the game."""
import sys,os,math,random,json
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_)
import env,forest,heroes,bmesh
from forest import *
OLD=env.pad; Q=random.Random(5); u_=Q.uniform; KIND='tree_a'
# underside -> middle -> top (sRGB 0-255)
RAMP=dict(fresh=((56,96,52),(96,146,62),(166,196,88)),blue=((48,92,62),(76,132,76),(136,182,102)),yellow=((74,102,46),(126,154,60),(192,202,88)))
HUE=dict(tree_b='blue',giant_b='blue',jumper_c='blue',giant_d='blue',tree_c='yellow',giant_c='yellow',jumper_b='yellow',shrub='yellow')
COV=.52
CONE=('tree_b','giant_b')
def green(t,tone=1.0,w=0.0):
    a,b,c=RAMP[HUE.get(KIND,'fresh')]; t=max(0,min(1,t)); p,q,f=(a,b,t*2) if t<.5 else (b,c,t*2-1)
    return tuple(max(0,min(1,(x+(y-x)*f)/255*tone*m)) for x,y,m in zip(p,q,(1+w,1+w*.4,1-w*.5)))
def face(k,pts,ns,cs,uv=None): k.__dict__.setdefault('fol',[]).append(([V(p) for p in pts],[V(n) for n in ns],cs,uv or [(.5+.02*i,.5) for i in range(len(pts))]))
def tri(k,a,b,c,col): N=(V(b)-V(a)).cross(V(c)-V(a)); N=N.normalized() if N.length>1e-6 else V((0,0,1)); face(k,(a,b,c),(N,)*3,(col,)*3)
def hull(dirs):
    bm=bmesh.new(); [bm.verts.new(d) for d in dirs]; bm.verts.ensure_lookup_table(); bm.verts.index_update()
    bmesh.ops.convex_hull(bm,input=bm.verts); r=[[v.index for v in f.verts] for f in bm.faces]; bm.free(); return r
def pad(k,c,rx,ry,rz,n,size,core=True,tone=1.0):
    OLD(Kit('burn'),c,rx,ry,rz,n,size,core,tone)   # same random numbers used up, so trunks and branches match the game
    c=V(c); T=int((4*int(n*1.55)+(60 if core else 0))*.93); r0=min(rx,ry); cone=KIND in CONE and core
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
    NL=max(6,(T-(2*nv-4))//4); area=2*math.pi*rx*ry*.8+math.pi*(rx+ry)*hz*.7
    L=math.sqrt(area*COV/NL/.40); L=max(min(1.3,r0*.75),min(L,r0*.62,7.5 if core else 2.6)); sw=u_(.25,.6)*(1 if u_(0,1)>.5 else -1)
    for i in range(NL):
        t=(i+.5)/NL; cz=(.95-.75*t/.4 if t<.4 else .18-.62*(t-.4)/.6) if i%7 else u_(-.80,-.50); r=math.sqrt(max(0,1-cz*cz)); a=i*2.39996+u_(-.25,.25); e=V((r*math.cos(a),r*math.sin(a),cz))
        p,N,cr=at(e); d=V((math.cos(a),math.sin(a),0)) if r>.25 else V((math.cos(o+i),math.sin(o+i),0)); d=d+V((0,0,-.9 if cone else -.55 if cz>-.2 else .1)); d=d-N*d.dot(N); d=d.normalized() if d.length>.05 else V((1,0,0)); s=N.cross(d); th=sw+u_(-.35,.35); d,s=d*math.cos(th)+s*math.sin(th),s*math.cos(th)-d*math.sin(th)
        l=L*u_(.82,1.2); w=l*u_(.27,.34); R=max(2.0,min(r0*.7,hz*1.3)); up=u_(.02,.10)+(.10 if abs(cz)<.35 else 0); b=u_(-.10,.10)
        pt=lambda x,y,h: p+d*l*x+s*(w*y+l*b*x)+N*(l*(h+up*(x+.45))-(l*x)**2/R*.42)
        O=[pt(-.45,0,-.05),pt(-.12,1,-.01),pt(.36,.80,.0),pt(.58,.05,.0),pt(.36,-.80,.0),pt(-.12,-1,-.01)]; g=shade(p,N,cr); j=u_(-.05,.05)
        cb,cm,ce=(green(g+x+j,tone,w0+j) for x in(-.12,.02,.12)); Nn=[(N+d*x*.35+s*y*.12).normalized() for x,y in((-.5,0),(-.1,1),(.4,.8),(.6,0),(.4,-.8),(-.1,-1))]
        C=[cb,cm,ce,ce,ce,cm]; q_=(ou+i*.37,ov+i*.23); UV=[(q_[0]+y*w/TS,q_[1]-x*l/TS) for x,y in((-.45,0),(-.12,1),(.36,.8),(.58,.05),(.36,-.8),(-.12,-1))]
        for f in((0,5,1),(1,5,4),(1,4,2),(2,4,3)):
            f=f if (O[f[1]]-O[f[0]]).cross(O[f[2]]-O[f[0]]).dot(N)>0 else (f[0],f[2],f[1]); face(k,[O[x] for x in f],[Nn[x] for x in f],[C[x] for x in f],[UV[x] for x in f])
env.pad=forest.pad=heroes.pad=pad
def strands(k):
    """old flat leaf quads that are not cushions (hanging moss): pointed solid strips"""
    done=set()
    for pts,uv,col,*nr in k.m.pop('leaf',[]):
        c=sum(pts,V((0,0,0)))/len(pts); key=tuple(round(x,2) for x in c)
        if key in done or len(pts)<4: continue
        done.add(key); zs=sorted(pts,key=lambda p:-p.z); a,b=zs[0],zs[1]; dn=(zs[2]+zs[3])/2-(a+b)/2; m=max(2,min(4,round((b-a).length/1.1)))
        for i in range(m): s0,s1=a.lerp(b,i/m),a.lerp(b,(i+1)/m); e=(s0+s1)/2+dn*u_(.55,1.0)+V((u_(-.3,.3),u_(-.3,.3),0)); tri(k,s0,s1,e,green(.30+.18*(i%2)))
    print('STRANDS',k.name,len(done))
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
    me=bpy.data.meshes.new(k.name+'__leaf'); cl=bm.loops.layers.float_color.new('Col'); uvl=bm.loops.layers.uv.new('UV'); nr=[]
    for f,ids in zip(bm.faces,F):
        f.smooth=True
        for l,v in zip(f.loops,ids): l[cl]=(*v[2],1); l[uvl].uv=v[3]; nr.append(v[1])
    bm.to_mesh(me); bm.free(); me.normals_split_custom_set(nr); me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0; me.materials.append(mat); return bpy.data.objects.new(me.name,me)
FN=dict(tree_a=env.tree_a,tree_b=env.tree_b,tree_c=env.tree_c,bush=env.bush,landmark=env.landmark,shrub=heroes.shrub,giant_a=forest.giant_a,giant_b=forest.giant_b,giant_c=forest.giant_c,giant_d=forest.giant_d,jumper=forest.jumper,jumper_b=forest.jumper_b,jumper_c=forest.jumper_c)
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
bpy.ops.wm.read_factory_settings(use_empty=True); M=heroes.mats3()
for m in('reed','reedhead','cap','branch1','branch2','branch3'): M[m]=M['bark']
FM=bpy.data.materials.new('M_leaf4'); FM.use_nodes=True; nt=FM.node_tree; bs=nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=.9; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; gm=nt.nodes.new('ShaderNodeGamma'); gm.inputs[1].default_value=2.2; nt.links.new(vc.outputs[0],gm.inputs[0]); tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load(D_+'/tex/puff_color.png'); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; nt.links.new(tx.outputs[0],mx.inputs[6]); nt.links.new(gm.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],bs.inputs['Base Color'])
nx=nt.nodes.new('ShaderNodeTexImage'); nx.image=bpy.data.images.load(D_+'/tex/puff_normal.png'); nx.image.colorspace_settings.name='Non-Color'; nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(nx.outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],bs.inputs['Normal'])
want=[x for x in a if x in FN] or list(FN); Rs={}; pos={}
for n in want:
    random.seed(sum(map(ord,n))); Q.seed(sum(map(ord,n))+11); c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); KIND=n; k=FN[n](); strands(k); lf=make_leaf(k,FM); c.objects.link(lf); Rs[n]=k.build(M,c,75)+[lf]
    if n.startswith(('giant','jumper')):
        f=lambda z: 6.5*(lambda t:t*t*(3-2*t))(min(1,max(0,z/7.5)))
        for o in Rs[n]:
            for v in o.data.vertices: v.co.z+=f(v.co.z)
    print('TRI',n,len(lf.data.polygons))
    for o in Rs[n]:
        v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; q=[(l+h)/2 for l,h in zip(lo,hi)]; pos[o.name]=[round(x,3) for x in(q[0],q[2],-q[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
if 'export' in a:
    tx.image=bpy.data.images.load(D_+'/tex/puff_over.png'); nt.links.new(tx.outputs[0],bs.inputs['Base Color'])
    tag='_'+want[0] if len(want)==1 else ''; P={q:v for q,v in pos.items() if q.endswith('__leaf')}; json.dump(P,open(D_+f'/pos_leaves4{tag}.json','w')); print('POS',json.dumps(P)); export([o for n in want for o in Rs[n] if o.name.endswith('__leaf')],D_+f'/leaves4{tag}.glb',True)
else:
    x=0; xs={}
    for n in want: w=max(pos[o.name][3] for o in Rs[n]); x+=w/2; xs[n]=x; [setattr(o,'location',(x,0,0)) for o in Rs[n]]; x+=w/2+4
    h=max(pos[o.name][1]+pos[o.name][4]/2 for n in want for o in Rs[n]); d=max(x*.95,h*1.9); t=want[0] if len(want)<4 else 'all'
    preview(D_+f'/chk_l4_{t}_side.jpg',(x/2-d*.2,-d,h*.5),(x/2,0,h*.47),32); preview(D_+f'/chk_l4_{t}_under.jpg',(xs[want[0]]+16,-34,6),(xs[want[0]],0,h*.62),24)
