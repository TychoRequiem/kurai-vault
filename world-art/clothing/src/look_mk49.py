"""look_mk49.py: writes look_s49.json (standing and in motion), look_s49b.json (the same movements with stiff legs, to compare), look_s49z.json (close). Hides every shared part this outfit does not use, also ones that are added later"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); BL = TR = '#303136'
parts = lambda n: list(json.load(open(f'{os.path.dirname(H)}/models/{n}_parts.json')))
hide = ['DuskLegR', 'DuskLegL'] + [n for n in parts('sand07') if not n.startswith('LongWrap')] + [n for n in parts('sandshared') if n[:-1] not in ('SandOpenSandal', 'SandFoot')]
C = dict(walk=dict(WR=[[-9, -11, -10], [-17, -22, -24]], WL=[[17, 22, 24], [9, 11, 10]]), sprint=dict(WR=[[-13, -15, -14], [-32, -44, -50]], WL=[[30, 40, 44], [13, 14, 13]]), slide=dict(WR=[[-13, -15, -14], [-38, -54, -60]], WL=[[-8, -10, -9], [-14, -17, -17]]))
J = dict(sets=['v49', 'v07', 'sandshared'], tag=['sand49', 'sand07', 'sandshared'], shirt='sand49_shirt.png', pants='leaf43_pants.png', shirt_tint='#664548', pants_tint=TR, skin='#c68a63', tint=dict(DuskTop=BL, DuskSash='#664548', DuskHip=TR, DuskLegR=TR, DuskLegL=TR, LongWrap='#d0cfcb', SandOpenSandal='#574b46', SandFoot='skin'),
    size=[420, 640], span=5.4, center=[0, -.8, 0], cols=4, heady=0, bones='sand49_bones.json', stem='v49', hide=hide, panels=['DuskLegR', 'DuskLegL'], cloth=C, views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-35, 10, 'stand'], [-28, 8, 'walk'], [90, 4, 'walk'], [-28, 8, 'sprint'], [90, 4, 'sprint'], [160, 8, 'sprint'], [200, -20, 'sprint'], [-55, 8, 'slide'], [90, 4, 'slide']])
w = lambda n, **k: json.dump({**J, **k}, open(f'{H}/look_{n}.json', 'w'))
w('s49'); w('s49b', cloth={}, views=[[90, 4, 'walk'], [90, 4, 'sprint'], [160, 8, 'sprint'], [90, 4, 'slide']])
w('s49z', size=[640, 640], cols=3, views=[[0, 6, 'stand', [0, .4, 0], 2.8], [35, 18, 'stand', [0, .5, 0], 2.8], [180, 12, 'stand', [0, .4, 0], 2.8], [145, 22, 'stand', [0, .5, 0], 2.8], [0, 4, 'stand', [0, -1.9, 0], 3.2], [40, 6, 'stand', [0, -1.9, 0], 3.2]])
