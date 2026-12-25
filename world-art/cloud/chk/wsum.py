import json, struct, os, collections
D = r'C:\Users\matvo\Documents\Claude Game\world-art\stone'; w = {}
for o in 'land rocks0 rocks1 rocks2 homes halls halls2 props props2 yard round2 merged edge3 fix3 green'.split():
    b = open(f'{D}/exp/{o}.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + n])
    for d in J['nodes']:
        if 'mesh' in d and d['name'].split('_')[0].rstrip('0123456789') in ('wall', 'mesa', 'feet', 'gorge', 'gl') or d['name'].startswith(('mesa', 'gorge')) and 'mesh' in d:
            w.setdefault(d['name'], []).append((o, sum(J['accessors'][p['indices']]['count'] // 3 for p in J['meshes'][d['mesh']]['primitives'])))
g = collections.Counter(); f = collections.defaultdict(set)
for k, v in w.items(): a = k.split('_')[0] + '/' + k.split('__')[1][:4]; g[a] += v[-1][1]; f[a] |= {q[0] for q in v}
for a, t in g.most_common(): print(a, t, sorted(f[a]))
