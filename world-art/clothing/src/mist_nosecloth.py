"""mist_nosecloth 2026-12-26: the Nose Cloth of Mist 16, second version: up to just under the eyes. Own glb (hq_mist_nosecloth.glb), because the shared model and sheet of mist_acc_upper are already uploaded.
Uses the painting 'msk' of the sheet hq_mist_acc_upper as it is: nothing is painted, the sheet and its UV places stay.      python mist_nosecloth.py
Face of the game (faces/png on a head 1.2 high, checked with faces-in-game-2026-12-22.jpg): lower edge of the eyes y .06, tip of the nose about -.10, mouth -.24"""
import json, hq6
from mist_acc_upper import *
NAME = 'mist_nosecloth'
def nosecloth():
    """close cloth from just under the eyes over the chin, a small peak on the nose, tied at the back. In front the lower edge lies against the chin at head y -.59 (torso .91), so hardly any skin shows when the head tips back; beside and behind it ends at -.52 to -.27, above the foot of the high collar"""
    M = Mesh('NoseCloth', 'Head'); p = P['msk']; D = np.array([0, 9, 20, 36, 56, 80, 112, 145, 172.]); d = np.radians(np.r_[-D[::-1], D[1:]]); k = np.abs(np.degrees(d)); X = np.clip(128 - k / 180 * 128, .3, 127.7)          # d = angle from the nose
    top = np.interp(k, D, [.105, .078, .034, .020, .026, .030, .010, -.040, -.085]); low = np.interp(k, [0, 14, 40, 75, 110, 145, 172], [-.590, -.590, -.580, -.52, -.43, -.36, -.27]); G = []; Y = [.4, 1.2, 7, 14, 21, 28, 36.8, 37.6]
    for v, o in zip(Y, (-.028, .010, .020, .024, .024, .014, .000, -.030)):
        q = (v - .4) / 37.2; y = lerp(top, low, q); nose = .046 * np.exp(-(k / 13) ** 2) * np.interp(y, [-.30, -.17, -.09, .02, .11], [0, .5, 1, .62, .30])
        r = .622 + o + nose - (.028 * S01((-.25 - y) / .33) ** 1.5 + .035 * S01((-.49 - y) / .10)) * np.exp(-(k / 85) ** 2) + (p.rel(X, np.full(len(d), v)) - MED(p)) * .6 * (.1 < q < .9); G.append(np.stack([-np.sin(d) * r, y, -np.cos(d) * r + .01], 1))
    vg.flat(M, np.array(G), p.uv(X, 0)[0], p.uv(0, np.array(Y))[1], (0, 0, -1)); c = A3(0, -.185, .632); pillow(M, P['knt'], c, (.18, .17, .070), rot_y(180), (3, 3), .4)
    for s, L in ((1, .20), (-1, .15)): A.st(M, 'ovl', [c + A3(s * .02, -.03, .035), c + A3(s * .08, -.05 - L * .4, .052), c + A3(s * .13, -.05 - L, .045)], [(s * .1, .2, 1), (s * .15, 0, 1), (s * .15, 0, 1)], [.08, .14, .06], .014, ends=False)
    return M.finish(58)
if __name__ == '__main__':
    assert 'paint' not in sys.argv and 'glb' not in sys.argv; sys.argv += ['nopic']
    m = run(NAME, {Q: (2048, 1024)}, PAINTERS, dict(NoseCloth=(nosecloth, Q)), [])['NoseCloth']; W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    hq6.glb([m], f'{W}/models/hq_{NAME}.glb', atlas=np.array(SETS[Q], float)); d = dict(NoseCloth=dict(center=m.center.tolist(), size=(m.hi - m.lo).tolist(), limb=m.limb, set=NAME, tris=len(m.F))); json.dump(d, open(f'{W}/models/{NAME}_parts.json', 'w')); print(d)
