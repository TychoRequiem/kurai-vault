"""looks_c27.py: writes the look files of Cloud 27 for look_c25.py. White light (game 0): no colours are tuned here. Shared pieces as in the table of helper-cloud-shared"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); parts = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
WH, BK, GR = '#d0cfcb', '#2b2b2e', '#9a9b9b'
SETS = dict(v27='cloud27', v57='mist57', sandshared='sandshared', mistshared='mistshared'); OWN = ['CloudCropJacket', 'CloudCropSleeve', 'CloudLongTunic', 'CloudLongTunicFront', 'CloudLongTunicBack', 'CloudStripeWrap']; USE = OWN + ['StraightShort', 'StraightHip', 'SandShinWrap', 'MistCuffSandal', 'SandFoot']
hide = lambda use: sorted({n for t in SETS.values() for n in parts(t) if n not in use and n[:-1] not in use})
b = dict(moving='27', sheet=[2048, 2048], game=0, maps={}, sets=list(SETS), tag=list(SETS.values()), shirt='cloud26_shirt.png', pants='leaf43_pants.png', shirt_tint=WH, pants_tint=GR, skin='#e8bb9b', hide=hide(USE), skirt=0,
         tint=dict(CloudCropJacket=BK, CloudCropSleeve=BK, CloudLongTunic=WH, CloudLongTunicFront=WH, CloudLongTunicBack=WH, CloudStripeWrap=BK, StraightShort=GR, StraightHip=GR, SandShinWrap=WH, MistCuffSandal=BK, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
w = lambda n, **k: json.dump(dict(b, **k), open(f'{H}/look_{n}.json', 'w'))
w('c27', views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-90, 4, 'stand'], [28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-90, 4, 'sprint2'], [150, 12, 'sprint2'], [-50, 8, 'slide'], [30, 6, 'kick2']])
w('c27z', size=[640, 640], cols=3, small=0, views=[[10, 10, 'stand', [0, .25, 0], 2.7], [170, 12, 'stand', [0, .25, 0], 2.7], [40, 24, 'stand', [0, .3, 0], 2.8], [-50, 10, 'sprint', [0, -.3, 0], 2.9], [0, 45, 'stand', [0, .8, 0], 2.4], [60, 6, 'walk', [0, -1.1, 0], 2.9]])
w('c27a', size=[420, 480], cols=3, hide=hide([u for u in USE if 'Crop' not in u]), views=[[14, 8, 'stand', [0, .1, 0], 3.4], [165, 10, 'stand', [0, .1, 0], 3.4], [-40, 10, 'sprint', [0, -.4, 0], 4.4]])
