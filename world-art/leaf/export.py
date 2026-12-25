"""blender -b --python-use-system-env --python export.py -- <out.glb> <images 0/1> <names,comma> [props,comma] [swatch]"""
from env import *
import sys, json
a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=mats2(); obs=[]
for n,os_ in make([x for x in a[2].split(',') if x and x!='-'],M).items(): obs+=os_; print('TRI',n,sum(tris(os_).values()),max(tris(os_).values()))
if len(a)>3 and a[3]!='-':
    want=a[3].split(',')
    with bpy.data.libraries.load(os.path.join(os.path.dirname(W),'src','props.blend')) as (s,d): d.objects=[o for o in s.objects if o.rsplit('_',1)[0] in want]
    for o in d.objects:
        bpy.context.scene.collection.objects.link(o); o.parent=None; o.matrix_world=Matrix.Identity(4); at='AtlasA' if 'AtlasA' in o.data.materials[0].name else 'AtlasB'; o.data.materials[0]=M[at]; n,g=o.name.rsplit('_',1); o.name=o.data.name=f'p_{n}__{at}{"G" if g=="glow" else "C" if g=="cloth" else ""}'; obs.append(o)
if 'swatch' in a:
    for m in('cobble','dirt','cliff','bark'):
        k=Kit('swatch_'+m); k.quad(m,[(0,0,0),(4,0,0),(4,0,4),(0,0,4)]); obs+=k.build(M)
P=json.load(open(W+'/pos.json')) if os.path.exists(W+'/pos.json') else {}
for o in obs:
    v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]
    P[o.name]=[round(x,4) for x in (c[0],c[2],-c[1],hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])]
json.dump(P,open(W+'/pos.json','w'))
export(obs,W+'/'+a[0],a[1]=='1')
