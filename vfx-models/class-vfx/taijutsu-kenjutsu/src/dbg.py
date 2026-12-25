import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import scene_quake as Z; from fx import *
s=bpy.context.scene; s.render.resolution_x,s.render.resolution_y=1280,720
Z.update(130/60); 
for o in s.objects:
    if o.type=="MESH" and o.hide_render: o.hide_viewport=True
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); c=s.camera; fr=c.data.view_frame(scene=s)
for px in ((735,393),(808,407),(660,300)):
    x,y=px[0]/1280,1-px[1]/720; tl,tr,br,bl=fr[1],fr[0],fr[3],fr[2]
    xs=[v.x for v in fr]; ys=[v.y for v in fr]; p=V((mix(min(xs),max(xs),x),mix(min(ys),max(ys),y),fr[0].z)); d=(c.matrix_world.to_3x3()@p).normalized()
    h=s.ray_cast(dg,c.matrix_world.translation,d); print("HIT",px,h[0],h[4] and h[4].name,h[1],h[2], h[4] and tuple(h[4].color), h[4] and h[4].data.materials[0].name)
print("HIT lights",Z.flash.data.energy,Z.flash2.data.energy,Z.flash2.name)
