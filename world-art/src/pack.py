"""blender -b --python pack.py : Sculta parts -> UVs on the two atlases -> joined props/<name>.glb (+ props.blend, props.json)"""
import bpy, os, math, json, random, glob
from mathutils import Vector
W=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(W,'..','props')
STRIP={'woodA':('A',0,.28),'woodD':('A',.28,.50),'stone':('A',.50,.72),'tile':('A',.72,.88),'iron':('A',.88,1),
 'rope':('B',.42,.50),'paper':('B',.50,.66),'cloth':('B',.66,.76),'leaf':('B',.90,1)}
TILE=8.0; E=.004
bpy.ops.wm.read_factory_settings(use_empty=True)
mats={}
def tex(nt,p,cs):
    n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); n.image.colorspace_settings.name=cs; return n
for a in 'AB':
    m=bpy.data.materials.new('Atlas'+a); m.use_nodes=True; nt=m.node_tree; bs=nt.nodes['Principled BSDF']; d=f'{W}/../materials/atlas_{a.lower()}/atlas_{a.lower()}_'
    nt.links.new(tex(nt,d+'color.png','sRGB').outputs[0],bs.inputs['Base Color']); nt.links.new(tex(nt,d+'roughness.png','Non-Color').outputs[0],bs.inputs['Roughness'])
    if a=='A': nt.links.new(tex(nt,d+'metalness.png','Non-Color').outputs[0],bs.inputs['Metallic'])
    nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tex(nt,d+'normal.png','Non-Color').outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],bs.inputs['Normal']); mats[a]=m
def frame(me):
    vs=[v.co for v in me.vertices]; c=sum(vs,Vector())/len(vs); best=None
    # long axis = direction of the longest edge run that matches the overall extent, tried over world axes and edge directions
    dirs=[Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))]+[(me.vertices[e.vertices[0]].co-me.vertices[e.vertices[1]].co).normalized() for e in list(me.edges)[:160]]
    def ext(d): p=[(v-c).dot(d) for v in vs]; return max(p)-min(p)
    area={}
    for p in me.polygons: k=tuple(round(x,2) for x in p.normal); area[k]=area.get(k,0)+p.area
    n1=Vector(max(area,key=area.get)).normalized()
    cand=[d for d in dirs if abs(d.dot(n1))<.05] or dirs; a=max(cand,key=lambda d:round(ext(d),2)); n1=(n1-a*n1.dot(a)).normalized(); return a,n1,a.cross(n1),c
def uvs(o,prop,reg,part):
    me=o.data; uv=(me.uv_layers[0] if me.uv_layers else me.uv_layers.new()).data
    def put(li,u,v): uv[li].uv=(u,1-v)
    co=lambda li:me.vertices[me.loops[li].vertex_index].co
    if reg=='sign':
        for p in me.polygons:
            for li in p.loop_indices:
                q=co(li); s=1 if p.normal.x>0 else -1; put(li,(.5+s*(q.y+1.7)/1.99)/4*.98+.0025,.762+.136*(-.81-q.z)/1.5)
        return
    if reg=='curtain':
        for li in range(len(me.loops)): q=co(li); put(li,.004+.492*(q.x+2.2)/4.4,.004+.41*min(1,max(0,-q.z/2.95)))
        return
    if reg in('awning','awnflap'):
        for li in range(len(me.loops)): q=co(li); d=-q.y if reg=='awning' else 5.05+max(0,6.3-q.z); put(li,.504+.492*(q.x+4.1)/8.2,.004+.412*min(1,d/5.85))
        return
    if reg=='paper' and prop!='lantern': reg='cloth'   # flat panes: plain sheet, no lantern ribs
    a,y0,y1=STRIP[reg]; H=y1-y0
    if reg=='leaf':
        k=random.choice([0,1,2,3,4,5,6,7]); zs=[v.co.z for v in me.vertices]; z0,z1=min(zs),max(zs)
        rings=len(me.vertices)//3
        for li in range(len(me.loops)): i=me.loops[li].vertex_index; q=co(li); w=[.12,.5,.88][i%3] if len(me.vertices)%3==0 else .5; put(li,(k+w)/8,y1-E-(H-2*E)*(q.z-z0)/(z1-z0))
        return
    if (prop,part)==('barrel','body0'):
        for p in me.polygons:
            c=p.center; side=abs(p.normal.z)<.8 and math.hypot(c.x,c.y)>.82
            if side:
                ang=math.atan2(c.y,c.x); k=int(ang/math.tau*16%16); r=random.Random(k); v0=r.uniform(.05,.75); u0=r.random()
                for li in p.loop_indices:
                    q=co(li); d=(math.atan2(q.y,q.x)-ang+math.pi)%math.tau-math.pi; put(li,u0+q.z/TILE*1.3,y0+E+(H-2*E)*(v0+.16*(d/(math.tau/16)+.5)))
            else:
                for li in p.loop_indices: q=co(li); put(li,q.x/TILE*1.3,y0+H*(.5+q.y/TILE/H*.75))
        return
    if reg=='paper' and prop=='lantern':
        for p in me.polygons:
            ang=math.atan2(p.center.y,p.center.x)
            for li in p.loop_indices: q=co(li); d=(math.atan2(q.y,q.x)-ang+math.pi)%math.tau-math.pi; put(li,(ang+d)/math.tau*.5,y1-E-(H-2*E)*min(1,max(0,q.z/1.67)))
        return
    fr,n1,n2,c=frame(me)
    if reg=='rope' and ('kn' not in part):
        tor=not(prop=='rope_span' or part=='t0')
        cx=sum((v.co for v in me.vertices),Vector())/len(me.vertices)
        if tor:
            es=sorted((max(v.co[i] for v in me.vertices)-min(v.co[i] for v in me.vertices),i) for i in range(3)); ax=es[0][1]; i1,i2=[i for i in range(3) if i!=ax]; R=es[2][0]/2-es[0][0]/2
        for p in me.polygons:
            if tor:
                g=p.center-cx; A=math.atan2(g[i2],g[i1])
                for li in p.loop_indices:
                    q=co(li)-cx; d=(math.atan2(q[i2],q[i1])-A+math.pi)%math.tau-math.pi; mi=math.atan2(q[ax],math.hypot(q[i1],q[i2])-R); m0=math.atan2(g[ax],math.hypot(g[i1],g[i2])-R); mi=m0+(mi-m0+math.pi)%math.tau-math.pi
                    reps=max(1,round(math.tau*R/TILE*24))/24; put(li,(A+d)/math.tau*reps,y0+H/2+(H-2*E)*.45*mi/math.pi)
            else:
                for li in p.loop_indices: q=co(li); n=me.vertices[me.loops[li].vertex_index].normal; m=max(-1,min(1,n.z)); put(li,(q.x if prop=='rope_span' else q.x-q.y)/TILE,y0+H/2+(H-2*E)*.45*m)
        return
    u0=random.random(); ex=[0,0]
    groups={}
    for p in me.polygons:
        n=p.normal; k=max(range(3),key=lambda i:abs(n.dot((fr,n1,n2)[i]))); groups.setdefault(k,[]).append(p)
    for k,ps in groups.items():
        U,V=[(n1,n2),(fr,n2),(fr,n1)][k]; vs=[(co(li)-c).dot(V) for p in ps for li in p.loop_indices]; lo,hi=min(vs),max(vs); s=min(1/TILE,(H-2*E)/max(hi-lo,1e-4)); room=(H-2*E)-(hi-lo)*s; v0=y0+E+random.random()*max(0,room)
        for p in ps:
            for li in p.loop_indices: q=co(li)-c; put(li,u0+q.dot(U)/TILE,v0+(q.dot(V)-lo)*s)
info={}
def build(prop,name,shift=0):
    random.seed(len(prop)); before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{W}/sculta/{prop}.glb'); new=[o for o in bpy.data.objects if o not in before]
    ob=[o for o in new if o.type=='MESH']; G={}
    for o in ob: o.data=o.data.copy()
    for o in ob:
        mw=o.matrix_world.copy(); o.parent=None; o.data.transform(mw); o.matrix_world.identity()
        nm=o.name.split('.')[0]; reg,part=nm.split('__'); uvs(o,prop,reg,part)
        if reg=='sign':
            for l in o.data.uv_layers[0].data: l.uv.x+=shift/4
        at='B' if reg in('sign','curtain','awning','awnflap') else STRIP[reg][0]; o.data.materials.clear(); o.data.materials.append(mats[at])
        for p in o.data.polygons: p.material_index=0
        g='glow' if reg=='paper' else 'cloth' if reg in('curtain','awning','awnflap') else 'hard' if at=='A' else 'soft'; G.setdefault(g,[]).append(o)
    root=[]
    for g,os_ in G.items():
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active=os_[0]
        if len(os_)>1: bpy.ops.object.join()
        o=bpy.context.object; o.name=f'{name}_{g}'; o.data.name=o.name; root.append(o)
    for o in new:
        try:
            if o.type!='MESH': bpy.data.objects.remove(o)
        except ReferenceError: pass
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in root]
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{name}.glb',use_selection=True,export_image_format='NONE',export_yup=True)
    for o in root: o.data.calc_loop_triangles()
    c=bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c)
    for o in root: [k.objects.unlink(o) for k in o.users_collection]; c.objects.link(o)
    info[name]={'tris':sum(len(o.data.loop_triangles) for o in root),'nodes':[o.name for o in root]}; print('PACK',name,info[name]['tris'],[o.name.split('_')[-1] for o in root])
os.makedirs(OUT,exist_ok=True)
for f in sorted(glob.glob(f'{W}/sculta/*.glb')):
    n=os.path.basename(f)[:-4]
    if n=='sign_board': [build(n,f'sign_board_{"abcd"[i]}',i) for i in range(4)]
    else: build(n,n)
json.dump(info,open(OUT+'/props.json','w'),indent=1); bpy.ops.wm.save_as_mainfile(filepath=f'{W}/props.blend')
# contact sheet of the finished kit
import numpy as np
sc=bpy.context.scene; names=list(info); cols=6
for i,n in enumerate(names):
    obs=list(bpy.data.collections[n].objects); pts=[Vector(b) for o in obs for b in o.bound_box]; lo=Vector([min(p[k] for p in pts) for k in range(3)]); hi=Vector([max(p[k] for p in pts) for k in range(3)]); s=3.0/max((hi-lo).length*.72,.1); c=(lo+hi)/2
    for o in obs: o.scale=(s,)*3; x,y=(i%cols)*3.3,-(i//cols)*3.3; r=math.radians(-32 if not n.startswith('sign') else 55); o.rotation_euler=(0,0,0);
    from mathutils import Matrix
    M=Matrix.Translation((x,0,y))@Matrix.Rotation(math.radians(20),4,'X')@Matrix.Rotation(r,4,'Z')@Matrix.Scale(s,4)@Matrix.Translation(-c)
    for o in obs: o.matrix_world=M
rows=-(-len(names)//cols); cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); cam.data.type='ORTHO'; cam.data.ortho_scale=3.3*cols; cam.location=((cols-1)*1.65,-30,-(rows-1)*1.65); cam.rotation_euler=(math.pi/2,0,0); sc.camera=cam
for e,rot,c in((4,(50,0,-35),(1,.93,.82)),(1.2,(70,0,60),(.7,.8,1))):
    l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); l.data.energy=e; l.data.color=c; l.rotation_euler=[math.radians(v) for v in rot]; sc.collection.objects.link(l)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.25,.27,.30,1); w.node_tree.nodes['Background'].inputs[1].default_value=.9
sc.render.engine='BLENDER_EEVEE'; sc.render.resolution_x=1800; sc.render.resolution_y=int(1800*rows/cols); sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='JPEG'; sc.render.filepath=W+'/raw/kit.jpg'; bpy.ops.render.render(write_still=True); print('KIT')
