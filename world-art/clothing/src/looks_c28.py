"""looks_c28.py: writes the look files of Cloud 28 for look_c28.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-cloud-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
WH, BK, LG = '#d0cfcb', '#2b2b2e', '#9a9b9b'
SETS = dict(v28='cloud28', cloudshared='cloudshared', stoneshared='stoneshared', sandshared='sandshared', mistshared='mistshared'); USE = ['CloudStraightVest', 'CloudPlaitRope', 'CloudArmGuard', 'MistWaistWrap', 'SandGatherHip', 'StoneBalloonLeg', 'CloudCordShin', 'MistCuffSandal', 'SandFoot']
hide = lambda use: sorted({n for t in SETS.values() for n in parts(t) if n not in use and n[:-1] not in use})
b = dict(game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='cloud28_shirt.png', pants='leaf43_pants.png', shirt_tint=LG, pants_tint=BK, skin='#a8714f', hide=hide(USE), skirt=0,
         tint=dict(CloudStraightVest=LG, CloudPlaitRope=WH, CloudArmGuard=LG, MistWaistWrap=BK, SandGatherHip=BK, StoneBalloonLeg=BK, CloudCordShin=WH, MistCuffSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c28', views=[[0, 4, 'stand'], [-90, 4, 'stand'], [180, 6, 'stand'], [90, 4, 'stand'], [28, 8, 'walk'], [-28, 8, 'sprint'], [-90, 4, 'sprint'], [200, -6, 'sprint'], [150, 12, 'sprint'], [40, 8, 'slide']])
w('c28z', size=[640, 640], cols=3, small=0, views=[[14, 10, 'stand', [0, .3, 0], 2.7], [168, 12, 'stand', [0, .3, 0], 2.7], [40, 34, 'stand', [.3, .7, 0], 2.2], [0, 6, 'stand', [.1, .6, 0], 1.2], [70, 10, 'sprint', [0, .3, 0], 2.7], [-60, 14, 'sprint', [0, .3, 0], 2.7]])
