"""Film stage in the look of the game: a day in Leaf with the project's own cobble, plaster, timber and tile materials. Only for the film."""
from rkit import *
import rkit
G="C:/Users/matvo/Documents/Claude Game/"; MAT=G+"world-art/ready/"; U=.36      # one stud in metres
def pbr(name,png=None,scale=1.,col=(1,1,1),rough=.9,uv=False,sat=1.,val=1.,normal=None,flash=False,nstr=.8):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; b=t.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=rough; b.inputs["Specular IOR Level"].default_value=.15
    if png:
        x=t.nodes.new("ShaderNodeTexImage"); x.image=bpy.data.images.load(png,check_existing=True); x.extension="REPEAT"
        if not uv:
            g=t.nodes.new("ShaderNodeNewGeometry"); k=t.nodes.new("ShaderNodeVectorMath"); k.operation="SCALE"; k.inputs[3].default_value=scale; t.links.new(g.outputs["Position"],k.inputs[0]); t.links.new(k.outputs[0],x.inputs[0]); x.projection="BOX"; x.projection_blend=.1
        h=t.nodes.new("ShaderNodeHueSaturation"); h.inputs["Saturation"].default_value=sat; h.inputs["Value"].default_value=val; t.links.new(x.outputs[0],h.inputs["Color"]); mx=t.nodes.new("ShaderNodeVectorMath"); mx.operation="MULTIPLY"; mx.inputs[1].default_value=col; t.links.new(h.outputs[0],mx.inputs[0]); t.links.new(mx.outputs[0],b.inputs["Base Color"])
        if normal and not uv:
            y=t.nodes.new("ShaderNodeTexImage"); y.image=bpy.data.images.load(normal,check_existing=True); y.image.colorspace_settings.name="Non-Color"; y.projection="BOX"; t.links.new(k.outputs[0],y.inputs[0]); nm=t.nodes.new("ShaderNodeNormalMap"); nm.inputs[0].default_value=nstr; t.links.new(y.outputs[0],nm.inputs[1]); t.links.new(nm.outputs[0],b.inputs["Normal"])
    else: b.inputs["Base Color"].default_value=tuple(col)+(1,)
    if flash:
        a=t.nodes.new("ShaderNodeAttribute"); a.attribute_type="OBJECT"; a.attribute_name="flash"; b.inputs["Emission Color"].default_value=(1.,.72,.36,1); t.links.new(a.outputs["Fac"],b.inputs["Emission Strength"])
    return m
def glow(name,col,st): n=NT(name); return n.emit(col,st)
def box(name,lo,hi,m,rot=None):
    b=bmesh.new(); bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=[h-l for l,h in zip(lo,hi)],verts=b.verts); c=[(h+l)/2 for l,h in zip(lo,hi)]
    me=bpy.data.meshes.new(name); b.to_mesh(me); b.free(); me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.matrix_world=Matrix.Translation(c)@(Euler([math.radians(a) for a in rot]).to_matrix().to_4x4() if rot else Matrix.Identity(4)); return o
def village(s):
    c=lambda f:(MAT+f"{f}/{f}_color.png"); nrm=lambda f:(MAT+f"{f}/{f}_normal.png")
    cob=pbr("cobble",c("cobble_dry"),.30,(1.18,1.0,.78),.95,normal=nrm("cobble_dry"),sat=1.1,val=1.25,nstr=1.); plas=pbr("plaster",c("plaster_clean"),.22,(1.,.93,.80),.95,val=1.45,sat=.8); wood=pbr("timber",c("old_timber"),.45,(.62,.36,.22),.9,sat=1.1); tile=pbr("tile",c("clay_tiles"),.32,(1.05,.55,.42),.8,sat=1.1,normal=nrm("clay_tiles")); red=pbr("redwood",c("old_timber"),.6,(.72,.12,.09),.85); warm=glow("paper",(1.,.72,.36),1.0); lan=pbr("lantern",None,col=(.75,.035,.02),rough=.6); lan.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(1.,.10,.03,1); lan.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.45; leaf=pbr("leaves",MAT+"grass/grass_color.png",.5,(.55,.95,.45),.95); trunk=pbr("trunk",c("old_timber"),.3,(.55,.36,.26),.95)
    box("ground",(-60,-30,-.2),(60,60,0),cob); r=random.Random(3)
    def house(x0,x1,y,h):
        box("wall",(x0,y,0),(x1,y+6,h),plas); n=max(2,int((x1-x0)/1.7))
        for i in range(n+1): x=lerp(x0,x1,i/n); box("post",(x-.09,y-.08,0),(x+.09,y+.02,h),wood)
        for z in(.12,2.55,h-.1): box("beam",(x0,y-.10,z-.09),(x1,y,z+.09),wood)
        for i in range(n):
            a,b=lerp(x0,x1,(i+.18)/n),lerp(x0,x1,(i+.82)/n); z0=.95 if i%3 else .1
            if r.random()<.75:
                box("win",(a,y-.03,z0),(b,y-.02,2.1),warm if r.random()<.45 else wood)
                for q in(0,.33,.66,1): box("bar",(lerp(a,b,q)-.02,y-.06,z0),(lerp(a,b,q)+.02,y-.03,2.1),wood)
            if h>4: box("win2",(a,y-.03,3.35),(b,y-.02,4.25),red if r.random()<.5 else warm)
        box("counter",(x0+.3,y-.75,0),(x0+(x1-x0)*.45,y-.2,.92),red); box("awn",(x0-.3,y-1.45,2.62),(x1+.3,y+.35,2.72),tile,rot=(17,0,0)); box("fascia",(x0-.3,y-1.42,2.30),(x1+.3,y-1.34,2.44),wood); box("roof",(x0-.5,y-1.5,h+.2),(x1+.5,y+3.4,h+.36),tile,rot=(26,0,0))
    house(-11.5,-3.6,8.2,5.4); house(-3.0,4.4,9.6,3.0); house(5.0,13.5,8.4,5.2)
    for i in range(26):      # trees behind the roofs
        x=-24+i*1.95+r.uniform(-.6,.6); y=r.uniform(17,28); z=r.uniform(5.5,10.5); b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=3,radius=1)
        for v in b.verts: v.co*=1+.16*math.sin(v.co.x*5+i)*math.cos(v.co.z*6+i)
        me=bpy.data.meshes.new("crown"); b.to_mesh(me); b.free(); me.materials.append(leaf); o=bpy.data.objects.new("crown",me); s.collection.objects.link(o); o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Diagonal((r.uniform(2.2,3.6),2.4,r.uniform(1.5,2.6),1)); box("trunk",(x-.35,y-.3,0),(x+.35,y+.3,z),trunk)
    for i in range(13):      # string of lanterns
        x=-7.2+i*1.2; z=4.05+.0077*x*x; b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=16,v_segments=10,radius=.23); me=bpy.data.meshes.new("lan"); b.to_mesh(me); b.free(); me.materials.append(lan); o=bpy.data.objects.new("lan",me); s.collection.objects.link(o); o.location=(x,6.0,z-.28); box("cap",(x-.09,5.91,z-.03),(x+.09,6.09,z+.02),wood)
        if i<12: box("string",(x,5.99,z-.01),(x+1.22,6.01,z+.01),wood)
    w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); o=t.nodes.new("ShaderNodeOutputWorld"); b=t.nodes.new("ShaderNodeBackground"); tc=t.nodes.new("ShaderNodeTexCoord"); sp=t.nodes.new("ShaderNodeSeparateXYZ"); q=t.nodes.new("ShaderNodeValToRGB"); t.links.new(tc.outputs["Generated"],sp.inputs[0]); t.links.new(sp.outputs[2],q.inputs[0]); t.links.new(q.outputs[0],b.inputs[0]); t.links.new(b.outputs[0],o.inputs[0]); b.inputs[1].default_value=.70
    e=q.color_ramp.elements; e[0].position=.0; e[0].color=(.62,.72,.84,1); e[1].position=.5; e[1].color=(.20,.42,.85,1)
    L=bpy.data.lights.new("sun","SUN"); L.energy=5.0; L.color=(1.,.90,.74); L.angle=math.radians(1.5); lo=bpy.data.objects.new("sun",L); lo.rotation_euler=[math.radians(a) for a in(50,0,-34)]; s.collection.objects.link(lo)
    k=bpy.data.cameras.new("cam"); co=bpy.data.objects.new("cam",k); s.collection.objects.link(co); s.camera=co; k.sensor_width=36; return co
def studio(a):
    s=scene(pct=a.get("pct",50),samples=a.get("spp",12)); bloom(s,.16,1.0); return s,village(s)
rkit.studio=studio
def m_solid(png=None):
    """solid pieces of the skill, lit by the same sun"""
    m=bpy.data.materials.new("solid"); m.use_nodes=True; t=m.node_tree; b=t.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=.88; b.inputs["Specular IOR Level"].default_value=.2; c=t.nodes.new("ShaderNodeCombineXYZ")
    for i,q in enumerate(("cr","cg","cb")): a=t.nodes.new("ShaderNodeAttribute"); a.attribute_type="OBJECT"; a.attribute_name=q; t.links.new(a.outputs["Fac"],c.inputs[i])
    o=c.outputs[0]
    if png: x=t.nodes.new("ShaderNodeTexImage"); x.extension="REPEAT"; x.image=bpy.data.images.load(png,check_existing=True); v=t.nodes.new("ShaderNodeVectorMath"); v.operation="MULTIPLY"; t.links.new(x.outputs[0],v.inputs[0]); t.links.new(o,v.inputs[1]); o=v.outputs[0]
    t.links.new(o,b.inputs["Base Color"]); return m
rkit.m_solid=m_solid
