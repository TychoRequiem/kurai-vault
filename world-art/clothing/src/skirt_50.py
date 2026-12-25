"""Moving panels of Sand 50: bones, weights, a glb with skin per part, and the test of the movement (no Blender needed).
python skirt_50.py  -> models/sand50_pose.npz: the panels in the poses of the picture, worked out with the sums of ClothMotion (sim_4344.py); says how deep a leg comes through and how much room there is between the layers.
The vest has the bones of the dress in the same places and copies its turns. Bones unrotated at rest: + about X = forward."""
import json, numpy as np
import moving_4344 as mv
YJ, ST = -.62, .465; X = (.5, 0., -.5)
row = lambda pre, hem, back: dict(pre=pre, x=X, hinge=YJ, step=ST, rows=4, hem=hem, back=back)
SPEC = dict(TownDressFront=row('TF', -2.48, 0), TownDressBack=row('TB', -2.48, 1), TownVestFront=row('OF', -1.80, 0), TownVestBack=row('OB', -1.80, 1))
LIKE = dict(TownVestFront='TownDressFront', TownVestBack='TownDressBack'); SIDE = .42          # SIDE: how much the edge of the cloth round the side stays behind
def weights(s, V):
    """points x (hold, c1 r1.., c2 .., c3 ..). Down: half and half at every bone. Round the corner the hold lets go more slowly and never quite: a closed dress hangs there between front and back"""
    n, C = s['rows'], np.array(s['x']); sd = 1 if s['back'] else -1; q = np.clip((s['hinge'] - V[:, 1]) / s['step'], 0, None); K = np.zeros((len(V), n + 1)); a = np.clip(q + .5, 0, n - 1e-6); i = a.astype(int); f = a - i; top = q < .5; f[top] = q[top] * 2; i[top] = 0
    for k in range(len(V)): K[k, i[k]] += 1 - f[k]; K[k, min(i[k] + 1, n)] += f[k]
    b = np.clip((.50 - sd * V[:, 2]) / .9, 0, 1) * (np.abs(V[:, 0]) > 1.005); h = np.maximum(np.clip(1 - q / (.5 + b), 0, 1), SIDE * b ** 1.3); h = np.maximum(h, K[:, 0]); rest = 1 - K[:, 0]; K[:, 1:] *= np.where(rest > 1e-9, (1 - h) / np.maximum(rest, 1e-9), 0)[:, None]; K[:, 0] = h
    H = np.stack([np.interp(-V[:, 0], -C, np.eye(len(C))[c]) for c in range(len(C))], 1); return np.concatenate([K[:, :1]] + [K[:, 1:] * H[:, [c]] for c in range(len(C))], 1)
mv.weights = weights
def write(ms):
    import geo; from sand_50hd import FD, BD; R = mv.R
    D = [mv.skinned(ms[n], s, BD if s['back'] else FD, f'{R}/models/hq_v50_{n.lower()}.glb') for n, s in SPEC.items()]
    for d in D: d.update(tail=ST, **({'like': LIKE[d['part']]} if d['part'] in LIKE else {}))
    json.dump(D, open(f'{R}/models/sand50_bones.json', 'w'), indent=1); geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_v50.glb', atlas=np.array([2048., 2048.])); np.savez(f'{R}/models/sand50_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print('bones', [(d['part'], len(d['bones']), d['tris']) for d in D], 'sum', sum(len(m.F) for m in ms.values()))
def sim():
    import sim_4344 as sm; sm.SPEC, sm.weights = SPEC, weights; sm.AIR['TownDressBack'] = .95; sm.TAIL.update(TownDressFront=ST, TownDressBack=ST); A, unit = sm.A, sm.unit; R = mv.R
    def turn(s, P, c, r):          # as Solver.turn now, Follow = 1
        d = unit(P[c, r + 1] - P[c, r]); up = -d; dn = -d[1]; x = A(dn + d[2] ** 2 / (1 + dn), d[0], -d[0] * d[2] / (1 + dn)) if dn > -.9 else A(1, 0, 0); x = x * s.even; a, b = max(c - 1, 0), min(c + 1, s.C - 1); x = x + (unit(P[b, r] - P[a, r] + P[b, r + 1] - P[a, r + 1]) - x) * (.15 if a == c or b == c else .7); x = unit(x - up * (x @ up)); return np.stack([x, up, np.cross(x, up)], 1)
    sm.Panel.turn = turn; D = json.load(open(f'{R}/models/sand50_bones.json')); Z = np.load(f'{R}/models/sand50_mesh.npz'); out = {}; T0 = (A(0, 0, 0), np.eye(3))
    PS = {k: sm.POSES[k] for k in ('stand', 'walk', 'sprint', 'slide', 'kick')}
    for name, (rl, ll, speed, cyc) in PS.items():
        air = A(0, 0, speed / (speed + 24)); PN = {d['part']: sm.Panel(d) for d in D}; time = 3 * cyc if cyc else 1.5; n = int(time * 60); worst = {}
        for i in range(1, n + 1):
            t = i * time / n; w = np.cos(2 * np.pi * (t - time) / cyc) if cyc else min(1, t / .25); mid, amp = ((rl[0] + ll[0]) / 2, (rl[0] - ll[0]) / 2) if cyc else (0, 0); a, b = ((mid + amp * w, rl[1]), (mid - amp * w, ll[1])) if cyc else ((rl[0] * w, rl[1] * w), (ll[0] * w, ll[1] * w)); CF = [T0, sm.leg(1, *a), sm.leg(-1, *b)]; L = [sm.limb(c, h) for c, h in zip(CF, sm.HALF)]
            for p in ('TownDressFront', 'TownDressBack'): PN[p].step(1 / 60, L, air, t)
            if i > n - (cyc * 60 if cyc else 1) and i % 3 == n % 3:
                for p in ('TownDressFront', 'TownDressBack'):
                    v, _ = PN[p].skin(Z[p + '_V'], Z[p + '_N'])
                    for (at, r), h in zip(CF[1:], sm.HALF[1:]): q = np.abs((v - at) @ r); q = np.minimum(h[0] - q[:, 0], np.minimum(h[1] - q[:, 1], h[2] - q[:, 2])); worst[p] = max(worst.get(p, (-9,)), (round(float(q.max()), 3), int((q > .03).sum()), tuple(float(x) for x in np.round(Z[p + '_V'][q.argmax()], 2)), round(a[0])))
        for k, m in LIKE.items(): PN[k].P = PN[m].P
        for p, q in PN.items(): out[f'{name}|{p}|V'], out[f'{name}|{p}|N'] = q.skin(Z[p + '_V'], Z[p + '_N'])
        print(name, worst); gap(Z, out, name)
    np.savez(f'{R}/models/sand50_pose.npz', **out)
def gap(Z, out, name):
    """inside of the vest against the outside of the dress it lies on (same row and column); below 0 = through it"""
    for v, d in LIKE.items():
        E, EN, D, DN = Z[v + '_V'], Z[v + '_N'], Z[d + '_V'], Z[d + '_N']; s = 1 if SPEC[v]['back'] else -1; r = []
        I = np.where((EN[:, 2] * s < -.6) & (E[:, 1] < -.63) & (np.abs(E[:, 0]) < .99))[0]; J = np.where(DN[:, 2] * s > .6)[0]
        for i in I:
            q = np.abs(D[J, 0] - E[i, 0]) + np.abs(D[J, 1] - E[i, 1]) * 3; k = J[q.argmin()]
            if q.min() < .02: r.append(((out[f'{name}|{v}|V'][i] - out[f'{name}|{d}|V'][k]) @ out[f'{name}|{d}|N'][k], *np.round(E[i], 2)))
        r.sort(); print('   ', v, len(r), 'pairs, least room %.3f at' % r[0][0], [float(x) for x in r[0][1:]], 'through', sum(q[0] < 0 for q in r))
if __name__ == '__main__': sim()
