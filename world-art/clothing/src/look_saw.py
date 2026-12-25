"""look_saw.py: writes the look files for the waist accessories of Sand (checks/saw_<name>.json, with a part list of only what is worn) from the look files of the outfits. python look_saw.py"""
import json, os
S = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(os.path.dirname(S), 'checks'); M = os.path.join(os.path.dirname(S), 'models')
ALL = json.load(open(M + '/sand_acc_waist_parts.json')); D, L = '#463c38', '#574b46'
TINT = dict(BroadBelt=D, SlantBelt=L, FlatScroll=L, DoubleRoll=L, ToggleBelt=D, PegPouches=L)
V = [[0, 4, 'stand'], [90, 4, 'stand'], [180, 6, 'stand'], [-28, 8, 'sprint'], [205, 8, 'sprint'], [-25, 10, 'stand', [0, -.35, 0], 2.7], [205, 14, 'stand', [0, -.35, 0], 2.7]]          # close: front, back
BIG = [[-20, 8, 'stand', [0, -.35, -.5], 1.5], [200, 14, 'stand', [0, -.35, .5], 1.9], [75, 10, 'stand', [.9, -.35, 0], 1.6], [180, -25, 'stand', [0, -.4, .5], 1.9]]
LOOKS = dict(a7=('look_s07.json', ['BroadBelt', 'SlantBelt', 'FlatScroll']), b11=('look_s11.json', ['DoubleRoll']), c48=('look_ss48.json', ['ToggleBelt']), d51=('look_s51.json', ['PegPouches']),
             e_plain=('look_s07t.json', ['BroadBelt', 'SlantBelt', 'FlatScroll']), f_dress=('look_s07.json', ['BroadBelt', 'DoubleRoll']), g_tunic=('look_s48t.json', ['ToggleBelt', 'PegPouches']))
for n, (f, worn) in LOOKS.items():
    J = json.load(open(f'{S}/{f}')); J['sets'].append('sand_acc_waist'); J['tag'].append(f'../checks/saw_{n}'); json.dump({k: ALL[k] for k in worn}, open(f'{K}/saw_{n}_parts.json', 'w')); J['tint'].update({k: TINT[k] for k in worn}); J['hide'] = J.get('hide', []) + ([] if 'SandGatherLegShort' in J['tint'] else ['SandGatherLegShortR', 'SandGatherLegShortL']); J.update(views=V, size=[380, 520], span=4.6, center=[0, -.75, 0], cols=7); json.dump(J, open(f'{K}/saw_{n}.json', 'w')); J.update(views=BIG, size=[640, 480], cols=4, hide=J['hide'] + ['body']); json.dump(J, open(f'{K}/saw_{n}_big.json', 'w'))
print({k: v['tris'] for k, v in ALL.items()})
