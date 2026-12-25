"""Lighter giant and jumper trees, straight from trees6.py (same random numbers, same joints, same leaves).
A ring of a tube is left out only when it lies within TOL studs of the line between its neighbours (place, UV and colour); faces nobody can see are removed. Colours, normals, UVs, seams and branch ends stay.
heavy.ps1 blender tree_light2.py <log> <names> <tol>  -> light/<tree>_bark.glb, _branch1-3.glb, _leaf.glb (one per part in the game), tree_light2.json. Writes nothing of trees6."""
import sys,os
DL=os.path.dirname(os.path.abspath(__file__)); D0=os.path.dirname(DL); A_=sys.argv[sys.argv.index('--')+1:]; TOL=float(A_[1]); REACH=10
s6=open(D0+'/trees6.py',encoding='utf-8-sig').read(); s6=s6[:s6.index("print('POS'")]; assert s6.count('RT=Kit.tube')==1; s6=s6.replace('RT=Kit.tube','RT=SLIM(Kit.tube)')
STAT=[0,0]
def SLIM(orig):
    import math
    from mathutils import Vector as V
    def f(s,mat,pts,rad,seg=10,col=1.0,caps=True,urep=None):
        if mat not in('bark','branch1','branch2','branch3') or len(pts)<3: return orig(s,mat,pts,rad,seg,col,caps,urep)
        P=[V(p) for p in pts]; n=len(P); R=list(rad) if isinstance(rad,(list,tuple)) else [rad]*n; C=list(col) if isinstance(col,(list,tuple)) else [col]*n
        # same frames as Kit.tube
        T=[(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized() for i in range(n)]; x=V((1,0,0)) if abs(T[0].x)<.8 else V((0,1,0)); rg=[]; L=0; Ls=[]
        for i in range(n):
            x=(x-T[i]*x.dot(T[i])).normalized(); y=T[i].cross(x); rg.append([P[i]+(x*math.cos(a)+y*math.sin(a))*(R[i](a) if callable(R[i]) else R[i]) for a in[2*math.pi*k/seg for k in range(seg)]]); Ls.append(L); L+=(P[min(i+1,n-1)]-P[i]).length
        def err(i,a,b):
            t=(Ls[i]-Ls[a])/max(1e-9,Ls[b]-Ls[a]); return max(max((rg[i][k]-rg[a][k].lerp(rg[b][k],t)).length for k in range(seg)),abs(C[i]-C[a]*(1-t)-C[b]*t)*TOL/.03)
        def rdp(a,b):
            if b-a<2: return []
            w=max(range(a+1,b),key=lambda i:err(i,a,b)); return rdp(a,w)+[w]+rdp(w,b) if err(w,a,b)>TOL else []
        keep=[0]+rdp(0,n-1)+[n-1]; STAT[0]+=n; STAT[1]+=len(keep); m0=len(s.m.get(mat,[])); orig(s,mat,pts,rad,seg,col,caps,urep); new=s.m[mat][m0:]; side=new[:(n-1)*seg]; rest=new[(n-1)*seg:]; out=[]
        for a,b in zip(keep,keep[1:]):
            for k in range(seg): lo=side[a*seg+k]; hi=side[(b-1)*seg+k]; out.append(([lo[0][0],lo[0][1],hi[0][2],hi[0][3]],[lo[1][0],lo[1][1],hi[1][2],hi[1][3]],[lo[2][0],lo[2][1],hi[2][2],hi[2][3]]))
        s.m[mat][m0:]=out+rest
    return f
sys.argv=[sys.argv[0],'--']+A_[0].split(','); __file__=D0+'/trees6.py'; exec(compile(s6,'trees6','exec'))
import bmesh,json
from mathutils.bvhtree import BVHTree
N=140; g=math.pi*(3-5**.5); DIR=[V((math.cos(i*g)*(1-(1-2*(i+.5)/N)**2)**.5,math.sin(i*g)*(1-(1-2*(i+.5)/N)**2)**.5,1-2*(i+.5)/N)) for i in range(N)]
JP=DL+'/tree_light2.json'; J=json.load(open(JP)) if os.path.exists(JP) else {}; OP=json.load(open(D0+'/pos_trees6.json'))
def probes(p):
    c=sum(p,V())/len(p); n=len(p); return [c]+[c.lerp(x,.85) for x in p]+[c.lerp((p[i]+p[(i+1)%n])/2,.9) for i in range(n)]
for n in want:
    obs=Rs[n]; vs=[];fs=[]
    for o in obs: b=len(vs); vs+=[v.co.copy() for v in o.data.vertices]; fs+=[[b+i for i in p.vertices] for p in o.data.polygons]
    bv=BVHTree.FromPolygons(vs,fs); KN=('bark','branch1','branch2','branch3','leaf'); parts={k:[] for k in KN}; before={k:0 for k in KN}; far=0
    for o in obs:
        me=o.data; kind=o.name.split('__')[1]; g_=kind; cl=me.color_attributes[0]; uv=me.uv_layers[0]; cn=me.corner_normals
        q=OP[f'{n}__{kind}']; lo=[min(v.co[i] for v in me.vertices) for i in range(3)]; hi=[max(v.co[i] for v in me.vertices) for i in range(3)]; now=[(lo[0]+hi[0])/2,(lo[2]+hi[2])/2,-(lo[1]+hi[1])/2,hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1]]; far=max(far,max(abs(a-b) for a,b in zip(q,now)))
        for p in me.polygons:
            before[g_]+=len(p.vertices)-2; pt=[me.vertices[i].co.copy() for i in p.vertices]; nr=p.normal; see=nr.length<.5
            if not see:
                for q in probes(pt):
                    for d in DIR:
                        if d.dot(nr)<.04: continue
                        h=bv.ray_cast(q+nr*.02,d)
                        if h[0] is None or h[3]>REACH: see=True; break
                    if see: break
            if see and nr.z<-.9 and max(q.z for q in pt)<-1 and kind=='bark': see=False
            if not see and any(abs(q[i]-e[i])<1e-4 for q in pt for i in range(3) for e in(lo,hi)): see=True  # faces on the outer box stay: size, place and pivot of the part do not change
            if see: parts[g_].append((pt,[uv.data[l].uv.copy() for l in p.loop_indices],[tuple(cl.data[l].color) for l in p.loop_indices],[cn[l].vector.copy() for l in p.loop_indices]))
    for g_,F in parts.items():
        key={}; co=[]; fc=[]
        for pt,*_ in F:
            ids=[]
            for q in pt:
                kk=(round(q.x,4),round(q.y,4),round(q.z,4))
                if kk not in key: key[kk]=len(co); co.append(q)
                ids.append(key[kk])
            fc.append(ids)
        ok=[i for i,f in enumerate(fc) if len(set(f))==len(f)]; me=bpy.data.meshes.new(f'{n}_{g_}'); me.from_pydata(co,[],[fc[i] for i in ok]); uvl=me.uv_layers.new(name='UV'); ca=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); li=0; nn=[]
        for i in ok:
            for a_,b_,c_ in zip(F[i][1],F[i][2],F[i][3]): uvl.data[li].uv=a_; ca.data[li].color=b_; nn.append(tuple(c_)); li+=1
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.normals_split_custom_set(nn); me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0; me.materials.append(FM if g_=='leaf' else M['bark']); o=bpy.data.objects.new(me.name,me); bpy.context.scene.collection.objects.link(o); export([o],f'{DL}/{n}_{g_}.glb',False)
        lo=[min(v[i] for v in co) for i in range(3)]; hi=[max(v[i] for v in co) for i in range(3)]; T=sum(len(p.vertices)-2 for p in me.polygons)
        J[f'{n}_{g_}']=dict(c=[round(x,4) for x in((lo[0]+hi[0])/2,(lo[2]+hi[2])/2,-(lo[1]+hi[1])/2)],s=[round(x,4) for x in(hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])],tri=T); print('LIGHT2',n,g_,before[g_],'->',T,'tol',TOL,'degenerate',len(F)-len(ok))
    print('SAME',n,'largest box difference with the tree in the game',round(far,4),'rings',STAT)
json.dump(J,open(JP,'w'))
