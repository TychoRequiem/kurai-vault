"""look_clshared.py: look_stshared.py (every view may end with {"show": [parts], "body": 0/1, "tint": {part: colour}}) together with look_s49.py (trouser legs with bones that hang from the leg: "bones", "stem", "panels", "cloth").
view = [yaw, pitch, pose, centre, span, {..}]"""
import os
H1 = os.path.dirname(os.path.abspath(__file__)); t = open(H1 + '/look_stshared.py', encoding='utf8').read(); exec(t[t.index('def more(s):'):t.index('t = t.replace(')])
def once(u, a, b): assert u.count(a) == 1, a; return u.replace(a, b)
u = open(H1 + '/look_s48.py', encoding='utf8').read()
u = once(u, "ar.location = C(d['centre']); ", ""); a_ = "    for side, (ar, B, d) in SK.items():\n"; u = once(u, a_, a_ + "        ar.matrix_world = E[d['limb']].matrix_world @ Matrix.Translation(C(d['centre'])); bpy.context.view_layer.update()\n")
u = once(u, "__file__ = H0 + '/look_sand.py'; exec(", "assert t.count(\"__file__ = H + '/look44.py'\") == 1; t = t.replace(\"__file__ = H + '/look44.py'\", \"s = more(s); __file__ = H + '/look44.py'\"); __file__ = H0 + '/look_sand.py'; exec(")
__file__ = H1 + '/look_s48.py'; exec(compile(u, __file__, 'exec'))
