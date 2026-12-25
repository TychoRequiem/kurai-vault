# blender -b --python look.py -- <picture> <out.jpg> name name ... : each shape from the side, from three quarters behind and from the front
import bpy,sys,os,math,mathutils
a=sys.argv[sys.argv.index("--")+1:]; pic,out,names=a[0],a[1],a[2:]; H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; img=bpy.data.images.load(pic)
m=bpy.data.materials.new("w"); m.use_nodes=True; n=m.node_tree; t=n.nodes.new("ShaderNodeTexImage"); t.image=img; p=n.nodes["Principled BSDF"]; p.inputs["Roughness"].default_value=.45; n.links.new(t.outputs[0],p.inputs["Base Color"])
G=21.
for i,k in enumerate(names):
    R=[list(map(float,l.split())) for l in open(f"{H}/tri/{k}.tri")]
    for j,rot in enumerate((mathutils.Matrix.Rotation(math.radians(14),4,'X')@mathutils.Matrix.Rotation(math.radians(152),4,'Z'),mathutils.Matrix.Rotation(math.radians(20),4,'X')@mathutils.Matrix.Rotation(math.radians(25),4,'Z'),mathutils.Matrix.Rotation(math.radians(-90),4,'Z'))):
        me=bpy.data.meshes.new(k); me.from_pydata([r[:3] for r in R],[],[(q,q+1,q+2) for q in range(0,len(R),3)]); u=me.uv_layers.new()
        for q,r in enumerate(R): u.data[q].uv=r[6:8]
        me.polygons.foreach_set("use_smooth",[True]*len(me.polygons)); me.normals_split_custom_set([r[3:6] for r in R]); me.materials.append(m)
        o=bpy.data.objects.new(k,me); s.collection.objects.link(o); o.matrix_world=mathutils.Matrix.Translation((i*G,0,-j*G*.62))@rot
L=bpy.data.objects.new("l",bpy.data.lights.new("l","SUN")); L.data.energy=3.2; L.rotation_euler=(.75,.25,.3); s.collection.objects.link(L)
w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.45,.45,.45,1)
c=bpy.data.objects.new("c",bpy.data.cameras.new("c")); s.collection.objects.link(c); s.camera=c; c.data.type="ORTHO"; c.data.ortho_scale=G*max(len(names),3); c.location=((len(names)-1)*G/2,-60,-G*.5); c.rotation_euler=(math.pi/2,0,0); c.data.clip_end=200
s.render.engine="BLENDER_EEVEE_NEXT"; s.render.resolution_x=340*len(names); s.render.resolution_y=1020; s.view_settings.view_transform="Standard"; s.render.image_settings.file_format="JPEG"; s.render.filepath=out; s.eevee.taa_render_samples=8; bpy.ops.render.render(write_still=True)
