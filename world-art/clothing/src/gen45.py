"""part lists of Leaf 45 for KuraiClothTool_Add; also adds its slots to slots.json"""
import json, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(NightHood='Acc', NightCape='Chest', NightCapeArm='UpperArm', NightTank='Collar', NightPlates='Chest', NightHip='Legs', NightLeg='Legs', NightGlove='Arms', NightBoot='Feet')
p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
for t in ('leaf45hd', 'leaf45low'):
    d = json.load(open(f'{W}/models/{t}_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S.get(k) or S[k[:-1]], *v['center']) for k, v in d.items()))

