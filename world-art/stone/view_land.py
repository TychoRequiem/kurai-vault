"""look at the ground works and the canyon in Blender: heavy.ps1 blender view_land.py <log> prev <out> <view names,|all>"""
import os, sys, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkit import *
import plan as P
VIEWS = dict(over=((-520, -640, 430), (0, 60, 0), 24), gatein=((0, -420, 20), (0, -200, 24), 24), arrival=((30, -372, 15), (-10, -100, 24), 24), arch=((14, -214, 14), (-20, -90, 26), 24), north=((0, 96, 34), (0, 330, 50), 24), west=((-150, -212, 13), (-250, -70, 40), 24), lake=((112, -160, 13), (250, -40, 20), 24), plank=((20, 20, 14), (80, 40, 24), 26), cliff=((282, 0, 13), (240, 150, 40), 24), gorge=((0, -640, 14), (0, -450, 30), 24), c1=((-108, -232, 13), (-108, -120, 24), 26), top=((0, -61, 1250), (0, -60, 0), 35))
def main():
    a = sys.argv[sys.argv.index('--') + 1:]; bpy.ops.wm.read_factory_settings(use_empty=True); M = materials(); mp = dict(bed='rock', dust='dust', pave='flag', block='stone', timber='timber', trim='trim', rope='rope')
    for f in ('land', 'rocks'):
        if not os.path.exists(D_ + f'/exp/{f}.glb'): continue
        bpy.ops.import_scene.gltf(filepath=D_ + f'/exp/{f}.glb')
    for o in list(bpy.data.objects):
        if o.type != 'MESH': continue
        if '__col' in o.name: bpy.data.objects.remove(o); continue
        m = o.name.split('__')[1].split('_')[0].split('.')[0]; o.data.materials.clear(); o.data.materials.append(M[mp[m]]); c = o.data.color_attributes; c[0].name = 'Col'
        o.matrix_world = Matrix.Rotation(pi, 4, 'Z') @ o.matrix_world
    # simple ground and water so the levels read
    k = Kit('ground'); s = 8
    for x in range(-560, 560, s):
        for z in range(-480, 720, s):
            if P.water(x + 4, z + 4) < 0 and (P.edge(x + 4, z + 4) > -40 or z > 430): k.quad('dust', [(x, -z - s, 8), (x + s, -z - s, 8), (x + s, -z, 8), (x, -z, 8)])
    k.build(M); w = Kit('w'); w.quad('blue', [(-560, -480, 0), (560, -480, 0), (560, 560, 0), (-560, 560, 0)]); w.build(M); world(); fs = []; names = list(VIEWS) if a[2] == 'all' else a[2].split(',')
    for n in names: p, q, l = VIEWS[n]; f = f'{D_}/chk/_v_{n}.jpg'; preview(f, V(p), V(q), l, (960, 600)); fs.append(f)
    sheet(fs, f'{D_}/chk/{a[1]}.jpg', 2)
main()
