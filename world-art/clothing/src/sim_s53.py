"""sim_s53.py: the sums of ClothMotion.luau (version of 25 Dec 20:31, with Puff, Beside and the hold bone that gives way) on WorkBibSkirt, with the values proposed for leather.
Starts from sim_4344.py, which has the version before it. Writes models/sand53_pose.npz and says how deep a bare leg comes through. "python sim_s53.py cloth" = with the ordinary values, to compare (writes nothing)"""
import sys, json, numpy as np
import sim_4344 as Q
from sand_53hd import SPEC, R
Q.SPEC.update(SPEC); Q.TAIL['WorkBibSkirt'] = .40; A, unit, DOWN = Q.A, Q.unit, Q.DOWN
B = dict(Q.BASE, Puff=.1, Edge=.14)
if 'cloth' not in sys.argv: B.update(Stiff=20., Damp=1., Air=.55, Swing=.4, Sway=.006, Flutter=.015)
ON = (0, 1, -1)          # torso, right leg, left leg
def leg(side, f, o=0): r = Q.rx(f) @ Q.rz(o); j = A(.5 * side, -1, 0); return j + r @ A(0, -1, 0), r          # sideways first, then forward, as the figure in the picture (look_sand.py). sim_4344 has it the other way round: there a leg that is up does not go outwards, but in the picture it does
class Panel(Q.Panel):
    def __init__(s, d):
        super().__init__(d); s.edge_ = 0.; s.beside = [[ON[n] * s.R[c, 0, 0] - .55 if n and s.own[c][n] > .9 else None for n in range(3)] for c in range(s.C)]
    def push(s, p, L, room, c):
        for n, l in enumerate(L):
            q = p - l['at']; deep = l['Z'] + room - s.side * (q @ l['N']) + B['Puff'] * max(s.side * l['D'][2], 0)
            if deep > 0: p = p + l['N'] * s.side * max(deep - s.edge(q, l), 0)
            out = s.beside[c][n]
            if out is not None:
                q = p - l['at']; lack = out - ON[n] * (q @ l['T']) - 2 * max(abs(q @ l['D']) - l['Y'], 0)
                if lack > 0: p = p + l['T'] * ON[n] * lack
        return p
    def lie(s, above, dir_, long, L, room):
        most, along = 0, None; p = above + dir_ * long
        for l in L:
            q = p - l['at']; deep = l['Z'] + room - s.side * (q @ l['N']) + (long * .5 + B['Puff']) * max(s.side * l['D'][2], 0) - s.edge(q, l)
            if deep > most: most, along = deep, l['D']
        return (dir_, .5) if along is None else (dir_ + (along - dir_) * min(most / (long * .6), 1), .15)
    def step(s, h, L, air, time):
        pull = DOWN + air * B['Air']; lift = max(pull @ DOWN, 0); aside = pull - DOWN * (pull @ DOWN) + A(0, 0, s.side * max(1 - lift, 0) * .5); along = max(lift, .45); z = np.linalg.norm(aside)
        if z > along * B['Most']: aside = aside * along * B['Most'] / z
        hang = unit(DOWN * along + aside) - DOWN; blow = min(np.linalg.norm(air), 1); k = B['Stiff'] ** 2; soft = 1 / (1 + h * 2 * B['Damp'] * B['Stiff'] + h * h * k); edge = 0
        for c in range(s.C):
            first = s.R[c, 0]; m = s.push(first, L, s.room[c, 0], c) - first; far = np.linalg.norm(m); above = first + (m * B['Loose'] / far if far > B['Loose'] else m); edge = max(edge, s.side * (above[2] - first[2])); moved = above - s.P[c, 0]; s.P[c, 0] = above; lean = 0
            for n, l in enumerate(L):
                w = l['D'][0] * ON[n]
                if s.own[c][n] > 0 and w > 0: lean += s.own[c][n] * ON[n] * min(w / np.sqrt(max(1 - w * w, .05)), 2.5)
            for r in range(1, s.N):
                q = s.R[c, r] - s.R[c, r - 1]; long = np.linalg.norm(q); gain = .65 + .55 * (r - 1) / max(s.N - 2, 1); wave = (B['Sway'] * np.sin(time * 1.4 + (c + 1) * .5) + B['Flutter'] * blow * np.sin(time * 13 - (r + 1) * 1.1 + (c + 1) * 1.7)) * gain
                dir_, give = s.lie(above, unit(q / long + hang * gain + A(lean, 0, 0)), long, L, s.room[c, r]); want = above + unit(dir_) * long + A(0, 0, wave); old = s.P[c, r] + moved * B['Carry']; v = (s.V[c, r] + (want - old) * h * k) * soft; sp = np.linalg.norm(v); v = v * min(1, 22 / max(sp, 1e-9)); p = old + v * h
                for _ in range(2):
                    for o in (c - 1, c + 1):
                        if 0 <= o < s.C:
                            wide = np.linalg.norm(s.R[c, r] - s.R[o, r]); e = s.P[o, r] - p; gap = np.linalg.norm(e)
                            if gap > wide * B['Wide']: p = p + A(0, e[1], e[2]) * give * (1 - wide * B['Wide'] / gap)
                            elif .01 < gap < wide * .7: p = p - e * .3 * (wide * .7 / gap - 1)
                    p = above + unit(p - above) * long
                    if s.side * p[2] < .08: p = A(p[0], p[1], s.side * .08)
                    p = s.push(p, L, s.room[c, r], c)
                s.V[c, r] = (p - old) / h; moved = p - s.P[c, r]; s.P[c, r] = p; above = p
        s.edge_ = min(edge, B['Edge'])
    def turn(s, P, c, r):
        d = unit(P[c, r + 1] - P[c, r]); up = -d; a, b = max(c - 1, 0), min(c + 1, s.C - 1); down = -d[1]; x = A(down + d[2] ** 2 / (1 + down), d[0], -d[0] * d[2] / (1 + down)) if down > -.9 else A(1, 0, 0); x = x * s.even
        x = x + (unit(P[b, r] - P[a, r] + P[b, r + 1] - P[a, r + 1]) - x) * (.15 if a == c or b == c else .7); x = unit(x - up * (x @ up)); return np.stack([x, up, np.cross(x, up)], 1)
    def skin(s, V, N):
        v, n = super().skin(V, N); v[:, 2] += Q.weights(SPEC[s.d['part']], V)[:, 0] * s.side * s.edge_; return v, n
if __name__ == '__main__':
    D = json.load(open(f'{R}/models/sand53_bones.json')); Z = np.load(f'{R}/models/sand53_mesh.npz'); out = {}; T0 = (A(0, 0, 0), np.eye(3))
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
    if 'cloth' not in sys.argv: np.savez(f'{R}/models/sand53_pose.npz', **out)
