"""look_s08.py: look_sand.py with the one moving panel of Sand 8 (DuneEnd), poses with the LEFT leg in front, and a stand-in for the headband at the neck ("neck": 1)"""
import os
H = os.path.dirname(os.path.abspath(__file__)); t = open(H + '/look_sand.py', encoding='utf8').read()
def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
rep("ANG = dict(", "ANG = dict(sprintL={'Left Leg': (62, 0), 'Right Leg': (-48, 0), 'Left Arm': (-50, -6), 'Right Arm': (55, 6)}, walkL={'Left Leg': (26, 0), 'Right Leg': (-26, 0), 'Left Arm': (-22, 0), 'Right Arm': (22, 0)}, slideL={'Left Leg': (82, -8), 'Right Leg': (18, 10), 'Left Arm': (-35, -25), 'Right Arm': (40, 35)}, kickL={'Left Leg': (112, -4), 'Right Leg': (-12, 0), 'Left Arm': (-30, -30), 'Right Arm': (45, 30)}, ")
rep("for k, side in (('front', 'F'), ('back', 'B')) if", "for k, side in (('end', 'E'),) if"); rep("hq_v07_{k}.glb", "hq_v08_{k}.glb"); rep("sand07_bones.json'))[side == 'B']", "sand08_bones.json'))[0]"); rep("hq_v07_'; g", "hq_v08_'; g"); rep("J['tint']['SandDress']", "J['tint']['DuneEnd']")
rep("[[0] * 4] * 3)", "[[0] * 4] * 2)"); rep("for c in range(3):", "for c in range(2):")
rep("SK = {}\n", """SK = {}
if J.get('neck', 1):
    def flatmat(h): m = bpy.data.materials.new('n'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin(h), 1); return m
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=.632, depth=.224); o = bpy.context.object; o.parent = E['Head']; o.location = C((0, -.48, 0)); o.data.materials.append(flatmat('#303136'))
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.parent = E['Head']; o.scale = (.62, .10, .26); o.location = C((0, -.48, -.64)); o.data.materials.append(flatmat('#a6a8a8'))
""")
rep("/look44.py', encoding='utf8').read()", "/look44.py', encoding='utf8').read().replace(\"c = mix('MULTIPLY', t.outputs['Alpha'],\", \"c = mix('MULTIPLY', 1. if name[:-1] in J.get('dye', []) else t.outputs['Alpha'],\")")          # "dye": parts that take their tint although the sheet keeps them white
__file__ = H + '/look_sand.py'; exec(compile(t, __file__, 'exec'))
