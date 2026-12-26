"""sim_t24.py: poses of the two long panels of Stone 24 with the sums of ClothMotion.luau (classes of sim_s53.py), ordinary cloth values and Margin .24. Writes models/stone24_pose.npz and says how deep a bare leg and how deep the balloon trousers come through"""
import sys, json, numpy as np
import sim_4344 as Q, sim_s53 as Z53
from sim_s53 import Panel, leg, A
from stone_24hd import SPEC, R
import stone_shared as SH
Q.SPEC.update(SPEC); Z53.SPEC.update(SPEC); Z53.B.clear(); Q.BASE['Margin'] = float(sys.argv[1]) if len(sys.argv) > 1 else .24; Z53.B.update(Q.BASE, Puff=.1, Edge=.14)
Q.POSES.update(sprint2=((-48, 0), (62, 0), 24, .55), slide2=((18, 8), (82, -10), 26, 0), kick2=((-12, 0), (112, -4), 4, 0), walk2=((-26, 0), (26, 0), 10, .9))          # the same steps with the left leg in front
FOOT = {-1: .3, 1: .1}          # as in ClothMotion.luau: shoes stand out from the leg, toes in front, heel behind
def foot_(s, q, l): return FOOT[s] * max(0, min(1, float(q @ l['D']) * 2.5 - .75))
class Panel(Panel):
    """with the room for shoes, which sim_s53.py does not have yet"""
    def push(s, p, L, room, c):
        for n, l in enumerate(L):
            q = p - l['at']; deep = l['Z'] + room + (foot_(s.side, q, l) if n else 0) - s.side * (q @ l['N']) + Z53.B['Puff'] * max(s.side * l['D'][2], 0)
            if deep > 0: p = p + l['N'] * s.side * max(deep - s.edge(q, l), 0)
            out = s.beside[c][n]
            if out is not None:
                q = p - l['at']; lack = out - Z53.ON[n] * (q @ l['T']) - 2 * max(abs(q @ l['D']) - l['Y'], 0)
                if lack > 0: p = p + l['T'] * Z53.ON[n] * lack
        return p
    def lie(s, above, dir_, long, L, room):
        most, along = 0, None; p = above + dir_ * long
        for n, l in enumerate(L):
            q = p - l['at']; deep = l['Z'] + room + (foot_(s.side, q, l) if n else 0) - s.side * (q @ l['N']) + (long * .5 + Z53.B['Puff']) * max(s.side * l['D'][2], 0) - s.edge(q, l)
            if deep > most: most, along = deep, l['D']
        return (dir_, .5) if along is None else (dir_ + (along - dir_) * min(most / (long * .6), 1), .15)
OFF, _ = SH.shape(-.34)
def shoe(v, at, r, side):
    """how deep points lie in the sandal and the toes (a box: .58 wide, from the sole up to .79 below the middle of the leg, .94 to the front, .60 to the back)"""
    q = (v - at) @ r; return np.min([.55 - np.abs(q[:, 0]), q[:, 1] + 1.01, -.79 - q[:, 1], q[:, 2] + .93, .58 - q[:, 2]], 0)
def trousers(v, at, r, side):
    """how deep points lie in the balloon trousers of one leg (front and back of it)"""
    q = (v - at) @ r; x = q[:, 0] * side; o = np.full(len(v), -9.); I = np.where((np.abs(x) < .5) & (q[:, 1] > -.34) & (q[:, 1] < .92))[0]
    for i in I: t = 1.5 - x[i] if q[i, 2] < 0 else 3.5 + x[i]; o[i] = .5 + float(OFF(np.array([t]), q[i, 1])[0]) - abs(q[i, 2])
    return o
if __name__ == '__main__':
    D = json.load(open(f'{R}/models/stone24_bones.json')); Z = np.load(f'{R}/models/stone24_mesh.npz'); out = {}; T0 = (A(0, 0, 0), np.eye(3))
    for name, (rl, ll, speed, cyc) in Q.POSES.items():
        air = A(0, 0, speed / (speed + 24)); PN = [Panel(d) for d in D]; time = 3 * cyc if cyc else 1.5; n = int(time * 60); worst = {}
        for i in range(1, n + 1):
            t = i * time / n; w = np.cos(2 * np.pi * (t - time) / cyc) if cyc else min(1, t / .25); mid, amp = ((rl[0] + ll[0]) / 2, (rl[0] - ll[0]) / 2) if cyc else (0, 0)
            a, b = ((mid + amp * w, rl[1]), (mid - amp * w, ll[1])) if cyc else ((rl[0] * w, rl[1] * w), (ll[0] * w, ll[1] * w)); CF = [T0, leg(1, *a), leg(-1, *b)]; L = [Q.limb(c, h) for c, h in zip(CF, Q.HALF)]
            for p in PN:
                p.step(1 / 60, L, air, t)
                if i <= n - (cyc * 60 if cyc else 1): continue
                V0 = Z[p.d['part'] + '_V']; v, _ = p.skin(V0, Z[p.d['part'] + '_N'])
                for (at, r), h, sd in zip(CF[1:], Q.HALF[1:], (1, -1)):
                    q = np.abs((v - at) @ r); q = np.minimum(h[0] - q[:, 0], np.minimum(h[1] - q[:, 1], h[2] - q[:, 2]))
                    for k, q in (('bare leg', q), ('trousers', trousers(v, at, r, sd)), ('shoe', shoe(v, at, r, sd))):
                        k = p.d['part'][-5:] + ' ' + k
                        if q.max() > worst.get(k, (-9,))[0]: worst[k] = (q.max(), a[0], b[0], *np.round(V0[q.argmax()], 2), int((q > .02).sum()))
        for p in PN: out[f"{name}|{p.d['part']}|V"], out[f"{name}|{p.d['part']}|N"] = p.skin(Z[p.d['part'] + '_V'], Z[p.d['part'] + '_N'])
        print(name, '; '.join('%s %.3f %s' % (k, v[0], [round(float(x), 2) for x in v[1:]] if v[0] > .01 else '') for k, v in worst.items()))
    np.savez(f'{R}/models/stone24_pose.npz', **out)