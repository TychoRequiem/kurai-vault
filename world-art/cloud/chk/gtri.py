import json, struct, sys
for f in sys.argv[2:]:
    h = open(f, 'rb').read(); n = struct.unpack('<I', h[12:16])[0]; J = json.loads(h[20:20 + n]); t = 0
    for o in J['nodes']:
        if 'mesh' not in o: continue
        k = sum(J['accessors'][p['indices']]['count'] // 3 for p in J['meshes'][o['mesh']]['primitives']); t += k
        if sys.argv[1] == 'all' or any(q in o['name'].lower() for q in sys.argv[1].split(',')): print(o['name'], k)
    print(f, 'total', t)
