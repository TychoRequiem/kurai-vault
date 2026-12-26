"""part list of Mist 59 for KuraiClothTool_Add; "python gen59.py slots" also adds its slots to slots.json (Studio step)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(BoatJacket='Collar', BoatJacketFront='Waist', BoatJacketBack='Waist', BoatSleeve='UpperArm', BoatSash='Waist', BoatSashEnds='Waist', RollLeg='Legs', StrawThong='Feet')
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/mist59_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S.get(k) or S[k[:-1]], *v['center']) for k, v in d.items()))
