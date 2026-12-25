"""Takes merged block props out of the smithy and market meshes (kit exports). python cut.py -> polish/cut_*.glb, cut.json. Boxes in kit coordinates (x, y, z), a piece goes when it lies wholly inside."""
import json, struct, os, re
D = os.path.dirname(os.path.abspath(__file__)) + '/'; src = open(D + 'hall_nobrazier.py', encoding='utf8').read()
import numpy as np
JOBS = {'fix_h': {'smithy__iron': [(-5.6, -3.8, .4, 0, 1.6, 4), (3, -2, .4, 8.2, 3, 4), (13, .4, 4, 14.6, 9.6, 12.4), (9.5, -2.2, 3.2, 13, 6.2, 3.8), (-10.78, 4.0, 2.8, -5.22, 8.0, 4.8)],
                  'smithy__timber': [(-13.8, -4, .2, -9, .6, 2.9), (-5, -3, .3, -1, .6, 2.6), (3.5, -1.4, .3, 7.4, 2.4, 2.6), (13, .4, 4, 14.4, 9.6, 6.35)],
                  'smithy__trim': [(-1.2, 6.2, .3, 6.4, 9, 3.1)], 'smithy__pane': [(-1, 6.4, 2.6, 6.3, 8.8, 3.1)]},
        'r2': {'smithy_f__timber': [(-14.2, -3.1, 4.6, -13.2, 3.5, 7.0), (-14.3, 3.6, .3, -11.8, 9.4, 5.6)], 'smithy_f__iron': [(-14.2, -3.1, 4.6, -13.2, 3.5, 8.2), (.4, 8.6, 6.6, 6.9, 10.2, 7.6), (9.8, 4, 3.2, 12.4, 6.6, 3.9)], 'smithy_f__bronze': [(.4, 8.6, 6.6, 6.9, 10.2, 7.6)]}}
body = src[src.index('T = {5120'):src.index("for name in ('hall__iron'")]; tail = src[src.index('    buf = b'):].replace("nm = name.replace('hall__', 'hall_')", "nm = 'cut_' + name").replace("'photoround/' + nm", "'polish/' + nm"); info = {}
for f, J in JOBS.items():
    raw = open(D + 'exp/' + f + '.glb', 'rb').read(); n = struct.unpack('<I', raw[12:16])[0]; j = json.loads(raw[20:20 + n]); B = raw[28 + n:]; exec(body)
    for name, BX in J.items():
        nd = [q for q in j['nodes'] if q['name'] == name][0]; p = j['meshes'][nd['mesh']]['primitives'][0]; at = {k: acc(i) for k, i in p['attributes'].items()}; I = acc(p['indices'])[0].reshape(-1, 3).astype(np.int64); P = at['POSITION'][0].astype(float)
        tr = np.array(nd.get('translation', [0, 0, 0])); mp = j.get('extras'); K_ = P + tr
        _, w = np.unique(np.round(P, 3), axis=0, return_inverse=True); w = w.ravel(); par = np.arange(w.max() + 1)
        def fd(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        for a, b, c in w[I]: par[fd(a)] = fd(b); par[fd(b)] = fd(c)
        r = np.array([fd(x) for x in w]); info[name] = dict(node=nd.get('translation'), lo=P.min(0).round(3).tolist(), hi=P.max(0).round(3).tolist())
        off = OFF[name] if 'OFF' in globals() else tr; G = P + np.array(off); kx, ky, kz = G[:, 0], -G[:, 2], G[:, 1]; bad = set()
        for q in np.unique(r):
            m = r == q; lo = (kx[m].min(), ky[m].min(), kz[m].min()); hi = (kx[m].max(), ky[m].max(), kz[m].max())
            if any(all(lo[i] >= b[i] and hi[i] <= b[i + 3] for i in range(3)) for b in BX): bad.add(q)
        keep = ~np.isin(r[I[:, 0]], list(bad)); K = I[keep]
        if len(K) == 0: print(name, 'EMPTY', len(I)); info[name]['empty'] = True; continue
        u, inv = np.unique(K, return_inverse=True); K = inv.reshape(-1, 3).astype(np.uint32); g = G[u]; info[name].update(c=((g.max(0) + g.min(0)) / 2).round(4).tolist(), size=(g.max(0) - g.min(0)).round(4).tolist())
        print(name, 'pieces out', len(bad), 'tris', len(I), '->', len(K), 'offset', off, 'size', info[name]['size'])
        exec('if 1:\n' + tail)
json.dump(info, open(D + 'polish/cut.json', 'w'), indent=1)
