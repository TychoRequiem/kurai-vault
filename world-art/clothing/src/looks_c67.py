"""looks_c67.py: writes the look files of Cloud 67 for look_c25.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-cloud-shared; the black shirt is StoneHighNeck of 21 with NightSleeve of Sand 9"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
GR, BK, CR, GD = '#9a9b9b', '#2b2b2e', '#5f3944', '#5c5d62'
SETS = dict(v67='cloud67', v21='stone21', v09='sand09', stoneshared='stoneshared', sandshared='sandshared', mistshared='mistshared', cloudshared='cloudshared')
T = dict(CloudTabard=GR, CloudTabardFront=GR, CloudTabardBack=GR, StoneHighNeck=BK, NightSleeve=BK, CloudArmGuard=GD, MistWaistWrap=CR, SandGatherHip=BK, StoneBalloonLong=BK, SandOpenSandal=BK, SandFoot='skin')
hide = sorted({n for t in SETS.values() for n in parts(t) if n not in T and n[:-1] not in T})
b = dict(moving='67', sheet=[2048, 1024], game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='leaf3_shirt.png', pants='leaf4_pants.png', shirt_tint=BK, pants_tint=BK, skin='#e8bb9b', hide=hide, skirt=0, tint=T, size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c67', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint2'], [150, 12, 'sprint2'], [-50, 8, 'slide'], [30, 6, 'kick2']])
w('c67z', size=[640, 640], cols=3, small=0, views=[[10, 10, 'stand', [0, .25, 0], 2.7], [170, 12, 'stand', [0, .25, 0], 2.7], [40, 24, 'stand', [0, .3, 0], 2.8], [-50, 10, 'sprint', [0, -.3, 0], 2.9], [20, 12, 'sprint', [0, -1.3, 0], 3.2], [60, 6, 'walk', [0, -1.1, 0], 2.9]])
