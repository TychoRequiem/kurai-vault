"""reads the clothing that is already in the game (models/hq_*.glb) so that new pieces can be looked at together with it"""
import json, struct, os, numpy as np
from PIL import Image
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/models/'; _t = {}
def kit():
    C, M = {}, {}
    for f in ('hq', 'hq2', 'hq3', 'hq4', 'hq5'): C.update(json.load(open(D + f + '_parts.json')))
    for s in 'vcgfxyzwklr':
        b = open(D + f'hq_{s}.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[28 + n:]
        def get(i, t, w): a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; return np.frombuffer(B, t, a['count'] * w, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, w)
        for m in J['meshes']:
            q = m['primitives'][0]; a = q['attributes']
            if m['name'] in C: M[m['name']] = (get(a['POSITION'], '<f4', 3) + np.array(C[m['name']]['center']), get(a['NORMAL'], '<f4', 3).astype(float), get(a['TEXCOORD_0'], '<f4', 2).astype(float), get(q['indices'], '<u4', 1).reshape(-1, 3).astype(int), s, C[m['name']]['limb'])
    return M
def tex(s, col):
    if s not in _t:
        im = Image.open(D + f'hq_{s}_color.png'); im = Image.merge('RGBA', [q.resize((im.width // 2, im.height // 2)) for q in im.split()]); c = np.asarray(im, float) / 255; n = np.asarray(Image.open(D + f'hq_{s}_normal.png').convert('RGB').resize(im.size), float) / 127.5 - 1; _t[s] = c[..., :3], c[..., 3:], np.clip(1 + .55 * (n[..., 1:2] - .25 * n[..., :1]), .5, 1.5)
    c, a, l = _t[s]; col = np.array([int(col[i:i + 2], 16) for i in (1, 3, 5)]) / 255; return np.dstack([np.clip(c * (1 - a + a * col) * l, 0, 1), np.ones(a.shape[:2])])
def piece(M, name, col):
    v, N, uv, f, s, l = M[name]; tx = tex(s, col); return [(v, N, uv * [tx.shape[1], tx.shape[0]], f, tx, l)]
