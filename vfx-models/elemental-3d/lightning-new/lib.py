# Shared stage and lightning kit for the look test. 1 unit = 1 stud. Caster at 0,0 looks to +Y, target at (0,25,0), camera behind.
import bpy,math,os,sys,random
import numpy as np
from mathutils import Vector as V, Matrix as M
HERE=os.path.dirname(os.path.abspath(__file__)); TEX=os.path.join(HERE,"tex"); T=V((0,25,0))
CAM=V((3.9,-11.2,7.6)); LOOK=V((1.7,25,11.2)); FOV=70
def ss(a,b,x): u=min(1,max(0,(x-a)/(b-a))); return u*u*(3-2*u)
def lerp(a,b,t): return a+(b-a)*t
MATS={}; TRI={}
# ---------- materials
def nt_(name,blend=False,cull=False):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; n.nodes.clear()
    if blend: m.surface_render_method='BLENDED'; m.use_transparency_overlap=True
    m.use_backface_culling=cull; m.use_backface_culling_shadow=False; return m,n
def glow_mat(name,cull=False,alpha=True,tex=None):
    """emission from point colour 'c' (rgb already in light units) with alpha 'c'.a; tex = soft across falloff on uv.x"""
    m,n=nt_(name,alpha,cull); N=n.nodes.new; L=n.links.new; a=N('ShaderNodeVertexColor'); a.layer_name='c'; e=N('ShaderNodeEmission'); L(a.outputs[0],e.inputs[0]); o=N('ShaderNodeOutputMaterial')
    if not alpha: L(e.outputs[0],o.inputs[0]); return m
    t=N('ShaderNodeBsdfTransparent'); x=N('ShaderNodeMixShader'); L(t.outputs[0],x.inputs[1]); L(e.outputs[0],x.inputs[2]); al=a.outputs[1]
    if tex=='soft':
        u=N('ShaderNodeUVMap'); s=N('ShaderNodeSeparateXYZ'); L(u.outputs[0],s.inputs[0]); f=N('ShaderNodeMath'); f.operation='ABSOLUTE'; L(s.outputs[0],f.inputs[0]); g=N('ShaderNodeMapRange'); g.interpolation_type='LINEAR'; L(f.outputs[0],g.inputs[0]); g.inputs[1].default_value=1; g.inputs[2].default_value=0; g.inputs[3].default_value=0; g.inputs[4].default_value=1
        p=N('ShaderNodeMath'); p.operation='POWER'; L(g.outputs[0],p.inputs[0]); p.inputs[1].default_value=2.2; q=N('ShaderNodeMath'); q.operation='MULTIPLY'; L(p.outputs[0],q.inputs[0]); L(al,q.inputs[1]); al=q.outputs[0]
    elif tex=='ball':
        u=N('ShaderNodeUVMap'); s=N('ShaderNodeVectorMath'); s.operation='LENGTH'; L(u.outputs[0],s.inputs[0]); g=N('ShaderNodeMapRange'); L(s.outputs[1],g.inputs[0]); g.inputs[1].default_value=1; g.inputs[2].default_value=0; p=N('ShaderNodeMath'); p.operation='POWER'; L(g.outputs[0],p.inputs[0]); p.inputs[1].default_value=2.4; q=N('ShaderNodeMath'); q.operation='MULTIPLY'; L(p.outputs[0],q.inputs[0]); L(al,q.inputs[1]); al=q.outputs[0]
    elif tex:
        i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.join(TEX,tex)); i.image.colorspace_settings.name='Non-Color'; i.extension='CLIP'; u=N('ShaderNodeUVMap'); L(u.outputs[0],i.inputs[0]); q=N('ShaderNodeMath'); q.operation='MULTIPLY'; L(i.outputs[1],q.inputs[0]); L(al,q.inputs[1]); al=q.outputs[0]
    L(al,x.inputs[0]); L(x.outputs[0],o.inputs[0]); return m
def puff_mat():
    """smoke card: 'c' = dark colour, 'd' = lit colour, mixed by the puff picture"""
    m,n=nt_('puff',True); N=n.nodes.new; L=n.links.new; i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.join(TEX,'puff.png')); i.image.colorspace_settings.name='Non-Color'; i.extension='CLIP'; u=N('ShaderNodeUVMap'); L(u.outputs[0],i.inputs[0])
    a=N('ShaderNodeVertexColor'); a.layer_name='c'; b=N('ShaderNodeVertexColor'); b.layer_name='d'; x=N('ShaderNodeMix'); x.data_type='RGBA'; s=N('ShaderNodeSeparateColor'); L(i.outputs[0],s.inputs[0]); L(s.outputs[0],x.inputs[0]); L(a.outputs[0],x.inputs[6]); L(b.outputs[0],x.inputs[7])
    e=N('ShaderNodeEmission'); L(x.outputs[2],e.inputs[0]); t=N('ShaderNodeBsdfTransparent'); q=N('ShaderNodeMath'); q.operation='MULTIPLY'; L(i.outputs[1],q.inputs[0]); L(a.outputs[1],q.inputs[1]); w=N('ShaderNodeMixShader'); L(q.outputs[0],w.inputs[0]); L(t.outputs[0],w.inputs[1]); L(e.outputs[0],w.inputs[2]); o=N('ShaderNodeOutputMaterial'); L(w.outputs[0],o.inputs[0]); return m
def brush_mat():
    """ink ribbon: 'c' rgb = colour, 'c'.a = how far it is eroded (0 wet, 1 gone); sheen from 'd'"""
    m,n=nt_('brush',True); N=n.nodes.new; L=n.links.new; i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.join(TEX,'brush.png')); i.image.colorspace_settings.name='Non-Color'; i.extension='EXTEND'; u=N('ShaderNodeUVMap'); L(u.outputs[0],i.inputs[0]); s=N('ShaderNodeSeparateColor'); L(i.outputs[0],s.inputs[0])
    a=N('ShaderNodeVertexColor'); a.layer_name='c'; b=N('ShaderNodeVertexColor'); b.layer_name='d'; x=N('ShaderNodeMix'); x.data_type='RGBA'; g=N('ShaderNodeMapRange'); L(s.outputs[0],g.inputs[0]); g.inputs[1].default_value=.35; g.inputs[2].default_value=.85; L(g.outputs[0],x.inputs[0]); L(b.outputs[0],x.inputs[6]); L(a.outputs[0],x.inputs[7])
    d=N('ShaderNodeMath'); d.operation='SUBTRACT'; L(s.outputs[0],d.inputs[0]); L(a.outputs[1],d.inputs[1]); r=N('ShaderNodeMapRange'); L(d.outputs[0],r.inputs[0]); r.inputs[1].default_value=0; r.inputs[2].default_value=.05; q=N('ShaderNodeMath'); q.operation='MULTIPLY'; L(r.outputs[0],q.inputs[0]); L(i.outputs[1],q.inputs[1])
    e=N('ShaderNodeEmission'); L(x.outputs[2],e.inputs[0]); t=N('ShaderNodeBsdfTransparent'); w=N('ShaderNodeMixShader'); L(q.outputs[0],w.inputs[0]); L(t.outputs[0],w.inputs[1]); L(e.outputs[0],w.inputs[2]); o=N('ShaderNodeOutputMaterial'); L(w.outputs[0],o.inputs[0]); return m
def strokes(name,items):
    """brush ribbons facing the camera; item (points, half widths, erosion list, rgb, sheen rgb, flip)"""
    v=[];f=[];c=[];d=[];uv=[]
    for P,W,E,col,sh,fl in items:
        n=len(P); b=len(v)
        for i in range(n):
            t=P[min(n-1,i+1)]-P[max(0,i-1)]; s=t.cross(CAM-P[i]); s=s.normalized() if s.length>1e-5 else V((1,0,0))
            for k in range(3): v.append(P[i]+s*W[i]*(1-k)); uv.append((.02+.96*i/(n-1),k/2 if fl else 1-k/2)); c.append((*col,E[i])); d.append((*sh,1))
        for i in range(n-1): a=b+i*3; f+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    return mesh(name,v,f,MATS['brush'],c,uv,d)
def plain(name,col,rough=.85,scale=0,col2=None,brick=None):
    m,n=nt_(name); N=n.nodes.new; L=n.links.new; p=N('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; o=N('ShaderNodeOutputMaterial'); L(p.outputs[0],o.inputs[0])
    if scale:
        g=N('ShaderNodeNewGeometry'); t=N('ShaderNodeTexNoise'); L(g.outputs[0],t.inputs['Vector']); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=5; x=N('ShaderNodeMix'); x.data_type='RGBA'; L(t.outputs[0],x.inputs[0]); x.inputs[6].default_value=(*[c*.72 for c in col],1); x.inputs[7].default_value=(*(col2 or [c*1.3 for c in col]),1); c=x.outputs[2]
        if brick:
            b=N('ShaderNodeTexBrick'); L(g.outputs[0],b.inputs['Vector']); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=brick[0]; b.inputs['Row Height'].default_value=brick[1]; b.inputs['Mortar Size'].default_value=.06; b.inputs['Color1'].default_value=(1,1,1,1); b.inputs['Color2'].default_value=(.8,.8,.82,1); b.inputs['Mortar'].default_value=(.42,.4,.4,1); y=N('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1; L(c,y.inputs[6]); L(b.outputs[0],y.inputs[7]); c=y.outputs[2]
        L(c,p.inputs['Base Color'])
    return m
# ---------- mesh helpers
FX=[]
def mesh(name,v,f,mat,col=None,uv=None,col2=None,fx=True,smooth=False):
    if not len(v): return None
    org=V((0,0,0))
    if fx: org=CAM+(LOOK-CAM).normalized()*(400-3*len(FX)); v=[V(q)-org for q in v]     # made later = drawn in front
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v],[],f); me.materials.append(mat)
    for k,c in (('c',col),('d',col2)):
        if c is not None: me.color_attributes.new(k,'FLOAT_COLOR','POINT').data.foreach_set('color',np.array(c,np.float32).ravel())
    if uv is not None:
        l=me.uv_layers.new(name='UVMap'); idx=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',idx); l.data.foreach_set('uv',np.array(uv,np.float32)[idx].ravel())
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); o.location=org; bpy.context.scene.collection.objects.link(o); o.visible_shadow=not fx
    if fx: FX.append(o); TRI[name]=TRI.get(name,0)+sum(len(p)-2 for p in f)
    return o
def rvec(r):
    while 1:
        v=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))
        if .1<v.length<1: return v.normalized()
def jag(a,b,lv,amp,r,decay=.56):
    """angular lightning line from a to b: uneven midpoint splits in 3D"""
    P=[V(a),V(b)]; A=amp*(P[1]-P[0]).length
    for k in range(lv):
        Q=[P[0]]
        for i in range(len(P)-1):
            d=P[i+1]-P[i]; t=r.uniform(.34,.66); o=rvec(r); o=o-d.normalized()*o.dot(d.normalized()); o=o.normalized() if o.length>1e-3 else V((1,0,0)); Q+= [P[i]+d*t+o*A*r.uniform(.45,1.),P[i+1]]
        P=Q; A*=decay
    return P
def poly(P,s):
    """point at 0..1 of a list of points"""
    x=s*(len(P)-1); i=min(len(P)-2,int(x)); return P[i].lerp(P[i+1],x-i)
class Bolt:
    """collects (points, radii, heat) and writes core + two outline hulls + soft halo ribbons"""
    def __init__(s,seed): s.r=random.Random(seed); s.L=[]
    def add(s,P,R,heat=1.): s.L.append((P,R,heat)); return P
    def line(s,a,b,r0,r1,lv=4,amp=.12,heat=1.,p=1.,cut=None):
        P=jag(a,b,lv,amp,s.r); n=len(P)-1; R=[lerp(r0,r1,(i/n)**p)*s.r.uniform(.72,1.25) for i in range(n+1)]
        if cut: i0,i1=int(cut[0]*n),max(int(cut[0]*n)+2,int(cut[1]*n)); P,R=P[i0:i1+1],R[i0:i1+1]; R[0]*=.1
        R[-1]*=.05; s.L.append((P,R,heat)); return P
    def fork(s,a,d,L,r,lv=0,heat=.9,kids=2,droop=.25):
        """side branch with twigs; thick at the root, needle at the tip"""
        d=V(d).normalized(); b=a+(d+V((0,0,-droop))).normalized()*L; P=jag(a,b,3 if L>3.2 else 2,.15,s.r); n=len(P)-1
        s.L.append((P,[r*(1-(i/n))**1.15+.045 if i<n else .01 for i in range(n+1)],heat))
        if lv<(2 if L>5 else 1):
            for k in range(kids if lv==0 else s.r.randint(0,1)):
                t=s.r.uniform(.2,.8); q=poly(P,t); dd=(d+rvec(s.r)*.95+V((0,0,-.15))).normalized(); s.fork(q,dd,L*s.r.uniform(.28,.55)*(1.15-t*.5),r*(1-t)**.8*.72+.03,lv+1,heat*.85,kids,droop)
        return P
    def build(s,name,I=1.,sides=5,halo=3.2,ha=.30,white=1.,hull=(.10,.26),core=(1.,1.,1.),deep=(.006,.055,.62),mid=(.03,.42,1.9)):
        for tag,k,add,flip in (('core',1,0,False),('mid',1.25,hull[0],True),('deep',1.45,hull[1],True)):
            v=[];f=[];c=[]
            for P,R,h in s.L:
                n=len(P);
                if n<2: continue
                
                if tag=='mid' and max(R)<.2: continue
                sides=4 if max(R)>.42 else 3
                t0=(P[1]-P[0]).normalized(); u=t0.orthogonal().normalized(); base=len(v)
                for i in range(n):
                    t=((P[min(n-1,i+1)]-P[i]).normalized() if i<n-1 else V((0,0,0)))+((P[i]-P[i-1]).normalized() if i else V((0,0,0))); t=t.normalized() if t.length>1e-4 else t0
                    u=(u-t*u.dot(t)).normalized(); w=t.cross(u); q=P[i]
                    if i==0: q=q-t*add*(k>1)*.8
                    if i==n-1: q=q+t*add*(k>1)*1.6
                    ad=add*(.25+.75*min(1,R[i]/.28)); rr=R[i]*k+ad if 0<i<n-1 else R[i]*k+ad*.35
                    hot=min(1,R[i]/.30)
                    for j in range(sides):
                        a=2*math.pi*j/sides; v.append(q+(u*math.cos(a)+w*math.sin(a))*rr)
                        if tag=='core': col=[lerp(x,y,hot)*I*(.55+.45*h) for x,y in zip((.42,1.05,2.0),(core[0]*2.1*white,core[1]*2.3*white,core[2]*2.7*white))]
                        else: col=[x*I*(.5+.5*h) for x in (mid if tag=='mid' else deep)]
                        c.append((*col,1))
                for i in range(n-1):
                    for j in range(sides):
                        a,b=base+i*sides+j,base+i*sides+(j+1)%sides; q=(a,b,b+sides,a+sides); f.append(q[::-1] if flip else q)
                f.append(tuple(range(base,base+sides))[::1 if flip else -1]); e=base+(n-1)*sides; f.append(tuple(range(e,e+sides))[::-1 if flip else 1])
            mesh(f"{name}-{tag}",v,f,MATS['solid'],c)
        if ha>0: ribbons(name+'-halo',[(P,[max(.35,r*halo+.35)*1.6 for r in R],(.02,.20,1.35,ha*h*min(1,.35+max(R)/.5))) for P,R,h in s.L if len(P)>1 and max(R)>.07],'soft')
def ribbons(name,items,mat):
    """camera-facing strips = Roblox beams; item (points, half widths, rgba)"""
    v=[];f=[];c=[];uv=[]
    for P,W,col in items:
        n=len(P); b=len(v)
        for i in range(n):
            t=P[min(n-1,i+1)]-P[max(0,i-1)]; s=t.cross(CAM-P[i]); s=s.normalized() if s.length>1e-5 else V((1,0,0)); e=0 if i in(0,n-1) else 1
            v+=[P[i]+s*W[i],P[i],P[i]-s*W[i]]; uv+=[(1,i/(n-1)),(0,i/(n-1)),(-1,i/(n-1))]; c+=[(*col[:3],col[3]*(.0 if e==0 else 1))]*3
        for i in range(n-1):
            a=b+i*3; f+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    return mesh(name,v,f,MATS[mat],c,uv)
def cards(name,items,mat):
    """billboards; item (pos,size,rot,rgba dark,rgb lit or None). sorted far to near"""
    q=(LOOK-CAM).to_track_quat('-Z','Y').to_matrix(); X,Y=q@V((1,0,0)),q@V((0,1,0)); v=[];f=[];c=[];d=[];uv=[]
    lo=1. if mat=='ball' else 0.
    for p,s,rot,col,lit in sorted(items,key=lambda i:-(V(i[0])-CAM).length):
        sx,sy=(s if isinstance(s,tuple) else (s,s)); b=len(v); ca,sa=math.cos(rot),math.sin(rot)
        for x,y in ((-1,-1),(1,-1),(1,1),(-1,1)): v.append(V(p)+X*(x*sx*ca-y*sy*sa)+Y*(x*sx*sa+y*sy*ca)); uv.append((x,y) if lo else ((x+1)/2,(y+1)/2)); c.append(col); d.append((*(lit or col[:3]),1))
        f.append((b,b+1,b+2,b+3))
    return mesh(name,v,f,MATS[mat],c,uv,d)
def decal(name,mat,p,size,col,rot=0,z=.04):
    a,b=math.cos(rot)*size,math.sin(rot)*size; return mesh(name,[V((p[0]+x*a-y*b,p[1]+x*b+y*a,z)) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],MATS[mat],[col]*4,[(0,0),(1,0),(1,1),(0,1)])
def shards(name,items,mat='rock'):
    """thrown stones: (pos,size,seed)"""
    v=[];f=[]
    for p,s,sd in items:
        r=random.Random(sd); b=len(v); e=[rvec(r) for _ in range(3)]
        for i in range(3): a=2.09*i; v.append(V(p)+V((math.cos(a),math.sin(a),0))*s*r.uniform(.6,1.2)+e[0]*s*.3);
        for i in range(3): a=2.09*i+.5; v.append(V(p)+V((math.cos(a),math.sin(a),0))*s*r.uniform(.4,.9)+V((0,0,s*r.uniform(.6,1.2)))+e[1]*s*.3)
        f+=[(b+2,b+1,b),(b+3,b+4,b+5)]+[(b+i,b+(i+1)%3,b+3+(i+1)%3,b+3+i) for i in range(3)]
    o=mesh(name,v,f,MATS[mat],fx=True);
    if o: o.visible_shadow=True
    return o
def light(p,e,rad=1.5,col=(.32,.56,1.)):
    l=bpy.data.lights.new('fx','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=rad; o=bpy.data.objects.new('fx',l); o.location=p; bpy.context.scene.collection.objects.link(o); FX.append(o); return o
# ---------- stage
BODY={}
def box(name,sz,mat,p=(0,0,0),bev=.06):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.name=name; o.scale=sz; bpy.ops.object.transform_apply(scale=True,location=False); o.location=p; o.data.materials.append(mat)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    return o
def stage(night,w=960,h=540,samples=16):
    bpy.ops.wm.read_factory_settings(use_empty=True); FX.clear(); MATS.clear(); BODY.clear(); sc=bpy.context.scene; sc.render.engine='BLENDER_EEVEE'; sc.eevee.taa_render_samples=samples; sc.eevee.use_raytracing=False
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='16'; sc.view_settings.view_transform='Standard'
    c=bpy.data.cameras.new('c'); c.sensor_fit='VERTICAL'; c.angle=math.radians(FOV); c.clip_end=900; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=CAM; o.rotation_euler=(LOOK-CAM).to_track_quat('-Z','Y').to_euler(); sc.camera=o
    MATS.update(solid=glow_mat('solid',True,False),soft=glow_mat('soft',tex='soft'),ball=glow_mat('ball',tex='ball'),cracks=glow_mat('cracks',tex='cracks.png'),splat=glow_mat('splat',tex='splat.png'),puff=puff_mat(),brush=brush_mat(),rock=plain('rock',(.13,.115,.11)))
    # sky
    W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; n=W.node_tree; N=n.nodes.new; L=n.links.new; bg=n.nodes['Background']; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sp.inputs[0]); r=N('ShaderNodeValToRGB'); L(sp.outputs[2],r.inputs[0]); e=r.color_ramp.elements
    e[0].position=.0; e[1].position=.55; e[0].color,e[1].color=((.010,.022,.055,1),(.002,.004,.013,1)) if night else ((.42,.60,.80,1),(.10,.27,.60,1))
    mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,1.6,7); L(tc.outputs['Generated'],mp.inputs[0]); t=N('ShaderNodeTexNoise'); L(mp.outputs[0],t.inputs['Vector']); t.inputs['Scale'].default_value=1.7; t.inputs['Detail'].default_value=6; k=N('ShaderNodeMapRange'); L(t.outputs[0],k.inputs[0]); k.inputs[1].default_value=.52; k.inputs[2].default_value=.72; k.inputs[4].default_value=.55
    x=N('ShaderNodeMix'); x.data_type='RGBA'; L(k.outputs[0],x.inputs[0]); L(r.outputs[0],x.inputs[6]); x.inputs[7].default_value=(.03,.035,.055,1) if night else (.72,.74,.78,1); L(x.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=1.
    lp=N('ShaderNodeLightPath'); mr=N('ShaderNodeMapRange'); L(lp.outputs['Is Camera Ray'],mr.inputs[0]); mr.inputs[3].default_value=3. if night else .85; mr.inputs[4].default_value=1.; L(mr.outputs[0],bg.inputs[1])
    s=bpy.data.lights.new('sun','SUN'); s.energy=.22 if night else 2.6; s.color=(.55,.7,1) if night else (1,.93,.82); s.angle=.02; o=bpy.data.objects.new('sun',s); sc.collection.objects.link(o); o.rotation_euler=V((-.55,-.35,.9)).to_track_quat('Z','Y').to_euler()
    # street
    g=plain('ground',(.19,.145,.115),.9,.35,(.29,.23,.185),(3.4,2.3)); bpy.ops.mesh.primitive_plane_add(size=1000); bpy.context.object.data.materials.append(g)
    wall=plain('wall',(.44,.38,.31),.9,.8); wood=plain('wood',(.10,.065,.05),.8,1.5); roof=plain('roof',(.075,.085,.12),.7,1.2); r=random.Random(4)
    for sd in (-1,1):
        y=6
        while y<120:
            d=r.uniform(13,18); hh=r.uniform(8.5,12.5); x=sd*(24+r.uniform(0,2)); box('h',(12,d-1,hh),wall,(x+sd*6,y+d/2,hh/2),0)
            for q in range(4): box('p',(.5,.5,hh),wood,(x-sd*.1,y+.7+q*(d-2.4)/3,hh/2),0)
            box('b',(.4,d-1,.5),wood,(x-sd*.1,y+d/2,hh*.55),0); me=bpy.data.meshes.new('r'); a=x-sd*2.2; b_=x+sd*14; z=hh-.3; Y0,Y1=y-.6,y+d+.1; me.from_pydata([(a,Y0,z),(b_,Y0,z),(b_,Y1,z),(a,Y1,z),((a+b_)/2,Y0,z+4.6),((a+b_)/2,Y1,z+4.6),(a,Y0,z-.4),(a,Y1,z-.4)],[],[(0,3,5,4),(1,4,5,2),(0,4,1),(3,2,5),(0,6,7,3)]); o=bpy.data.objects.new('r',me); sc.collection.objects.link(o); me.materials.append(roof); y+=d
    # R6 stand-in
    cl=plain('cl',(.035,.045,.075),.8,2.); sk=plain('sk',(.50,.31,.21),.6); vs=plain('vs',(.10,.12,.10),.8,2.); hr=plain('hr',(.02,.02,.026),.5)
    BODY['torso']=box('torso',(2,1,2),vs,(0,0,3)); BODY['head']=box('head',(1.15,1.15,1.15),sk,(0,0,4.6),.28); BODY['hair']=box('hair',(1.3,1.3,.85),hr,(0,-.05,4.95),.3); box('band',(1.22,1.22,.22),vs,(0,0,4.62),.05)
    for n_,x,m in (('ll',-.5,cl),('rl',.5,cl)): box(n_,(1,1,2),m,(x,0,1))
    for n_,x in (('la',-1.5),('ra',1.5)): BODY[n_]=box(n_,(1,1,2),cl,(x,0,3)); h_=box(n_+'h',(1.02,1.02,.5),sk,(0,0,-.78)); h_.parent=BODY[n_]
def arm(side,pitch,out=0):
    """pitch 0 = hanging, 90 = forward, 170 = up; returns the hand position"""
    x=-1.5 if side=='la' else 1.5; m=M.Translation((x,0,3.8))@M.Rotation(math.radians(out),4,'Y')@M.Rotation(math.radians(pitch),4,'X')@M.Translation((0,0,-.8)); BODY[side].matrix_world=m; return m@V((0,0,-1.25))
def clear():
    for o in list(FX): bpy.data.objects.remove(o)
    FX.clear(); TRI.clear()
def shoot(path):
    bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(path); i.colorspace_settings.name='Non-Color'; w,h=i.size; a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); np.save(path[:-4]+'.npy',a.reshape(h,w,4)[::-1,:,2::-1].astype(np.float16)); bpy.data.images.remove(i); os.remove(path)
def main(tag,moment,moments):
    """blender -b --python look_x.py -- <moments|all> [w] [samples]"""
    A=sys.argv[sys.argv.index('--')+1:]; want=list(moments) if A[0]=='all' else A[0].split(','); w=int(A[1]) if len(A)>1 else 640; sm=int(A[2]) if len(A)>2 else 8
    for night in (False,True):
        todo=[k for k in want if k.endswith('n')==night]
        if not todo: continue
        stage(night,w,w*9//16,sm)
        for k in todo:
            clear(); moment(moments[k],night); print('TRI',tag,k,dict(TRI)); shoot(os.path.join(HERE,'renders',f'{tag}_{k}.exr'))
MOM={'1charge':-.45,'2build':-.22,'3before':-.03,'4hit':0.,'5p05':.05,'6p15':.15,'7p35':.35,'8p70':.70,'9hit_n':0.,'9p15_n':.15}
MOM={k:v for k,v in MOM.items()}
