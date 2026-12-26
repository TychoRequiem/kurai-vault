"""looks22.py: writes the look files of Stone 22 for look_t22.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-stone-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
BR, MA, TR, BK, LI = '#574b46', '#5f3944', '#303136', '#303136', '#b5ad98'
SETS = dict(v22='stone22', v10='sand10', v07='sand07', sandshared='sandshared', mistshared='mistshared'); USE = ['StoneLoopJacket', 'StoneDropFront', 'StoneDropBack', 'PlainSleeveR', 'LongWrapL', 'MistWaistWrap', 'SandGatherHip', 'SandGatherLegShort', 'SandShinWrap', 'MistCuffSandal', 'SandFoot']
hide = sorted({n for t in SETS.values() for n in parts(t) if n not in USE and n[:-1] not in USE})
b = dict(moving='22', game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='stone19_shirt.png', pants='leaf43_pants.png', shirt_tint=MA, pants_tint=TR, skin='#e0a985', hide=hide,
         tint=dict(StoneLoopJacket=BR, StoneDropFront=MA, StoneDropBack=MA, PlainSleeve=MA, LongWrap=BK, MistWaistWrap=MA, SandGatherHip=TR, SandGatherLegShort=TR, SandShinWrap=LI, MistCuffSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('t22', views=[[0, 4, 'stand'], [-90, 4, 'stand'], [180, 6, 'stand'], [28, 8, 'walk2'], [24, 8, 'sprint2'], [90, 4, 'sprint2'], [200, -6, 'sprint'], [45, 8, 'slide2'], [90, 4, 'stand'], [-28, 8, 'sprint'], [165, 10, 'sprint2'], [30, 6, 'kick2']])
w('t22z', size=[640, 640], cols=3, small=0, views=[[12, 10, 'stand', [0, .2, 0], 2.7], [168, 12, 'stand', [0, .2, 0], 2.7], [40, 6, 'stand', [0, -1.0, 0], 2.9]])
