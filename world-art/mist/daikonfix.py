"""Pulls the white radishes of the vegetable stall inside their baskets (edits polish/stallveg.glb -> stallveg2.glb)."""
import json, struct, os, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/polish/'; r = open(D + 'stallveg.glb', 'rb').read(); n = struct.unpack('<I', r[12:16])[0]; j = json.loads(r[20:20 + n]); B = bytearray(r[28 + n:])
a = j['accessors'][j['meshes'][0]['primitives'][0]['attributes']['POSITION']]; o = j['bufferViews'][a['bufferView']].get('byteOffset', 0) + a.get('byteOffset', 0); P = np.frombuffer(bytes(B[o:o + 12 * a['count']]), np.float32).reshape(-1, 3).copy(); print('stride', j['bufferViews'][a['bufferView']].get('byteStride'))
K = np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1); print(K.min(0), K.max(0))
ia = j['accessors'][j['meshes'][0]['primitives'][0]['indices']]; io = j['bufferViews'][ia['bufferView']].get('byteOffset', 0); I = np.frombuffer(bytes(B), {5123: np.uint16, 5125: np.uint32}[ia['componentType']], ia['count'], io).reshape(-1, 3); w = np.unique(np.round(P, 3), axis=0, return_inverse=True)[1].ravel(); par = list(range(w.max() + 1))
def fd(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for a_, b_, c_ in w[I]: par[fd(a_)] = fd(b_); par[fd(b_)] = fd(c_)
gr = np.array([fd(x) for x in w]); C = K.copy()
for q in np.unique(gr): m = gr == q; C[m] = (K[m].min(0) + K[m].max(0)) / 2
for cx, cy in ((1.0, -1.6), (-2.3, .1)):
    d = np.hypot(K[:, 0] - cx, K[:, 1] - cy); dc = np.hypot(C[:, 0] - cx, C[:, 1] - cy); m = (dc < 1.3) & (C[:, 2] < 6)
    # other baskets stand 2.2 away, fruit radius .72: keep only what is nearer to this basket
    for ox, oy in ((-3.4, -1.6), (-1.2, -1.6), (3.2, -1.6), (0, .1), (2.3, .1)): m &= dc < np.hypot(C[:, 0] - ox, C[:, 1] - oy)
    q = d[m]; print('verts', m.sum(), 'r max', q.max().round(2), 'z', K[m, 2].min().round(2), K[m, 2].max().round(2))
    f = np.where(q > .35, (.35 + (q - .35) * .42) / np.maximum(q, 1e-6), 1.); K[m, 0] = cx + (K[m, 0] - cx) * f; K[m, 1] = cy + (K[m, 1] - cy) * f; K[m, 2] = np.where(K[m, 2] < 3.72, 3.72 + (K[m, 2] - 3.72) * .5, K[m, 2]); print('r now', np.hypot(K[m, 0] - cx, K[m, 1] - cy).max().round(2))
P = np.stack([K[:, 0], K[:, 2], -K[:, 1]], 1).astype(np.float32); B[o:o + 12 * a['count']] = P.tobytes(); a['min'] = P.min(0).tolist(); a['max'] = P.max(0).tolist(); s = json.dumps(j).encode(); s += b' ' * (-len(s) % 4); print('size', (P.max(0) - P.min(0)), 'c', (P.max(0) + P.min(0)) / 2)
open(D + 'stallveg2.glb', 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(s) + len(B)) + struct.pack('<I', len(s)) + b'JSON' + s + struct.pack('<I', len(B)) + b'BIN\0' + bytes(B))
