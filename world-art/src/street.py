"""blender -b --python street.py -- <before|after>_<day|dusk>[,..] [scale%]
Unit = 1 stud. 'before' and 'after' share every blocky part, the camera and the light; 'after' only swaps materials and adds props."""
import bpy, sys, os, math, random
from mathutils import Vector, Matrix
W=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(W,'..','materials'); av=sys.argv[sys.argv.index('--')+1:]
jobs=av[0].split(','); PC=int(av[1]) if len(av)>1 else 100
SPT={'old_timber':8,'old_timber_h':8,'charred_timber':8,'charred_timber_h':8,'plaster_clean':14,'plaster_stained':14,'clay_tiles':9,'thatch':10,'cobble_dry':10,'cobble_wet':10,'packed_dirt':16,'mud':16,'grass':12,'moss_rock':16,'cliff_rock':40,'sand':16,'snow':18,'dark_iron':6,'paper_screen':6}
def srgb(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/3294 for i in(0,2,4))+(1,)
L={ # sun energy, colour, elevation, azimuth | sky top, horizon, strength | fog colour, distance | lamp power, glow | exposure
 'day':dict(sun=6.5,sc=(1,.88,.70),el=50,az=-38,top='4f86bd',hor='cfdde4',ws=1.25,fog='b4c4cf',fd=300,lamp=0,glow=.12,win=.05,ex=.95),
 'dusk':dict(sun=.75,sc=(.62,.70,1),el=30,az=40,top='32487a',hor='9a86a0',ws=.75,fog='5a628a',fd=190,lamp=750,glow=1.25,win=.9,ex=1.0)}
def run(job):
    mode,tod=job.split('_'); A=mode=='after'; Lt=L[tod]; random.seed(7)
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; cache={}; tris=[0,0]
    def base(name,glow=0):
        m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; bs=nt.nodes['Principled BSDF']; bs.inputs['Specular IOR Level'].default_value=.4; return m,nt,bs
    def im(nt,p,cs):
        n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); n.image.colorspace_settings.name=cs; return n
    def tint(nt,out,bs,emis=0):
        oi=nt.nodes.new('ShaderNodeObjectInfo'); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; nt.links.new(out,mx.inputs[6]); nt.links.new(oi.outputs['Color'],mx.inputs[7]); nt.links.new(mx.outputs[2],bs.inputs['Base Color'])
        if emis: nt.links.new(mx.outputs[2],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=emis
    def pbr(name,folder,emis=0,nstr=1):
        k=(name,emis)
        if k in cache: return cache[k]
        m,nt,bs=base(name); f=f'{M}/{folder}/{folder}_'; tint(nt,im(nt,f+'color.png','sRGB').outputs[0],bs,emis)
        nt.links.new(im(nt,f+'roughness.png','Non-Color').outputs[0],bs.inputs['Roughness'])
        if folder in('dark_iron','atlas_a'): nt.links.new(im(nt,f+'metalness.png','Non-Color').outputs[0],bs.inputs['Metallic'])
        nm=nt.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=nstr; nt.links.new(im(nt,f+'normal.png','Non-Color').outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],bs.inputs['Normal']); cache[k]=m; return m
    def plain(kind='s',emis=0):   # stand-in for a stock Roblox material: part colour with faint fine grain
        k=('plain'+kind,emis)
        if k in cache: return cache[k]
        m,nt,bs=base(k[0]); n=nt.nodes.new('ShaderNodeTexNoise'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['UV'],n.inputs['Vector']); sc_,lo={'s':(1.2,.93),'g':(9,.62),'d':(6,.72),'w':(3,.85)}[kind]; n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=4
        r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value=lo; r.inputs[4].default_value=2-lo; nt.links.new(n.outputs[0],r.inputs[0]); tint(nt,r.outputs[0],bs,emis); bs.inputs['Roughness'].default_value=.8; cache[k]=m; return m
    col=sc.collection
    def mesh(name,vs,fs,mat,color,spt,loc=(0,0,0),rot=(0,0,0),off=None):
        me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.update(); uv=me.uv_layers.new().data; o0,o1=off or(random.random(),random.random())
        for p in me.polygons:
            n=p.normal; k=max(range(3),key=lambda i:abs(n[i]))
            for li in p.loop_indices: q=me.vertices[me.loops[li].vertex_index].co; u,v=[(q.y,q.z),(q.x,q.z),(q.x,q.y)][k]; uv[li].uv=(u/spt+o0,v/spt+o1)
        ob=bpy.data.objects.new(name,me); ob.location=loc; ob.rotation_euler=[math.radians(a) for a in rot]; ob.color=srgb(color); me.materials.append(mat); col.objects.link(ob); return ob
    def cube(sx,sy,sz): a,b,c=sx/2,sy/2,sz/2; return [(x,y,z) for z in(-c,c) for x,y in((-a,-b),(a,-b),(a,b),(-a,b))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    # part(): size, centre, old colour + stock kind, new material + tint. The same part is used in both versions.
    def part(s,c,old,new,rot=(0,0,0),geo=None,off=None):
        vs,fs=geo or cube(*s)
        if A and new:
            n,t=(new+('ffffff',))[:2] if isinstance(new,tuple) else (new,'ffffff'); return mesh(n,vs,fs,pbr(n,n),t,SPT[n],c,rot,off)
        return mesh('p',vs,fs,plain(old[1] if len(old)>1 else 's',old[2] if len(old)>2 else 0),old[0],1,c,rot,off)
    if A:
        with bpy.data.libraries.load(W+'/props.blend') as(s,d): d.collections=list(s.collections)
        protos={c.name:list(c.objects) for c in d.collections}
    def prop(n,x,y,z=0,rz=0,s=1,color='ffffff',glow=None,rx=0,ry=0):
        if not A: return
        MW=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(ry),4,'Y')@(Matrix.Scale(s,4) if not isinstance(s,tuple) else Matrix.Diagonal((*s,1)))
        for o in protos[n]:
            q=o.copy(); col.objects.link(q); q.matrix_world=MW; g=o.name.split('.')[0].rsplit('_',1)[-1]; q.color=srgb(color) if g=='cloth' or n in('weeds','eave_trim','roof_ridge','ridge_end') else(1,1,1,1)
            e=0
            if g=='glow': e=glow if glow is not None else Lt['glow']; q.color=srgb('ffc27a' if n=='lantern' else 'ff9f50')
            for i in range(len(q.material_slots)):
                q.material_slots[i].link='OBJECT'; q.material_slots[i].material=pbr(f'at{o.data.materials[i].name[5]}','atlas_'+o.data.materials[i].name[5].lower(),e)
            o.data.calc_loop_triangles(); tris[0]+=len(o.data.loop_triangles); tris[1]+=1
    def lamp(x,y,z,p,c=(1,.62,.30),r=.4):
        if p<=0: return
        l=bpy.data.lights.new('l','POINT'); l.energy=p; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); o.location=(x,y,z); col.objects.link(o)
    PL=('b7a78c',); WD=('4a3328','w'); RF=('5d3f33','w'); ST=('77707c',)
    # ground
    part((300,300,2),(0,60,-1.02),('4c6b2e','g'),('grass','e6ead2')); part((17,170,.3),(0,45,-.10),('a86f42','d'),('cobble_dry' if tod=='day' else 'cobble_wet','fff8ee'),off=(.2,.1))
    for sx in(-1,1): part((4.6,170,.2),(sx*10.6,45,-.06),('9a6a42','d'),('packed_dirt','d8cdbf'),off=(.3*sx,.4))
    # houses
    def house(side,y,Ln,wallm='plaster_stained',wall='f6ead6',timber='old_timber',roof='clay_tiles',rt='dca890',H=9,feat=()):
        D=14; x0=side*12.6; cx=side*(12.6+D/2); f=-side   # f: direction the front faces along x
        part((D,Ln,H),(cx,y,H/2),PL,(wallm,wall))
        for yy in(y-Ln/2,y+Ln/2):
            for xx in(x0,x0+side*D): part((1.5,1.5,H),(xx,yy,H/2),WD,(timber,'b9a698'))
        part((.7,Ln-1.4,.8),(x0+f*.12,y,H-.4),WD,(timber+'_h','a89484'),)
        for yy in(y-Ln/2-.12,y+Ln/2+.12): part((D-1.4,.7,.8),(cx,yy,H-.4),WD,(timber+'_h','a89484'))
        hs=D/2+2.2; rise=5.6; sl=math.hypot(hs,rise); an=math.degrees(math.atan2(rise,hs)); RL=Ln+4
        for q in(-1,1): # roof slabs, local x along the ridge, local y up the slope
            part((RL,sl,.6),(cx+q*hs/2,y,H+rise/2+.1),RF,(roof,rt),geo=None,rot=(0,0,0)).matrix_world=Matrix.Translation((cx+q*hs/2,y,H+rise/2+.1))@Matrix.Rotation(math.radians(90*q),4,'Z')@Matrix.Rotation(math.radians(an),4,'X')
        g=D/2; gz=rise*(g/hs)
        for yy in(y-Ln/2+.35,y+Ln/2-.35): part(None,(cx,yy,H),PL,(wallm,wall),geo=([(-g,-.35,0),(g,-.35,0),(0,-.35,gz+1),(-g,.35,0),(g,.35,0),(0,.35,gz+1)],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]))
        for yy in(y-Ln/2-.1,y+Ln/2+.1): part((.8,.6,gz+.8),(cx,yy,H+gz/2),WD,(timber,'a89484'))
        rz=90*(-side)
        def window(yy,z=4.9):
            part((.5,3.2,3.6),(x0+f*.05,yy,z),('38455f' if tod=='day' else '8a5348',),None)
            if not A:
                for a,b in((3.6,0),): part((.7,.35,3.9),(x0+f*.1,yy-1.7,z),WD,None); part((.7,.35,3.9),(x0+f*.1,yy+1.7,z),WD,None); part((.7,3.7,.35),(x0+f*.1,yy,z+1.9),WD,None); part((.9,3.9,.35),(x0+f*.15,yy,z-1.9),WD,None); part((.65,.25,3.6),(x0+f*.1,yy,z),WD,None); part((.65,3.4,.25),(x0+f*.1,yy,z),WD,None)
            prop('window_lattice',x0+f*.30,yy,z-1.9,rz,glow=Lt['win'])
        def door(yy,c=None):
            part((.5,4.0,6.6),(x0+f*.05,yy,3.3),('3c2a22','w'),('old_timber','8d7768'));
            for e in(-2.2,2.2): part((.7,.5,7),(x0+f*.12,yy+e,3.5),WD,(timber,'a08b7b'))
            part((.7,5,.6),(x0+f*.12,yy,7.0),WD,(timber+'_h','a08b7b'))
            if c: prop('door_curtain',x0+f*.75,yy,6.75,rz,(.95,1,1.15),c)
        for k,yy,*r in feat:
            if k=='w': window(y+yy)
            if k=='d': door(y+yy,*r)
        if A:
            n=round(RL/4.5); s=RL/4.5/n
            for i in range(n):
                yy=y-RL/2+(i+.5)*RL/n; prop('eave_trim',cx-side*(hs+.02),yy,H+.02,rz,(s,1,1),rt); prop('roof_ridge',cx,yy,H+rise+.05,90,(s,1.1,1.15),rt)
            prop('ridge_end',cx,y-RL/2-.05,H+rise,0,1.25,rt); prop('ridge_end',cx,y+RL/2+.05,H+rise,180,1.25,rt)
            for yy in(y-Ln/2+.0,y+Ln/2-.0): prop('beam_end',x0+f*.72,yy,H-.25,rz,(1,.85,1))
            # skirt: stone footing + board wainscot, 0.2 studs proud of the wall
            if roof=='clay_tiles':
                segs=[-Ln/2]+sorted(sum([[yy-2.5,yy+2.5] for k,yy,*r in feat if k=='d'],[]))+[Ln/2]
                for a,b in zip(segs[::2],segs[1::2]):
                    if b-a>1.6: part((.35,b-a-.9,1.7),(x0+f*.12,y+(a+b)/2,1.4),WD,(timber,'cdbdae')); part((.7,b-a-.2,.7),(x0+f*.2,y+(a+b)/2,.3),ST,('moss_rock','d6d2cc'))
            part((.35,Ln*0+.35,H-1),(x0+f*.1,y+Ln*.17,H/2),WD,(timber,'a08b7b'))
    IND='6f7f9c'; RED='a85c4c'; OCH='b89058'
    house(-1,-6,17,feat=(('w',5.2),('d',-1.2,IND)))
    house(1,-4,19,wall='efe3cf',rt='cf9c88',feat=(('w',-4.6),('d',1.6,RED),('w',6.6)))
    house(-1,18,20,wallm='plaster_clean',wall='ead9bf',rt='c99a80',feat=(('w',-6.3),('w',-.8),('d',5.4,OCH)))
    house(1,22,20,wallm='plaster_clean',wall='f2e4cc',rt='dca890',feat=(('d',-5.8,IND),('w',.6),('w',6.2)))
    house(-1,44,20,timber='charred_timber',wall='cfc3b2',rt='8f7e78',feat=(('d',-4,),('w',4)))
    house(1,47,18,roof='thatch',rt='e6dccb',feat=(('w',-4),('d',3,OCH)))
    house(-1,68,18,feat=(('w',0),)); house(1,70,18,wallm='plaster_clean',feat=(('w',0),))
    # end-of-street hall
    part((26,12,12),(0,98,6),PL,('plaster_stained','e6dac6')); part((30,9.4,.7),(0,93.2,14.6),RF,('clay_tiles','c99a86'),rot=(38,0,0))
    for xx in(-13,-4.5,4.5,13): part((1.5,1.5,12),(xx,91.9,6),WD,('old_timber','b9a698'))
    if A:
        for i in range(7): prop('eave_trim',-13.5+4.5*i,89.5,11.8,0,1,'c99a86'); prop('roof_ridge',-13.5+4.5*i,97,17.5,0,1.2,'c99a86')
        for xx in(-8.5,8.5): prop('window_lattice',xx,91.8,4.5,0,1.15,glow=Lt['win'])
        prop('door_curtain',0,91.4,8.2,0,1.6,IND)
    # stone lanterns (old: stacked blocks; new: one mesh on the same footprint)
    for sx in(-1,1):
        for y in(-9.5,8.5,33,58):
            x=sx*8.6
            if not A:
                for s,z in(((2.4,2.4,.7),.35),((1.4,1.4,2.3),1.8),((2.0,2.0,.5),3.15),((1.5,1.5,1.1),3.9),((2.9,2.9,.4),4.6),((1.1,1.1,.5),5.0)): part(s,(x,y,z),ST if z not in(4.6,) else('3a3540',),None)
                for d in((.8,0),(-.8,0),(0,.8),(0,-.8)): part((.95 if d[0]==0 else .1,.95 if d[1]==0 else .1,.8),(x+d[0]*.98,y+d[1]*.98,3.9),('f4f2c4','s',Lt['glow']*.9+.4),None)
            prop('stone_lantern',x,y,0,random.choice((0,3,-4)),1.0)
            lamp(x-sx*1.5,y,3.8,Lt['lamp']*.35)
    # existing loose props, blocky before, kit after
    for x,y,s,r in((-9.9,3.0,1.0,12),(9.9,-1.0,1.0,-8),(10.1,33.5,1.15,20)):
        if not A: part((2.4*s,)*3,(x,y,1.2*s),('6b4632','w'),None,rot=(0,0,r))
        prop('crate',x,y,0,r,s)
    prop('crate',-9.6,3.2,2.4,-20,.72); prop('rope_coil',10,-1,2.42,40,.8)
    for x,y in((-10.3,5.6),(-9.0,6.0),(10.3,1.6),(10.2,17.2),(-10.4,27.6),(-10.2,31),(10.4,38)): prop('barrel',x,y,0,random.uniform(0,90),random.uniform(.9,1.05))
    for y in(29.6,): prop('fence',-10.6,y+4.5,0,90)
    if not A: part((.3,6,2.6),(-10.6,34,1.3),('5a3b2c','w'),None)
    prop('awning',11.6,26,1.0,-90,(1,.72,.93),RED); prop('awning',-11.6,21.5,1.0,90,(.9,.62,.93),OCH)
    prop('sign_board_a',12.0,3.9,8.1,-90,1.05); prop('sign_board_b',-12.0,10.0,8.1,90,1.05); prop('sign_board_d',12.0,30.6,8.1,-90,1.05); prop('sign_board_c',-12,-8.6,8.1,90,1.05)
    for x,y,s,r in((-9.8,41,1.25,30),(-10.6,46,1.0,120),(-7.6,38.6,.5,10),(9.8,-7.4,.45,60)): prop('rubble',x,y,-.05,r,s)
    # lantern lines over the street
    for y in(12.5,36,60):
        prop('rope_span',0,y,9.6,0,(1.52,1,1))
        for t in(-.62,-.2,.24,.66):
            z=9.6-1.6*(1-t*t)-1.93*1.05; prop('lantern',t*10.6,y,z,random.uniform(0,90),1.05); lamp(t*10.6,y-.2,z+.4,Lt['lamp']*.55 if A else 0)
    for side,y in((-1,-3.6),(1,-6.8),(1,12.9),(-1,26.2)): prop('lantern',side*10.9,y,5.9,20,.95); lamp(side*9.9,y,6.0,Lt['lamp']*.45 if A else 0)
    rnd=random.Random(3)
    for i in range(54):
        s=rnd.choice((-1,1)); y=rnd.uniform(-15,62); x=s*(12.1+rnd.uniform(-.5,.3)) if i%3 else s*rnd.uniform(8.3,9.0); prop('weeds',x,y,-.05,rnd.uniform(0,360),rnd.uniform(.5,1.0),rnd.choice(('ffffff','e8e0b8','d4e0c0')))
    # power of place: trees and cliffs, unchanged blocks
    for x,y,h in((-34,64,26),(36,78,30),(-26,96,24),(30,104,28),(-44,30,28)):
        part((2.2,2.2,h),(x,y,h/2),('5b4550','w'),('old_timber','8f7b70'))
        for i in range(6): part((rnd.uniform(9,17),rnd.uniform(9,15),rnd.uniform(2.6,4.4)),(x+rnd.uniform(-6,6),y+rnd.uniform(-5,5),h+rnd.uniform(-7,3)),('3f6b4c','g'),('grass','b9cdb0'),rot=(rnd.uniform(-9,9),rnd.uniform(-9,9),rnd.uniform(0,90)))
    for x,y,s in((-75,150,(70,40,62)),(-10,175,(80,40,48)),(62,150,(60,40,76)),(-100,90,(40,90,54)),(104,84,(40,100,60))): part(s,(x,y,s[2]/2-1),('7d7488',),('cliff_rock','cfc6c6'))
    # R6 figure for scale
    for s,c,h in(((2,1,2),(0,0,3),'3d4a3a'),((1,1,2),(-1.52,0,3),'2b2f3a'),((1,1,2),(1.52,0,3),'2b2f3a'),((1,1,2),(-.51,.15,1),'23262f'),((1,1,2),(.51,-.15,1),'23262f'),((1.2,1.2,1.2),(0,0,4.62),'d8a985'),((1.34,1.34,.62),(0,-.02,5.05),'2a2220'),((1.36,1.36,.24),(0,0,4.66),'39456b')):
        o=part(s,(c[0]-3.4,c[1]-9.5,c[2]+.05),(h,),None); bv=o.modifiers.new('b','BEVEL'); bv.width=.09; bv.segments=3
    # light, sky, fog (fog sits in every material, like Roblox Atmosphere)
    s=bpy.data.lights.new('sun','SUN'); s.energy=Lt['sun']; s.color=Lt['sc']; s.angle=math.radians(1.2); so=bpy.data.objects.new('sun',s); so.rotation_euler=(math.radians(90-Lt['el']),0,math.radians(Lt['az'])); col.objects.link(so)
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); rp.color_ramp.elements[0].color=srgb(Lt['hor']); rp.color_ramp.elements[0].position=.02; rp.color_ramp.elements[1].color=srgb(Lt['top']); rp.color_ramp.elements[1].position=.55; bg.inputs[1].default_value=Lt['ws']
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        nt=m.node_tree; o=next((n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'),None); bs=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if not o or not bs: continue
        cd=nt.nodes.new('ShaderNodeCameraData'); a=nt.nodes.new('ShaderNodeMath'); a.operation='DIVIDE'; a.inputs[1].default_value=Lt['fd']; p=nt.nodes.new('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=1.4; e=nt.nodes.new('ShaderNodeMath'); e.operation='MULTIPLY'; e.inputs[1].default_value=-1; x=nt.nodes.new('ShaderNodeMath'); x.operation='EXPONENT'; r=nt.nodes.new('ShaderNodeMath'); r.operation='SUBTRACT'; r.inputs[0].default_value=1
        for u,v in((cd.outputs[1],a),(a.outputs[0],p),(p.outputs[0],e),(e.outputs[0],x)): nt.links.new(u,v.inputs[0])
        nt.links.new(x.outputs[0],r.inputs[1]); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=srgb(Lt['fog']); em.inputs[1].default_value=Lt['ws']; mx=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(r.outputs[0],mx.inputs[0]); nt.links.new(bs.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); col.objects.link(cam); cam.data.lens=24; cam.location=(.8,-25.5,7.8); cam.rotation_euler=(math.radians(87.5),0,math.radians(1.5)); sc.camera=cam
    sc.render.engine='BLENDER_EEVEE'; ev=sc.eevee; ev.taa_render_samples=48; ev.use_raytracing=True; ev.shadow_pool_size='1024'
    try: ev.use_fast_gi=True; ev.fast_gi_method='AMBIENT_OCCLUSION_ONLY' if False else ev.fast_gi_method
    except Exception as ex: print(ex)
    sc.render.resolution_x=1920; sc.render.resolution_y=1080; sc.render.resolution_percentage=PC; sc.view_settings.view_transform='AgX'
    for lk in('AgX - Punchy','Punchy','AgX - Medium High Contrast','Medium High Contrast'):
        try: sc.view_settings.look=lk; break
        except TypeError: pass
    sc.view_settings.exposure=Lt['ex']; sc.render.image_settings.file_format='PNG'; sc.render.filepath=f'{W}/raw/{job}.png'; bpy.ops.render.render(write_still=True); print('RENDER',job,'prop tris',tris[0],'prop meshes',tris[1],'objects',len(bpy.data.objects))
for j in jobs: run(j)
