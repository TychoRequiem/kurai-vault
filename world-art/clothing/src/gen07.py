"""part list of Sand 7 for KuraiClothTool_Add; "python gen07.py slots" also adds its slots to slots.json (part 2)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(SandDress='Chest', DressFront='Chest', DressBack='Chest', SandHip='Legs', LongWrap='Arms')
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/sand07_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S.get(k) or S[k[:-1]], *v['center']) for k, v in d.items()))
