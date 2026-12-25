"""Look of the game on top of rkit.py: textured solid things, lit ink and smoke, real street, R6 characters. Studs everywhere.
shell  = SurfaceAppearance, AlphaMode Transparency: <tex>.png (tinted), <tex>_normal.png if there is one, <tex>_glow.png as EmissiveMask (else the sheet itself), EmissiveStrength = glow
solid  = SurfaceAppearance, Opaque: <tex>_color.png, <tex>_normal.png
emit   = ParticleEmitter, LightInfluence 1, LightEmission = e.light"""
from kit2b import *
from leafstage import Actor,street
ROUGH=dict(ink=.45,pool=.55,door=.8,panelL=.9,panelR=.9)
class M3(NT):
    def tex(s,p,data=False,ext="EXTEND",uv=None):
        x=s.n("ShaderNodeTexImage",extension=ext); im=bpy.data.images.load(p,check_existing=True); im.colorspace_settings.name="Non-Color" if data else "sRGB"; im.alpha_mode="CHANNEL_PACKED"; x.image=im; s.t.links.new(uv if uv is not None else s.uv(),x.inputs[0]); return x
    def tint(s,c): k=s.n("ShaderNodeVectorMath",operation="MULTIPLY"); s.t.links.new(c,k.inputs[0]); s.t.links.new(cattr(s),k.inputs[1]); return k.outputs[0]
def m_surface(d,tex,kind,rough=None):
    """what a MeshPart with a SurfaceAppearance looks like"""
    f=lambda q:next((p for p in(f"{d}/{tex}{q}.png",) if os.path.exists(p)),None); base=f("") or f("_color"); n=M3("sa_"+tex,kind=="shell"); n.mat.use_backface_culling=True; t=n.tex(base,ext="REPEAT" if kind=="solid" else "EXTEND"); c=n.tint(t.outputs[0])
    b=n.n("ShaderNodeBsdfPrincipled"); b.inputs["Specular IOR Level"].default_value=.10 if tex in("ink","pool","void") else .4; b.inputs["Roughness"].default_value=rough or ROUGH.get(tex,.85); n.t.links.new(c,b.inputs["Base Color"])
    if f("_normal"): q=n.tex(f("_normal"),True,"REPEAT" if kind=="solid" else "EXTEND"); w=n.n("ShaderNodeNormalMap"); w.uv_map="UVMap"; n.t.links.new(q.outputs[0],w.inputs["Color"]); n.t.links.new(w.outputs[0],b.inputs["Normal"])
    n.t.links.new(c,b.inputs["Emission Color"]); g=n.attr("glow")
    if f("_glow"): q=n.tex(f("_glow"),True); g=n.mul(g,q.outputs[0])
    n.put(b.inputs["Emission Strength"],g)
    if kind=="shell": n.put(b.inputs["Alpha"],n.mul(t.outputs[1],n.attr("a")))
    n.t.links.new(b.outputs[0],n.o.inputs[0]); return n.mat
def m_particle(d,tex,light=1.):
    n=M3("pt_"+tex,True); u,v,_=n.xy(n.uv())[:3]; uv=n.vec(n.add(n.mul(u,n.attr("su")),n.attr("ou")),n.add(n.mul(v,n.attr("sv")),n.attr("ov"))); t=n.tex(f"{d}/{tex}.png",uv=uv); return n.emit(n.tint(t.outputs[0]),light,n.mul(t.outputs[1],n.attr("a")))
class Play3(Player):
    def mat(s,kd,tex):
        k=(kd,tex)
        if k not in s.mats: s.mats[k]=m_neon() if kd=="neon" else m_particle(s.out,tex) if kd=="pt" else m_surface(s.out,tex,kd)
        return s.mats[k]
    def __init__(s,*a):
        super().__init__(*a)
        for e,K in s.em:
            for o in K: o.data.materials.clear(); o.data.materials.append(s.mat("pt",e.tex))
def main3(sk,build,length,meshes,lens=30,tod="day"):
    a=args(); out=f"{ROOT}/{SKILLS[sk]}/roblox/{sk}"; os.makedirs(out,exist_ok=True)
    if a.get("mode")=="export": export(sk,meshes(),out); P_,E_=build(); timeline(sk,P_,E_,length,out); return None
    s,cam=street(tod,lens,a.get("pct",50),a.get("spp",16),a.get("rt","0")=="1"); P_,E_=build(); pl=Play3(sk,P_,E_,out); a["out"]=f"{HERE}/out/{sk}-{a.get('name','draft')}"; a.setdefault("f0",0); a.setdefault("f1",int(length*FPS)); return s,cam,pl,a
# ---------------------------------------------------------------- shapes for solid things with an atlas (pixels of a 1024 sheet)
def atlas(x,y): return x/1024,1-y/1024
def abox(g,c,size,reg,den=128.,long=2,bev=.05,rot=None,seed=0):
    """box with worn (chamfered) edges; reg = (x0,y0,x1,y1) in the atlas, the long side of the wood runs up the sheet; den px a stud"""
    r=random.Random(seed); h=[q/2 for q in size]; x0,y0,x1,y1=reg; R=(rot or Matrix.Identity(3)); c=Vector(c); ax=[i for i in range(3) if i!=long]; ou=r.uniform(0,1); ov=r.uniform(0,1)
    def put(q,n):
        q=[Vector(p) for p in q];
        if (q[1]-q[0]).cross(q[2]-q[0]).dot(Vector(n))<0: q=q[::-1]
        k=max(range(3),key=lambda i:abs(n[i]));
        if k==long: a,b=ax
        else: a=[i for i in ax if i!=k][0]; b=long
        us=[p[a]*den for p in q]; vs=[p[b]*den for p in q]; wu=max(us)-min(us); wv=max(vs)-min(vs); su=min(1,(x1-x0-2)/max(wu,1e-6)); sv=min(1,(y1-y0-2)/max(wv,1e-6)); U0=x0+1+ou*max(0,(x1-x0-2)-wu*su); V0=y0+1+ov*max(0,(y1-y0-2)-wv*sv)
        g.add([c+R@p for p in q],[(0,1,2),(0,2,3)] if len(q)==4 else [(0,1,2)],[atlas(U0+(u-min(us))*su,V0+(max(vs)-v)*sv) for u,v in zip(us,vs)])
    b=bev
    for k in range(3):
        i,j=[q for q in range(3) if q!=k]
        for s in(-1,1):
            q=[]
            for u,v in((-1,-1),(1,-1),(1,1),(-1,1)): p=[0,0,0]; p[k]=s*h[k]; p[i]=u*(h[i]-b); p[j]=v*(h[j]-b); q.append(p)
            n=[0,0,0]; n[k]=s; put(q,n)
    if b>0:
        for k in range(3):
            i,j=[q for q in range(3) if q!=k]
            for u in(-1,1):
                for v in(-1,1):
                    q=[]
                    for w,e in((-1,0),(1,0),(1,1),(-1,1)): p=[0,0,0]; p[k]=w*(h[k]-b); p[i]=u*(h[i]-(b if e else 0)); p[j]=v*(h[j]-(0 if e else b)); q.append(p)
                    n=[0,0,0]; n[i]=u*.7; n[j]=v*.71; put(q,n)
    return g
def acord(g,P,rad,reg,m=6,rep=64.,n=None):
    """cord along points with the cord part of the atlas; thickness rad(t)"""
    C_=crom(P,n or 8*(len(P)-1)); x0,y0,x1,y1=reg; L=0; Q=[];U=[]; nn=len(C_)-1
    for i,c in enumerate(C_):
        d=(C_[min(nn,i+1)]-C_[max(0,i-1)]).normalized(); u=Vector((0,1,0)); u=(u-d*u.dot(d)).normalized(); v=d.cross(u); L+=(c-C_[i-1]).length if i else 0; R=rad(i/nn)
        Q.append([c+u*(R*math.cos(TAU*k/m))+v*(R*math.sin(TAU*k/m)) for k in range(m+1)]); U.append([(x0+3+(x1-x0-6)*k/m,y0+4+L*rep) for k in range(m+1)])
    top=max(q[1] for w in U for q in w); sc=min(1,(y1-y0-8)/(top-y0)); U=[[atlas(a,y0+4+(b-y0-4)*sc) for a,b in w] for w in U]; return g.add(*grid(Q,U))
