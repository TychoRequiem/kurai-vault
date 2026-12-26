"""looks61.py: writes the look files of Stone 61 for look_t60.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-stone-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
BR, MA, DB, BK, MU, LI = '#574b46', '#5f3944', '#463c38', '#303136', '#9a7a48', '#b5ad98'
SETS = dict(v61='stone61', v07='sand07', stoneshared='stoneshared', sandshared='sandshared', mistshared='mistshared'); USE = ['StoneShortTee', 'StoneShortTeeSleeve', 'StoneLaceGuard', 'StoneFlatBelt', 'LongWrap', 'SandGatherHip', 'StoneBalloonLeg', 'SandShinWrap', 'MistCuffSandal', 'SandFoot']
hide = sorted({n for t in SETS.values() for n in parts(t) if n not in USE and n[:-1] not in USE})
b = dict(game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='leaf5_shirt.png', pants='leaf43_pants.png', shirt_tint=MA, pants_tint=MU, skin='#e0a985', hide=hide,
         tint=dict(StoneShortTee=MA, StoneShortTeeSleeve=MA, StoneLaceGuard=BR, StoneFlatBelt=DB, LongWrap=LI, SandGatherHip=MU, StoneBalloonLeg=MU, SandShinWrap=BK, MistCuffSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('t61', views=[[0, 4, 'stand'], [-90, 4, 'stand'], [180, 6, 'stand'], [28, 8, 'walk2'], [24, 8, 'sprint2'], [90, 4, 'sprint2'], [200, -6, 'sprint'], [45, 8, 'slide2'], [90, 4, 'sprint'], [-28, 8, 'sprint']])
w('t61z', size=[640, 640], cols=2, small=0, views=[[12, 10, 'stand', [0, .2, 0], 2.7], [168, 12, 'stand', [0, .2, 0], 2.7], [70, 8, 'sprint', [0, .2, 0], 2.9], [-24, 24, 'stand', [0, .5, 0], 2.7]])