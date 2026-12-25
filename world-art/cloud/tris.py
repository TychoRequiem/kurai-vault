"""triangles per kit piece (from the glb files) x copies in build.json; python tris.py"""
import json, collections, struct
g = collections.Counter(); L = 0
for f in ('rock', 'sky', 'land', 'homes', 'halls', 'props', 'trees'):
    with open(f'exp/{f}.glb', 'rb') as h: h.read(12); n = struct.unpack('<II', h.read(8))[0]; J = json.loads(h.read(n))
    for o in J['nodes']:
        if 'mesh' not in o or '__' not in o['name']: continue
        a, m = o['name'].split('__', 1)
        if m.startswith('_'): a, m = a + '_', m[1:]
        if m.startswith('col'): continue
        t = sum(J['accessors'][p['indices']]['count'] // 3 for p in J['meshes'][o['mesh']]['primitives'])
        if f == 'land' and a != 'passgate': L += t
        else: g[a] += t
b = json.load(open('exp/build.json')); c = collections.Counter(q[0] for k in 'BCFTUPY' for q in b[k]); S = collections.Counter()
for k in 'BCFTUPY':
    for q in b[k]: S[k] += g[q[0]]
print('land', L, dict(S), 'total', L + sum(S.values()), 'missing', [n for n in c if n not in g]); print(sorted(((g[n] * c[n], n, g[n], c[n]) for n in c), reverse=True)[:14])

