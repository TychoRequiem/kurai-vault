"""part list of Sand 8 for KuraiClothTool_Add; "python gen08.py slots" also adds its slots to slots.json (part 2)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(DuneTop='Chest', DuneSleeve='UpperArm', DuneCowl='Acc', DuneWaist='Waist', DuneDrape='Waist', DuneEnd='Waist', DuneShortHip='Legs', DuneShort='Legs')
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/sand08_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S.get(k) or S[k[:-1]], *v['center']) for k, v in d.items()))
