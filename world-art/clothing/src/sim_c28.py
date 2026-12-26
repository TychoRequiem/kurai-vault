"""sim_c28.py <29|30>, copy of sim_c26.py: poses of the moving panels of Cloud 29 and 30 with the sums of ClothMotion.luau (sim_s53.py, with the room for shoes of sim_t24.py).
"both" panels (none here): one part, two solvers of one column, front and back, as "Sides" in ClothMotion. TUNE per outfit = what goes into its entry. Writes models/cloud<nr>_pose.npz and says how deep a bare leg comes through and how far one panel comes through another"""
import sys, json, importlib, numpy as np
nr = sys.argv[1] if len(sys.argv) > 1 else '29'; sys.argv = sys.argv[:1]; G = importlib.import_module(f'cloud_{nr}hd'); import moving_4344 as M4
import sim_4344 as Q, sim_s53 as Z53
from sim_s53 import leg, A, unit
R, SPEC, TUNE = G.R, G.SPEC, getattr(G, 'TUNE', {}); Q.weights = M4.weights; Q.SPEC.update(SPEC); Z53.SPEC.update(SPEC)
Q.POSES.update(sprint2=((-48, 0), (62, 0), 24, .55), slide2=((18, 8), (82, -10), 26, 0), kick2=((-12, 0), (112, -4), 4, 0), walk2=((-26, 0), (26, 0), 10, .9)); FOOT = {-1: .3, 1: .1}
foot_ = lambda s, q, l: FOOT[s] * max(0, min(1, float(q @ l['D']) * 2.5 - .75))
class Panel(Z53.Panel):
    def __init__(s, d):
        k = TUNE.get(d['part'], {}); s.tune = dict(Q.BASE, Puff=.1, Edge=.14, **{}); s.tune.update(k); Q.BASE['Margin'] = s.tune['Margin']; Q.TAIL.pop(d['part'], None)
        if 'Tail' in k: Q.TAIL[d['part']] = k['Tail']
        super().__init__(d); s.air = s.tune.get('Air', .75)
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
    def step(s, *a): Z53.B.clear(); Z53.B.update(s.tune); super().step(*a)
class One(Panel):
    """one column, front or back, of a part that goes round the leg (counted twice, so the sums for neighbours have something to look at)"""
    def __init__(s, d, k):
        side = 1 if k else -1; b = [dict(q, name=q['name'].replace(f'_c{k + 1}_', f'_c{j}_')) for q in d['bones'] if f'_c{k + 1}_' in q['name'] for j in (1, 2)]; super().__init__(dict(d, side=side, columns=2, bones=b)); s.even = 1.
    def turn(s, P, c, r):
        d = unit(P[c, r + 1] - P[c, r]); up = -d; w = -d[1]; x = A(w + d[2] ** 2 / (1 + w), d[0], -d[0] * d[2] / (1 + w)) if w > -.9 else A(1, 0, 0); x = unit(x - up * (x @ up)); return np.stack([x, up, np.cross(x, up)], 1)
class Both:
    def __init__(s, d): s.d = d; s.p = [One(d, 0), One(d, 1)]
    def step(s, *a): [p.step(*a) for p in s.p]
    def skin(s, V, N):
        W = M4.weights(SPEC[s.d['part']], V); v, n = W[:, [0]] * V, W[:, [0]] * N; k = 1
        for p in s.p:
            for r in range(p.N - 1): D = p.turn(p.P, 0, r) @ p.turn(p.R, 0, r).T; v = v + W[:, [k]] * ((V - p.R[0, r]) @ D.T + p.P[0, r]); n = n + W[:, [k]] * (N @ D.T); k += 1
        return v, n / np.linalg.norm(n, axis=1, keepdims=True)
if __name__ == '__main__':
    D = json.load(open(f'{R}/models/cloud{nr}_bones.json')); Z = np.load(f'{R}/models/cloud{nr}_mesh.npz'); out = {}; T0 = (A(0, 0, 0), np.eye(3))
    for name, (rl, ll, speed, cyc) in Q.POSES.items():
        air = A(0, 0, speed / (speed + 24)); PN = [Both(d) if d.get('both') else Panel(d) for d in D]; time = 3 * cyc if cyc else 1.5; n = int(time * 60); worst = {}
        for i in range(1, n + 1):
            t = i * time / n; w = np.cos(2 * np.pi * (t - time) / cyc) if cyc else min(1, t / .25); mid, amp = ((rl[0] + ll[0]) / 2, (rl[0] - ll[0]) / 2) if cyc else (0, 0)
            a, b = ((mid + amp * w, rl[1]), (mid - amp * w, ll[1])) if cyc else ((rl[0] * w, rl[1] * w), (ll[0] * w, ll[1] * w)); CF = [T0, leg(1, *a), leg(-1, *b)]; L = [Q.limb(c, h) for c, h in zip(CF, Q.HALF)]
            for p in PN:
                p.step(1 / 60, L, air, t)
                if i <= n - (cyc * 60 if cyc else 1): continue
                v, _ = p.skin(Z[p.d['part'] + '_V'], Z[p.d['part'] + '_N'])
                for (at, r), h in zip(CF[1:], Q.HALF[1:]):
                    q = np.abs((v - at) @ r); q = np.minimum(h[0] - q[:, 0], np.minimum(h[1] - q[:, 1], h[2] - q[:, 2])); k = p.d['part']
                    if q.max() > worst.get(k, (-9,))[0]: worst[k] = (q.max(), a[0], b[0], *np.round(Z[k + '_V'][q.argmax()], 2), int((q > .02).sum()))
        for p in PN: out[f"{name}|{p.d['part']}|V"], out[f"{name}|{p.d['part']}|N"] = p.skin(Z[p.d['part'] + '_V'], Z[p.d['part'] + '_N'])
        print(name, '; '.join('%s %.3f %s' % (k.replace('Cloud', ''), v[0], [round(float(x), 2) for x in v[1:]] if v[0] > .02 else '') for k, v in worst.items()))
    np.savez(f'{R}/models/cloud{nr}_pose.npz', **out)

