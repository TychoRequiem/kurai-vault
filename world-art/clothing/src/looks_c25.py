"""looks_c25.py: writes the look files of Cloud 25 for look_c25.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-cloud-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
WH, BK, CH, CR, LG = '#d0cfcb', '#2b2b2e', '#434346', '#5f3944', '#9a9b9b'
SETS = dict(v25='cloud25', v21='stone21', d3='leaf3', sandshared='sandshared', mistshared='mistshared'); USE = ['CloudSlantVest', 'StoneHighNeck', 'LongGlove', 'MistWaistWrap', 'SandGatherHip', 'SandGatherLegShort', 'MistPlainShin', 'MistCuffSandal', 'SandFoot']
if os.path.exists(f'{W}/models/cloudshared_parts.json') and 'CloudShinGuardR' in parts('cloudshared'): SETS['cloudshared'] = 'cloudshared'; USE.append('CloudShinGuard')
hide = lambda use: sorted({n for t in SETS.values() for n in parts(t) if n not in use and n[:-1] not in use})
b = dict(game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='leaf3_shirt.png', pants='leaf43_pants.png', shirt_tint=BK, pants_tint=CH, skin='#a8714f', hide=hide(USE), skirt=0,
         tint=dict(CloudSlantVest=WH, StoneHighNeck=BK, LongGlove=BK, MistWaistWrap=CR, SandGatherHip=CH, SandGatherLegShort=CH, MistPlainShin=BK, CloudShinGuard=LG, MistCuffSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c25', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint'], [150, 12, 'sprint'], [-50, 8, 'slide'], [30, 6, 'kick']])
w('c25z', size=[640, 640], cols=3, small=0, views=[[14, 10, 'stand', [0, .3, 0], 2.7], [168, 12, 'stand', [0, .3, 0], 2.7], [60, 30, 'stand', [.4, .6, 0], 2.2], [0, 6, 'stand', [.5, .7, 0], 1.1], [-60, 14, 'sprint', [0, .3, 0], 2.7], [120, 14, 'sprint', [0, .3, 0], 2.9]])
