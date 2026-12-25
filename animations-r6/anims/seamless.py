"""Clips that exist only so states hand over without a pop (2026-12-22).
Block flinches as upper-body versions of BlockUpper / KatanaBlockUpper: the game lets you walk while blocking, so the legs stay with Walk/Idle."""
from common import *
import guard_cast as gc, upper as up
from guard_cast import BRA, BLA

def fl(n, base, d, d2, sword=False):
    """jolt in 2 frames, a soft second bounce, back into the held guard exactly (start = end = the guard loop's first pose)"""
    return Anim(n, .3, [(0, base), (.035, {**base, **d}, 'out'), (.07, {**base, **d}, 'io'), (.17, {**base, **d2}), (.3, base)], prio='Action2', marks=[(.02, 'Hit')], joints=up.UP, sword=sword, edge=False)

b, k = up.b0, up.k0
F1 = fl('BlockFlinchUpper1', b, dict(pel=(.02, -.2, -.42), rot=(-5, 0, 6), head=(16, 0, 5), RA=A(16, 74, roll=-20, ext=-.32, off=(-.05, -.05, .3)), LA=A(-56, 14, ext=-.05, off=(-.05, -.1, .42))), dict(pel=(0, -.16, -.1), rot=(13, -13, -1), head=(10, 2, 0)))
F2 = fl('BlockFlinchUpper2', b, dict(pel=(-.05, -.22, -.4), rot=(2, -28, -8), head=(16, 8, -6), RA=A(-14, 54, roll=-20, ext=-.3, off=(-.1, -.1, .35)), LA=A(-38, 16, ext=-.05, off=(0, -.1, .4))), dict(pel=(0, -.16, -.08), rot=(12, -8, 1), head=(10, 2, 0)))
K1 = fl('KatanaBlockFlinch1', k, dict(pel=(.02, -.2, -.42), rot=(-6, -4, 6), head=(15, 2, 5), RA=A(8, 14, ext=-.15, off=(-.05, .05, .25), blade=(-80, 44)), LA=A(-10, 32, ext=-.12, off=(-.05, .05, .25))), dict(pel=(0, -.16, -.1), rot=(12, -17, -1)), sword=True)
K2 = fl('KatanaBlockFlinch2', k, dict(pel=(-.05, -.22, -.4), rot=(1, -34, -8), head=(15, 8, -6), RA=A(-2, -2, ext=0, off=(0, 0, .55), blade=(-94, 14)), LA=A(-24, 14, ext=.05, off=(-.05, -.05, .5))), dict(pel=(0, -.16, -.08), rot=(11, -11, 1)), sword=True)

ANIMS = [F1, F2, K1, K2]

# ---- held casts: upper body only, so the caster can still walk or turn underneath
import copy
T = lambda *a, **k: A(*a, sp='t', **k)
def hold(n, L, base, shake, k=4):
    """a strained hold: small uneven tremor, never the same way twice inside the loop"""
    ks = [(0, base)]
    for i in range(1, k):
        s = shake * (1 if i % 2 else -.6) * (1 + .3 * (i % 3)); p = {**base, 'pel': (base['pel'][0], base['pel'][1] - .012 * abs(s), base['pel'][2] - .02 * s), 'rot': (base['rot'][0] - 1.1 * s, base['rot'][1] + .7 * s, base['rot'][2]), 'head': (base['head'][0] + 1.2 * s, *base['head'][1:])}
        for c, e in (('RA', 1), ('LA', -1)): p[c] = {**base[c], 'el': base[c]['el'] + e * 1.6 * s, 'az': base[c]['az'] + 1.1 * s}
        ks.append((L * i / k, p))
    return Anim(n, L, ks + [(L, base)], loop=True, joints=up.UP)
STAND = dict(LF=(-.6, 0, .5, 8), RF=(.65, 0, -.5, 24), hilt=0)
# breath: seal at the mouth, chest thrown forward, the free arm braced behind against the recoil
BH = hold('BreathHold', .5, dict(pel=(0, -.14, .12), rot=(20, -26, 0), head=(-2, 6, 0), RA=A(-42, 40, roll=10, ext=-.05, off=(-.3, .1, .75)), LA=A(118, -34, ext=.12, off=(.1, 0, -.15)), **STAND), 1.)
# barrier: both palms push against the wall in front
SH = hold('ShieldHold', .8, dict(pel=(0, -.16, .08), rot=(17, -6, 0), head=(2, 0, 0), RA=A(-8, 14, ext=.28, off=(-.2, .1, .35)), LA=A(-8, 8, ext=.28, off=(-.2, .05, .35)), **STAND), .9, 6)
# summoning: the ground slam with the palms down at 0.20 s, where the summoning scripts expect it; 0.90 s long like the old clip
SS = copy.deepcopy(gc.GS); SS.name, SS.length, SS.marks = 'SummonSlam', .9, [(.20, 'Release')]
for tr in SS.tr.values():
    pre = tr.t <= .3001; tr.m = np.where(pre[:, None], tr.m * 1.5, tr.m); tr.t = np.where(pre, tr.t / 1.5, tr.t - .1)

ANIMS += [BH, SH, SS]
