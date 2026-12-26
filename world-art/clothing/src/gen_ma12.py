"""part list of the accessories of Mist 57, 58 and 59 for KuraiClothTool_Add. Does not touch slots.json: all are 'Acc'"""
import json, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(W + '/models/mist_acc12_parts.json')); print(', '.join('{"%s","%s","Acc",%.4f,%.4f,%.4f}' % (k, v['limb'], *v['center']) for k, v in d.items()))
