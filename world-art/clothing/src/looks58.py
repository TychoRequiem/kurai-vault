"""looks58.py: writes the look files of Mist 58 for look_s52.py: look_m58.json (standing and poses), m58z (close), m58n (coat without vest, coat alone is m58c, vest alone m58v)"""
import json, os, copy
H = os.path.dirname(os.path.abspath(__file__)); T, G, K, TR, L = '#2c4a5a', '#5f6a7e', '#2b3444', '#363f50', '#c6c9cf'
J = dict(sets=['v58', 'sandshared', 'mistshared'], tag=['mist58', 'sandshared', 'mistshared'], use=['SplitCoat', 'SplitCoatSleeve', 'PlainSash', 'WaistVest', 'SandGatherHip', 'SandGatherLegShort', 'SandShinWrap', 'MistCuffSandal', 'SandFoot'], shirt='mist58_shirt.png', pants='leaf43_pants.png', shirt_tint=T, pants_tint=TR, skin='#c68a63',
    tint={'SplitCoat': T, 'SplitCoatFront': T, 'SplitCoatBack': T, 'SplitCoatSleeve': T, 'PlainSash': K, 'WaistVest': G, 'SandGatherLeg': TR, 'SandGatherLegShort': TR, 'SandGatherHip': TR, 'SandShinWrap': L, 'MistCuffSandal': K, 'SandFoot': 'skin'},
    size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, game=0, bones='mist58_bones.json', stem='v58', panels=['SplitCoatFront', 'SplitCoatBack'],
    cloth=dict(sprint=dict(SCF=[[66, 70, 62], [66, 70, 62], [-2, -8, -14], [-2, -8, -14]], SCB=[[-8, -14, -20], [-8, -14, -20], [-56, -60, -58], [-56, -60, -58]]),
        walk=dict(SCF=[[28, 33, 28], [28, 33, 28], [2, -2, -5], [2, -2, -5]], SCB=[[-3, -6, -8], [-3, -6, -8], [-28, -33, -30], [-28, -33, -30]]),
        slide=dict(SCF=[[124, 98, 86], [124, 98, 86], [30, 26, 14], [30, 26, 14]], SCB=[[-6, -10, -15]] * 4),
        kick=dict(SCF=[[156, 140, 112], [156, 140, 112], [6, 2, -2], [6, 2, -2]], SCB=[[-4, -6, -8], [-4, -6, -8], [-18, -20, -18], [-18, -20, -18]])),
    lean=dict(slide=dict(SCF=0)), views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -8, 'sprint'], [-55, 8, 'slide']])
def w(n, **k): d = copy.deepcopy(J); d.update(k); json.dump(d, open(f'{H}/look_{n}.json', 'w'))
no = lambda *a: [u for u in J['use'] if u not in a]
w('m58'); w('m58z', size=[640, 560], span=2.6, center=[0, .35, 0], cols=2, neck=1, views=[[-14, 12, 'stand'], [165, 14, 'stand'], [40, 14, 'stand'], [28, 34, 'stand']])
w('m58n', use=no('WaistVest'), views=[[0, 4, 'stand'], [-35, 8, 'stand'], [180, 6, 'stand'], [35, 10, 'sprint'], [160, 8, 'sprint'], [-90, 4, 'slide'], [125, 6, 'stand'], [-30, 6, 'kick']])
w('m58v', use=no('SplitCoat', 'SplitCoatSleeve', 'PlainSash'), panels=[], shirt_tint=K, views=[[0, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [30, 30, 'stand']])
w('m58g', sets=J['sets'] + ['s47'], tag=J['tag'] + ['acc47'], use=J['use'] + ['WorkGlove'], tint={**J['tint'], 'WorkGlove': K}, neck=1, views=[[0, 4, 'stand'], [90, 4, 'stand'], [35, 6, 'sprint'], [165, 6, 'walk']])
