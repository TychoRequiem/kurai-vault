"""Pictures of the character from the front for Paper Crowd -> out/cut0.png, cut1.png (then tex6.py makes paper of them)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from leafstage import *
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; h=Actor("hero"); w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.75,.72,.85,1); w.node_tree.nodes["Background"].inputs[1].default_value=.8
l=bpy.data.lights.new("s","SUN"); l.energy=3.2; o=bpy.data.objects.new("s",l); o.rotation_euler=(math.radians(48),0,math.radians(-28)); s.collection.objects.link(o)
c=bpy.data.cameras.new("c"); c.type="ORTHO"; c.ortho_scale=6.; o=bpy.data.objects.new("c",c); o.location=(0,-20,2.75); o.rotation_euler=(PI_:=math.pi/2,0,0); s.collection.objects.link(o); s.camera=o
s.render.engine="BLENDER_EEVEE"; s.eevee.taa_render_samples=32; s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=1024; s.render.image_settings.file_format="PNG"; s.render.image_settings.color_mode="RGBA"; s.view_settings.view_transform="Standard"
for i,p in enumerate((dict(armR=(0,58,0),armL=(0,-58,0),legR=(0,8,0),legL=(0,-8,0)),dict(armR=(0,66,0),armL=(0,-50,0),legR=(0,26,0),legL=(0,-4,0),head=(0,8,0)))): h.pose(p); s.render.filepath=HERE+f"/out/cut{i}.png"; bpy.ops.render.render(write_still=True)
print("RENDERED cutouts")
