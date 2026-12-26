"""look_m16.py: look_s12.py (light of the game roughly copied, poses, panels with bones). json: "use" = the parts to show, every other part of the loaded sets is hidden; "mask": 1 = stand-in for the face mask; the head tips back as in our clips (sprint 30, walk 9)"""
import os, sys, json, tempfile
H1 = os.path.dirname(os.path.abspath(__file__)); W1 = os.path.dirname(H1); a = sys.argv.index('--') + 2; J_ = json.load(open(sys.argv[a])); k = lambda n: n[:-1] if n[-1] in 'RL' else n
J_['hide'] = [n for t in J_['tag'] for n in json.load(open(f'{W1}/models/{t}_parts.json')) if n not in J_['use'] and k(n) not in J_['use']] + J_['panels']; f = tempfile.mktemp('.json'); json.dump(J_, open(f, 'w')); sys.argv[a] = f
u = open(H1 + '/look_s12.py', encoding='utf8').read(); RING = """PIV['Head'] = (0, 1, 0)
if J.get('mask'):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=1, depth=1); o = bpy.context.object; o.parent = E['Head']; o.location = (0, .01, -.325); o.scale = (.733, .695, .585); m = bpy.data.materials.new('n'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin('#303136'), 1); o.data.materials.append(m)
"""
HEAD = """.replace("'Left Arm': (55, -6)}", "'Left Arm': (55, -6), 'Head': (-30, 0)}").replace("'Left Arm': (22, 0)}", "'Left Arm': (22, 0), 'Head': (-9, 0)}")"""
u = u.replace("NEW = '''SK = {}", "NEW = RING + '''SK = {}").replace("/look_sand.py', encoding='utf8').read()", "/look_sand.py', encoding='utf8').read()" + HEAD); __file__ = H1 + '/look_s12.py'; exec(compile(u, __file__, 'exec'))
