"""looks21.py: writes the look files of Stone 21 for look_t21.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-stone-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
MA, TA, BK, DB = '#5f3944', '#989286', '#303136', '#463c38'
SETS = dict(v21='stone21', l43='leaf43low', sandshared='sandshared', mistshared='mistshared'); OWN = ['StoneHighNeck', 'StoneOneRobe', 'StoneOneRobeFrontR', 'StoneOneRobeFrontL', 'StoneOneRobeBack', 'StoneOneSleeveR', 'StoneLaceBelt']; USE = OWN + ['HalfGlove', 'SandGatherHip', 'SandGatherLegShort', 'SandShinWrap', 'MistCuffSandal', 'SandFoot']
hide = lambda use: sorted({n for t in SETS.values() for n in parts(t) if n not in use and n[:-1] not in use})
b = dict(moving='21', game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='leaf3_shirt.png', pants='leaf43_pants.png', shirt_tint=BK, pants_tint=TA, skin='#c98f6c', hide=hide(USE),
         tint=dict({n: MA for n in OWN}, StoneHighNeck=BK, StoneLaceBelt=DB, HalfGlove=BK, SandGatherHip=TA, SandGatherLegShort=TA, SandShinWrap=BK, MistCuffSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('t21', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint2'], [150, 12, 'sprint2'], [-50, 8, 'slide'], [-30, 6, 'kick']])
w('t21z', size=[640, 640], cols=3, small=0, views=[[14, 14, 'stand', [0, .3, 0], 2.7], [168, 16, 'stand', [0, .3, 0], 2.7], [60, 30, 'stand', [.4, .6, 0], 2.2], [-60, 14, 'sprint', [0, .3, 0], 2.7], [4, 4, 'stand', [0, -.35, 0], 1.7], [120, 14, 'sprint', [0, .3, 0], 2.9]])
w('t21a', size=[420, 480], cols=3, hide=hide([u for u in USE if 'OneRobe' not in u and 'Sleeve' not in u and 'Belt' not in u]) + OWN[2:5], views=[[14, 8, 'stand', [0, .2, 0], 3.2], [165, 10, 'stand', [0, .2, 0], 3.2], [40, 8, 'sprint', [0, -.4, 0], 4.4]])
w('t21s', size=[640, 520], cols=2, small=0, views=[[0, 60, 'stand', [.6, 1.0, 0], 1.3], [-40, 30, 'stand', [.6, 1.0, -.3], 1.2], [180, 55, 'stand', [.6, 1.0, 0], 1.3], [-70, 40, 'sprint', [.7, 1.0, 0], 1.4]])
