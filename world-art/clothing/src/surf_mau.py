"""surf_mau.py: how far the finished clothes stand off the body, for fitting accessories. Reads the glb files only.
reach(tris('v17', 'mist17', 'TealTop'), x, y) = farthest point to the front above (x, y)"""
import json, struct, os, numpy as np
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tris(sh, tag, part):
    b = open(f'{W}/models/hq_{sh}.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]
    m = next(m for m in j['meshes'] if m['name'] == part)['primitives'][0]; c = np.array(json.load(open(f'{W}/models/{tag}_parts.json'))[part]['center'])
    def rd(i, k): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; return np.frombuffer(B, {5126: '<f4', 5125: '<u4', 5123: '<u2'}[a['componentType']], a['count'] * k, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, k)
    return (rd(m['attributes']['POSITION'], 3) + c)[rd(m['indices'], 1).ravel()].reshape(-1, 3, 3).astype(float)
def reach(T, u, v, ax=2, s=-1, uv=(0, 1)):
    a, b, c = (T[:, i][:, list(uv)] for i in range(3)); p = np.array([u, v]); d = lambda q, r: (r[:, 0] - q[:, 0]) * (p[1] - q[:, 1]) - (r[:, 1] - q[:, 1]) * (p[0] - q[:, 0]); w = np.stack([d(b, c), d(c, a), d(a, b)], 1); A = w.sum(1); k = np.abs(A) > 1e-9; w = w[k] / A[k, None]; ok = (w >= -1e-6).all(1)
    return np.nan if not ok.any() else (s * (w[ok] * T[k][ok][:, :, ax]).sum(1)).max()
