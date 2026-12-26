"""looks23.py: writes the look files of Stone 23 for look_t23.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-stone-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
MU, MA, TR, BK = '#9a7a48', '#5f3944', '#463c38', '#303136'
SETS = dict(v23='stone23', v09='sand09', s47='acc47', sandshared='sandshared', mistshared='mistshared'); USE = ['StoneOpenVest', 'StoneOpenVestFront', 'StoneOpenVestBack', 'StoneLongShirt', 'NightSleeve', 'WorkGlove', 'MistWaistWrap', 'SandGatherHip', 'SandGatherLegShort', 'SandShinWrap', 'MistCuffSandal', 'SandFoot']
hide = sorted({n for t in SETS.values() for n in parts(t) if n not in USE and n[:-1] not in USE})
b = dict(moving='23', game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='stone23_shirt.png', pants='leaf43_pants.png', shirt_tint=BK, pants_tint=TR, skin='#e0a985', hide=hide,
         tint=dict(StoneOpenVest=MU, StoneOpenVestFront=MU, StoneOpenVestBack=MU, StoneLongShirt=BK, NightSleeve=BK, WorkGlove=BK, MistWaistWrap=MA, SandGatherHip=TR, SandGatherLegShort=TR, SandShinWrap=BK, MistCuffSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('t23', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'walk'], [-24, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-45, 8, 'slide'], [165, 10, 'sprint'], [-30, 6, 'kick']])
w('t23z', size=[640, 640], cols=3, small=0, views=[[12, 10, 'stand', [0, .2, 0], 2.7], [168, 12, 'stand', [0, .2, 0], 2.7], [14, 2, 'stand', [0, -1.0, 0], 2.9], [170, 2, 'stand', [0, -1.0, 0], 2.9]])
w('t23n', hide=hide + ['MistWaistWrap'], size=[420, 480], span=3.6, center=[0, -.1, 0], cols=2, views=[[-24, 8, 'stand'], [160, 8, 'stand']])
w('t23p', size=[560, 560], cols=3, views=[[-45, 8, 'slide', [0, -.9, 0], 3.4], [-30, 6, 'kick', [0, -.6, 0], 3.6], [-100, 6, 'kick', [0, -.6, 0], 3.6], [0, 6, 'stand', [0, .1, 0], 2.8], [180, 6, 'stand', [0, .1, 0], 2.8], [90, 4, 'sprint', [0, -1.0, 0], 3.4]])
w('t23s', hide=hide + ['StoneOpenVest', 'StoneOpenVestFront', 'StoneOpenVestBack'], cols=3, views=[[0, 4, 'stand'], [35, 8, 'stand'], [-24, 8, 'sprint']])