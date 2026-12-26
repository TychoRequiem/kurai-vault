"""part list of Mist 14 for KuraiClothTool_Add; "python gen14.py slots" also adds its slots to slots.json (Studio step)"""
import json, os, sys, glob
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(TealWrap='Chest', TealSleeve='UpperArm', KnotBand='Waist', FogWrapTop='Waist', FogWrapFront='Waist', FogWrapBack='Waist', TightHip='Legs', TightShort='Legs')
d = json.load(open(f'{W}/models/mist14_parts.json')); p = json.load(open(W + '/src/slots.json'))
old = {q for f in glob.glob(W + '/models/*_parts.json') if 'mist14' not in f for q in json.load(open(f))}
if 'slots' in sys.argv: p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
else: old |= set(p)
print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S.get(k) or S[k[:-1]], *v['center']) for k, v in d.items())); print('names that already exist:', [k for k in d if k in old or k[:-1] in old])
