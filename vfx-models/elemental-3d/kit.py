# Shared helpers: node graph shorthand, Sculta .glb import, edge-distance attributes, toon palette ramps.
import bpy, math, json, os
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
W=r"C:\Users\matvo\Documents\Claude Game\vfx-models\elemental-3d"
def lin(h):
    if isinstance(h,str): h=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in h)+(1,)
class G:
    """tiny wrapper so shaders read like formulas"""
    def __init__(s,name,blend=False):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear()
        s.m.surface_render_method='BLENDED' if blend else 'DITHERED'; s.m.use_backface_culling=False
    def n(s,ty,**k):
        x=s.t.nodes.new(ty); [setattr(x,a,b) for a,b in k.items()]; return x
    def put(s,sock,v):
        if hasattr(v,"is_output"): s.t.links.new(v,sock)
        else: sock.default_value=v
    def f(s,op,a,b=0.,c=0.,clamp=False):
        x=s.n("ShaderNodeMath",operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if i<len(x.inputs): s.put(x.inputs[i],v)
        return x.outputs[0]
    def add(s,a,b): return s.f("ADD",a,b)
    def sub(s,a,b): return s.f("SUBTRACT",a,b)
    def mul(s,a,b): return s.f("MULTIPLY",a,b)
    def mn(s,a,b): return s.f("MINIMUM",a,b)
    def mx(s,a,b): return s.f("MAXIMUM",a,b)
    def step(s,x,a,b):
        r=s.n("ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); s.put(r.inputs[0],x); s.put(r.inputs[1],a); s.put(r.inputs[2],b); return r.outputs[0]
    def attr(s,name,ty="OBJECT",o="Fac"): return s.n("ShaderNodeAttribute",attribute_name=name,attribute_type=ty).outputs[o]
    def xyz(s,v): 
        x=s.n("ShaderNodeSeparateXYZ"); s.put(x.inputs[0],v); return x.outputs
    def vec(s,a,b,c):
        x=s.n("ShaderNodeCombineXYZ"); [s.put(x.inputs[i],v) for i,v in enumerate((a,b,c))]; return x.outputs[0]
    def noise(s,v,sc=1.,det=2.,rough=.5):
        x=s.n("ShaderNodeTexNoise"); s.put(x.inputs["Vector"],v); x.inputs["Scale"].default_value=sc; x.inputs["Detail"].default_value=det; x.inputs["Roughness"].default_value=rough; return x.outputs[0]
    def mix(s,f,a,b,ty='MIX'):
        x=s.n("ShaderNodeMix",data_type='RGBA',blend_type=ty); s.put(x.inputs[0],f); s.put(x.inputs[6],a); s.put(x.inputs[7],b); return x.outputs[2]
    def ramp(s,v,stops,soft=.02):
        """painted tones: flat steps with a narrow blend. stops=[(pos,hex)...]"""
        x=s.n("ShaderNodeValToRGB"); s.put(x.inputs[0],v); e=x.color_ramp.elements; pr=None; L=[]
        for p,c in stops:
            if pr is not None: L.append((max(0,p-soft),pr))
            L.append((min(1,p+(soft if pr is not None else 0)),lin(c))); pr=lin(c)
        while len(e)<len(L): e.new(1.)
        for el,(p,c) in zip(e,sorted(L,key=lambda q:q[0])): el.position=p; el.color=c
        return x.outputs[0]
    def light(s,normal=None):
        d=s.n("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(1,1,1,1)
        if normal is not None: s.put(d.inputs["Normal"],normal)
        r=s.n("ShaderNodeShaderToRGB"); s.put(r.inputs[0],d.outputs[0]); b=s.n("ShaderNodeRGBToBW"); s.put(b.inputs[0],r.outputs[0]); return b.outputs[0]
    def out(s,col,alpha=None):
        e=s.n("ShaderNodeEmission"); s.put(e.inputs[0],col); o=s.n("ShaderNodeOutputMaterial"); sh=e.outputs[0]
        if alpha is not None:
            t=s.n("ShaderNodeBsdfTransparent"); m=s.n("ShaderNodeMixShader"); s.put(m.inputs[0],alpha); s.put(m.inputs[1],t.outputs[0]); s.put(m.inputs[2],sh); sh=m.outputs[0]
        s.t.links.new(sh,o.inputs[0]); return s.m
def load(name):
    old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{W}\\work\\{name}.glb"); out={}
    for o in set(bpy.data.objects)-old:
        if o.type=='MESH':
            me=o.data
            if me.users>1: me=o.data=me.copy()
            me.transform(o.matrix_world); o.parent=None; o.matrix_world=Matrix(); me.materials.clear(); out[o.name.split(".")[0]]=o
    for o in list(set(bpy.data.objects)-old):
        if o.type!='MESH': bpy.data.objects.remove(o)
    return out
def edge_attrs(me,outer=None):
    """per-corner distance to each sharp edge of its triangle: linear over the face, so edge paint stays crisp at any size"""
    me.calc_loop_triangles(); P=np.array([v.co[:] for v in me.vertices]); T=[p for p in me.polygons]
    key={}; ids=[key.setdefault(tuple(np.round(p,3)),len(key)) for p in P]
    ed={}
    for p in T:
        v=[ids[i] for i in p.vertices]
        for k in range(len(v)): ed.setdefault(frozenset((v[k],v[(k+1)%len(v)])),[]).append(p.index)
    cut=[False]*len(T)
    if outer: cut=[(outer.find_nearest(p.center)[3] or 0)>4e-3 for p in T]
    cv=np.full((len(me.loops),3),9.); cc=cv.copy(); ck=cv.copy()
    for p in T:
        if len(p.vertices)!=3: continue
        vi=list(p.vertices); L=list(p.loop_indices); q=[P[i] for i in vi]
        for k in range(3):
            a,b,c=q[k],q[(k+1)%3],q[(k+2)%3]; fs=ed[frozenset((ids[vi[k]],ids[vi[(k+1)%3]]))]; o=[f for f in fs if f!=p.index]
            if len(o)!=1: continue
            o=T[o[0]]; ang=p.normal.angle(o.normal,0)
            if ang<math.radians(17) and cut[o.index]==cut[p.index]: continue
            ab=b-a; h=np.linalg.norm(np.cross(ab,c-a))/max(np.linalg.norm(ab),1e-9)
            if (o.center-p.center).dot(p.normal)>=0 and ang<math.radians(34) and cut[o.index]==cut[p.index]: continue
            tgt=ck if cut[o.index]!=cut[p.index] else (cv if (o.center-p.center).dot(p.normal)<0 else cc)
            tgt[L[k],k]=0; tgt[L[(k+1)%3],k]=0; tgt[L[(k+2)%3],k]=h
    for n,d in (("ecv",cv),("ecc",cc),("eck",ck)):
        me.attributes.new(n,'FLOAT_VECTOR','CORNER').data.foreach_set("vector",d.ravel().astype(np.float32))
    me.attributes.new("cut",'FLOAT','FACE').data.foreach_set("value",np.array(cut,np.float32))
def shell_uv(o,pts):
    """keep one side of the thin Sculta sheet and give it (around, across) coordinates"""
    import bmesh
    from mathutils.kdtree import KDTree
    pts=np.array(pts); kd=KDTree(len(pts)); [kd.insert(p[:3],i) for i,p in enumerate(pts)]; kd.balance()
    bm=bmesh.new(); bm.from_mesh(o.data); uv=bm.loops.layers.uv.new("sh")
    kill=[f for f in bm.faces if sum((Vector(pts[kd.find(v.co)[1]][5:8]).normalized().dot(f.normal)) for v in f.verts)/len(f.verts)<.3]
    bmesh.ops.delete(bm,geom=kill,context='FACES')
    for f in bm.faces:
        U=[pts[kd.find(l.vert.co)[1]][3:5].copy() for l in f.loops]
        if max(u[0] for u in U)-min(u[0] for u in U)>.5:
            for u in U:
                if u[0]<.5: u[0]+=1
        for l,u in zip(f.loops,U): l[uv].uv=u
        f.smooth=True
    bm.to_mesh(o.data); bm.free()
