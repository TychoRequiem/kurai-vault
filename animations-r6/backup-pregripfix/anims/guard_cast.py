"""Block, hit reaction, handsigns, releases."""
from common import *

# guard: right forearm stands beside the face, left one bars the chest, eyes over the top; the loop is only strain
BRA = lambda e: A(6, 62 + e, roll=-20, ext=-.2, off=(-.15, -.15, .6)); BLA = lambda e: A(-62, 2 + e, ext=.05, off=(-.1, -.2, .75))
BLK = P(pel=(0, -.6, -.18), rot=(16, -12, 0), head=(8, 2, 0), LA=BLA(0), RA=BRA(0), LF=(-.65, 0, 1.0, 8), RF=(.8, 0, -1.15, 35))
BL = Anim('Block', .8, [(0, BLK), (.4, {**BLK, 'pel': (0, -.63, -.22), 'rot': (18, -13, 0), 'LA': BLA(2), 'RA': BRA(2)}), (.8, BLK)], loop=True, lag=dict(LA=.04, RA=.06))

# clean hit: head snaps first, chest follows, arms are left behind; slumps through the 0.6 s stun
HR = Anim('HitReact1', .6, [
    (0, GUARD),
    (.05, dict(pel=(-.05, -.4, -.5), rot=(-20, -8, -10), head=(-34, -34, -14), LA=A(26, 24, ext=.1, off=(.1, .1, .1)), RA=A(48, 10, ext=.05, off=(.1, .1, .1)), LF=(-.55, 0, .95, 5), RF=(.75, .16, -1.2, 40)), 'out'),
    (.11, dict(pel=(-.1, -.52, -.8), rot=(-28, 4, -15), head=(-26, -44, -18), LA=A(40, 44, ext=.2, off=(.1, .1, 0)), RA=A(70, 30, ext=.15, off=(.1, .1, 0)), RF=(.8, 0, -1.7, 45)), 'out'),
    (.24, dict(pel=(-.06, -.74, -.72), rot=(6, -10, -8), head=(26, -14, -10), LA=A(20, -34, ext=.1), RA=A(35, -44, ext=.1), LF=(-.55, 0, .95, 5), RF=(.8, 0, -1.7, 45))),
    (.36, dict(pel=(-.02, -.72, -.62), rot=(20, -22, -4), head=(24, 0, -4), LA=A(6, -44, ext=0), RA=A(10, -52, ext=0))),
    (.50, dict(pel=(0, -.55, -.25), RF=(.75, .14, -1.3, 44))), (.6, GUARD)], marks=[(.05, 'Hit')])

# ---- handsigns: arms only, so walking, running and the head's own gaze keep going underneath
J = ['Right Shoulder', 'Left Shoulder']; T = lambda *a, **k: A(*a, sp='t', **k)
TUCK = dict(head=(8, 0, 0), RA=T(-30, -14, roll=10, ext=-.5, off=(-.3, -.1, .6)), LA=T(-30, -14, roll=-10, ext=-.5, off=(-.3, -.1, .6)))
def sign(n, note, head, RA, LA):
    big = lambda a, e: {**a, 'ext': a['ext'] + e, 'off': (a['off'][0], a['off'][1] + e * .6, a['off'][2])}
    return Anim(f'Sign{n}', .5, [(0, TUCK), (.07, dict(RA=big(RA, .22), LA=big(LA, .22), head=head), 'out'), (.13, dict(RA=big(RA, -.05), LA=big(LA, -.05), head=head), 'io'),
                                 (.2, dict(RA=RA, LA=LA, head=head)), (.5, dict(RA=RA, LA=LA, head=head))], joints=J, note=note, marks=[(.07, 'Sign')])
SIGNS = [
    sign(1, 'peak - both hands meet above the head',         (-12, 0, 0), T(-60, 60, ext=.2, off=(-.35, .55, .25)), T(-60, 60, ext=.2, off=(-.35, .55, .25))),
    sign(2, 'cross - forearms make a low X at the chest',    (4, 0, 0),   T(-58, 14, ext=.1, off=(-.05, -.35, .45)), T(-58, 14, ext=.1, off=(-.05, -.35, 1.25))),
    sign(3, 'bolt - right hand to the sky, left braces it',  (-6, 10, 0), T(0, 88, ext=.35, off=(-.1, .2, .1)), T(-74, -4, ext=.3, off=(-.1, -.1, .75))),
    sign(4, 'root - joined fists pressed to the ground',     (24, 0, 0),  T(-26, -58, ext=.35, off=(-.45, -.2, .55)), T(-26, -58, ext=.35, off=(-.45, -.2, .55))),
    sign(5, 'river - both arms one long diagonal',           (-4, 14, 8), T(62, 40, ext=.3, off=(0, .1, .2)), T(62, -40, ext=.3, off=(0, -.05, .2))),
    sign(6, 'half seal - one hand at the chest, one held out', (6, 0, 0), T(-36, 22, ext=-.05, off=(-.4, -.2, .6)), T(88, 2, ext=.25, off=(.05, .05, 0))),
]

# release: both hands climb over the head, then the whole body drops onto the palms
GS = Anim('ReleaseGroundSlam', 1.0, [
    (0, GUARD),
    (.10, dict(pel=(0, -.75, .1), rot=(24, -10, 0), head=(4, 2, 0), RA=A(-10, -40, ext=-.2, off=(-.3, 0, .3)), LA=A(-10, -40, ext=-.2, off=(-.3, 0, .3)), LF=(-.6, 0, .95, 5), RF=(.75, 0, -.95, 35)), 'out'),
    (.20, dict(pel=(0, .55, .25), rot=(-22, 0, 0), head=(-12, 0, 0), RA=A(10, 84, ext=.35, off=(-.2, .3, 0)), LA=A(10, 84, ext=.35, off=(-.2, .3, 0)), LF=(-.55, .75, .9, 5), RF=(.65, .6, -.8, 20)), 'out'),
    (.25, dict(pel=(0, .5, .4), rot=(-20, 0, 0), RA=A(150, 80, ext=.35, off=(-.2, .3, 0)), LA=A(150, 80, ext=.35, off=(-.2, .3, 0)), LF=(-.6, .7, 1.2, 5), RF=(.7, .6, -.9, 25)), 'io'),
    (.275, dict(RA=A(0, 40, ext=.3, off=(-.3, .1, .2)), LA=A(0, 40, ext=.3, off=(-.3, .1, .2))), 'lin'),
    (.30, dict(pel=(0, -1.0, .5), rot=(66, 0, 0), head=(14, 0, 0), RA=A(8, -70, ext=.1, off=(-.35, 0, .3)), LA=A(8, -70, ext=.1, off=(-.35, 0, .3)), LF=(-.95, 0, 1.6, 12), RF=(.95, 0, -1.2, 35)), 'lin'),
    (.34, dict(pel=(0, -1.12, .55), rot=(72, 0, 0), head=(24, 0, 0), RA=A(8, -72, ext=-.05, off=(-.35, 0, .3)), LA=A(8, -72, ext=-.05, off=(-.35, 0, .3))), 'out'),
    (.62, dict(pel=(0, -1.08, .52), rot=(69, 0, 0), head=(4, 0, 0), RA=A(8, -72, ext=0, off=(-.35, 0, .3)), LA=A(8, -72, ext=0, off=(-.35, 0, .3)), LF=(-.95, 0, 1.6, 12), RF=(.95, 0, -1.2, 35)), 'io'),
    (.78, dict(pel=(0, -.8, .3), rot=(34, -18, 0), head=(2, 2, 0), RA=A(-6, -44, ext=-.2, off=(-.1, 0, .4)), LA=A(4, -34, ext=-.1, off=(-.1, 0, .3)), LF=(-.95, 0, 1.6, 12), RF=(.95, 0, -1.2, 35))),
    (.89, dict(LF=(-.72, .18, 1.25, 7), RF=(.95, 0, -1.2, 36))), (.95, dict(LF=(-.55, 0, .95, 5), RF=(.8, .1, -1.05, 40))), (1.0, GUARD)], marks=[(.30, 'Release')])

ANIMS = [BL, HR, *SIGNS, GS]
