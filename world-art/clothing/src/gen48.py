"""part list of Sand 48 for KuraiClothTool_Add; "python gen48.py slots" also adds its slots to slots.json (Studio step)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = {k: 'Chest' for k in ('TravelCoat', 'TravelFrontR', 'TravelFrontL', 'TravelBack')}; S.update(TravelSleeve='UpperArm', SlitTunic='Collar', TunicSleeve='UpperArm')
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/sand48_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S.get(k) or S[k[:-1]], *v['center']) for k, v in d.items()))
