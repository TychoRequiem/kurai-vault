"""Lighter giant and jumper trees from the uploaded meshes (trees6.glb). wood = bark + 3 branches in one visible mesh without faces nobody can see; leaf = without hidden faces.
bamboo rule: shape, outline, UVs stay. tree_light.py <log> -- names ratio[,ratio..]  -> light/<tree>_wood_<ratio>.glb, <tree>_leaf.glb, tree_light.json (centres and sizes in Roblox axes)"""
import bpy, bmesh, math, os, sys, json
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
D=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[sys.argv.index('--')+1:]; want=a[0].split(','); RAT=[float(x) for x in a[1].split(',')]; REACH=10
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.dirname(D)+'/trees6.glb')
N=140; g=math.pi*(3-5**.5); DIR=[V((math.cos(i*g)*(1-(1-2*(i+.5)/N)**2)**.5,math.sin(i*g)*(1-(1-2*(i+.5)/N)**2)**.5,1-2*(i+.5)/N)) for i in range(N)]
O={}; J=json.load(open(D+'/tree_light.json')) if os.path.exists(D+'/tree_light.json') else {}
for o in list(bpy.data.objects):
    if o.type=='MESH' and '__' in o.name: O.setdefault(o.name.split('__')[0],{})[o.name.split('__')[1]]=o
def clean(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); bmesh.ops.triangulate(bm,faces=bm.faces[:]); return bm
def pts(f):
    p=[v.co for v in f.verts]; c=(p[0]+p[1]+p[2])/3; m=[(p[i]+p[(i+1)%3])/2 for i in range(3)]; return [c]+[c.lerp(x,.85) for x in p]+[c.lerp(x,.9) for x in m]
def save(bm,name,mat,merge):
    if merge: bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0008)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); return o
def out(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.export_scene.gltf(filepath=f'{D}/{o.name}.glb',use_selection=True,export_image_format='NONE',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False)
    v=[x.co for x in o.data.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; c=[(l+h)/2 for l,h in zip(lo,hi)]; T=sum(len(p.vertices)-2 for p in o.data.polygons)
    J[o.name]=dict(c=[round(x,4) for x in(c[0],c[2],-c[1])],s=[round(x,4) for x in(hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1])],tri=T); return T
for t in want:
    B={k:clean(o) for k,o in O[t].items()}; vs=[];fs=[]
    for bm in B.values():
        bm.verts.ensure_lookup_table(); b=len(vs); vs+=[v.co.copy() for v in bm.verts]; bm.verts.index_update(); fs+=[[b+v.index for v in f.verts] for f in bm.faces]
    bv=BVHTree.FromPolygons(vs,fs); res={}
    for k,bm in B.items():
        dead=[]
        for f in bm.faces:
            f.normal_update(); n=f.normal; see=n.length<.5
            for q in pts(f):
                if see: break
                for d in DIR:
                    if d.dot(n)<.04: continue
                    h=bv.ray_cast(q+n*.02,d)
                    if h[0] is None or h[3]>REACH: see=True; break
            if see and n.z<-.9 and max(v.co.z for v in f.verts)<-1: see=False      # cap under the ground
            if not see: dead.append(f)
        res[k]=(len(bm.faces),len(dead)); bmesh.ops.delete(bm,geom=dead,context='FACES')
    leaf=save(B['leaf'],f'{t}_leaf',O[t]['leaf'].data.materials[0],False); L=out(leaf)
    w=bmesh.new()
    for k,bm in B.items():
        if k!='leaf': me=bpy.data.meshes.new('x'); bm.to_mesh(me); w.from_mesh(me)
    base=save(w,f'{t}_base',O[t]['bark'].data.materials[0],True); bb=bmesh.new(); bb.from_mesh(base.data); W0=sum(v[0] for k,v in res.items() if k!='leaf')
    probe=[q for f in bb.faces for q in pts(f)]
    for r in RAT:
        o=base.copy(); o.data=base.data.copy(); o.name=o.data.name=f'{t}_wood_{int(r*100)}'; bpy.context.scene.collection.objects.link(o)
        if r<1:
            m=o.modifiers.new('d','DECIMATE'); m.ratio=r; m.use_collapse_triangulate=True; bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.modifier_apply(modifier='d')
        o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(75))
        bm=bmesh.new(); bm.from_mesh(o.data); nb=BVHTree.FromBMesh(bm); e=sorted(nb.find_nearest(q)[3] for q in probe); T=out(o)
        print('LIGHT',t,'wood',W0,'->',T,'ratio',r,'off: half',round(e[len(e)//2],3),'99%',round(e[int(len(e)*.99)],3),'max',round(e[-1],3))
    print('LEAF',t,res['leaf'][0],'->',L,'| hidden',{k:v[1] for k,v in res.items()})
json.dump(J,open(D+'/tree_light.json','w'))