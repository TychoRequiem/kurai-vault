"""look_s52.py: look_s12.py (light of the game roughly copied, poses, panels with bones). json: "use" = the parts to show, every other part of the loaded sets is hidden; "neck": 1 = stand-in for the headband at the neck"""
import os, sys, json, tempfile
H1 = os.path.dirname(os.path.abspath(__file__)); W1 = os.path.dirname(H1); a = sys.argv.index('--') + 2; J_ = json.load(open(sys.argv[a])); k = lambda n: n[:-1] if n[-1] in 'RL' else n
J_['hide'] = [n for t in J_['tag'] for n in json.load(open(f'{W1}/models/{t}_parts.json')) if n not in J_['use'] and k(n) not in J_['use']] + J_['panels']; f = tempfile.mktemp('.json'); json.dump(J_, open(f, 'w')); sys.argv[a] = f
u = open(H1 + '/look_s12.py', encoding='utf8').read(); RING = '''if J.get('neck'):
    def stand_in(col, fn, at, **q): fn(**q); o = bpy.context.object; o.parent = E['Head']; o.location = at; m = bpy.data.materials.new('n'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin(col), 1); o.data.materials.append(m); return o
    stand_in('#2f2e31', bpy.ops.mesh.primitive_cylinder_add, (0, 0, -.40), vertices=40, radius=.655, depth=.21); stand_in('#8c8f8a', bpy.ops.mesh.primitive_cube_add, (0, .655, -.40), size=1, scale=(.50, .05, .18))
'''
u = u.replace("NEW = '''SK = {}", "NEW = RING + '''SK = {}"); __file__ = H1 + '/look_s12.py'; exec(compile(u, __file__, 'exec'))
