"""Ends of the fire wood at the houses (detailkit) get the oval year rings of the timber texture; they had one single uv point = black. Shape unchanged."""
import bpy,os,json
D=os.path.dirname(os.path.abspath(__file__)); L=os.path.dirname(D); bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=L+'/detailkit.glb'); want=('x_home__timber','x_shop__timber','x_townhouse__timber'); keep=[bpy.data.objects[n] for n in want]
for o in list(bpy.data.objects):
    if o not in keep: bpy.data.objects.remove(o)
for o in keep:
    me=o.data; uv=me.uv_layers[0].data; caps=[]
    for p in me.polygons:
        q=[uv[i].uv.copy() for i in p.loop_indices]
        if p.area>1e-3 and max(abs((q[i]-q[0]).cross(q[i+1]-q[0])) for i in range(1,len(q)-1))<2e-7: caps.append(p)
    key=lambda i: tuple(round(c,2) for c in me.vertices[i].co); par={}
    def fd(a):
        while par.setdefault(a,a)!=a: a=par[a]
        return a
    for p in me.polygons:
        k=[key(i) for i in p.vertices]
        for q in k[1:]: par[fd(q)]=fd(k[0])
    grp={}
    for p in caps: grp.setdefault((fd(key(p.vertices[0])),tuple(round(x) for x in p.normal*1.2)),[p.normal.copy(),[]])
    for p in me.polygons:
        r=fd(key(p.vertices[0]))
        for (a,_),g in grp.items():
            if a==r and p.normal.dot(g[0])>.985: g[1].append(p)
    long_=0
    for n,g in grp.values():
        t=n.orthogonal().normalized() if abs(n.z)>.9 else n.cross((0,0,1)).normalized(); b=n.cross(t)
        q=[me.vertices[i].co for p in g for i in p.vertices]; U=[c.dot(t) for c in q]; V=[c.dot(b) for c in q]; cu=(min(U)+max(U))/2; cv=(min(V)+max(V))/2; ru=max(max(U)-cu,1e-3); rv=max(max(V)-cv,1e-3)
        lg=max(ru,rv)/min(ru,rv)>1.8; long_+=lg; r=max(ru,rv)
        for p in g:
            for l in p.loop_indices:
                c=me.vertices[me.loops[l].vertex_index].co; x=(c.dot(t)-cu); y=(c.dot(b)-cv)
                if lg and ru>rv: x,y=y,x
                uv[l].uv=(.643+x/(min(ru,rv) if lg else r)*.045,.600+y/r*(.125 if not lg else min(.12,r*.145)))
    print(o.name,'caps',len(caps),'discs',len(grp),'long',long_); o.select_set(True)
bpy.ops.export_scene.gltf(filepath=D+'/houselogs.glb',use_selection=True,export_image_format='NONE',export_materials='NONE'); print('DONE')
