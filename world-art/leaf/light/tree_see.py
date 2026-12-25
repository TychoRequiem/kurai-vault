"""How much of each tree can never be seen: rays from every face of the uploaded trees (trees6.glb). hidden = no ray gets out; near = no ray longer than 12 studs"""
import bpy, math, os, sys, json
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
D=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.dirname(D)+'/trees6.glb')
N=96; g=math.pi*(3-5**.5); DIR=[V((math.cos(i*g)*(1-(1-2*(i+.5)/N)**2)**.5,math.sin(i*g)*(1-(1-2*(i+.5)/N)**2)**.5,1-2*(i+.5)/N)) for i in range(N)]
O={}
for o in bpy.data.objects:
    if o.type=='MESH' and '__' in o.name: O.setdefault(o.name.split('__')[0],[]).append(o)
for t,obs in sorted(O.items()):
    if not t.startswith(('giant','jumper')): continue
    vs=[];fs=[];own=[]
    for o in obs:
        b=len(vs); M=o.matrix_world; vs+=[M@v.co for v in o.data.vertices]
        for p in o.data.polygons: fs.append([b+i for i in p.vertices]); own.append(o.name.split('__')[1])
    bv=BVHTree.FromPolygons(vs,fs); r={}
    for f,w in zip(fs,own):
        p=[vs[i] for i in f]; c=sum(p,V())/len(p); n=(p[1]-p[0]).cross(p[2]-p[0]); a=n.length/2; e=r.setdefault(w,[0,0,0,0,0])
        if a<1e-9: e[4]+=len(f)-2; continue
        n.normalize(); far=0
        for q in [c]+[c.lerp(x,.82) for x in p]:
            for d in DIR:
                if d.dot(n)<.05: continue
                h=bv.ray_cast(q+n*.02,d); far=max(far,h[3] if h[0] is not None else 1e9)
                if far>1e8: break
            if far>1e8: break
        T=len(f)-2; e[0]+=T
        if far<1e8: e[1]+=T
        if far<12: e[2]+=T
        if n.z<-.9 and c.z<-.5: e[3]+=T
    print('SEE',t,{k:dict(tri=v[0],hidden=v[1],near=v[2],basecap=v[3],zero=v[4]) for k,v in r.items()})