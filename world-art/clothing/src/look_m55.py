"""look_m55.py: look_s52.py with one more pose, "sprint2": the other half of the step, right leg behind (the half skirt hangs on the right only)"""
import os, io, builtins
H5 = os.path.dirname(os.path.abspath(__file__)); real = builtins.open
def open_(f, *a, **k):
    if str(f).endswith('look_sand.py'): return io.StringIO(real(f, encoding='utf8').read().replace('ANG = dict(', "ANG = dict(sprint2={'Right Leg': (-48, 0), 'Left Leg': (62, 0), 'Right Arm': (55, 6), 'Left Arm': (-50, -6)}, ", 1))
    return real(f, *a, **k)
builtins.open = open_; __file__ = H5 + '/look_s52.py'; exec(compile(real(__file__, encoding='utf8').read(), __file__, 'exec'))
