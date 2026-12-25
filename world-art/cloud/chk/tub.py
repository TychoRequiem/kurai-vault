import json, struct, glob, os
D = r'C:\Users\matvo\Documents\Claude Game\world-art\stone\exp'
for f in sorted(glob.glob(D + r'\*.glb'), key=os.path.getmtime):
    b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[28 + n:]
    for d in J['nodes']:
        if d['name'].startswith('oretub') and 'mesh' in d:
            print(os.path.basename(f), d['name'], d.get('translation'), d.get('rotation'), d.get('scale'))
            if 'bronze' not in d['name']: continue
            def acc(i, fm, k):
                a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); s = struct.calcsize(fm) * k
                st = v.get('byteStride', s); return [struct.unpack_from('<' + fm * k, B, o + st * q) for q in range(a['count'])]
            P = []; T = []
            for p in J['meshes'][d['mesh']]['primitives']:
                m = len(P); P += acc(p['attributes']['POSITION'], 'f', 3); ct = J['accessors'][p['indices']]['componentType']; ix = [q[0] for q in acc(p['indices'], {5123: 'H', 5125: 'I'}[ct], 1)]
                T += [[m + c for c in ix[k:k + 3]] for k in range(0, len(ix), 3)]
            par = {}
            def fnd(x):
                while par.setdefault(x, x) != x: x = par[x]
                return x
            K = [tuple(round(c, 3) for c in q) for q in P]
            for t in T:
                r = fnd(K[t[0]]); par[fnd(K[t[1]])] = r; par[fnd(K[t[2]])] = fnd(r)
            g = {}
            for q in set(K): g.setdefault(fnd(q), []).append(q)
            c0 = [(min(q[i] for q in K) + max(q[i] for q in K)) / 2 for i in range(3)]
            print('tris', len(T), 'islands', len(g))
            for v in g.values():
                lo = [min(q[i] for q in v) for i in range(3)]; hi = [max(q[i] for q in v) for i in range(3)]
                print('Vector3.new(%.2f,%.2f,%.2f), size %.2f %.2f %.2f' % (-((lo[0] + hi[0]) / 2 - c0[0]), (lo[1] + hi[1]) / 2 - c0[1], -((lo[2] + hi[2]) / 2 - c0[2]), *[hi[i] - lo[i] for i in range(3)]))
