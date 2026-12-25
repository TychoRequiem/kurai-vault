"""blender -b --python pieces.py -- name [name...]"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
def bow(a,k=.018,q=.10):
    a[:,2]+=-k*a[:,0]**2-q*a[:,1]**2;return a
def nick(a,seed=0,amt=.02,hx=3.2,hy=.64):
    """uneven hand-cut outline: push the rim in and out"""
    x,y=a[:,0].copy(),a[:,1].copy();ex=np.clip(np.abs(x)-(hx-.25),0,None)/.25;ey=np.clip(np.abs(y)-(hy-.12),0,None)/.12
    n=vnoise(x,y*0+x*.3,.35,seed)*.6+vnoise(x,y,.09,seed+1)*.4;a[:,1]+=-np.sign(y)*ey*amt*(n+.3);n=vnoise(y,y*.3,.2,seed+2);a[:,0]+=-np.sign(x)*ex*amt*(n+.3)
    return a
def plate():
    reset();studio();P=glb('plate');m=steel('steel','plate',6.4,1.28);rm=steel('riv','plate',6.4,1.28,bare=(.62,.58,.50),wear=1.2)
    for o in P:
        if o.name.startswith('plate'):
            remesh(o,.013,5);apply(o);warp(o,lambda a:bow(nick(a,4)));o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.data.materials.append(m)
        else:
            warp(o,bow);o.data.shade_smooth();o.data.materials.append(rm)
    cam(6.8,1.6,300);shoot('plate')
def sheetmat(name,w,h,cloth=True,bump=.012,cx=0,cy=0,spec=.25):
    s=N(name);uv=s.uv(w,h,cx,cy);c=img(s.t,M+name+'_c.png','sRGB');a=img(s.t,M+name+'_a.png');hh=img(s.t,M+name+'_h.png')
    for i in(c,a,hh):s.L(uv,i.inputs[0])
    s.L(c.outputs[0],s.b.inputs['Base Color']);s.L(a.outputs[0],s.b.inputs['Alpha']);s.b.inputs['Roughness'].default_value=.86 if cloth else .78;s.b.inputs['Specular IOR Level'].default_value=spec
    bp=s.n('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=bump;s.L(hh.outputs[0],bp.inputs['Height']);s.L(bp.outputs[0],s.b.inputs['Normal'])
    if cloth:s.b.inputs['Sheen Weight'].default_value=.25;s.b.inputs['Sheen Roughness'].default_value=.5
    return s.m
def grid(w,h,nx,ny,f,m,at=(0,0,0)):
    x,y=np.meshgrid(np.linspace(-w/2,w/2,nx),np.linspace(-h/2,h/2,ny));z=f(x,y);v=np.stack([x+at[0],y+at[1],z+at[2]],-1).reshape(-1,3)
    i=np.arange(nx*ny).reshape(ny,nx);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('g');me.from_pydata(v.tolist(),[],q.tolist());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(m);o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);return o
def simple(name,col,ro=.6,metal=0.,nsc=14.,var=.5,bump=.004,sheen=0):
    s=N(name);n=s.noise(nsc);s.L(s.mix(n,tuple(c*(1-var) for c in col),tuple(min(1,c*(1+var)) for c in col)),s.b.inputs['Base Color']);s.b.inputs['Metallic'].default_value=metal;s.v(s.b.inputs['Roughness'],s.rng(n,.3,.7,max(.05,ro-.12),min(1,ro+.12)))
    bp=s.n('ShaderNodeBump');bp.inputs['Distance'].default_value=bump;s.L(s.noise(nsc*5),bp.inputs['Height']);s.L(bp.outputs[0],s.b.inputs['Normal']);s.b.inputs['Sheen Weight'].default_value=sheen;return s.m
def tube(pts,r,m,name='c'):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;sp=c.splines.new('NURBS');sp.points.add(len(pts)-1);sp.use_endpoint_u=True;sp.order_u=3
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    c.materials.append(m);o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);return o
def cord(path,r,m,turns=9.):
    """two-ply twisted cord along a polyline (Vector list, dense)"""
    P=[Vector(p) for p in path];n=len(P)
    for ph in(0,math.pi):
        out=[]
        for i,p in enumerate(P):
            t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized();b=t.cross(Vector((0,0,1)));b=b.normalized() if b.length>.01 else Vector((1,0,0));a=turns*2*math.pi*i/n+ph;out.append(p+(b*math.cos(a)+t.cross(b)*math.sin(a))*r*.62)
        tube(out,r*.66,m)
FO=lambda sd,cell,amp:(lambda x,y:vnoise(x*.16,y+x*.10,cell,sd)*amp+vnoise(x*.25,y*1.2-x*.08,cell*.6,sd+1)*amp*.35)
def band():
    reset(128);studio();m=sheetmat('band',4.2,1.36)
    def f(x,y):
        g=1-np.clip((x+2.1)/4.2,0,1);z=FO(5,.42,.20)(x,y*(1+.35*(1-g)))+.05*np.sin(y*8+x*.8)*(1-g)**2;return z
    grid(4.2,1.36,700,240,f,m);cam(4.2,1.36,300);shoot('band')
def patch():
    reset(128);studio();m=sheetmat('patch',.78,.78,bump=.008);grid(.78,.78,160,160,FO(9,.3,.03),m);th=simple('thr',(.13,.098,.05),.85,nsc=60,sheen=.15);r=random.Random(3)
    k=.285
    for side in range(4):
        for i in range(8):
            t=-k+(i+.5)*2*k/8;l=.021;j=lambda:r.uniform(-.006,.006);p=[(t-l,k),(t-l*.4,k),(t+l*.4,k),(t+l,k)];zz=(.006,.026,.026,.006);q=[(a,b+j()) for a,b in p]
            for s in range(side):q=[(-b,a) for a,b in q]
            tube([(a,b,z) for (a,b),z in zip(q,zz)],.0048,th)
    cam(.78,.78,1000);shoot('patch')
def _paper(n,w,h,px,curl=.10,seed=1,nx=300,ny=100,bump=.02,creases=()):
    def f(x,y):
        z=vnoise(x,y,1.1,seed)*.10+vnoise(x,y,.35,seed+1)*.022
        e=np.clip((np.abs(x)-w/2+.35)/.35,0,1)**2;ey=np.clip((np.abs(y)-h/2+.18)/.18,0,1)**2;z+=curl*e*(.4+.6*vnoise(y,x*0,.5,seed+3))+curl*.5*ey*vnoise(x,y*0,.6,seed+4)
        for ax,p in creases:
            u=(x-(p-.5)*w) if ax=='x' else (y+(p-.5)*h);z+=-.035*np.exp(-np.abs(u)/.10)
        return z
    grid(w,h,nx,ny,f,sheetmat(n,w,h,False,bump));cam(w,h,px);shoot(n)
def strip():reset(110);studio();_paper('strip',2.5,.5,440,.07,2,400,90,.012,[('x',.62)])
def cast():reset(110);studio();_paper('cast',5.6,.96,300,.10,3,600,110,.014,[('x',.2),('x',.4),('x',.6),('x',.8)])
def chak():reset(110);studio();_paper('chak',.95,1.25,560,.06,4,160,200,.010);reset(110);studio();_paper('chakb',.95,1.25,560,.09,5,160,200,.010)
def waxmat():
    s=N('wax');s.b.inputs['Base Color'].default_value=(.085,.008,.007,1);s.b.inputs['Subsurface Weight'].default_value=.15;s.b.inputs['Subsurface Radius'].default_value=(.05,.01,.01);n=s.noise(18.);s.v(s.b.inputs['Roughness'],s.rng(n,.3,.7,.28,.62));bp=s.n('ShaderNodeBump');bp.inputs['Distance'].default_value=.012;s.L(s.noise(30.),bp.inputs['Height']);s.L(bp.outputs[0],s.b.inputs['Normal']);return s.m
def sheet():
    reset(110);studio();w,h=6.,8.9
    def f(x,y):
        z=vnoise(x,y,2.2,7)*.16+vnoise(x,y,.6,8)*.03
        for q in(y+(.335-.5)*h,y+(.668-.5)*h):z-=.07*np.exp(-np.abs(q)/.22)
        z-=.05*np.exp(-np.abs(x)/.2);return z+.18*np.clip((np.abs(x)-w/2+.5)/.5,0,1)**2*np.clip(vnoise(y,x*0,1.2,9)+.2,0,1)
    grid(w,h,420,620,f,sheetmat('sheet',w,h,False,.018))
    # wax seal, thumb-pressed, plain split ring
    r=np.random.RandomState(5);A=np.linspace(0,2*np.pi,121)[:-1];R=np.linspace(0,1,40);v=[];rim=.40+.035*np.sin(3*A+1)+.022*np.sin(7*A)+.012*np.sin(13*A+2)
    for q in R:
        z=.13*np.clip(1-((q-.80)/.30)**2,0,1)+.05*(q<.8);z+=.03*math.exp(-((q-.45)/.07)**2)+(.03*math.exp(-(q/.12)**2))
        v+=[(1.95+rim[i]*q*math.cos(a),-3.45+rim[i]*q*math.sin(a),.10+(z if q<.995 else 0)+.008*r.randn()*(q>.6)) for i,a in enumerate(A)]
    fa=[(j*120+i,j*120+(i+1)%120,(j+1)*120+(i+1)%120,(j+1)*120+i) for j in range(39) for i in range(120)];me=bpy.data.meshes.new('wax');me.from_pydata(v,[],fa);me.shade_smooth();me.materials.append(waxmat());o=bpy.data.objects.new('wax',me);bpy.context.collection.objects.link(o)
    cam(w,h,190);shoot('sheet')
def hang():
    reset(110);studio();m=sheetmat('hang',7.,9.2,bump=.014)
    grid(7.,9.2,420,560,lambda x,y:vnoise(x,y*.16,1.0,3)*.26+vnoise(x*1.3,y*.3,.45,4)*.07+vnoise(x,y,1.6,6)*.10,m);cam(7.,9.2,180);shoot('hang')
def _steelpiece(name,sc=1,maps='plate',w=6.4,h=1.28,vox=.010,nk=.012,hx=1,hy=1,seed=4,wear=1.,bowk=(.012,.10),rust=1.):
    m=steel('s'+name,maps,w,h,wear=wear,rust=rust)
    for o in glb(name):
        if sc!=1:warp(o,lambda a:a*sc)
        big=o.dimensions.x>hx*.5
        if big:remesh(o,vox,4);apply(o);warp(o,lambda a:bow(nick(a,seed,nk,hx,hy) if nk else a,*bowk));o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        else:warp(o,lambda a:bow(a,*bowk));o.data.shade_smooth()
        o.data.materials.append(m)
def rail():reset();studio();_steelpiece('rail',hx=2.75,hy=.1,vox=.007,nk=.006,w=6.4,h=1.28,bowk=(.01,.3));cam(5.7,.32,320);shoot('rail')
def bar():reset();studio();_steelpiece('bar',hx=1.7,hy=.13,vox=.007,nk=.007,bowk=(.02,.3));cam(3.6,.40,480);shoot('bar')
def vplate():reset();studio();_steelpiece('vplate',hx=1.5,hy=.46,vox=.009,nk=.014,seed=9,bowk=(.03,.14));cam(3.2,1.1,480);shoot('vplate')
def disc():
    reset();studio();m=steel('disc','disc',2.3,2.3,wear=.9,rust=.9)
    for o in glb('disc'):
        remesh(o,.012,4);apply(o);warp(o,lambda a:np.stack([a[:,0]*(1+.012*vnoise(a[:,0],a[:,1],.3,3)),a[:,1]*(1+.012*vnoise(a[:,1],a[:,0],.3,4)),a[:,2]-.05*(a[:,0]**2+a[:,1]**2)],-1));o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.data.materials.append(m)
    cam(2.3,2.3,420);shoot('disc')
def signs():
    """struck relief: hands fused by voxel remesh, flattened, dull worn bronze-grey steel"""
    for i in range(1,7):
        reset(96);studio(1.15);m=steel('sg','disc',2.3,2.3,dark=(.17,.165,.155),bare=(.72,.68,.60),wear=1.1,rust=.45,bump=.02)
        P=glb(f'sign{i}');bpy.ops.object.select_all(action='DESELECT')
        for o in P:o.select_set(True)
        bpy.context.view_layer.objects.active=P[0];bpy.ops.object.join();o=P[0];remesh(o,.018,16,.5);apply(o);warp(o,lambda a:a*np.array([[1,1,.62]]));o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.data.materials.append(m);cam(2.3,2.3,230);shoot(f'sign{i}')
def coin():items(('coin',))
def items(only=None):
    st=lambda:steel('it','disc',2.3,2.3,dark=(.13,.135,.14),bare=(.66,.66,.65),wear=1.2,rust=.4,bump=.02)
    def go(n,rot,sc,mats,lift=0,k=1.4):
        if only and n not in only:return
        reset(110);studio(k);from mathutils import Matrix,Euler;D=mats()
        for o in glb('it_'+n):
            o.data.transform(Matrix.Scale(sc,4));o.matrix_world=Euler([math.radians(a) for a in rot],'XYZ').to_matrix().to_4x4()@Matrix.Translation((0,0,lift));o.data.shade_smooth() if n in('scroll','bandage','rice') or o.name[:4] in('wrap','ring','neck','grip') else None
            f=[v for q,v in D.items() if o.name.startswith(q)];o.data.materials.append(f[0] if f else D['*'])
        cam(2.2,2.2,240);shoot('it_'+n)
    cl=lambda c,n='cl':simple(n,c,.85,nsc=30,sheen=.3,bump=.01)
    once=lambda f:f
    go('kunai',(-78,0,-42),1.05,once(lambda:{'wrap':cl((.16,.145,.12)),'grip':cl((.05,.045,.04),'g'),'*':st()}),-.18)
    go('katana',(-86,0,-42),.86,once(lambda:{'wrap':cl((.045,.04,.045)),'grip':cl((.12,.10,.075),'g'),'guard':simple('br',(.32,.22,.09),.45,1.),'cap':simple('br2',(.32,.22,.09),.45,1.),'*':st()}),-.66)
    go('rice',(8,-14,4),1.15,once(lambda:{'wrap':cl((.012,.02,.012)),'*':simple('rc',(.56,.53,.46),.55,nsc=26,var=.18,bump=.05)}),0,1.)
    go('bandage',(-52,18,-14),1.15,once(lambda:{'*':simple('gz',(.30,.255,.185),.9,nsc=9,var=.35,bump=.02,sheen=.2)}),0,1.1)
    go('coin',(14,-10,0),1.0,once(lambda:{'*':steel('co','disc',2.3,2.3,dark=(.11,.070,.026),bare=(.62,.43,.17),rust=.5,wear=.9,bump=.03)}),0,1.3)
    go('scroll',(0,-10,38),1.0,once(lambda:{'roll':simple('pp',(.34,.26,.16),.8,nsc=10,bump=.01),'end':simple('wd',(.05,.028,.016),.45,nsc=20),'cap':simple('br',(.30,.21,.09),.45,1.),'cord':cl((.14,.012,.012))}),0,1.1)
def fill():
    """bar filling: neutral grey crazed lacquer, tinted per bar in game"""
    reset(110);studio(1.2);s=N('lac');mi=img(s.t,M+'plate_m.png');hi=img(s.t,M+'plate_h.png');uv=s.uv(6.4,1.28);s.L(uv,mi.inputs[0]);s.L(uv,hi.inputs[0]);sp=s.n('ShaderNodeSeparateColor');s.L(mi.outputs[0],sp.inputs[0]);n=s.noise(5.,8,.7);v=s.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE');v.inputs['Scale'].default_value=7.;s.L(s.n('ShaderNodeNewGeometry').outputs['Position'],v.inputs['Vector']);ck=s.math('MULTIPLY',s.rng(v.outputs['Distance'],.035,.0),s.rng(n,.50,.62))
    c=s.mix(n,(.30,.30,.30),(.62,.62,.62));c=s.mix(s.math('MULTIPLY',sp.outputs[1],.6),c,(.9,.9,.9));c=s.mix(ck,c,(.06,.06,.06));s.L(c,s.b.inputs['Base Color']);s.v(s.b.inputs['Roughness'],s.rng(n,.3,.7,.22,.5));b=s.n('ShaderNodeBump');b.inputs['Distance'].default_value=.03;s.L(s.math('SUBTRACT',hi.outputs[0],s.math('MULTIPLY',ck,.2)),b.inputs['Height']);s.L(b.outputs[0],s.b.inputs['Normal'])
    grid(5.44,.34,500,60,lambda x,y:-1.6*y*y-.003*x*x,s.m);cam(5.44,.34,300);shoot('fill')
def platebl():
    """same plate, same light, blood on it. The game overlay is this picture masked by the splash"""
    reset();studio();P=glb('plate');m=steel('steel','plate',6.4,1.28);t=m.node_tree;b=t.nodes['Principled BSDF'];L=t.links.new;uv=[q for q in t.nodes if q.type=='MAPPING' and q.inputs['Scale'].default_value[0]<1][0]
    im=img(t,M+'blood.png');ih=img(t,M+'blood_h.png');L(uv.outputs[0],im.inputs[0]);L(uv.outputs[0],ih.inputs[0])
    def mx(sock,val,color=False):
        x=t.nodes.new('ShaderNodeMix');src=sock.links[0].from_socket
        if color:x.data_type='RGBA'
        i,j,k=(6,7,2) if color else (2,3,0);L(im.outputs[0],x.inputs[0]);L(src,x.inputs[i]);x.inputs[j].default_value=val;L(x.outputs[k],sock)
    mx(b.inputs['Base Color'],(.050,.0032,.0025,1),True);mx(b.inputs['Metallic'],0.);mx(b.inputs['Roughness'],.24)
    bp=t.nodes.new('ShaderNodeBump');bp.inputs['Distance'].default_value=.03;bp.inputs['Strength'].default_value=.8;L(ih.outputs[0],bp.inputs['Height']);L(b.inputs['Normal'].links[0].from_socket,bp.inputs['Normal']);L(bp.outputs[0],b.inputs['Normal'])
    for o in P:
        if o.name.startswith('plate'):remesh(o,.013,5);apply(o);warp(o,lambda a:bow(nick(a,4)));o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        else:warp(o,bow);o.data.shade_smooth()
        o.data.materials.append(m)
    cam(6.8,1.6,300);shoot('platebl')
def bandn():
    reset(128);studio(1.1);m=sheetmat('bandn',5.0,.74)
    grid(5.0,.74,520,150,lambda x,y:FO(5,.34,.13)(x,y)+.03*np.sin(y*13+x*.7)*np.clip((x+2.5)/5,0,1)**2,m);cam(5.0,.74,260);shoot('bandn')
def wide():
    reset(110);studio();w,h=8.9,6.2
    def f(x,y):
        z=vnoise(x,y,2.2,17)*.16+vnoise(x,y,.6,18)*.03
        for q in(x-(.335-.5)*w,x-(.668-.5)*w):z-=.07*np.exp(-np.abs(q)/.22)
        return z-.05*np.exp(-np.abs(y)/.2)+.16*np.clip((np.abs(y)-h/2+.5)/.5,0,1)**2*np.clip(vnoise(x,y*0,1.2,19)+.2,0,1)
    grid(w,h,620,430,f,sheetmat('wide',w,h,False,.018));cam(w,h,190);shoot('wide')
def board():
    reset(100);studio(1.1);w,h=11.,7.5;grid(w,h,600,400,lambda x,y:vnoise(x*.2,y*2,.5,3)*.05,sheetmat('board',w,h,False,.05,spec=.35));cam(w,h,120);shoot('board')
def seal():
    reset(110);studio(1.3);r=np.random.RandomState(6);A=np.linspace(0,2*np.pi,181)[:-1];R=np.linspace(0,1,50);v=[];rim=.40+.030*np.sin(3*A+2)+.020*np.sin(5*A)+.010*np.sin(11*A+2)
    for q in R:
        z=.13*np.clip(1-((q-.82)/.26)**2,0,1)+.05*(q<.82);z+=.032*math.exp(-((q-.50)/.06)**2)
        for i,a in enumerate(A):
            x,y=q*math.cos(a),q*math.sin(a);cr=.030*math.exp(-((q-.22)/.05)**2);v.append((rim[i]*x,rim[i]*y,(z+cr if q<.995 else 0)))
    fa=[(j*180+i,j*180+(i+1)%180,(j+1)*180+(i+1)%180,(j+1)*180+i) for j in range(49) for i in range(180)];me=bpy.data.meshes.new('wax');me.from_pydata(v,[],fa);me.shade_smooth();me.materials.append(waxmat());bpy.context.collection.objects.link(bpy.data.objects.new('wax',me));cam(1.,1.,512);shoot('seal')
def plain():
    reset(110);studio();w,h=6.,8.9
    grid(w,h,420,620,lambda x,y:vnoise(x,y,2.4,27)*.17+vnoise(x,y,.6,28)*.03-.07*np.exp(-np.abs(y)/.22)-.05*np.exp(-np.abs(x)/.2)+.18*np.clip((np.abs(x)-w/2+.5)/.5,0,1)**2*np.clip(vnoise(y,x*0,1.2,29)+.2,0,1),sheetmat('plain',w,h,False,.018));cam(w,h,190);shoot('plain')
def nail():
    reset(110);studio();m=steel('n','disc',2.3,2.3,wear=1.1,rust=1.3)
    for i in range(1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.32,segments=48,ring_count=24);o=bpy.context.object;o.scale=(1,1,.5);bpy.ops.object.transform_apply(scale=True);warp(o,lambda a:a*(1+.05*vnoise(a[:,0],a[:,1],.2,3))[:,None]);o.data.shade_smooth();o.data.materials.append(m)
    cam(1.,1.,256);shoot('nail')
if __name__=='__main__':
    for n in sys.argv[sys.argv.index('--')+1:]:globals()[n]()









