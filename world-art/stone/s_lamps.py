"""Stone Village round 2: the walk-in buildings again with round, ribbed paper lanterns. Same shapes, same origins; only paper, timber and iron leave the script.
heavy.ps1 blender s_lamps.py <log> prev|export halls2 <names|all>"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mkit, halls_m, round2, s_homes, s_halls as H
SEG = 18
def ribbed(k, x, y, zb, zt, R, r0, r1, ribs, belly):
    """paper body: thin bamboo hoops stand out, the paper sags in between"""
    P, C = [(0, zb), (r0 * .9, zb)], [.7, .75]
    for i in range(ribs + 1):
        f = lambda t: (r0 + (r1 - r0) * t) + (R - (r0 + r1) / 2) * math.sin(math.pi * t) ** belly; t = i / ribs; P.append((f(t), zb + (zt - zb) * t)); C.append(.66)
        if i < ribs: u = (i + .5) / ribs; P.append((f(u) * .955, zb + (zt - zb) * u)); C.append(1.0)
    P += [(0, zt)]; C += [.7]; k.ring('paper', P, SEG, (x, y), 1, C)
def roundlamp(k, x, y, z, s=1.0, drop=1.2):
    k.tube('iron', [(x, y, z), (x, y, z - drop)], .05, 5, 1, True, 1); zz = z - drop; k.ring('timber', [(0, zz + .02), (.42 * s, zz + .02), (.42 * s, zz - .2), (0, zz - .2)][::-1], 16, (x, y), 1); ribbed(k, x, y, zz - 2.24 * s, zz - .16 * s, 1.0 * s, .42 * s, .40 * s, 7, .62); k.ring('timber', [(0, zz - 2.42 * s), (.42 * s, zz - 2.42 * s), (.42 * s, zz - 2.2 * s), (0, zz - 2.2 * s)], 16, (x, y), 1)
def lamp(k, x, y, z, s=1.0, hook=True):
    if hook: k.tube('iron', [(x, y, z), (x, y, z - .75 * s)], .06 * s, 5, 1, True, 1)
    k.ring('iron', [(0, z - .95 * s), (.62 * s, z - .95 * s), (.18 * s, z - .55 * s), (0, z - .55 * s)], 16, (x, y), 1); ribbed(k, x, y, z - 2.5 * s, z - .93 * s, .50 * s, .44 * s, .43 * s, 5, 1.0); k.ring('iron', [(0, z - 2.72 * s), (.56 * s, z - 2.72 * s), (.56 * s, z - 2.48 * s), (0, z - 2.48 * s)], 16, (x, y), 1)
    for i in range(4): a = math.pi / 4 + math.pi / 2 * i; c, q = math.cos(a) * .54 * s, math.sin(a) * .54 * s; k.beam('iron', (x + c, y + q, z - 2.5 * s), (x + c, y + q, z - .90 * s), .09 * s, None, 0)
for m in (mkit, halls_m, round2, s_homes, H):
    if hasattr(m, 'roundlamp'): m.roundlamp = roundlamp
    if hasattr(m, 'lamp'): m.lamp = lamp
_e = mkit.export
def export(objs, path, *a): keep = [o for o in objs if o.name.split('__')[1][:5] in ('paper', 'timbe', 'iron')]; print('KEEP', len(keep), [o.name for o in keep]); return _e(keep, path, *a)
mkit.export = export
if __name__ == '__main__': mkit.run({n: H.seen(n, f) for n, f in H.HALLS.items()})
