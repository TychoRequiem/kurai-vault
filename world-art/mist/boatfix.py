"""Boats: decks and floor boards get the plan of the hull, thwarts shorter, so no board comes through the planks. -> polish/boat_trim.glb, row_trim.glb"""
import json, struct, os, math, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'; r = open(D + 'exp/infra.glb', 'rb').read(); n = struct.unpack('<I', r[12:16])[0]; j = json.loads(r[20:20 + n]); B = r[28 + n:]
T = {5126: np.float32, 5123: np.uint16, 5125: np.uint32}; N = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3}
def hull(L, W, H, sheer, at, x, z, o=1):
    # the hull is built of 14 straight pieces: width between two ribs, not on the curve
    def w(t):
        hw = W / 2 * max(0, 1 - abs(t) ** 2.6) ** .75; ks = H * .42 * abs(t) ** 4; tp = H + sheer * abs(t) ** 2.2; u = min(1, max(0, (z - at - ks - .22 * o) / (tp - ks))); return max(0, hw - .22 * o) * math.sin(math.acos(1 - u ** (1 / .8))) ** .7
    t = x / (L / 2); a = math.floor((t + 1) * 7) / 7 - 1; f = (t - a) * 7; return w(a) * (1 - f) + w(min(1, a + 1 / 7)) * f
def acc(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); return np.frombuffer(B, T[a['componentType']], a['count'] * N[a['type']], o).reshape(a['count'], -1)
def job(node, out, args, boards, thwart=None):
    p = j['meshes'][[q for q in j['nodes'] if q['name'] == node][0]['mesh']]['primitives'][0]; P, NO, UV = [acc(p['attributes'][k]).astype(float) for k in ('POSITION', 'NORMAL', 'TEXCOORD_0')]; I = acc(p['indices']).reshape(-1, 3).astype(int)
    K = np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1); KN = np.stack([NO[:, 0], -NO[:, 2], NO[:, 1]], 1); w = np.unique(np.round(P, 3), axis=0, return_inverse=True)[1].ravel(); par = list(range(w.max() + 1))
    def fd(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b, c in w[I]: par[fd(a)] = fd(b); par[fd(b)] = fd(c)
    g = np.array([fd(x) for x in w]); drop = np.zeros(len(K), bool); V, Q, U, F = [], [], [], []
    for l_, w_ in boards:
        m = [g == q for q in np.unique(g) if abs(np.ptp(K[g == q, 0]) - l_) < .2 and abs(np.ptp(K[g == q, 1]) - w_) < .2]; assert len(m) == 1, (node, l_, len(m)); m = m[0]; drop |= m
        top = m & (KN[:, 2] > .9); M = np.linalg.lstsq(np.c_[K[top, :2], np.ones(top.sum())], UV[top], rcond=None)[0]; z1, z0 = K[m, 2].max(), K[m, 2].min(); X = np.linspace(-l_ / 2, l_ / 2, 13); Y = [max(.05, min(w_ / 2, hull(*args, x, z0) - .02)) for x in X]; print(node, l_, w_, 'z', round(z0, 2), 'half', np.round(Y[:7], 2))
        def quad(q, nn): b = len(V); V.extend(q); Q.extend([nn] * 4); U.extend([np.array([a[0], a[1] + (z1 - a[2]) * (1 if a[1] > 0 else -1), 1]) @ M for a in q]); F.extend([(b, b + 1, b + 2), (b, b + 2, b + 3)])
        for i in range(12):
            a, b, c, d = X[i], X[i + 1], Y[i], Y[i + 1]; quad([(a, -c, z1), (b, -d, z1), (b, d, z1), (a, c, z1)], (0, 0, 1)); l = math.hypot(b - a, d - c); quad([(a, -c, z0), (b, -d, z0), (b, -d, z1), (a, -c, z1)], ((d - c) / l, -(b - a) / l, 0)); quad([(b, d, z0), (a, c, z0), (a, c, z1), (b, d, z1)], (-(d - c) / l, (b - a) / l, 0))
        quad([(X[0], Y[0], z0), (X[0], -Y[0], z0), (X[0], -Y[0], z1), (X[0], Y[0], z1)], (-1, 0, 0)); quad([(X[-1], -Y[-1], z0), (X[-1], Y[-1], z0), (X[-1], Y[-1], z1), (X[-1], -Y[-1], z1)], (1, 0, 0))
    if thwart:
        for q in np.unique(g):
            m = g == q; cx = (K[m, 0].max() + K[m, 0].min()) / 2
            if abs(abs(cx) - thwart) < .1 and np.ptp(K[m, 1]) > 4: K[m, 1] *= .88
    keep = I[~drop[I[:, 0]]]; u, inv = np.unique(keep, return_inverse=True); F = np.r_[inv.reshape(-1, 3), np.array(F) + len(u)].astype(np.uint32); V = np.r_[K[u], np.array(V)]; Q = np.r_[KN[u], np.array(Q)]; U = np.r_[UV[u], np.array(U)].astype(np.float32)
    G = np.stack([V[:, 0], V[:, 2], -V[:, 1]], 1).astype(np.float32); GN = np.stack([Q[:, 0], Q[:, 2], -Q[:, 1]], 1).astype(np.float32); buf = b''; bv = []; ac = []
    for a, t, ct in ((G, 'VEC3', 5126), (GN, 'VEC3', 5126), (U, 'VEC2', 5126), (F.ravel(), 'SCALAR', 5125)): bv.append(dict(buffer=0, byteOffset=len(buf), byteLength=a.nbytes)); ac.append(dict(bufferView=len(bv) - 1, componentType=ct, count=len(a), type=t)); buf += a.tobytes()
    ac[0].update(min=G.min(0).tolist(), max=G.max(0).tolist()); s = json.dumps(dict(asset=dict(version='2.0'), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(name=out, mesh=0)], meshes=[dict(name=out, primitives=[dict(attributes=dict(POSITION=0, NORMAL=1, TEXCOORD_0=2), indices=3)])], accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(buf))])).encode(); s += b' ' * (-len(s) % 4)
    open(D + 'polish/' + out + '.glb', 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(s) + len(buf)) + struct.pack('<I', len(s)) + b'JSON' + s + struct.pack('<I', len(buf)) + b'BIN\0' + buf); print(out, 'tris', len(I), len(F), 'c', (G.max(0) + G.min(0)) / 2, 'size', G.max(0) - G.min(0))
job('fishboat__trim', 'boat_trim', (27, 8.4, 4.2, 2.0, -1.9), [(19, 5.8), (27 * .62, 8.4 * .62)]); job('rowboat__trim', 'row_trim', (14, 5.0, 2.3, 1.2, -.55), [(14 * .62, 5 * .62)], 3.4)
