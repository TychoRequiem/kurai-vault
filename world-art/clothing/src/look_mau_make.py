"""look_mau_make.py: writes look_mau_<name>.json, one per outfit"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); LEA, LIN, BLK, SLATE = '#463c38', '#c6c9cf', '#2d313c', '#4b5d76'; N = 'mist_acc_upper'; HB = {N: N, 'f': 'hq'}
ST = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand']]; SP = [[-28, 8, 'sprint'], [90, 4, 'sprint']]; RA = [[-20, 8, 'raise']]
C2 = lambda y, s, p, at, sp: [y, s, p, at, sp]
L = {
 '17': dict(base='look_m17.json', off=['MistMottleLegShortR', 'MistMottleLegShortL'], script='look_sand.py', wear=['CrossStraps', 'Headband'], xsets=HB, wtint={'CrossStraps': LEA, 'Headband': BLK}, views=ST + SP + RA + [C2(-25, 12, 'stand', [0, .4, 0], 2.6), C2(155, 14, 'stand', [0, .4, 0], 2.6)]),
 '14': dict(base='look_m14.json', script='look_mist14.py', wear=['WaistCord', 'StickCloth'], wtint={'WaistCord': LIN, 'StickCloth': LIN}, hair='low_ponytail', views=ST + SP + RA + [C2(-20, 8, 'stand', [0, -.2, 0], 2.4), C2(-35, 8, 'stand', [0, 1.6, 0], 2.4)]),
 '15': dict(base='look_m15.json', script='look_s52.py', wear=['ThighCase', 'WorkGlove', 'Headband'], xsets={**HB, 's47': 'acc47'}, wtint={'ThighCase': LIN, **{'WorkGlove' + s: BLK for s in 'RL'}, 'Headband': BLK}, views=[[0, 4, 'stand'], [-90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [-90, 4, 'sprint'], [-20, 8, 'raise'], C2(-50, 10, 'stand', [.8, -1.4, 0], 2.6), C2(-120, 8, 'stand', [.8, -1.4, 0], 2.6)]),
 '16': dict(base='look_m16.json', script='look_s52.py', wear=['TiedBand', 'NoseCloth'], wtint={'TiedBand': BLK, 'NoseCloth': BLK}, views=ST + SP + [[180, 6, 'sprint'], C2(-30, 8, 'stand', [0, 1.1, 0], 2.8), C2(150, 8, 'stand', [0, 1.1, 0], 2.8)]),
 '13': dict(base='look_m13.json', script='look_m13.py', wear=['Neckerchief', 'TiedBand'], xsets={N: N, 's47': 'acc47'}, wtint={'Neckerchief': SLATE, 'TiedBand': BLK}, views=ST + SP + RA + [C2(-30, 12, 'stand', [0, .8, 0], 2.8), C2(150, 12, 'stand', [0, .8, 0], 2.8)]),
}
L['x1'] = dict(L['17'], wear=['WaistCord', 'ThighCase', 'NoseCloth', 'TiedBand'], xsets={N: N}, wtint={'WaistCord': LIN, 'ThighCase': LIN, 'NoseCloth': BLK, 'TiedBand': BLK}, views=[[-20, 6, 'stand'], [160, 8, 'stand'], [-28, 8, 'sprint'], [-90, 4, 'stand']])
L['x2'] = dict(L['15'], wear=['CrossStraps', 'StickCloth'], xsets={N: N}, wtint={'CrossStraps': LEA, 'StickCloth': LIN}, views=L['x1']['views'])
for k, v in L.items(): v.setdefault('size', [480, 560]); v['cols'] = 4; v['center'] = [0, -.4, 0]; v['span'] = 5.6; json.dump(v, open(f'{H}/look_mau_{k}.json', 'w'))

