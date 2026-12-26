"""gen_c28.py <28|29|30> [slots]: part list of that Cloud outfit for KuraiClothTool_Add; "slots" also adds its slots to slots.json (Studio step)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); nr = sys.argv[1]
S = {'28': dict(CloudStraightVest='Chest', CloudPlaitRope='Chest'), '29': dict(CloudShortJacket='Chest', CloudShortSleeveR='Shoulder', CloudShortSleeveL='Shoulder', CloudCrossTunic='Chest', CloudCrossTunicFront='Waist', CloudCrossTunicBack='Waist'), '30': dict(CloudLongCoat='Chest', CloudLongCoatFront='Waist', CloudLongCoatBack='Waist', CloudFlatBelt='Waist')}[nr]
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/cloud{nr}_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S[k], *v['center']) for k, v in d.items()))
