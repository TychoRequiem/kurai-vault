# Bolt meshes of Ink thunder for the game. blender -b --python game_geo.py
# Writes: .mesh files to Studio's content folder (to look before uploading), game/inkthunder.glb (upload), game/shapes.luau (corner points for the code).
# Every mesh comes twice: 'c' white core, 'h' the same line thicker with the faces turned inside out (= the blue edge). Game axes: x right, y up, z towards the viewer.
import os,sys,glob,math,random,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
OUT=os.path.join(HERE,"game"); os.makedirs(OUT,exist_ok=True); TAG=""
W=lambda p:V((p[0],-p[2],p[1]))                       # written below in game axes, built in Blender axes
# corners from the coil to the ground, uneven in length, angle and depth; half width of the ink on every stroke; which picture (p = press, f = flick)
SHAPES=[
 dict(k=[(-8.,66.,-4.),(5.2,30.5,3.),(-4.0,19.0,-3.2),(2.9,14.2,2.2),(0,0,0)],w=[5.2,4.4,3.3,4.6],pic="pppp",over=[.10,.32,.46,.02],f=[(1,(11.,-5.2,4.),2.3),(2,(-11.5,-2.6,-5.),2.6),(3,(9.6,.4,-4.),2.1)]),
 dict(k=[(8.,66.,3.),(-1.8,31.,-3.),(2.9,25.2,2.6),(-4.6,8.8,-2.6),(0,0,0)],w=[5.0,3.4,5.2,3.8],pic="pppp",over=[.10,.48,.30,.02],f=[(1,(-11.,-3.,4.),2.4),(2,(10.8,-5.,-4.2),2.4),(3,(-10.2,.6,4.),2.4)]),
 dict(k=[(-2.,66.,-3.),(-5.4,28.,3.),(4.7,15.4,-3.),(.6,11.2,2.8),(0,0,0)],w=[5.0,5.0,3.3,4.2],pic="pppp",over=[.08,.30,.50,.02],f=[(1,(-10.4,-5.6,-4.),2.3),(2,(12.,-1.4,4.),2.7),(3,(-9.6,1.4,4.),2.1)]),
]
class Set(Bolt):
    def mesh(s,k=1.,add=0.,flip=False):
        v=[];f=[]
        for P,R,h in s.L:
            n=len(P); sides=4 if max(R)>.34 else 3; t0=(P[1]-P[0]).normalized(); u=t0.orthogonal().normalized(); base=len(v)
            for i in range(n):
                t=((P[min(n-1,i+1)]-P[i]).normalized() if i<n-1 else V((0,0,0)))+((P[i]-P[i-1]).normalized() if i else V((0,0,0))); t=t.normalized() if t.length>1e-4 else t0
                u=(u-t*u.dot(t)).normalized(); w=t.cross(u); q=P[i]; ad=add*(.30+.70*min(1,R[i]/.34))
                if add and i in(0,n-1): q=q+t*add*(1.5 if i else -.8)
                rr=R[i]*k+(ad if 0<i<n-1 else ad*.3)
                for j in range(sides): a=2*math.pi*(j+.5)/sides; v.append(q+(u*math.cos(a)+w*math.sin(a))*rr)
            for i in range(n-1):
                for j in range(sides):
                    a,b=base+i*sides+j,base+i*sides+(j+1)%sides
                    for t3 in ((a,b,b+sides),(a,b+sides,a+sides)): f.append(t3[::-1] if flip else t3)
        return v,f
def rag(r,a=.55,b=1.35): return r.uniform(a,b)
def crack(sh,seed):
    B=Set(seed); r=B.r; K=[W(p) for p in sh['k']]; Q=[];R=[]
    for i in range(4):
        s=jag(K[i],K[i+1],4 if i==0 else 3 if (K[i+1]-K[i]).length>8 else 2,.045 if i==0 else .085,r); m=len(s)-1; big=.25*sh['w'][i]
        for k in range(m): Q.append(s[k]); R.append(big*rag(r)*(1.25-.55*abs(k/m-.35)))
    Q.append(K[4]); R.append(.10); R[0]=.25; B.add(Q,R)
    for c,d,w in sh['f']: B.fork(K[c],W(d),V(W(d)).length*1.12,.24*w,0,1.,2,.0)
    for c in (1,2): B.fork(K[c].lerp(K[c+1],.55),W((r.choice((-1,1))*.8,-.75,r.uniform(-.9,.9))),r.uniform(4.5,6.),.30,1,1.,2,.05)
    return B
def hops(seed,n,r0,r1,peak,th,up,air):
    """roots that stand up and jump outward: some land again, some shoot out into the air"""
    B=Set(seed); r=B.r
    for k in range(n):
        a=2*math.pi*(k+r.uniform(-.28,.28))/n; d=lambda x:V((math.cos(x),math.sin(x),0)); p=d(a)*r0*r.uniform(.8,1.2); a2=a+r.uniform(-.38,.38); fly=k%2==0 and air; m=7; P=[]
        if fly:
            q=d(a2)*r1*r.uniform(.75,1.)+V((0,0,air*r.uniform(.65,1.15)))
            for i in range(m+1): s=i/m; w=p.lerp(q,s); w.z=q.z*s**.85; P.append(w+(rvec(r)*.12*(q-p).length if 0<i<m else V((0,0,0))))
        else:
            q=d(a2)*r1*r.uniform(.85,1.1); h=peak*r.uniform(.7,1.2)
            for i in range(m+1): s=i/m; w=p.lerp(q,s**.85); w.z=math.sin(s**.8*math.pi)**.8*h; P.append(w+(rvec(r)*.13*(r1-r0) if 0<i<m else V((0,0,0))))
        for w in P: w.z=max(w.z,.05)
        t=th*r.uniform(.75,1.25)*(1.25 if fly else 1.); B.add(P,[t*(1.15-.95*i/m)*rag(r,.7,1.25) if i<m else .02 for i in range(m+1)])
        B.fork(P[3 if k%2 else 4],d(a2+r.uniform(-.6,.6))*.9+V((0,0,.8 if fly else .5)),up*r.uniform(.7,1.2),t*.66,1,1.,2,-.05)
    return B
def arc(seed,L,h,th):
    B=Set(seed); r=B.r; P=[V((L*(i/7-.5),0,math.sin(i/7*math.pi)*h))+(V((r.uniform(-.2,.2),r.uniform(-.45,.45),r.uniform(-.45,.45))) if 0<i<7 else V((0,0,0))) for i in range(8)]; B.add(P,[th*math.sin((i+.25)/7.5*math.pi)*rag(r,.7,1.3) for i in range(8)]); B.fork(P[3],V((.6,.2,.9)),1.5,th*.7,1,1.,0,0.); return B
M_={}
for i,s in enumerate(SHAPES): M_[f"crack{i}"]=(crack(s,31+7*i),.17)
M_["root0"]=(hops(5,10,.5,7.4,4.0,.60,5.0,10.5),.20); M_["root1"]=(hops(9,11,3.6,13.5,3.9,.46,3.6,5.5),.17); M_["root2"]=(hops(14,12,8.,19.5,2.9,.36,3.4,3.6),.15); M_["arc0"]=(arc(3,4.6,1.4,.22),.10); M_["arc1"]=(arc(8,3.8,.8,.19),.10)
bpy.ops.wm.read_factory_settings(use_empty=True); dst=[p for p in glob.glob(os.path.expanduser(r"~\AppData\Local\Roblox\Versions\*\content\n2r"))]; mid={}
for name,(B,edge) in M_.items():
    for part,(v,f) in (("c",B.mesh()),("h",B.mesh(1.18,edge,True))):
        g=[V((p.x,p.z,-p.y)) for p in v]; lo=V([min(p[i] for p in g) for i in range(3)]); hi=V([max(p[i] for p in g) for i in range(3)]); c=(lo+hi)/2; mid[f"{name}{part}"]=[round(x,3) for x in c]+[round(x,3) for x in hi-lo]+[len(f)]
        T_=[]
        for t in f:
            a,b,d=[g[i]-c for i in t]; n=(b-a).cross(d-a); n=n.normalized() if n.length>1e-9 else V((0,1,0)); T_.append("".join(f"[{p.x:.4f},{p.y:.4f},{p.z:.4f}][{n.x:.3f},{n.y:.3f},{n.z:.3f}][0,0,0]" for p in (a,b,d)))
        for p in dst: os.makedirs(os.path.join(p,"ink"),exist_ok=True); open(os.path.join(p,"ink",f"{name}{part}{TAG}.mesh"),"w",newline="\n").write(f"version 1.01\n{len(f)}\n"+"".join(T_)+"\n")
        me=bpy.data.meshes.new(name+part); cb=V((c.x,-c.z,c.y)); me.from_pydata([tuple(p-cb) for p in v],[],f); o=bpy.data.objects.new(name+part,me); bpy.context.scene.collection.objects.link(o); mt=bpy.data.materials.new(name+part); me.materials.append(mt); o.location=(len(mid)*30,0,0)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,"inkthunder.glb"),export_format='GLB',export_materials='EXPORT',export_apply=True)
fv=lambda p:"V3(%s)"%", ".join(f"{x:g}" for x in p)
with open(os.path.join(OUT,"shapes.luau"),"w",newline="\n") as fh:
    fh.write("local MID = { -- middle and size of every mesh\n"+"".join(f"\t{k} = {{ {fv(x[:3])}, {fv(x[3:6])} }},\n" for k,x in mid.items())+"}\nlocal SHAPES = {\n")
    for s in SHAPES: fh.write("\t{ at = { "+", ".join(fv(p) for p in s['k'])+" }, wide = { "+", ".join(map(str,s['w']))+" }, pic = \""+s['pic']+"\", over = { "+", ".join(map(str,s['over']))+" }, fork = { "+", ".join(f"{{ {c+1}, {fv(d)}, {w} }}" for c,d,w in s['f'])+" } },\n")
    fh.write("}\n")
print("TRIS",{k:x[6] for k,x in mid.items()})
