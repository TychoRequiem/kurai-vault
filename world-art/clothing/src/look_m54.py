"""look_m54.py: look_s12.py (light of the game roughly copied, poses, cloth by hand) with a simple face, and poses of the head: turn, nod, up. The face only shows what the hood leaves free."""
import os
H1 = os.path.dirname(os.path.abspath(__file__)); u = open(H1 + '/look_s12.py', encoding='utf8').read()
EXTRA = '''
s = s.replace("def pose(k):\\n    if k in ANG:", "HP = dict(turn=('Z', 55), nod=('X', -28), up=('X', 24))\\ndef pose(k):\\n    if k in HP:\\n        pose('stand'); p = Matrix.Translation(C((0, 1, 0))); E['Head'].matrix_world = p @ Matrix.Rotation(math.radians(HP[k][1]), 4, HP[k][0]) @ p.inverted() @ Matrix.Translation(C(POS['Head'])); return\\n    if k in ANG:")
s = s.replace("tris = {}\\n", """tris = {}
def dot(x, y, w, h, col, d=.02):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=1); o = bpy.context.object; o.scale = (w, d, h); r = math.asin(x / .6); o.parent = E['Head']; o.location = C((x, y, -.594 * math.cos(r))); o.rotation_euler = (0, 0, -r); q = bpy.data.materials.new('f'); q.use_nodes = True; q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin(col), 1); o.data.materials.append(q)
for s_ in (1, -1): dot(.215 * s_, .06, .085, .070, '#e8e6e2'); dot(.205 * s_, .055, .040, .060, '#2c2f3a', .028); dot(.215 * s_, .205, .105, .018, '#2a2320')
dot(0, -.27, .075, .010, '#7a4a3a')
""", 1)
'''
u = u.replace("__file__ = H0 + '/look_sand.py'; exec(", "t = t.replace(\"__file__ = H + '/look44.py'\", EXTRA + \"\\n__file__ = H + '/look44.py'\"); __file__ = H0 + '/look_sand.py'; exec("); __file__ = H1 + '/look_s12.py'; exec(compile(u, __file__, 'exec'))
