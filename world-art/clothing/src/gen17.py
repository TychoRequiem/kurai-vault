"""part list of Mist 17 for KuraiClothTool_Add; "python gen17.py slots" also adds its slot to slots.json"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = dict(TealTop='Chest')
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/mist17_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S[k], *v['center']) for k, v in d.items()))
