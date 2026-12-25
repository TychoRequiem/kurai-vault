"""blender -b --python w_check.py -- [piece...] : mesh gate. Shoots rays at every game mesh (with its body part inside) and reports back faces that can be seen (holes / flipped faces)."""
import bpy,sys,json,os,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/wardrobe';M=json.load(open(W+'/models/manifest.json'));want=sys.argv[sys.argv.index('--')+1:]
H={'Torso':(1,.5,1),'LeftArm':(.5,.5,1),'LeftLeg':(.5,.5,1),'Head':(.42,.42,.55)};D=[]
for i in range(48):z=1-2*(i+.5)/48;t=i*2.399963;D.append(Vector((math.sqrt(1-z*z)*math.cos(t),math.sqrt(1-z*z)*math.sin(t),z)))
bad=0
for n,m in M.items():
    if n.endswith('_R') or (want and n not in want and n[:-2] not in want):continue
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'{W}/models/{n}.glb');V=[];F=[]
    for o in bpy.data.objects:
        if o.type=='MESH':b=len(V);V+=[o.matrix_world@v.co for v in o.data.vertices];F+=[tuple(b+i for i in f.vertices) for f in o.data.polygons]
    nf=len(F);h=H[m['weld']];b=len(V);V+=[Vector((sx*h[0],sy*h[1],sz*h[2])) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)];F+=[tuple(b+i for i in q) for q in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    T=BVHTree.FromPolygons(V,F);lo=Vector([min(v[i] for v in V) for i in range(3)]);hi=Vector([max(v[i] for v in V) for i in range(3)]);c=(lo+hi)/2;R=(hi-lo).length/2+.1;hit=0;back={}
    for d in D:
        a=d.orthogonal().normalized();q=d.cross(a);N=44
        for i in range(N):
            for j in range(N):
                p=c-d*R*1.5+a*R*(2*(i+.5)/N-1)+q*R*(2*(j+.5)/N-1);l,nr,k,_=T.ray_cast(p,d)
                if l is None or k>=nf:continue
                hit+=1
                if nr.dot(d)>.05:key=tuple(round(x*4)/4 for x in l);back[key]=back.get(key,0)+1
    r=sum(back.values())/max(hit,1);bad+=r>.004;print('CHECK',n,m['tris'],'tris  back %.2f%%'%(100*r),sorted(back.items(),key=lambda x:-x[1])[:3] if r>.004 else '')
print('CHECK pieces over limit:',bad)
