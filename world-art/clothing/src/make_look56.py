"""make_look56.py: writes the look files of Mist 56. Everything of the shared set that 56 does not use is hidden. White light (game 0), as the other Mist pictures: no colours are tuned here"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(H) + '/models/'
TOP, APR, TRO, LEA = '#5b6b80', '#2c3d50', '#586276', '#463c38'
b = dict(moving='56', game=0, maps={}, sets=['v56', 'sandshared'], tag=['mist56', 'sandshared'], shirt='mist56_shirt.png', pants='leaf43_pants.png', shirt_tint=TOP, pants_tint=TRO, skin='#d9a688',
         tint=dict(CrossTop=TOP, TieSleevePuff=TOP, LongBib=APR, LongBibSkirt=APR, LongBibBow=APR, SandGatherHip=TRO, SandGatherLeg=TRO, PlainBoot=LEA), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
use = ('SandGatherLegR', 'SandGatherLegL', 'SandGatherHip'); b['hide'] = [k for k in json.load(open(M + 'sandshared_parts.json')) if k not in use]
b['views'] = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-55, 8, 'slide'], [165, 12, 'sprint']]
w = lambda n, d: json.dump(d, open(f'{H}/look_{n}.json', 'w')); w('m56', b)
w('m56z', dict(b, size=[640, 640], cols=2, views=[[-20, 8, 'stand', [0, .1, 0], 2.9], [165, 10, 'stand', [0, .1, 0], 2.9], [-25, 10, 'stand', [0, -2.0, 0], 2.6], [150, 12, 'stand', [0, -2.0, 0], 2.6]]))
t = dict(b, hide=b['hide'] + ['LongBib', 'LongBibBow'], views=[[0, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [200, -6, 'sprint']]); del t['moving']; w('m56t', t)
