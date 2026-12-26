"""look_stau_make.py: writes look_stau_<name>.json, one per outfit"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); LEA, LIN, BLK, MAR, MUS = '#463c38', '#b5ad98', '#303136', '#5f3944', '#9a7a48'; N = 'stone_acc_upper'; S = {N: N}; HB = {**S, 'f': 'hq'}; TB = {**S, 'mist_acc_upper': 'mist_acc_upper'}
C2 = lambda y, s, at, sp, p='stand': [y, s, p, at, sp]; HEAD, NECK = [0, 1.4, 0], [0, 1.0, 0]; F8 = [[0, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [-20, 8, 'raise']]
WG = lambda c: {f'WorkGlove{s}': c for s in 'RL'}
L = {
 '19': dict(script='look_t19.py', wear=['HandPlate', 'WorkGlove', 'TiedBand'], xsets={**TB, 's47': 'acc47'}, wtint={**WG(LEA), 'TiedBand': BLK}, off=['LongGloveL'], views=F8 + [C2(90, 6, [0, -.5, 0], 2.4), C2(50, 10, [-1.5, -.6, 0], 2.0), C2(-60, 10, [1.5, -.6, 0], 2.0), C2(150, 8, [0, 1.2, 0], 2.8)]),
 '20': dict(script='look_s52.py', wear=['RingCloth', 'TiedBand'], xsets=TB, wtint={'RingCloth': MUS, 'TiedBand': BLK}, views=F8 + [[90, 4, 'stand'], C2(-30, 14, NECK, 2.8), C2(150, 16, NECK, 2.8), C2(90, 10, NECK, 2.8)]),
 '21': dict(script='look_t21.py', wear=['BonePin', 'StoneBangleL', 'TiedBand'], xsets=TB, wtint={'TiedBand': BLK}, hair='low_ponytail', views=F8 + [C2(150, 8, HEAD, 2.6), C2(-90, 8, HEAD, 2.6), C2(50, 10, [-1.5, -.5, 0], 2.0), C2(130, 10, [-1.5, -.5, 0], 2.0)]),
 '22': dict(script='look_t22.py', wear=['RivetShoulderL', 'TiedBand'], xsets=TB, wtint={'RivetShoulderL': LEA, 'TiedBand': BLK}, own=[['stone_laceguard', 'stone_laceguard', 'sand_acc_upper', 'LaceGuardL', LEA]], views=F8 + [[90, 4, 'stand'], C2(40, 12, [-1.3, .4, 0], 2.6), C2(140, 12, [-1.3, .4, 0], 2.6), C2(20, 10, [-1.4, .8, 0], 2.6, 'raise')]),
 '23': dict(script='look_t23.py', wear=['StoneNecklace', 'HeadCloth'], xsets={**S, 'a46': 'acc46'}, wtint={'StoneNecklace': LEA, 'HeadCloth': MAR}, views=F8 + [[90, 4, 'stand'], C2(-20, 12, NECK, 2.8), C2(150, 14, NECK, 2.8), C2(-28, 8, NECK, 2.8, 'sprint')]),
 '24': dict(script='look_t24.py', wear=['BronzeRingL', 'Headband'], xsets=HB, wtint={'Headband': BLK}, neckband=1.07, views=F8 + [[90, 4, 'stand'], C2(40, 12, [-1.3, .4, 0], 2.6), C2(150, 12, [-1.2, .4, 0], 2.6), C2(-10, 10, NECK, 2.6)]),
 '60': dict(script='look_t60.py', wear=['TiedBand', 'CordWhistle'], xsets=TB, wtint={'TiedBand': BLK}, views=F8 + [[90, 4, 'stand'], C2(-20, 12, NECK, 2.8), C2(150, 12, NECK, 2.8), C2(90, 12, NECK, 2.8)]),
 '61': dict(script='look_t60.py', wear=['IronForearm', 'Headband'], xsets=HB, wtint={'IronForearm': LEA, 'Headband': BLK}, neckband=1.07, views=F8 + [[90, 4, 'stand'], C2(50, 8, [-1.5, -.3, 0], 2.2), C2(-120, 10, [1.5, -.3, 0], 2.2), C2(-10, 10, NECK, 2.6)]),
 '62': dict(script='look_t60.py', wear=['HeadScarf'], xsets={**S, 'a44': 'acc4446'}, wtint={'HeadScarf': LIN}, views=F8 + [[90, 4, 'stand'], C2(-30, 6, HEAD, 2.8), C2(150, 10, HEAD, 2.8), C2(180, 6, HEAD, 2.8, 'sprint')]),
 '62h': dict(base='look_t62.json', script='look_t60.py', wear=['FieldHat'], wtint={'FieldHat': MAR}, center=[0, -.2, 0], views=F8 + [[90, 4, 'stand'], C2(-30, 14, HEAD, 3.2), C2(150, 30, HEAD, 3.2), C2(-20, -18, HEAD, 3.2)]),
 '63': dict(script='look_t63.py', wear=['TiedBand', 'StoneBangleL'], xsets=TB, wtint={'TiedBand': BLK}, views=F8),
 '64': dict(script='look_t63.py', wear=['StoneBeadsL', 'Headband'], xsets=HB, wtint={'Headband': BLK}, neckband=1.0, views=F8 + [[90, 4, 'stand'], C2(40, 10, [-1.5, -.5, 0], 2.0), C2(140, 10, [-1.5, -.5, 0], 2.0), C2(-10, 10, NECK, 2.6)]),
 '65': dict(script='look_t63.py', wear=['DustCloth', 'HeadScarf'], xsets={**S, 'a44': 'acc4446', 's47': 'acc47'}, wtint={'DustCloth': LIN, 'HeadScarf': MUS, **WG(LEA)}, views=F8 + [[90, 4, 'stand'], C2(-30, 6, HEAD, 2.8), C2(100, 6, HEAD, 2.8), C2(180, 8, HEAD, 2.8)]),
}
L['65']['wear'].append('WorkGlove')
L['x1'] = dict(base='look_t19.json', script='look_t19.py', wear=['CordWhistle', 'RivetShoulderL', 'IronForearmL', 'DustCloth', 'FieldHat'], wtint={'RivetShoulderL': LEA, 'IronForearmL': LEA, 'DustCloth': LIN, 'FieldHat': BLK}, center=[0, -.2, 0], views=F8)
L['x2'] = dict(base='look_t61.json', script='look_t60.py', wear=['RingCloth', 'BronzeRingL', 'StoneBeadsL', 'BonePin'], wtint={'RingCloth': MUS}, off=['StoneShortTeeSleeveL', 'LongWrapL'], hair='high_ponytail', views=F8)
for k, v in L.items(): v.setdefault('base', f'look_t{k}.json'); v.setdefault('size', [400, 460]); v['cols'] = 4; v.setdefault('center', [0, -.4, 0]); v['span'] = 5.6; v['game'] = 0; json.dump(v, open(f'{H}/look_stau_{k}.json', 'w'))