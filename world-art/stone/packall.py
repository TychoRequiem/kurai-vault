"""exp/*.json + plan + dressing -> exp/data_kit.png (colliders, light spots, mesh centres) and exp/data_place.png (every placement). Read in Studio as pixels."""
import json, os, sys
import plan as P, glbkit
D = P.D; r2 = lambda v: [r2(x) for x in v] if isinstance(v, (list, tuple)) else {a: r2(b) for a, b in v.items()} if isinstance(v, dict) else round(v, 2) if isinstance(v, float) else v
K = dict(pos={}, col={}, at={})
for n in ('homes', 'halls', 'props', 'props2'):
    f = f'{D}/exp/{n}.json'
    if not os.path.exists(f): continue
    j = json.load(open(f)); [K[a].update(j[a]) for a in K]
K['pos'] = {n: v[:3] for n, v in K['pos'].items()}
glbkit.pack(D + '/exp/data_kit.png', r2(K))
I = [[i['m'], i['x'], i['y'], i['z'], i['r'], i['s'], 'Buildings', i.get('t', 0)] for i in P.I]
if os.path.exists(D + '/dress.json'): I += [[i['m'], i['x'], i['y'], i['z'], i['r'], i['s'], i['g'], i.get('t', -1)] for i in json.load(open(D + '/dress.json'))]
glbkit.pack(D + '/exp/data_place.png', dict(I=I, F=json.load(open(D + '/func.json')))); print(len(I), 'placements', len(K['col']), 'kinds')
