"""looks_c30.py: writes the look files of Cloud 30 for look_c30.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-cloud-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
BK, LG, PG = '#2b2b2e', '#9a9b9b', '#b9bab9'
SETS = dict(v30='cloud30', cloudshared='cloudshared', v21='stone21', v10='sand10', s47='acc47', sandshared='sandshared'); USE = ['CloudLongCoat', 'CloudLongCoatFront', 'CloudLongCoatBack', 'CloudFlatBelt', 'StoneHighNeck', 'PlainSleeve', 'WorkGlove', 'CloudPleatHip', 'CloudPleatLeg', 'SandOpenSandal', 'SandFoot']
hide = lambda use: sorted({n for t in SETS.values() for n in parts(t) if n not in use and n[:-1] not in use})
b = dict(moving='30', game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='leaf3_shirt.png', pants='leaf43_pants.png', shirt_tint=LG, pants_tint=PG, skin='#e0a985', hide=hide(USE),
         tint=dict(CloudLongCoat=BK, CloudLongCoatFront=BK, CloudLongCoatBack=BK, CloudFlatBelt=BK, StoneHighNeck=LG, PlainSleeve=LG, WorkGlove=BK, CloudPleatHip=PG, CloudPleatLeg=PG, CloudPleatLegR=PG, CloudPleatLegL=PG, SandOpenSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c30', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [30, 8, 'sprint'], [150, 12, 'sprint'], [-50, 8, 'slide'], [-30, 6, 'kick']])
w('c30z', size=[640, 640], cols=3, small=0, views=[[14, 10, 'stand', [0, .3, 0], 2.7], [168, 12, 'stand', [0, .3, 0], 2.7], [40, 30, 'stand', [.3, .8, 0], 2.2], [14, 6, 'stand', [0, -1.2, 0], 2.9], [168, 6, 'stand', [0, -1.2, 0], 2.9], [-60, 6, 'walk', [0, -1.2, 0], 3.2]])
