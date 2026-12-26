"""gen_c25.py <25|26|27> [slots]: part list of that Cloud outfit for KuraiClothTool_Add; "slots" also adds its slots to slots.json (Studio step)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); nr = sys.argv[1]
S = {'25': dict(CloudSlantVest='Chest'), '26': dict(CloudWrapTop='Chest', CloudRopeBelt='Waist', CloudRopeEnds='Waist'), '27': dict(CloudCropJacket='Chest', CloudCropSleeveR='Shoulder', CloudCropSleeveL='Shoulder', CloudLongTunic='Chest', CloudLongTunicFront='Waist', CloudLongTunicBack='Waist', CloudStripeWrap='Waist')}[nr]
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/cloud{nr}_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S[k], *v['center']) for k, v in d.items()))
