"""make_look59.py: writes the look files of Mist 59. Everything of the shared set that 59 does not use is hidden. White light (game 0), as the other Mist pictures: no colours are tuned here"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(H) + '/models/'
JAC, SASH, TRO = '#3f4a66', '#a2acba', '#758296'
b = dict(moving='59', game=0, maps={}, sets=['v59', 'sandshared'], tag=['mist59', 'sandshared'], shirt='mist59_shirt.png', pants='mist59_pants.png', shirt_tint=JAC, pants_tint=TRO, skin='#d9a688',
         tint=dict(BoatJacket=JAC, BoatJacketFront=JAC, BoatJacketBack=JAC, BoatSleeve=JAC, BoatSash=SASH, BoatSashEnds=SASH, RollLeg=TRO, SandGatherHip=TRO, StrawThong=JAC, SandFoot='skin'), size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0)
use = ('SandFootR', 'SandFootL', 'SandGatherHip'); b['hide'] = [k for k in json.load(open(M + 'sandshared_parts.json')) if k not in use]
b['views'] = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [200, -6, 'sprint'], [-55, 8, 'slide']]
w = lambda n, d: json.dump(d, open(f'{H}/look_{n}.json', 'w')); w('m59', b)
w('m59z', dict(b, size=[640, 640], cols=2, views=[[-20, 8, 'stand', [0, .1, 0], 2.9], [165, 10, 'stand', [0, .1, 0], 2.9], [-25, 14, 'stand', [0, -2.2, 0], 2.4], [150, 12, 'stand', [0, -2.2, 0], 2.4]]))
w('m59n', dict(b, hide=b['hide'] + ['BoatSash', 'BoatSashEnds'], views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint']]))
w('m59c', dict(b, size=[640, 640], cols=2, views=[[-12, 12, 'stand', [.1, .65, -.5], 1.9], [165, 10, 'stand', [0, .5, .5], 1.9], [-20, 25, 'stand', [.4, -2.7, -.6], 1.3], [0, 2, 'stand', [0, -.7, -.5], 1.8]]))
