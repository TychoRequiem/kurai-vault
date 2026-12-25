"""prints the part list of the waist accessories of Sand for KuraiClothTool_Add. Does not write slots.json: add the six there when they go into Studio"""
import json, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(BroadBelt='Waist', ToggleBelt='Waist', SlantBelt='Acc', PegPouches='Acc', FlatScroll='Acc', DoubleRoll='Acc')
d = json.load(open(W + '/models/sand_acc_waist_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S[k], *v['center']) for k, v in d.items()))
print('lowest point', {k: round(v['center'][1] - v['size'][1] / 2, 3) for k, v in d.items()})
