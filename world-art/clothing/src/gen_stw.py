"""prints the part list of the waist accessories of Stone for KuraiClothTool_Add. Does not write slots.json: add the 17 there (all "Acc") when they go into Studio"""
import json, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(W + '/models/stone_acc_waist_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], 'Acc', *v['center']) for k, v in d.items()))