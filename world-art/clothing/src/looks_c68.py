"""looks_c68.py: writes the look files of Cloud 68 for look_c25.py. White light (game 0): no colours are tuned here. Only the sash is shared (MistWaistWrap)"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
WH, BK, CR, CH, ST = '#d0cfcb', '#2b2b2e', '#5f3944', '#434346', '#c4b78f'
SETS = dict(v68='cloud68', mistshared='mistshared')
T = dict(CloudServerBlouse=ST, CloudServerSleeve=ST, CloudWaistcoat=CR, CloudPleatSkirtFront=CH, CloudPleatSkirtBack=CH, CloudClothShoe=BK, MistWaistWrap=WH)
hide = sorted({n for t in SETS.values() for n in parts(t) if n not in T and n[:-1] not in T})
b = dict(moving='68', sheet=[2048, 2048], game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='cloud29_shirt.png', pants='leaf43_pants.png', shirt_tint=ST, pants_tint=CH, skin='#cf9a70', hide=hide, skirt=0, tint=T, size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c68', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'walk'], [28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint2'], [150, 12, 'sprint2'], [-50, 8, 'slide'], [30, 6, 'kick2']])
w('c68z', size=[640, 640], cols=3, small=0, views=[[10, 10, 'stand', [0, .25, 0], 2.7], [170, 12, 'stand', [0, .25, 0], 2.7], [40, 24, 'stand', [0, .3, 0], 2.8], [30, 14, 'stand', [0, -2.4, 0], 2.8], [-60, 8, 'walk', [0, -1.6, 0], 3.2], [60, 6, 'walk', [0, -1.6, 0], 3.2]])
