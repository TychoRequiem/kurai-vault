import sys,os
W=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\work';O=r'C:\Users\matvo\Documents\Claude Game\ui-gritty\menu3d'
sys.path.insert(0,W);os.chdir(W);sys.argv=['x']
import scenes as S,bpy,numpy as np,math
from mathutils import Matrix,Vector
from kit import vnoise,N,reset
box0=S.box;S.box=lambda s,at,m,rz=0,bev=0,jit=0:box0(s,at,m,rz,0,jit)
rev0=S.revolve;S.revolve=lambda p,at,mt,seg=12:rev0(p[::1] if len(p)<12 else p[::2]+[p[-1]],at,mt,12)
def roof(w,d,h,at,m,over=1.4):
    X=w+over*2;D=d/2+over
    for s in(-1,1):
        nu,nv=int(X/.62)*4+1,7;u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv));z=h*(1-v)+.35*v**3+.13*np.abs(np.sin(u*X*np.pi/.62));i=np.arange(nu*nv).reshape(nv,nu);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
        me=bpy.data.meshes.new('r');me.from_pydata(np.stack([u*X-X/2,s*v*D,z],-1).reshape(-1,3).tolist(),[],q.tolist());me.materials.append(m['tile']);me.shade_smooth();o=bpy.data.objects.new('r',me);o.location=at;bpy.context.collection.objects.link(o);yield o
    yield box0((X+.2,.55,.5),(at[0],at[1],at[2]+h+.1),m['tile'],0,0)
    yield box0((X,2*D,.12),(at[0],at[1],at[2]-.05),m['wood'],0,0)
S.roof=roof;S.ground=lambda d:None
sc=reset(64,exp=.15);S.village(False);S.world(((.030,.040,.052),(.010,.014,.020)),1.)
S.area((-14,-60,42),(0,-6,0),21000,16,16,(.50,.66,.92));S.spot((5,15,10),(0,2,0),5200,60,(.66,.80,1));S.spot((-6,-7,9),(0,4,0),2600,60,(.55,.75,1));S.area((-10,-7,5),(0,0,1),620,1.5,1.5,(1,.52,.22))
F=2450.;SC=.7506;CP=np.array([0,24.5,9.4]);p=math.radians(27.6);fw=np.array([0,-math.cos(p),-math.sin(p)]);dn=np.array([0,math.sin(p),-math.cos(p)]);dn=np.array([0,math.sin(p)*-1*-1,-math.cos(p)]);rt=np.cross(dn,fw)
Q=np.stack([rt,dn,fw]) # world->camera (cv axes)
cam3=lambda w:(w-CP)@Q.T*SC
wor=lambda c:c/SC@Q+CP
def proj(w):c=cam3(w);return np.stack([c[:,0]/c[:,2]*F+960,c[:,1]/c[:,2]*F+540],1),c[:,2]
print('AXES',rt.round(2),'px of street origin',proj(np.array([[0,0,0.],[14,0,0]]))[0].round().tolist())
co=S.camera((0,24.5,9.4),(0,0,0),F/1920*36);co.matrix_world=Matrix([[rt[0],-dn[0],-fw[0],CP[0]],[rt[1],-dn[1],-fw[1],CP[1]],[rt[2],-dn[2],-fw[2],CP[2]],[0,0,0,1]])
# keep what the camera can see, directly or mirrored in the water
bpy.context.view_layer.update();keep=[];drop=[]
for o in list(bpy.data.objects):
    if o.type not in('MESH','CURVE'):continue
    w=np.array([(o.matrix_world@Vector(c))[:] for c in o.bound_box]);ok=False
    if o.type=='MESH' and w[:,1].min()>-60:
        for s in(1,-1):
            q,d=proj(w*[1,1,s]);
            if (d>1).all() and q[:,0].max()>-420 and q[:,0].min()<2340 and q[:,1].max()>-240 and q[:,1].min()<1260:ok=True
    (keep if ok else drop).append(o)
for o in drop:o.hide_render=o.type=='CURVE'
def join(name,src):
    dg=bpy.context.evaluated_depsgraph_get();bpy.ops.object.select_all(action='DESELECT');cp=[]
    for o in src:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.transform(o.matrix_world);q=bpy.data.objects.new(name,me);sc.collection.objects.link(q);cp.append(q);q.select_set(True);o.hide_render=True
    bpy.context.view_layer.objects.active=cp[0];bpy.ops.object.join();q=bpy.context.view_layer.objects.active;q.name=name;return q
cx=lambda o:np.mean([(o.matrix_world@Vector(c)).x for c in o.bound_box])
hl=join('houseL',[o for o in keep if cx(o)>0]);hr=join('houseR',[o for o in keep if cx(o)<=0])
for q in(hl,hr):
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);bpy.context.view_layer.objects.active=q;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.001,area_weight=0);bpy.ops.object.mode_set(mode='OBJECT')
# ground: stones standing in water; where the ground is under water it is cut away
nu,nv=230,130;U,V=np.meshgrid(np.linspace(-420,2340,nu+1),np.linspace(-250,1250,nv+1));ray=np.stack([(U-960)/F,(V-540)/F,np.ones_like(U)],-1)@Q;t=-CP[2]/ray[...,2];P=CP+ray*t[...,None];x,y=P[...,0],P[...,1]
def worley(x,y,c,seed):
    r=np.random.RandomState(seed);J=r.rand(128,128,3);i,j=np.floor(x/c).astype(int),np.floor(y/c).astype(int);d1=np.full(x.shape,9.);d2=d1.copy();h=np.zeros(x.shape)
    for a in(-1,0,1):
        for b in(-1,0,1):
            k=J[(i+a)%128,(j+b)%128];d=np.hypot(x/c-(i+a+.15+.7*k[...,0]),y/c-(j+b+.15+.7*k[...,1]));n=d<d1;d2=np.where(n,d1,np.minimum(d2,d));h=np.where(n,k[...,2],h);d1=np.where(n,d,d1)
    return d2-d1,h
e,hh=worley(x,y,.86,3);dome=np.clip(e/.30,0,1)**.5
def soft(pts,s):
    pts=np.array(pts,float);n=len(pts);ins=np.zeros(U.shape,bool);dm=np.full(U.shape,1e9)
    for k in range(n):
        a,b=pts[k],pts[(k+1)%n];e=b-a;w=np.stack([U-a[0],V-a[1]],-1);tt=np.clip((w@e)/(e@e),0,1);dm=np.minimum(dm,np.hypot(w[...,0]-tt*e[0],w[...,1]-tt*e[1]));cr=((a[1]>V)!=(b[1]>V));ins^=cr&(U<(b[0]-a[0])*(V-a[1])/((b[1]-a[1]) if b[1]!=a[1] else 1e-9)+a[0])
    q=np.clip(np.where(ins,dm,-dm)/(2.4*s)+.5,0,1);return q*q*(3-2*q)
pool=soft([(-600,500),(2600,500),(2600,1500),(-600,1500)],45);slab=soft([(-420,960),(60,905),(190,850),(430,805),(620,820),(850,850),(985,1040),(960,1500),(-420,1500)],16)
base=.15*vnoise(x,y,3.4,8)+.10*vnoise(x,y,1.5,5)+.05*vnoise(x,y,.6,6)-.035-.17*pool
H=base+dome*(.07+.05*hh);SL=.03+.20*slab+.035*vnoise(x,y,1.1,21)*slab+.015*vnoise(x,y,.35,22);H=np.where(slab>.35,np.maximum(H,SL-.10),H)
P=P.copy();P[...,2]=np.clip(H,-.05,1)
vv=P.reshape(-1,3);hv=H.ravel();uvv=np.stack([(U+420)/2760,1-(V+250)/1500],-1).reshape(-1,2);sv=slab.ravel();i=np.arange((nu+1)*(nv+1)).reshape(nv+1,nu+1)
a,b,c,d=[k.ravel() for k in(i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:])];T=np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)]);A=np.concatenate([vv,uvv,hv[:,None],sv[:,None]],1);pts=[];tri=[];idx={}
def vid(key,val):
    if key not in idx:idx[key]=len(pts);pts.append(val)
    return idx[key]
for tr in T:
    h=hv[tr]
    if (h<=0).all():continue
    poly=[]
    for k in range(3):
        m,n=tr[k],tr[(k+1)%3]
        if hv[m]>0:poly.append(vid((m,),A[m]))
        if (hv[m]>0)!=(hv[n]>0):
            lo,hi=min(m,n),max(m,n);f=hv[lo]/(hv[lo]-hv[hi]);poly.append(vid((lo,hi),A[lo]+(A[hi]-A[lo])*f))
    for k in range(1,len(poly)-1):tri.append((poly[0],poly[k],poly[k+1]))
pts=np.array(pts);me=bpy.data.meshes.new('ground');me.from_pydata(pts[:,:3].tolist(),[],tri);me.shade_smooth();gr=bpy.data.objects.new('ground',me);sc.collection.objects.link(gr);l=me.uv_layers.new(name='UVMap');li=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);l.data.foreach_set('uv',pts[li,3:5].astype(np.float32).ravel())
if me.polygons[0].normal.z<0:me.flip_normals()
for nm,col in(('hgt',5),('slab',6)):at=me.attributes.new(nm,'FLOAT','POINT');at.data.foreach_set('value',pts[:,col].astype(np.float32))
TW,TH=2048,1112;tu,tv=np.meshgrid(-420+2760*(np.arange(TW)+.5)/TW,1250-1500*(np.arange(TH)+.5)/TH);tr_=np.stack([(tu-960)/F,(tv-540)/F,np.ones_like(tu)],-1)@Q;tt_=-CP[2]/tr_[...,2];tp=CP+tr_*tt_[...,None];je,jh=worley(tp[...,0],tp[...,1],.86,3);jp=np.ones((TH,TW,4),np.float32);jp[...,0]=np.clip(je/.17,0,1);jp[...,1]=jh;ji=bpy.data.images.new('joint',TW,TH,float_buffer=True);ji.colorspace_settings.name='Non-Color';ji.pixels.foreach_set(jp.ravel())
g=N('cob');jt=g.n('ShaderNodeTexImage',image=ji);js=g.n('ShaderNodeSeparateColor');g.L(jt.outputs[0],js.inputs[0]);jo,jv=js.outputs[0],js.outputs[1];n2=g.noise(2.5,9,.7);n3=g.noise(.7,6,.6);ah=g.n('ShaderNodeAttribute',attribute_name='hgt').outputs['Fac'];asl=g.n('ShaderNodeAttribute',attribute_name='slab').outputs['Fac'];wet=g.rng(ah,.0,.045);c=g.mix(n2,(.011,.0105,.010),(.046,.042,.038));sl_=g.rng(asl,.35,.6);jo=g.math('MAXIMUM',jo,sl_);tone=g.fmix(sl_,g.math('MULTIPLY',g.fmix(jo,.10,1.),g.rng(jv,0.,1.,.55,1.35)),1.);c=g.mix(1.,c,tone,'MULTIPLY');c=g.mix(g.rng(asl,.35,.6),c,g.mix(n3,(.085,.085,.085),(.20,.20,.196)));c=g.mix(wet,(.010,.010,.011),c);g.L(c,g.b.inputs['Base Color']);g.v(g.b.inputs['Roughness'],g.fmix(wet,.16,g.rng(n2,.3,.7,.30,.60)));bp=g.n('ShaderNodeBump');bp.inputs['Distance'].default_value=.05;g.L(g.math('ADD',g.math('ADD',g.math('MULTIPLY',n2,.6),g.math('MULTIPLY',jo,1.1)),g.math('MULTIPLY',g.noise(9,6,.7),.35)),bp.inputs['Height']);g.L(bp.outputs[0],g.b.inputs['Normal']);me.materials.append(g.m)
wa=N('wat');wa.b.inputs['Base Color'].default_value=(.004,.005,.006,1);wa.b.inputs['Roughness'].default_value=.05;w0=box0((90,120,.02),(0,-25,-.02),wa.m,0,0)
print('TRIS ground',len(tri),'L',len(hl.data.polygons),'R',len(hr.data.polygons),flush=True)
sc.cycles.samples=72;bk=sc.render.bake;bk.margin=6;bk.view_from='ACTIVE_CAMERA'
def bake(o,w,h):
    im=bpy.data.images.new('b_'+o.name,w,h,float_buffer=True)
    for m in o.data.materials:t=m.node_tree;n=t.nodes.new('ShaderNodeTexImage');n.image=im;t.nodes.active=n;n.select=True
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='COMBINED');im.save_render(O+f'\\real_{o.name}.png',scene=sc);print('BAKED',o.name,flush=True)
bake(gr,2048,1112);bk.view_from='ABOVE_SURFACE';sc.cycles.samples=48;bake(hl,2048,2048);bake(hr,2048,2048)
out={}
for o in(gr,hl,hr):
    me=o.data;me.calc_loop_triangles();v=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);v=v if o is gr else (np.array(o.matrix_world)[:3,:3]@v.T).T+np.array(o.matrix_world)[:3,3];lt=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('loops',lt);uu=np.empty(len(me.loops)*2,np.float32);me.uv_layers.active.data.foreach_get('uv',uu);uu=uu.reshape(-1,2);li=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);out[o.name+'_v']=v;out[o.name+'_f']=li[lt].reshape(-1,3);out[o.name+'_u']=uu[lt].reshape(-1,3,2)
np.savez(O+r'\real.npz',Q=Q,CP=CP,SC=SC,F=F,**out);print('ALLDONE',flush=True)

