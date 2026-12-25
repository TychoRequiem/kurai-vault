# blender -b --python glb.py -- <out.glb> name ... : the shapes as one file for the upload, no picture inside (the picture is uploaded by itself); writes about.json: middle, size, triangles, in Roblox axes (x, z, -y)
import bpy,sys,os,json
a=sys.argv[sys.argv.index("--")+1:]; H=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); about={}
for i,k in enumerate(a[1:]):
    R=[list(map(float,l.split())) for l in open(f"{H}/tri/{k}.tri")]; at={}; V=[]; N=[]; F=[]
    for r in R:
        key=tuple(round(x,4) for x in r[:6]); 
        if key not in at: at[key]=len(V); V.append(r[:3]); N.append(r[3:6])
        F.append(at[key])
    lo=[min(v[c] for v in V) for c in range(3)]; hi=[max(v[c] for v in V) for c in range(3)]; mid=[(p+q)/2 for p,q in zip(lo,hi)]
    T=[(q,F[q],F[q+1],F[q+2]) for q in range(0,len(F),3) if len({F[q],F[q+1],F[q+2]})==3]
    me=bpy.data.meshes.new(k); me.from_pydata([[v[c]-mid[c] for c in range(3)] for v in V],[],[t[1:] for t in T]); u=me.uv_layers.new(name="UVMap")
    for n,t in enumerate(T):
        for c in range(3): u.data[3*n+c].uv=R[t[0]+c][6:8]
    me.polygons.foreach_set("use_smooth",[True]*len(T)); me.normals_split_custom_set_from_vertices(N); o=bpy.data.objects.new(k,me); bpy.context.scene.collection.objects.link(o); o.location=(i*9,0,0)
    about[k]={"mid":[round(mid[0],4),round(mid[2],4),round(-mid[1],4)],"size":[round(hi[0]-lo[0],4),round(hi[2]-lo[2],4),round(hi[1]-lo[1],4)],"tris":len(T)}
bpy.ops.export_scene.gltf(filepath=a[0],export_format="GLB",export_materials="NONE",export_animations=False)
json.dump(about,open(H+"/about.json","w")); print("GLB",os.path.getsize(a[0]),{k:v["tris"] for k,v in about.items()})
