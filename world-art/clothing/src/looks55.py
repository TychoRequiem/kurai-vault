"""looks55.py: writes the look files of Mist 55 for look_m55.py: m55 (standing, walk, sprint, slide), m55n (without the waist wrap, kick, more), m55z (close)"""
import json, os, copy
H = os.path.dirname(os.path.abspath(__file__)); SL, SK, LI, TR, DK = '#4b5d76', '#6f8198', '#c6c9cf', '#363f50', '#2b3444'
J = dict(sets=['v55', 'd3', 'mistshared', 'sandshared'], tag=['mist55', 'leaf3', 'mistshared', 'sandshared'], use=['SlateTop', 'HalfSkirtBand', 'LongGlove', 'MistWaistWrap', 'SandGatherHip', 'SandGatherLegShort', 'SandShinWrap', 'MistCuffSandal', 'SandFoot'], shirt='leaf3_shirt.png', pants='leaf43_pants.png', shirt_tint=SL, pants_tint=TR, skin='#a9714d',
    tint=dict(SlateTop=SL, HalfSkirtBand=SK, HalfSkirtFront=SK, HalfSkirtBack=SK, LongGlove=DK, NightGlove=DK, MistWaistWrap=LI, SandGatherHip=TR, SandGatherLegShort=TR, SandShinWrap=LI, MistCuffSandal=DK, SandFoot='skin'),
    size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, game=0, bones='mist55_bones.json', stem='v55', panels=['HalfSkirtFront', 'HalfSkirtBack'],
    cloth=dict(sprint=dict(HF=[[66, 70, 68, 58], [66, 70, 66, 56]], HB=[[-8, -16, -22, -26], [-10, -18, -24, -28]]), sprint2=dict(HF=[[-4, -8, -12, -14], [6, 0, -8, -12]], HB=[[-54, -58, -56, -56], [-54, -58, -56, -54]]),
        walk=dict(HF=[[28, 33, 32, 24], [28, 33, 32, 24]], HB=[[-3, -6, -8, -8], [-4, -7, -9, -9]]), slide=dict(HF=[[128, 100, 90, 86], [128, 100, 90, 84]], HB=[[-6, -10, -14, -16]] * 2), kick=dict(HF=[[156, 146, 122, 104], [156, 146, 122, 104]], HB=[[-4, -6, -8, -8]] * 2)),
    views=[[0, 4, 'stand'], [-90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'walk'], [-24, 8, 'sprint'], [-90, 4, 'sprint'], [200, -8, 'sprint2'], [-40, 10, 'slide']])
def w(n, **k): d = copy.deepcopy(J); d.update(k); json.dump(d, open(f'{H}/look_{n}.json', 'w'))
w('m55'); w('m55n', use=[u for u in J['use'] if u != 'MistWaistWrap'], views=[[0, 4, 'stand'], [-35, 8, 'stand'], [-28, 8, 'sprint2'], [-25, 6, 'kick']])
w('m55z', size=[640, 560], span=2.6, center=[0, .35, 0], cols=2, small=0, views=[[14, 12, 'stand'], [165, 14, 'stand'], [50, 20, 'stand'], [90, 6, 'sprint']])
