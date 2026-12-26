"""look_stshared.py (copy of look_mshared.py): look_sand.py, and every view may end with {"show": [part names without R/L], "body": 0/1, "tint": {part: colour}}: pieces loose or worn, several colours, in one run.
view = [yaw, pitch, pose, centre, span, {..}]"""
import os
H = os.path.dirname(os.path.abspath(__file__)); t = open(H + '/look_sand.py', encoding='utf8').read()
def more(s):
    s = s.replace("def swing(k):", """def only(d):
    for o in bpy.data.objects:
        n = o.name.split('.')[0]
        if n.startswith('body ') or o is hd: o.hide_render = not d.get('body', 1); continue
        if o.type != 'MESH' or n not in tris: continue
        k = n[:-1] if n[-1] in 'RL' and n[:-1] + 'R' in tris else n; o.hide_render = 'show' in d and k not in d['show'] and n not in d['show']; c = d.get('tint', {}).get(n) or d.get('tint', {}).get(k) or J['tint'].get(k, '#ffffff'); c = J['skin'] if c == 'skin' else c
        for q in o.data.materials[0].node_tree.nodes:
            if q.type == 'MIX' and q.blend_type == 'MULTIPLY': q.inputs[7].default_value = (*lin(c), 1)
def swing(k):""")
    s = s.replace("ANG = dict(", "ANG = dict(armsback={'Right Arm': (-86, 4), 'Left Arm': (-86, -4), 'Right Leg': (30, 0), 'Left Leg': (-30, 0)}, ")          # tops of the sleeves towards the front, as in the sprint of the game
    return s.replace("pose(ps); swing(ps); c = cs[0]", "pose(ps); swing(ps); only(cs[2] if len(cs) > 2 else {}); c = cs[0]")
t = t.replace("__file__ = H", "s = more(s); __file__ = H"); exec(compile(t, H + '/look_sand.py', 'exec'))

