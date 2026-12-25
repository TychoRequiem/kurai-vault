# blender -b --python look.py -- out.jpg gap colour.jpg normal.jpg name ... [/ colour normal name ...] : each stone from two sides
import bpy,sys,os,math,mathutils
a=sys.argv[sys.argv.index("--")+1:]; H=os.path.dirname(os.path.abspath(__file__)); out,G=a[0],float(a[1]); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; L=[]; sets=" ".join(a[2:]).split(" + ")
for q in sets:
    q=q.split(); m=bpy.data.materials.new("m"); m.use_nodes=True; n=m.node_tree; t=n.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(q[0]); p=n.nodes["Principled BSDF"]; n.links.new(t.outputs[0],p.inputs["Base Color"]); p.inputs["Roughness"].default_value=.85
    t2=n.nodes.new("ShaderNodeTexImage"); t2.image=bpy.data.images.load(q[1]); t2.image.colorspace_settings.name="Non-Color"; nm=n.nodes.new("ShaderNodeNormalMap"); n.links.new(t2.outputs[0],nm.inputs["Color"]); n.links.new(nm.outputs[0],p.inputs["Normal"]); L+=[(k,m) for k in q[2:]]
C=8
for i,(k,m) in enumerate(L):
    R=[list(map(float,l.split())) for l in open(f"{H}/tri/{k}.tri")]; me=bpy.data.meshes.new(k); me.from_pydata([r[:3] for r in R],[],[(q,q+1,q+2) for q in range(0,len(R),3)]); u=me.uv_layers.new()
    for q,r in enumerate(R): u.data[q].uv=r[6:8]
    me.polygons.foreach_set("use_smooth",[True]*len(me.polygons)); me.normals_split_custom_set([r[3:6] for r in R]); me.materials.append(m); P=[r[:3] for r in R]; lo=[min(p[c] for p in P) for c in range(3)]; hi=[max(p[c] for p in P) for c in range(3)]; z=.86*G/max(h-l for h,l in zip(hi,lo)); mid=mathutils.Vector([-(h+l)/2 for h,l in zip(hi,lo)])
    o=bpy.data.objects.new(k,me); s.collection.objects.link(o); o.matrix_world=mathutils.Matrix.Translation(((i%C)*G,0,-(i//C)*G))@mathutils.Matrix.Rotation(.25,4,'X')@mathutils.Matrix.Rotation(-.6,4,'Z')@mathutils.Matrix.Scale(z,4)@mathutils.Matrix.Translation(mid)
rows=-(-len(L)//C); l=bpy.data.objects.new("l",bpy.data.lights.new("l","SUN")); l.data.energy=3.4; l.rotation_euler=(.8,.35,.4); s.collection.objects.link(l); w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.35,.4,.48,1)
c=bpy.data.objects.new("c",bpy.data.cameras.new("c")); s.collection.objects.link(c); s.camera=c; c.data.type="ORTHO"; c.data.ortho_scale=G*max(C,rows); c.location=((C-1)*G/2,-60,-(rows-1)*G/2); c.rotation_euler=(math.pi/2,0,0); s.render.engine="BLENDER_EEVEE_NEXT"; s.render.resolution_x=1920; s.render.resolution_y=240*rows; s.view_settings.view_transform="Standard"; s.render.image_settings.file_format="JPEG"; s.render.filepath=out; s.eevee.taa_render_samples=8; bpy.ops.render.render(write_still=True)
