# Kerb kit for Leaf's paths: separate hewn stones, each mapped INSIDE one painted stone of hd/stone_color.png (KR_MossRock).
# Units: 1 = 1 stud. x = along the kerb, z(blender) = up. Exports kerbkit.glb and a preview.
import bpy, math, random, sys, os
D=os.path.dirname(os.path.abspath(__file__)); TEX=os.path.join(D,'..','hd','stone_color.png')
PX=1024
# usable rectangles inside painted stones (px, y down)
C=[(82,122,208,215),(240,112,398,212),(535,36,692,118),(718,16,880,96),(448,352,622,446),(640,362,806,456),(497,468,642,566),(222,460,346,562),
   (24,462,196,560),(286,574,444,674),(218,690,352,796),(676,674,802,794),(826,682,996,784),(24,690,192,790),(96,812,264,922),(284,814,434,910),
   (438,788,574,888),(774,800,924,890),(168,944,340,1010),(368,924,524,1016),(708,900,850,996),(120,578,272,680),(830,566,966,662),(790,120,962,205)]
rnd=random.Random(7)
def stone(V,F,U,K,x0,x1,w,h,bev,bot,cell,jit=.03,top=0.,round_x=0):
    """one stone: rings base, shoulder, lip, crown; adds verts/faces/uvs/colours"""
    cx=(x0+x1)/2; L=x1-x0; b=len(V)
    j=lambda a=jit:rnd.uniform(-a,a)
    # taper: ends not perfectly square
    sk=[j(.05),j(.05)]
    rings=[(0.,0.,bot,.5),(0.,0.,h-bev,.86),(bev*.38,bev*.38,h-bev*.3,1.),(bev*1.25,bev*1.25,h,1.)]
    cj=[(j(),j(.02),j(.02)) for _ in range(4)]
    for ri,(ix,iw,z,c) in enumerate(rings):
        for k,(sx,sy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
            x=cx+sx*(L/2-ix)+ (sk[0] if sx<0 else sk[1])*sy*(1 if ri else 1)
            x=min(max(x,x0+ix*.6),x1-ix*.6)
            y=sy*(w/2-iw)+ (cj[k][1] if ri else 0)
            zz=z+top+(cj[k][2] if ri==3 else cj[k][2]*.6 if ri==2 else 0) if ri else z
            V.append((x,y,zz)); K.append(c)
    X0,Y0,X1,Y1=cell; cw,ch=(X1-X0)/64,(Y1-Y0)/64
    s=min(1.,cw/(L+.02),ch/(w+.02)); mx,my=(X0+X1)/2/64,(Y0+Y1)/2/64
    fl=rnd.choice((-1,1))
    def uv(x,y): return ((mx+(x-cx)*s*fl)*64/PX, 1-(my+y*s)*64/PX)
    def quad(a,bb,c,d,kind):
        F.append((a,bb,c,d)); r=[]
        for i in (a,bb,c,d):
            x,y,z=V[i]
            if kind=='t': r.append(uv(x,y))
            elif kind=='s': # long side: fold inwards
                sy=1 if y>0 else -1; r.append(uv(x,sy*(w/2-(h+top-z)*.9)))
            else:
                sx=1 if x>cx else -1; r.append(uv(cx+sx*(L/2-(h+top-z)*.9),y))
        U.append(r)
    for r in range(3):
        for k in range(4):
            k2=(k+1)%4; a,b2,c,d=b+r*4+k,b+r*4+k2,b+(r+1)*4+k2,b+(r+1)*4+k
            quad(a,b2,c,d,'t' if r==2 else ('s' if k in(0,2) else 'e'))
    quad(b+12,b+13,b+14,b+15,'t')
objs=[]
def make(name,stones,x):
    V,F,U,K=[],[],[],[]
    for s in stones: stone(V,F,U,K,**s)
    m=bpy.data.meshes.new(name); m.from_pydata(V,[],F); m.update()
    ul=m.uv_layers.new(name='UVMap'); col=m.color_attributes.new('Col','BYTE_COLOR','CORNER')
    for p,us in zip(m.polygons,U):
        for li,u in zip(p.loop_indices,us):
            ul.data[li].uv=u; c=K[m.loops[li].vertex_index]; col.data[li].color_srgb=(c,c,c,1)
    m.color_attributes.active_color=col; m.materials.append(MAT)
    o=bpy.data.objects.new(name,m); bpy.context.collection.objects.link(o); o['px']=x; objs.append(o)
    print(name,'tris',sum(len(p.vertices)-2 for p in m.polygons),'dim',[round(v,3) for v in o.dimensions])
bpy.ops.wm.read_factory_settings(use_empty=True)
MAT=bpy.data.materials.new('stone'); MAT.use_nodes=True; nt=MAT.node_tree; bs=nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value=.9
im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(TEX)
vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; mix=nt.nodes.new('ShaderNodeMixRGB'); mix.blend_type='MULTIPLY'; mix.inputs[0].default_value=1
nt.links.new(im.outputs[0],mix.inputs[1]); nt.links.new(vc.outputs[0],mix.inputs[2]); nt.links.new(mix.outputs[0],bs.inputs['Base Color'])
order=list(range(len(C))); rnd.shuffle(order); ci=[0]
def cell():
    c=C[order[ci[0]%len(C)]]; ci[0]+=1; return c
def run(name,n,w,h,bev,L=2.2,var=.16,gap=.02):
    cuts=[0]+[L*i+rnd.uniform(-var,var)*L for i in range(1,n)]+[L*n]
    return [dict(x0=cuts[i]-L*n/2+gap,x1=cuts[i+1]-L*n/2-gap,w=w,h=h,bev=bev,bot=0,cell=cell(),top=rnd.uniform(-.03,.02)) for i in range(n)]
# heights: 0.9 high, about half is under the ground
for i in range(4): make('Run3_%d'%(i+1),run('r',3,1.4,.9,.11),0)
for i in range(2): make('Run2_%d'%(i+1),run('r',2,1.4,.9,.11),0)
make('Run1_1',run('r',1,1.4,.9,.11),0)
for i in range(2): make('Corner_%d'%(i+1),[dict(x0=-.85,x1=.85,w=1.7,h=.97,bev=.13,bot=0,cell=(C[10],C[8])[i],jit=.02)],0)
for i in range(2): make('End_%d'%(i+1),[dict(x0=-.75,x1=.75,w=1.6,h=.97,bev=.2,bot=0,cell=(C[15],C[6])[i],jit=.02)],0)
for i in range(3): make('Band3_%d'%(i+1),run('b',3,1.2,.4,.045,var=.18),0)
make('Band1_1',run('b',1,1.2,.4,.045),0)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(D,'kerbkit.glb'),export_format='GLB',use_selection=True,export_yup=True,export_materials='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=True)
# preview
for i,o in enumerate(objs): o.location=((i%4)*8,-(i//4)*3.2,0)
sc=bpy.context.scene; cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam
cam.location=(12,-22,17); cam.rotation_euler=(math.radians(46),0,0); cam.data.lens=33
s=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); s.data.energy=3.5; s.rotation_euler=(.8,.5,0); sc.collection.objects.link(s)
sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; sc.world.node_tree.nodes['Background'].inputs[1].default_value=.5
sc.render.engine='BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_WORKBENCH'
sc.render.resolution_x=1300; sc.render.resolution_y=700; sc.render.filepath=os.path.join(D,'kerbkit_preview.png'); bpy.ops.render.render(write_still=True)
