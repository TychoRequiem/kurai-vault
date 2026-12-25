"""blender -b --python brand3d.py -- name [name...]   brand renders, reusing the UI Blender kit"""
import sys,os;sys.dont_write_bytecode=True
WB=os.path.dirname(os.path.abspath(__file__));U=os.path.join(os.path.dirname(os.path.dirname(WB)),'ui-gritty','work');sys.path.insert(0,U)
import kit;kit.M=WB+'/maps/';kit.RAW=WB+'/raw/'
import pieces;pieces.M=kit.M;pieces.RAW=kit.RAW
from kit import *
from pieces import simple,tube,cord,grid,sheetmat,FO,bow,nick
from mathutils import Matrix
import json
src=open(U+'/scenes.py',encoding='utf-8-sig').read().replace("'hair_a','headband',","").replace(".5 if day else 3.2",".5 if day else 1.25").split("if __name__==")[0]
SC={'__file__':U+'/scenes.py','__name__':'sc'};exec(src,SC);SC['M']=kit.M;SC['RAW']=kit.RAW
LOW=os.environ.get('LOW')
def final(name,spp=None):
    sc=bpy.context.scene
    if spp:sc.cycles.samples=spp
    if LOW:sc.render.resolution_percentage=int(LOW);sc.cycles.samples=40
    shoot(name)
def uvgrid(P,U_,V_,m,name='g'):
    """P: (nv,nu,3) points"""
    nv,nu=P.shape[:2];i=np.arange(nu*nv).reshape(nv,nu);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);me=bpy.data.meshes.new(name);me.from_pydata(P.reshape(-1,3).tolist(),[],q.tolist());l=me.uv_layers.new();lv=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',lv);l.data.foreach_set('uv',np.stack([U_,V_],-1).reshape(-1,2)[lv].astype(np.float32).ravel());me.shade_smooth();me.materials.append(m);o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);return o
def uvcloth(name,maps='hang',bump=.012,scale=None,tint=None,alpha=False):
    """sheet material read through UVs; scale -> stay inside the woven part"""
    m=sheetmat(maps,1,1,bump=bump);t=m.node_tree;m.name=name
    for q in t.nodes:
        if q.type=='MAPPING':
            for l in list(q.inputs[0].links):t.links.remove(l)
            u=t.nodes.new('ShaderNodeUVMap');t.links.new(u.outputs[0],q.inputs[0]);q.inputs['Scale'].default_value=(*(scale or (1,1)),1);q.inputs['Location'].default_value=(.15 if scale else 0,.15 if scale else 0,0)
    b=t.nodes['Principled BSDF']
    if not alpha:
        for l in list(b.inputs['Alpha'].links):t.links.remove(l)
        b.inputs['Alpha'].default_value=1
    if tint:
        x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;s=b.inputs['Base Color'].links[0].from_socket;t.links.new(s,x.inputs[6]);x.inputs[7].default_value=(*tint,1);x.clamp_result=False;t.links.new(x.outputs[2],b.inputs['Base Color'])
    return m
def objspace(m):
    t=m.node_tree
    for q in list(t.nodes):
        if q.type=='NEW_GEOMETRY':
            tc=t.nodes.new('ShaderNodeTexCoord')
            for l in [l for l in t.links if l.from_node==q and l.from_socket.name=='Position']:t.links.new(tc.outputs['Object'],l.to_socket)
    return m
def kplate(depth=.14,vox=.0135,dark=(.17,.173,.178),bare=(.80,.79,.76),rust=.8):
    st=objspace(steel('tp','title',7.6,2.1,dark=dark,bare=bare,rust=rust,bump=.05));V=bpy.data.images.load(kit.M+'title_V.png');V.colorspace_settings.name='Non-Color';a=np.array(V.pixels[:],np.float32).reshape(V.size[1],V.size[0],-1)[...,0];P=glb('tplate')
    for o in P:
        if o.name.startswith('plate'):
            remesh(o,vox,4);apply(o)
            def fn(q):
                u=np.clip(((q[:,0]/7.6+.5)*V.size[0]).astype(int),0,V.size[0]-1);v=np.clip(((q[:,1]/2.1+.5)*V.size[1]).astype(int),0,V.size[1]-1);q[:,2]-=np.where(q[:,2]>.10,a[v,u]*depth,0);return bow(nick(q,31,.035,3.8,1.05),.010,.05)
            warp(o,fn);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        else:warp(o,lambda q:bow(q,.010,.05));o.data.shade_smooth()
        o.data.materials.append(st)
    return P
def markplate(vox=.012,th=.22,spread=1.,rust=.55,dark=(.19,.193,.20),bare=(.84,.83,.80)):
    """the riven plate in steel: four pieces, each knocked slightly out of true so it takes its own light"""
    st=objspace(steel('mk','disc',2.5,2.5,dark=dark,bare=bare,rust=rust,bump=.045,wear=1.15));R=random.Random(5);out=[]
    for k,p in enumerate(json.load(open(WB+'/mark.json'))):
        n=len(p);v=[(x,y,0) for x,y in p]+[(x,y,th) for x,y in p];f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        me=bpy.data.meshes.new('mk');me.from_pydata(v,[],f);me.validate();o=bpy.data.objects.new('mk',me);bpy.context.collection.objects.link(o)
        bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT');o.select_set(False)
        mod(o,'BEVEL',width=.028,segments=2,limit_method='ANGLE');remesh(o,vox,2);apply(o);c=np.array(p).mean(0);tx,ty=[(R.uniform(-1,1)*.045*spread) for _ in 'ab']
        def fn(a):
            x,y=a[:,0].copy(),a[:,1].copy();a[:,0]+=vnoise(x,y,.16,7+k)*.011+vnoise(x,y,.05,9)*.004;a[:,1]+=vnoise(x,y,.16,17+k)*.011+vnoise(x,y,.05,19)*.004
            a[:,2]+=(x-c[0])*tx+(y-c[1])*ty-.035*(x*x+y*y)+vnoise(x,y,.4,30)*.02*(a[:,2]>th*.5);return a
        warp(o,fn);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.data.materials.append(st);out.append(o)
    # rivets on the outer pieces
    for x,y in((-.95,.62),(-.90,-.62),(.93,.40),(.93,-.36)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.062,segments=28,ring_count=14,location=(0,0,0));o=bpy.context.object;me=o.data;me.transform(Matrix.Translation((x,y,th-.035*(x*x+y*y)+.005))@Matrix.Diagonal((1,1,.62,1)));me.shade_smooth();me.materials.append(st);out.append(o)
    return out
def tail(sd,L=2.4,wd=1.45,seed=0,droop=.55,x0=3.45,m=None):
    """headband end; u=0 at the plate, frayed end outside (left edge of the map)"""
    nu,nv=420,150;u,q=np.meshgrid(np.linspace(0,1,nu),np.linspace(-.5,.5,nv));x=sd*(x0+u*L*(1-.12*u));w=wd*(1-.20*np.sin(np.minimum(1,u/.6)*np.pi)+.10*u);y=q*w-droop*u**1.6+.10*np.sin(u*5+seed)*u
    z=-.12+(vnoise(u*1.6+seed,q*2.4+u,.24,12+seed)*.13+vnoise(u*1.2,q*3.+u*.5,.20,13+seed)*.05)*np.clip(u*4,.2,1)
    return uvgrid(np.stack([x,y,z],-1),(1-u)*.70,q+.5,m)
def logolight(k=1.):
    studio(1.0*k);area((-1,2,9),(0,0,0),260*k,9,4,(.82,.90,1));area((6,-3,3.),(2,0,0),240*k,1.4,1.4,(1,.55,.25))
def _logo(name,tg,w,h,at,camr,px,tails):
    sc=reset(128,exp=.25);logolight();kplate(depth=.16)
    if tails:
        cm=uvcloth('tail','band',bump=.012,alpha=True)
        for sd in(-1,1):tail(sd,L=tails,m=cm,seed=3 if sd<0 else 8)
    m=sheetmat(tg,w,h,bump=.010,cx=at[0],cy=at[1])
    grid(w,h,520,160,lambda x,y:-.16+vnoise(x*.8,y*.35,.55,21)*.07*np.clip((h/2-y)/h+.1,0,1),m,(at[0],at[1],0))
    cam(camr[0],camr[1],px,at=(camr[2],camr[3]));final(name)
def logo_wide():_logo('logo_wide','tag',5.2,1.05,(0,-1.42),(11.8,3.9,0,-.46),204,2.5)
def logo_stacked():_logo('logo_stacked','tagb',5.8,1.6,(0,-1.66),(8.1,4.1,0,-.70),248,0)
def mark():
    sc=reset(128,exp=.35);logolight(1.);markplate();cam(2.7,2.7,440);final('mark')
def figure(at,rz=0,pose=None,tint=(1,1,1),hoodpt=.10,mark=False):
    """hooded shinobi on the R6 body: own hood and torn mantle, no face"""
    SC['hero'](at,rz,pose);root=Matrix.Translation(at)@Matrix.Rotation(rz,4,'Z');cm=uvcloth('hood','hang',bump=.02,scale=(.10,.085),tint=tint)
    nu,nv=260,150;ph,s=np.meshgrid(np.linspace(-2.25,2.25,nu),np.linspace(0,1,nv));k=np.where(s>.22,np.sqrt(np.clip(1-(np.clip((s-.22)/.78,0,1))**2.5,0,1)),1+.05*(1-s/.22))
    x=k*.82*np.sin(ph);z=4.50+k*np.where(np.cos(ph)>0,.96,.80)*np.cos(ph)+hoodpt*(1-s)*np.exp(-(ph/.30)**2);y=-.80+1.72*s+.16*(1-s)*np.abs(np.sin(ph/2))**2;fo=vnoise(ph*.9,s*2.2+ph*.3,.42,5)*.055+vnoise(ph*2,s*3,.22,6)*.022;fo=fo*np.clip(k*1.3,0,1);x+=fo*np.sin(ph);z+=fo*np.cos(ph);y+=fo*.5+(1-np.clip(k*1.6,0,1))*vnoise(x*2,z*2,.5,14)*.05
    o=uvgrid(np.stack([x,y,z],-1),ph*np.clip(k,.02,1)*.8+1.8,s*1.9,cm,'hood');mod(o,'SOLIDIFY',thickness=.055,offset=-1);o.matrix_world=root
    nu,nv=520,110;th,v=np.meshgrid(np.linspace(0,2*np.pi,nu),np.linspace(0,1,nv));e=.42;c,sn=np.cos(th),np.sin(th);sx=np.sign(c)*np.abs(c)**e;sy=np.sign(sn)*np.abs(sn)**e
    a=np.clip(v/.5,0,1);a=a*a*(3-2*a)*.35+a*.65;X=(c*.66)*(1-a)+sx*2.20*a;Y=(sn*.60+.05)*(1-a)+sy*.72*a;rag=.9+.55*vnoise(c*3,sn*3,.55,3)+.35*vnoise(c*9,sn*9,.5,4)+.18*np.sin(th*41+np.sin(th*7)*4);D=np.clip((v-.5)/.5,0,1)
    Z=4.42-.36*a-D*rag*(.95);fo=(vnoise(c*2.2,sn*2.2+0*v,.30,8)*.15+vnoise(c*6,sn*6,.4,9)*.05)*(D*.9+.15);X+=fo*c;Y+=fo*sn+sy*.05*D;Z+=vnoise(X,Y,.4,11)*.06*(1-D)
    dl=np.hypot(np.gradient(X[-1]),np.gradient(Y[-1]));al=np.cumsum(dl)/dl.sum()*14;al=7-np.abs(7-al)
    o=uvgrid(np.stack([X,Y,Z],-1),np.tile(al,(nv,1)),v*4.2,cm,'mantle');mod(o,'SOLIDIFY',thickness=.05,offset=1);o.matrix_world=root
    for o in [q for q in bpy.data.objects if q.name.split('.')[0]=='body' and q.type=='MESH']:
        if sum(v.co.z for v in o.data.vertices)/len(o.data.vertices)>4 :bpy.data.objects.remove(o)
    # the head stays wrapped in dark cloth, dried-red wrap at the neck
    red=uvcloth('red','hang',bump=.03,scale=(.10,.085),tint=tuple(q*1.25 for q in tint));nu,nv=300,90;th,v=np.meshgrid(np.linspace(0,2*np.pi,nu),np.linspace(0,2*np.pi,nv));rr=.80+.05*np.sin(th*2+1);b=.17+.025*np.sin(v*4+th*1.0)+vnoise(np.cos(th)*2,np.sin(th)*2+np.cos(v)*.8,.8,5)*.035
    o=uvgrid(np.stack([(rr+b*np.cos(v))*np.cos(th),(rr*1.04+b*np.cos(v))*np.sin(th)-.06,4.34+b*1.15*np.sin(v)-.32*np.clip(-np.sin(th),0,1)**1.5],-1),5-np.abs(5-th*1.6),v*.35,red,'neck');o.matrix_world=root
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.60,segments=48,ring_count=24);h=bpy.context.object;h.data.transform(Matrix.Translation((0,.02,4.5))@Matrix.Diagonal((1,1,1.02,1)));h.data.shade_smooth();h.data.materials.append(simple('wrap',(.012,.012,.014),.9,nsc=8));h.matrix_world=root
    if mark:
        rb=uvcloth('redband','hang',bump=.03,scale=(.10,.085),tint=(5.2,.42,.34));an,v=np.meshgrid(np.linspace(-2.6,2.6,260),np.linspace(-1,1,50));rr=.655+vnoise(an*1.2,v*1.6+an*.6,.35,6)*.03
        o=uvgrid(np.stack([rr*np.sin(an),-rr*np.cos(an)+.02,4.66+v*.27+.03*np.sin(an*3)],-1),an*.8,v*.35,rb,'redband');mod(o,'SOLIDIFY',thickness=.03,offset=0);o.matrix_world=root
        for o in markplate(vox=.014,spread=.5):
            def fn(q,S=.43,R_=.68):
                x,y,z=q[:,0]*S,q[:,1]*S,q[:,2]*S;an=x/R_;return np.stack([(R_+z)*np.sin(an),-(R_+z)*np.cos(an)+.02,4.66+y],-1)
            warp(o,fn);o.matrix_world=root
def bokehs(m,L,s_=1.):
    g=SC['glow']('lan2',(1,.16,.02),1.15);old=m['lan'];m['lan']=g
    for x,y,z in L:SC['lantern']((x,y,z),m,s_)
    m['lan']=old
def icon_hood():
    sc=reset(160,exp=.55);sc.render.film_transparent=False
    SC['world'](((.012,.016,.024),(.030,.042,.062)),1.);m=SC['mats'](False);figure((0,0,0),0,mark=True,tint=(.55,.60,.70))
    bokehs(m,((-3.0,13,7.6),(3.5,15,6.2),(2.0,20,9.1),(-4.6,20,5.4),(5.2,22,8.6)),1.)
    area((-4,-6,9),(0,0,4.5),900,2.5,2.5,(.68,.82,1));area((0,7,9),(0,0,4.6),2300,8,2,(.42,.62,.95));area((3.4,-3.6,4.2),(.3,-.6,4.6),46,1.6,1.6,(1,.50,.20));area((5.2,-.4,3.9),(0,-.2,4.5),640,1.,1.6,(1,.42,.12));area((1.0,-7,5.6),(0,-.6,4.7),90,1.2,1.2,(.85,.92,1))
    SC['camera']((0,-9.2,4.72),(0,0,4.70),142,8.5,.30,(1024,1024));final('icon_hood')
def icon_mark():
    sc=reset(128,exp=.45);sc.render.film_transparent=False;SC['world'](((.012,.015,.020),(.03,.04,.055)),1.)
    markplate();cl=uvcloth('back','hang',bump=.022,scale=(.10,.10));x,y=np.meshgrid(np.linspace(-3,3,500),np.linspace(-3,3,500));z=-.22+vnoise(x+y*.5,y*.35-x*.2,.8,4)*.22+vnoise(x*1.4+y,y*.5,.42,6)*.09
    uvgrid(np.stack([x,y,z],-1),(x+3)*.9,(y+3)*.9,cl)
    area((-4,5,6),(0,0,0),560,3,3,(.72,.85,1));area((1,6.5,1.6),(0,0,0),260,8,.6,(.6,.78,1));area((4.2,-3.4,1.7),(.2,0,0),330,1.2,1.2,(1,.44,.13));area((-.5,1,10),(0,0,0),180,4,4,(.85,.92,1))
    SC['camera']((0,-.9,10.5),(0,0,.05),115,None,2.8,(1024,1024));final('icon_mark')
def plateback(name,camloc,to,lens,res,rz=0.):
    """the full KURAI plate laid on dark cloth, cold light one side and a lantern on the other"""
    sc=reset(128,exp=.5);sc.render.film_transparent=False;SC['world'](((.012,.015,.020),(.03,.04,.055)),1.)
    for o in kplate(depth=.17):o.matrix_world=Matrix.Rotation(rz,4,'Z')
    cm=uvcloth('tail','band',bump=.012,alpha=True)
    for sd in(-1,1):tail(sd,L=3.4,m=cm,seed=3 if sd<0 else 8).matrix_world=Matrix.Rotation(rz,4,'Z')
    cl=uvcloth('back','hang',bump=.03,scale=(.05,.05),tint=(.8,.85,1.));x,y=np.meshgrid(np.linspace(-11,11,900),np.linspace(-7,7,600));z=-.75+vnoise(x*.6+y*.5,y*.3-x*.15,1.0,4)*.40+vnoise(x*.8+y,y*.4,.6,6)*.13;uvgrid(np.stack([x,y,z],-1),(x+11)*.8,(y+7)*.8,cl)
    area((-7,6,7),(-1,0,0),1500,4,4,(.70,.84,1));area((0,9,2.2),(0,0,0),650,14,.8,(.55,.75,1));area((8,-4.5,2.2),(2.4,0,0),900,1.4,1.4,(1,.42,.12));area((-.5,1,14),(0,0,0),260,6,4,(.85,.92,1))
    SC['camera'](camloc,to,lens,None,2.8,res);final(name)
def banner():plateback('banner',(0,-2.2,17),(0,-.1,0),69,(1920,1080))
def icon_plate():plateback('icon_plate',(0,-2.0,17),(0,0,0),71,(1024,1024),.12)
def nightworld(e=1.):SC['world'](((.030,.040,.052),(.010,.014,.020)),e)
def cold(e,at=(0,-60,34),to=(0,0,1)):return area(at,to,e,34,14,(.46,.64,.95))
def street_scene():
    m=None;sc=reset(120,exp=.45);sc.render.film_transparent=False;sc.cycles.volume_bounces=1;sc.cycles.volume_step_rate=4;SC['village'](False);nightworld();SC['fog'](.0085,(.72,.82,.95));area((0,-62,54),(0,0,1),21000,70,14,(.46,.64,.95)).visible_camera=False
def lone():
    street_scene();figure((0,-1,0),math.radians(0),{'LL':(16,0,0),'RL':(-14,0,0),'LA':(-12,0,-4),'RA':(12,0,4)})
    SC['spot']((-1.2,-15,6.3),(.1,-1,3.6),4200,26,(.50,.72,1));SC['spot']((7.5,-5,6),(0,-1,3.4),7000,24,(1,.45,.14));SC['spot']((-8,-4,8),(0,-1,3.4),5000,24,(.55,.75,1));area((-6,9,8),(0,-1,3.4),420,2.5,2.5,(.6,.78,1))
    SC['camera']((1.2,13.5,1.7),(.2,-10,4.7),30,14.6,1.4);final('lone')
def splash():
    street_scene();figure((3.6,-10,0),0);area((-1,3,12),(3.6,-10,3.),260,3,3,(.60,.78,1)).visible_camera=False;SC['camera']((-3.2,16,8.2),(1.2,-22,4.2),30);final('splash')
def katana(root,e,side=-1,rx=90,sc_=1.9):
    st=steel('ks','disc',2.3,2.3,dark=(.20,.205,.21),bare=(.8,.8,.8),wear=1.3,rust=.2);wr=simple('kw',(.03,.028,.03),.85,nsc=30);c=Matrix.Translation((side,0,3.5))
    A=root@c@Matrix.Rotation(math.radians(e),4,'X')@c.inverted()@Matrix.Translation((side*1.5,-.1,2.0))@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Scale(sc_,4)@Matrix.Translation((0,0,.3))
    for o in glb('it_katana'):o.data.materials.append(wr if o.name[:4]=='wrap' or o.name[:4]=='grip' else st);o.matrix_world=A
def duel(name='duel',cam_=((0,20,2.3),(0,0,3.3),33),res=(1920,1080),gap=4.3):
    sc=reset(120,exp=.45);sc.render.film_transparent=False;sc.cycles.volume_bounces=1;sc.cycles.volume_step_rate=4;m=SC['mats'](False);SC['ground'](False);nightworld(1.2);SC['fog'](.0095,(.72,.82,.95));box=SC['box']
    for s in(-1,1):
        rz=-s*math.pi/2;e=-38 if s>0 else -20
        at=(s*gap,0,-.05);figure(at,rz,{'RA':(e,0,2),'LA':(-18 if s>0 else -30,0,-3),'LL':(-9,0,-2),'RL':(9,0,2)});root=Matrix.Translation(at)@Matrix.Rotation(rz,4,'Z');katana(root,e,-1,84 if s>0 else 145)
    # old timber gate and a slack line of lanterns behind them
    for x in(-10.5,10.5):box((1.0,1.0,13),(x,-15,6.5),m['wood'],jit=.012)
    box((25,1.1,1.1),(0,-15,12.6),m['wood']);box((21,.7,.7),(0,-15,10.8),m['wood'])
    p=[(-10.5+21*t,-14.4,10.4-3.0*4*t*(1-t)) for t in np.linspace(0,1,21)];tube(p,.05,m['rope'])
    for i in(3,6,10,14,17):SC['lantern']((p[i][0],-14.4,p[i][2]-.85),m,1.15);l=bpy.data.lights.new('p','POINT');l.energy=420;l.color=(1,.36,.09);l.shadow_soft_size=.6;o=bpy.data.objects.new('p',l);o.location=(p[i][0],-13.2,p[i][2]-.9);bpy.context.collection.objects.link(o)
    hm=simple('hill',(.010,.013,.017),.95)
    for k in range(3):
        n=200;x=np.linspace(-130,130,n);h=8+k*7+vnoise(x,x*0,26,40+k)*9+vnoise(x,x*0,5,50+k)*1.6;P=np.stack([np.stack([x,x*0-55-k*22,x*0-1],-1),np.stack([x,x*0-55-k*22,h],-1)]);uvgrid(P,np.zeros((2,n)),np.zeros((2,n)),hm)
    cold(8500,(0,-48,22),(0,0,2)).visible_camera=False;area((0,-46,9),(0,0,3),3600,80,10,(.46,.64,.95)).visible_camera=False
    SC['camera'](cam_[0],cam_[1],cam_[2],21,1.6,res);final(name)
def header():duel('header',((0,20,2.3),(0,0,3.6),36),(1500,500),6.6)
TS=src[src.index('def title('):src.index('def fallen()')]
def rainplate():
    """the headband plate in the rain, from low on the right with a lantern set down behind it"""
    t=TS.replace("camera((0,-16.5,3.1),(0,0,.62),46,16.8,.35);shoot('title')","EXTRA(m,rr)").replace("(5.15,1.1,1.05)","(-5.35,.9,1.05)").replace("exp=.35","exp=.55").replace("range(30)","range(14)").replace("grid(30,31,900,900,rip,w.m,(0,8.5,.045))","grid(46,46,1100,1100,rip,w.m,(0,6,.045))").replace("grid(30,31,700,720,f,g.m,(0,8.5,0))","grid(46,46,1000,1000,f,g.m,(0,6,0))").replace("ww,hh=46,26","ww,hh=74,42").replace("(-ww/2,30,-6)","(-ww/2,30,-12)").replace("(ww/2,30,-6)","(ww/2,30,-12)").replace("hh-6","hh-12")
    def EXTRA(m,rr):
        for o in bpy.data.objects:
            if o.type=='LIGHT' and o.location.y>5:o.visible_glossy=False
        m['lan']=SC['glow']('lan3',(1,.16,.02),.85);SC['lantern']((4.5,2.6,.85),m,1.35);l=bpy.data.lights.new('p','POINT');l.energy=260;l.color=(1,.38,.10);l.shadow_soft_size=.7;o=bpy.data.objects.new('p',l);o.visible_glossy=False;o.location=(4.6,1.2,1.5);bpy.context.collection.objects.link(o)
        SC['camera']((4.2,-15.2,2.7),(.25,0,1.55),43,15.6,.45);final('rainplate',150)
    SC['EXTRA']=EXTRA;exec(t,SC);SC['title']()
def lantern_e():
    reset(110);studio(1.);m=SC['mats'](False);g=SC['glow']('lan2',(1,.17,.022),1.25)
    pr=[(.20,-.80)]+[((.34+.42*math.sin(math.pi*(i+1)/18))*(1+.045*(i%2)),(-.80+1.6*i/16)) for i in range(17)]+[(.20,.80)];a=SC['revolve'](pr,(0,0,0),g,48);w=simple('wd',(.05,.032,.022),.45,nsc=12);b=SC['revolve']([(0,-.98),(.38,-.98),(.38,-.78),(0,-.78)],(0,0,0),w,48);c=SC['revolve']([(0,.78),(.38,.78),(.38,.98),(0,.98)],(0,0,0),w,48)
    for o in(a,b,c):o.rotation_euler=(-math.pi/2+.12,0,0)
    tube([(-.16,.96,0),(-.12,1.16,0),(0,1.24,0),(.12,1.16,0),(.16,.96,0)],.035,w);cam(2.5,2.5,220,at=(0,.12));final('lantern_e')
def plate_e():
    """short headband for the emoji: big letters would be mush, so only the mark sits on it"""
    reset(110,exp=.35);logolight(1.1);st=objspace(steel('pl','plate',3.,1.1,dark=(.17,.173,.178),bare=(.80,.79,.76),rust=.7))
    for o in glb('vplate'):
        if o.dimensions.x>1:remesh(o,.009,4);apply(o);warp(o,lambda a:nick(a,9,.02,1.5,.46));o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        else:warp(o,lambda a:a);o.data.shade_smooth()
        o.data.materials.append(st);o.matrix_world=Matrix.Rotation(.14,4,'Z')@Matrix.Diagonal((1,1.95,1,1))
    cm=uvcloth('tail','hang',bump=.02,scale=(.10,.10),tint=(4.5,.8,.7))
    for sd in(-1,1):
        o=tail(sd,L=.50,wd=1.35,x0=1.25,droop=.12,m=cm,seed=3 if sd<0 else 8);o.matrix_world=Matrix.Rotation(.14,4,'Z')
    for i,(x0,y0,x1,y1) in enumerate(((-.46,.78,-.38,-.78),(.56,.76,-.36,.02),(-.12,.10,.64,-.80))):
        d=Vector((x1-x0,y1-y0,0));o=SC['box']((d.length,.24,.05),((x0+x1)/2,(y0+y1)/2,.150),simple('ct',(.006,.006,.007),.6),rz=math.atan2(d.y,d.x),bev=.02);bpy.context.view_layer.update();o.matrix_world=Matrix.Rotation(.14,4,'Z')@o.matrix_world
    cam(4.4,4.4,150);final('plate_e')
if __name__=='__main__':
    for n in sys.argv[sys.argv.index('--')+1:]:globals()[n]()
