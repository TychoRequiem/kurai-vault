"""Takes the four merged block braziers out of the hall meshes (iron, timber). python hall_nobrazier.py -> photoround/hall_iron.glb, hall_timber2.glb"""
import json, struct, os, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'
raw = open(D + 'exp/fix_h.glb', 'rb').read(); n = struct.unpack('<I', raw[12:16])[0]; j = json.loads(raw[20:20 + n]); B = raw[28 + n:]
T = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; N = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
def acc(i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; t = np.dtype(T[a['componentType']]); k = N[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); assert v.get('byteStride', t.itemsize * k) == t.itemsize * k
    return np.frombuffer(B, t, a['count'] * k, o).reshape(-1, k), a
for name in ('hall__iron', 'hall__timber2'):
    nd = [q for q in j['nodes'] if q['name'] == name][0]; p = j['meshes'][nd['mesh']]['primitives'][0]
    at = {k: acc(i) for k, i in p['attributes'].items()}; I = acc(p['indices'])[0].reshape(-1, 3).astype(np.int64); P = at['POSITION'][0]
    _, w = np.unique(np.round(P, 3), axis=0, return_inverse=True); w = w.ravel(); par = np.arange(w.max() + 1)
    def fd(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b, c in w[I]: par[fd(a)] = fd(b); par[fd(b)] = fd(c)
    r = np.array([fd(x) for x in w]); c = 17 / 2 ** .5; ins = np.zeros(len(P), bool)
    for sx in (-c, c):
        for sz in (-c, c): ins |= (np.hypot(P[:, 0] - sx, P[:, 2] - sz) < 1.9) & (P[:, 1] < 5.7)
    bad = set(np.unique(r)) - set(np.unique(r[~ins])); keep = ~np.isin(r[I[:, 0]], list(bad)); K = I[keep]; u, inv = np.unique(K, return_inverse=True); K = inv.reshape(-1, 3).astype(np.uint32)
    print(name, 'pieces out', len(bad), 'tris', len(I), '->', len(K), 'size', (P[u].max(0) - P[u].min(0)).round(3), 'was', (P.max(0) - P.min(0)).round(3), 'attrs', list(at))
    buf = b''; bv = []; ac = []; pa = {}
    def put(a, **k):
        global buf
        while len(buf) % 4: buf += b'\0'
        bv.append(dict(buffer=0, byteOffset=len(buf), byteLength=a.nbytes)); buf += a.tobytes(); ac.append(dict(bufferView=len(bv) - 1, **k)); return len(ac) - 1
    for k, (a, m) in at.items():
        a = a[u]; e = dict(componentType=m['componentType'], count=len(a), type=m['type']); m.get('normalized') and e.update(normalized=True); k == 'POSITION' and e.update(min=a.min(0).tolist(), max=a.max(0).tolist()); pa[k] = put(a, **e)
    ix = put(K.ravel(), componentType=5125, count=K.size, type='SCALAR')
    nm = name.replace('hall__', 'hall_'); js = dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(mesh=0, name=nm)], meshes=[dict(name=nm, primitives=[dict(attributes=pa, indices=ix)])], accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(buf))])
    s = json.dumps(js).encode(); s += b' ' * (-len(s) % 4); buf += b'\0' * (-len(buf) % 4)
    open(D + 'photoround/' + nm + '.glb', 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(s) + len(buf)) + struct.pack('<I', len(s)) + b'JSON' + s + struct.pack('<I', len(buf)) + b'BIN\0' + buf)
