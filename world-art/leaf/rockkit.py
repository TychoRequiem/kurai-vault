"""Solid rock kit, step 2 (Blender): reduce, texture (same cliff texture scale), green tops through vertex colour, check that nothing is open, export.
gentle_blender rockkit.py <log> <prev|export> <name:tris,...> <out>"""
import bpy, sys, os, json, math, numpy as np, bmesh
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from mathutils import noise as NZ
T=80; TILE['crag']=80
def load(n,target,M):
    d=np.load(f'{W}/rock_{n}.npz'); V_=d['V']; me=bpy.data.meshes.new(n); vs=np.stack([V_[:,0],-V_[:,2],V_[:,1]],-1); me.from_pydata(vs.tolist(),[],d['Q'].tolist()); me.validate()
    for k in('occ','up'): at=me.attributes.new(k,'FLOAT','POINT'); at.data.foreach_set('value',d[k])
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True)
    m=o.modifiers.new('t','TRIANGULATE'); m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,target/(2*len(d['Q']))); m.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='t'); bpy.ops.object.modifier_apply(modifier='d'); o.select_set(False); me=o.data
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.01); bmesh.ops.dissolve_degenerate(bm,dist=.02,edges=bm.edges); op=[e for e in bm.edges if len(e.link_faces)==1]; bmesh.ops.holes_fill(bm,edges=op,sides=0) if op else None; bmesh.ops.triangulate(bm,faces=bm.faces); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); vol=bm.calc_volume(signed=True)
    if vol<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    for _ in range(8):
        oe=[e for e in bm.edges if len(e.link_faces)==1]
        if not oe: break
        bmesh.ops.collapse(bm,edges=oe); bmesh.ops.dissolve_degenerate(bm,dist=.001,edges=bm.edges); bmesh.ops.triangulate(bm,faces=bm.faces)
    op=sum(len(e.link_faces)==1 for e in bm.edges); nm=sum(len(e.link_faces)>2 for e in bm.edges)
    lo,lu=bm.verts.layers.float['occ'],bm.verts.layers.float['up']; uv=bm.loops.layers.uv.new('UV'); cl=bm.loops.layers.float_color.new('Col')
    # one projection per connected patch of similar direction keeps the texture in one piece
    for f in bm.faces:
        nr=f.normal; ax=2 if abs(nr.z)>.72 else 0 if abs(nr.x)>abs(nr.y) else 1
        for l in f.loops:
            p=l.vert.co+V((NZ.noise(l.vert.co*.011)*13,NZ.noise(l.vert.co*.011+V((40,0,0)))*13,NZ.noise(l.vert.co*.011+V((0,70,0)))*15)); p=V((p.x,p.y,p.z+.22*(p.x if ax==1 else -p.y))) if ax<2 else p; l[uv].uv=((p.x/T,p.y/T) if ax==2 else (p.y/T*(1 if nr.x>0 else -1),p.z/T) if ax==0 else (p.x/T*(-1 if nr.y>0 else 1),p.z/T))
            q=l.vert[lo]; up=l.vert[lu]; p=l.vert.co; sh=max(.46,min(1.0,1.46-q*.98))*(1+.17*(NZ.fractal(V((p.x*.017,p.y*.017,p.z*.024)),1,2,2)-.1)); g=max(0,min(1,(up-.60)/.25))*max(0,min(1,(p.z-4)/8)); sh=min(1,sh); c=(1.0,.985,.96); gr=(.60,.88,.36); l[cl]=tuple(sh*(c[i]*(1-g)+gr[i]*g) for i in range(3))+(1,)
    bm.to_mesh(me); t=len(bm.faces); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(46)); me.color_attributes.active_color_index=me.color_attributes.find('Col'); me.color_attributes.render_color_index=me.color_attributes.find('Col')
    [me.attributes.remove(me.attributes[k]) for k in('occ','up') if k in me.attributes]; me.materials.append(M['crag']); me.name=n+'__cliff'; o.name=me.name; print('TRI',n,t,'open',op,'multi',nm,'vol',round(vol)); return o
def chunks(o,xs,ys,zs,M,keepz=None):
    '''cut a closed body into closed chunks (collision then follows the visible rock). xs = across, ys = depth (blender y), zs = height'''
    import itertools; out=[]; B=1e4; I=lambda c:list(zip([-B]+list(c),list(c)+[B])); n=o.name.split('__')[0]
    for i,((x0,x1),(z0,z1)) in enumerate(itertools.product(I(xs),I(zs))):
        for j,(y0,y1) in enumerate(I(ys) if keepz is None or z1<=keepz else [(-B,B)]):
            bm=bmesh.new(); bm.from_mesh(o.data)
            for co,no in(((x0,0,0),(-1,0,0)),((x1,0,0),(1,0,0)),((0,y0,0),(0,-1,0)),((0,y1,0),(0,1,0)),((0,0,z0),(0,0,-1)),((0,0,z1),(0,0,1))):
                if abs(sum(co))>=B: continue
                bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=.004,plane_co=co,plane_no=no,clear_outer=True); oe=[e for e in bm.edges if len(e.link_faces)==1]
                if oe: bmesh.ops.holes_fill(bm,edges=oe,sides=0)
            bmesh.ops.triangulate(bm,faces=bm.faces); bmesh.ops.dissolve_degenerate(bm,dist=.003,edges=bm.edges)
            for _ in range(6):
                oe=[e for e in bm.edges if len(e.link_faces)==1]
                if not oe: break
                bmesh.ops.holes_fill(bm,edges=oe,sides=0); bmesh.ops.triangulate(bm,faces=bm.faces); oe=[e for e in bm.edges if len(e.link_faces)==1]
                if oe: bmesh.ops.collapse(bm,edges=oe)
            if len(bm.faces)<12 or abs(bm.calc_volume())<60: bm.free(); continue
            op=sum(len(e.link_faces)==1 for e in bm.edges); me=bpy.data.meshes.new(f'{n}_{i}{j}__cliff'); bm.to_mesh(me); t=len(bm.faces); bm.free(); me.materials.append(M['crag']); q=bpy.data.objects.new(me.name,me); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(46)); me.color_attributes.active_color_index=me.color_attributes.find('Col'); me.color_attributes.render_color_index=me.color_attributes.find('Col'); bpy.context.scene.collection.objects.link(q); out.append(q); print('CH',me.name,t,'open',op)
    return out
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M=materials(); obs=[load(*(lambda q:(q[0],int(q[1])))(s.split(':')),M) for s in a[1].split(',')]
    if a[0]=='export' and 'chunk' in a:
        full=[o for o in obs if o.name.startswith('ridge')]; cut=[]
        for o in obs: cut+=chunks(o,(-30,30),(0,),(17,),M,keepz=17) if o.name.startswith('ridge') else chunks(o,(),(445,515),(62,128),M)
        obs=full+cut
    if a[0]=='export':
        P={}
        for o in obs: v=np.array([x.co[:] for x in o.data.vertices]); lo,hi=v.min(0),v.max(0); c=(lo+hi)/2; e=hi-lo; P[o.name]=[round(float(x),4) for x in(c[0],c[2],-c[1],e[0],e[2],e[1])]
        json.dump(P,open(f'{W}/pos_{a[2]}.json','w')); export(obs,f'{W}/{a[2]}.glb',False)
    else:
        nt=M['crag'].node_tree; bs=nt.nodes['Principled BSDF']; l=bs.inputs['Base Color'].links[0].from_socket; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; y=nt.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1; nt.links.new(l,y.inputs[6]); nt.links.new(vc.outputs[0],y.inputs[7]); nt.links.new(y.outputs[2],bs.inputs['Base Color'])
        if a[2]=='row':
            for i,o in enumerate(obs): o.location=(i*170,0,0)
            w=(len(obs)-1)*170; preview(f'{W}/chk_rock_row.jpg',(w/2-60,-430,190),(w/2,0,50),30,(1700,620)); preview(f'{W}/chk_rock_rowb.jpg',(w/2+60,430,240),(w/2,0,50),30,(1700,620))
        else:
            for i,(c,k) in enumerate((((60,-40,60),(0,430,110)),((-560,60,300),(0,470,80)),((334,514,194),(0,490,100)),((40,900,260),(0,480,90)))): preview(f'{W}/chk_mtn_{i}.jpg',c,k,24 if i!=1 else 30,(1100,640))
