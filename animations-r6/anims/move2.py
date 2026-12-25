"""Rest of the movement set. Airborne, swimming and climbing clips move around the HumanoidRootPart, so they do not touch the floor."""
from common import *
S, C = np.sin, np.cos; TAU = 2 * np.pi
from move import pulse, sprint, SV

# off one leg, chest drives up, arms thrown down and back like the sprint
JP = act('Jump', .4, [
    (0, dict(pel=(0, -.75, .1), rot=(30, -12, 0), head=(-6, 4, 0), hilt=0, RA=A(150, -40, ext=.05), LA=A(150, -40, ext=.05), LF=(-.55, 0, .85, 5), RF=(.6, 0, -.7, 20))),
    (.07, dict(pel=(0, .1, .2), rot=(8, 4, 0), head=(-14, 0, 0), RA=A(60, 20, ext=.2), LA=A(30, 34, ext=.25), LF=(-.45, .1, -.3, 0), RF=(.45, .75, .9, 0)), 'out'),
    (.2, dict(pel=(0, .15, .1), rot=(14, 10, 0), RA=A(120, -14, ext=.15), LA=A(110, -4, ext=.15), LF=(-.45, .2, -.95, 0), RF=(.45, 1.0, .9, 0)), 'io'),
    (.4, dict(pel=(0, .1, .05), rot=(18, 8, 0), head=(-4, 0, 0), RA=A(118, -6, ext=.12), LA=A(110, 2, ext=.12), LF=(-.5, .45, -.9, 0), RF=(.5, .9, .6, 0)))], prio='Movement', marks=[(.02, 'Launch')], lift=False)
FA = loop('Fall', .8, [                                     # arms up and out for balance, eyes on the landing
    (0, dict(pel=(0, .1, .05), rot=(20, 6, 0), head=(20, 0, 0), hilt=0, RA=A(105, 16, ext=.12), LA=A(100, 24, ext=.12), LF=(-.55, .5, -.7, 4), RF=(.55, .85, .5, 4))),
    (.2, dict(RA=A(112, 24, ext=.12), LA=A(106, 14, ext=.12), LF=(-.57, .56, -.6, 4), RF=(.55, .8, .42, 4), rot=(21, 5, 1))), (.5, dict(RA=A(104, 14, ext=.12), LA=A(98, 26, ext=.12), LF=(-.55, .46, -.74, 4), RF=(.56, .88, .54, 4), rot=(19, 7, -1)))], prio='Movement', lift=False)
LD = act('Land', .35, [                                     # sinks deep at once, one hand down, slow rise: weight, not bounce
    (0, dict(pel=(0, -.3, .05), rot=(20, 4, 0), head=(16, 0, 0), hilt=0, RA=A(100, 0, ext=.1), LA=A(90, 6, ext=.1), LF=(-.7, 0, .75, 10), RF=(.75, 0, -.75, 25))), (.05, dict(pel=(0, -.95, .1), rot=(44, -6, 0), head=(4, 0, 0), RA=A(80, -30, ext=.05), LA=A(10, -62, ext=.2, off=(0, 0, .3))), 'out'),
    (.13, dict(pel=(0, -1.0, .1), rot=(46, -8, 0)), 'io'), (.35, dict(pel=(.03, -.2, .02), rot=(10, -10, 0), head=(4, 4, 0), RA=swing(-4, 12), LA=swing(8, 10), LF=(-.64, 0, .5, 10), RF=(.62, 0, -.4, 25)), 'io')], prio='Movement', marks=[(0, 'Footstep')])
TJ = act('TreeJump', .6, [                                  # gathers on the bark for a beat, then fires off flat as an arrow
    (0, dict(pel=(0, -.8, -.3), rot=(34, -14, 0), head=(-10, 0, 0), hilt=0, RA=A(30, -58, ext=.1), LA=A(6, -60, ext=.15), LF=(-.65, 0, .9, 8), RF=(.7, 0, -.8, 25))), (.07, dict(pel=(0, -.92, -.3), rot=(42, -10, 0)), 'out'),
    (.12, dict(pel=(0, .2, .4), rot=(58, 0, 0), head=(-6, 0, 0), RA=A(172, -8, ext=.3), LA=A(172, -8, ext=.3), LF=(-.4, .5, -1.6, 0), RF=(.4, .35, -1.7, 0)), 'lin'),
    (.32, dict(pel=(0, .22, .4), rot=(62, 0, 5), RA=A(170, 2, ext=.32), LA=A(170, 2, ext=.32), LF=(-.4, .75, -1.7, 0), RF=(.4, .6, -1.9, 0)), 'io'),
    (.6, dict(pel=(0, .1, .05), rot=(24, 6, 0), head=(14, 0, 0), RA=A(105, 16, ext=.12), LA=A(100, 24, ext=.12), LF=(-.55, .5, -.6, 4), RF=(.55, .95, .6, 4)), 'io')], marks=[(.10, 'Launch')], lift=False)
def wall(t):                                                # the sprint, chest closer to the wall, one hand reading the surface
    d = sprint(t); q = TAU * t / .4; d['rot'] = (d['rot'][0] - 20, d['rot'][1] * 1.4, d['rot'][2]); d['pel'] = (d['pel'][0], d['pel'][1] + .1, -.05); d['LA'] = swing(38 + 14 * S(q), 16, ext=.1); return d
WR = Anim('WallRun', .4, prio='Movement', loop=True, fn=wall, speed=SV, marks=[(0, 'Footstep'), (.2, 'Footstep')])

def swim(t):                                                # crawl: body flat, long reach, roll with every stroke
    q = TAU * t; k = S(3 * q); s = S(q)
    def st(p):                                              # stroke angle: 0 = reaching forward; pulls down under the body, recovers over the water
        p %= 1; a = 178 - 200 * (p / .6) if p < .6 else -22 - 160 * ((p - .6) / .4); return a
    f = lambda p: swing(st(p), 14 + (22 if p % 1 > .6 else 0) * S(np.pi * min(1, max(0, (p % 1 - .6) / .4))), ext=.2)
    return dict(pel=(0, .75 + .06 * S(2 * q), -.8), rot=(80, 0, 16 * s), head=(38, 0, 6 * s), hilt=0, RA=f(t), LA=f(t + .5), RF=(.42, 1.35 + .34 * k, -2.8, 0), LF=(-.42, 1.35 - .34 * k, -2.8, 0))
SW = Anim('Swim', 1.0, prio='Movement', loop=True, fn=swim)
def tread(t):
    q = TAU * t / 2; k = S(2 * q)
    return dict(pel=(0, .08 * S(q), 0), rot=(12, 4 * S(q), 0), head=(-2, 0, 0), hilt=0, RA=A(48 + 26 * k, -14 + 6 * C(2 * q), roll=30, ext=.1), LA=A(48 + 26 * k, -14 + 6 * C(2 * q), roll=-30, ext=.1), RF=(.6 + .1 * k, .35 + .25 * S(2 * q), .3 * C(2 * q), 8), LF=(-.6 - .1 * k, .35 - .25 * S(2 * q), -.3 * C(2 * q), 8))
SI = Anim('SwimIdle', 2.0, prio='Movement', loop=True, fn=tread)

def climb(t):                                               # opposite hand and foot; each hold is a short pull, so the body rises in two heaves
    q = TAU * t / .8; s = S(q); g = np.tanh(2 * s) / .964; up = S(2 * q - .6)
    return dict(pel=(.12 * g, .06 * up, .28), rot=(6, 14 * g, 5 * g), head=(-24, 0, -3 * g), hilt=0, RA=A(4, 52 + 24 * g, ext=.12 * g, off=(-.05, .12 * g, .15)), LA=A(4, 52 - 24 * g, ext=-.12 * g, off=(-.05, -.12 * g, .15)), RF=(.55, .55 - .45 * g, .75, 10), LF=(-.55, .55 + .45 * g, .75, 10))
CL_ = Anim('Climb', .8, prio='Movement', loop=True, fn=climb, marks=[(.2, 'Footstep'), (.6, 'Footstep')])

SIT = dict(pel=(0, -1.93, -.35), hilt=0, LF=(-.55, .02, 1.75, 12), RF=(.75, .02, 1.65, 18))
def fire(t):                                                # sits heavy, forearms towards the fire, now and then looks up from the flames
    q = TAU * t / 6; b = S(2 * q); lk = pulse(t, 3.0, 3.5, 4.6, 5.3)
    return dict(SIT, rot=(20 - 2.2 * b, -5, 2), head=(24 + 1.2 * b - 20 * lk, 26 * lk, 2), RA=A(-14, -14 + 1.6 * b, ext=.05, off=(-.1, .03 * b, .15)), LA=A(-12, -20 + 1.6 * b, ext=0, off=(-.1, .03 * b, .15)))
CF = Anim('CampfireRest', 6.0, loop=True, fn=fire)
def med(t):                                                 # legs crossed, hands joined in the lap, breath only
    b = S(TAU * t / 5)
    return dict(pel=(0, -1.93, -.1), rot=(1 - 2 * b, 0, 0), head=(9 + 2 * b, 0, 0), hilt=0, RF=(-.75, .02, .95, 0), LF=(.75, .55, 1.0, 0), RA=A(-34, -36 + b, ext=-.05, off=(-.25, .05 * b, .35)), LA=A(-34, -36 + b, ext=-.05, off=(-.25, .05 * b, .35)))
MD = Anim('Meditate', 5.0, loop=True, fn=med)
def carry(t): q = TAU * t / .4; return dict(rot=(41, 0, 0), RA=A(128, -34 + 2 * S(2 * q), ext=.05, off=(.05, 0, -.1), blade=(168, 22 + 2 * S(2 * q)), sp='t'))
KC = Anim('KatanaCarry', .4, prio='Action', loop=True, fn=carry, joints=['Right Shoulder'], sword=True)

ANIMS = [JP, FA, LD, TJ, WR, SW, SI, CL_, CF, MD, KC]
