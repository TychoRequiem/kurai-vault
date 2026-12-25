"""Class skills from pieces Roblox has too. Blender side: meshes -> glb, timeline -> render AND timeline.json, from one description.
Modes (after --): sk=<skill> mode=export | render [pct=50 spp=12 step=1 frames=1,2,3 name=draft]
Kinds of piece:
  shell  MeshPart with a SurfaceAppearance (AlphaMode Transparency, ColorMap = greyscale sheet, EmissiveMask = the same sheet, EmissiveStrength .6), tinted by SurfaceAppearance.Color.
         A row or cell of the sheet = its own copy of the mesh (<mesh>_c0, _c1 ...) with other UVs; MeshPart:ApplyMesh changes the cell. (Tested 2026-12-24: a Decal is projected and ignores the UVs, TextureID ignores alpha.)
  neon   MeshPart, Material Neon, flat colour
  solid  MeshPart, SmoothPlastic, lit; optional greyscale sheet in a SurfaceAppearance, tinted by its Color
  emit   ParticleEmitter burst with a flipbook sheet
All meshes are made in metres for a 1.8 m mannequin and saved in studs for a 5 stud R6 character."""
import sys,os,json,math,random
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0,HERE); sys.path.insert(0,ROOT+"/fuinjutsu-genjutsu/src")
from kit import *
import bmesh
S=5/1.8; FPS=30
SKILLS=dict(stair_of_air="taijutsu-kenjutsu",bell_body="taijutsu-kenjutsu",leaning_blade="taijutsu-kenjutsu",scabbard_home="taijutsu-kenjutsu",trade_bolt="ninjutsu-medical",breath_out="ninjutsu-medical",hanging_cut_b="taijutsu-kenjutsu")
# ---------------------------------------------------------------- meshes
class Geo:
    def __init__(s,kind="shell",smooth=0,cells=None): s.cells=cells; s.v=[];s.f=[];s.uv=[];s.kind=kind;s.smooth=smooth
    def add(s,v,f,uv):
        """uv per vertex"""
        n=len(s.v); s.v+=[tuple(map(float,p)) for p in v]; s.uv+=[tuple(map(float,q)) for q in uv]; s.f+=[tuple(i+n for i in q) for q in f]; return s
def grid(P,U):
    """rows x cols of points and uvs -> triangles"""
    P=np.asarray(P,float); r,c=P.shape[:2]; f=[]
    for i in range(r-1):
        for j in range(c-1): a=i*c+j; f+=[(a,a+1,a+c+1),(a,a+c+1,a+c)]
    return P.reshape(-1,3),f,np.asarray(U,float).reshape(-1,2)
def ribbon(path,side,n=40,across=2,u=(0,1),g=None,cells=None):
    """path(t)->point, side(t)->half-width vector; u along, v across (v 0 on the -side)"""
    g=g or Geo(cells=cells); P=[];U=[]
    for k in range(across+1):
        w=k/across*2-1; P.append([Vector(path(i/n))+Vector(side(i/n))*w for i in range(n+1)]); U.append([(lerp(u[0],u[1],i/n),k/across) for i in range(n+1)])
    return g.add(*grid(P,U))
def plane(w,l,g=None,z=0.,cell=(0,0,1,1)):
    g=g or Geo(); a,b=w/2,l/2; x0,y0,x1,y1=cell; return g.add([(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)],[(0,1,2),(0,2,3)],[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
def spike(g,o,d,l,w,k=.22):
    d=Vector(d).normalized(); a=d.orthogonal().normalized(); b=d.cross(a); o=Vector(o); m=o+d*l*k; v=[o]+[m+(a*math.cos(TAU*i/4)+b*math.sin(TAU*i/4))*w for i in range(4)]+[o+d*l]
    f=[]
    for i in range(4): j=1+(i+1)%4; f+=[(0,j,1+i),(5,1+i,j)]
    return g.add(v,f,[(.5,.5)]*6)
def extrude(poly,z0,z1,bevel=.0,taper=0.,g=None,uvs=.25,jit=0,seed=0):
    """polygon (ccw) from z0 up to z1; worn top edge; top uses the upper half of the sheet, sides and underside the lower half"""
    g=g or Geo("solid"); r=random.Random(seed); n=len(poly); c=Vector((sum(p[0] for p in poly)/n,sum(p[1] for p in poly)/n))
    def ring(z,ins,j=0): return [((p[0]-c.x)*(1-ins/max(.05,(Vector(p)-c).length))+c.x+r.uniform(-j,j),(p[1]-c.y)*(1-ins/max(.05,(Vector(p)-c).length))+c.y+r.uniform(-j,j),z+r.uniform(-j,j)) for p in poly]
    top=ring(z1,bevel); a=ring(z1-bevel*.9,0); m=ring((z0+z1)/2-bevel*.4,taper*.35,jit); b=ring(z0,taper,jit)
    tu=lambda p:(p[0]*uvs+8.,.52+.46*((p[1]-c.y)*uvs*1.0+.5))
    g.add(top,[(0,i,i+1) for i in range(1,n-1)],[tu(p) for p in top])
    def band(A,B,v0,v1):
        L=[0]
        for i in range(n): L.append(L[-1]+(Vector(A[(i+1)%n])-Vector(A[i])).length*uvs)
        for i in range(n):
            j=(i+1)%n; g.add([A[i],B[i],B[j],A[j]],[(0,1,2),(0,2,3)],[(L[i],v0),(L[i],v1),(L[i+1],v1),(L[i+1],v0)])
    band(top,a,.90,.88); band(a,m,.47,.25); band(m,b,.25,.03); g.add(b,[(0,i+1,i) for i in range(1,n-1)],[(p[0]*uvs+8.,.02+.1*((p[1]-c.y)*uvs+.5)) for p in b]); return g
def to_object(name,g,cell=None):
    """in studs. shells get every face twice (both sides). cell: squeeze the UVs into that cell of the sheet"""
    me=bpy.data.meshes.new(name); n=len(g.v); two=g.kind=="shell"; me.from_pydata([[c*S for c in p] for p in (g.v+g.v if two else g.v)],[],g.f+([tuple(i+n for i in q[::-1]) for q in g.f] if two else [])); L=me.uv_layers.new(name="UVMap")
    for l in me.loops:
        u,v=g.uv[l.vertex_index%n]
        if cell is not None: gx,gy=g.cells[:2]; u,v=(u+cell%gx)/gx,(v+gy-1-cell//gx)/gy
        L.data[l.index].uv=(u,v)
    if two: me.shade_smooth()
    elif g.smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(g.smooth))
    me.update(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); m=bpy.data.materials.new(name); me.materials.append(m); return o
def ros(p): return [round(p[0],4),round(p[2],4),round(-p[1],4)]
def export(sk,meshes,out):
    X={k:g for k,g in meshes.items() if k[:2]=='x_'}; export_(sk,{k:g for k,g in meshes.items() if k not in X},out+f'/{sk}.glb',out+'/meshes.json')
    if X: export_(sk,X,HERE+f'/out/x_{sk}.glb',HERE+f'/out/x_{sk}.json')      # x_... = only for the film (sword, enemy jutsu), never in the Roblox folder
def export_(sk,meshes,glb,js):
    bpy.ops.wm.read_factory_settings(use_empty=True); info={}
    for k,g,ce in [(k if g.cells is None else f"{k}_c{i}",g,None if g.cells is None else i) for k,g in meshes.items() for i in range(1 if g.cells is None else g.cells[2] if len(g.cells)>2 else g.cells[0]*g.cells[1])]:
        o=to_object(k,g,ce); a=np.array([v.co[:] for v in o.data.vertices]); lo,hi=a.min(0),a.max(0); sz=hi-lo
        info[k]=dict(kind=g.kind,tris=len(o.data.polygons),mid=ros((lo+hi)/2),size=[round(float(sz[0]),4),round(float(sz[2]),4),round(float(sz[1]),4)]); assert info[k]["tris"]<20000
        o.data.transform(Matrix.Rotation(PI,4,"Z"))      # Roblox turns a glb half round on import; this turns it back, so mid/size and timeline.json fit as they are
    bpy.ops.export_scene.gltf(filepath=glb,export_format="GLB",export_yup=True,export_normals=True,export_texcoords=True,export_materials="PLACEHOLDER",export_apply=True)
    json.dump(info,open(js,"w"),indent=0); print("RENDERED export",len(info),"meshes",sum(i["tris"] for i in info.values()),"triangles"); return info
# ---------------------------------------------------------------- timeline
EASE=dict(lin=lambda x:x,out=lambda x:1-(1-x)**3,out2=lambda x:1-(1-x)**2,**{"in":lambda x:x**3,"in2":lambda x:x*x},expo=expo,back=lambda x:back(x,1.9),io=sm,step=lambda x:float(x>=1))
def ev(k,t):
    """keys [(time,value,ease of the way TO this key)] or a function of t"""
    if callable(k): return k(t)
    if not isinstance(k,list): return k
    if t<=k[0][0]: return k[0][1]
    for a,b in zip(k[:-1],k[1:]):
        if t<b[0]:
            x=EASE[b[2] if len(b)>2 else "lin"]((t-a[0])/(b[0]-a[0])); va,vb=a[1],b[1]
            if isinstance(va,(tuple,list)) or isinstance(vb,(tuple,list)): va=va if isinstance(va,(tuple,list)) else (va,)*3; vb=vb if isinstance(vb,(tuple,list)) else (vb,)*3; return tuple(lerp(p,q,x) for p,q in zip(va,vb))
            return lerp(va,vb,x)
    return k[-1][1]
class Piece:
    """pos metres, rot degrees XYZ (or a Quaternion from a function), scale 1 or 3 numbers, color linear (above 1 = brighter), a 0..1, cell int"""
    def __init__(s,name,mesh,t0,t1,pos=(0,0,0),rot=(0,0,0),scale=1.,color=(1,1,1),a=1.,cell=None,tex=None,grid=(1,1),parent=None): s.__dict__.update(name=name,mesh=mesh,t0=t0,t1=t1,pos=pos,rot=rot,scale=scale,color=color,a=a,cell=cell,tex=tex,grid=grid,parent=parent)
    def at(s,t):
        r=ev(s.rot,t); q=r if isinstance(r,Quaternion) else Euler([math.radians(x) for x in r]).to_quaternion(); sc=ev(s.scale,t); sc=tuple(sc) if isinstance(sc,(tuple,list)) else (sc,)*3; p=Vector(ev(s.pos,t)); assert min(sc)>=0,(s.name,'Roblox cannot mirror a mesh')
        if s.parent: M=s.parent(t); p=M@p; q=M.to_quaternion()@q; k=M.to_scale(); sc=tuple(x*k[0] for x in sc)
        return p,q,tuple(max(1e-4,x) for x in sc),tuple(min(1.,x) for x in ev(s.color,t)),cl(ev(s.a,t)),None if s.cell is None and s.grid==(1,1) else int(ev(s.cell or 0,t)+1e-6)
    def name_at(s,ce): return s.mesh if ce is None else f'{s.mesh}_c{ce}'
class Emit:
    """one ParticleEmitter:Emit(n). speeds m/s, sizes m, cone: direction + spread degrees, box = size of the invisible part"""
    def __init__(s,name,tex,t0,n,pos,box=(0,0,0),dir=(0,0,1),spread=30,speed=(1,2),acc=(0,0,-9),drag=0,life=(.4,.6),size=[(0,.1),(1,0)],color=(1,1,1),a=[(0,1),(1,1)],grid=(1,1),orient="face",spin=(0,0),rot=(0,360),seed=1,flip="random",ring=0,rise=.12):
        """ring > 0: from the edge of a circle of that radius, flying outwards (Roblox: Shape Disc, ShapeInOut Outward, ShapeStyle Surface)"""
        s.ring=ring
        s.__dict__.update(name=name,tex=tex,t0=t0,n=n,pos=pos,box=box,dir=dir,spread=spread,speed=speed,acc=acc,drag=drag,life=life,size=size,color=color,a=a,grid=grid,orient=orient,spin=spin,rot=rot,seed=seed,flip=flip)
        r=random.Random(seed); s.P=[]; d=Vector(dir).normalized(); q=d.to_track_quat("Z","Y")
        for i in range(n):
            e=[math.radians(r.uniform(-spread,spread)) for _ in "xy"]; v=q@(Euler((e[0],e[1],0)).to_matrix()@Vector((0,0,1)))
            p0=Vector(pos)+Vector([b*r.uniform(-.5,.5) for b in box])
            if ring: an=TAU*(i+r.uniform(-.3,.3))/n; v=Vector((math.cos(an),math.sin(an),rise)); p0=Vector(pos)+Vector((math.cos(an)*ring,math.sin(an)*ring,0))
            s.P.append(dict(p=p0,v=v*r.uniform(*speed),l=r.uniform(*life),c=r.randrange(grid[0]*grid[1]),r=r.uniform(*rot),w=r.uniform(*spin)))
# ---------------------------------------------------------------- blender materials that do what Roblox does
def cattr(n): return n.vec(n.attr("cr"),n.attr("cg"),n.attr("cb"))
def m_decal(png):
    n=NT("decal_"+os.path.basename(png),True); n.mat.use_backface_culling=True; u,v,_=n.xy(n.uv())[:3]
    uv=n.vec(n.add(n.mul(u,n.attr("su")),n.attr("ou")),n.add(n.mul(v,n.attr("sv")),n.attr("ov"))); x=n.n("ShaderNodeTexImage",extension="REPEAT"); im=bpy.data.images.load(png,check_existing=True); im.alpha_mode="CHANNEL_PACKED"; x.image=im; n.t.links.new(uv,x.inputs[0])
    k=n.n("ShaderNodeVectorMath",operation="MULTIPLY"); n.t.links.new(x.outputs[0],k.inputs[0]); n.t.links.new(cattr(n),k.inputs[1]); return n.emit(k.outputs[0],1.12,n.mul(x.outputs[1],n.attr("a")))
def m_neon(): n=NT("neon",True); n.mat.use_backface_culling=True; return n.emit(cattr(n),1.35,n.attr("a"))
def m_solid(png=None):
    n=NT("solid"+(os.path.basename(png) if png else "")); f,v=n.toon(.22,.10,.50); c=cattr(n)
    if png: g=n.n("ShaderNodeTexImage",extension="REPEAT"); g.image=bpy.data.images.load(png,check_existing=True); n.t.links.new(n.uv(),g.inputs[0]); k=n.n("ShaderNodeVectorMath",operation="MULTIPLY"); n.t.links.new(g.outputs[0],k.inputs[0]); n.t.links.new(c,k.inputs[1]); c=k.outputs[0]
    k=n.n("ShaderNodeVectorMath",operation="SCALE"); n.t.links.new(c,k.inputs[0]); n.put(k.inputs[3],n.add(.42,n.mul(f,.95))); return n.emit(k.outputs[0],1.)
def setmat_(me,m): me.materials.clear(); me.materials.append(m)
class Player:
    def __init__(s,sk,pieces,emits,out):
        s.out=out; s.info=json.load(open(out+"/meshes.json")); before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{out}/{sk}.glb"); s.proto={}
        if os.path.exists(HERE+f"/out/x_{sk}.glb"): bpy.ops.import_scene.gltf(filepath=HERE+f"/out/x_{sk}.glb"); s.info.update(json.load(open(HERE+f"/out/x_{sk}.json")))
        for o in set(bpy.data.objects)-before:
            if o.type=="MESH": k=o.name.split(".")[0]; o.data.transform(Matrix.Rotation(PI,4,'Z')@Matrix.Scale(1/S,4)@o.matrix_world); o.matrix_world=Matrix.Identity(4); o.hide_render=True; s.proto[k]=o
        s.mats={}; s.it=[]; s.em=[]; s.midc={}
        for p in pieces:
            names=[p.mesh] if p.mesh in s.proto else [f"{p.mesh}_c{i}" for i in range(64) if f"{p.mesh}_c{i}" in s.proto]; kd=s.info[names[0]]["kind"]; o=inst(s.proto[names[0]],p.name,s.mat(kd,p.tex),kd=="solid"); D={}
            for k in names: D[k]=s.proto[k].data.copy(); setmat_(D[k],s.mat(kd,p.tex)); c=np.array([v.co[:] for v in D[k].vertices]); s.midc[D[k].name]=Vector((c.min(0)+c.max(0))/2); D[k].transform(Matrix.Translation(-s.midc[D[k].name]))
            s.it.append((p,o,D))
        q=bpy.data.meshes.new("q"); q.from_pydata([(-.5,-.5,0),(.5,-.5,0),(.5,.5,0),(-.5,.5,0)],[],[(0,1,2,3)]); L=q.uv_layers.new()
        for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): L.data[i].uv=c
        for e in emits:
            m=s.mat("shell",e.tex); K=[]
            for i in range(e.n): me=q.copy(); me.materials.append(m); o=bpy.data.objects.new(e.name,me); bpy.context.scene.collection.objects.link(o); o.visible_shadow=False; K.append(o)
            s.em.append((e,K))
    def mat(s,kd,tex):
        k=(kd,tex)
        if k not in s.mats: s.mats[k]=m_decal(f"{s.out}/{tex}.png") if kd=="shell" else m_neon() if kd=="neon" else m_solid(f"{s.out}/{tex}.png" if tex else None)
        return s.mats[k]
    def update(s,t,cam):
        for p,o,D in s.it:
            on=p.t0-1e-6<=t<p.t1; show(o,on)
            if not on: continue
            ps,q,sc,c,a,ce=p.at(t); o.data=D[p.name_at(ce)]; mc=s.midc[o.data.name]; place(o,ps+q@Vector([x*y for x,y in zip(mc,sc)]),q,sc); show(o,a>.004); P(o,cr=c[0],cg=c[1],cb=c[2],a=a,su=1,sv=1,ou=0,ov=0)
        R=cam.matrix_world.to_3x3().normalized()
        for e,K in s.em:
            for d,o in zip(e.P,K):
                x=t-e.t0; on=0<=x<d["l"]; show(o,on)
                if not on: continue
                k=x/d["l"]; g=e.drag*math.log(2); f=(1-math.exp(-g*x))/g if g>1e-3 else x; ac=Vector(e.acc); ps=d["p"]+d["v"]*f+ac*.5*x*x; v=d["v"]*(math.exp(-g*x) if g else 1)+ac*x; sz=ev([(a,b) for a,b in e.size],k); al=ev([(a,b) for a,b in e.a],k)
                an=math.radians(d["r"]+d["w"]*x)
                if e.orient=="vel": w=R.transposed()@v; an=math.atan2(w.y,w.x)-PI/2
                o.matrix_world=Matrix.Translation(ps)@(R@Matrix.Rotation(an,3,"Z")).to_4x4()@Matrix.Scale(max(sz,1e-4),4); gx,gy=e.grid; ce=min(gx*gy-1,int(k*gx*gy)) if e.flip=="life" else d["c"]; c=ev(e.color,k)
                P(o,cr=c[0],cg=c[1],cb=c[2],a=al,su=1/gx,sv=1/gy,ou=(ce%gx)/gx,ov=(gy-1-ce//gx)/gy)
# ---------------------------------------------------------------- roblox file
def srgb(x): return 12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055
C3=Matrix(((1,0,0),(0,0,1),(0,-1,0)))
def timeline(sk,pieces,emits,length,out,poses=None):
    """every piece sampled 30 times a second while visible: x y z, quaternion x y z w, size x y z (studs, MeshPart.Size), colour r g b (Color3, may be above 1), transparency, cell (-1 = the mesh has no cells; else use mesh <mesh>_c<cell>)"""
    info=json.load(open(out+"/meshes.json")); T=dict(skill=sk,fps=FPS,length=length,studs=True,pieces=[],emitters=[])
    for p in pieces:
        if p.mesh[:2]=='x_' or p.name[:2]=='x_': continue
        K=[]; f0=math.ceil(p.t0*FPS-1e-6); f1=math.ceil(p.t1*FPS-1e-6)
        for f in range(f0,f1):
            ps,q,sc,c,a,ce=p.at(f/FPS); m=info[p.name_at(ce)]; R=C3@q.to_matrix()@C3.transposed(); sc=(sc[0],sc[2],sc[1]); mid=R@Vector([a_*b_ for a_,b_ in zip(m["mid"],sc)]); w=C3@ps*S+mid; q2=R.to_quaternion()
            K.append([round(x,3) for x in w]+[round(q2.x,4),round(q2.y,4),round(q2.z,4),round(q2.w,4)]+[round(max(.05,a_*b_),3) for a_,b_ in zip(m["size"],sc)]+[round(srgb(max(0,x)),3) for x in c]+[round(1-a,3),-1 if ce is None else ce])
        T["pieces"].append(dict(name=p.name,mesh=p.mesh,kind=m["kind"],tex=p.tex,frame0=f0,keys=K))
    for e in emits:
        if e.name[:2]=='x_': continue
        T["emitters"].append(dict(name=e.name,tex=e.tex,time=e.t0,count=e.n,position=[round(x,3) for x in C3@Vector(e.pos)*S],box=[round(e.box[0]*S,2),round(e.box[2]*S,2),round(e.box[1]*S,2)],direction=[round(x,3) for x in C3@Vector(e.dir)],spread=e.spread,shape=(f'Disc of {round(e.ring*2*S,2)} studs across, ShapeInOut Outward, ShapeStyle Surface' if e.ring else 'Box'),speed=[round(x*S,2) for x in e.speed],acceleration=[round(x,2) for x in C3@Vector(e.acc)*S],drag=e.drag,lifetime=list(e.life),size=[[a,round(b*S/1.,3)] for a,b in e.size],transparency=[[a,round(1-b,3)] for a,b in e.a],color=[[a]+[round(srgb(x),3) for x in c[:3]] for a,c in ([(k[0],k[1]) for k in e.color] if isinstance(e.color,list) else [(0,e.color),(1,e.color)])],grid=list(e.grid),flipbook="OneShot" if e.flip=="life" else "random start frame, framerate 0",orientation="VelocityParallel" if e.orient=="vel" else "FacingCamera",rotation=list(e.rot),rotspeed=list(e.spin)))
    json.dump(T,open(out+"/timeline.json","w"),separators=(",",":")); print("RENDERED timeline",len(T["pieces"]),"pieces",len(T["emitters"]),"emitters"); return T
# ---------------------------------------------------------------- shortcuts
def er(a,b,n=8): return lambda t:int(n*cl((t-a)/(b-a))*.999)
def stroke(L,name,mesh,t0,t1,cols,wear,pos=(0,0,0),rot=(0,0,0),scale=1.,edge=None,tex="brush",lift=.012,parent=None):
    """brush stroke: fill that goes through cols [(seconds after t0, colour)] and wears away from `wear` on; edge = colours of the worn rim"""
    L.append(Piece(name,mesh,t0,t1,pos=pos,rot=rot,scale=scale,color=[(t0+a,c) for a,c in cols],cell=er(wear,t1),tex=tex+"_fill",grid=(1,8),parent=parent))
    if edge:
        off=lambda t:tuple(Vector(ev(pos,t))+Vector((0,-lift,lift*.3))); L.append(Piece(name+"_edge",mesh,wear+(t1-wear)/8,t1,pos=off,rot=rot,scale=scale,color=[(wear,edge[0]),(t1,edge[1])],cell=er(wear,t1),tex=tex+"_edge",grid=(1,8),parent=parent))
def lens(L=1.,w=.1,bow=0.,n=24,across=2,cells=(1,8),pw=.8):
    """straight stroke along x, width in z, bent upwards by bow"""
    return ribbon(lambda t:(L*(t-.5),0,bow*4*t*(1-t)),lambda t:(0,0,w*(.12+.88*math.sin(PI*min(1,t*.97+.02))**pw)),n,across,cells=cells)
class Shade(Figure):
    """copy of a mannequin in one flat colour (in game: a clone of the character, Material Neon or a Highlight)"""
    def __init__(s,name,lit=False): m=m_solid() if lit else m_neon(); super().__init__(dict(top=m,leg=m,skin=m,trim=m),name)
    def on(s,v,c=(1,1,1),a=1.,trim=None):
        for k,o in s.o.items():
            show(o,v); q=trim if trim and k[:4] in("sash","wrap","band","gait","coll","neck") else c; P(o,cr=q[0],cg=q[1],cb=q[2],a=a); o.visible_shadow=False
def warp(fig,M):
    """squash or turn the posed mannequin as a whole"""
    for o in fig.o.values(): o.matrix_world=M@o.matrix_world
def vis(fig,v):
    for o in fig.o.values(): show(o,v)
# ---------------------------------------------------------------- mannequins and stage
def look_mats(k=1.,name="a"):
    c=lambda *v:tuple(x*k for x in v)
    return dict(top=cloth(name+"top",c(.80,.76,.70),c(.66,.62,.60),c(.33,.31,.38)),leg=cloth(name+"leg",c(.46,.47,.54),c(.36,.37,.44),c(.17,.17,.24)),skin=cloth(name+"skin",c(.80,.62,.50),c(.68,.50,.41),c(.35,.24,.25)),trim=cloth(name+"trim",c(.24,.25,.33),c(.18,.19,.26),c(.09,.09,.14)))
def foe_mats(): return dict(top=cloth("ftop",(.40,.42,.47),(.31,.33,.38),(.15,.16,.21)),leg=cloth("fleg",(.30,.31,.36),(.23,.24,.29),(.11,.11,.16)),skin=cloth("fskin",(.55,.55,.57),(.45,.45,.48),(.22,.22,.27)),trim=cloth("ftrim",(.17,.17,.22),(.13,.13,.17),(.06,.06,.09)))
GUARD=dict(pelvis=(-6,0,14),chest=(-10,0,-10),head=(12,0,-6),uparmL=(-38,0,-16),loarmL=(-88,0,-18),uparmR=(-18,0,12),loarmR=(-100,0,16),thighL=(-30,0,-3),shinL=(34,0,0),footL=(-4,0,0),thighR=(24,0,6),shinR=(22,0,0),footR=(-30,0,0))
REST=dict(pelvis=(-4,0,6),chest=(-8,0,0),head=(8,0,0),uparmL=(2,-8,0),loarmL=(-22,0,0),uparmR=(0,8,0),loarmR=(-24,0,0),thighL=(-18,0,-4),shinL=(22,0,0),footL=(-4,0,0),thighR=(6,0,5),shinR=(20,0,0),footR=(-26,0,0))
def poses(K,t):
    """[(time,pose,ease)]"""
    if t<=K[0][0]: return K[0][1]
    for a,b in zip(K[:-1],K[1:]):
        if t<b[0]: return pmix(a[1],b[1],EASE[b[2] if len(b)>2 else "io"]((t-a[0])/(b[0]-a[0])))
    return K[-1][1]
def studio(a):
    s=scene(pct=a.get("pct",50),samples=a.get("spp",12)); bloom(s,.30); g,sun,cam=stage(s,ground=(.262,.258,.305),dark=(.168,.165,.208),haze=(.27,.265,.40),sky=(.05,.057,.135)); return s,cam
FAR=False
def look(cam,eye,at,lens,roll=0):
    if FAR: d=(Vector(eye)-Vector(at)).normalized(); eye=Vector(at)+d*(60/S); lens=14.4
    from kit import look as L; L(cam,eye,at,lens,roll)
def main(sk,build,length,meshes=None):
    global FAR
    a=args(); FAR=a.get("far")=="1"; out=f"{ROOT}/{SKILLS[sk]}/roblox/{sk}"; os.makedirs(out,exist_ok=True)
    if a.get("mode")=="export": export(sk,meshes(),out); P_,E_=build(); timeline(sk,P_,E_,length,out); return None
    s,cam=studio(a); P_,E_=build(); pl=Player(sk,P_,E_,out); a["out"]=f"{HERE}/out/{sk}-{a.get('name','draft')}"; a.setdefault("f0",0); a.setdefault("f1",int(length*FPS)); return s,cam,pl,a
