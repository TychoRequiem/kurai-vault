"""part list of the accessories of Leaf 47 (and its trousers) for KuraiClothTool_Add; also adds the slots to slots.json"""
import json, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = dict(Neckerchief='Acc', WorkBelt='Waist', WorkPouch='Acc', LineReel='Acc', WorkGlove='Acc', WorkHip='Legs', WorkLeg='Legs')
p = json.load(open(W + '/src/slots.json')); p.update(S); json.dump(p, open(W + '/src/slots.json', 'w'))
d = json.load(open(W + '/models/acc47_parts.json')); print(', '.join('{"%s","%s","%s",%.4f,%.4f,%.4f}' % (k, v['limb'], S.get(k) or S[k[:-1]], *v['center']) for k, v in d.items()))
