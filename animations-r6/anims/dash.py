"""Runs and dashes as one family (2026-12-22, owner: the dash must match the sprint, the blade must trail low while running).
A dash is one stretched sprint stride: the same sprint pose function, played along a warped phase, with the body thrown further into it.
It starts in the push-off of a sprint step and ends at sprint speed on phase DASH_END, so the sprint can take over there without a jump."""
from common import *
from rig import vec, ry as _ry
import basics as bs
S, C = np.sin, np.cos; TAU = 2 * np.pi
sm = lambda u: (lambda x: x * x * (3 - 2 * x))(np.clip(u, 0, 1))

def trail(turned=0., el=-10., out=22.):                      # blade streams behind the travel direction, right blade out to the right, left blade to the left
    R = _ry(turned); r, l = vec(180 - out, el, 1), vec(180 - out, el, -1); return {'Grip': R @ r, 'LeftGrip': R @ l}

# ---- sprint: the 2026-12-22 clip unchanged, plus the wrist
SP = Anim('Sprint3', bs.ST, prio='Movement', loop=True, fn=bs.sprint, speed=bs.SV, marks=[(0, 'Footstep'), (.2, 'Footstep')], aim=lambda t: trail(), tilt=(0, 1))

# ---- carries: played over the sprint while the weapon is out. Arm hangs low beside the hip, handle across the fist, blade dragged behind
def low(t, side, lift=0.):
    q = TAU * t / .4; return swing(24 + 3 * S(2 * q + .4) + 2 * S(q - (.6 if side > 0 else 3.7)), 20 + 1.5 * S(2 * q), ext=.02, off=(.04, .02 * S(2 * q), 0))
def carry(name, el, out, dual=False):
    f = lambda t: dict(rot=(30, 0, 0), RA=low(t, 1), **(dict(LA=low(t, -1)) if dual else {}))
    def aim(t):
        q = TAU * t / .4; d = trail(0, el + 1.6 * S(2 * q - .5), out); return d if dual else {'Grip': d['Grip']}
    return Anim(name, .4, prio='Action', loop=True, fn=f, joints=['Right Shoulder'] + (['Left Shoulder'] if dual else []), aim=aim, tilt=(0, 1))
KC = carry('KatanaCarry2', -8, 24)

# ---- dashes
DL, DASH = .54, .40                                          # the script fades the clip from .40 s; the tail keeps running at sprint speed under the fade
from rig import Track
_ph = Track([(0, (.07,), 'auto'), (.08, (.125,), 'auto'), (.20, (.158,), 'auto'), (.32, (.19,), 'auto'), (.40, (.245,), 'auto'), (DL, (.385,), 'auto')], False)
phase = lambda t: float(_ph(t)[0]); DASH_END = phase(DASH)
def dash(t):
    k = sm(t / .09) * (1 - sm((t - .25) / .15)); d = dict(bs.sprint(phase(t))); lean, tw, ti = d['rot']
    x = 1 + .22 * k; rf, lf = d['RF'], d['LF']; st = lambda f: (f[0], max(f[1], .5 * k), f[2] * x, *f[3:])      # both feet off the floor, stride pulled long
    return dict(d, pel=(d['pel'][0], d['pel'][1] + .06 * k, d['pel'][2] + .1 * k), rot=(lean + 12 * k, tw, ti), head=(d['head'][0] - 5 * k, *d['head'][1:]), RF=st(rf), LF=st(lf),
                RA=swing(-58 - 8 * k, 13 - 3 * k, ext=.12 + .08 * k, off=(-.02, 0, -.1)), LA=swing(-58 - 8 * k, 13 - 3 * k, ext=.12 + .08 * k, off=(-.02, 0, -.1)))
MK_ = [(.05, 'Launch'), (.36, 'Footstep')]
DF = Anim('DashForward2', DL, fn=dash, marks=MK_, aim=lambda t: trail(0, -8), tilt=(0, 1))
# the same dash pushed off the other foot, so the script can pick the one nearest to the running step
DFL = Anim('DashForward2L', DL, fn=lambda t: flip(dash(t)), marks=MK_, aim=lambda t: trail(0, -8), tilt=(0, 1))
def side(a):                                                 # the same stride with the hips turned into the travel direction, eyes stay on the front
    def f(t):
        d = dash(t); w = 1 - .35 * sm((t - .3) / .2); d['rot'] = (d['rot'][0] * (.8 * w), d['rot'][1], d['rot'][2]); o = turn(d, a); return dict(o, head=(2, a * .22, 0))
    return f
DA = Anim('DashLeft2', DL, fn=side(72), marks=MK_, aim=lambda t: trail(72, -8, 40), tilt=(-1, 0))
DD = Anim('DashRight2', DL, fn=side(-72), marks=MK_, aim=lambda t: trail(-72, -8, 6), tilt=(1, 0))
def back(t):                                                 # the stride played backwards: same low body, arms stream the other way (towards the front)
    u = phase(t); k = sm(t / .09) * (1 - sm((t - .25) / .15)); d = dict(bs.sprint(-u % bs.ST)); w = 1 - .4 * sm((t - .3) / .2); st = lambda f: (f[0], max(f[1], .4 * k), f[2] * (.8 + .2 * k), *f[3:])
    return dict(d, rot=(24 * w + 6 * k, d['rot'][1], d['rot'][2]), head=(1, *d['head'][1:]), RF=st(d['RF']), LF=st(d['LF']), RA=swing(18 + 14 * k, 26 + 6 * k, ext=.08), LA=swing(18 + 14 * k, 26 + 6 * k, ext=.08))
DS = Anim('DashBack2', DL, fn=back, marks=MK_, aim=lambda t: trail(0, -6, 40), tilt=(0, -1))

# ---- carries for the other weapons: heavy, broad and hooked ones lie flat (edge outwards), so nothing drags through the floor
import weapons as wp, upper as up
def flat(t, el, out, dual=False):
    q = TAU * t / .4; d = trail(0, el + 1.4 * S(2 * q - .5), out); return {k: (v, 90 if k == 'Grip' else -90) for k, v in d.items() if dual or k == 'Grip'}
BC = Anim('BigCarry', .4, prio='Action', loop=True, fn=lambda t: dict(rot=(30, 0, 0), RA=low(t, 1)), joints=['Right Shoulder'], aim=lambda t: flat(t, -2, 28), tilt=(0, 1))
DC2 = Anim('DualCarry', .4, prio='Action', loop=True, fn=lambda t: dict(rot=(30, 0, 0), RA=low(t, 1), LA=low(t, -1)), joints=['Right Shoulder', 'Left Shoulder'], aim=lambda t: flat(t, -3, 28, True), tilt=(0, 1))
def kun(t): R = trail(0, -52, 25); return R      # small blade in a streaming arm: point down and back, across the fist
KNC = Anim('KunaiCarry', .4, prio='Action', loop=True, fn=lambda t: dict(rot=(30, 0, 0), **{k: bs.sprint(t)[k] for k in ('RA', 'LA')}), joints=['Grip', 'LeftGrip'], aim=kun, tilt=(0, 1))
CHC = Anim('ChakraBladesCarry', .4, prio='Action', loop=True, fn=lambda t: dict(rot=(30, 0, 0), **{k: bs.sprint(t)[k] for k in ('RA', 'LA')}), joints=['Grip', 'LeftGrip'], aim=lambda t: {k: -v for k, v in kun(t).items()}, tilt=(0, 1))      # knuckle knives: the blade leaves the back of the fist
# holds (upper body, so walking keeps its legs)
_b = {**wp.HG, **up.ST, 'rot': (6, -24, 2), 'head': (2, 6, 0), 'RA': A(30, -56, off=(0, 0, .15), blade=(158, 14))}
BI = Anim('BigHold', 2.4, [(0, _b), (1.2, {**_b, 'pel': (0, -.13, 0), 'rot': (8, -25, 2), 'RA': A(30, -54, off=(0, -.05, .15), blade=(158, 12))}), (2.4, _b)], prio='Idle', loop=True, lag=dict(RA=.1, head=.06), joints=up.UP, **wp.g)
_d = {**wp.DG, **up.ST, 'rot': (7, -16, 0), 'head': (2, 4, 0)}
DH2 = Anim('DualHold', 1.8, [(0, _d), (.9, {**_d, 'pel': (0, -.12, 0), 'rot': (8.5, -17, 0), 'RA': A(-22, -11, ext=-.15, off=(-.1, -.15, .5), blade=(-20, 76)), 'LA': A(-4, -23, ext=-.05, off=(-.1, -.1, .3), blade=(-62, 32))}), (1.8, _d)], prio='Idle', loop=True, lag=dict(RA=.08, LA=.05), joints=up.UP, **wp.d_)

ANIMS = [SP, KC, DF, DFL, DA, DS, DD, BC, DC2, KNC, CHC, BI, DH2]
