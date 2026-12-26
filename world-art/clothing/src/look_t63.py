"""look_t63.py: look_4344.py (poses, panels in the places that the cloth sums worked out) for Stone 63, 64 and 65, with the steps that have the LEFT leg in front (sprint2, walk2, slide2, kick2). json as look_4344, "moving": "63", "atlas": [w, h] of the sheet"""
import os, io, builtins, sys, json
H9 = os.path.dirname(os.path.abspath(__file__)); real = builtins.open; J9 = json.load(real(sys.argv[sys.argv.index('--') + 2])); at9 = J9.get('atlas', [2048, 2048])
def open_(f, *a, **k):
    if str(f).endswith('look_sand.py'): return io.StringIO(real(f, encoding='utf8').read().replace('ANG = dict(', "ANG = dict(sprint2={'Right Leg': (-48, 0), 'Left Leg': (62, 0), 'Right Arm': (55, 6), 'Left Arm': (-50, -6)}, walk2={'Right Leg': (-26, 0), 'Left Leg': (26, 0), 'Right Arm': (22, 0), 'Left Arm': (-22, 0)}, slide2={'Right Leg': (18, 8), 'Left Leg': (82, -10), 'Right Arm': (40, 35), 'Left Arm': (-35, -25)}, kick2={'Right Leg': (-12, 0), 'Left Leg': (112, -4), 'Right Arm': (45, 30), 'Left Arm': (-30, -30)}, ", 1))
    return real(f, *a, **k)
builtins.open = open_; t9 = real(H9 + '/look_4344.py', encoding='utf8').read().replace('leaf{nr}m', 'stone{nr}').replace("Z[n + '_UV'] / 2048.", "Z[n + '_UV'] / np.array([%s., %s.])" % tuple(at9)); __file__ = H9 + '/look_4344.py'; exec(compile(t9, __file__, 'exec'))
