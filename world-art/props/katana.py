"""Main katana, remade (2026-12-22, owner request): slim curved blade, round iron guard, dark cord over ray skin, plain black sheath.
python katana.py tex   -> katana_color/metal/rough.png (512)
gentle_blender katana.py prev|export -> chk_katana.jpg / katana.glb
Part frames match the game's Equip parts: long axis = Roblox Y (Blender Z here), grip up, cutting edge toward Roblox -Z (Blender +Y). Blade part 6.0 long, sheath 4.79, sheathed grip 1.19."""
import sys,os,math
D=os.path.dirname(os.path.abspath(__file__))
if 'tex' in sys.argv:
    import numpy as np
    from PIL import Image
    from scipy.ndimage import gaussian_filter as G
    S=1024; r=np.random.default_rng(4); y,x=np.mgrid[0:S,0:S]/S; v=1-y; u=x; n=lambda sx,sy:(lambda a:a/a.std())(G(r.normal(size=(S,S)),(sy,sx),mode='wrap'))
    C=np.zeros((S,S,3))+.1; M=np.zeros((S,S)); R=np.zeros((S,S))+.6
    def put(m,c,mt,ro): C[m]=(np.broadcast_to(c,C.shape))[m]; M[m]=np.broadcast_to(mt,M.shape)[m]; R[m]=np.broadcast_to(ro,R.shape)[m]
    # blade: v .75 = edge, 1 = spine
    t=(v-.75)/.25; ham=.30+.045*np.sin(u*62+1.3*np.sin(u*17))+.03*np.sin(u*131+2)+.012*n(6,3); e=1/(1+np.exp((t-ham)/.018)); gr=n(60,1.2)*.012
    st=.56+.05*np.clip((t-.62)/.03,0,1)*-1+gr+.16*np.exp(-((t-.62)/.012)**2); c=st+e*(.30-.0*t)+.10*np.exp(-((t-ham)/.03)**2)
    put(v>=.745,np.stack([c*.97,c*.99,c*1.03],-1),.78,.30+.16*e+n(20,2)*.015)
    # grip: cord crossing over ray skin, u along, v around (two rows of diamonds)
    a=(u-0)/.5*7; b=(v-.40)/.32*2; p=np.abs(((a+b)%1)-.5)*2; q=np.abs(((a-b)%1)-.5)*2; open_=np.minimum(p,q); gap=np.clip((open_-.60)/.05,0,1); over=np.where(((np.floor(a+b)+np.floor(a-b))%2)>0,p,q)
    sk=.80+.07*np.clip(n(2.2,2.2),-1.5,1.5); cord=.105+.05*(1-over)+.018*np.sin((a+b)*60)+n(3,3)*.006; edge=1-.65*np.exp(-((open_-.60)/.05)**2)
    c=np.stack([gap*sk*1.0+(1-gap)*cord*.92,gap*sk*.94+(1-gap)*cord*.96,gap*sk*.80+(1-gap)*cord*1.22],-1)*edge[...,None]; put((v>=.40)&(v<.735)&(u<.505),c,0,.72+.12*(1-gap))
    # sheath: black lacquer, faint wear
    w=np.clip(n(90,2)-1.7,0,1)*.05+np.clip(n(3,3)-2.6,0,1)*.10; c=.036+w+n(120,40)*.003; put((v>=.18)&(v<.385),np.stack([c*1.05,c,c*1.05],-1),0,.26+w*3+np.abs(n(50,30))*.03)
    # brass, iron
    k=n(5,5)*.03+n(30,2)*.02; put((u>=.53)&(u<.74)&(v>=.40)&(v<.735),np.stack([.56+k*.6,.43+k*.5,.23+k*.3],-1),.85,.36+k)
    k=n(9,9)*.02+n(3,3)*.012; put((u>=.76)&(v>=.40)&(v<.735),np.stack([.17+k,.165+k,.17+k],-1),.7,.52+k*2)
    f=lambda a:Image.fromarray((a.clip(0,1)*255).astype('uint8')).resize((512,512),Image.LANCZOS)
    f(C).save(D+'/katana_color.png'); f(M).convert('L').save(D+'/katana_metal.png'); f(R).convert('L').save(D+'/katana_rough.png'); print('tex ok'); sys.exit()
import bpy
from mathutils import Vector as V
BR=(.55,.45,.72,.70); IR=(.78,.45,.97,.70)
class B:
    def __init__(s): s.v=[]; s.f=[]; s.uv=[]
    def quad(s,p,uv): i=len(s.v); s.v+=p; s.f.append(tuple(range(i,i+len(p)))); s.uv.append(uv)
def bend(z,z0,L,k): t=max(0,min(1.15,(z0-z)/L)); return -k*t**1.8          # tip leans to the spine side (-Y)
def loft(b,secs,reg,mode='patch',close=True):
    """secs: list of (z,[(x,y)..]); outward faces"""
    n=len(secs[0][1]); Z0,Z1=secs[0][0],secs[-1][0]; acc=[0]
    for i in range(len(secs)-1): acc.append(acc[-1]+max(1e-4,abs(secs[i+1][0]-secs[i][0])))
    for i in range(len(secs)-1):
        for j in range(n):
            j1=(j+1)%n; P=[V((*secs[a][1][c],secs[a][0])) for a,c in((i,j),(i+1,j),(i+1,j1),(i,j1))]; u0,u1=acc[i]/acc[-1],acc[i+1]/acc[-1]; w0,w1=j/n,(j+1)/n; r=reg; f=lambda u,w:(r[0]+(r[2]-r[0])*u,r[1]+(r[3]-r[1])*w); b.quad(P,[f(u0,w0),f(u1,w0),f(u1,w1),f(u0,w1)])
    if close:
        for a,rv in((0,False),(-1,True)): q=[V((x,y,secs[a][0])) for x,y in secs[a][1]]; q=q if rv is False else q[::-1]; b.quad(q,[(reg[0]+.02+.04*math.cos(i),reg[1]+.05+.04*math.sin(i)) for i in range(n)])
def oval(rx,ry,n=14,cy=0,p=2.0): return [(rx*math.copysign(abs(math.cos(t))**(2/p),math.cos(t)),cy+ry*math.copysign(abs(math.sin(t))**(2/p),math.sin(t))) for t in[2*math.pi*i/n for i in range(n)]]
def hilt(b,g):
    """guard + grip + end cap; g = height of the guard's lower face"""
    loft(b,[(g+z,oval(r,r,28)) for z,r in((.060,.176),(.060,.205),(.050,.212),(.010,.212),(0,.205),(0,.176))],IR,close=False)
    loft(b,[(g+z,oval(r,r,28)) for z,r in((.052,.10),(.052,.182),(.008,.182),(.008,.10))],IR,close=False)
    top=g+1.19; N=10; sh=lambda t:1-.10*math.sin(math.pi*t)
    loft(b,[(z,oval(rx,ry,14)) for z,rx,ry in((g+.19,.080,.112),(g+.185,.088,.120),(g+.075,.088,.120),(g+.06,.080,.112))],BR,close=False)
    loft(b,[(top-.10-(top-.10-g-.18)*i/N,oval(.078*sh(i/N),.110*sh(i/N),16,p=2.3)) for i in range(N+1)],(.0,.405,.5,.73),close=False)
    loft(b,[(z,oval(rx,ry,14)) for z,rx,ry in((top,.050,.078),(top-.015,.074,.104),(top-.06,.086,.118),(top-.115,.084,.116),(top-.12,.07,.10))],IR)
def katana():
    b=B(); g=1.81; hilt(b,g); L=4.81; k=.105
    loft(b,[(z,oval(rx,ry,10,0,3.2)) for z,rx,ry in((g+.02,.034,.082),(g-.17,.031,.078),(g-.175,.02,.06))],BR,close=False)
    N=22; W=.074; T=.021; rows=[]      # half width, half thickness
    for i in range(N+1):
        t=i/N; z=g-.02-(L-.24)*t; w=W*(1-.20*t); th=T*(1-.25*t); c=bend(z,g,L,k); rows.append((z,c,w,th))
    zt,c,w,th=rows[-1]; tip=[(zt-.10,c-.012,w*.80,th*.9),(zt-.17,c-.030,w*.52,th*.7),(-3.0,c-.058,.004,.002)]
    R=rows+tip; Lz=[(R[0][0]-r[0])/(R[0][0]+3.0) for r in R]
    def pts(r): z,c,w,th=r; return [V((0,c+w,z)),V((th,c-w*.24,z)),V((th*.55,c-w,z)),V((-th*.55,c-w,z)),V((-th,c-w*.24,z))]
    vv=[.752,.905,.995,.995,.905]
    for i in range(len(R)-1):
        A,Q=pts(R[i]),pts(R[i+1])
        for j in range(5): j1=(j+1)%5; b.quad([A[j],A[j1],Q[j1],Q[j]],[(Lz[i],vv[j]),(Lz[i],vv[j1]),(Lz[i+1],vv[j1]),(Lz[i+1],vv[j])])
    return b
def sheath(ext=False):
    b=B(); H=4.79/2; o=.036; N=16; reg=(0,.19,1,.375)
    cy=lambda z:o+bend(z,H,4.79,.092); S=[]
    for i in range(N+1): t=i/N; z=H-.10-(4.79-.22)*t; S.append((z,oval(.070*(1-.10*t),.108*(1-.12*t),14,cy(z),2.4)))
    loft(b,S,reg,close=False); loft(b,[(z,oval(rx,ry,14,cy(z),2.4)) for z,rx,ry in((H,.040,.08),(H,.074,.112),(H-.02,.080,.118),(H-.10,.080,.118),(H-.115,.068,.105))],IR,close=False); e=-H
    loft(b,[(z,oval(rx,ry,14,cy(z),2.4)) for z,rx,ry in((e+.14,.061,.093),(e+.13,.071,.104),(e+.03,.070,.102),(e,.052,.082))],IR)
    loft(b,[(z,oval(rx,ry,12,cy(z),2.2)) for z,rx,ry in((H-.50,.066,.10),(H-.51,.084,.122),(H-.60,.084,.122),(H-.61,.066,.10))],IR,close=False); return b
def hiltonly(): b=B(); hilt(b,-1.19/2); return b
def build(n,b,mat):
    me=bpy.data.meshes.new(n); me.from_pydata(b.v,[],b.f); uv=me.uv_layers.new(name='UV'); i=0
    for q in b.uv:
        for c in q: uv.data[i].uv=c; i+=1
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0004); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(32)); v=[x.co for x in me.vertices]; lo=[min(p[i] for p in v) for i in range(3)]; hi=[max(p[i] for p in v) for i in range(3)]
    print('PART',n,'tris',sum(len(p.vertices)-2 for p in me.polygons),'size xyz(roblox)',[round(hi[i]-lo[i],3) for i in(0,2,1)],'centre',[round((hi[i]+lo[i])/2,4) for i in(0,2,1)]); return o
a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True)
m=bpy.data.materials.new('katana'); m.use_nodes=True; nt=m.node_tree; bs=nt.nodes['Principled BSDF']
for f,s,cs in(('color','Base Color','sRGB'),('metal','Metallic','Non-Color'),('rough','Roughness','Non-Color')): t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{D}/katana_{f}.png'); t.image.colorspace_settings.name=cs; nt.links.new(t.outputs[0],bs.inputs[s])
K=build('Katana',katana(),m); S=build('SheatheMain',sheath(),m); H=build('SheatheHilt',hiltonly(),m)
if 'export' in a:
    from mathutils import Matrix   # Roblox turns imported meshes 180 about up, so turn them back here
    for o in(K,S,H): o.data.transform(Matrix.Rotation(math.pi,4,'Z')); o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=D+'/katana.glb',use_selection=True,export_image_format='NONE',export_yup=True); print('EXPORTED')
else:
    from mathutils import Matrix
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.60,.70,1); w.node_tree.nodes['Background'].inputs[1].default_value=.9
    l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); l.data.energy=3; l.rotation_euler=(math.radians(40),math.radians(20),0); sc.collection.objects.link(l)
    # lay everything flat, seen from above: long axis -> X, edge -> up the picture
    T=lambda x,y:Matrix.Translation((x,y,0))@Matrix(((0,0,1,0),(0,1,0,0),(-1,0,0,0),(0,0,0,1)))
    K.matrix_world=T(0,.9); S.matrix_world=T(-.6,-.1); H.matrix_world=T(-.6+2.98,-.1+.038)
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; c.type='ORTHO'; sc.render.engine='BLENDER_EEVEE'; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='JPEG'
    for f,x,y,sc_,r in(('chk_katana.jpg',0,.4,6.6,(1600,560)),('chk_katana_grip.jpg',2.0,.4,2.3,(1600,1000))): o.location=(x,y,10); c.ortho_scale=sc_; sc.render.resolution_x,sc.render.resolution_y=r; sc.render.filepath=D+'/'+f; bpy.ops.render.render(write_still=True)
