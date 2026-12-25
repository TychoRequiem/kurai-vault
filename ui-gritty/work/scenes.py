"""backdrops. blender -b --python scenes.py -- night|day|menu|title   (1 unit = 1 stud, camera looks toward -Y)"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *;from pieces import simple,tube,cord,grid,sheetmat,FO
from mathutils import Matrix
R=random.Random(11)
def box(s,at,m,rz=0,bev=.03,jit=0):
    x,y,z=[q/2 for q in s];v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('b');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('b',me);o.location=at;o.rotation_euler=(R.uniform(-jit,jit),R.uniform(-jit,jit),rz+R.uniform(-jit,jit));bpy.context.collection.objects.link(o)
    if bev:mod(o,'BEVEL',width=bev,segments=1)
    return o
def wetwood(name,col,wet=.4):
    s=N(name);g=s.n('ShaderNodeNewGeometry');oi=s.n('ShaderNodeTexCoord');mp=s.n('ShaderNodeMapping');mp.inputs['Scale'].default_value=(5,5,.6);s.L(oi.outputs['Object'],mp.inputs[0]);n=s.noise(2.2,8,.7,mp.outputs[0]);n2=s.noise(1.1,5,.6)
    s.L(s.mix(n2,s.mix(n,tuple(c*.25 for c in col),col),tuple(c*.35 for c in col)),s.b.inputs['Base Color']);s.v(s.b.inputs['Roughness'],s.rng(n2,.35,.65,wet,.85));b=s.n('ShaderNodeBump');b.inputs['Distance'].default_value=.05;s.L(n,b.inputs['Height']);s.L(b.outputs[0],s.b.inputs['Normal']);return s.m
def plaster(name,col):
    s=N(name);tc=s.n('ShaderNodeNewGeometry');mp=s.n('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.5,1.5,.18);s.L(tc.outputs['Position'],mp.inputs[0]);st=s.noise(1.6,7,.7,mp.outputs[0]);n=s.noise(.8,8,.65);sp=s.n('ShaderNodeSeparateXYZ');s.L(tc.outputs['Position'],sp.inputs[0]);low=s.rng(s.math('ADD',sp.outputs[2],s.math('MULTIPLY',n,3.)),3.6,1.2)
    c=s.mix(s.rng(st,.35,.7),col,tuple(q*.35 for q in col));c=s.mix(s.rng(n,.52,.6),c,tuple(q*.6 for q in col));c=s.mix(low,c,(.02,.018,.014));s.L(c,s.b.inputs['Base Color']);s.b.inputs['Roughness'].default_value=.8;b=s.n('ShaderNodeBump');b.inputs['Distance'].default_value=.06;s.L(n,b.inputs['Height']);s.L(b.outputs[0],s.b.inputs['Normal']);return s.m
def glow(name,col,e,tex=True):
    s=N(name);n=s.noise(1.7,5,.6);s.b.inputs['Base Color'].default_value=(.2,.15,.1,1);s.b.inputs['Emission Color'].default_value=(*col,1);s.v(s.b.inputs['Emission Strength'],s.rng(n,.25,.75,e*.35,e));return s.m
def mats(day):
    g=dict(wood=wetwood('wood',(.13,.072,.040) if day else (.055,.036,.024)),wood2=wetwood('wood2',(.24,.155,.09) if day else (.10,.072,.05),.45),wall=plaster('wall',(.50,.44,.34) if day else (.20,.175,.14)),wall2=plaster('wall2',(.34,.31,.26) if day else (.13,.125,.115)),tile=simple('tile',(.055,.075,.095) if day else (.026,.029,.034),.36,nsc=3,bump=.03),shoji=glow('shoji',(1,.50,.19),.2 if day else 1.1),dark=simple('dk',(.012,.012,.013),.8),lan=glow('lan',(1,.22,.035),.5 if day else 3.2),cloth=simple('noren',(.22,.045,.035) if day else (.035,.012,.012),.9,nsc=5,sheen=.2),rope=simple('rope',(.16,.12,.075),.9),stone=simple('stone',(.085,.085,.082),.55,nsc=3,bump=.08))
    return g
def roof(w,d,h,at,m,over=1.4):
    """two tiled slopes made of rounded tile runs, eave edges uneven"""
    W=w+over*2;D=d/2+over
    for s in(-1,1):
        def P(u,v,s=s):
            sl=v*D;y=s*sl;z=h*(1-v)+.35*(v**3);t=np.abs(np.sin(u*W*np.pi/.62));z=z+.10*t+.06*((v*D/.8)%1)*-1+.05*vnoise(u*W,v*D,.7,3);return u*W-W/2,y,z
        nu,nv=int(W*12),44;u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv));x,y,z=P(u,v);i=np.arange(nu*nv).reshape(nv,nu);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
        me=bpy.data.meshes.new('r');me.from_pydata(np.stack([x,y,z],-1).reshape(-1,3).tolist(),[],q.tolist());me.materials.append(m['tile']);me.shade_smooth();o=bpy.data.objects.new('r',me);o.location=at;bpy.context.collection.objects.link(o);mod(o,'SOLIDIFY',thickness=.16);yield o
    r=box((W+.2,.55,.5),(at[0],at[1],at[2]+h+.1),m['tile'],bev=.15);yield r
def house(x,y,w,d,h,side,m,lit=1,two=False,seed=0):
    """front faces the street (side=+1: house stands on +X, front toward -X)"""
    grp=[];R.seed(seed);fx=lambda q:q
    def add(o):grp.append(o);return o
    wall=m['wall'] if seed%2 else m['wall2'];H=h
    add(box((w,d,H),(0,0,H/2+.5),wall,bev=.02));add(box((w+.5,d+.5,.7),(0,0,.35),m['stone'],bev=.08))
    front=-d/2
    for i in range(int(w/2.6)+1):
        px=-w/2+i*w/int(w/2.6);add(box((.34,.34,H+.2),(px,front-.05,H/2+.5),m['wood'],jit=.008))
    for z in(.75,3.1,H+.35):add(box((w+.3,.26,.30),(0,front-.12,z+.05),m['wood'],jit=.004))
    n=int(w/2.6)
    for i in range(n):
        cx=-w/2+(i+.5)*w/n;k=R.random()
        if k<.45:   # lattice window
            add(box((w/n-.5,.06,1.9),(cx,front-.04,4.4),m['shoji'] if R.random()<.62*lit else m['dark'],bev=0))
            for a in range(6):add(box((.08,.10,1.9),(cx-(w/n-.5)/2+a*(w/n-.5)/5,front-.10,4.4),m['wood'],bev=0))
            for a in range(3):add(box((w/n-.5,.09,.07),(cx,front-.10,3.6+a*.8),m['wood'],bev=0))
        elif k<.75: # doorway with torn cloth
            add(box((w/n-.5,.08,3.6),(cx,front-.03,2.6),m['shoji'] if R.random()<.45*lit else m['dark'],bev=0));ww=(w/n-.6)/3
            for a in range(3):
                g=grid(ww*.94,1.7+R.random()*.5,10,14,FO(seed+a,.5,.12),m['cloth']);g.rotation_euler=(math.pi/2,0,0);g.location=(cx+(a-1)*ww,front-.22,3.7);grp.append(g)
        else:
            for a in range(7):add(box((w/n/7.4,.10,3.4+R.uniform(-.2,.1)),(cx-(w/n)/2+(a+.6)*w/n/7.4,front-.06,2.4),m['wood2'],jit=.01))
    for o in roof(w,d,2.7,(0,0,H+.55),m):grp.append(o)
    if two:
        add(box((w*.62,d*.62,3.6),(0,.3,H+3.6),wall,bev=.02));add(box((w*.4,.08,1.5),(0,.3-d*.31-.03,H+4.1),m['shoji'] if lit else m['dark'],bev=0))
        for a in range(9):add(box((.09,.12,1.5),(-w*.2+a*w*.05,.3-d*.31-.08,H+4.1),m['wood'],bev=0))
        for o in roof(w*.62,d*.62,2.0,(0,.3,H+5.3),m,1.1):grp.append(o)
    if R.random()<.8:   # lantern on a bracket
        lx=R.uniform(-w*.35,w*.35);add(box((.12,1.3,.12),(lx,front-.7,H-.1),m['wood']));grp.append(lantern((lx,front-1.25,H-1.25),m))
    # clutter by the wall
    for i in range(R.randint(2,4)):
        cx=R.uniform(-w/2+.6,w/2-.6)
        if R.random()<.5:add(box((1.2,1.0,1.0),(cx,front-1.0,.55),m['wood2'],rz=R.uniform(-.3,.3)))
        else:grp.append(barrel((cx,front-1.0,0),m))
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(-math.pi/2 if side>0 else math.pi/2,4,'Z')
    bpy.context.view_layer.update()
    for o in grp:
        for q in [o]+list(o.children):q.matrix_world=M@q.matrix_world if q.parent is None else q.matrix_world
def revolve(prof,at,mt,seg=28):
    A=np.linspace(0,2*np.pi,seg+1)[:-1];v=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof for a in A];n=len(prof);f=[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for j in range(n-1) for i in range(seg)]
    me=bpy.data.meshes.new('v');me.from_pydata(v,[],f);me.shade_smooth();me.materials.append(mt);o=bpy.data.objects.new('v',me);o.location=at;bpy.context.collection.objects.link(o);return o
def lantern(at,m,s=1.):
    pr=[(.12*s,-.62*s)]+[((.20+.30*math.sin(math.pi*(i+1)/18))*s*(1+.05*(i%2)),(-.60+1.2*i/16)*s) for i in range(17)]+[(.12*s,.62*s)];return revolve(pr,at,m['lan'])
def barrel(at,m):return revolve([(0,0),(.52,0),(.60,.5),(.62,.8),(.60,1.1),(.52,1.6),(.44,1.6),(.44,1.45),(0,1.45)],at,m['wood2'])
def ground(day):
    s=N('gnd');n=s.noise(.16,6,.62);n2=s.noise(2.5,9,.7);n3=s.noise(.55,5,.6);pud=s.rng(s.math('ADD',n,s.math('MULTIPLY',n3,.35)),.655,.69)
    v=s.n('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=1.9;s.L(s.n('ShaderNodeNewGeometry').outputs['Position'],v.inputs['Vector']);cob=s.rng(v.outputs['Distance'],.55,.05)
    c=s.mix(n2,((.060,.046,.032) if day else (.020,.017,.014)),((.24,.195,.14) if day else (.075,.066,.055)));c=s.mix(cob,s.mix(.6,c,(.01,.009,.008)),c);c=s.mix(pud,c,(.008,.008,.008));s.L(c,s.b.inputs['Base Color']);s.v(s.b.inputs['Roughness'],s.fmix(pud,s.rng(n2,.3,.7,.30,.62),.035))
    b=s.n('ShaderNodeBump');b.inputs['Distance'].default_value=.16;s.v(b.inputs['Strength'],s.math('SUBTRACT',1.,s.math('MULTIPLY',pud,.97)));s.L(s.math('ADD',s.math('MULTIPLY',n2,.45),s.math('MULTIPLY',cob,.7)),b.inputs['Height']);s.L(b.outputs[0],s.b.inputs['Normal'])
    grid(160,200,60,60,lambda x,y:vnoise(x,y,9,2)*.10,s.m,(0,-60,0))
def fog(dens,col,h=60,aniso=.55):
    m=bpy.data.materials.new('fog');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=dens;v.inputs['Color'].default_value=(*col,1);v.inputs['Anisotropy'].default_value=aniso;t.links.new(v.outputs[0],o.inputs['Volume'])
    b=box((160,200,h),(0,-70,h/2-.5),m,bev=0);b.visible_shadow=False;return b
def world(col,e):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];t=w.node_tree;tc=t.nodes.new('ShaderNodeTexCoord');s=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],s.inputs[0]);r=t.nodes.new('ShaderNodeValToRGB');t.links.new(s.outputs[2],r.inputs[0]);r.color_ramp.elements[0].color=(*col[0],1);r.color_ramp.elements[1].color=(*col[1],1);r.color_ramp.elements[1].position=.6;t.links.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=e
def hero(at,rz=0,armpose=None):
    st=N('mt');n=st.noise(7.,6);st.L(st.mix(n,(.10,.105,.115),(.34,.34,.35)),st.b.inputs['Base Color']);st.b.inputs['Metallic'].default_value=1;st.v(st.b.inputs['Roughness'],st.rng(n,.3,.7,.55,.28))
    T=dict(canvas=simple('cv',(.030,.033,.040),.75,nsc=6,sheen=.25,bump=.02),cloth=simple('cl2',(.050,.012,.011),.85,nsc=6,sheen=.3,bump=.02),dark=simple('drk',(.017,.018,.021),.8,nsc=7,sheen=.2,bump=.02),dleather=simple('dl',(.022,.014,.010),.42,nsc=9),leather=simple('le',(.062,.032,.017),.45,nsc=9),metal=st.m,cord=simple('cr',(.10,.022,.014),.8,nsc=30),brass=simple('bs',(.26,.17,.06),.4,1.),sole=simple('so',(.01,.01,.01),.8),skin=simple('sk',(.34,.19,.115),.5,nsc=3,var=.12),hair=simple('ha',(.012,.011,.012),.42,nsc=20),thread=simple('tr',(.2,.16,.09),.8))
    root=Matrix.Translation(at)@Matrix.Rotation(rz,4,'Z')
    CENT={'T':(0,0,2),'LA':(1,0,3.5),'RA':(-1,0,3.5),'LL':(.5,0,2),'RL':(-.5,0,2)};pose={'LA':(10,0,-5),'RA':(-13,0,5),'LL':(9,0,-3),'RL':(-9,0,3)};pose.update(armpose or {})
    def part(p):
        e=pose.get(p,(0,0,0));c=Matrix.Translation(CENT[p]);return root@c@Matrix.Rotation(math.radians(e[0]),4,'X')@Matrix.Rotation(math.radians(e[2]),4,'Y')@c.inverted()
    def put(f,parts,flip=False,tw=None):
        old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{W}/char/{f}.glb')
        for o in [q for q in bpy.data.objects if q not in old]:
            if o.type!='MESH':continue
            me=o.data.copy();me.transform(o.matrix_world)
            for i,mm in enumerate(me.materials):me.materials[i]=T.get((mm.name if mm else 'x').split('.')[0].split('_')[0],T['canvas'])
            if f=='body':
                cx=sum((v.co for v in me.vertices),Vector())/len(me.vertices);p='LA' if cx.x>1.2 else 'RA' if cx.x<-1.2 else ('LL' if cx.x>.2 else 'RL') if cx.z<1.6 else 'T';ps=[p]
            else:ps=parts
            for p in ps:
                m2=me.copy()
                if p in('RA','RL') and f!='body':m2.transform(Matrix.Diagonal((-1,1,1,1)));m2.flip_normals()
                if p=='TR':m2.transform(Matrix.Diagonal((-1,1,1,1)));m2.flip_normals()
                q=bpy.data.objects.new(f,m2);q.matrix_world=root if p in('T','TR') else part(p);bpy.context.collection.objects.link(q)
        for o in [q for q in bpy.data.objects if q not in old and q.name.split('.')[0]!=f]:
            if o.name.split('.')[0]!=f:bpy.data.objects.remove(o)
    put('body',[]);[put(a,['T']) for a in('jacket','belt','blade_back','hair_a','headband','inner_torso')];[put(a,['LL','RL']) for a in('jacket_skirt',)];[put(a,['LA','RA']) for a in('sleeve_long','bracer','glove')];[put(a,['LL','RL']) for a in('trousers','boot')]
def village(day):
    m=mats(day);ground(day)
    for i,(y,w,d,h,two) in enumerate(((2,12,9,6.6,0),(-12,11,9,7,1),(-25,13,9,6.4,0),(-39,12,9,7,1),(-54,13,9,6.6,0),(-70,14,10,7,1))):
        house(14.5+(i%2)*.9,y,w,d,h,1,m,1,two,3+i);house(-14.8-(i%3)*.6,y-3,w-.6,d,h+.3,-1,m,1,not two,20+i)
    # gate far down the street, bare timber
    for x in(-5.5,5.5):box((1.1,1.1,13),(x,-84,6.5),m['wood'],jit=.01)
    box((17,1.3,1.2),(0,-84,12.6),m['wood']);box((14,.9,.8),(0,-84,10.6),m['wood'])
    for i in range(5):   # poles + slack wires
        for s in(-1,1):box((.28,.28,13),(s*8.6,-6-i*17,6.5),m['wood'],jit=.015)
    for s in(-1,1):
        for k in range(3):
            for i in range(5):
                y0=11-i*17;p=[(s*8.6+(k-1)*.45,y0-17*t,12.4-k*.4-1.3*4*t*(1-t)) for t in np.linspace(0,1,9)];tube(p,.03,m['dark'])
    p=[(-9+18*t,-20,9.8-2.0*4*t*(1-t)) for t in np.linspace(0,1,13)];tube(p,.04,m['rope'])
    for i in(3,6,9):lantern((p[i][0],-20,p[i][2]-.75),m,1.0)
    # forest edge / hills behind
    hm=simple('hill',(.010,.013,.012),.95);
    for k in range(3):grid(260,50+k*14,120,2,lambda x,y:y*0,hm).matrix_world=Matrix.Translation((0,-120-k*18,0))@Matrix.Rotation(math.pi/2,4,'X')
    # posts on the near sides
    for x,y in((-8.8,6),(8.9,-3)):barrel((x,y,0),m)
def spot(loc,to,e,deg,col):
    l=bpy.data.lights.new('s','SPOT');l.energy=e;l.spot_size=math.radians(deg);l.spot_blend=.8;l.shadow_soft_size=.5;l.color=col;o=bpy.data.objects.new('s',l);o.location=loc;aim(o,to);bpy.context.collection.objects.link(o)
def sun(rot,e,col,ang=2.):
    l=bpy.data.lights.new('sun','SUN');l.energy=e;l.color=col;l.angle=math.radians(ang);o=bpy.data.objects.new('sun',l);o.rotation_euler=[math.radians(q) for q in rot];bpy.context.collection.objects.link(o)
def camera(loc,to,lens,dof=None,fs=2.8,res=(1920,1080)):
    sc=bpy.context.scene;c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);o.location=loc;bpy.context.collection.objects.link(o);aim(o,to);sc.camera=o;sc.render.resolution_x,sc.render.resolution_y=res
    if dof:c.dof.use_dof=True;c.dof.focus_distance=dof;c.dof.aperture_fstop=fs
    return o
def street(day,name):
    sc=reset(110,exp=.1 if day else .15);sc.render.film_transparent=False;sc.cycles.volume_bounces=1;sc.cycles.volume_step_rate=4
    village(day);hero((0,0,0),math.radians(0))
    if day:world(((.62,.74,.86),(.26,.47,.80)),1.0);fog(.0016,(.85,.92,1));sun((38,-34,20),5.2,(1,.90,.74))
    else:world(((.030,.040,.052),(.010,.014,.020)),1.);fog(.0085,(.75,.82,.9));area((-14,-60,42),(0,-6,0),21000,16,16,(.50,.66,.92));spot((5,15,10),(0,0,2.6),8500,20,(.66,.80,1));spot((-6,-7,9),(0,0,3.4),2600,24,(.55,.75,1));area((-10,-7,5),(0,0,2.5),620,1.5,1.5,(1,.52,.22))
    camera((0,24.5,9.4),(0,-2,.9),35);shoot(name)
def night():street(False,'bg_night')
def day():street(True,'bg_day')
def menu():
    sc=reset(90,exp=.3);sc.render.film_transparent=False;sc.cycles.volume_bounces=1;sc.cycles.volume_step_rate=4;village(False);world(((.030,.040,.052),(.010,.014,.020)),1.);fog(.013,(.75,.82,.9));area((-14,-60,42),(0,-6,0),30000,16,16,(.52,.68,.92));camera((-2.,8,2.6),(.8,-30,5.5),40,res=(1280,720));shoot('bg_menu')

def bokeh():
    """photographic blur of the street, bright spots open into discs"""
    pass
def title(broken=False):
    """the menu picture: a dead shinobi's forehead plate in black water, the title cut into it by blade"""
    sc=reset(150,exp=.35);sc.render.film_transparent=False;m=mats(False)
    world(((.010,.013,.018),(.020,.027,.036)),1.)
    # far backdrop: the village render, thrown out of focus by the lens
    s=N('bd');im=img(s.t,RAW+'bg_bokeh.png','sRGB');tc=s.n('ShaderNodeTexCoord');s.L(tc.outputs['UV'],im.inputs[0]);s.t.nodes.remove(s.b);e=s.n('ShaderNodeEmission');s.L(im.outputs[0],e.inputs[0]);e.inputs[1].default_value=.85;s.L(e.outputs[0],[q for q in s.t.nodes if q.type=='OUTPUT_MATERIAL'][0].inputs[0])
    me=bpy.data.meshes.new('bd');ww,hh=46,26;me.from_pydata([(-ww/2,30,-6),(ww/2,30,-6),(ww/2,30,hh-6),(-ww/2,30,hh-6)],[],[(0,1,2,3)]);uv=me.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];me.materials.append(s.m);bpy.context.collection.objects.link(bpy.data.objects.new('bd',me))
    # broken stones standing out of black water
    g=N('rock');n=g.noise(3.2,9,.7);n2=g.noise(.8,6,.6);g.L(g.mix(n,(.010,.010,.011),(.070,.068,.064)),g.b.inputs['Base Color']);g.v(g.b.inputs['Roughness'],g.rng(n2,.35,.65,.12,.45));b=g.n('ShaderNodeBump');b.inputs['Distance'].default_value=.05;g.L(n,b.inputs['Height']);g.L(b.outputs[0],g.b.inputs['Normal'])
    rr=np.random.RandomState(4);px=rr.uniform(-15,15,520);py=rr.uniform(-7,24,520);ph=rr.uniform(-.10,.17,520)
    def f(x,y):
        d1=np.full(x.shape,9.);d2=d1.copy();hh=np.zeros(x.shape)
        for a,bb,c in zip(px,py,ph):
            d=np.hypot(x-a,(y-bb)*1.25);cl=d<d1;d2=np.where(cl,d1,np.minimum(d2,d));hh=np.where(cl,c,hh);d1=np.where(cl,d,d1)
        return hh+.22*np.clip((d2-d1)/.45,0,1)**.5-.20+vnoise(x,y,.35,3)*.035+vnoise(x,y,3.,5)*.06
    grid(30,31,700,720,f,g.m,(0,8.5,0))
    w=N('water');w.b.inputs['Base Color'].default_value=(.004,.005,.006,1);w.b.inputs['Roughness'].default_value=.03;w.b.inputs['IOR'].default_value=1.33;w.b.inputs['Specular IOR Level'].default_value=.8
    def rip(x,y):
        z=vnoise(x,y,.9,8)*.006
        for i in range(60):
            a,bb,r0=rr.uniform(-8,8),rr.uniform(-6,10),rr.uniform(.05,.6);d=np.hypot(x-a,y-bb);z+=.010*np.exp(-((d-r0)/.05)**2)*np.cos((d-r0)*70)
        return z
    grid(30,31,900,900,rip,w.m,(0,8.5,.045))
    # the plate, leaning on a rock
    st=steel('tp','title0' if broken else 'title',7.6,2.1,dark=(.16,.163,.168),bare=(.78,.77,.74),rust=.9,bump=.05);V=bpy.data.images.load(M+'title_V.png');V.colorspace_settings.name='Non-Color';a=np.array(V.pixels[:],np.float32).reshape(V.size[1],V.size[0],-1)[...,0]
    P=glb('tplate');tilt=Matrix.Translation((0,.35,1.22))@Matrix.Rotation(math.radians(3.2),4,'Y')@Matrix.Rotation(math.radians(66),4,'X')
    from pieces import bow,nick
    for o in P:
        if o.name.startswith('plate'):
            remesh(o,.0135,4);apply(o)
            def fn(q):
                u=np.clip(((q[:,0]/7.6+.5)*V.size[0]).astype(int),0,V.size[0]-1);v=np.clip(((q[:,1]/2.1+.5)*V.size[1]).astype(int),0,V.size[1]-1);q[:,2]-=np.where(q[:,2]>.10,a[v,u]*.115,0);return bow(nick(q,31,.035,3.8,1.05),.010,.05)
            warp(o,fn);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        else:warp(o,lambda q:bow(q,.010,.05));o.data.shade_smooth()
        o.data.materials.append(st)
    # planar maps read object space, so bake positions before tilting
    for q in list(st.node_tree.nodes):
        if q.type=='NEW_GEOMETRY':
            t=st.node_tree;tc=t.nodes.new('ShaderNodeTexCoord')
            for l in [l for l in t.links if l.from_node==q and l.from_socket.name=='Position']:t.links.new(tc.outputs['Object'],l.to_socket)
    if broken:
        # snapped across the middle: each half keeps its side, the rest is pressed onto the break
        ck=lambda y:-.35+.42*y+.22*np.abs(((y*1.9+.3)%1)-.5)+vnoise(y,y*0,.16,5)*.10
        tl=Matrix.Translation((-.75,.2,.42))@Matrix.Rotation(math.radians(-7),4,'Z')@Matrix.Rotation(math.radians(4),4,'Y')@Matrix.Rotation(math.radians(24),4,'X');tr=Matrix.Translation((.85,-.35,.20))@Matrix.Rotation(math.radians(11),4,'Z')@Matrix.Rotation(math.radians(-5),4,'Y')@Matrix.Rotation(math.radians(7),4,'X')
        for o in list(P):
            if o.name.startswith('plate'):
                c=bpy.data.objects.new('half',o.data.copy());bpy.context.collection.objects.link(c)
                warp(o,lambda q:np.stack([np.minimum(q[:,0],ck(q[:,1])),q[:,1],q[:,2]],-1));warp(c,lambda q:np.stack([np.maximum(q[:,0],ck(q[:,1])+.03),q[:,1],q[:,2]],-1));o.matrix_world=tl;c.matrix_world=tr
            else:o.matrix_world=tl if o.data.vertices[0].co.x<0 else tr
        world(((.010,.013,.018),(.016,.022,.030)),1.);area((-5,-3,8),(0,0,0),520,3,3,(.70,.84,1));area((0,13,6),(0,1,0),1500,12,2,(.50,.66,.92)).visible_glossy=False;area((-3,14,9),(0,2,0),120,16,3,(.4,.55,.8));area((7,-1,2.4),(1,0,.3),170,1.,1.,(1,.42,.14));camera((0,-9.2,8.6),(0,.15,.1),42,12.5,.25);shoot('fallen');return
    for o in P:o.matrix_world=tilt
    # headband cloth running off both ends into the water
    cm=sheetmat('band',4.2,1.36,bump=.012);t=cm.node_tree
    for q in t.nodes:
        if q.type=='MAPPING':
            for l in list(q.inputs[0].links):t.links.remove(l)
            uvn=t.nodes.new('ShaderNodeUVMap');t.links.new(uvn.outputs[0],q.inputs[0]);q.inputs['Scale'].default_value=(1,1,1);q.inputs['Location'].default_value=(0,0,0)
    up=tilt.to_3x3()@Vector((0,1,0))
    for sd in(-1,1):
        nu,nv=420,150;v=[];uvs=[];end=tilt@Vector((sd*3.55,0,-.03))
        for j in range(nv):
            q=j/(nv-1)-.5
            for i in range(nu):
                u=i/(nu-1);L=u*6.3;k=min(1,u/.30);k=k*k*(3-2*k);x=end.x+sd*(L*(.86));z=end.z*(1-k)+.13*k+.05*math.sin(L*2.1+sd)*k;y=end.y-(.55*k)-(.75*math.sin(L*.62+.5*sd))*k
                d=up*(1-k)+Vector((sd*.22*math.sin(L*1.1),.985,.10*math.sin(L*1.7))).normalized()*k;wd=1.78*(1-.28*math.sin(min(1,u/.5)*math.pi))
                p=Vector((x,y,z))+d*q*wd;v.append(p);uvs.append(((1-u) if sd<0 else (1-u),q+.5))
        a2=np.array(v);uu=np.tile(np.linspace(0,1,nu),nv);vv=np.repeat(np.linspace(-.5,.5,nv),nu);a2[:,2]+=(vnoise(uu*1.4+sd*3,vv*2.+uu*.8,.22,12)*.22+vnoise(uu*2.4,vv*3.+uu,.12,13)*.06)*np.clip(uu*5,.15,1);a2[:,2]=np.maximum(a2[:,2],.0)
        i=np.arange(nu*nv).reshape(nv,nu);f4=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);me=bpy.data.meshes.new('cl');me.from_pydata(a2.tolist(),[],f4.tolist());l=me.uv_layers.new();lv=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',lv);l.data.foreach_set('uv',np.array(uvs,np.float32)[lv].ravel());me.shade_smooth();me.materials.append(cm);bpy.context.collection.objects.link(bpy.data.objects.new('cl',me))
    # rock behind the plate + a planted kunai
    v=box((5.2,1.9,1.7),(.3,1.75,.35),g.m,rz=.1,bev=0);mod(v,'SUBSURF',levels=5,render_levels=5,subdivision_type='SIMPLE');tx=bpy.data.textures.new('c','CLOUDS');tx.noise_scale=.9;mod(v,'DISPLACE',texture=tx,strength=1.0,mid_level=.6)
    ks=steel('ks','disc',2.3,2.3,dark=(.10,.10,.105),wear=1.1,rust=1.2);wr=simple('kw',(.10,.085,.065),.85,nsc=30)
    for o in glb('it_kunai'):o.data.shade_smooth() if o.name[:4] in('wrap','ring','neck','grip') else None;o.data.materials.append(wr if o.name[:4]=='wrap' else ks);o.matrix_world=Matrix.Translation((5.15,1.1,1.05))@Matrix.Rotation(math.radians(166),4,'Y')@Matrix.Rotation(math.radians(14),4,'X')@Matrix.Scale(1.45,4)
    em=bpy.data.materials.new('em');em.use_nodes=True;q=em.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(1,.22,.04,1);q.inputs['Emission Strength'].default_value=26
    for i in range(30):
        r2=rr.uniform(.006,.014);bpy.ops.mesh.primitive_uv_sphere_add(radius=r2,segments=8,ring_count=6,location=(rr.uniform(-7,7),rr.uniform(-3,9),rr.uniform(.3,5.2)));o=bpy.context.object;o.scale=(1,1,rr.uniform(1,2.4));o.data.materials.append(em)
    area((-6,-4,8),(0,0,1),700,3.6,3.6,(.70,.84,1));area((4.5,-7,7),(2,0,1),420,4,3,(.72,.84,1));area((0,16,6),(0,2,0),2600,14,2.5,(.50,.66,.92));area((-1,7.5,7),(0,0,1.2),900,7,1.2,(.55,.72,1));area((8.5,1.5,2.4),(2,0,.8),420,1.,1.,(1,.42,.14))
    camera((0,-16.5,3.1),(0,0,.62),46,16.8,.35);shoot('title')


def fallen():title(True)
def creation():
    """someone new, standing in the evening street and facing us. stock blocky head and face"""
    sc=reset(110,exp=.45);sc.render.film_transparent=False;sc.cycles.volume_bounces=1;sc.cycles.volume_step_rate=4;village(False);world(((.085,.095,.13),(.035,.048,.085)),1.);fog(.006,(.75,.82,.9))
    hero((-4.4,0,0),math.radians(172),{'LA':(4,0,-4),'RA':(-4,0,4),'LL':(0,0,-2),'RL':(0,0,2)})
    fm=bpy.data.materials.new('face');fm.use_nodes=True;b=fm.node_tree.nodes['Principled BSDF'];im=img(fm.node_tree,W+'/char/face.png','sRGB');fm.node_tree.links.new(im.outputs[0],b.inputs['Base Color']);fm.node_tree.links.new(im.outputs[1],b.inputs['Alpha']);uvn=fm.node_tree.nodes.new('ShaderNodeUVMap');fm.node_tree.links.new(uvn.outputs[0],im.inputs[0])
    f=grid(1.0,1.2,30,20,lambda x,y:np.sqrt(np.clip(.625**2-x**2,0,1)),fm);l=f.data.uv_layers.new()
    for lp in f.data.loops:v=f.data.vertices[lp.vertex_index].co;l.data[lp.index].uv=(v.x/1.2+.5,v.y/1.2+.5)
    f.matrix_world=Matrix.Translation((-4.4,0,0))@Matrix.Rotation(math.radians(172),4,'Z')@Matrix.Translation((0,0,4.5))@Matrix.Rotation(math.pi/2,4,'X')
    spot((3,14,9),(-4.4,0,2.8),11000,28,(1,.90,.78));spot((-12,-8,8),(-4.4,0,3.4),9000,26,(.5,.72,1));spot((4,-8,7),(-4.4,0,3.4),4000,26,(1,.5,.2));area((14,-60,42),(0,-6,0),30000,16,16,(.52,.68,.92))
    camera((0,16,4.4),(0,-3,2.9),35);shoot('bg_creation')
if __name__=='__main__':
    for n in sys.argv[sys.argv.index('--')+1:]:globals()[n]()




