"""looks18.py: writes the look files of Mist 18 (look_m18.json, look_m18z.json close, look_m18n.json coat without sash) for look_s52.py"""
import json, os, copy
H = os.path.dirname(os.path.abspath(__file__)); SL, DK, TR = '#4c5b70', '#343a4a', '#2f3340'
J = dict(sets=['v18', 'sandshared', 'mistshared', 'l43'], tag=['mist18', 'sandshared', 'mistshared', 'leaf43low'], use=['TideCoat', 'TideSleeve', 'TideSash', 'TideNeck', 'SandGatherHip', 'BaggyLeg', 'MistCuffSandal', 'SandFoot'], shirt='mist18_shirt.png', pants='leaf43_pants.png', shirt_tint=DK, pants_tint=TR, skin='#a9714d',
    tint={'TideCoat': SL, 'TideCoatFront': SL, 'TideCoatBack': SL, 'TideSleeve': SL, 'TideSash': '#2d313c', 'TideNeck': DK, 'BaggyLeg': TR, 'SandGatherLeg': TR, 'SandGatherHip': TR, 'MistCuffSandal': '#2d313c', 'SandFoot': 'skin'},
    size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, game=0, bones='mist18_bones.json', stem='v18', panels=['TideCoatFront', 'TideCoatBack'],
    cloth=dict(sprint=dict(TCF=[[66, 70, 68, 56], [66, 70, 66, 54], [10, 2, -8, -14]], TCB=[[-12, -20, -26, -30], [-54, -58, -56, -56], [-56, -60, -58, -58]]),
        walk=dict(TCF=[[28, 33, 32, 24], [28, 33, 32, 24], [2, 0, -3, -5]], TCB=[[-3, -6, -8, -8], [-28, -33, -31, -27], [-28, -33, -32, -28]]),
        slide=dict(TCF=[[128, 100, 90, 86], [128, 100, 90, 86], [34, 30, 22, 14]], TCB=[[-6, -10, -14, -16]] * 3),
        kick=dict(TCF=[[156, 146, 122, 104], [156, 146, 122, 104], [10, 4, 0, -2]], TCB=[[-4, -6, -8, -8], [-16, -19, -18, -16], [-18, -21, -20, -18]])),
    lean=dict(slide=dict(TCF=0)), views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -8, 'sprint'], [-55, 8, 'slide']])
def w(n, **k): d = copy.deepcopy(J); d.update(k); json.dump(d, open(f'{H}/look_{n}.json', 'w'))
w('m18'); w('m18z', size=[640, 560], span=2.6, center=[0, .35, 0], cols=2, neck=1, views=[[-14, 12, 'stand'], [165, 14, 'stand'], [-50, 20, 'stand'], [28, 2, 'stand']])
w('m18n', use=[u for u in J['use'] if u != 'TideSash'], views=[[0, 4, 'stand'], [180, 6, 'stand'], [-30, 6, 'kick'], [90, 4, 'walk'], [160, 8, 'sprint'], [-90, 4, 'slide'], [-35, 10, 'stand'], [40, 6, 'sprint']])