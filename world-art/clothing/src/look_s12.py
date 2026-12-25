"""look_s12.py: look_sand.py (light of the game roughly copied, poses of all limbs) for any set of panels. json: "bones": <name>_bones.json, "panels": [parts]; "cloth": {pose: {prefix: [[turn of r1.., added up from the torso] per column]}}, degrees, + = forward; "lean": {pose: {prefix: degrees sideways, as the leg under it}}"""
import os
H0 = os.path.dirname(os.path.abspath(__file__)); t = open(H0 + '/look_sand.py', encoding='utf8').read(); a = t.index('s = s.replace("print(\'TRIS\'"'); b = t.index('s = s.replace("    pose(ps); c = cs[0]"')
NEW = '''SK = {}; CLOTH = J.get('cloth', {})
for d in json.load(open(f"{R}/models/{J['bones']}")) if J.get('panels') else ():
    if d['part'] not in J['panels']: continue
    st = J['stem']; old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{R}/models/hq_{st}_{d['part'].lower()}.glb", bone_heuristic='BLENDER'); new = [o for o in bpy.data.objects if o not in old]; g = lambda q: f"{R}/models/hq_{st}_{q}" + ('_1k' if J.get('small', 1) else '') + '.png'
    ar = [o for o in new if o.type == 'ARMATURE'][0]; me = [o for o in new if o.type == 'MESH' and o.vertex_groups][0]; [bpy.data.objects.remove(o) for o in new if o not in (ar, me)]; me.data.materials.clear(); me.data.materials.append(mat(d['part'], g('color_game'), J['tint'][d['part']], g('normal'), g('rough'), g('metal'))); ar.location = C(d['centre']); ar.hide_render = True; tris[d['part']] = d['tris']
    for b in ar.pose.bones: b.rotation_mode = 'QUATERNION'
    SK[d['prefix']] = (ar, {b['name']: b for b in d['bones']}, d)
def swing(k):
    for side, (ar, B, d) in SK.items():
        T = CLOTH.get(k, {}).get(side, [[0] * d['rows']] * d['columns'])
        for c in range(d['columns']):
            p = None
            for r in range(d['rows']):
                n = f'{side}_c{c + 1}_r{r + 1}'; rest = Vector(C(B[n]['part'])); q = Matrix.Rotation(math.radians(T[c][r]), 4, 'X') @ Matrix.Rotation(math.radians(-J.get('lean', {}).get(k, {}).get(side, 0)), 4, 'Y'); at = rest if p is None else p[0] + p[1].to_3x3() @ (rest - p[2]); b = ar.pose.bones[n]; b.matrix = Matrix.Translation(at) @ q @ Matrix.Translation(-rest) @ b.bone.matrix_local; bpy.context.view_layer.update(); p = (at, q, rest)
print('TRIS\''''
t = t[:a] + 's = s.replace("print(\'TRIS\'", NEW)\n' + t[b:]; __file__ = H0 + '/look_sand.py'; exec(compile(t, __file__, 'exec'))
