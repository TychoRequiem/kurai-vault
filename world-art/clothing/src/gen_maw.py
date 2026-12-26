"""prints the part list of the waist accessories of Mist for KuraiClothTool_Add. Does not write slots.json: add the eleven there (all "Acc") when they go into Studio"""
import json, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(W + '/models/mist_acc_waist_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], 'Acc', *v['center']) for k, v in d.items()))
for k, v in d.items(): c, s = v['center'], v['size']; print(k, v['tris'], *('%s %.2f/%.2f' % (a, c[i] - s[i] / 2, c[i] + s[i] / 2) for i, a in enumerate('xyz')))
