"""npz -> one GLB with every style as its own mesh (names = styles)."""
import numpy as np, json, struct, os, sys, styles
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models'); blob = b''; views, acc, meshes, nodes = [], [], [], []
def put(a, target, typ, ct, mm=False):
    global blob
    b = a.tobytes(); blob += b'\0' * (-len(blob) % 4); views.append(dict(buffer=0, byteOffset=len(blob), byteLength=len(b), target=target)); blob += b
    q = dict(bufferView=len(views) - 1, componentType=ct, count=len(a) if typ != 'SCALAR' else a.size, type=typ)
    if mm: q['min'], q['max'] = a.min(0).tolist(), a.max(0).tolist()
    acc.append(q); return len(acc) - 1
for k in sys.argv[2:] or styles.ORDER:
    z = np.load(os.path.join(D, k + '.npz')); v = z['v'].astype('<f4'); n = z['n'].astype('<f4'); uv = z['uv'].astype('<f4'); f = z['f'].astype('<u4')
    u = np.unique(f); m = np.zeros(len(v), int); m[u] = np.arange(len(u)); v, n, uv, f = v[u], n[u], uv[u], m[f].astype('<u4')
    meshes.append(dict(name=k, primitives=[dict(attributes=dict(POSITION=put(v, 34962, 'VEC3', 5126, True), NORMAL=put(n, 34962, 'VEC3', 5126), TEXCOORD_0=put(uv, 34962, 'VEC2', 5126)), indices=put(f.reshape(-1), 34963, 'SCALAR', 5125), material=0)]))
    nodes.append(dict(name=k, mesh=len(meshes) - 1)); c = (v.min(0) + v.max(0)) / 2; print('%s={%.4f,%.4f,%.4f, %.4f,%.4f,%.4f, %d},' % (k, *c, *(v.max(0) - v.min(0)), len(f)))
blob += b'\0' * (-len(blob) % 4)
j = json.dumps(dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=list(range(len(nodes))))], nodes=nodes, meshes=meshes, materials=[dict(name='hair', pbrMetallicRoughness=dict(baseColorFactor=[1, 1, 1, 1], metallicFactor=0, roughnessFactor=.9))], accessors=acc, bufferViews=views, buffers=[dict(byteLength=len(blob))])).encode(); j += b' ' * (-len(j) % 4)
open(os.path.join(D, sys.argv[1] + '.glb'), 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(blob)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(blob), 0x004E4942) + blob)
