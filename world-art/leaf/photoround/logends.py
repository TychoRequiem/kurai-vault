"""Log ends: the caps of woodpile and log stack get their own flat uv (they had one single point, which renders black). Rest of the mesh unchanged."""
import bpy,os,json
D=os.path.dirname(os.path.abspath(__file__)); L=os.path.dirname(D); bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=L+'/lifekit.glb'); bpy.ops.import_scene.gltf(filepath=L+'/leafkit_3.glb')
keep=[o for o in bpy.data.objects if o.name in('woodpile__timber',)]; pos={}
for o in list(bpy.data.objects):
    if o not in keep: bpy.data.objects.remove(o)
for o in keep:
    me=o.data; uv=me.uv_layers[0].data; sc=[]; caps=[]
    for p in me.polygons:
        q=[uv[i].uv.copy() for i in p.loop_indices]; a=abs((q[1]-q[0]).cross(q[2]-q[0]))/2
        if p.area>1e-3 and a>1e-7: sc.append((a/p.area)**.5)
        n=p.normal
        if p.area>1e-4 and (a<1e-7 or (o.name=='logs__timber' and max(abs(n.x),abs(n.y),abs(n.z))>.985 and abs(n.z)<.3)): caps.append(p)
    sc.sort(); s=sc[len(sc)//2]
    print(o.name,'caps',len(caps),'uv per stud',round(s,4),'normals',{tuple(round(x,1) for x in p.normal) for p in caps})
    # every cap gets the oval year rings of the timber texture (centre .643/.60)
    key=lambda i: tuple(round(c,2) for c in me.vertices[i].co); par={}
    def fd(a):
        while par.setdefault(a,a)!=a: a=par[a]
        return a
    for p in caps:
        k=[key(i) for i in p.vertices]
        for q in k[1:]: par[fd(q)]=fd(k[0])
    grp={}
    for p in me.polygons:
        k=[key(i) for i in p.vertices]
        for q in k[1:]: par[fd(q)]=fd(k[0])
    logs_={fd(key(p.vertices[0])) for p in caps}
    for p in me.polygons:
        if abs(p.normal.y)>.985 and fd(key(p.vertices[0])) in logs_: grp.setdefault((fd(key(p.vertices[0])),round(p.normal.y)),[]).append(p)
    print(o.name,'discs',len(grp),'faces each',sorted({len(g) for g in grp.values()}))
    for g in grp.values():
        q=[me.vertices[i].co for p in g for i in p.vertices]; cx=(min(c.x for c in q)+max(c.x for c in q))/2; cz=(min(c.z for c in q)+max(c.z for c in q))/2; r=max(((c.x-cx)**2+(c.z-cz)**2)**.5 for c in q)
        for p in g:
            for l in p.loop_indices: c=me.vertices[me.loops[l].vertex_index].co; uv[l].uv=(.643+(c.x-cx)/r*.050,.600+(c.z-cz)/r*.125)
    v=[x.co for x in me.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]; pos[o.name]=[(lo[0]+hi[0])/2,(lo[2]+hi[2])/2,-(lo[1]+hi[1])/2,hi[0]-lo[0],hi[2]-lo[2],hi[1]-lo[1]]; o.select_set(True)
print('POS',json.dumps(pos)); bpy.ops.export_scene.gltf(filepath=D+'/logends.glb',use_selection=True,export_image_format='NONE',export_materials='NONE'); print('DONE')



