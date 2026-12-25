"""Shared jutsu releases. Each one freezes in a strong shape from Release on, so the effect has something to come out of."""
from common import *

RT = act('ReleaseThrow', .7, [                              # one palm drives forward, the other arm pulled back as a counterweight
    (0, GUARD), (.10, dict(pel=(.05, -.6, -.4), rot=(0, -78, 6), head=(4, 4, 0), RA=A(10, -10, ext=-.2, off=(.1, .1, -.3), sp='t'), LA=A(-6, 14, ext=.2, off=(-.1, .1, .3)), LF=(-.55, .2, 1.2, 5), RF=(.8, 0, -1.2, 50)), 'out'),
    (.15, dict(pel=(-.05, -.8, .85), rot=(20, 46, -4), head=(-2, 0, 0), RA=A(-8, 6, ext=.45, off=(-.1, .1, .4)), LA=A(130, -16, ext=.15, off=(.1, 0, -.1)), LF=(-.6, 0, 2.2, 6), RF=(.8, 0, -1.3, 15)), 'in'),
    (.20, dict(pel=(-.05, -.86, .95), rot=(23, 54, -5), RA=A(-8, 9, ext=.52, off=(-.1, .1, .45))), 'out'), (.44, dict(pel=(-.05, -.84, .92), rot=(22, 52, -5)), 'io'), (.7, GUARD)], marks=[(.15, 'Release'), (.44, 'ComboEnd')])
RR = act('ReleaseRaise', .9, [                              # scoops from the floor and hauls it up; ends chest open, both arms high
    (0, GUARD), (.15, dict(pel=(0, -1.0, .05), rot=(48, 0, 0), head=(22, 0, 0), RA=A(24, -58, ext=.15, off=(0, 0, .3)), LA=A(24, -58, ext=.15, off=(0, 0, .3)), LF=(-.9, 0, 1.05, 14), RF=(.95, 0, -1.0, 30)), 'out'), (.2, {}, 'io'),
    (.25, dict(pel=(0, -.5, .1), rot=(-8, 0, 0), head=(-12, 0, 0), RA=A(36, 50, ext=.35, off=(0, .25, .1)), LA=A(36, 50, ext=.35, off=(0, .25, .1))), 'in'),
    (.31, dict(pel=(0, -.42, .02), rot=(-15, 0, 0), head=(-16, 0, 0), RA=A(48, 60, ext=.45, off=(0, .3, .05)), LA=A(48, 60, ext=.45, off=(0, .3, .05))), 'out'), (.6, dict(rot=(-13, 0, 0)), 'io'), (.9, GUARD)], marks=[(.25, 'Release'), (.60, 'ComboEnd')])
RP = act('ReleasePush', .8, [                               # crossed in front of the chest, then thrown wide: a wall of force on every side
    (0, GUARD), (.13, dict(pel=(0, -.85, -.2), rot=(30, 0, 0), head=(14, 0, 0), RA=A(-46, 8, ext=0, off=(-.05, -.1, .5)), LA=A(-46, 2, ext=0, off=(-.05, -.3, 1.2)), LF=(-.8, 0, .95, 12), RF=(.9, 0, -.95, 30)), 'out'), (.16, {}, 'io'),
    (.20, dict(pel=(0, -.75, .3), rot=(6, 0, 0), head=(-6, 0, 0), RA=A(58, 4, ext=.4, off=(.05, .1, .15)), LA=A(58, 4, ext=.4, off=(.05, .1, .15)), LF=(-.95, 0, 1.2, 14), RF=(1.0, 0, -1.05, 30)), 'in'),
    (.26, dict(pel=(0, -.8, .35), rot=(2, 0, 0), RA=A(68, 6, ext=.5, off=(.05, .1, .1)), LA=A(68, 6, ext=.5, off=(.05, .1, .1))), 'out'), (.52, {}, 'io'), (.8, GUARD)], marks=[(.20, 'Release'), (.52, 'ComboEnd')])
cR = lambda e: A(30, -44 + e, ext=.1, off=(.05, 0, .1)); cL = cR
CHG = dict(pel=(0, -.8, 0), rot=(16, 0, 0), head=(2, 0, 0), hilt=0, RA=cR(0), LA=cL(0), LF=(-1.0, 0, .55, 18), RF=(1.0, 0, -.55, 28))
CG = loop('ChargeHold', .8, [(0, CHG), (.2, dict(pel=(.02, -.82, .01), RA=cR(2.5), LA=cL(-1.5))), (.4, dict(pel=(0, -.86, 0), rot=(18, 0, 0), RA=cR(-1), LA=cL(2.5))), (.6, dict(pel=(-.02, -.82, 0), rot=(17, 0, 0), RA=cR(2), LA=cL(0)))])

ANIMS = [RT, RR, RP, CG]
