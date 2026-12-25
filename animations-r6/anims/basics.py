"""Basic set, second pass (owner 2026-12-22): upright standing, more life and weight, strafe and backwards walk.
Old versions stay in move.py / move2.py / upper.py. Torso pitch when standing: 0-2 degrees, combat stance 2-4."""
from common import *
from move import pulse, WT, WV, WD, gait
import upper as up
S, C = np.sin, np.cos; TAU = 2 * np.pi

def F(th, x, py=0., pz=0., cut=0., out=0):                    # foot of a straight leg swung th degrees (+ = forward) from a hip at height 2 + py: an R6 leg lifts by turning, not by sliding into the torso
    t = np.radians(th); L = 2 - cut; return (x, max(0., 2 + py - L * np.cos(t) - .5 * abs(np.sin(t))), pz + L * np.sin(t), out)

# ---- standing
def idle(t):                                                # weight sinks into one hip, then the other; ribs and shoulders breathe; two looks around
    q = TAU * t / 8; b = S(3 * q); b2 = S(3 * q - .9); w = np.tanh(2.4 * S(q)) / .984
    look = 32 * pulse(t, 1.3, 1.65, 2.7, 3.2) - 28 * pulse(t, 5.2, 5.5, 6.5, 7.1); al = pulse(t, 5.2, 5.6, 6.6, 7.4)
    return dict(pel=(.11 * w, -.05 - .05 * (1 - w * w) + .022 * b, 0), rot=(.5 - 1.1 * b, -3 + 2 * w + .1 * look, 2.4 * w), head=(.6 + 1.3 * b2 - 2 * al, 2 + look, -2.4 * w), hilt=0,
                LA=swing(3 + 2.5 * b2 + 5 * al, 8 + 2.6 * b2 + 1.8 * w, off=(.04, .05 * b, 0)), RA=swing(1 + 2.5 * b2 + 7 * al, 9 + 2.6 * b2 - 1.8 * w + 3 * al, off=(.04, .05 * b, 0)),
                LF=(-.6, 0, .16, 2), RF=(.6, 0, -.16, 5))
ID = Anim('Idle2', 8., prio='Idle', loop=True, fn=idle)
GL = lambda e, u: A(-6, 8 + e, roll=-20, ext=-.25, off=(-.25, -.1 + u, .25)); GR = lambda e, u: A(-34, -20 + e, roll=20, ext=-.45, off=(-.1, -.1 + u, .75))
def stance(t):                                              # guard up, chest upright over bent hips; slow breath, weight creeps between the feet
    q = TAU * t / 2.4; b = S(2 * q); b2 = S(2 * q - .8); w = S(q)
    return dict(GUARD, pel=(.03 * w, -.3 + .025 * b, .04 * w), rot=(2.8 - .9 * b, -22 + 1.5 * w, .5 * w), head=(1 + .8 * b2, 5 - w, -.8 * w), LF=(-0.14, 0, 1.05, -22), RF=(0.14, 0, -1.05, 22), LA=GL(2.2 * b2, .035 * b), RA=GR(2.2 * b2, .035 * b))
CI = Anim('CombatIdle2', 2.4, prio='Idle', loop=True, fn=stance)
i0 = {**up.i0, 'rot': (.8, -16, 0), 'head': (1, 6, 0)}
KI = Anim('KatanaIdle2', 1.6, [(0, i0, 'auto'), (.8, {**i0, 'pel': (0, -.12, 0), 'rot': (2.2, -17, 0), 'RA': A(-24, -28, ext=-.12, off=(-.3, -.2, .3), blade=(-8, 60))}, 'auto'), (1.6, i0, 'auto')], prio='Idle', loop=True, joints=up.UP, sword=True)

# ---- walk 16: legs swing straight from the hips and stay parallel (R6 legs touch at the midline), the arms, the bob and the lean carry the life
WD, WX = .22, .53; pts = [(.22, .2, -1.2), (.5, .16, .0), (.8, .16, 1.2)]; wr = gait(WV, WT, WD, pts, WX, 0); wl = gait(WV, WT, WD, pts, -WX, 0)
TW, RO, SW_ = 3., .8, .02
def walk(t, pitch=6.5):
    p = t / WT; q = TAU * p; h = C(2 * (q - TAU * WD / 2)); s = C(q - .25)
    return dict(pel=(SW_ * S(q + .2), -.13 - .08 * h, .02), rot=(pitch + 2 * h, -TW * s, -RO * S(q + .2)), head=(1 - 1.2 * h, .5 * s, .4 * S(q)), hilt=0,
                RF=wr(p), LF=wl(p + .5), RA=swing(2 - 42 * C(q - .5), 7 + 2 * h, ext=-.12, off=(.02, .05 * h, 0)), LA=swing(2 + 42 * C(q - .5), 7 + 2 * h, ext=-.12, off=(.02, .05 * h, 0)))
FS = [(0, 'Footstep'), (.3, 'Footstep')]
WK = Anim('Walk2', WT, prio='Movement', loop=True, fn=walk, speed=WV, marks=FS)
def back(t):                                                # the stride played backwards: weight stays behind, arms closer
    d = walk((-t) % WT, -1); q = TAU * t / WT
    return dict(d, RA=swing(8 + 22 * C(q + .5), 12, ext=-.15), LA=swing(8 - 22 * C(q + .5), 12, ext=-.15))
WB = Anim('WalkBack', WT, prio='Movement', loop=True, fn=back, speed=-WV, marks=FS)
def left(t):                                                # hips open into the step, chest half way, eyes stay on the front
    d = walk(t, 4); q = TAU * t / WT; s = C(q - .25); o = turn(d, 90)
    return dict(o, rot=(o['rot'][0], 86 - 3 * s, o['rot'][2]), head=(1, 14 + 1 * s, 0), RA=swing(16 - 26 * C(q - .5), 10, ext=-.15), LA=swing(2 + 26 * C(q - .5), 12, ext=-.15))
WL = Anim('WalkLeft', WT, prio='Movement', loop=True, fn=left, marks=FS)
WR_ = Anim('WalkRight', WT, prio='Movement', loop=True, fn=lambda t: flip(left((t + WT / 2) % WT)), marks=FS)

# sidestep 2026-12-24 (owner: shift lock is always directional lock): chest and eyes stay on the front, the lead foot reaches and the other closes, never crossing
SST = .44
def side(t):
    q = TAU * t / SST; c, s = C(q), S(q); up_ = lambda v: .3 * max(0., v) ** 1.2
    return dict(pel=(-.05 * s, -.2 - .13 * c, .02), rot=(4 - 1.2 * c, 9 - 3 * s, 3.5 + 1.5 * s), head=(1, 1, 0), hilt=0,
                LF=(-1. - .42 * c, up_(-s), .1, 6), RF=(.95 + .38 * c, up_(s), -.1, 6),
                LA=swing(12 + 9 * s, 10 + 4 * c, ext=-.15), RA=swing(10 - 9 * s, 8 + 4 * c, ext=-.15))
SL = Anim('SideLeft', SST, prio='Movement', loop=True, fn=side, marks=[(0, 'Footstep'), (.22, 'Footstep')])
SR_ = Anim('SideRight', SST, prio='Movement', loop=True, fn=lambda t: flip(side(t)), marks=[(0, 'Footstep'), (.22, 'Footstep')])
# ---- sprint 32: still the shinobi run, but the hips drive it and the arms trail with drag
ST, SV, SD = .4, 32, .235
P_ = [(.2, .42, -1.6), (.52, .2, -.1), (.8, .34, 1.45)]; sr = gait(SV, ST, SD, P_, .53, 0, 0); sl = gait(SV, ST, SD, P_, -.53, 0, 0)
def sprint(t):
    p = t / ST; q = TAU * p; h = C(2 * (q - TAU * SD / 2)); s = C(q - .2); l = C(q - 1.1); f2 = S(2 * q + 1.2)
    return dict(pel=(.02 * S(q), -.2 - .13 * h, 0), rot=(30 + 3 * h, -3 * s, -.8 * S(q)), head=(1 + 1.5 * h, 1.2 * s, 1 * S(q)), hilt=0, RF=sr(p), LF=sl(p + .5),
                RA=swing(-58 + 6 * f2 + 4 * l, 13 + 4 * f2, ext=.12, off=(-.02, .03 * f2, -.1)), LA=swing(-58 + 6 * f2 - 4 * l, 13 + 4 * f2, ext=.12, off=(-.02, .03 * f2, -.1)))
SP = Anim('Sprint2', ST, prio='Movement', loop=True, fn=sprint, speed=SV, marks=[(0, 'Footstep'), (.2, 'Footstep')])

# ---- air
JP = act('Jump2', .4, [                                     # one dip, arms whip up and pull the body off the floor, one knee drives, then it opens for the fall
    (0, dict(pel=(0, -.42, .05), rot=(22, -3, 0), head=(-4, 1, 0), hilt=0, RA=swing(-48, 14), LA=swing(-40, 14), LF=(-.54, 0, .85, 0), RF=(.54, 0, -.9, 0))),
    (.08, dict(pel=(0, .12, .1), rot=(1, 2, 0), head=(-12, 0, 0), RA=swing(152, 12, ext=.15), LA=swing(96, 16, ext=.1), LF=F(-12, -.52, .12, .1), RF=F(48, .52, .12, .1)), 'out'),
    (.2, dict(pel=(0, .12, .05), rot=(5, 3, .5), head=(-4, 0, 0), RA=swing(128, 26, ext=.12), LA=swing(66, 34, ext=.1), LF=F(-30, -.52, .12, .05), RF=F(44, .52, .12, .05)), 'io'),
    (.4, dict(pel=(0, .08, .03), rot=(7, 3, 0), head=(8, 0, 0), RA=swing(58, 58, ext=.1), LA=swing(38, 56, ext=.1), LF=F(-24, -.54, .08, .03), RF=F(24, .54, .08, .03)), 'io')], prio='Movement', marks=[(.02, 'Launch')], lift=False)
def fall(t):                                                # arms ride the air and correct the balance, legs search for the floor, eyes on the landing
    q = TAU * t / 1.2; a = S(q); b = S(2 * q + .7); f = S(5 * q)
    return dict(pel=(.03 * a, .1, .03), rot=(7 + 2 * b, 2 - 3 * a, 1.5 * a), head=(17 - b, 1.5 * a, -1.5 * a), hilt=0,
                RA=swing(50 + 10 * a, 62 + 9 * b + 1.5 * f, ext=.1, off=(0, .05 * b, 0)), LA=swing(44 - 10 * a, 62 - 8 * b - 1.5 * f, ext=.1, off=(0, -.05 * b, 0)),
                LF=F(-20 + 13 * a, -.54, .1, .03), RF=F(18 - 13 * a, .54, .1, .03))
FA = Anim('Fall2', 1.2, prio='Movement', loop=True, fn=fall, lift=False)
LD = act('Land2', .45, [                                    # hips drop first, chest and arms arrive after them, then it pushes back up to standing
    (0, dict(pel=(0, -.2, .03), rot=(8, 2, 0), head=(12, 0, 0), hilt=0, RA=swing(52, 50, ext=.05), LA=swing(42, 50, ext=.05), LF=(-.56, 0, .95, 0), RF=(.56, 0, -.95, 0))),
    (.06, dict(pel=(0, -.5, .05), rot=(21, 0, 0), head=(10, 0, 0), RA=swing(30, 44), LA=swing(26, 46)), 'out'), (.14, dict(pel=(0, -.54, .05), rot=(31, -2, 0), head=(4, 0, 0), RA=swing(14, 20), LA=swing(34, 16)), 'io'),
    (.3, dict(pel=(0, -.32, .02), rot=(8, -3, 0), head=(0, 2, 0), RA=swing(-6, 12), LA=swing(12, 12)), 'io'), (.45, idle(0), 'io')], prio='Movement', marks=[(0, 'Footstep')])

# ---- seat (benches, carts): the game used the stock Roblox pose
def seat(t):
    q = TAU * t / 6; b = S(2 * q); lk = 24 * pulse(t, 2.6, 3.0, 4.2, 4.8)
    return dict(pel=(.02 * S(q), 0, 0), rot=(1 - 1.4 * b, -3 + .2 * lk, 1.2 * S(q)), head=(2 + b, lk, 0), hilt=0, LF=(-.55, 1.93, 1.85, 8), RF=(.55, 1.93, 1.85, 8), RA=swing(38 + 1.5 * b, 4, off=(0, .03 * b, 0)), LA=swing(34 + 1.5 * b, 4, off=(0, .03 * b, 0)))
SE = Anim('SeatSit', 6., loop=True, fn=seat, lift=False)

# ---- water and wall: the clips from move2 with the legs kept apart
import move2 as m2
def swim(t): d = m2.swim(t); r, l = d['RF'], d['LF']; return dict(d, RF=(.53, *r[1:3], 0), LF=(-.53, *l[1:3], 0))
def tread(t): d = m2.tread(t); r, l = d['RF'], d['LF']; return dict(d, rot=(5, .3 * d['rot'][1], 0), RF=F(5 + 24 * C(TAU * t), .54, d['pel'][1], 0, .1), LF=F(5 - 24 * C(TAU * t), -.54, d['pel'][1], 0, .1))
def climb(t): d = m2.climb(t); r, l = d['RF'], d['LF']; g = d['pel'][0] / .12; return dict(d, pel=(.06 * g, *d['pel'][1:]), rot=(6, 4 * g, 1.5 * g), RF=F(38 - 16 * g, .53, d['pel'][1], .28, .28 - .24 * g), LF=F(38 + 16 * g, -.53, d['pel'][1], .28, .28 + .24 * g))
def crawl(t):                                               # real water: the engine already lays the root flat, so the body stays straight here and only rolls about its long axis
    d = m2.swim(t); q = TAU * t; k, r = S(3 * q), S(q); f = lambda z, x: F(-5 + z, x, .06, 0)
    return dict(d, pel=(0, .06 + .04 * S(2 * q), 0), rot=(5, 14 * r, 0), head=(-34, 5 * r, 0), RF=f(13 * k, .53), LF=f(-13 * k, -.53))
WW = Anim('SwimWater', 1.0, prio='Movement', loop=True, fn=crawl)
SW = Anim('Swim2', 1.0, prio='Movement', loop=True, fn=swim); SI = Anim('SwimIdle2', 2.0, prio='Movement', loop=True, fn=tread); CB = Anim('Climb2', .8, prio='Movement', loop=True, fn=climb, marks=[(.2, 'Footstep'), (.6, 'Footstep')])

ANIMS = [WW, SW, SI, CB, ID, CI, KI, WK, WB, WL, WR_, SL, SR_, SP, JP, FA, LD, SE]
