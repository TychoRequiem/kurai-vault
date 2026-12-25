"""Stones out of real scans (Poly Haven, CC0; vfx-textures/real-stone/SOURCE.md) for Thrown Stone, Stone Spike and Rising Thorns. blender -b --python stones.py -- <real-stone folder>
sboulder: the scanned boulder, lighter; spiece0-7: the same boulder broken, the pieces fit. sspear + sspear0-3: a spear of split rock and its four parts. sthorn0-2: thorns, foot at 0, up = z.
scrag: a scanned crag for the foot of a thorn. schip0-3: scanned pebbles. Sizes: boulder, crag 1 wide; spear 10 long along +y; thorns 1 high; chips 1 wide. Writes tri/*.tri"""
import bpy, bmesh, sys, os, math, random, numpy as np
from mathutils import Vector, noise, Matrix
S=sys.argv[sys.argv.index("--")+1]; H=os.path.dirname(os.path.abspath(__file__)); R=random.Random(11)
def clear(): bpy.ops.wm.read_factory_settings(use_empty=True)
def load(n): bpy.ops.import_scene.gltf(filepath=f"{S}/{n}/{n}.gltf"); o=[x for x in bpy.context.scene.objects if x.type=="MESH"]; [setattr(x.data,"materials",x.data.materials) if 0 else None for x in o]; return o
def real(o): # world shape as a fresh bmesh with its uv
    d=bpy.context.evaluated_depsgraph_get(); b=bmesh.new(); b.from_mesh(o.evaluated_get(d).data); b.transform(o.matrix_world); return b
def slim(b,n): # decimate to n triangles; first join the seams, or nothing can be merged across them
    bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=1e-5)
    m=bpy.data.meshes.new("t"); bmesh.ops.triangulate(b,faces=b.faces[:]); b.to_mesh(m); k=len(m.polygons); o=bpy.data.objects.new("t",m); bpy.context.scene.collection.objects.link(o); q=o.modifiers.new("d","DECIMATE"); q.ratio=min(1,n/k); bpy.context.view_layer.update(); c=real(o); bpy.data.objects.remove(o); return c
def unit(b,by="wide",fine=True):
    P=np.array([v.co for v in b.verts]); lo,hi=P.min(0),P.max(0); s=(hi-lo).max() if by=="wide" else hi[2]-lo[2]; c=Vector((lo+hi)/2); 
    for v in b.verts: v.co=(v.co-c)/s
def shut(b): # close the open bottom of a scan
    bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=1e-5); e=[x for x in b.edges if x.is_boundary]; 
    if e: bmesh.ops.holes_fill(b,edges=e,sides=0)
    bmesh.ops.triangulate(b,faces=b.faces[:]); bmesh.ops.recalc_face_normals(b,faces=b.faces[:])
def uvl(b): return b.loops.layers.uv.active or b.loops.layers.uv.new("UVMap")
def box(b,faces,k,at=(0,0),span=None): # flat projection from the nearest side; span: folded back and forth inside a square patch of the picture
    u=uvl(b); 
    for f in faces:
        n=f.normal; a=max(range(3),key=lambda i:abs(n[i])); i,j=[(1,2),(0,2),(0,1)][a]
        for l in f.loops:
            p=[l.vert.co[i]*k,l.vert.co[j]*k]
            if span: p=[at[q]+span*(abs((p[q]+7.3)%2-1)) for q in (0,1)]
            l[u].uv=(p[0]+at[0]*(not span),p[1]+at[1]*(not span))
def save(b,name,sharp=38):
    bmesh.ops.triangulate(b,faces=b.faces[:]); b.normal_update(); u=uvl(b); out=[]; c=math.cos(math.radians(sharp))
    for f in b.faces:
        for l in f.loops:
            n=Vector()
            for g in l.vert.link_faces:
                if g.normal.dot(f.normal)>c: n+=g.normal*g.calc_area()
            n=n.normalized() if n.length>1e-9 else f.normal; out.append((*l.vert.co,*n,*l[u].uv))
    np.savetxt(f"{H}/tri/{name}.tri",np.array(out),"%.5f"); P=np.array(out)[:,:3]; print("STONE",name,len(b.faces),P.min(0).round(2),P.max(0).round(2))
def rough(b,faces,amp,fr,seed): # broken faces are never flat
    vs={v for f in faces for v in f.verts}
    for v in vs: v.co+=v.normal*amp*(noise.fractal(v.co*fr+Vector((seed*7.1,3,1)),1.,2.,4)) if v.normal.length else Vector()
def cut(b,co,no,mark): # keep what lies against no; the new face gets material 1
    g=b.verts[:]+b.edges[:]+b.faces[:]; r=bmesh.ops.bisect_plane(b,geom=g,plane_co=co,plane_no=no,clear_outer=True); e=[x for x in r["geom_cut"] if isinstance(x,bmesh.types.BMEdge)]
    if not e: return
    f=bmesh.ops.holes_fill(b,edges=e,sides=0)["faces"] or [x for x in bmesh.ops.edgenet_fill(b,edges=e)["faces"]]
    for x in f: x.material_index=1
def fresh(b,seed,amp,fr,patch,fine=.11):
    bmesh.ops.triangulate(b,faces=b.faces[:]); inner=[f for f in b.faces if f.material_index==1]
    for _ in range(3):
        long=[e for e in {e for f in b.faces if f.material_index==1 for e in f.edges} if e.calc_length()>fine and all(f.material_index==1 for f in e.link_faces)]
        if long: bmesh.ops.subdivide_edges(b,edges=long,cuts=1,use_grid_fill=False); bmesh.ops.triangulate(b,faces=b.faces[:])
    b.normal_update(); inner=[f for f in b.faces if f.material_index==1]; edge={v for v in b.verts if any(f.material_index==0 for f in v.link_faces)}
    for v in {v for f in inner for v in f.verts}-edge: v.co+=v.normal*amp*noise.fractal(v.co*fr+Vector((seed*7.1,3,1)),1.,2.,4)
    b.normal_update(); patch(b,inner)
# ---------------------------------------------------------------- the boulder and its pieces
clear(); o=load("namaqualand_boulder_04")[0]; b=real(o); b=slim(b,4200); shut(b); unit(b); base=b.copy(); save(b,"sboulder",60)
u=uvl(base); PATCH=[.40,.40,.16] # a square of the picture that is all rock; checked against the picture below
im=bpy.data.images.load(f"{S}/namaqualand_boulder_04/textures/namaqualand_boulder_04_diff_1k.jpg"); W=im.size[0]; px=np.array(im.pixels[:]).reshape(W,W,4)[...,:3]
used=np.zeros((64,64)); 
for f in base.faces:
    c=sum((l[u].uv for l in f.loops),0*f.loops[0][u].uv)/3; used[int(c[1]%1*64)%64,int(c[0]%1*64)%64]=1
from itertools import product
best=max(product(range(0,52),range(0,52)),key=lambda q:used[q[0]:q[0]+12,q[1]:q[1]+12].sum()-6*px[q[0]*W//64:(q[0]+12)*W//64,q[1]*W//64:(q[1]+12)*W//64].std()); PATCH=[best[1]/64+.01,best[0]/64+.01,.165]; print("STONE patch",PATCH)
seeds=[Vector((R.uniform(-.38,.38),R.uniform(-.38,.38),R.uniform(-.26,.26))) for _ in range(8)]
for i,s in enumerate(seeds):
    b=base.copy()
    for j,t in enumerate(seeds):
        if i!=j and b.faces: cut(b,(s+t)/2,(t-s).normalized(),1)
    if len(b.faces)>12: fresh(b,i,.035,5.,lambda b,f:box(b,f,2.2,PATCH[:2],PATCH[2])); save(b,f"spiece{i}",45)
# ---------------------------------------------------------------- split rock: a hull of a few planes, roughened with the photographed surface
dm=bpy.data.images.load(f"{S}/rock_face_03/Displacement.jpg"); Dw=dm.size[0]; dp=np.array(dm.pixels[:]).reshape(Dw,Dw,4)[...,0]; dp=(dp-dp.mean())/dp.std()
def height(p,n,k): # the photographed relief from three sides
    w=[abs(x)**4 for x in n]; t=sum(w); h=0
    for a,(i,j) in enumerate(((1,2),(0,2),(0,1))): h+=w[a]/t*dp[int(p[j]*k*Dw)%Dw,int(p[i]*k*Dw)%Dw]
    return h
def shard(L,wide,seed,n,tris,k,sides=7,both=False,amp=.022): # along z from 0 to L, pointed
    r=random.Random(seed); b=bmesh.new(); bmesh.ops.create_cube(b,size=1); 
    for v in b.verts: v.co=Vector((v.co.x*wide*1.5,v.co.y*wide*1.5,(v.co.z+.5)*L*1.02))
    for i in range(sides): # long steep planes that meet near the point, no two alike
        a=2*math.pi*(i+r.uniform(-.3,.3))/sides; foot=wide*r.uniform(.34,.60); top=L*r.uniform(.96,1.25); no=Vector((math.cos(a),math.sin(a),foot/top)).normalized(); cut(b,Vector((math.cos(a)*foot,math.sin(a)*foot,0)),no,0)
    for i in range(3): a=r.uniform(0,6.28); z=r.uniform(.15,.55)*L; e=wide*.5*(1-z/L)*r.uniform(.74,.92); cut(b,Vector((math.cos(a)*e,math.sin(a)*e,z)),Vector((math.cos(a),math.sin(a),r.uniform(-.10,.03)*wide/L*4)).normalized(),0) # chipped edges
    a=r.uniform(0,6.28); cut(b,Vector((0,0,L*.955)),Vector((math.cos(a)*.75,math.sin(a)*.75,.66)).normalized(),0) # the point is a slanting break, not a needle
    if both: 
        for i in range(4): a=2*math.pi*(i+r.random())/4; cut(b,Vector((math.cos(a)*wide*.30,math.sin(a)*wide*.30,L*r.uniform(.0,.05))),Vector((math.cos(a)*.8,math.sin(a)*.8,-.7)).normalized(),0)
    bmesh.ops.triangulate(b,faces=b.faces[:]); zs=[v.co.z for v in b.verts]; f=L/(max(zs)-min(zs))
    for v in b.verts: v.co.z=(v.co.z-min(zs))*f
    for _ in range(9):
        e=[x for x in b.edges if x.calc_length()>L*.028+wide*.02]; 
        if not e: break
        bmesh.ops.subdivide_edges(b,edges=e,cuts=1); bmesh.ops.triangulate(b,faces=b.faces[:])
    bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=1e-5); bmesh.ops.recalc_face_normals(b,faces=b.faces[:]); b.normal_update(); mv=[(v,v.normal*(min(1,(L-v.co.z)/L*2.6+.05)*(amp*wide*height(v.co,v.normal,k)+.030*wide*noise.fractal(v.co*(2.2/wide)+Vector((seed,0,0)),1.,2.,4)))) for v in b.verts]
    for v,q in mv: v.co+=q
    b=slim(b,tris); b.normal_update(); box(b,b.faces,k,(seed*.37,seed*.21)); return b
for i in range(3): b=shard(1.,.50,[24,33,47][i],0,1500,.95,5+i%2); save(b,f"sthorn{i}",34)
b=shard(10.,2.3,63,0,3600,.17,7,True); b.transform(Matrix.Rotation(-math.pi/2,4,'X')) if 0 else b.transform(Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))); whole=b.copy(); save(b,"sspear",34)
at=[-1,2.6,5.2,7.6,11]
for i in range(4):
    b=whole.copy()
    for y,s in ((at[i],-1),(at[i+1],1)): cut(b,Vector((0,y,0)),Vector((R.uniform(-.35,.35),s,R.uniform(-.35,.35))).normalized(),1)
    fresh(b,i,.16,1.2,lambda b,f:box(b,f,.17,(.3*i,.6)),.45); save(b,f"sspear{i}",38)
# ---------------------------------------------------------------- crag and chips
clear(); o=load("boulder_01")[0]; b=real(o); shut(b); b=slim(b,2600); unit(b); b.normal_update(); box(b,b.faces,.8); save(b,"scrag",42)
clear(); O=sorted(load("namaqualand_rocks_01"),key=lambda o:o.name); print("STONE rocks",len(O)); bb=[]
for o in O:
    q=real(o); bmesh.ops.remove_doubles(q,verts=q.verts[:],dist=1e-6); todo=set(q.verts)
    if len(O)>1: bb.append(q)
    else:
        while todo:
            s=[todo.pop()]; isl=set(s)
            while s:
                for e in s.pop().link_edges:
                    for w in e.verts:
                        if w in todo: todo.discard(w); isl.add(w); s.append(w)
            if len(isl)>400: c=q.copy(); c.verts.ensure_lookup_table(); keep={v.index for v in isl}; bmesh.ops.delete(c,geom=[v for v in c.verts if v.index not in keep],context="VERTS"); bb.append(c)
for i,b in enumerate(bb[:4]): b=slim(b,220); unit(b); save(b,f"schip{i}",60)
