"""look_sau_make.py: writes look_sau_<name>.json, one per outfit"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); SAND, LINEN = '#989286', '#d0cfcb'
ST = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand']]; SP = [[-28, 8, 'sprint'], [90, 4, 'sprint']]; RA = [[-20, 8, 'raise'], [180, 10, 'raise']]
C2 = lambda y, s, p, *b: [y, s, p, [0, 1.1, 0], b[0] if b else 3.8]
sh = lambda t: {t + s: SAND for s in 'RL'}
L = {
 '52': dict(base='look_s52.json', script='look_s52.py', neck=1, wear=['LayerPlates'], wtint=sh('LayerPlates'), views=ST + SP + RA + [[-65, 10, 'stand', [1.4, .7, 0], 2.2]]),
 '49': dict(base='look_s49.json', script='look_s49.py', wear=['TwinPlates'], wtint=sh('TwinPlates'), views=ST + SP + RA + [C2(-30, 12, 'stand')]),
 '09': dict(base='look_s09.json', script='look_sand09.py', wear=['RoundCap', 'NapeCloth', 'Headband'], xsets={'sand_acc_upper': 'sand_acc_upper', 'f': 'hq'}, wtint={**{'RoundCap' + s: '#aaa598' for s in 'RL'}, 'NapeCloth': '#bfbdb7', 'Headband': '#303136'}, hair='long_loose', views=ST + SP + RA + [C2(150, 12, 'stand')]),
 '08': dict(base='look_s08.json', script='look_s08.py', neck=1, wear=['LaceGuardR'], wtint={'LaceGuardR': '#574b46'}, views=[[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [-90, 4, 'sprint'], [-20, 8, 'raise'], [-25, 8, 'stand', [1.5, -.4, 0], 2.0], [-70, 8, 'stand', [1.5, -.4, 0], 2.0]]),
 '10': dict(base='look_s10.json', script='look_s10.py', off=['SandGatherLegShortR', 'SandGatherLegShortL'], wear=['DesertCloth', 'DesertPlate'], wtint={'DesertCloth': LINEN}, views=ST + SP + [[180, 4, 'sprint'], C2(-30, 8, 'stand', 2.6), C2(150, 8, 'sprint', 2.8)]),
 '53': dict(base='look_s53.json', script='look_s53.py', wear=['LinenCap'], wtint={'LinenCap': LINEN}, views=ST + SP + [[200, -6, 'sprint'], C2(-30, 10, 'stand', 2.6), C2(150, 10, 'stand', 2.6)]),
}
# on another outfit: two views each
TW = [[-20, 6, 'stand'], [160, 8, 'stand'], [-28, 8, 'sprint'], [-20, 8, 'raise']]; O = lambda b, w, **k: dict(L[b], wear=w, views=TW, **k)
L['x1'] = O('49', ['LayerPlates'], wtint=sh('LayerPlates')); L['x2'] = O('52', ['RoundCap', 'DesertCloth', 'DesertPlate'], wtint={**sh('RoundCap'), 'DesertCloth': LINEN}); L['x3'] = O('08', ['TwinPlates', 'LinenCap'], wtint={**sh('TwinPlates'), 'LinenCap': LINEN}); L['x4'] = O('10', ['LaceGuardR', 'NapeCloth', 'Headband'], wtint={'LaceGuardR': '#463c38', 'NapeCloth': '#664548', 'Headband': '#303136'}, xsets=L['09']['xsets'], hair='low_ponytail')
for k, v in L.items(): v.setdefault('size', [480, 560]); v.setdefault('cols', 4); v['center'] = [0, .1, 0]; v['span'] = 5.2; json.dump(v, open(f'{H}/look_sau_{k}.json', 'w'))