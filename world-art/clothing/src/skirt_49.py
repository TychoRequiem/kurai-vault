"""Moving trouser legs of Sand 49: bones, weights, a glb with skin per leg. The part is joined to the LEG, all numbers are in the space of the leg (middle of the Right / Left Leg = 0), not of the torso as with the skirts.
Per part X (WR right, WL left): X_root (part centre, no weights) > X_hold (still: everything above the hinge) > X_c1_r1 > r2 > r3 in front, X_c2_r1 > r2 > r3 at the back. The sides hang half on the front, half on the back chain. Bones are unrotated at rest, axes of the leg: + about X = forward."""
import json, numpy as np
import skirt_07 as S7
N = 3; PANELS = dict(DuskLegR=('WR', 'Right Leg'), DuskLegL=('WL', 'Left Leg'))
def dims():
    from sand_49hd import YH, HEM
    return YH, YH - HEM
def bones(p):
    from sand_49hd import LF, pk
    Y0, LONG = dims(); st = LONG / N; L = [(p + '_hold', p + '_root', (0., Y0, 0.))]
    for i, s in enumerate((-1, 1)):
        for r in range(N): y = Y0 - st * r; L.append((f'{p}_c{i + 1}_r{r + 1}', f'{p}_c{i + 1}_r{r}' if r else p + '_hold', (0., y, s * (.5 + pk(LF, y) - .015))))
    return L
def weights(V):
    """points x (hold, c1 r1-r3, c2 r1-r3)"""
    Y0, LONG = dims(); st = LONG / N; q = np.clip((Y0 - V[:, 1]) / st, 0, None); K = np.zeros((len(V), N + 1)); a = np.clip(q + .5, 0, N - 1e-6); i = a.astype(int); f = a - i; top = q < .5; f[top] = q[top] * 2; i[top] = 0
    for k in range(len(V)): K[k, i[k]] += 1 - f[k]; K[k, min(i[k] + 1, N)] += f[k]
    h = np.clip(.5 - V[:, 2] / .96, 0, 1); h = h * h * (3 - 2 * h); W = np.zeros((len(V), 1 + 2 * N)); W[:, 0] = K[:, 0]; W[:, 1:1 + N] = K[:, 1:] * h[:, None]; W[:, 1 + N:] = K[:, 1:] * (1 - h)[:, None]; return W
def write(ms, s):
    from hq import R; import geo; geo.glb([m for n, m in ms.items() if n not in PANELS], f'{R}/models/hq_{s}.glb', atlas=np.array((2048, 2048), float)); out = []; Y0, LONG = dims()
    for n, (p, limb) in PANELS.items():
        S7.bones, S7.weights = (lambda _, p=p: bones(p)), weights; q = S7.glb(ms[n], f'{R}/models/hq_{s}_{n.lower()}.glb', 0)
        for b in q['bones']: b['limb'] = b.pop('torso')
        q.update(prefix=p, limb=limb, columns=2, sides=[-1, 1], rows=N, tail=round(LONG / N, 4)); out.append(q)
    json.dump(out, open(f'{R}/models/sand49_bones.json', 'w'), indent=1); print('bones', [(q['part'], q['tris'], q['points'], len(q['bones'])) for q in out])
