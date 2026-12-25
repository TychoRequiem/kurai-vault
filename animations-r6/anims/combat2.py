"""Rest of the combat set. act() = a control that is not listed holds its last value, and moving feet lift by themselves."""
from common import *
HANG_R, HANG_L = A(14, -62), A(14, -62)
WIDE = dict(LF=(-.65, 0, 1.1, 8), RF=(.8, 0, -1.15, 38))

KH = act('KatanaHeavy', 1.0, [                              # long two-hand coil over the shoulder, one full-body diagonal cut
    (0, KGUARD), (.14, dict(pel=(.1, -.55, -.4), rot=(2, -72, 8), hilt=.7, RA=A(52, 44, off=(0, .2, -.1), blade=(150, 44)), LA=A(-20, 30, off=(-.2, .1, .3)), RF=(.8, 0, -1.4, 55)), 'out'),
    (.36, dict(pel=(.14, -.78, -.62), rot=(4, -96, 11), RA=A(70, 48, off=(0, .25, -.2), blade=(165, 40)), LF=(-.55, 0, 1.2, 5)), 'io'), (.41, dict(pel=(.05, -.7, .1), rot=(12, -60, 6), LF=(-.5, .25, 2.0, 5)), 'in'),
    (.45, dict(pel=(-.06, -.7, 1.1), rot=(30, 26, -8), head=(-2, 0, 0), hilt=0, RA=A(20, -2, ext=.35, off=(-.05, .05, .35), blade=(-62, -14)), LA=CL, LF=(-.5, 0, 2.6, 8), RF=(.75, 0, -.62, 10)), 'lin'),
    (.51, dict(pel=(-.1, -.8, 1.3), rot=(36, 62, -13), RA=A(-22, -44, ext=.3, off=(-.15, 0, .45), blade=(-102, -8))), 'out'), (.68, dict(pel=(-.1, -.78, 1.24), rot=(35, 60, -12)), 'io'),
    (.82, dict(pel=(0, -.6, .7), rot=(20, 14, -3), RA=A(-28, -32, off=(-.25, -.1, .4), blade=(-50, 40)))), (1.0, KGUARD)], marks=[(.45, 'Hit'), (.70, 'ComboEnd')], sword=True)

KB_ = {**KGUARD, 'pel': (0, -.58, -.15), 'rot': (14, -22, 0), 'head': (6, 4, 0), 'hilt': 0, 'RA': A(4, 4, ext=.05, off=(-.1, 0, .45), blade=(-88, 24)), 'LA': A(-14, 22, ext=.1, off=(-.05, 0, .45)), **WIDE}
KB = loop('KatanaBlock', .8, [(0, KB_), (.4, dict(pel=(0, -.61, -.19), rot=(16, -23, 0)))], sword=True)       # blade barred across the body, off hand braces the flat

PC = act('ParryCounter', .45, [                             # slap aside, open the line, palm stays out
    (0, BLKP := P(pel=(0, -.55, 0), rot=(12, -20, 0))), (.05, dict(pel=(-.05, -.6, .35), rot=(10, 34, -6), head=(2, 0, 0), RA=A(-52, 16, ext=.25, off=(-.1, .1, .4)), LA=CL, LF=(-.55, 0, 1.4, 5)), 'in'),
    (.10, dict(rot=(9, 46, -8), RA=A(-70, 20, ext=.3, off=(-.1, .1, .4))), 'out'), (.24, dict(rot=(10, 42, -7)), 'io'), (.45, GUARD)], prio='Action2', marks=[(.05, 'Hit')])
KPC = act('KatanaParryCounter', .45, [
    (0, KB_), (.05, dict(pel=(.05, -.6, .4), rot=(8, 24, -6), head=(2, 0, 0), RA=A(-34, 34, ext=.25, off=(-.1, .15, .4), blade=(52, 20)), LA=A(60, -30), LF=(-.55, 0, 1.4, 5)), 'in'),
    (.10, dict(rot=(4, -8, 6), RA=A(34, 40, ext=.3, off=(0, .2, .3), blade=(110, 24))), 'out'), (.24, dict(rot=(5, -10, 6)), 'io'), (.45, KGUARD)], prio='Action2', marks=[(.05, 'Hit')], sword=True)

RC = act('Recoil', .9, [                                    # weapon arm thrown off line, stumbles, chest open for the counter
    (0, P()), (.06, dict(pel=(.1, -.35, -.4), rot=(-16, -58, 14), head=(-6, -18, 8), RA=A(95, 42, ext=.25, off=(.1, .1, 0)), LA=A(40, -20, ext=.1), RF=(.95, 0, -1.5, 55)), 'out'),
    (.2, dict(pel=(.14, -.6, -.7), rot=(-12, -66, 17), RA=A(115, 20, ext=.2, off=(.1, .1, 0))), 'out'), (.45, dict(pel=(.08, -.8, -.6), rot=(20, -44, 8), head=(20, -4, 4), RA=A(60, -50, ext=.1), LA=A(20, -48, ext=.05))),
    (.66, dict(pel=(.05, -.72, -.5), rot=(22, -40, 6), head=(12, 4, 2))), (.9, GUARD)])

PU = act('Push', .8, [                                      # both palms from the hips
    (0, GUARD), (.09, dict(pel=(0, -.6, -.3), rot=(4, -14, 0), RA=A(12, -14, ext=-.4, off=(-.1, 0, -.1)), LA=A(12, -14, ext=-.4, off=(-.1, 0, -.1)), LF=(-.6, .2, 1.2, 5)), 'out'),
    (.15, dict(pel=(0, -.68, .85), rot=(28, 0, 0), head=(-4, 0, 0), RA=A(-10, 12, ext=.4, off=(-.25, .1, .4)), LA=A(-10, 12, ext=.4, off=(-.25, .1, .4)), LF=(-.6, 0, 2.1, 5), RF=(.75, 0, -1.0, 25)), 'in'),
    (.21, dict(pel=(0, -.72, 1.0), rot=(32, 0, 0), RA=A(-10, 14, ext=.5, off=(-.25, .1, .45)), LA=A(-10, 14, ext=.5, off=(-.25, .1, .45))), 'out'), (.42, dict(pel=(0, -.7, .95), rot=(31, 0, 0)), 'io'),
    (.6, dict(pel=(0, -.55, .5), rot=(18, -20, 0), RA=A(-24, -10, roll=20, ext=-.3, off=(-.1, 0, .5)), LA=A(-8, 6, roll=-20, ext=-.1, off=(-.2, 0, .3)))), (.8, GUARD)], marks=[(.15, 'Hit'), (.40, 'ComboEnd')])

GB = act('GuardBreak', 1.2, [                               # arms blown apart, reels two steps, drops to a knee and pushes back up
    (0, P(pel=(0, -.6, -.18), rot=(16, -12, 0))), (.05, dict(pel=(0, -.3, -.4), rot=(-22, -4, 0), head=(-28, 0, 0), RA=A(78, 48, ext=.3, off=(.15, .15, 0)), LA=A(78, 48, ext=.3, off=(.15, .15, 0)), RF=(.8, 0, -1.5, 35)), 'out'),
    (.18, dict(pel=(.08, -.5, -.85), rot=(-26, 8, 6), head=(-20, 6, 4), RA=A(100, 24, ext=.2), LA=A(95, 30, ext=.2), LF=(-.7, 0, .2, 10)), 'out'), (.34, dict(pel=(.05, -.7, -1.1), rot=(6, -4, 4), head=(18, 0, 4), RA=A(40, -40), LA=A(44, -36), RF=(.85, 0, -2.0, 40))),
    (.52, dict(pel=(0, -1.0, -.75), rot=(40, -10, 0), head=(38, 0, 0), RA=A(8, -72, ext=.1), LA=A(0, -52, ext=-.1, off=(-.1, 0, .3)))), (.82, dict(pel=(0, -.97, -.72), rot=(36, -12, 0), head=(26, 0, 0)), 'io'),
    (1.0, dict(pel=(0, -.65, -.3), rot=(22, -28, 0), head=(6, 4, 0), RA=A(-20, -36, ext=-.3, off=(-.1, 0, .5)), LA=A(4, -10, ext=-.2, off=(-.2, 0, .3)))), (1.2, GUARD)])

DB = act('DashBack', .5, [
    (0, GUARD), (.05, dict(pel=(0, -.8, .2), rot=(26, -20, 0)), 'out'), (.12, dict(pel=(0, -.25, -.4), rot=(30, -10, 0), head=(-6, 0, 0), RA=A(40, 4, ext=.25), LA=A(20, 10, ext=.3), LF=(-.5, .35, 1.5, 0), RF=(.6, .5, -.3, 10)), 'out'),
    (.26, dict(pel=(0, -.28, -.45), rot=(34, -8, 0), LF=(-.5, .3, 1.6, 0), RF=(.6, .45, -.5, 10)), 'io'), (.33, dict(pel=(0, -.92, .1), rot=(38, -20, 0), head=(-12, 4, 0), RA=A(120, 6, ext=.1), LA=A(6, -62, ext=.2, off=(0, 0, .3)), LF=(-.75, 0, 1.3, 12), RF=(.95, 0, -1.3, 45)), 'in'),
    (.41, dict(pel=(0, -.88, .05), rot=(34, -24, 0)), 'out'), (.5, GUARD)], marks=[(.05, 'Launch'), (.33, 'Footstep')])
_side = [(.05, dict(pel=(.25, -.75, 0), rot=(18, -20, 16), RA=A(30, -30), LA=A(30, -20)), 'out'),       # to the left
    (.12, dict(pel=(-.35, -.3, .05), rot=(16, -6, -34), head=(0, 0, -8), RA=A(80, 26, ext=.3), LA=A(50, -40, ext=.1), LF=(-1.3, .3, .3, 20), RF=(1.2, .45, -.3, 10)), 'out'),
    (.26, dict(pel=(-.4, -.34, .05), rot=(17, -4, -37), LF=(-1.4, .22, .35, 20), RF=(1.15, .5, -.3, 10)), 'io'), (.33, dict(pel=(-.2, -.9, 0), rot=(26, -20, 14), head=(0, 4, 4), RA=A(60, -10, ext=.1), LA=A(30, -56, ext=.15), LF=(-1.45, 0, .5, 20), RF=(.9, 0, -.6, 30)), 'in'),
    (.41, dict(pel=(-.1, -.85, 0), rot=(24, -26, 9)), 'out')]
DL = act('DashLeft', .5, [(0, GUARD), *_side, (.5, GUARD)], marks=[(.05, 'Launch'), (.33, 'Footstep')])
DR = act('DashRight', .5, [(0, GUARD), *flips(_side), (.5, GUARD)], marks=[(.05, 'Launch'), (.33, 'Footstep')])

SU = act('Substitution', .5, [                              # half seal snaps shut (vanish), reappears low and watching
    (0, P()), (.06, dict(pel=(0, -.55, -.1), rot=(20, -6, 0), head=(14, 0, 0), RA=A(-30, 48, ext=-.1, off=(-.35, 0, .55)), LA=A(-40, 0, ext=-.1, off=(-.3, -.1, .6))), 'out'), (.10, dict(pel=(0, -.62, -.1)), 'io'),
    (.13, dict(pel=(0, -1.0, 0), rot=(46, -26, 0), head=(-14, 6, 0), RA=A(140, 10, ext=.15), LA=A(6, -66, ext=.25, off=(-.1, 0, .3)), LF=(-.95, 0, 1.3, 14), RF=(1.0, 0, -1.3, 45)), 'lin'), (.32, dict(pel=(0, -.96, 0), rot=(43, -27, 0)), 'io'), (.5, GUARD)], prio='Action2', marks=[(.10, 'Release')])

TH = act('Throw', .55, [                                    # whip from behind the ear, arm stays on the line of flight
    (0, GUARD), (.08, dict(pel=(.06, -.5, -.3), rot=(-4, -66, 6), RA=A(75, 46, ext=-.1, off=(.05, .1, -.2)), LA=A(-4, 10, ext=.15, off=(-.1, .1, .3)), LF=(-.55, .2, 1.1, 5)), 'out'), (.12, dict(rot=(0, -52, 5)), 'io'),
    (.15, dict(pel=(0, -.58, .6), rot=(24, 44, -4), RA=A(-6, 10, ext=.35, off=(-.1, .1, .3)), LA=CL, LF=(-.5, 0, 1.8, 5), RF=(.72, 0, -.9, 5)), 'in'), (.2, dict(pel=(0, -.62, .7), rot=(30, 58, -6), RA=A(-14, -8, ext=.35, off=(-.1, .05, .35))), 'out'), (.32, {}), (.55, GUARD)], marks=[(.15, 'Release'), (.32, 'ComboEnd')])

HR2 = act('HitReact2', .6, [                                # hook to the jaw: whole body follows the head to the right
    (0, GUARD), (.05, dict(pel=(.2, -.45, -.25), rot=(2, -70, 20), head=(0, -78, 16), LA=A(-30, 14, ext=.1), RA=A(80, -10, ext=.1)), 'out'),
    (.12, dict(pel=(.42, -.6, -.35), rot=(14, -88, 26), head=(10, -92, 22), LA=A(-50, -4, ext=.15), RA=A(110, 8, ext=.15), RF=(1.4, 0, -1.0, 50)), 'out'), (.28, dict(pel=(.3, -.72, -.3), rot=(22, -62, 12), head=(24, -40, 8), LA=A(-10, -40), RA=A(30, -48))), (.42, dict(pel=(.2, -.65, -.2), rot=(20, -48, 5), head=(14, -6, 2))), (.6, GUARD)], marks=[(.05, 'Hit')])
HR3 = act('HitReact3', .6, [                                # body shot: folds over the fist, feet dragged back
    (0, GUARD), (.05, dict(pel=(0, -.5, -.6), rot=(34, -20, 0), head=(4, 0, 0), RA=A(10, 0, ext=.2), LA=A(10, 6, ext=.2)), 'out'), (.13, dict(pel=(0, -.68, -.95), rot=(50, -14, 2), head=(34, 0, 0), RA=A(4, -20, ext=.25), LA=A(4, -14, ext=.25), RF=(.8, 0, -1.7, 40), LF=(-.6, 0, .5, 8)), 'out'),
    (.3, dict(pel=(0, -.78, -.7), rot=(40, -20, 2), head=(38, 0, 0), RA=A(-36, -44, ext=-.3, off=(-.1, -.2, .6)), LA=A(-46, -40, ext=-.2, off=(-.1, -.2, .6)))), (.42, dict(pel=(0, -.7, -.45), rot=(28, -28, 0), head=(14, 2, 0))), (.6, GUARD)], marks=[(.05, 'Hit')])
HH = act('HitHeavy', .75, [                                 # launched back, limbs trail, skids on one hand
    (0, P()), (.05, dict(pel=(0, -.15, -.5), rot=(-30, -10, 4), head=(-40, 0, 0), RA=A(24, 14, ext=.3), LA=A(16, 22, ext=.3), LF=(-.5, .4, 1.3, 0), RF=(.6, .25, .6, 0)), 'out'), (.18, dict(pel=(0, -.1, -.9), rot=(-44, -6, 8), head=(-20, 0, 0), RA=A(30, 40, ext=.35), LA=A(24, 46, ext=.35), LF=(-.5, 1.1, 1.0, 0), RF=(.6, .8, .7, 0)), 'out'),
    (.34, dict(pel=(0, -.95, -.6), rot=(42, -30, 0), head=(-6, 4, 0), RA=A(70, -10, ext=.1), LA=A(8, -66, ext=.3, off=(0, 0, .3)), LF=(-.8, 0, 1.0, 10), RF=(1.0, 0, -1.9, 45)), 'in'), (.5, dict(pel=(0, -.92, -.45), rot=(38, -32, 0)), 'out'), (.75, GUARD)], marks=[(.05, 'Hit'), (.34, 'Footstep')])

FJ = ['RootJoint', 'Neck', 'Right Shoulder', 'Left Shoulder']
def flinch(n, d): b = BL0; return act(n, .2, [(0, b), (.04, {**b, **d}, 'out'), (.2, b)], prio='Action2', marks=[(.02, 'Hit')])
from guard_cast import BLK as BL0, BRA, BLA
BF1 = flinch('BlockFlinch1', dict(pel=(0, -.68, -.5), rot=(4, -4, 5), head=(16, 0, 4), RA=A(14, 72, roll=-20, ext=-.3, off=(-.05, -.05, .35)), LA=A(-58, 12, ext=0, off=(-.05, -.1, .5))))
BF2 = flinch('BlockFlinch2', dict(pel=(-.05, -.7, -.48), rot=(8, -28, -7), head=(16, 6, -5), RA=A(-14, 54, roll=-20, ext=-.3, off=(-.1, -.1, .4)), LA=A(-40, 14, ext=0, off=(0, -.1, .45))))

# --- down and out
DOWN = dict(pel=(0, -1.48, .55), rot=(-84, 6, 0), head=(-78, 24, 0), hilt=0, RA=A(112, -4, ext=.05), LA=A(60, -4, ext=.05), LF=(-.75, .02, 2.4, 20), RF=(.6, 0, 2.5, 20))
KD = loop('Knocked', 2.4, [(0, DOWN), (.9, dict(pel=(0, -1.45, .55), rot=(-81, 6, 0), head=(-72, 18, 0))), (1.4, dict(rot=(-82, 6, 0), head=(-74, 14, 0)))], lift=False)
KF = act('KnockedFall', .65, [
    (0, P()), (.12, dict(pel=(0, -.7, -.3), rot=(14, -20, 6), head=(30, -10, 6), RA=A(20, -58), LA=A(20, -54), RF=(.8, 0, -.7, 30)), 'out'), (.24, dict(pel=(0, -.95, -.35), rot=(-14, -8, 2), head=(-4, 0, 0), RA=A(60, -20), LA=A(50, -14)), 'in'),
    (.31, dict(LF=(-.7, .5, 1.6, 15), RF=(.65, .55, 1.4, 15)), 'auto'), (.38, dict(pel=(0, -1.46, .4), rot=(-80, 4, 0), head=(-62, 0, 0), RA=A(100, 22, ext=.05), LA=A(66, 26, ext=.05), LF=(-.7, .35, 2.2, 15), RF=(.6, .3, 2.3, 15)), 'in'), (.46, dict(pel=(0, -1.42, .5), rot=(-76, 5, 0), LF=(-.75, .1, 2.4, 20), RF=(.6, .05, 2.5, 20)), 'out'), (.65, DOWN, 'io')], marks=[(.38, 'Footstep')], lift=False)
GU = act('GetUp', .8, [                                     # rolls to a hand, knee under, rises into guard
    (0, DOWN), (.09, dict(LF=(-.8, .4, 2.0, 20), RF=(.55, .5, 2.1, 15))), (.18, dict(pel=(-.05, -1.25, .3), rot=(-40, 26, -10), head=(-10, 10, 0), LA=A(140, -58, ext=.2), RA=A(-10, 0, ext=.1), RF=(.5, 0, 1.6, 10), LF=(-.8, 0, 1.4, 20)), 'io'), (.38, dict(pel=(0, -1.05, .1), rot=(34, -4, 0), head=(4, 4, 0), LA=A(10, -64, ext=.2), RA=A(30, -46), RF=(.85, 0, -1.2, 40), LF=(-.7, 0, 1.1, 10)), 'io'),
    (.56, dict(pel=(0, -.75, .05), rot=(28, -24, 0), LA=A(0, -26, ext=-.1, off=(-.2, 0, .2)), RA=A(-20, -34, ext=-.3, off=(-.1, 0, .5)))), (.8, GUARD)], lift=False)

GF = act('GripFinisher', 1.6, [                             # lifts by the collar, one breath of stillness, the blow, lets the body fall
    (0, P()), (.2, dict(pel=(0, -.75, .6), rot=(34, -46, 0), head=(16, 4, 0), LA=A(-6, -24, ext=.3, off=(-.15, 0, .4)), RA=CR, LF=(-.6, 0, 1.6, 8)), 'out'), (.52, dict(pel=(0, -.3, .3), rot=(-4, -40, 2), head=(-8, 4, 0), LA=A(-10, 18, ext=.3, off=(-.15, .15, .3))), 'io'),
    (.78, dict(pel=(.05, -.4, .1), rot=(-2, -62, 5), RA=A(120, -4, ext=0, off=(.1, .1, -.3))), 'io'), (.86, dict(rot=(-1, -66, 5)), 'io'), (.90, dict(pel=(0, -.55, .75), rot=(20, 24, -2), head=(0, 0, 0), RA=A(-10, 0, ext=.45, off=(-.15, 0, .4)), LA=A(-22, 24, ext=.15, off=(-.1, .1, .3))), 'lin'),
    (.96, dict(pel=(0, -.6, .85), rot=(24, 30, -3)), 'out'), (1.18, {}, 'io'), (1.34, dict(pel=(0, -.5, .4), rot=(12, -14, 2), head=(16, 8, 0), RA=A(20, -48), LA=A(40, -30, ext=.1))), (1.6, GUARD)], prio='Action2', marks=[(.90, 'Hit')])
HUNG = dict(pel=(0, .15, 0), rot=(-8, 0, 0), head=(-18, 0, 0), RA=A(-22, 30, ext=-.05, off=(-.25, 0, .4)), LA=A(-22, 30, ext=-.05, off=(-.25, 0, .4)), LF=(-.45, .25, .15, 5), RF=(.45, .15, -.1, 5))
GV = act('GripVictim', 1.6, [
    (0, dict(pel=(0, -1.0, -.4), rot=(24, 0, 0), head=(30, 0, 0), hilt=0, RA=HANG_R, LA=HANG_L, LF=(-.6, 0, .6, 10), RF=(.6, 0, -1.4, 20))), (.2, dict(pel=(0, -.9, -.2), rot=(10, 0, 0), head=(-10, 0, 0))), (.52, HUNG, 'io'), (.68, dict(LF=(-.45, .4, .5, 5), RF=(.45, .15, -.35, 5), rot=(-6, 4, 0))), (.86, dict(LF=(-.45, .25, .1, 5), RF=(.45, .3, .2, 5), rot=(-8, -3, 0))),
    (.93, dict(pel=(0, .05, -.5), rot=(24, 0, 0), head=(34, 0, 0), RA=A(6, -10, ext=.2), LA=A(6, -4, ext=.2), LF=(-.45, .3, .5, 5), RF=(.45, .3, .4, 5)), 'out'), (1.18, dict(pel=(0, .02, -.45), rot=(20, 0, 0), head=(40, 0, 0), RA=HANG_R, LA=HANG_L, LF=(-.45, .1, -.2, 5), RF=(.45, .1, -.3, 5))),
    (1.34, dict(pel=(0, -1.0, -.5), rot=(10, 0, 6), head=(30, 0, 8), LF=(-.6, 0, .4, 10), RF=(.6, 0, -.9, 20)), 'in'), (1.47, dict(LF=(-.7, .4, 1.3, 15), RF=(.6, .5, .8, 20))), (1.6, {**DOWN, 'pel': (0, -1.48, .1), 'LF': (-.75, .02, 2.0, 20), 'RF': (.6, 0, 2.1, 20)}, 'in')], prio='Action2', marks=[(.90, 'Hit')], lift=False)
AR = ['Right Shoulder', 'Left Shoulder']
CA = loop('Carry', 1.2, [(0, dict(RA=A(-8, 58, ext=0, off=(-.05, .1, .35), sp='t'), LA=A(-46, 34, ext=.1, off=(-.1, 0, .7), sp='t'))), (.6, dict(RA=A(-8, 61, ext=0, off=(-.05, .06, .35), sp='t'), LA=A(-46, 37, ext=.1, off=(-.1, -.04, .7), sp='t')))], joints=AR)
CD = loop('Carried', 1.2, [(0, dict(pel=(0, .2, -.3), rot=(100, 0, 6), head=(120, 0, 0), RA=A(10, -80), LA=A(6, -76), LF=(-.5, .4, -1.2, 0), RF=(.5, .3, -1.1, 0))), (.6, dict(pel=(0, .15, -.3), rot=(103, 0, 6), RA=A(4, -78), LA=A(14, -80), LF=(-.5, .3, -1.1, 0), RF=(.5, .4, -1.2, 0)))], lift=False)

ANIMS = [KH, KB, PC, KPC, RC, PU, GB, DB, DL, DR, SU, TH, HR2, HR3, HH, BF1, BF2, KD, KF, GU, GF, GV, CA, CD]
