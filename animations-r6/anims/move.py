"""Idles and locomotion. Loops are written as functions of the phase, so the seam is exact.
On the ground a foot moves back at exactly `speed`, so there is no sliding at that WalkSpeed (scale with AdjustSpeed(WalkSpeed / speed))."""
from common import *
S, C = np.sin, np.cos; TAU = 2 * np.pi

RELAX = dict(pel=(.06, -.05, 0), rot=(3, -8, 2), head=(3, 4, -1), hilt=0, LA=swing(6, 9, off=(.06, 0, 0)), RA=swing(-4, 11, off=(.06, 0, 0)), LF=(-.62, 0, .32, 8), RF=(.55, 0, -.22, 20))
def pulse(t, a, b, c, d):                                   # 0 -> 1 between a and b, back to 0 between c and d
    f = lambda x: x * x * (3 - 2 * x); return f(np.clip((t - a) / (b - a), 0, 1)) - f(np.clip((t - c) / (d - c), 0, 1))
IDLE_T = 8.
def idle(t):                                                # weight settles on one hip, then the other; two looks around; the hand near the pouch flexes when alert
    q = TAU * t / 8; b = S(TAU * t / 8 * 3); b2 = S(TAU * t / 8 * 3 - .9); w = np.tanh(2.2 * S(q)) / .976      # w: -1 left hip .. +1 right hip
    look = 34 * pulse(t, 1.3, 1.62, 2.7, 3.2) - 30 * pulse(t, 5.2, 5.5, 6.5, 7.1); al = pulse(t, 5.2, 5.6, 6.6, 7.4)
    return dict(pel=(.13 * w, -.07 - .04 * (1 - w * w) - .03 * al, .02), rot=(5 - 2.4 * b + 3 * al, -12 + 3 * w + .16 * look, 3.4 * w), head=(4 + 1.6 * b2 - 5 * al, 4 + look, -2.2 * w),
                LA=swing(8 + 3 * b2 + 12 * al, 11 + 2 * b2 + 1.5 * w, off=(.05, .05 * b, .02)), RA=swing(-7 + 3 * b2 - 10 * al, 14 + 2 * b2 - 1.5 * w + 6 * al, off=(.05, .05 * b, -.03)), LF=(-.66, 0, .5, 12), RF=(.6, 0, -.38, 26))
ID = Anim('Idle', IDLE_T, prio='Idle', loop=True, fn=idle)

GL = lambda e, u: A(-6, 8 + e, roll=-20, ext=-.25, off=(-.25, -.1 + u, .25)); GR = lambda e, u: A(-34, -20 + e, roll=20, ext=-.45, off=(-.1, -.1 + u, .75))
CI = Anim('CombatIdle', 2.0, [                              # rooted: slow breath, weight creeps between the feet, no bounce
    (0, GUARD), (.5, P(pel=(.03, -.47, .1), rot=(15, -40, 1), head=(5, 5, 0), LA=GL(-2, -.03), RA=GR(-2, -.03))),
    (1.05, P(pel=(.05, -.43, .03), rot=(12, -37, 1), head=(3, 8, 0), LA=GL(2, .03), RA=GR(2, .03))), (1.55, P(pel=(.02, -.47, -.09), rot=(13, -40, 0), LA=GL(-1, -.02), RA=GR(-1, -.02))),
    (2.0, GUARD)], prio='Idle', loop=True, lag=dict(LA=.08, RA=.11, head=.05))

# jog at WalkSpeed 16: 0.6 s cycle = 9.6 studs, 27% ground contact per foot
WT, WV, WD = .6, 16, .27
wr = gait(WV, WT, WD, [(.22, .75, -1.25), (.5, .72, .05), (.8, .5, 1.35)], .42, 6); wl = gait(WV, WT, WD, [(.22, .75, -1.25), (.5, .72, .05), (.8, .5, 1.35)], -.42, 6)
def walk(t):
    p = t / WT; q = TAU * p; h = C(2 * (q - TAU * WD / 2)); s = C(q - .25)       # s = +1 when the right leg leads
    return dict(pel=(.09 * S(q + .2), -.2 - .09 * h, .05), rot=(13 + 2.5 * h, -15 * s, -3.5 * S(q + .2)), head=(4 - 1.5 * h, 3 * s, 1.5 * S(q)),
                RF=wr(p), LF=wl(p + .5), RA=swing(-6 - 44 * C(q - .5), 8, ext=-.12, off=(.02, .04 * h, 0)), LA=swing(-6 + 44 * C(q - .5), 8, ext=-.12, off=(.02, .04 * h, 0)))
WK = Anim('Walk', WT, prio='Movement', loop=True, fn=walk, speed=WV, marks=[(0, 'Footstep'), (.3, 'Footstep')])

# ninja sprint at 32: 0.4 s cycle = 12.8 studs, 24% contact, chest low, arms streaming behind
ST, SV, SD = .4, 32, .235
P_ = [(.2, .8, -2.05), (.52, .5, -.25), (.8, .62, 1.5)]; sr = gait(SV, ST, SD, P_, .34, 0, -.1); sl = gait(SV, ST, SD, P_, -.34, 0, -.1)
def sprint(t, sword=False):
    p = t / ST; q = TAU * p; h = C(2 * (q - TAU * SD / 2)); s = C(q - .2); fl = S(2 * q + 1.2); f2 = S(4 * q)
    d = dict(pel=(.06 * S(q), -.3 - .15 * h, -.35), rot=(41 + 2.5 * h, -11 * s, -4 * S(q)), head=(3 + 2 * h, 1.5 * s, 1.5 * S(q)), RF=sr(p), LF=sl(p + .5),
             RA=swing(-60 + 4 * fl, 12 + 3 * S(2 * q), ext=.12, off=(-.02, .02 * f2, -.1)), LA=swing(-60 - 4 * S(2 * q + .5), 12 + 3 * S(2 * q + 1.7), ext=.12, off=(-.02, -.02 * f2, -.1)))
    return d
SP = Anim('Sprint', ST, prio='Movement', loop=True, fn=sprint, speed=SV, marks=[(0, 'Footstep'), (.2, 'Footstep')])

# dash: one-frame dip, body turns into an arrow, skids out in the guard
DF = Anim('DashForward', .5, [
    (0, GUARD),
    (.05, dict(pel=(0, -.78, .1), rot=(30, -22, 0), head=(-4, 4, 0), RA=A(150, -30, ext=0), LA=A(150, -30, ext=0), LF=(-.5, 0, .95, 5), RF=(.7, 0, -.95, 30)), 'out'),
    (.11, dict(pel=(0, -.1, .5), rot=(60, 14, 5), head=(-2, 0, 0), RA=A(172, 8, ext=.3, off=(-.1, 0, -.1)), LA=A(168, 14, ext=.3, off=(-.1, 0, -.1)), LF=(-.45, .95, .75, 0), RF=(.45, .55, -2.0, 0)), 'out'),
    (.26, dict(pel=(0, -.16, .55), rot=(55, 18, 6), RA=A(170, 12, ext=.34, off=(-.1, 0, -.1)), LA=A(166, 18, ext=.34, off=(-.1, 0, -.1)), LF=(-.45, .85, .95, 0), RF=(.45, .5, -1.9, 0)), 'io'),
    (.33, dict(pel=(0, -.78, -.05), rot=(6, -26, 0), head=(6, 4, 0), RA=A(100, -20, ext=0), LA=A(60, -14, ext=0), LF=(-.6, 0, 1.6, 5), RF=(.8, 0, -1.0, 45)), 'in'),
    (.39, dict(pel=(0, -.8, -.12), rot=(8, -34, 0), RA=A(20, -30, ext=-.3, off=(.1, 0, .4)), LA=A(10, -2, ext=-.1), LF=(-.6, 0, 1.6, 5), RF=(.8, 0, -1.0, 45)), 'out'),
    (.45, dict(LF=(-.57, .1, 1.2, 5), RF=(.75, 0, -.97, 43)), 'auto'), (.5, GUARD)], marks=[(.05, 'Launch'), (.33, 'Footstep')])

ANIMS = [ID, CI, WK, SP, DF]
