"""Crowns 3 (2026-12-22, owner: "meshed leaves with a little more direction of low poly ... just the leaves").
Solid geometry only: every foliage cushion is an irregular faceted clump with folded two-triangle leaves over it. No alpha, no texture; greens in the vertex colour.
gentle_blender leaves3.py prev|export [names]  -> chk_l3_*.jpg / leaves3.glb + pos_leaves3.json.  Trunks and branches are not exported: they stay as they are in the game."""
import sys,os,math,random,json
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_)
import env,forest,heroes,bmesh
from forest import *
OLD=env.pad; Q=random.Random(5); u_=Q.uniform
# shade steps, dark underneath to light on top (sRGB 0-255)
G=[(66,94,54),(80,114,54),(100,138,56),(130,162,64),(164,184,80)]
def green(t,shift=0.0,tone=1.0):
    """t 0..1 -> one of the steps, never a smooth blend: reads as painted low poly"""
    t=max(0,min(.999,t)); c=G[int(t*len(G))]; w=shift
    return tuple(max(0,min(1,v/255*tone*m)) for v,m in zip(c,(1+w,1+w*.35,1-w*.6)))
def tri(k,a,b,c,col): k.__dict__.setdefault('fol',[]).append((V(a),V(b),V(c),col))
def hull(dirs):
    bm=bmesh.new(); [bm.verts.new(d) for d in dirs]; bm.verts.ensure_lookup_table(); bm.verts.index_update()
    bmesh.ops.convex_hull(bm,input=bm.verts); r=[[v.index for v in f.verts] for f in bm.faces]; bm.free(); return r
def blade2(k,p,d,n,L,W,c0,c1,fold=.28):
    """folded leaf: base p, runs along d, faces n; two flat triangles, one lighter"""
    d=d.normalized(); s=d.cross(n).normalized(); n=s.cross(d).normalized(); tip=p+d*L; m=p+d*L*.42
    tri(k,p,m+s*W/2+n*W*fold,tip,c0); tri(k,p,tip,m-s*W/2+n*W*fold,c1)
def pad(k,c,rx,ry,rz,n,size,core=True,tone=1.0):
    OLD(Kit('burn'),c,rx,ry,rz,n,size,core,tone)   # same random numbers used up, so trunks and branches match the game
    c=V(c); T=int((4*int(n*1.55)+(60 if core else 0))*.93); big=rx>17.5
    hz=max(rz*1.3,min(rx,ry)*.38); share=.30 if big else .36 if core else .34
    nv=max(11,int(T*share/2)+2); m=3 if rx<4.2 else 5 if rx<14 else 7; o=u_(0,6)
    B=[(V((u_(-.1,.1),u_(-.1,.1),.14)),.62,.62,.90)]
    for i in range(m): a=o+2*math.pi*i/m+u_(-.28,.28); g=u_(.36,.50); f=1.0-g; B.append((V((math.cos(a)*f,math.sin(a)*f,u_(-.22,.20))),g,g,u_(.50,.74)))
    def R(e):
        """distance along e to the outside of the joined lumps (unit pad)"""
        best=.25
        for b,x,y,z in B:
            q=V((e.x/x,e.y/y,e.z/z)); w=V((b.x/x,b.y/y,b.z/z)); A=q.dot(q); H=q.dot(w); C=w.dot(w)-1; D=H*H-A*C
            if D>0: best=max(best,(H+math.sqrt(D))/A)
        return best
    def surf(e,k_=1.0):
        r=R(e)*k_; z=e.z*r; z=z if z>0 else z*.74
        return c+V((e.x*r*rx,e.y*r*ry,z*hz))
    shift=u_(-.10,.12); lift=u_(-.06,.06); bot=c.z-hz*.45; top=c.z+hz*1.0; dirs=[]
    for i in range(nv):
        cz=1-2*(i+.5)/nv; r=math.sqrt(1-cz*cz); a=i*2.39996+u_(-.32,.32); dirs.append(V((r*math.cos(a),r*math.sin(a),cz+u_(-.07,.07))).normalized())
    P=[surf(e,u_(.90,1.03) if e.z>-.25 else u_(.70,1.12)) for e in dirs]
    def shade(p,nz): return .10+.52*(p.z-bot)/(top-bot)+.20*nz+lift
    for f in hull(dirs):
        a,b,d=(P[i] for i in f); N=(b-a).cross(d-a)
        if N.length<1e-6: continue
        if N.dot((a+b+d)/3-c)<0: b,d=d,b; N=-N
        N.normalize(); tri(k,a,b,d,green(shade((a+b+d)/3,N.z)-.06+(u_(-.05,.05) if N.z>-.35 else u_(.02,.46)),shift,tone))
    NL=max(8,(T-(2*nv-4))//2); area=2*math.pi*rx*ry*.85+math.pi*(rx+ry)*hz*.5
    L=min(9.0 if big else 6.2 if rx>13 else 4.6,max(1.35,math.sqrt(area*.80/NL/.27)*.98))
    for i in range(NL):
        t=(i+.5)/NL; low=i%7 in(3,6); rim=i%3==1
        cz=u_(-.93,-.2) if low else u_(-.12,.22) if rim else 1-.92*t
        r=math.sqrt(max(0,1-cz*cz)); a=i*2.39996+u_(-.3,.3); e=V((r*math.cos(a),r*math.sin(a),cz)); p=surf(e,.93)
        x_=e.cross(V((0,0,1))); x_=x_.normalized() if x_.length>.05 else V((1,0,0)); y_=x_.cross(e).normalized()
        N=(surf((e+x_*.05).normalized(),.93)-p).cross(surf((e+y_*.05).normalized(),.93)-p); N=N.normalized() if N.length>1e-6 else e.copy()
        if N.dot(p-c)<0: N=-N
        out=V((p.x-c.x,p.y-c.y,0)); out=out.normalized() if out.length>.3 else V((math.cos(a),math.sin(a),0))
        d=out+V((0,0,.1 if low else -.45)); d=d-N*d.dot(N); d=d.normalized() if d.length>.05 else out
        d=(d+d.cross(N)*u_(-.75,.75)).normalized(); d=(d+N*(u_(.35,.8) if low else u_(.22,.62))).normalized(); l=L*u_(.78,1.28)*(1.12 if rim else 1); w=l*u_(.50,.62)
        z=shade(p+d*l*.4,N.z)+(.30 if low else .13)+u_(-.07,.07); blade2(k,p-d*l*.28,d,N,l,w,green(z,shift+u_(-.04,.04),tone),green(z-.13,shift,tone))
env.pad=forest.pad=heroes.pad=pad
def strands(k):
    """old flat leaf quads that are not cushions (hanging moss): pointed solid strips"""
    done=set()
    for pts,uv,col,*nr in k.m.pop('leaf',[]):
        c=sum(pts,V((0,0,0)))/len(pts); key=tuple(round(x,2) for x in c)
        if key in done or len(pts)<4: continue
        done.add(key); zs=sorted(pts,key=lambda p:-p.z); a,b=zs[0],zs[1]; dn=(zs[2]+zs[3])/2-(a+b)/2; m=max(2,min(4,round((b-a).length/1.1)))
        for i in range(m): s0,s1=a.lerp(b,i/m),a.lerp(b,(i+1)/m); e=(s0+s1)/2+dn*u_(.55,1.0)+V((u_(-.3,.3),u_(-.3,.3),0)); tri(k,s0,s1,e,green(.42+.2*(i%2),.03))
    print('STRANDS',k.name,len(done))
def make_leaf(k,mat):
    bm=bmesh.new(); cl=bm.loops.layers.float_color.new('Col'); uvl=bm.loops.layers.uv.new('UV')
    for a,b,c,col in k.__dict__.get('fol',[]):
        f=bm.faces.new([bm.verts.new(p) for p in(a,b,c)]); f.smooth=False
        for l in f.loops: l[cl]=(*col,1); l[uvl].uv=(.5,.5)
    me=bpy.data.meshes.new(k.name+'__leaf'); bm.to_mesh(me); bm.free(); me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0; me.materials.append(mat); return bpy.data.objects.new(me.name,me)
FN=dict(tree_a=env.tree_a,tree_b=env.tree_b,tree_c=env.tree_c,bush=env.bush,landmark=env.landmark,shrub=heroes.shrub,giant_a=forest.giant_a,giant_b=forest.giant_b,giant_c=forest.giant_c,giant_d=forest.giant_d,jumper=forest.jumper,jumper_b=forest.jumper_b,jumper_c=forest.jumper_c)
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
bpy.ops.wm.read_factory_settings(use_empty=True); M=heroes.mats3()
for m in('reed','reedhead','cap','branch1','branch2','branch3'): M[m]=M['bark']
FM=bpy.data.materials.new('M_leaf3'); FM.use_nodes=True; nt=FM.node_tree; bs=nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=.9; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; gm=nt.nodes.new('ShaderNodeGamma'); gm.inputs[1].default_value=2.2; nt.links.new(vc.outputs[0],gm.inputs[0]); nt.links.new(gm.outputs[0],bs.inputs['Base Color'])
want=[x for x in a if x in FN] or list(FN); Rs={}; pos={}
for n in want:
    random.seed(sum(map(ord,n))); Q.seed(sum(map(ord,n))+11); c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); k=FN[n](); strands(k); lf=make_leaf(k,FM); c.objects.link(lf); Rs[n]=k.build(M,c,75)+[lf]
    if n.startswith(('giant','jumper')):
        f=lambda z: 6.5*(lambda t:t*t*(3-2*t))(min(1,max(0,z/7.5)))
        for o in Rs[n]:
            for v in o.data.vertices: v.co.z+=f(v.co.z)
    print('TRI',n,len(lf.data.polygons))
    for o in Rs[n]:
        v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; q=[(l+h)/2 for l,h in zip(lo,hi)]; pos[o.name]=[round(x,3) for x in(q[0],q[2],-q[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
if 'export' in a:
    tag='_'+want[0] if len(want)==1 else ''; P={q:v for q,v in pos.items() if q.endswith('__leaf')}; json.dump(P,open(D_+f'/pos_leaves3{tag}.json','w')); print('POS',json.dumps(P)); export([o for n in want for o in Rs[n] if o.name.endswith('__leaf')],D_+f'/leaves3{tag}.glb',False)
else:
    x=0; xs={}
    for n in want: w=max(pos[o.name][3] for o in Rs[n]); x+=w/2; xs[n]=x; [setattr(o,'location',(x,0,0)) for o in Rs[n]]; x+=w/2+4
    h=max(pos[o.name][1]+pos[o.name][4]/2 for n in want for o in Rs[n]); d=max(x*.95,h*1.9); t=want[0] if len(want)<4 else 'all'
    preview(D_+f'/chk_l3_{t}_side.jpg',(x/2-d*.2,-d,h*.5),(x/2,0,h*.47),32); preview(D_+f'/chk_l3_{t}_under.jpg',(xs[want[0]]+16,-34,6),(xs[want[0]],0,h*.62),24)
