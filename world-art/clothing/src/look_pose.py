"""look_pose.py: look.py with real game poses of the left arm. json: poses = {name: [x, y, z, rx, ry, rz]} (Left Arm in Torso space, turn = axis * angle)"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); s = open(H + '/look.py', encoding='utf8').read()
s = s.replace("def pose(k):\n", "def pose(k):\n    if k in J.get('poses', {}):\n        pose('stand'); q = J['poses'][k]; v = Vector(C(q[3:])); E['Left Arm'].matrix_world = Matrix.Translation(C(q[:3])) @ (Matrix.Rotation(v.length, 4, v.normalized()) if v.length > 1e-6 else Matrix()); return\n")
__file__ = H + '/look.py'; exec(compile(s, __file__, 'exec'))
