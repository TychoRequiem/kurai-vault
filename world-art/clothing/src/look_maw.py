"""look_maw.py: writes the look files for the waist accessories of Mist (checks/maw_<name>.json, with a part list of only what is worn) from the look files of the outfits. python look_maw.py"""
import json, os
S = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(os.path.dirname(S), 'checks'); M = os.path.join(os.path.dirname(S), 'models')
ALL = json.load(open(M + '/mist_acc_waist_parts.json')); D = '#463c38'
TINT = dict(TogglePouch=D, DrawBag='#30505f', PaperUmbrella='#435a86', MediCase='#3a322f', ToggleCoil=D, CaneFlask=D, HipGourd=D, BandScroll='#2d313c')
V = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [205, 8, 'sprint'], [-25, 10, 'stand', [0, -.35, 0], 2.7], [205, 14, 'stand', [0, -.35, 0], 2.7], [-50, 8, 'slide']]          # close: front, back
BIG = [[200, 14, 'stand', [0, -.25, .5], 2.1], [155, 10, 'stand', [0, -.25, .5], 2.1], [90, 6, 'stand', [.9, -.25, 0], 2.1], [180, -25, 'stand', [0, -.3, .5], 2.1]]
BIGF = [[-25, 10, 'stand', [.3, -.25, -.5], 1.6], [40, 10, 'stand', [.4, -.25, -.5], 1.6], [195, 10, 'stand', [0, .3, .5], 2.6], [150, 10, 'stand', [0, .3, .5], 2.6]]
W = {13: ['TogglePouch', 'CaneFlask'], 14: ['DrawBag', 'BandScroll'], 15: ['WrapRoll', 'CaneTube'], 16: ['TogglePouch', 'ToggleCoil'], 17: ['TogglePouch', 'HipGourd'], 18: ['PaperUmbrella', 'ReedMat', 'MediCase']}
for n, w in W.items():
    worn = [k for k in w if k in ALL]
    if not worn: continue
    J = json.load(open(f'{S}/look_m{n}.json')); J['sets'].append('mist_acc_waist'); J['tag'].append(f'../checks/maw_{n}'); json.dump({k: ALL[k] for k in worn}, open(f'{K}/maw_{n}_parts.json', 'w')); J['tint'].update({k: TINT.get(k, '#ffffff') for k in worn})
    if 'use' in J: J['use'] += worn
    if n == 17: J['hide'] += ['MistMottleLegShortR', 'MistMottleLegShortL']
    J.update(views=V, size=[380, 520], span=4.6, center=[0, -.75, 0], cols=8); J['game'] = 1; json.dump(J, open(f'{K}/maw_{n}.json', 'w'))
    J.update(views=BIGF if n == 18 else BIG, size=[640, 480], cols=4); json.dump(J, open(f'{K}/maw_{n}_big.json', 'w'))
print({k: v['tris'] for k, v in ALL.items()}); print('lowest', {k: round(v['center'][1] - v['size'][1] / 2, 3) for k, v in ALL.items()})
