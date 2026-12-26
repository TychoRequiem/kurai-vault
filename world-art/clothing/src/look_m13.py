"""look_m13.py (copy of look_s51.py for Mist 13): look44.py with (1) the light of the game roughly copied (warm: listed browns go orange, linen goes yellow; measured on leaf-44.jpg and leaf-47.jpg) and (2) poses of all limbs.
json as look.py, plus "game": 0 = white light. Poses: angles in degrees about the hip or shoulder (+ = forward), then sideways"""
import os
H = os.path.dirname(os.path.abspath(__file__)); s = open(H + '/look44.py', encoding='utf8').read()
s = s.replace("d.energy = e; d.angle = ang;", "d.energy = e * J.get('sun', 1.15); d.angle = ang; d.color = (1, .70, .44) if J.get('game', 1) else (1, 1, 1);")
s = s.replace("(*J.get('bg', (.56, .55, .54)), 1)", "(*((.56, .49, .53) if J.get('game', 1) else (.56, .55, .54)), 1)")
s = s.replace("def pose(k):\n", """ANG = dict(sprint={'Right Leg': (62, 0), 'Left Leg': (-48, 0), 'Right Arm': (-50, 6), 'Left Arm': (55, -6)}, walk={'Right Leg': (26, 0), 'Left Leg': (-26, 0), 'Right Arm': (-22, 0), 'Left Arm': (22, 0)},
    slide={'Right Leg': (82, 8), 'Left Leg': (18, -10), 'Right Arm': (-35, 25), 'Left Arm': (40, -35)}, kick={'Right Leg': (112, 4), 'Left Leg': (-12, 0), 'Right Arm': (-30, 30), 'Left Arm': (45, -30)})
def pose(k):
    if k in ANG:
        pose('stand')
        for n, (f, o) in ANG[k].items(): p = Matrix.Translation(C(PIV[n])); E[n].matrix_world = p @ Matrix.Rotation(math.radians(f), 4, 'X') @ Matrix.Rotation(math.radians(-o), 4, 'Y') @ p.inverted() @ Matrix.Translation(C(POS[n]))
        return
""")
s = s.replace("for s, tag in zip(J['sets'], J['tag']):", "J['hide'] = [k for t_ in J['tag'] for k in json.load(open(R + '/models/' + t_ + '_parts.json')) if k not in J['tint'] and k[:-1] not in J['tint']]          # parts without a tint are not worn\nfor s, tag in zip(J['sets'], J['tag']):")
assert "J['hide'] = [" in s
__file__ = H + '/look44.py'; exec(compile(s, __file__, 'exec'))

