"""Katana light string. Contact 0.20 s, next hit may start at 0.45 s = ComboEnd.
The blade sticks out of the fist at 90 degrees (stock RightGrip), so a cut is always arm + blade sweeping together."""
from common import *
MK = [(.20, 'Hit'), (.45, 'ComboEnd')]; END = 42 / 60

KI = Anim('KatanaIdle', 1.6, [(t, d, 'auto') for t, d in [
    (0, KGUARD),
    (.8, P(KGUARD, pel=(.03, -.5, .03), rot=(12, -32, 1), head=(3, 6, 0), RA=A(-24, -27, ext=-.12, off=(-.3, -.2, .25), blade=(-8, 61)))),
    (1.6, KGUARD)]], prio='Idle', loop=True, lag=dict(RA=.07, head=.04), sword=True)

# 1 - two-hand cut from the right shoulder down to the left hip
K1 = Anim('Katana1', END, [
    (0, KGUARD),
    (.10, dict(pel=(.08, -.5, -.3), rot=(-4, -64, 8), head=(6, 5, 0), hilt=.6, RA=A(38, 48, off=(-.1, .2, 0), blade=(140, 40)), LA=A(-20, 40, off=(-.2, .1, .3)), LF=(-.55, .28, 1.1, 5), RF=(.75, 0, -.95, 50)), 'out'),
    (.15, dict(pel=(.06, -.52, -.1), rot=(2, -52, 6), RA=A(34, 44, off=(-.1, .2, .1), blade=(120, 46)), LF=(-.52, .2, 1.4, 5)), 'in'),
    (.20, dict(pel=(-.05, -.6, .65), rot=(26, 18, -6), head=(4, 0, 0), hilt=.2, RA=A(12, -8, ext=.25, off=(-.1, 0, .3), blade=(-60, -14)), LA=A(10, -46, ext=-.35, off=(.4, 0, -.1)), LF=(-.45, 0, 2.0, 5), RF=(.72, 0, -.95, 25)), 'in'),
    (.25, dict(pel=(-.1, -.68, .8), rot=(32, 48, -10), RA=A(-16, -46, ext=.25, off=(-.15, 0, .4), blade=(-98, -10)), LA=A(40, -40, ext=-.25, off=(.4, 0, -.25))), 'out'),
    (.34, dict(pel=(-.1, -.66, .76), rot=(30, 52, -9), RA=A(-20, -48, ext=.2, off=(-.15, 0, .4), blade=(-104, -6))), 'io'),
    (.45, dict(pel=(-.05, -.6, .55), rot=(22, 40, -5), RA=A(-28, -40, ext=.05, off=(-.2, 0, .4), blade=(-112, 6)), LA=A(28, -36, ext=-.25, off=(.35, 0, 0)), LF=(-.45, 0, 2.0, 5), RF=(.72, 0, -.95, 25), hilt=0)),
    (.56, dict(rot=(16, 2, 0), RA=A(-34, -36, off=(-.3, -.1, .3), blade=(-20, 40)), LF=(-.5, .2, 1.4, 5), RF=(.7, .06, -.95, 36))), (END, KGUARD)], marks=MK, sword=True)

# 2 - one-hand backhand, flat, opening the body from left to right
K2 = Anim('Katana2', END, [
    (0, K1.state(.45)),
    (.09, dict(pel=(-.15, -.7, .5), rot=(24, 62, -8), head=(5, -4, 0), RA=A(-62, -14, ext=-.05, off=(-.25, .1, .3), blade=(-152, 6)), LA=A(35, -16, ext=-.2, off=(0, 0, .2)), hilt=0, RF=(.65, .2, -.7, 0)), 'out'),
    (.15, dict(pel=(-.1, -.68, .7), rot=(22, 44, -6), RA=A(-56, -8, ext=0, off=(-.25, .1, .3), blade=(-120, 40)), RF=(.6, .25, .2, 0)), 'in'),
    (.20, dict(pel=(.05, -.58, 1.1), rot=(16, -26, 4), head=(2, 2, 0), RA=A(-46, 2, ext=.3, off=(-.05, .1, .4), blade=(42, 6)), LA=A(50, -24, ext=0, off=(.2, 0, -.2)), RF=(.75, 0, 1.0, 25), LF=(-.5, 0, 2.0, -8)), 'in'),
    (.26, dict(pel=(.14, -.62, 1.2), rot=(10, -72, 9), RA=A(72, 12, ext=.35, off=(.05, .1, 0), blade=(152, 14)), LA=A(28, -22, ext=.1, off=(.1, 0, 0))), 'out'),
    (.35, dict(pel=(.14, -.6, 1.15), rot=(10, -76, 8), RA=A(78, 10, ext=.28, off=(.05, .1, 0), blade=(160, 18))), 'io'),
    (.45, dict(pel=(.08, -.56, .9), rot=(12, -62, 5), RA=A(66, 6, ext=.05, off=(0, .1, 0), blade=(140, 40)), LA=A(20, -26, ext=-.1, off=(.1, 0, .1)), hilt=0, RF=(.75, 0, 1.0, 25), LF=(-.5, 0, 2.0, -8))),
    (.56, dict(pel=(.03, -.5, .45), rot=(12, -44, 2), RA=A(8, -14, off=(-.2, 0, .2), blade=(30, 74)), RF=(.75, .25, 0, 35), LF=(-.52, 0, 2.0, 0))), (.62, dict(LF=(-.53, .15, 1.5, 3), RF=(.7, 0, -.95, 42))), (END, KGUARD)], marks=MK, sword=True)

# 3 - hip thrust: arm hangs, the blade points straight ahead, the whole body is the spear
K3 = Anim('Katana3', END, [
    (0, K2.state(.45)), (.045, dict(RA=A(104, -22, ext=0, off=(.1, .1, -.1), blade=(36, 30)))),
    (.09, dict(pel=(.1, -.62, .1), rot=(14, -84, 4), head=(4, 6, 0), RA=A(124, -38, ext=0, off=(.15, .1, -.2), blade=(36, 2)), LA=A(-6, 12, ext=0, off=(-.1, .1, .3)), LF=(-.5, .22, 1.8, 0), RF=(.8, .2, .1, 45)), 'io'),
    (.15, dict(pel=(.08, -.66, .15), rot=(18, -78, 4), RA=A(126, -46, ext=0, off=(.15, .1, -.2), blade=(33, 2)), LF=(-.5, .2, 1.9, 0), RF=(.8, 0, -.7, 48)), 'in'),
    (.20, dict(pel=(-.05, -.74, 1.2), rot=(34, 36, 2), head=(-6, 0, 0), RA=A(0, -64, ext=.15, off=(-.1, .25, .7), blade=(-4, 14)), LA=A(130, -20, ext=.1, off=(.25, 0, -.2)), LF=(-.45, 0, 2.6, 5), RF=(.75, 0, -.7, 5)), 'in'),
    (.25, dict(pel=(-.06, -.8, 1.4), rot=(38, 46, 3), RA=A(0, -60, ext=.2, off=(-.1, .3, .9), blade=(-4, 18)), LA=A(140, -8, ext=.2, off=(.25, 0, -.2))), 'out'),
    (.35, dict(pel=(-.06, -.78, 1.34), rot=(37, 43, 3), RA=A(0, -60, ext=.18, off=(-.1, .3, .85), blade=(-4, 18))), 'io'),
    (.45, dict(pel=(0, -.68, .95), rot=(26, 18, 2), head=(0, 2, 0), RA=A(4, -58, ext=0, off=(-.05, .1, .45), blade=(-4, 24)), LA=A(80, -30, ext=0, off=(.2, 0, 0)), hilt=0, LF=(-.45, 0, 2.6, 5), RF=(.75, 0, -.7, 5))),
    (.55, dict(pel=(0, -.55, .5), LF=(-.5, .25, 1.7, 5), RF=(.75, 0, -.7, 15))), (.61, dict(LF=(-.55, 0, .95, 5), RF=(.72, .12, -.85, 30))), (END, KGUARD)], marks=MK, sword=True, edge=False)

# 4 - rising cut from low right to high left, up on the toes
K4 = Anim('Katana4', END, [
    (0, K3.state(.45)), (.045, dict(LF=(-.52, .18, 2.45, 5))),
    (.09, dict(pel=(.2, -.9, .6), rot=(32, -56, 12), head=(-4, 6, 0), RA=A(105, -40, ext=.05, off=(.1, 0, 0), blade=(165, 14)), LA=A(-8, -6, ext=-.1, off=(-.1, 0, .3)), LF=(-.6, 0, 2.3, 5), RF=(.95, 0, -.9, 45)), 'out'),
    (.15, dict(pel=(.18, -.9, .75), rot=(30, -42, 11), RA=A(80, -46, ext=.1, off=(.1, 0, .1), blade=(120, 20)), RF=(.9, .15, -.8, 25), LF=(-.6, 0, 2.3, 5)), 'in'), (.175, dict(RF=(.8, .2, -.6, 12), LF=(-.55, .2, 2.0, 5)), 'lin'),
    (.20, dict(pel=(0, -.3, 1.05), rot=(2, 30, -6), head=(-8, 0, 0), RA=A(18, 14, ext=.3, off=(-.05, .2, .3), blade=(-52, 40)), LA=A(60, -44, ext=-.1, off=(.35, 0, -.2)), LF=(-.5, 0, 1.75, 5), RF=(.7, 0, -.45, 0)), 'in'),
    (.27, dict(pel=(-.05, .0, 1.05), rot=(-14, 66, -12), head=(-14, 4, 0), RA=A(-46, 60, ext=.35, off=(-.15, .35, .25), blade=(-100, -15)), LA=A(100, -30, ext=.1, off=(.3, 0, -.2)), LF=(-.45, .06, 1.5, 0), RF=(.6, .16, -.2, -10)), 'out'),
    (.35, dict(pel=(-.05, -.05, 1.0), rot=(-12, 64, -11), RA=A(-50, 62, ext=.3, off=(-.15, .3, .25), blade=(-106, -12)), LF=(-.45, .03, 1.5, 0), RF=(.6, .1, -.25, -10)), 'io'),
    (.45, dict(pel=(0, -.4, .75), rot=(6, 40, -4), head=(-2, 0, 0), RA=A(-34, 48, ext=.1, off=(-.2, .2, .25), blade=(-90, 12)), LA=A(40, -30, ext=-.1, off=(.2, 0, .1)), LF=(-.45, 0, 1.4, 5), RF=(.62, 0, -.6, 10), hilt=0)),
    (.56, dict(pel=(0, -.54, .35), rot=(14, 0, 0), RA=A(-22, -4, off=(-.25, 0, .3), blade=(-20, 84)), LF=(-.5, .15, 1.15, 5), RF=(.65, .15, -.8, 28))), (END, KGUARD)], marks=MK, sword=True)

# 5 - finisher: leaps, blade behind the back, and splits downward
K5 = Anim('Katana5', 54 / 60, [
    (0, K4.state(.45)),
    (.07, dict(pel=(0, -.2, .5), rot=(-8, 6, 0), head=(4, 0, 0), hilt=0, RA=A(-10, 88, ext=.1, off=(-.2, .3, .1), blade=(180, 0)), LA=A(-20, 80, off=(-.05, .2, .1)), LF=(-.5, .2, 1.1, 5), RF=(.65, .25, -.6, 20)), 'io'),
    (.14, dict(pel=(0, .55, .75), rot=(-24, 0, 0), head=(14, 0, 0), hilt=0, RA=A(180, 74, ext=.1, off=(-.25, .35, 0), blade=(180, -30)), LA=A(180, 78, off=(-.05, .2, 0)), LF=(-.5, .95, 1.1, 5), RF=(.6, .8, -.7, 10)), 'out'),
    (.17, dict(pel=(0, .4, .95), rot=(4, 0, 0), RA=A(0, 70, ext=.2, off=(-.45, .3, .2), blade=(0, 14)), LF=(-.55, .6, 1.6, 5), RF=(.7, .5, -.7, 20)), 'lin'),
    (.20, dict(pel=(0, -.85, 1.2), rot=(38, 0, 0), head=(-10, 0, 0), hilt=.7, RA=A(-6, 48, ext=.3, off=(-.3, .1, .4), blade=(0, -42)), LA=A(-25, 20, off=(-.3, .1, .4)), LF=(-.65, 0, 2.3, 8), RF=(.8, 0, -.9, 35)), 'lin'),
    (.25, dict(pel=(0, -.92, 1.25), rot=(46, 0, 0), head=(-14, 0, 0), RA=A(-6, 42, ext=.3, off=(-.3, .1, .45), blade=(0, -48))), 'out'),
    (.46, dict(pel=(0, -.9, 1.2), rot=(44, -2, 0), RA=A(-6, 43, ext=.26, off=(-.3, .1, .45), blade=(0, -47)), LF=(-.65, 0, 2.3, 8), RF=(.8, 0, -.9, 35), hilt=.7), 'io'),
    (.64, dict(pel=(0, -.72, .8), rot=(28, -12, 0), head=(0, 4, 0), RA=A(-30, 20, ext=.05, off=(-.3, 0, .35), blade=(40, -36)), LF=(-.62, 0, 2.3, 8), RF=(.8, 0, -.9, 38))),
    (.76, dict(LF=(-.58, .22, 1.6, 6), RF=(.75, 0, -.92, 40), hilt=1)), (54 / 60, KGUARD)], marks=[(.20, 'Hit'), (.60, 'ComboEnd')], sword=True)

ANIMS = [KI, K1, K2, K3, K4, K5]
