"""sim_c30.py: poses of the two coat panels of Cloud 30 (sums of ClothMotion.luau, as sim_t23.py with Cut = { 2 }, Edge .05, Margin .30 so that the wide trousers keep their room) and of the pleated trouser legs under them (CloudPleatLeg, estimated angles of Sand 49 as in looks_cl.py). Writes models/cloud30_pose.npz, cloud30p_mesh.npz, cloud30p_pose.npz.
Says how deep a bare leg comes through the coat, and how many points of the trousers stand outside the coat where the coat covers them"""
import sys, json, struct, numpy as np
import moving_4344 as M4, cloud_30hd as T30
from cloud_30hd import SPEC, R
M4.weights = T30.weights
import sim_4344 as Q
Q.SPEC.update(SPEC); Q.weights = T30.weights; Q.BASE['Margin'] = T30.MARGIN
s = open(__file__.replace('sim_c30.py', 'sim_s53.py'), encoding='utf8').read().split("if __name__ ==")[0].replace('from sand_53hd import SPEC, R', 'from cloud_30hd import SPEC, R')
for a, b in (('if 0 <= o < s.C:', 'if 0 <= o < s.C and {c, o} != {1, 2}:'), ('a, b = max(c - 1, 0), min(c + 1, s.C - 1)', 'a, b = c // 2 * 2, c // 2 * 2 + 1')): assert s.count(a) == 1, a; s = s.replace(a, b)
G = dict(__name__='sim_c30x'); exec(compile(s, 'sim_s53 with Cut', 'exec'), G); Panel, leg, A = G['Panel'], G['leg'], G['A']; G['B'].clear(); G['B'].update(Q.BASE, Puff=.1, Edge=.05)
CL = dict(walk=dict(WR=[[-9, -11, -10], [-17, -22, -24]], WL=[[17, 22, 24], [9, 11, 10]]), sprint=dict(WR=[[-13, -15, -14], [-32, -44, -50]], WL=[[30, 40, 44], [13, 14, 13]]), slide=dict(WR=[[-13, -15, -14], [-38, -54, -60]], WL=[[-8, -10, -9], [-14, -17, -17]]), kick=dict(WR=[[-13, -15, -14], [-40, -53, -53]], WL=[[8, 10, 10], [4, 5, 5]]))
def load(d):
    """points of a trouser leg, in the space of the leg"""
    b = open(f"{R}/models/hq_cloudshared_{d['part'].lower()}.glb", 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]
    def acc(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; t = {5126: '<f4', 5125: '<u4', 5121: 'u1'}[a['componentType']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; return np.frombuffer(B, t, a['count'] * k, v.get('byteOffset', 0)).reshape(-1, k)
    p = j['meshes'][0]['primitives'][0]; q = {k: acc(v) for k, v in p['attributes'].items()}; J = [j['nodes'][i]['name'] for i in j['skins'][0]['joints']]; return dict(V=q['POSITION'] + np.array(d['centre']), N=q['NORMAL'], UV=q['TEXCOORD_0'] * 2048., F=acc(p['indices']).reshape(-1, 3), J=q['JOINTS_0'], W=q['WEIGHTS_0'], names=J)
def bend(d, g, turns):
    c = np.array(d['centre']); at = {b['name']: np.array(b['part'], float) + c for b in d['bones']}; M = {n: (np.eye(3), np.zeros(3)) for n in g['names']}
    for k, T in enumerate(turns):
        prev = None
        for r, a in enumerate(T):
            n = f"{d['prefix']}_c{k + 1}_r{r + 1}"; rot = Q.rx(a); o = at[n]; p = o if prev is None else prev[1] + prev[0] @ (o - prev[2]); M[n] = (rot, p - rot @ o); prev = (rot, p, o)
    v, n = 0 * g['V'], 0 * g['N']
    for k in range(4):
        for i, name in enumerate(g['names']): m = g['J'][:, k] == i; r, t = M[name]; w = g['W'][m, k][:, None]; v[m] += w * (g['V'][m] @ r.T + t); n[m] += w * (g['N'][m] @ r.T)
    return v, n
if __name__ == '__main__':
    D = json.load(open(f'{R}/models/cloud30_bones.json')); Z = np.load(f'{R}/models/cloud30_mesh.npz'); out = {}; T0 = (A(0, 0, 0), np.eye(3)); TR = [d for d in json.load(open(f'{R}/models/cloudshared_bones.json'))]; GL = [load(d) for d in TR]; po = {}
    np.savez(f'{R}/models/cloud30p_mesh.npz', **{f"{d['part']}_{k}": g[k] for d, g in zip(TR, GL) for k in 'V N UV F'.split()}); json.dump({d['part']: dict(set='cloudshared', tris=len(g['F'])) for d, g in zip(TR, GL)}, open(f'{R}/models/cloud30p_parts.json', 'w'))
    for name, (rl, ll, speed, cyc) in Q.POSES.items():
        air = A(0, 0, speed / (speed + 24)); PN = [Panel(d) for d in D]; time = 3 * cyc if cyc else 1.5; n = int(time * 60); worst = {}
        for i in range(1, n + 1):
            t = i * time / n; w = np.cos(2 * np.pi * (t - time) / cyc) if cyc else min(1, t / .25); mid, amp = ((rl[0] + ll[0]) / 2, (rl[0] - ll[0]) / 2) if cyc else (0, 0)
            a, b = ((mid + amp * w, rl[1]), (mid - amp * w, ll[1])) if cyc else ((rl[0] * w, rl[1] * w), (ll[0] * w, ll[1] * w)); CF = [T0, leg(1, *a), leg(-1, *b)]; L = [Q.limb(c, h) for c, h in zip(CF, Q.HALF)]
            for p in PN:
                p.step(1 / 60, L, air, t)
                if i <= n - (cyc * 60 if cyc else 1): continue
                v, _ = p.skin(Z[p.d['part'] + '_V'], Z[p.d['part'] + '_N'])
                for (at, r), h in zip(CF[1:], Q.HALF[1:]):
                    q = np.abs((v - at) @ r); q = np.minimum(h[0] - q[:, 0], np.minimum(h[1] - q[:, 1], h[2] - q[:, 2]))
                    if q.max() > worst.get(p.d['part'], (-9,))[0]: worst[p.d['part']] = (q.max(), a[0], b[0], *np.round(Z[p.d['part'] + '_V'][q.argmax()], 2), int((q > .02).sum()))
        for p in PN: out[f"{name}|{p.d['part']}|V"], out[f"{name}|{p.d['part']}|N"] = p.skin(Z[p.d['part'] + '_V'], Z[p.d['part'] + '_N'])
        for d, g, (at, r) in zip(TR, GL, CF[1:] if 'Right' in TR[0]['limb'] else CF[:0:-1]): v, m = bend(d, g, CL.get(name.rstrip('0'), {}).get(d['prefix'], [[0] * 3] * 2)); po[f"{name}|{d['part']}|V"], po[f"{name}|{d['part']}|N"] = v @ r.T + at, m @ r.T
        thru = []          # trousers against the coat: signed distance to the nearest triangle of the coat's outside
        for p in PN:
            k = p.d['part']; F = Z[k + '_F']; X = out[f'{name}|{k}|V']; c = X[F].mean(1); nn = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]]); ln = np.linalg.norm(nn, axis=1); ok = ln > 1e-7; c, nn = c[ok], nn[ok] / ln[ok][:, None]
            U0 = Z[k + '_V'][F].mean(1)[ok]; outer = (nn * 0 + np.cross(Z[k + '_V'][F[:, 1]] - Z[k + '_V'][F[:, 0]], Z[k + '_V'][F[:, 2]] - Z[k + '_V'][F[:, 0]])[ok]); of = (outer[:, 2] * p.side > .5 * np.linalg.norm(outer, axis=1)); c, nn = c[of], nn[of]
            for d in TR: v = po[f"{name}|{d['part']}|V"]; e = np.linalg.norm(v[:, None] - c[None], axis=2); j = e.argmin(1); s_ = ((v - c[j]) * nn[j]).sum(1); near = e.min(1) < .16; thru.append((k[-5:], d['prefix'], int((near & (s_ > .015)).sum()), round(float(s_[near].max()) if near.any() else 0, 2)))
        print(name, '; '.join('%s %.3f' % (k.replace('CloudLong', ''), v[0]) for k, v in worst.items()), '| trousers outside the coat:', thru)
    np.savez(f'{R}/models/cloud30_pose.npz', **out); np.savez(f'{R}/models/cloud30p_pose.npz', **po)
