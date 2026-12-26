"""looks_c70.py: writes the look files of Cloud 69 (only shared and reused pieces, nothing of its own) and Cloud 70 for look_c25.py. White light (game 0): no colours are tuned here"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
WH, GR, BK, CR, CH = '#d0cfcb', '#9a9b9b', '#2b2b2e', '#5f3944', '#434346'
def base(SETS, T, **k):
    hide = sorted({n for t in SETS.values() for n in parts(t) if n not in T and n[:-1] not in T}); return dict(dict(moving='70', sheet=[2048, 1024], game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), pants='leaf43_pants.png', hide=hide, skirt=0, tint=T, size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0), **k)
b = base(dict(v70='cloud70', v68='cloud68', v08='sand08', cloudshared='cloudshared', sandshared='sandshared', mistshared='mistshared'), dict(CloudSlitSkirtFront=BK, CloudSlitSkirtBack=BK, CloudAshBelt=GR, CloudServerBlouse=CH, CloudServerSleeve=CH, DuneCowl=BK, CloudAshArm=CH, CloudAshShin=CH, SandGatherHip=CH, SandGatherLegShort=CH, MistCuffSandal=BK, SandFoot='skin'), shirt='cloud29_shirt.png', shirt_tint=CH, pants_tint=CH, skin='#e0a985')
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c70', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'walk'], [28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint2'], [150, 12, 'sprint2'], [-50, 8, 'slide'], [30, 6, 'kick2']])
w('c70z', size=[640, 640], cols=3, small=0, views=[[10, 10, 'stand', [0, .25, 0], 2.7], [170, 12, 'stand', [0, .25, 0], 2.7], [20, 10, 'stand', [0, -1.0, 0], 2.8]])
b = base(dict(v21='stone21', cloudshared='cloudshared', stoneshared='stoneshared', sandshared='sandshared', mistshared='mistshared', v70='cloud70'), dict(StoneHighNeck=BK, MistWaistWrap=CR, SandGatherHip=WH, StoneBalloonLeg=WH, SandShinWrap=BK, CloudArmGuard=GR, MistCuffSandal=BK, SandFoot='skin'), shirt='leaf3_shirt.png', shirt_tint=BK, pants_tint=WH, skin='#9a6240')
w('c69', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [150, 12, 'sprint2'], [-50, 8, 'slide']])
