"""stone_laceguard 2026-12-26: the Laced Guard of Sand 8 for the LEFT arm (Stone 22). Own glb (hq_stone_laceguard.glb); uses the sheet hq_sand_acc_upper as it is, nothing is painted.      python stone_laceguard.py"""
import json, hq6
from sand_acc_upper import *
from draft import mirror
NAME = 'stone_laceguard'
def laceguardl():
    keep = Mesh.finish; Mesh.finish = lambda s, *a: s          # the raw right one, then mirrored
    try: M = laceguard()
    finally: Mesh.finish = keep
    return mirror(M, 'LaceGuardL', 'Left Arm').finish(58)
if __name__ == '__main__':
    assert 'paint' not in sys.argv and 'glb' not in sys.argv; sys.argv += ['nopic']
    m = run(NAME, {Q: (2048, 2048)}, PAINTERS, dict(LaceGuardL=(laceguardl, Q)), [])['LaceGuardL']; W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    hq6.glb([m], f'{W}/models/hq_{NAME}.glb', atlas=np.array(SETS[Q], float)); d = dict(LaceGuardL=dict(center=m.center.tolist(), size=(m.hi - m.lo).tolist(), limb=m.limb, set=NAME, tris=len(m.F))); json.dump(d, open(f'{W}/models/{NAME}_parts.json', 'w')); print(d)