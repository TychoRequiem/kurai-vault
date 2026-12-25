"""Triangles per mesh name over all exports -> tris.json"""
import json, struct, os
D = os.path.dirname(os.path.abspath(__file__)); A = {}
for o in 'land rocks0 rocks1 rocks2 homes halls halls2 props props2 yard round2 merged edge3 fix3 green'.split():
    b = open(f'{D}/exp/{o}.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + n]); t = {}
    for d in J['nodes']:
        if 'mesh' in d: t[d['name']] = t.get(d['name'], 0) + sum(J['accessors'][p['indices']]['count'] // 3 for p in J['meshes'][d['mesh']]['primitives'])
    print(o, len(t), sum(t.values())); A.update(t)
json.dump(A, open(D + '/tris.json', 'w')); print(len(A))

