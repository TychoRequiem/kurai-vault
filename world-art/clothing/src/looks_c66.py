"""looks_c66.py: writes the look files of Cloud 66 for look_c25.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-cloud-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
WH, BK, CR, LG = '#d0cfcb', '#2b2b2e', '#5f3944', '#9a9b9b'
SETS = dict(v66='cloud66', v46='leaf46hd', sandshared='sandshared', mistshared='mistshared', cloudshared='cloudshared')
T = dict(CloudHoodVest=WH, CloudStripeSleeve=CR, WideShort=CR, WideHip=CR, MistPlainShin=BK, CloudShinGuard=LG, MistCuffSandal=BK, SandFoot='skin')
hide = sorted({n for t in SETS.values() for n in parts(t) if n not in T and n[:-1] not in T})
b = dict(game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='cloud26_shirt.png', pants='leaf43_pants.png', shirt_tint=WH, pants_tint=CR, skin='#a8714f', hide=hide, skirt=0, tint=T, size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c66', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint'], [150, 12, 'sprint'], [-50, 8, 'slide'], [30, 6, 'kick']])
w('c66z', size=[640, 640], cols=3, small=0, views=[[14, 10, 'stand', [0, .3, 0], 2.7], [168, 12, 'stand', [0, .3, 0], 2.7], [60, 30, 'stand', [.4, .6, 0], 2.2], [0, 6, 'stand', [.1, .6, 0], 1.3], [-60, 14, 'sprint', [0, .3, 0], 2.7], [120, 14, 'sprint', [0, .3, 0], 2.9]])
