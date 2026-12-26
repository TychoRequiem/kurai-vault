"""part list of Stone 24 for KuraiClothTool_Add; "python gen24.py slots" also adds its slots to slots.json (Studio step)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(StoneShoulderWrap='Chest', StoneWideSleeveR='Sleeves', StoneThongBelt='Waist', StoneLongClothFront='Waist', StoneLongClothBack='Waist')
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/stone24_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S[k], *v['center']) for k, v in d.items()))