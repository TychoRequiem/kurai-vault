"""sim_t62.py: poses of the three panels of Stone 62 with the sums of ClothMotion.luau (classes of sim_s53.py), ordinary cloth values and Margin .24. Writes models/stone62_pose.npz and says how deep a bare leg comes through"""
import sys, json, numpy as np
import sim_4344 as Q, sim_s53 as Z53
from sim_s53 import Panel, leg, A
from stone_62hd import SPEC, R
Q.SPEC.update(SPEC); Z53.SPEC.update(SPEC); Z53.B.clear(); Q.BASE['Margin'] = .24; Z53.B.update(Q.BASE, Puff=.1, Edge=.14)
Q.TAIL.update(StoneFolkTunicFront=.36, StoneWaistApron=.36)          # the same tail for both, or the apron would turn differently
Q.POSES.update(sprint2=((-48, 0), (62, 0), 24, .55), slide2=((18, 8), (82, -10), 26, 0), kick2=((-12, 0), (112, -4), 4, 0), walk2=((-26, 0), (26, 0), 10, .9))          # the same steps with the left leg in front
if __name__ == '__main__':
    D = json.load(open(f'{R}/models/stone62_bones.json')); Z = np.load(f'{R}/models/stone62_mesh.npz'); out = {}; T0 = (A(0, 0, 0), np.eye(3))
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
        g = {p.d['part']: p for p in PN}; print(name, 'bones apron - tunic, largest difference %.4f' % np.abs(g['StoneWaistApron'].P - g['StoneFolkTunicFront'].P).max())
        for p in PN: out[f"{name}|{p.d['part']}|V"], out[f"{name}|{p.d['part']}|N"] = p.skin(Z[p.d['part'] + '_V'], Z[p.d['part'] + '_N'])
        [print(name, k, 'deepest in a bare leg %.3f' % v[0], [round(float(x), 2) for x in v[1:]]) for k, v in worst.items()]
    np.savez(f'{R}/models/stone62_pose.npz', **out)
