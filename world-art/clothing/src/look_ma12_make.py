"""look_ma12_make.py: writes look_ma12_<name>.json for look_mau.py: accessories of Mist 57, 58 and 59 on their outfits. 59h: with the present Woven Hat; 58g: gloves of 58 from close by"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); N = 'mist_acc12'; LEA, LIN, BLK, SLATE, TEAL, CHAR = '#463c38', '#c6c9cf', '#2b3444', '#4b5d76', '#30505f', '#424b5c'
ST = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand']]; C2 = lambda y, s, p, at, sp: [y, s, p, at, sp]; W_ = '#ffffff'
T = {'StrawCape': SLATE, 'StrawCap': W_, 'StrawCapR': W_, 'StrawCapL': W_, 'LinenBand': LIN, 'BailScoop': SLATE, 'ToggleSatchel': CHAR, 'LunchBox': LIN, 'LacquerTube': SLATE, 'CloakRoll': TEAL, 'TiedBand': BLK, 'TogglePouch': '#3f3836', 'WovenHat': SLATE, 'Neckerchief': TEAL, 'WorkGlove': BLK, 'WorkGloveR': BLK, 'WorkGloveL': BLK}
UP, WA = {'mist_acc_upper': 'mist_acc_upper'}, {'mist_acc_waist': 'mist_acc_waist'}
L = {'57': dict(base='look_m57.json', script='look_m57.py', wear=['ToggleSatchel', 'LunchBox', 'TiedBand'], xsets={N: N, **UP}, views=ST + [[-28, 8, 'sprint'], [205, 8, 'sprint'], C2(-150, 14, 'stand', [0, 0, 0], 3.0), C2(150, 14, 'stand', [.1, 0, 0], 2.6), C2(25, 10, 'raise', [0, .4, 0], 3.6)]),
     '58': dict(base='look_m58.json', script='look_s52.py', wear=['LacquerTube', 'CloakRoll', 'TogglePouch', 'WorkGlove'], xsets={N: N, **WA, 's47': 'acc47'}, views=ST + [[-28, 8, 'sprint'], [205, 8, 'sprint'], C2(180, 10, 'stand', [0, .15, 0], 3.0), C2(140, 16, 'stand', [0, .15, 0], 3.0), C2(25, 10, 'raise', [0, .4, 0], 3.6)]),
     '59': dict(base='look_m59.json', script='look_ma12_p.py', wear=['StrawCape', 'StrawCap', 'LinenBand', 'BailScoop'], xsets={N: N}, views=ST + [[-28, 8, 'sprint'], [205, 8, 'sprint'], C2(-25, 12, 'stand', [0, .7, 0], 3.2), C2(150, 14, 'stand', [0, .4, 0], 3.4), C2(25, 10, 'raise', [0, .4, 0], 3.8)])}
L['59h'] = dict(L['59'], wear=L['59']['wear'] + ['WovenHat'], xsets={N: N, 'a46': 'acc46'}, views=[C2(0, 4, 'stand', [0, .7, 0], 4.0), C2(150, 10, 'stand', [0, .7, 0], 4.0), [-28, 8, 'sprint'], [-55, 8, 'slide']])
L['58g'] = dict(L['58'], views=[C2(-60, 6, 'stand', [-1.2, -.6, 0], 2.4), C2(20, 6, 'sprint', [0, -.3, 0], 4.4)])
for k, v in L.items(): v['wtint'] = T; v.setdefault('size', [480, 560]); v['cols'] = 4; v['center'] = [0, -.36, 0]; v['span'] = 5.9; json.dump(v, open(f'{H}/look_ma12_{k}.json', 'w')); print(k, v['base'])
