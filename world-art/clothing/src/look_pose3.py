"""look_pose3.py: look.py with real game poses. json: poses = {name: {limb: [x, y, z, rx, ry, rz]}} (in Torso space, turn = axis * angle)"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); s = open(H + '/look.py', encoding='utf8').read()
s = s.replace("def pose(k):\n", "def pose(k):\n    if k in J.get('poses', {}):\n        pose('stand'); \n        for m_, q in J['poses'][k].items(): v = Vector(C(q[3:])); E[m_].matrix_world = Matrix.Translation(C(q[:3])) @ (Matrix.Rotation(v.length, 4, v.normalized()) if v.length > 1e-6 else Matrix())\n        return\n")
__file__ = H + '/look.py'; exec(compile(s, __file__, 'exec'))
