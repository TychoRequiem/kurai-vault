"""Blender (UV + bake + export only; no modelling). blender -b --python bake.py -- <res> <atlasname> piece piece ..."""
import bpy,sys,os,json,math,random,time
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a=sys.argv[sys.argv.index('--')+1:];RES=int(a[0]);ATLAS=a[1];names=[x for x in a[2:] if not x.endswith('.json')];SHOTS=[x for x in a[2:] if x.endswith('.json')] 
META=json.load(open(ROOT+'/src/meta.json'))
CENT={'Torso':(0,0,3),'LeftArm':(1.5,0,3),'LeftLeg':(.5,0,1),'Head':(0,0,4.5),'-':(0,0,0)}
HALF={'Torso':(1,.5,1),'LeftArm':(.5,.5,1),'LeftLeg':(.5,.5,1),'Head':(.40,.40,.50),'-':(0,0,0)}
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.render.engine='CYCLES'
p=bpy.context.preferences.addons['cycles'].preferences
try:
    p.compute_device_type='OPTIX';p.get_devices()
    for d in p.devices:d.use=d.type!='CPU'
    sc.cycles.device='GPU'
except Exception as e:print('cpu',e)
def imp(path):
    before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=path);new=[o for o in bpy.data.objects if o not in before]
    ms=[o for o in new if o.type=='MESH']
    for o in new:o.select_set(False)
    # dedup instances -> real meshes
    for o in ms:
        mw=o.matrix_world.copy()
        if o.data.users>1:o.data=o.data.copy()
        o.parent=None;o.data.transform(mw);o.matrix_world.identity()
    for o in new:
        if o.type!='MESH':bpy.data.objects.remove(o)
    return ms
def join(ms,name):
    for o in bpy.context.selected_objects:o.select_set(False)
    for o in ms:o.select_set(True)
    bpy.context.view_layer.objects.active=ms[0]
    if len(ms)>1:bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active;o.name=name;o.data.name=name;return o
def edit(o,fn):
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');fn();bpy.ops.object.mode_set(mode='OBJECT')
# ---- low poly prep: weld, remove faces nobody can see, smooth, uv
random.seed(1);DIRS=[]
for i in range(72):
    z=1-2*(i+.5)/72;t=i*2.399963;DIRS.append(Vector((math.sqrt(1-z*z)*math.cos(t),math.sqrt(1-z*z)*math.sin(t),z)))
def boxbvh(c,h):
    v=[Vector((c[0]+sx*h[0],c[1]+sy*h[1],c[2]+sz*h[2])) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]
    return BVHTree.FromPolygons(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
LP={}
for n in names:
    o=join(imp(f'{ROOT}/src/glb/{n}_lp.glb'),n);m=META[n]
    edit(o,lambda:(bpy.ops.mesh.remove_doubles(threshold=.0004),bpy.ops.mesh.dissolve_degenerate(threshold=.0004)))
    me=o.data;V=[v.co.copy() for v in me.vertices];own=BVHTree.FromPolygons(V,[tuple(f.vertices) for f in me.polygons]);w=m['weld'];bx=boxbvh(CENT[w],[x*.985 for x in HALF[w]]) if w!='-' else None
    kill=[]
    for f in me.polygons:
        pts=[f.center]+[f.center.lerp(V[i],.8) for i in f.vertices];ok=0;tot=0
        for q in pts:
            q=q+f.normal*.004
            for d in DIRS:
                if d.dot(f.normal)<.12:continue
                tot+=1
                if own.ray_cast(q,d,6)[0] is None and (bx is None or bx.ray_cast(q,d,6)[0] is None):ok+=1
        f.select=ok/max(tot,1)<.012
        if f.select:kill.append(f.index)
    nf=len(me.polygons);bpy.context.view_layer.objects.active=o
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='DESELECT');bpy.ops.mesh.select_mode(type='FACE');bpy.ops.object.mode_set(mode='OBJECT')
    for f in me.polygons:f.select=False
    for e in me.edges:e.select=False
    for v in me.vertices:v.select=False
    for i in kill:me.polygons[i].select=True
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.delete(type='FACE');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.delete_loose() ;bpy.ops.object.mode_set(mode='OBJECT')
    me.materials.clear();o.select_set(True)
    if me.has_custom_normals:bpy.ops.mesh.customdata_custom_splitnormals_clear()
    for o2 in bpy.context.selected_objects:
        if o2!=o:o2.select_set(False)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(42))
    LP[n]=o;print('LP',n,nf,'->',sum(len(f.vertices)-2 for f in me.polygons))
# uv
for o in bpy.data.objects:o.select_set(False)
for o in LP.values():
    for u in list(o.data.uv_layers):o.data.uv_layers.remove(u)
    o.data.uv_layers.new(name='UVMap');o.select_set(True)
bpy.context.view_layer.objects.active=LP[names[0]]
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(58),island_margin=.002,scale_to_bounds=False,correct_aspect=False)
bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT')
for n,o in LP.items():
    d=o.data.uv_layers[0].data;k=META[n]['px'];uv=np.empty(len(d)*2,np.float32);d.foreach_get('uv',uv);d.foreach_set('uv',uv*k)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT')
bpy.ops.uv.pack_islands(udim_source='CLOSEST_UDIM',rotate=True,rotate_method='CARDINAL',scale=True,margin_method='FRACTION',margin=.0032,shape_method='CONCAVE');bpy.ops.object.mode_set(mode='OBJECT')
tot=0;area=0
for o in LP.values():
    uv=o.data.uv_layers[0].data
    for f in o.data.polygons:
        q=[uv[i].uv for i in f.loop_indices];area+=abs(sum(q[i].x*q[(i+1)%len(q)].y-q[(i+1)%len(q)].x*q[i].y for i in range(len(q))))/2;tot+=f.area
print('UV fill',round(area,3),'px/stud',round(math.sqrt(area/tot)*RES))
# ---- bake materials (procedural weave / leather / metal on top of the Sculta geometry)
def N(t,ty,**k):
    n=t.nodes.new(ty)
    for a,b in k.items():
        if a.startswith('i_'):n.inputs[int(a[2:]) if a[2:].isdigit() else a[2:]].default_value=b
        else:setattr(n,a,b)
    return n
def math_(t,op,a,b=None,c=None):
    n=t.nodes.new('ShaderNodeMath');n.operation=op
    for i,x in enumerate((a,b,c)):
        if x is None:continue
        if hasattr(x,'type') and hasattr(x,'links') :t.links.new(x,n.inputs[i])
        else:n.inputs[i].default_value=x
    return n.outputs[0]
# class: base lum/rgb, rough, metal, bump kind, wear strength
CL={'cloth_T':((.68,.68,.68),.88,0,'twill',.5),'canvas_T':((.68,.68,.68),.82,0,'twill',.7),'dark_T':((.66,.66,.66),.9,0,'knit',.35),'cloth':((.062,.066,.078),.9,0,'knit',.5),
'wrap':((.62,.55,.43),.92,0,'gauze',.5),'leather':((.185,.088,.040),.55,0,'leather',1.),'dleather':((.046,.027,.019),.58,0,'leather',1.),'metal':((.30,.32,.35),.44,.85,'metal',1.),
'brass':((.36,.23,.09),.42,.85,'metal',1.),'thread':((.62,.53,.36),.85,0,None,.2),'cord':((.42,.13,.045),.8,0,'rope',.5),'cord_T':((.68,.68,.68),.8,0,'rope',.5),'paper':((.66,.56,.38),.9,0,'gauze',.5),'sole':((.035,.032,.03),.8,0,'leather',.8)}
MATC={}
def mat(key):
    if key in MATC:return MATC[key]
    base,ro,me,kind,wear=CL[key];m=bpy.data.materials.new('B_'+key);m.use_nodes=True;t=m.node_tree;t.nodes.clear();L=t.links.new
    out=N(t,'ShaderNodeOutputMaterial');geo=N(t,'ShaderNodeNewGeometry');sp=N(t,'ShaderNodeSeparateXYZ');L(geo.outputs['Position'],sp.inputs[0]);sn=N(t,'ShaderNodeSeparateXYZ');L(geo.outputs['True Normal'],sn.inputs[0])
    X,Y,Z=sp.outputs;ax=math_(t,'ABSOLUTE',sn.outputs[0]);az=math_(t,'ABSOLUTE',sn.outputs[2]);side=math_(t,'GREATER_THAN',ax,.707);top=math_(t,'GREATER_THAN',az,.8)
    mix=lambda f,a,b:math_(t,'ADD',math_(t,'MULTIPLY',a,math_(t,'SUBTRACT',1.,f)),math_(t,'MULTIPLY',b,f))
    U=mix(side,X,Y);W=mix(top,Z,Y)
    big=N(t,'ShaderNodeTexNoise',i_Scale=2.6,i_Detail=5.,i_Roughness=.6);L(geo.outputs['Position'],big.inputs['Vector']);fine=N(t,'ShaderNodeTexNoise',i_Scale=38.,i_Detail=3.);L(geo.outputs['Position'],fine.inputs['Vector'])
    big=big.outputs[0];fine=fine.outputs[0]
    sn_=lambda e:math_(t,'ADD',math_(t,'MULTIPLY',math_(t,'SINE',e),.5),.5)
    k=2*math.pi
    if kind=='twill':h=sn_(math_(t,'MULTIPLY',math_(t,'ADD',U,math_(t,'MULTIPLY',W,.8)),k*34));bs=.0009
    elif kind=='knit':h=sn_(math_(t,'MULTIPLY',U,k*34));bs=.0009
    elif kind=='gauze':h=math_(t,'MAXIMUM',sn_(math_(t,'MULTIPLY',U,k*30)),sn_(math_(t,'MULTIPLY',W,k*30)));bs=.0015
    elif kind=='rope':h=sn_(math_(t,'MULTIPLY',math_(t,'ADD',U,W),k*13));bs=.014
    elif kind=='leather':
        v=N(t,'ShaderNodeTexVoronoi',i_Scale=30.);L(geo.outputs['Position'],v.inputs['Vector']);h=math_(t,'ADD',math_(t,'MULTIPLY',v.outputs[0],.5),math_(t,'MULTIPLY',fine,.7));bs=.010
    elif kind=='metal':h=math_(t,'ADD',math_(t,'MULTIPLY',fine,.25),math_(t,'MULTIPLY',big,.8));bs=.004
    else:h=fine;bs=.002
    pt=math_(t,'MULTIPLY',math_(t,'SUBTRACT',geo.outputs['Pointiness'],.5),9.*wear)   # + on ridges, - in creases
    edge=math_(t,'MULTIPLY',math_(t,'MINIMUM',math_(t,'MAXIMUM',pt,0.),1.),math_(t,'ADD',.35,math_(t,'MULTIPLY',fine,1.1)));cav=math_(t,'MINIMUM',math_(t,'MAXIMUM',math_(t,'MULTIPLY',pt,-1.),0.),1.)
    val=math_(t,'ADD',.70,math_(t,'MULTIPLY',big,.60));val=math_(t,'MULTIPLY',val,math_(t,'ADD',.90,math_(t,'MULTIPLY',h,.025 if kind in('twill','knit') else .09 if kind in('gauze','rope') else .10)))
    val=math_(t,'MULTIPLY',val,math_(t,'ADD',1.,math_(t,'MULTIPLY',edge,{'metal':1.1,'leather':1.3}.get(kind,.38))));val=math_(t,'MULTIPLY',val,math_(t,'SUBTRACT',1.,math_(t,'MULTIPLY',cav,.65)))
    vm=N(t,'ShaderNodeVectorMath',operation='SCALE');vm.inputs[0].default_value=base;L(val,vm.inputs['Scale'])
    rr=math_(t,'ADD',ro-.1,math_(t,'MULTIPLY',big,.22));rr=math_(t,'SUBTRACT',rr,math_(t,'MULTIPLY',edge,.18 if kind in('metal','leather') else 0.))
    cb=N(t,'ShaderNodeCombineXYZ');L(rr,cb.inputs[0]);cb.inputs[1].default_value=me;cb.inputs[2].default_value=1. if key.endswith('_T') else 0.
    e1=N(t,'ShaderNodeEmission',name='COL');L(vm.outputs[0],e1.inputs[0]);e2=N(t,'ShaderNodeEmission',name='PRM');L(cb.outputs[0],e2.inputs[0])
    bp=N(t,'ShaderNodeBump',i_Strength=1.,i_Distance=bs);L(h,bp.inputs['Height']);d=N(t,'ShaderNodeBsdfDiffuse',name='NRM');L(bp.outputs[0],d.inputs['Normal']);MATC[key]=m;return m
def setout(which):
    for m in MATC.values():
        t=m.node_tree;t.links.new(t.nodes[which].outputs[0],t.nodes['Material Output'].inputs['Surface'])
imgs={}
for k in('COL','PRM','NRM','AO'):
    im=bpy.data.images.new(k,RES,RES,float_buffer=True,alpha=True);im.colorspace_settings.name='Non-Color';im.generated_color={'NRM':(.5,.5,1,1),'AO':(1,1,1,1)}.get(k,(0,0,0,1));imgs[k]=im
bm=bpy.data.materials.new('target');bm.use_nodes=True;ti=bm.node_tree.nodes.new('ShaderNodeTexImage');bm.node_tree.nodes.active=ti
for o in LP.values():o.data.materials.append(bm);o.hide_render=True
b=sc.render.bake;b.use_selected_to_active=True;b.use_clear=False;b.margin=RES//170;b.margin_type='EXTEND';b.normal_g='POS_Y'
for n,o in LP.items():
    t0=time.time();hs=imp(f'{ROOT}/src/glb/{n}_hp.glb')
    for h in hs:
        key=h.data.materials[0].name.split('.')[0];h.data.materials[0]=mat(key)
    H=join(hs,'HP');o.hide_render=False
    for x in bpy.context.selected_objects:x.select_set(False)
    H.select_set(True);o.select_set(True);bpy.context.view_layer.objects.active=o
    b.cage_extrusion=META[n].get('cage',.09);b.max_ray_distance=META[n].get('cage',.09)+.34
    for k,ty,spp in(('COL','EMIT',1),('PRM','EMIT',1),('NRM','NORMAL',6),('AO','AO',24)):
        ti.image=imgs[k];sc.cycles.samples=spp
        if ty!='AO':setout(k)
        else:
            setout('NRM');sc.world=sc.world or bpy.data.worlds.new('w');sc.world.light_settings.distance=.45
        bpy.ops.object.bake(type=ty)
    o.hide_render=True;me=H.data;bpy.data.objects.remove(H);bpy.data.meshes.remove(me)
    for me in list(bpy.data.meshes):
        if me.users==0:bpy.data.meshes.remove(me)
    print('BAKED',n,round(time.time()-t0,1))
arr={k:np.array(im.pixels[:],np.float32).reshape(RES,RES,4) for k,im in imgs.items()}
np.savez_compressed(f'{ROOT}/src/{ATLAS}_raw.npz',**{k:v[:,:,:3].astype(np.float16) for k,v in arr.items()})
# ---- export game meshes: origin = centre of the R6 part it welds to, so weld offset is zero
man={}
for o in bpy.data.objects:o.select_set(False)
for n,o in LP.items():
    m=META[n];c=Vector(CENT[m['weld']]);o.data.materials.clear();gm=bpy.data.materials.get(ATLAS) or bpy.data.materials.new(ATLAS);o.data.materials.append(gm);o.hide_render=False
    from mathutils import Matrix
    o.data.transform(Matrix.Translation(-c));vs=[(o,'L' if m['mirror'] else '')]
    if m['mirror']:
        q=o.copy();q.data=o.data.copy();bpy.context.collection.objects.link(q);q.data.transform(Matrix.Scale(-1,4,(1,0,0)));q.data.flip_normals();vs.append((q,'R'))
    for q,s in vs:
        q.name=n+('_'+s if s else '');q.data.name=q.name;q.select_set(True);bpy.context.view_layer.objects.active=q
        bpy.ops.export_scene.gltf(filepath=f'{ROOT}/models/{q.name}.glb',use_selection=True,export_tangents=True,export_materials='EXPORT')
        q.select_set(False);bb=np.array([v.co[:] for v in q.data.vertices]);lo,hi=bb.min(0),bb.max(0)
        w=m['weld'];w=w if not s or s=='L' else w.replace('Left','Right')
        man[q.name]=dict(weld=w,tint=m['tint'],atlas=ATLAS,tris=sum(len(f.vertices)-2 for f in q.data.polygons),size=[round(float(v),3) for v in (hi-lo)[[0,2,1]]],offset_from_part_centre=[round(float(v),3) for v in ((lo+hi)/2*np.array([-1,1,1]))[[0,2,1]]])
mp=ROOT+'/models/manifest.json';old=json.load(open(mp)) if os.path.exists(mp) else {};old.update(man);json.dump(old,open(mp,'w'),indent=1)
print('DONE',{k:v['tris'] for k,v in man.items()})

# ---- FBX for Studio: 1 unit = 1 stud, Y up, front = -Z, origin = centre of the R6 part
sc.unit_settings.scale_length=.01;os.makedirs(ROOT+'/ready',exist_ok=True)
for n_ in man:
    q=bpy.data.objects[n_]
    for x in bpy.context.selected_objects:x.select_set(False)
    q.select_set(True);bpy.context.view_layer.objects.active=q
    bpy.ops.export_scene.fbx(filepath=f"{ROOT}/ready/{n_.replace('_','-')}.fbx",use_selection=True,object_types={'MESH'},axis_forward='Z',axis_up='Y',bake_space_transform=True,use_tspace=True,mesh_smooth_type='FACE',path_mode='STRIP')
# ---- same queue slot: compose maps, then test pictures
import subprocess
print(subprocess.run([r'C:\Users\matvo\AppData\Local\Programs\Python\Python312\python.exe',ROOT+'/src/compose.py',ATLAS],capture_output=True,text=True))
for s_ in SHOTS:
    sys.argv=['x','--',ROOT+'/src/'+s_];exec(compile(open(ROOT+'/src/render.py').read().replace('__file__',repr(ROOT+'/src/render.py')),'render.py','exec'),{'__name__':'r'})

