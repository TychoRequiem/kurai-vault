"""Joins the smelter pieces into one upload file and shrinks normal and roughness to 1024."""
import bpy, math, os
D=os.path.dirname(os.path.abspath(__file__))+'/smelter/'
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
P={'bellows':((-4.95,.1,0),0),'rack':((4.45,-2.35,0),math.radians(28))}
for n in('furnace','bellows','rack','bed','embers'):
    bpy.ops.import_scene.gltf(filepath=D+n+'.glb'); o=bpy.context.selected_objects[0]; o.name=n; o.data.name=n
    o.rotation_mode='XYZ'
    if n in P: o.location=P[n][0]; o.rotation_euler=(0,0,P[n][1])
    print(n,len(o.data.polygons),[round(v,3) for v in o.matrix_world.translation])
bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=D+'smelter_all.glb',use_selection=True,export_image_format='NONE',export_yup=True,export_materials='NONE')
for c in('normal','roughness'):
    i=bpy.data.images.load(D+f'furnace_{c}.png'); i.colorspace_settings.name='Non-Color'; i.scale(1024,1024); i.filepath_raw=D+f'furnace_{c}_1k.png'; i.file_format='PNG'; i.save()
print('OK')
