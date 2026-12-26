"""Moving panels of Mist 55, a half skirt over the right leg: bones, weights, a glb with skin per part. After skirt_18.py, with two columns, both over the right leg.
Per part X: X_root (part centre, no weights) > X_hold (still, holds the top edge) > X_c1_r1 > .. r4; c1 = outside, c2 = beside the open edge. Bones are unrotated at rest: + about X = forward. No bone on the side: ClothMotion pushes along Z only."""
import json, numpy as np
import skirt_07 as S7
Y0 = -.50; LONG = 1.34
PANELS = dict(HalfSkirtFront=dict(p='HF', side=-1, x=(.80, .25), n=4), HalfSkirtBack=dict(p='HB', side=1, x=(.80, .25), n=4))
def bones(d):
    from mist_55hd import O_
    p, s = d['p'], d['side']; st = LONG / d['n']; z = lambda y: s * (.5 + O_(y) - .014); L = [(p + '_hold', p + '_root', (float(np.mean(d['x'])), Y0, z(Y0)))]
    for i, x in enumerate(d['x']):
        for r in range(d['n']): y = Y0 - st * r; L.append((f'{p}_c{i + 1}_r{r + 1}', f'{p}_c{i + 1}_r{r}' if r else p + '_hold', (x, y, z(y))))
    return L
def weights(V, d):
    import skirt_18 as S8; S8.Y0, S8.LONG = Y0, LONG; return S8.weights(V, d)
def write(ms, s):
    from hq import R; import geo; geo.glb([m for n, m in ms.items() if n not in PANELS], f'{R}/models/hq_{s}.glb', atlas=np.array((2048, 2048), float)); out = []          # the still parts alone
    for n, d in PANELS.items():
        S7.bones, S7.weights = (lambda _, d=d: bones(d)), (lambda V, d=d: weights(V, d)); q = S7.glb(ms[n], f'{R}/models/hq_{s}_{n.lower()}.glb', 0); q.update(prefix=d['p'], columns=len(d['x']), rows=d['n'], tail=round(LONG / d['n'], 4), side=d['side']); out.append(q)
    json.dump(out, open(f'{R}/models/mist55_bones.json', 'w'), indent=1); print('bones', [(q['part'], q['tris'], q['points'], len(q['bones'])) for q in out])
