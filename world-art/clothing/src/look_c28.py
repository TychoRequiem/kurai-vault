"""look_c28.py (copy of look_c25.py): look_4344.py for Cloud 28, 29 and 30 (moving panels from models/cloud<nr>_mesh.npz and _pose.npz), with the steps that have the LEFT leg in front (sprint2, walk2, slide2, kick2). json as look_4344; "moving": "27", "sheet": [w, h] of the sheet of the panels"""
import os, io, sys, json, builtins
H9 = os.path.dirname(os.path.abspath(__file__)); real = builtins.open; SH = json.load(real(sys.argv[-1])).get('sheet', [2048, 2048])
def open_(f, *a, **k):
    if str(f).endswith('look_sand.py'): return io.StringIO(real(f, encoding='utf8').read().replace('ANG = dict(', "ANG = dict(sprint2={'Right Leg': (-48, 0), 'Left Leg': (62, 0), 'Right Arm': (55, 6), 'Left Arm': (-50, -6)}, walk2={'Right Leg': (-26, 0), 'Left Leg': (26, 0), 'Right Arm': (22, 0), 'Left Arm': (-22, 0)}, slide2={'Right Leg': (18, 8), 'Left Leg': (82, -10), 'Right Arm': (40, 35), 'Left Arm': (-35, -25)}, kick2={'Right Leg': (-12, 0), 'Left Leg': (112, -4), 'Right Arm': (45, 30), 'Left Arm': (-30, -30)}, ", 1))
    return real(f, *a, **k)
builtins.open = open_; t9 = real(H9 + '/look_4344.py', encoding='utf8').read().replace('leaf{nr}m', 'cloud{nr}').replace("Z[n + '_UV'] / 2048.", f"Z[n + '_UV'] / np.array({[float(v) for v in SH]})"); __file__ = H9 + '/look_4344.py'; exec(compile(t9, __file__, 'exec'))
