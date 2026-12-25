"""Moving end of the hip cloth of Sand 8: bones, weights and models/hq_v08_end.glb for DuneEnd. Writes with the glb() of skirt_07.py; only the bones and weights are its own.
E_root (part centre, no weights) > E_hold (still, holds the top under the knot) > E_c1_r1 > .. E_c1_r4 and the same for c2, c3. Unrotated at rest, + about X = forward. Numbers: models/sand08_bones.json"""
import json, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import skirt_07 as S7
CF = (.12, .50, .88); Y0, STEP, N = -.46, .41, 4          # columns as a part of the width at that height: c1 inner side, c2 middle, c3 outer side; the chains spread with the cloth
def bones(back=0):
    from sand_08hd import EO, XI, XO, pk
    z = lambda y: -(.5 + pk(EO, y) - .015); X = lambda y, a: pk(XI, y) + (pk(XO, y) - pk(XI, y)) * a; L = [('E_hold', 'E_root', (X(Y0, .5), Y0, z(Y0)))]
    for i, a in enumerate(CF):
        for r in range(N): y = Y0 - STEP * r; L.append((f'E_c{i + 1}_r{r + 1}', f'E_c{i + 1}_r{r}' if r else 'E_hold', (X(y, a), y, z(y))))
    return L
def weights(V):
    q = np.clip((Y0 - V[:, 1]) / STEP, 0, None); K = np.zeros((len(V), N + 1)); a = np.clip(q + .5, 0, N - 1e-6); i = a.astype(int); f = a - i; top = q < .5; f[top] = q[top] * 2; i[top] = 0
    for k in range(len(V)): K[k, i[k]] += 1 - f[k]; K[k, min(i[k] + 1, N)] += f[k]
    from sand_08hd import XI, XO, pk
    xi, xo = np.array([(pk(XI, y), pk(XO, y)) for y in V[:, 1]]).T; g = np.clip(((V[:, 0] - xi) / (xo - xi) - CF[0]) / (CF[1] - CF[0]), 0, 2); H = np.stack([np.clip(1 - g, 0, 1), 1 - np.abs(g - 1), np.clip(g - 1, 0, 1)], 1); return np.concatenate([K[:, :1]] + [K[:, 1:] * H[:, [c]] for c in range(3)], 1)
def write(ms, s):
    from hq import R; import geo; geo.glb([m for n, m in ms.items() if n != 'DuneEnd'], f'{R}/models/hq_{s}.glb', atlas=np.array((2048, 2048), float)); S7.bones, S7.weights = bones, weights
    d = [S7.glb(ms['DuneEnd'], f'{R}/models/hq_{s}_end.glb', 0)]; json.dump(d, open(f'{R}/models/sand08_bones.json', 'w'), indent=1); print('bones', len(d[0]['bones']), d[0]['tris'], d[0]['points'])
if __name__ == '__main__':          # blender -b --python skirt_08.py : fbx, and both files loaded again and compared (skirt_fbx.py with the names of 8)
    import os; H = os.path.dirname(os.path.abspath(__file__)); t = open(H + '/skirt_fbx.py', encoding='utf8').read().replace('sand07_bones', 'sand08_bones').replace('hq_v07_', 'hq_v08_').replace("('front', 'back')", "('end',)"); __file__ = H + '/skirt_fbx.py'; exec(compile(t, __file__, 'exec'))
