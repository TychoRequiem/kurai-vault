"""The title scene of the main menu: the approved rain plate picture, wider to the right, with a stone for the character to stand on.
blender -b --python menu_scene.py    env: LOW=percent, WHO=1 (only the part round the feet, with the shadow and reflection of someone standing there)"""
import sys,os;sys.dont_write_bytecode=True
R=r"C:\Users\matvo\Documents\Claude Game";sys.path.insert(0,R+r"\branding\work");sys.argv=[sys.argv[0],'--']
import brand3d as B
from brand3d import *
OUT=os.path.dirname(os.path.abspath(__file__))
W,H=2580,1080;K=1.6          # K = studs per scene unit
STAND=(5.86,-1.67,.17)        # where the feet are
CAM,TO,LENS,FOC,FS=(4.2,-15.2,2.7),(.25,0,1.55),43*1920/W,15.6,.45*1920/W
SHIFT=((W-1920)/2)/W          # the approved frame is the left 1920 of the wide one
def slab(f):
    cx,cy=STAND[0]+.1,STAND[1]-6-.05
    def g(x,y):
        z=f(x,y);n=vnoise(x,y,.8,21)*.16+vnoise(x,y,.25,22)*.05;d=np.hypot((x-cx)/1.75,(y-cy)/1.05)+n
        k=np.clip((1.02-d)/.10,0,1);k=k*k*(3-2*k);o=np.clip((1.35-d)/.25,0,1)
        z=np.minimum(z,z*(1-o)-.06*o);return z*(1-k)+(STAND[2]+vnoise(x,y,.5,23)*.018+vnoise(x,y,.12,24)*.006)*k
    return g
def grid2(w,h,nx,ny,f,m,at=(0,0,0)):
    # fewer points, close together near the camera and wide apart in the distance; written straight into the mesh, no big Python lists
    u=np.linspace(-1,1,nx);t=np.linspace(0,1,ny);x,y=np.meshgrid(w/2*(.45*u+.55*u**3),-h/2+h*(.35*t+.65*t*t));z=f(x,y)
    v=np.stack([x+at[0],y+at[1],z+at[2]],-1).reshape(-1,3).astype(np.float32);i=np.arange(nx*ny,dtype=np.int32).reshape(ny,nx)
    q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1);n=len(q)//4;me=bpy.data.meshes.new('g')
    me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(len(q));me.loops.foreach_set('vertex_index',q);me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(0,len(q),4,dtype=np.int32))
    me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(n,bool));me.materials.append(m);o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);return o
def peak():
    import ctypes,ctypes.wintypes as W_
    class C(ctypes.Structure):_fields_=[('cb',W_.DWORD),('pf',W_.DWORD)]+[(k,ctypes.c_size_t) for k in('pw','ws','a','b','c','d','page','peak')]
    c=C();c.cb=ctypes.sizeof(c);k=ctypes.windll.kernel32;k.GetCurrentProcess.restype=W_.HANDLE;g=ctypes.windll.psapi.GetProcessMemoryInfo;g.argtypes=[W_.HANDLE,ctypes.c_void_p,W_.DWORD];g(k.GetCurrentProcess(),ctypes.byref(c),c.cb);return 'MEM peak working %d MB, committed %d MB'%(c.pw>>20,c.peak>>20)
def box_(n,s,at,rz,col=(.12,.13,.16)):
    o=B.SC['box'](s,at,simple(n,col,.7),rz=rz,bev=.02);return o
def lamp(at,s):
    # a paper lantern: soft ribs, brightest in the middle, darker to the sides and at the ribs, dark wooden rings
    F=2*math.pi/(.135*s);n=B.SC['N']('lamp');fc=n.n('ShaderNodeLayerWeight');fc.inputs['Blend'].default_value=.42
    sp=n.n('ShaderNodeSeparateXYZ');n.L(n.n('ShaderNodeNewGeometry').outputs['Position'],sp.inputs[0])
    rib=n.rng(n.math('SINE',n.math('MULTIPLY',n.math('SUBTRACT',sp.outputs['Z'],at[2]),F)),-1.,.1,.42,1.)
    n.b.inputs['Base Color'].default_value=(.30,.13,.05,1);n.b.inputs['Roughness'].default_value=.8;n.b.inputs['Emission Color'].default_value=(1,.17,.022,1)
    n.v(n.b.inputs['Emission Strength'],n.math('MULTIPLY',rib,n.rng(fc.outputs['Facing'],.10,.95,.80,.14)))
    pr=[]
    for i in range(121):
        z=-.56+1.12*i/120;pr.append(((.20+.30*math.cos(z/.62*math.pi/2)**.8)*s*(1+.022*math.sin(F*z*s)),z*s))
    o=B.SC['revolve'](pr,at,n.m,72);w=simple('lampring',(.035,.022,.015),.5)
    for z in(-.58,.58):B.SC['revolve']([(0,(z-.05)*s),(.25*s,(z-.05)*s),(.27*s,z*s),(.25*s,(z+.05)*s),(0,(z+.05)*s)],at,w)
    return o
def extra(m,rr):
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.location.y>5:o.visible_glossy=False
    lamp((4.5,2.6,.85),1.35)
    l=bpy.data.lights.new('p','POINT');l.energy=170;l.color=(1,.38,.10);l.shadow_soft_size=.7;o=bpy.data.objects.new('p',l);o.visible_glossy=False;o.location=(4.6,1.2,1.5);bpy.context.collection.objects.link(o)
    if os.environ.get('WHO'):
        a=math.radians(-14);c,s=math.cos(a),math.sin(a)
        for i,(x,z,w,h) in enumerate(((-.5,1,1,2),(.5,1,1,2),(0,3,2,2),(-1.5,3,1,2),(1.5,3,1,2),(0,4.55,1.2,1.1))):
            box_('d%d'%i,(w/K*.98,1/K,h/K*.99),(STAND[0]+x/K*c,STAND[1]+x/K*s,STAND[2]+z/K),a,(.42,.30,.24) if i==5 else (.028,.036,.042)).visible_camera=False
    cam_=B.SC['camera'](CAM,TO,LENS,FOC,FS,(W,H));cam_.data.shift_x=SHIFT
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update();sc=bpy.context.scene
    for n,p in(('feet',STAND),('head',(STAND[0],STAND[1],STAND[2]+5/K))):
        q=wv(sc,cam_,Vector(p));print('PIX',n,round(q.x*W,1),round((1-q.y)*H,1),'depth',round(q.z,3))
    print('ROT',[round(v,6) for r in cam_.matrix_world.to_3x3() for v in r])
    print('BAND',[len(o.data.vertices) for o in bpy.data.objects if o.type=='MESH'][:12])
    name='menu_wide'
    if os.environ.get('WHO'):
        name='menu_feet';r_=sc.render;r_.use_border=r_.use_crop_to_border=True;x0,y0,x1,y1=1480,560,2240,1080
        r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H
    part=os.environ.get('PART')   # 0-3: one upright quarter, 24 px over its edges
    if part:
        i=int(part);name='menu_part%d'%i;r_=sc.render;r_.use_border=r_.use_crop_to_border=True
        r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=max(0,645*i-24)/W,min(W,645*i+669)/W,0,1
    sc.render.use_simplify=True;sc.cycles.texture_limit_render='1024';sc.cycles.use_auto_tile=True;sc.cycles.tile_size=512;sc.render.use_persistent_data=False
    low=os.environ.get('LOW')
    if low:sc.render.resolution_percentage=int(low);sc.cycles.samples=48
    else:
        sc.render.resolution_percentage=100;sc.render.resolution_x,sc.render.resolution_y=W,H
        sc.cycles.samples=64
    sc.render.filepath=os.path.join(OUT,name+('_low' if low else '')+'.png');bpy.ops.render.render(write_still=True);print('DONE',name,peak())
t=B.TS.replace("camera((0,-16.5,3.1),(0,0,.62),46,16.8,.35);shoot('title')","EXTRA(m,rr)").replace("(5.15,1.1,1.05)","(-5.35,.9,1.05)").replace("exp=.35","exp=.55").replace("range(30)","range(0)").replace("grid(30,31,900,900,rip,w.m,(0,8.5,.045))","GRID2(46,46,480,480,rip,w.m,(0,6,.045))").replace("grid(30,31,700,720,f,g.m,(0,8.5,0))","GRID2(46,46,480,480,SLAB(f),g.m,(0,6,0))").replace("ww,hh=46,26","ww,hh=84,42").replace("(-ww/2,30,-6)","(-ww/2,30,-12)").replace("(ww/2,30,-6)","(ww/2,30,-12)").replace("hh-6","hh-12")
assert 'SLAB(f)' in t and 'EXTRA(m,rr)' in t
B.SC['EXTRA']=extra;B.SC['SLAB']=slab;B.SC['GRID2']=grid2;exec(t,B.SC);B.SC['title']()
