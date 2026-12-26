"""look_c30.py: look_4344.py for Cloud 30: the coat panels (cloud30_mesh / _pose.npz) and the pleated trouser legs under them (cloud30p_mesh / _pose.npz), both placed by sim_c30.py. json as look_4344, "moving": "30" """
import os
H9 = os.path.dirname(os.path.abspath(__file__)); t9 = open(H9 + '/look_4344.py', encoding='utf8').read().replace('leaf{nr}m', 'cloud{nr}')
for a, b in (('def panels():\n    nr = J.get(\'moving\')', 'def panels(nr):'), ('\npanels()\n', '\npanels("30"); panels("30p")\n')): assert t9.count(a) == 1, a; t9 = t9.replace(a, b)
__file__ = H9 + '/look_4344.py'; exec(compile(t9, __file__, 'exec'))
