"""look_stw_make.py: writes checks/stw_<nr>.json and stw_<nr>_big.json, one per Stone outfit, for look_stw.py (see there)"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(os.path.dirname(H), 'checks'); M = os.path.join(os.path.dirname(H), 'models')
ALL = json.load(open(M + '/stone_acc_waist_parts.json')); N = 'stone_acc_waist'; LEA, BRN, BLK, MAR, TAN = '#463c38', '#574b46', '#303136', '#5f3944', '#989286'; MW, F = {'mist_acc_waist': 'mist_acc_waist'}, {'a44': 'acc4446'}
TINT = dict(RingCoil=LEA, HornPouch=LEA, RopeSack=BRN, WoodCase=LEA, BlanketRoll=TAN, PouchBelt=LEA, HipFlaps=LEA, WickerBasket=MAR, ScrollBox=MAR, MapCase=BLK, MalletBelt=LEA, TogglePouch=LEA, DrawBag=BRN, FramePack=BRN, FrameStraps=LEA, HipRoll=BRN)
V = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [205, 8, 'sprint'], [-25, 10, 'stand', [0, -.1, 0], 2.9], [205, 14, 'stand', [0, -.1, 0], 2.9], [-50, 8, 'slide']]
BIG = [[200, 14, 'stand', [0, .1, .5], 2.6], [150, 10, 'stand', [0, .1, .5], 2.6], [90, 6, 'stand', [.9, 0, 0], 2.8], [25, 10, 'stand', [0, 0, -.5], 2.6]]
# outfit: look script, worn (new and old), sets of the old ones
L = {19: ('look_t19.py', ['RingCoil', 'TogglePouch'], MW), 20: ('look_s52.py', ['RopeSack', 'NetFlask'], {}), 21: ('look_t21.py', ['HornPouch'], {}), 22: ('look_t22.py', ['WoodCase'], {}), 23: ('look_t23.py', ['BlanketRoll', 'WoodCanteen'], {}),
     24: ('look_t24.py', ['PlaitBelt', 'FramePack', 'FrameStraps'], F), 60: ('look_t60.py', ['PouchBelt', 'RoundShield'], {}), 61: ('look_t60.py', ['HipFlaps', 'HipGourd'], MW), 62: ('look_t60.py', ['WickerBasket', 'DrawBag'], MW),
     63: ('look_t63.py', ['WalkStaff', 'HipRoll'], {}), 64: ('look_t63.py', ['ScrollBox', 'MapCase'], {}), 65: ('look_t63.py', ['MalletBelt', 'DrawBag'], MW)}
for n, (s, w, x) in L.items():
    J = dict(script=s, base=f'look_t{n}.json', wear=w, xsets={N: N, **x}, wtint={k: TINT.get(k, '#ffffff') for k in w}, views=V, size=[380, 520], cols=8, center=[0, -.75 if n != 63 else -.45, 0], span=4.6 if n != 63 else 5.4, game=0)
    json.dump(J, open(f'{K}/stw_{n}.json', 'w')); J.update(views=BIG, size=[600, 520], cols=4); json.dump(J, open(f'{K}/stw_{n}_big.json', 'w'))
for k, v in ALL.items(): c, s = v['center'], v['size']; print(k, v['tris'], *('%s %.2f/%.2f' % (a, c[i] - s[i] / 2, c[i] + s[i] / 2) for i, a in enumerate('xyz')))