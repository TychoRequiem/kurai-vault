"""Moving skirt of Sand 9: bones and weights; the glb writer is that of skirt_07.py. SplitSkirtFront (F_) and SplitSkirtBack (B_), one MeshPart each, with TWO LOOSE HALVES: columns c1 c2 = right leg, c3 c4 = left leg.
Per part: X_root (part centre, no weights) > X_hold (still, holds the top edge) > X_c1_r1 > r2 > r3, and the same for c2..c4: 14 bones. Numbers for the script: models/sand09_bones.json"""
import json, numpy as np, skirt_07 as K
CX = (.95, .25, -.25, -.95); RY = (-.62, -1.04, -1.54); HEM = -2.12; N = 3
def bones(back):
    from sand_09hd import O_
    p, s = ('B', 1) if back else ('F', -1); z = lambda y: s * (.5 + O_(y) - .015); L = [(p + '_hold', p + '_root', (0, RY[0], z(RY[0])))]
    for i, x in enumerate(CX):
        for r, y in enumerate(RY): L.append((f'{p}_c{i + 1}_r{r + 1}', f'{p}_c{i + 1}_r{r}' if r else p + '_hold', (x, y, z(y))))
    return L
def weights(V):
    """hold, then c1 r1-r3, c2, c3, c4. A half never follows a bone of the other half"""
    q = np.interp(-V[:, 1], [-RY[0], -RY[1], -RY[2], -HEM], [0, 1, 2, 3]); K_ = np.zeros((len(V), N + 1)); a = np.clip(q + .5, 0, N - 1e-6); i = a.astype(int); f = a - i; top = q < .5; f[top] = q[top] * 2; i[top] = 0
    for k in range(len(V)): K_[k, i[k]] += 1 - f[k]; K_[k, min(i[k] + 1, N)] += f[k]
    g = np.clip((np.abs(V[:, 0]) - .25) / .70, 0, 1); r = V[:, 0] > 0; W = np.zeros((len(V), 1 + 4 * N)); W[:, 0] = K_[:, 0]
    for c, h in enumerate((r * g, r * (1 - g), ~r * (1 - g), ~r * g)): W[:, 1 + c * N:1 + (c + 1) * N] = K_[:, 1:] * h[:, None]
    return W
K.bones, K.weights = bones, weights
def write(ms, s):
    from hq import R; import geo; names = ('SplitSkirtFront', 'SplitSkirtBack'); geo.glb([m for n, m in ms.items() if n not in names], f'{R}/models/hq_{s}.glb', atlas=np.array((2048, 2048), float))
    d = [K.glb(ms[n], f'{R}/models/hq_{s}_{k}.glb', b) for b, (n, k) in enumerate(zip(names, ('front', 'back')))]; json.dump(d, open(f'{R}/models/sand09_bones.json', 'w'), indent=1); print('bones', [(q['part'], q['tris'], q['points'], len(q['bones'])) for q in d])