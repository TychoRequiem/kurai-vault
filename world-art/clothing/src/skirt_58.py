"""Moving tails of Mist 58: front and back, each TWO LOOSE HALVES (as skirt_14.py), hinge at y -.50 (as skirt_18.py): bones, weights, a glb with skin per part. Columns c1 c2 = right leg, c3 c4 = left leg; a half never follows a bone of the other half.
Per part X: X_root (part centre, no weights) > X_hold (still, holds the top edge) > X_c1_r1 > X_c1_r2 .. ; columns run from the wearer's right to the left. Bones are unrotated at rest: + about X = forward. No bone on the side: ClothMotion pushes along Z only."""
import json, numpy as np
import skirt_07 as S7
Y0 = -.50; LONG = 1.44
PANELS = dict(SplitCoatFront=dict(p='SCF', side=-1, x=(.95, .25, -.25, -.95), n=3), SplitCoatBack=dict(p='SCB', side=1, x=(.95, .25, -.25, -.95), n=3))
def bones(d):
    from mist_58hd import O_
    p, s = d['p'], d['side']; O = O_; st = LONG / d['n']; z = lambda y: s * (.5 + O(y) - .015); L = [(p + '_hold', p + '_root', (float(np.mean(d['x'])), Y0, z(Y0)))]
    for i, x in enumerate(d['x']):
        for r in range(d['n']): y = Y0 - st * r; L.append((f'{p}_c{i + 1}_r{r + 1}', f'{p}_c{i + 1}_r{r}' if r else p + '_hold', (x, y, z(y))))
    return L
def weights(V, d):
    """points x (hold, c1 r1.., c2 ..). Down: half and half at every bone, the hold lets go over the first half step; round the corner it lets go more slowly, so the side does not tear open at the top"""
    n, X = d['n'], np.array(d['x']); st = LONG / n; q = np.clip((Y0 - V[:, 1]) / st, 0, None); back = np.clip((.50 - d['side'] * V[:, 2]) / .5, 0, 1.2) * (np.abs(V[:, 0]) > 1.02); K = np.zeros((len(V), n + 1)); a = np.clip(q + .5, 0, n - 1e-6); i = a.astype(int); f = a - i; top = q < .5; f[top] = q[top] * 2; i[top] = 0
    for k in range(len(V)): K[k, i[k]] += 1 - f[k]; K[k, min(i[k] + 1, n)] += f[k]
    e = .5 + .5 * back; h = np.clip(1 - q / e, 0, 1); more = np.maximum(h - K[:, 0], 0); rest = 1 - K[:, 0]; g = np.where(rest > 1e-9, (1 - np.maximum(h, K[:, 0])) / np.maximum(rest, 1e-9), 0); K[:, 1:] *= g[:, None]; K[:, 0] += more
    r = V[:, 0] > 0; g = np.clip((np.abs(V[:, 0]) - X[1]) / (X[0] - X[1]), 0, 1); g = g * g * (3 - 2 * g); H = np.stack([r * g, r * (1 - g), ~r * (1 - g), ~r * g], 1)
    W = np.zeros((len(V), 1 + len(X) * n)); W[:, 0] = K[:, 0]
    for c in range(len(X)): W[:, 1 + c * n:1 + (c + 1) * n] = K[:, 1:] * H[:, [c]]
    return W
def write(ms, s):
    from hq import R; import geo; geo.glb([m for n, m in ms.items() if n not in PANELS], f'{R}/models/hq_{s}.glb', atlas=np.array((2048, 2048), float)); out = []          # the still parts alone
    for n, d in PANELS.items():          # the writer of Sand 7, with these bones and weights
        S7.bones, S7.weights = (lambda _, d=d: bones(d)), (lambda V, d=d: weights(V, d)); q = S7.glb(ms[n], f'{R}/models/hq_{s}_{n.lower()}.glb', 0); q.update(prefix=d['p'], columns=len(d['x']), rows=d['n'], tail=round(LONG / d['n'], 4), side=d['side']); out.append(q)
    json.dump(out, open(f'{R}/models/mist58_bones.json', 'w'), indent=1); print('bones', [(q['part'], q['tris'], q['points'], len(q['bones'])) for q in out])

