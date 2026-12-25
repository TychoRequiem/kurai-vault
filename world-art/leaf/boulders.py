"""Five real boulders (Blender): cut faces, chamfered, broad foot that sits in the ground, moss on top through vertex colour. Closed meshes.
heavy.ps1 blender boulders.py <log> prev|export"""
import bpy, sys, os, json, math, random, numpy as np, bmesh
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from mathutils import noise as NZ, Vector
TILE['crag']=80; TX=24
def lump(seed,sx,sy,sz,n=11,rough=.05):
    random.seed(seed); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1)
    pl=[(Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))),random.uniform(.60,.84)) for a,e in ((i*2*math.pi/(n-2)+random.uniform(-.3,.3),random.uniform(-.15,.75)) for i in range(n-2))]
    pl+=[(Vector((random.uniform(-.35,.35),random.uniform(-.35,.35),1)).normalized(),random.uniform(.58,.74)),(Vector((random.uniform(-.8,.8),random.uniform(-.8,.8),.8)).normalized(),random.uniform(.62,.76))]
    for v in bm.verts:
        p=v.co.copy()
        for q,d in pl:
            k=p.dot(q)
            if k>d: p-=q*(k-d)*.93
        o=Vector((seed*3.1,0,0)); p*=1+rough*NZ.fractal(p*1.7+o,1,2,3)+.035*NZ.noise(p*5+o)
        if p.z<-.35: p.z=-.35+(p.z+.35)*.35;
        if p.z<0: p.x*=1+.10*min(1,-p.z*3); p.y*=1+.10*min(1,-p.z*3)
        v.co=Vector((p.x*sx,p.y*sy,p.z*sz))
    return bm
def make(name,parts,tris,M):
    me=bpy.data.meshes.new(name); bm=bmesh.new()
    for s,(x,y,z),(sx,sy,sz),r in parts:
        b=lump(s,sx,sy,sz); bmesh.ops.rotate(b,verts=b.verts,cent=(0,0,0),matrix=__import__('mathutils').Matrix.Rotation(r,3,'Z')); bmesh.ops.translate(b,verts=b.verts,vec=(x,y,z)); t=bpy.data.meshes.new('t'); b.to_mesh(t); b.free(); bm.from_mesh(t)
    bm.to_mesh(me); n0=len(bm.faces); bm.free(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True); m=o.modifiers.new('d','DECIMATE'); m.ratio=tris/n0; m.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d'); o.select_set(False)
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); uv=bm.loops.layers.uv.new('UV'); cl=bm.loops.layers.float_color.new('Col'); bm.normal_update(); zt=max(v.co.z for v in bm.verts); zb=min(v.co.z for v in bm.verts)
    for f in bm.faces:
        nr=f.normal; ax=2 if abs(nr.z)>.72 else 0 if abs(nr.x)>abs(nr.y) else 1
        for l in f.loops:
            p=l.vert.co; l[uv].uv=(p.x/TX+.31,p.y/TX+.17) if ax==2 else (p.y/TX*(1 if nr.x>0 else -1)+.11,p.z/TX+.4) if ax==0 else (p.x/TX*(-1 if nr.y>0 else 1)+.63,p.z/TX+.23)
            h=(p.z-zb)/(zt-zb); sh=min(1,.62+.5*h); g=max(0,min(1,(l.vert.normal.z-.62)/.25))*max(0,min(1,.55+1.6*NZ.noise(p*.33+Vector((name.__len__(),2,5))))); c=(1.0,.985,.96); gr=(.56,.80,.36); l[cl]=tuple(sh*(c[i]*(1-g)+gr[i]*g) for i in range(3))+(1,)
    op=sum(len(e.link_faces)!=2 for e in bm.edges); bm.to_mesh(o.data); print('TRI',name,len(bm.faces),'open',op); bm.free(); me=o.data; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(38)); me.color_attributes.active_color_index=me.color_attributes.find('Col'); me.color_attributes.render_color_index=me.color_attributes.find('Col'); me.materials.append(M['crag']); me.name=o.name=name+'__cliff'; return o
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=materials()
    obs=[make('rock_a',[(3,(0,0,0),(5,4.2,4.6),0)],460,M),make('rock_b',[(8,(0,0,0),(5.4,3.6,3.2),.4)],420,M),make('rock_c',[(13,(0,0,0),(4,3.7,6.2),0)],460,M),make('rock_d',[(21,(-1.6,.2,0),(4.4,3.8,4.2),.3),(34,(3.3,-1.0,-.1),(2.8,2.5,2.5),1),(40,(1.6,2.9,-.1),(2.1,1.9,1.6),2)],760,M),make('rock_e',[(55,(0,0,0),(5.6,5,2.2),0)],380,M)]
    if a[0]=='export':
        P={}
        for o in obs: v=np.array([x.co[:] for x in o.data.vertices]); lo,hi=v.min(0),v.max(0); c=(lo+hi)/2; e=hi-lo; P[o.name]=[round(float(x),4) for x in(c[0],c[2],-c[1],e[0],e[2],e[1])]
        json.dump(P,open(f'{W}/pos_boulders.json','w')); print(json.dumps(P)); export(obs,f'{W}/boulders.glb',False)
    else:
        nt=M['crag'].node_tree; bs=nt.nodes['Principled BSDF']; l=bs.inputs['Base Color'].links[0].from_socket; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; y=nt.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1; nt.links.new(l,y.inputs[6]); nt.links.new(vc.outputs[0],y.inputs[7]); nt.links.new(y.outputs[2],bs.inputs['Base Color'])
        for i,o in enumerate(obs): o.location=(i*13,0,0)
        preview(f'{W}/chk_boulders.jpg',(26,-34,14),(26,0,1),46,(1700,560))
