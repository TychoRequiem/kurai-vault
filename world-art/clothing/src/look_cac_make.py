"""look_cac_make.py: writes checks/cac_<nr>.json, one per Cloud outfit, for look_stau.py; prints the part list for KuraiClothTool_Add with "list" """
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(os.path.dirname(H), 'checks'); M = os.path.join(os.path.dirname(H), 'models')
ALL = json.load(open(M + '/cloud_acc_parts.json')); BK, GR, WH, CR, BR = '#2b2b2e', '#9a9b9b', '#d0cfcb', '#5f3944', '#463c38'
if 'list' in sys.argv: print(', '.join('{"%s","%s","Acc",%.4f,%.4f,%.4f}' % (k, v['limb'], *v['center']) for k, v in ALL.items())); sys.exit()
TINT = dict(LaceCincher=BK, HandDrum=BR, BundleBag=WH, PaperLantern=BK, InkHat=CR, CreamPack='#bfbdb7', WriteBoard=BK, ClayTeapot=BK, TeaTray=BK, ShellPlate=GR, ShellStrap=BK, IronPlateBelt=BK, CordBow=CR)
V = [[0, 4, 'stand'], [180, 6, 'stand'], [150, 10, 'stand', [0, .1, .2], 3.4], [25, 10, 'sprint'], [205, 8, 'sprint']]
L = {25: ('look_c25.py', ['LacquerFlask', 'BraidCuff']), 26: ('look_c26.py', ['CordBow']), 28: ('look_c28.py', ['IronRing', 'LaceCincher', 'HandDrum']), 29: ('look_c28.py', ['RingPendant', 'BundleBag']), 30: ('look_c25.py', ['PaperLantern', 'InkHat']),
     66: ('look_c25.py', ['SpinTop', 'CreamPack']), 67: ('look_c25.py', ['WriteBoard']), 68: ('look_c25.py', ['CordPin', 'ClayTeapot', 'TeaTray']), 69: ('look_c25.py', ['ShellPlate', 'ShellStrap', 'IronPlateBelt', 'LacquerBottle'])}
for n, (s, w) in L.items(): json.dump(dict(script=s, base=f'look_c{67 if n == 30 else n}.json', wear=w, xsets={'cloud_acc': 'cloud_acc'}, wtint={k: TINT.get(k, '#ffffff') for k in w}, views=V, size=[380, 480], cols=5, center=[0, -.35, 0], span=5.0, game=0), open(f'{K}/cac_{n}.json', 'w'))
for k, v in ALL.items(): c, s = v['center'], v['size']; print(k, v['tris'], *('%s %.2f/%.2f' % (a, c[i] - s[i] / 2, c[i] + s[i] / 2) for i, a in enumerate('xyz')))
