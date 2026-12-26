"""gen21.py: part list of Stone 21 for KuraiClothTool_Add; "python gen21.py slots" also adds its slots to slots.json (Studio step)"""
import json, os, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = {k: 'Chest' for k in ('StoneHighNeck', 'StoneOneRobe', 'StoneOneRobeFrontR', 'StoneOneRobeFrontL', 'StoneOneRobeBack')}; S.update(StoneOneSleeveR='UpperArm', StoneLaceBelt='Waist')
if 'slots' in sys.argv: p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(f'{W}/models/stone21_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S[k], *v['center']) for k, v in d.items()))
if 'bones' in sys.argv:
    for q in json.load(open(f'{W}/models/stone21_bones.json')): print(q['part'], q['pre'], q['tris'], 'centre', [round(v, 4) for v in q['centre']], 'size', [round(v, 3) for v in q['size']], 'tail', q['tail'], *[(b['name'], b['torso'], b['part']) for b in q['bones'][:5]], sep='\n  ')
