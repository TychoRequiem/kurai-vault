"""look_mk14.py: writes look_m14.json (the eight views), look_m14b.json (four more), look_m14z.json (close), look_m14s.json (without the skirt: fogshort). Hides every shared part this outfit does not use"""
import json, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = lambda t: list(json.load(open(f'{W}/models/{t}_parts.json')))
MS = os.path.exists(f'{W}/models/mistshared_parts.json') and [q for q in P('mistshared') if 'Sandal' in q or 'Foot' in q or 'Toe' in q]
keep = ['SandShinWrap', 'SandFoot'] + ([] if MS else ['OpenSandal', 'BareToes']); sets, tag = ['v14', 'sandshared'], ['mist14', 'sandshared']
if MS: sets.append('mistshared'); tag.append('mistshared'); keep += [q[:-1] for q in MS]
else: sets.append('l4'); tag.append('leaf4low')
hide = sorted({q for t in tag[1:] for q in P(t) if q[:-1] not in keep})
T = '#2c4a5a'; D = '#2d313c'; F = '#2d313c'
tint = {'TealWrap': T, 'TealSleeve': T, 'KnotBand': D, 'FogWrap': '#666a7c', 'FogWrapTop': '#666a7c', 'TightHip': F, 'TightShort': F, 'SandShinWrap': '#c6c9cf', 'OpenSandal': F, 'BareToes': 'skin', 'SandFoot': 'skin'}
for q in MS or []: tint[q[:-1]] = 'skin' if 'Foot' in q or 'Toe' in q else F
two = lambda a, b: [a, a, b, b]
cloth = {'walk': {'F': two([29, 33, 30], [-2, -5, -7]), 'B': two([4, -1, -4], [-29, -33, -30])},
         'sprint': {'F': two([67, 71, 66], [-6, -12, -16]), 'B': two([-8, -16, -22], [-54, -58, -57])},
         'slide': {'F': two([120, 92, 84], [24, 27, 22]), 'B': two([-4, -8, -11], [-6, -9, -12])},
         'kick': {'F': two([168, 158, 122], [2, 0, -2]), 'B': two([2, -3, -5], [-17, -19, -18])}}
J = dict(sets=sets, tag=tag, shirt='sand49_shirt.png', pants='mist14_pants.png', shirt_tint='#c6c9cf', pants_tint=F, skin='#e0a985', tint=tint, hide=hide, size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, cloth=cloth)
def w(n, views, **k): json.dump({**J, **k, 'views': views}, open(f'{W}/src/look_{n}.json', 'w'))
e_ = [0, -.8, 0]; w('m14', [[0, 4, 'stand', e_, 6.4], [90, 4, 'stand', e_, 6.4], [180, 6, 'stand', e_, 6.4], [-28, 8, 'walk'], [90, 4, 'sprint'], [-28, 8, 'sprint'], [200, -4, 'sprint'], [-55, 8, 'slide']])
w('m14b', [[0, 4, 'slide'], [90, 4, 'slide'], [28, 8, 'walk'], [-90, 4, 'sprint']])
c = [0, .2, 0]; d = [0, -1.2, 0]; w('m14z', [[0, 6, 'stand', c, 2.9], [-35, 14, 'stand', c, 2.9], [180, 8, 'stand', c, 2.9], [0, 2, 'stand', d, 2.9], [35, 6, 'walk', d, 2.9], [180, 2, 'stand', d, 2.9]], size=[640, 640], cols=3)
w('m14s', [[0, 4, 'stand', e_, 6.4], [180, 6, 'stand', e_, 6.4], [-28, 8, 'sprint'], [200, -4, 'sprint']], skirt=0, hide=hide + ['FogWrapTop'])
