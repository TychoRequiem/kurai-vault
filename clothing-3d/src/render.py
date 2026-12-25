"""Final pictures only. blender -b --python render.py -- shots.json"""
import bpy,sys,os,json,math
from mathutils import Matrix,Vector,Euler
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J=json.load(open(sys.argv[sys.argv.index('--')+1]));MAN=json.load(open(ROOT+'/models/manifest.json'))
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES'
p=bpy.context.preferences.addons['cycles'].preferences
try:
    p.compute_device_type='OPTIX';p.get_devices()
    for d in p.devices:d.use=d.type!='CPU'
    sc.cycles.device='GPU'
except Exception as e:print(e)
sc.cycles.samples=J.get('spp',64);sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.view_settings.view_transform='Standard';sc.view_settings.look='None'
lin=lambda c:tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
hexc=lambda h:lin([int(h[i:i+2],16)/255 for i in(1,3,5)])
CACHE={};MATS={}
def tex(t,path,cs):
    n=t.nodes.new('ShaderNodeTexImage');n.image=bpy.data.images.load(path,check_existing=True);n.image.colorspace_settings.name=cs;n.image.alpha_mode='CHANNEL_PACKED';return n
def cmat(atlas,h):
    k=(atlas,h)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new(atlas+h);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];L=t.links.new;P=f'{ROOT}/textures/{atlas}'
    c=tex(t,P+'_color_tint.png','sRGB');mu=t.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';L(c.outputs[1],mu.inputs[0]);L(c.outputs[0],mu.inputs[6]);mu.inputs[7].default_value=(*hexc(h),1);L(mu.outputs[2],b.inputs['Base Color'])
    L(tex(t,P+'_roughness.png','Non-Color').outputs[0],b.inputs['Roughness']);L(tex(t,P+'_metalness.png','Non-Color').outputs[0],b.inputs['Metallic'])
    n=t.nodes.new('ShaderNodeNormalMap');L(tex(t,P+'_normal.png','Non-Color').outputs[0],n.inputs['Color']);n.inputs[0].default_value=J.get('nrm',1.);L(n.outputs[0],b.inputs['Normal']);b.inputs['Specular IOR Level'].default_value=.35
    MATS[k]=m;return m
def plain(name,col,r=.55,face=False):
    if name in MATS:return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(col),1);b.inputs['Roughness'].default_value=r;b.inputs['Specular IOR Level'].default_value=.10
    if face and os.path.exists(ROOT+'/src/face.png'):
        L=t.links.new;tc=t.nodes.new('ShaderNodeTexCoord');s=t.nodes.new('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],s.inputs[0]);cx=t.nodes.new('ShaderNodeCombineXYZ')
        def mr(o,a,z):
            q=t.nodes.new('ShaderNodeMapRange');q.inputs[1].default_value=a;q.inputs[2].default_value=z;L(o,q.inputs[0]);return q.outputs[0]
        L(mr(s.outputs[0],-.6,.6),cx.inputs[0]);L(mr(s.outputs[2],-.6,.6),cx.inputs[1]);im=tex(t,ROOT+'/src/face.png','sRGB');L(cx.outputs[0],im.inputs[0])
        lt=t.nodes.new('ShaderNodeMath');lt.operation='LESS_THAN';lt.inputs[1].default_value=-.1;L(s.outputs[1],lt.inputs[0]);mm=t.nodes.new('ShaderNodeMath');mm.operation='MULTIPLY';L(lt.outputs[0],mm.inputs[0]);L(im.outputs[1],mm.inputs[1])
        mu=t.nodes.new('ShaderNodeMix');mu.data_type='RGBA';L(mm.outputs[0],mu.inputs[0]);mu.inputs[6].default_value=(*lin(col),1);L(im.outputs[0],mu.inputs[7]);L(mu.outputs[2],b.inputs['Base Color'])
    MATS[name]=m;return m
def load(path):
    if path not in CACHE:
        old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=path);new=[o for o in bpy.data.objects if o not in old];r=[]
        for o in new:
            if o.type=='MESH':
                me=o.data.copy();me.transform(o.matrix_world);r.append(me)
        for o in new:bpy.data.objects.remove(o)
        CACHE[path]=r
    return CACHE[path]
CENT={'Torso':(0,0,3),'LeftArm':(1.5,0,3),'RightArm':(-1.5,0,3),'LeftLeg':(.5,0,1),'RightLeg':(-.5,0,1),'Head':(0,0,4.5)}
PIV={'Torso':(0,0,2),'LeftArm':(1,0,3.5),'RightArm':(-1,0,3.5),'LeftLeg':(.5,0,2),'RightLeg':(-.5,0,2),'Head':(0,0,4)}
def char(c):
    root=Matrix.Translation(Vector(c.get('pos',(0,0,0))))@Matrix.Rotation(math.radians(c.get('rotz',0)),4,'Z');pose=c.get('pose',{});PM={}
    def loc(part):
        e=pose.get(part,(0,0,0));pv=Vector(PIV[part]);return Matrix.Translation(pv)@Euler([math.radians(x) for x in e],'YXZ').to_matrix().to_4x4()@Matrix.Translation(-pv)
    tm=root@Matrix.Translation(Vector((0,0,pose.get('drop',0))))
    for part in CENT:
        b=tm@loc('Torso')@loc(part) if part in('LeftArm','RightArm','Head') else (tm@loc('Torso') if part=='Torso' else tm@loc(part))
        PM[part]=b@Matrix.Translation(Vector(CENT[part]))
    skin=c.get('skin',(.86,.64,.50));i=0
    if not c.get('nobody'):
        for me,part in zip(BODY,BP):
            o=bpy.data.objects.new('b',me.copy());o.matrix_world=PM[part];o.data.materials.clear();o.data.materials.append(plain(('head' if part=='Head' else 'skin')+str(skin),skin,.85,part=='Head'));bpy.context.collection.objects.link(o)
    if c.get('hair'):
        for me in load(f"{ROOT}/src/glb/{c['hair']}_hp.glb"):
            me=me.copy();me.transform(Matrix.Translation((0,0,-4.5)));o=bpy.data.objects.new('h',me);o.matrix_world=PM['Head'];me.materials.clear();me.materials.append(plain('hair'+str(c.get('haircol')),c.get('haircol',(.13,.10,.10)),.95));bpy.context.collection.objects.link(o)
    pal=c['pal']
    for n in c['pieces']:
        for k in([n] if n in MAN else [n+'_L',n+'_R']):
            m=MAN[k];col=pal.get(n) or pal.get(m['tint'] or 'primary') or '#808080'
            for me in load(f'{ROOT}/models/{k}.glb'):
                me=me.copy();me.materials.clear();me.materials.append(cmat(m['atlas'],col));o=bpy.data.objects.new(k,me);h=pose.get('hinge',{}).get(k);M=PM[m['weld']]@Matrix.Translation(Vector(c.get('shift',{}).get(n,(0,0,0))))
                if h:
                    pv=Vector((h[1],h[2],-1.0));M=M@Matrix.Translation(pv)@Matrix.Rotation(math.radians(h[0]),4,'X')@Matrix.Translation(-pv)
                o.matrix_world=M;bpy.context.collection.objects.link(o)
BP=['Torso','LeftArm','LeftLeg','RightArm','RightLeg','Head'];_b=load(ROOT+'/src/glb/body_hp.glb');BODY=[]
for part in BP:   # match body meshes to parts by centre
    best=min(_b,key=lambda me:(sum((Vector(v) for v in [q.co for q in me.vertices]),Vector())/len(me.vertices)-Vector(CENT[part])).length);m2=best.copy();m2.transform(Matrix.Translation(-Vector(CENT[part])));m2.shade_smooth() if part=='Head' else None;BODY.append(m2)
def light(loc,to,e,size,col):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
for sh in J['shots']:
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    for c in sh['chars']:char(c)
    cx=sh.get('focus',(0,0,2.6));w=bpy.data.worlds.get('w') or bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');bg.inputs[0].default_value=(.50,.58,.70,1);bg.inputs[1].default_value=.55
    k=sh.get('lk',1.)
    s=sh.get('spread',1.);light((-6*s,-9,9),cx,1150*k*s,4,(1,.94,.85));light((8*s,-6,4),cx,330*k*s,6,(.75,.86,1));light((5*s,8,8),cx,1300*k*s,3,(1,.9,.78));light((-6*s,8,6),cx,800*k*s,3,(.7,.85,1))
    # backdrop
    me=bpy.data.meshes.new('bg');R=60;pr=[(-20,0),(9,0)]+[(9+5*math.sin(t*math.pi/16),5-5*math.cos(t*math.pi/16)) for t in range(1,9)]+[(14,40)];me.from_pydata([(x,y,z) for y,z in pr for x in(-R,R)],[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pr)-1)]);me.shade_smooth();o=bpy.data.objects.new('bg',me);me.materials.append(plain('bg'+sh.get('bg',''),tuple(sh.get('bgc',(.40,.42,.45))),.9));bpy.context.collection.objects.link(o)
    cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);bpy.context.collection.objects.link(co);sc.camera=co;cam.lens=sh.get('lens',70);co.location=sh['cam'];co.rotation_euler=(Vector(cx)-Vector(sh['cam'])).to_track_quat('-Z','Y').to_euler()
    sc.render.resolution_x,sc.render.resolution_y=sh['res'];sc.render.filepath=f"{ROOT}/renders/{sh['out']}";sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=92;bpy.ops.render.render(write_still=True);print('SHOT',sh['out'])

