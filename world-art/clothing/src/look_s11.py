"""look_s11.py: as look_sand.py (look44.py with (1) the light of the game roughly copied (warm: listed browns go orange, linen goes yellow; measured on leaf-44.jpg and leaf-47.jpg) and (2) poses of all limbs.
json as look.py, plus "game": 0 = white light. Poses: angles in degrees about the hip or shoulder (+ = forward), then sideways"""
import os
H = os.path.dirname(os.path.abspath(__file__)); s = open(H + '/look44.py', encoding='utf8').read()
s = s.replace("d.energy = e; d.angle = ang;", "d.energy = e * J.get('sun', 1.15); d.angle = ang; d.color = (1, .70, .44) if J.get('game', 1) else (1, 1, 1);")
s = s.replace("(*J.get('bg', (.56, .55, .54)), 1)", "(*((.56, .49, .53) if J.get('game', 1) else (.56, .55, .54)), 1)")
s = s.replace("def pose(k):\n", """ANG = dict(sprint={'Right Leg': (62, 0), 'Left Leg': (-48, 0), 'Right Arm': (-50, 6), 'Left Arm': (55, -6)}, walk={'Right Leg': (26, 0), 'Left Leg': (-26, 0), 'Right Arm': (-22, 0), 'Left Arm': (22, 0)},
    slide={'Right Leg': (82, 8), 'Left Leg': (18, -10), 'Right Arm': (-35, 25), 'Left Arm': (40, -35)}, kick={'Right Leg': (112, 4), 'Left Leg': (-12, 0), 'Right Arm': (-30, 30), 'Left Arm': (45, -30)})
def pose(k):
    if k in ANG:
        pose('stand')
        for n, (f, o) in ANG[k].items(): p = Matrix.Translation(C(PIV[n])); E[n].matrix_world = p @ Matrix.Rotation(math.radians(f), 4, 'X') @ Matrix.Rotation(math.radians(-o), 4, 'Y') @ p.inverted() @ Matrix.Translation(C(POS[n]))
        return
""")
s = s.replace("print('TRIS'", """SK = {}
CLOTH = J.get('cloth', {})          # pose: {F: [[turn of r1-r4, added up from the torso] for c1, c2, c3], B: ..}; degrees, + = forward
for k, side in (('front', 'F'), ('back', 'B')) if J.get('skirt', 1) else ():
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{R}/models/hq_v11_{k}.glb', bone_heuristic='BLENDER'); new = [o for o in bpy.data.objects if o not in old]; d = json.load(open(f'{R}/models/sand11_bones.json'))[side == 'B']; f = f'{R}/models/hq_v11_'; g = lambda q: f + q + ('_1k' if J.get('small', 1) else '') + '.png'
    ar = [o for o in new if o.type == 'ARMATURE'][0]; me = [o for o in new if o.type == 'MESH' and o.vertex_groups][0]; [bpy.data.objects.remove(o) for o in new if o not in (ar, me)]; me.data.materials.clear(); me.data.materials.append(mat(d['part'], g('color_game'), J['tint']['ShoulderDrape'], g('normal'), g('rough'), g('metal'))); ar.location = C(d['centre']); ar.hide_render = True; tris[d['part']] = d['tris']
    for b in ar.pose.bones: b.rotation_mode = 'QUATERNION'
    SK[side] = (ar, {b['name']: b for b in d['bones']})
def swing(k):
    for side, (ar, B) in SK.items():
        T = CLOTH.get(k, {}).get(side, [[0] * 4] * 3)
        for c in range(3):
            p = None
            for r in range(4):
                n = f'{side}_c{c + 1}_r{r + 1}'; rest = Vector(C(B[n]['part'])); q = Matrix.Rotation(math.radians(T[c][r]), 4, 'X') @ Matrix.Rotation(math.radians(-CLOTH.get(k, {}).get('lean' + side, [0] * 3)[c]), 4, 'Y'); at = rest if p is None else p[0] + p[1].to_3x3() @ (rest - p[2]); b = ar.pose.bones[n]; b.matrix = Matrix.Translation(at) @ q @ Matrix.Translation(-rest) @ b.bone.matrix_local; bpy.context.view_layer.update(); p = (at, q, rest)
print('TRIS'""")
s = s.replace("    pose(ps); c = cs[0]", "    pose(ps); swing(ps); c = cs[0]")
__file__ = H + '/look44.py'; exec(compile(s, __file__, 'exec'))
