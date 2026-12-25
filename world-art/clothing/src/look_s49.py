"""look_s49.py: look_s48.py for parts whose bones hang from a LIMB (bones file: "limb"): the armature goes along with that limb and "cloth" counts the turns from the limb, not from the torso"""
import os
H1 = os.path.dirname(os.path.abspath(__file__)); u = open(H1 + '/look_s48.py', encoding='utf8').read()
a_ = "    for side, (ar, B, d) in SK.items():\n"; b_ = "ar.location = C(d['centre']); "; assert u.count(a_) == 1 and u.count(b_) == 1
u = u.replace(b_, "").replace(a_, a_ + "        ar.matrix_world = E[d['limb']].matrix_world @ Matrix.Translation(C(d['centre'])); bpy.context.view_layer.update()\n")
__file__ = H1 + '/look_s48.py'; exec(compile(u, __file__, 'exec'))
