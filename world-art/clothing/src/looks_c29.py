"""looks_c29.py: writes the look files of Cloud 29 for look_c28.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-cloud-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
WH, BK, CH, CR = '#d0cfcb', '#2b2b2e', '#434346', '#5f3944'
SETS = dict(v29='cloud29', v07='sand07', sandshared='sandshared', mistshared='mistshared'); USE = ['CloudShortJacket', 'CloudShortSleeve', 'CloudCrossTunic', 'CloudCrossTunicFront', 'CloudCrossTunicBack', 'LongWrap', 'SandGatherHip', 'SandGatherLegShort', 'SandShinWrap', 'MistCuffSandal', 'SandFoot']
hide = lambda use: sorted({n for t in SETS.values() for n in parts(t) if n not in use and n[:-1] not in use})
b = dict(moving='29', sheet=[2048, 2048], game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='cloud29_shirt.png', pants='leaf43_pants.png', shirt_tint=CR, pants_tint=CH, skin='#e0a985', hide=hide(USE),
         tint=dict(CloudShortJacket=WH, CloudShortSleeve=WH, CloudCrossTunic=CR, CloudCrossTunicFront=CR, CloudCrossTunicBack=CR, LongWrap=BK, SandGatherHip=CH, SandGatherLegShort=CH, SandShinWrap=WH, MistCuffSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c29', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [30, 8, 'sprint'], [150, 12, 'sprint'], [-50, 8, 'slide'], [-30, 6, 'kick']])
w('c29z', size=[640, 640], cols=3, small=0, views=[[14, 10, 'stand', [0, .3, 0], 2.7], [168, 12, 'stand', [0, .3, 0], 2.7], [40, 30, 'stand', [.3, .7, 0], 2.2], [10, 4, 'stand', [-.3, -.5, 0], 1.5], [-28, 10, 'sprint', [0, -.7, 0], 2.7], [90, 8, 'sprint', [0, -.2, 0], 2.7]])
w('c29t', hide=hide([u for u in USE if 'Short' not in u or 'Leg' in u]), cols=2, views=[[14, 8, 'stand', [0, -.1, 0], 3.6], [180, 8, 'stand', [0, -.1, 0], 3.6]])
