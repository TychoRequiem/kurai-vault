"""sim_4344.py <43|44>: the sums of studio/cloth-motion/ClothMotion.luau (Solver, as it was at the end of this job) in Python, on the bones of leaf<nr>m_bones.json, while the legs swing.
Writes models/leaf<nr>m_pose.npz: the panels at the poses of the picture (points and normals, 4 bones a point as in Roblox), and says how deep a leg or another panel comes through"""
import sys, os, json, numpy as np
from moving_4344 import SPEC, weights, R
A = lambda *v: np.array(v, float); BASE = dict(Stiff=16.5, Damp=.85, Air=.75, Swing=.5, Sway=.012, Flutter=.05, Loose=.1, Margin=.18, Wide=1.15, Carry=.6, Most=1.2); AIR = dict(SkirtBack=.95, WrapSkirtBack=.95)
TWIST = float(os.environ.get('TWIST', 1)); TAIL = {} if os.environ.get('AUTOTAIL') else dict(WrapSkirtFront=.54, LinenApron=.54)          # Tail = 0.54 in both entries: read from each part's own hem they would differ, and the apron would not move as the dress
rx = lambda d: (lambda a: A((1, 0, 0), (0, np.cos(a), -np.sin(a)), (0, np.sin(a), np.cos(a))))(np.radians(d)); rz = lambda d: (lambda a: A((np.cos(a), -np.sin(a), 0), (np.sin(a), np.cos(a), 0), (0, 0, 1)))(np.radians(d)); unit = lambda v: v / np.linalg.norm(v)
HALF = [A(1, 1, .5), A(.5, 1, .5), A(.5, 1, .5)]; DOWN = A(0, -1, 0); 
def leg(side, f, o=0): r = rz(o) @ rx(f); j = A(.5 * side, -1, 0); return j + r @ A(0, -1, 0), r
def limb(cf, h):
    at, r = cf; d = -r[:, 1]; c = -d[1]; n = unit(A(-d[0] * d[2] / (1 + c), d[2], c + d[0] ** 2 / (1 + c))) if c > -.9 else r[:, 2]; t = np.cross(n, d); return dict(at=at, D=d, N=n, T=t, Y=h[1], Z=h[0] * abs(n @ r[:, 0]) + h[2] * abs(n @ r[:, 2]), X=h[0] * abs(t @ r[:, 0]) + h[2] * abs(t @ r[:, 2]))
class Panel:
    def __init__(s, d):
        s.d, s.side, s.C, s.N = d, d['side'], d['columns'], d['rows'] + 1; at = {b['name']: A(*b['torso']) for b in d['bones']}; s.R = np.zeros((s.C, s.N, 3)); s.bottom = d['centre'][1] - d['size'][1] / 2; s.tail = TAIL.get(d['part'])
        for c in range(s.C):
            for r in range(s.N - 1): s.R[c, r] = at[f"{d['pre']}_c{c + 1}_r{r + 1}"]
            way = unit(s.R[c, -2] - s.R[c, -3]); s.R[c, -1] = s.R[c, -2] + way * (s.tail or max((s.R[c, -2][1] - s.bottom) / max(-way[1], .3), .05))
        s.P = s.R.copy(); s.V = 0 * s.R; s.room = np.maximum(.04, np.minimum(BASE['Margin'], s.side * s.R[..., 2] - .5)); s.air = AIR.get(d['part'], BASE['Air']); s.even = -1. if s.R[1, 0, 0] < s.R[0, 0, 0] else 1.
        s.own = [[0] + [max(0, min(1, .5 + on * s.R[c, 0, 0])) for on in (1, -1)] for c in range(s.C)]          # Follow = 1
    def edge(s, q, l): return 2 * (max(abs(q @ l['D']) - l['Y'], 0) + max(abs(q @ l['T']) - l['X'], 0))
    def push(s, p, L, room):
        for l in L:
            q = p - l['at']; deep = l['Z'] + room - s.side * (q @ l['N'])
            if deep > 0: p = p + l['N'] * s.side * max(deep - s.edge(q, l), 0)
        return p
    def lie(s, above, dir_, long, L, room):
        most, along = 0, None; p = above + dir_ * long
        for l in L:
            q = p - l['at']; deep = l['Z'] + room - s.side * (q @ l['N']) + long * .5 * max(s.side * l['D'][2], 0) - s.edge(q, l)
            if deep > most: most, along = deep, l['D']
        return (dir_, .5) if along is None else (dir_ + (along - dir_) * min(most / (long * .6), 1), .15)
    def step(s, h, L, air, time):
        b = BASE; pull = DOWN + air * s.air; lift = max(pull @ DOWN, 0); aside = pull - DOWN * (pull @ DOWN) + A(0, 0, s.side * max(1 - lift, 0) * .5); along = max(lift, .45); z = np.linalg.norm(aside)
        if z > along * b['Most']: aside = aside * along * b['Most'] / z
        hang = unit(DOWN * along + aside) - DOWN; blow = min(np.linalg.norm(air), 1); k = b['Stiff'] ** 2; soft = 1 / (1 + h * 2 * b['Damp'] * b['Stiff'] + h * h * k)
        for c in range(s.C):
            first = s.R[c, 0]; m = s.push(first, L, s.room[c, 0]) - first; far = np.linalg.norm(m); above = first + (m * b['Loose'] / far if far > b['Loose'] else m); moved = above - s.P[c, 0]; s.P[c, 0] = above; lean = 0
            for n, l in enumerate(L):
                on = (0, 1, -1)[n]; w = l['D'][0] * on
                if s.own[c][n] > 0 and w > 0: lean += s.own[c][n] * on * min(w / np.sqrt(max(1 - w * w, .05)), 2.5)
            base = hang + A(lean, 0, 0)
            for r in range(1, s.N):
                q = s.R[c, r] - s.R[c, r - 1]; long = np.linalg.norm(q); gain = .65 + .55 * (r - 1) / max(s.N - 2, 1); wave = (b['Sway'] * np.sin(time * 1.4 + (c + 1) * .5) + b['Flutter'] * blow * np.sin(time * 13 - (r + 1) * 1.1 + (c + 1) * 1.7)) * gain
                dir_, give = s.lie(above, unit(q / long + base * gain), long, L, s.room[c, r]); want = above + unit(dir_) * long + A(0, 0, wave); old = s.P[c, r] + moved * b['Carry']; v = (s.V[c, r] + (want - old) * h * k) * soft; sp = np.linalg.norm(v); v = v * min(1, 22 / max(sp, 1e-9)); p = old + v * h
                for _ in range(2):
                    for o in (c - 1, c + 1):
                        if 0 <= o < s.C:
                            wide = np.linalg.norm(s.R[c, r] - s.R[o, r]); e = s.P[o, r] - p; gap = np.linalg.norm(e)
                            if gap > wide * b['Wide']: p = p + A(0, e[1], e[2]) * give * (1 - wide * b['Wide'] / gap)
                            elif .01 < gap < wide * .7: p = p - e * .3 * (wide * .7 / gap - 1)
                    p = above + unit(p - above) * long
                    if s.side * p[2] < .08: p = A(p[0], p[1], s.side * .08)
                    p = s.push(p, L, s.room[c, r])
                s.V[c, r] = (p - old) / h; moved = p - s.P[c, r]; s.P[c, r] = p; above = p
    def turn(s, P, c, r):
        up = unit(P[c, r] - P[c, r + 1]); a, b = max(c - 1, 0), min(c + 1, s.C - 1); x = A(s.even, 0, 0); x = x + (unit(P[b, r] - P[a, r] + P[b, r + 1] - P[a, r + 1]) - x) * ((.35 if a == c or b == c else .7) * TWIST); x = unit(x - up * (x @ up)); return np.stack([x, up, np.cross(x, up)], 1)
    def skin(s, V, N):
        W = weights(SPEC[s.d['part']], V); v, n = W[:, [0]] * V, W[:, [0]] * N; k = 1
        for c in range(s.C):
            for r in range(s.N - 1): D = s.turn(s.P, c, r) @ s.turn(s.R, c, r).T; v = v + W[:, [k]] * ((V - s.R[c, r]) @ D.T + s.P[c, r]); n = n + W[:, [k]] * (N @ D.T); k += 1
        return v, n / np.linalg.norm(n, axis=1, keepdims=True)
# legs: right (forward, sideways), left; speed forward; seconds per swing (0 = still, held long enough to settle)
POSES = dict(stand=((0, 0), (0, 0), 0, 0), walk=((26, 0), (-26, 0), 10, .9), sprint=((62, 0), (-48, 0), 24, .55), slide=((82, 8), (18, -10), 26, 0), kick=((112, 4), (-12, 0), 4, 0), slide0=((82, 0), (18, 0), 26, 0))          # slide0: the same without legs going sideways
if __name__ == '__main__':
    nr = sys.argv[1]; D = json.load(open(f'{R}/models/leaf{nr}m_bones.json')); Z = np.load(f'{R}/models/leaf{nr}m_mesh.npz'); out = {}; T0 = (A(0, 0, 0), np.eye(3))
    for name, (rl, ll, speed, cyc) in POSES.items():
        air = A(0, 0, speed / (speed + 24)); PN = [Panel(d) for d in D]; time = 3 * cyc if cyc else 1.5; n = int(time * 60); worst = {}
        for i in range(1, n + 1):
            t = i * time / n; w = np.cos(2 * np.pi * (t - time) / cyc) if cyc else min(1, t / .25); mid, amp = ((rl[0] + ll[0]) / 2, (rl[0] - ll[0]) / 2) if cyc else (0, 0); a, b = ((mid + amp * w, rl[1]), (mid - amp * w, ll[1])) if cyc else ((rl[0] * w, rl[1] * w), (ll[0] * w, ll[1] * w)); CF = [T0, leg(1, *a), leg(-1, *b)]; L = [limb(c, h) for c, h in zip(CF, HALF)]
            for p in PN: p.step(1 / 60, L, air, t)
            if i > n - (cyc * 60 if cyc else 1):
                for p in PN:
                    v, m = p.skin(Z[p.d['part'] + '_V'], Z[p.d['part'] + '_N'])
                    for (at, r), h in zip(CF[1:], HALF[1:]): q = np.abs((v - at) @ r); q = np.minimum(h[0] - q[:, 0], np.minimum(h[1] - q[:, 1], h[2] - q[:, 2])); if_ = q.max() > worst.get(p.d['part'], (-9,))[0]; worst[p.d['part']] = (q.max(), a[0], b[0], *np.round(Z[p.d['part'] + '_V'][q.argmax()], 2), int((q > .02).sum())) if if_ else worst[p.d['part']]
                g = {p.d['part']: p for p in PN}
                if 'LinenApron' in g: worst['bones apron = dress'] = (max(worst.get('bones apron = dress', (0,))[0], np.abs(g['LinenApron'].P - g['WrapSkirtFront'].P).max()),)
        for p in PN: out[f"{name}|{p.d['part']}|V"], out[f"{name}|{p.d['part']}|N"] = p.skin(Z[p.d['part'] + '_V'], Z[p.d['part'] + '_N'])
        [print(name, k, 'deepest in a bare leg %.3f' % v[0], '| right leg, left leg, point at rest, points deeper than .02:', [round(float(x), 2) for x in v[1:]]) for k, v in worst.items()]
    np.savez(f'{R}/models/leaf{nr}m_pose.npz', **out)