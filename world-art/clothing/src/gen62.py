"""part list of Stone 62 for KuraiClothTool_Add; "python gen62.py slots" also adds its slots to slots.json (Studio step)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(StoneFolkTunic='Chest', StoneFolkTunicFront='Waist', StoneFolkTunicBack='Waist', StoneFolkSleeveR='UpperArm', StoneFolkSleeveL='UpperArm', StoneTieSleeveR='Arms', StoneTieSleeveL='Arms', StoneWaistApron='Waist', StoneApronBand='Waist')
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/stone62_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S[k], *v['center']) for k, v in d.items()))
