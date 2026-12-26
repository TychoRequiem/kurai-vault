"""sim_t23.py: poses of the two panels of Stone 23 with the sums of ClothMotion.luau (sim_s53.py, ordinary cloth values, Edge .05 as for Leaf 43), here with Cut = { 2 }: columns 2 and 3 do not hold each other. Writes models/stone23_pose.npz and says how deep a bare leg comes through"""
import sys, json, numpy as np
import moving_4344 as M4, stone_23hd as T23
from stone_23hd import SPEC, R
M4.weights = T23.weights
import sim_4344 as Q
Q.SPEC.update(SPEC); Q.weights = T23.weights
s = open(__file__.replace('sim_t23.py', 'sim_s53.py'), encoding='utf8').read().split("if __name__ ==")[0].replace('from sand_53hd import SPEC, R', 'from stone_23hd import SPEC, R')
for a, b in (('if 0 <= o < s.C:', 'if 0 <= o < s.C and {c, o} != {1, 2}:'), ('a, b = max(c - 1, 0), min(c + 1, s.C - 1)', 'a, b = c // 2 * 2, c // 2 * 2 + 1')): assert s.count(a) == 1, a; s = s.replace(a, b)
G = dict(__name__='sim_t23x'); exec(compile(s, 'sim_s53 with Cut', 'exec'), G); Panel, leg, A = G['Panel'], G['leg'], G['A']; G['B'].clear(); G['B'].update(Q.BASE, Puff=.1, Edge=.05)
if __name__ == '__main__':
    D = json.load(open(f'{R}/models/stone23_bones.json')); Z = np.load(f'{R}/models/stone23_mesh.npz'); out = {}; T0 = (A(0, 0, 0), np.eye(3))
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
        [print(name, k, 'deepest in a bare leg %.3f' % v[0], [round(float(x), 2) for x in v[1:]]) for k, v in worst.items()]
    np.savez(f'{R}/models/stone23_pose.npz', **out)
