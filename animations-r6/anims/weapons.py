"""Three weapon families: great blade (HB), dual blades (DU), staff (ST). Each = idle, five lights, one heavy."""
from common import *
F = lambda **k: k
CLB = A(60, -34, ext=.05, off=(.1, 0, -.1))                 # free arm thrown back as a counterweight

# ---------------- great blade: tail guard, the weight always travels before the arms
g = dict(sword='great', pom=-.8)
HG = dict(pel=(.05, -.5, -.1), rot=(16, -46, 3), head=(4, 6, 0), hilt=1, RA=A(28, -58, off=(-.1, 0, .2), blade=(168, 12)), LA=A(-40, -40), LF=(-.65, 0, .95, 8), RF=(.8, 0, -1.0, 45))
HI = loop('HeavyBladeIdle', 2.4, [(0, HG), (1.2, dict(pel=(.07, -.57, -.12), rot=(19, -48, 4), head=(6, 7, 0), RA=A(28, -56, off=(-.1, -.06, .2), blade=(168, 10))))], prio='Idle', lag=dict(RA=.1, head=.06), **g)
TH_ = (.26, .60, .92)
H1 = strike('HeavyBlade1', HG, F(pel=(.15, -.75, -.5), rot=(14, -84, 8), RA=A(80, -26, ext=.1, blade=(178, 6)), hilt=.6, RF=(.85, 0, -1.3, 55)),                      # flat right to left
            F(pel=(-.05, -.75, .85), rot=(24, 22, -4), RA=A(8, -8, ext=.3, off=(-.1, 0, .3), blade=(-52, 2)), hilt=.3, LF=(-.6, 0, 2.2, 6), RF=(.8, 0, -.82, 20)),
            F(pel=(-.1, -.85, 1.05), rot=(28, 66, -8), RA=A(-46, -14, ext=.25, off=(-.15, 0, .4), blade=(-128, 6)), hilt=0, LA=CLB), HG, TH_, mid=F(RA=A(45, -20, ext=.25, off=(0, 0, .2), blade=(40, 4)), rot=(20, -34, 2)), **g)
H2 = strike('HeavyBlade2', H1.state(.60), F(pel=(-.15, -.85, .7), rot=(26, 74, -8), RA=A(-60, -20, ext=0, off=(-.15, .05, .5), blade=(-150, 6)), hilt=0, LA=A(30, -20)),         # flat back again, step through
            F(pel=(.05, -.7, 1.2), rot=(18, -20, 4), RA=A(-30, 0, ext=.35, off=(-.05, .1, .4), blade=(58, 4)), RF=(.8, 0, 1.3, 25), LF=(-.6, 0, 1.9, -5)),
            F(pel=(.16, -.78, 1.35), rot=(14, -74, 9), RA=A(76, 6, ext=.4, off=(.05, .1, 0), blade=(160, 6)), LA=A(26, -20, ext=.1)), HG, TH_, mid=F(RA=A(-52, -8, ext=.2, off=(-.1, .1, .5), blade=(-40, 4)), rot=(22, 28, -2)), **g)
CHOP = F(pel=(0, -.9, 1.2), rot=(42, 0, 0), head=(-10, 0, 0), RA=A(-6, 38, ext=.3, off=(-.3, .1, .45), blade=(0, -52)), hilt=.7, LA=A(-24, 14, off=(-.3, .1, .4)), LF=(-.75, 0, 2.3, 10), RF=(.85, 0, -.9, 35))
OVER = F(pel=(0, -.25, .1), rot=(-20, 0, 0), head=(8, 0, 0), RA=A(180, 78, ext=.15, off=(-.25, .35, 0), blade=(180, -30)), hilt=0, LA=A(180, 80, off=(-.05, .25, 0)), LF=(-.6, 0, 1.0, 5), RF=(.75, 0, -.95, 35))
H3 = strike('HeavyBlade3', H2.state(.60), OVER, CHOP, F(pel=(0, -1.0, 1.25), rot=(49, 0, 0), RA=A(-6, 33, ext=.3, off=(-.3, .1, .45), blade=(0, -57))), HG, TH_, mid=F(RA=A(0, 80, ext=.25, off=(-.4, .3, .2), blade=(0, 8)), rot=(8, 0, 0), pel=(0, -.4, .7)), **g)          # overhead chop
H4 = strike('HeavyBlade4', H3.state(.60), F(pel=(.2, -.95, .4), rot=(32, -66, 12), RA=A(98, -42, ext=.05, off=(.1, 0, 0), blade=(170, 10)), hilt=0, LA=A(-8, -6, off=(-.1, 0, .3)), RF=(1.0, 0, -.8, 50)),                    # dragged up from the floor
            F(pel=(0, -.45, 1.0), rot=(4, 24, -6), head=(-8, 0, 0), RA=A(20, 10, ext=.3, off=(-.05, .2, .3), blade=(-40, 48)), LA=CLB, LF=(-.6, 0, 2.0, 5), RF=(.8, 0, -.6, 15)),
            F(pel=(-.05, -.35, 1.05), rot=(-10, 60, -12), head=(-12, 4, 0), RA=A(-42, 58, ext=.35, off=(-.15, .35, .25), blade=(-110, -10))), HG, TH_, mid=F(RA=A(58, -30, ext=.2, off=(.1, .1, .2), blade=(70, 24))), **g)
SPB = dict(pel=(0, -.85, .1), rot=(18, 0, 4), head=(4, 0, 0), hilt=0, RA=A(62, -2, ext=.35, off=(.05, .05, .1), blade=(150, 2)), LA=A(60, -20, ext=.1), LF=(-.8, 0, .8, 10), RF=(.9, 0, -.8, 25))
_up = lambda d, a: {**d, 'RF': (*d['RF'][:1], a, *d['RF'][2:])}
H5 = act('HeavyBlade5', 1.05, [(0, H4.state(.60)), (.10, {**HG, 'hilt': 0, 'pel': (.1, -.85, 0), 'rot': (22, -70, 6), 'RA': A(80, -14, ext=.1, blade=(172, 4))}, 'out'), (.145, turn(_up(SPB, .3), 80), 'lin'), (.185, turn(_up(SPB, .3), 190), 'lin'), (.225, turn(SPB, 300), 'lin'),       # full turn, blade level
          (.26, dict(pel=(0, -.9, .5), rot=(22, 16, -2), head=(0, 0, 0), RA=A(22, -4, ext=.35, off=(-.05, .05, .3), blade=(-30, 2)), LA=CLB, LF=(-.7, 0, 1.6, 8), RF=(.9, 0, -.9, 20)), 'lin'), (.32, dict(pel=(-.05, -.95, .7), rot=(26, 52, -6), head=(0, 0, 0), RA=A(-34, -8, ext=.35, off=(-.1, 0, .4), blade=(-120, 4)), LA=CLB, LF=(-.7, 0, 2.0, 8), RF=(.9, 0, -1.0, 20)), 'out'), (.62, {}, 'io'), (1.05, HG, 'io')], marks=[(.26, 'Hit'), (.70, 'ComboEnd')], **g)
HH_ = act('HeavyBladeHeavy', 1.4, [(0, HG), (.22, {**OVER, 'pel': (0, -.5, -.35), 'rot': (-12, -20, 4), 'RF': (.85, 0, -1.4, 45)}, 'out'), (.42, {**OVER, 'pel': (0, -.7, -.45), 'rot': (-22, -16, 4), 'RF': (.85, 0, -1.4, 45)}, 'io'), (.52, dict(pel=(0, .1, .4), rot=(-14, 0, 0), LF=(-.6, .5, 1.6, 5), RF=(.75, .3, -.9, 20)), 'io'),
          (.565, dict(RA=A(0, 80, ext=.25, off=(-.4, .3, .2), blade=(0, 8)), rot=(12, 0, 0)), 'lin'), (.60, {**CHOP, 'pel': (0, -1.0, 1.3)}, 'lin'), (.66, dict(pel=(0, -1.08, 1.36), rot=(52, 0, 0), RA=A(-6, 31, ext=.3, off=(-.3, .1, .45), blade=(0, -58))), 'out'), (.98, {}, 'io'), (1.4, HG, 'io')], marks=[(.60, 'Hit'), (1.0, 'ComboEnd')], **g)

# ---------------- dual blades: low, quick, both arms always busy
d_ = dict(sword='dual')
RG, LG = A(-22, -14, ext=-.15, off=(-.1, -.1, .5), blade=(-20, 74)), A(-4, -26, ext=-.05, off=(-.1, -.05, .3), blade=(-62, 30))
DG = dict(pel=(0, -.6, .02), rot=(20, -30, 0), head=(2, 5, 0), hilt=0, RA=RG, LA=LG, LF=(-.7, 0, 1.0, 8), RF=(.8, 0, -1.05, 42))
DI = loop('DualIdle', 1.8, [(0, DG), (.9, dict(pel=(.02, -.65, .05), rot=(22, -32, 1), RA=A(-22, -11, ext=-.15, off=(-.1, -.15, .5), blade=(-20, 76)), LA=A(-4, -23, ext=-.05, off=(-.1, -.1, .3), blade=(-62, 32))))], prio='Idle', lag=dict(RA=.08, LA=.05), **d_)
RB = A(84, 24, ext=.1, off=(.05, .1, -.1), blade=(165, 30)); LB = RB
CUT = lambda el: A(-4, el, ext=.35, off=(-.1, .05, .4), blade=(-66, -10)); THRU = lambda el: A(-52, el, ext=.25, off=(-.15, 0, .5), blade=(-134, 0))
D1 = strike('Dual1', DG, F(pel=(.08, -.65, -.3), rot=(8, -70, 6), RA=RB), F(pel=(-.05, -.75, .75), rot=(26, 26, -5), RA=CUT(2), LA=A(70, -30, ext=.05, blade=(150, 0)), LF=(-.6, 0, 2.0, 5), RF=(.8, 0, -1.0, 18)), F(pel=(-.08, -.8, .88), rot=(30, 52, -8), RA=THRU(-24)), DG, **d_)
D2 = strike('Dual2', D1.state(.45), F(rot=(14, 60, -6), LA=LB), F(pel=(.05, -.75, 1.0), rot=(26, -26, 5), LA=CUT(2), RA=A(70, -30, ext=.05, blade=(150, 0)), RF=(.75, 0, 1.0, 12), LF=(-.65, 0, 1.6, -5)), F(pel=(.08, -.8, 1.1), rot=(30, -52, 8), LA=THRU(-24)), DG, **d_)
D3 = strike('Dual3', D2.state(.45), F(pel=(0, -.5, .3), rot=(-6, -4, 0), RA=A(88, 14, ext=.15, off=(.05, .1, -.1), blade=(172, 10)), LA=A(88, 14, ext=.15, off=(.05, .1, -.1), blade=(172, 10)), RF=(.8, 0, -.8, 25)),                 # scissor
            F(pel=(0, -.85, .95), rot=(32, 0, 0), head=(-4, 0, 0), RA=A(12, 2, ext=.3, off=(0, .1, .35), blade=(-60, 4)), LA=A(12, -8, ext=.3, off=(0, 0, .35), blade=(-60, -4)), LF=(-.75, 0, 2.0, 8), RF=(.85, 0, -1.0, 28)), F(pel=(0, -.92, 1.05), rot=(38, 0, 0), RA=A(-30, 6, ext=.25, off=(-.1, .2, .5), blade=(-112, 6)), LA=A(-30, -18, ext=.25, off=(-.1, -.15, .5), blade=(-112, -4))), DG, **d_)
D4 = strike('Dual4', D3.state(.45), F(pel=(0, -1.0, .8), rot=(44, 0, 0), RA=A(-50, -8, ext=0, off=(-.1, .1, .7), blade=(-138, 0)), LA=A(-50, -30, ext=0, off=(-.1, -.1, .7), blade=(-138, 0))),                   # rips open
            F(pel=(0, -.55, 1.1), rot=(4, 0, 0), head=(-8, 0, 0), RA=A(26, 18, ext=.35, off=(0, .15, .3), blade=(100, 34)), LA=A(26, 18, ext=.35, off=(0, .15, .3), blade=(100, 34)), LF=(-.7, 0, 2.0, 8), RF=(.8, 0, -.7, 22)), F(pel=(0, -.5, 1.1), rot=(-8, 0, 0), RA=A(76, 26, ext=.35, off=(.05, .2, .05), blade=(160, 26)), LA=A(76, 26, ext=.35, off=(.05, .2, .05), blade=(160, 26))), DG, **d_)
SPD = dict(pel=(0, -.6, .2), rot=(22, 0, 0), head=(4, 0, 0), hilt=0, RA=A(40, 4, ext=.3, off=(0, .1, .1), blade=(128, 6)), LA=A(-30, -8, ext=.25, off=(-.1, 0, .5), blade=(-118, 4)), LF=(-.7, 0, .8, 10), RF=(.8, 0, -.8, 20))
D5 = act('Dual5', .9, [(0, D4.state(.45)), (.08, {**DG, 'pel': (.05, -.9, .3), 'rot': (28, -66, 5), 'RA': RB, 'LA': A(-40, -10, ext=0, off=(-.1, 0, .6), blade=(-128, 0))}, 'out'), (.11, turn(_up({**SPD, 'pel': (0, -.2, .2)}, .6), 75), 'lin'), (.14, turn(_up({**SPD, 'pel': (0, -.1, .3)}, .8), 185), 'lin'), (.17, turn(_up({**SPD, 'pel': (0, -.3, .4)}, .5), 290), 'lin'),
          (.20, dict(pel=(0, -.9, 1.0), rot=(38, 14, -4), head=(-4, 0, 0), RA=A(-10, -6, ext=.35, off=(-.1, .05, .4), blade=(-74, -8)), LA=A(16, 6, ext=.35, off=(-.05, .1, .3), blade=(74, 0)), LF=(-.8, 0, 2.0, 10), RF=(.9, 0, -1.0, 30)), 'lin'),
          (.26, dict(pel=(0, -1.0, 1.1), rot=(44, 44, -8), RA=THRU(-26), LA=A(110, 0, ext=.3, off=(.1, .1, -.1), blade=(178, 6))), 'out'), (.5, {}, 'io'), (.9, DG, 'io')], marks=[(.20, 'Hit'), (.60, 'ComboEnd')], **d_)
UPB = lambda: A(24, 82, ext=.2, off=(-.1, .3, 0), blade=(170, -10))
DH = act('DualHeavy', 1.0, [(0, DG), (.16, dict(pel=(0, -.75, -.35), rot=(-6, 0, 0), RA=UPB(), LA=UPB(), RF=(.85, 0, -1.3, 40)), 'out'), (.33, dict(pel=(0, -.9, -.35), rot=(-14, 0, 0)), 'io'), (.40, dict(pel=(0, .05, .5), LF=(-.65, .5, 1.6, 8), RF=(.75, .3, -.6, 20)), 'io'), (.425, dict(RA=A(6, 60, ext=.3, off=(-.1, .2, .2), blade=(0, 30)), LA=A(6, 60, ext=.3, off=(-.1, .2, .2), blade=(0, 30)), rot=(12, 0, 0)), 'lin'),
          (.45, dict(pel=(0, -.95, 1.2), rot=(42, 0, 0), head=(-8, 0, 0), RA=A(-6, 4, ext=.35, off=(-.1, .05, .4), blade=(-14, -60)), LA=A(-6, 4, ext=.35, off=(-.1, .05, .4), blade=(-14, -60)), LF=(-.8, 0, 2.2, 10), RF=(.9, 0, -1.0, 35)), 'lin'), (.51, dict(pel=(0, -1.02, 1.28), rot=(48, 0, 0), RA=A(-30, -8, ext=.3, off=(-.15, .05, .5), blade=(-90, -50)), LA=A(-30, -14, ext=.3, off=(-.15, -.05, .5), blade=(-90, -44))), 'out'), (.72, {}, 'io'), (1.0, DG, 'io')], marks=[(.45, 'Hit'), (.70, 'ComboEnd')], **d_)

# ---------------- staff: both hands on the shaft (left hand 1.2 ahead of the right)
s_ = dict(sword='staff', pom=1.2)
SG = dict(pel=(0, -.5, 0), rot=(14, -44, 0), head=(4, 6, 0), hilt=1, RA=A(24, -52, ext=-.05, off=(-.1, 0, .1), blade=(-22, 26)), LA=A(-10, -30), LF=(-.65, 0, 1.0, 8), RF=(.8, 0, -1.0, 45))
SI_ = loop('StaffIdle', 2.0, [(0, SG), (1.0, dict(pel=(.03, -.56, .03), rot=(16, -46, 1), RA=A(24, -50, ext=-.05, off=(-.1, -.05, .1), blade=(-22, 28))))], prio='Idle', lag=dict(RA=.08, head=.05), **s_)
S1 = strike('Staff1', SG, F(pel=(.08, -.6, -.35), rot=(12, -84, 4), RA=A(110, -40, ext=.05, off=(.1, .1, -.2), blade=(24, 6)), RF=(.85, 0, -1.2, 52)),                                 # long thrust
            F(pel=(-.05, -.8, 1.0), rot=(30, 20, 0), head=(-4, 0, 0), RA=A(10, -86, ext=0, off=(-.1, .5, .9), blade=(-3, 4)), LF=(-.6, 0, 2.3, 6), RF=(.8, 0, -.95, 18)), F(pel=(-.05, -.86, 1.14), rot=(33, 30, 0), RA=A(8, -84, ext=0, off=(-.1, .6, 1.15), blade=(-3, 5))), SG, **s_)
S2 = strike('Staff2', S1.state(.45), F(pel=(.1, -.65, .4), rot=(10, -70, 6), RA=A(80, 6, ext=0, off=(.05, .1, .1), blade=(10, 50)), hilt=.7),                             # shaft sweeps right to left at the ribs
            F(pel=(0, -.75, 1.0), rot=(24, 24, -4), RA=A(30, -20, ext=.1, off=(-.05, .1, .4), blade=(-46, 0)), hilt=.9, LF=(-.65, 0, 2.1, 6), RF=(.8, 0, -.8, 20)), F(pel=(-.05, -.8, 1.05), rot=(28, 56, -8), RA=A(-14, -30, ext=.1, off=(-.1, .05, .5), blade=(-94, -6))), SG, **s_)
S3 = strike('Staff3', S2.state(.45), F(pel=(-.08, -.9, .6), rot=(32, 60, -6), RA=A(-20, -46, ext=0, off=(-.1, 0, .5), blade=(-120, 10)), hilt=.6),                              # the butt end whips up from below
            F(pel=(.05, -.5, 1.15), rot=(6, -10, 4), head=(-6, 0, 0), RA=A(4, 10, ext=.25, off=(-.05, .15, .4), blade=(176, 50)), hilt=0, LA=A(20, -30, ext=.05), RF=(.8, 0, .9, 15), LF=(-.65, 0, 1.9, -5)), F(pel=(.05, -.45, 1.2), rot=(-4, -24, 6), RA=A(16, 36, ext=.3, off=(0, .25, .3), blade=(170, 40))), SG, **s_)
S4 = strike('Staff4', S3.state(.45), F(pel=(0, -.35, .5), rot=(-14, -10, 0), RA=A(180, 80, ext=.1, off=(-.2, .3, 0), blade=(180, -6)), hilt=0, LA=A(180, 78, off=(-.05, .25, 0)), RF=(.8, 0, -.6, 25)),                                   # smash
            F(pel=(0, -.85, 1.2), rot=(38, 0, 0), head=(-8, 0, 0), RA=A(-6, 28, ext=.25, off=(-.25, .05, .4), blade=(0, -46)), hilt=.0, LA=A(-20, 6, ext=.2, off=(-.2, .05, .4)), LF=(-.7, 0, 2.2, 8), RF=(.85, 0, -.9, 32)), F(pel=(0, -.94, 1.26), rot=(44, 0, 0), RA=A(-6, 24, ext=.25, off=(-.25, .05, .4), blade=(0, -50))), SG, mid=F(RA=A(0, 76, ext=.2, off=(-.3, .25, .2), blade=(0, 14)), rot=(6, 0, 0)), **s_)
SPS = dict(pel=(0, -1.0, .1), rot=(28, 0, 4), head=(0, 0, 0), hilt=0, RA=A(56, -30, ext=.25, off=(.05, 0, .1), blade=(140, -2)), LA=A(70, 0, ext=.1), LF=(-.9, 0, .8, 12), RF=(.95, 0, -.8, 25))
S5 = act('Staff5', .9, [(0, S4.state(.45)), (.07, {**SPS, 'rot': (30, -60, 6), 'RA': A(84, -26, ext=.1, blade=(168, 2))}, 'out'), (.105, turn(_up(SPS, .25), 80), 'lin'), (.137, turn(_up(SPS, .25), 190), 'lin'), (.17, turn(SPS, 295), 'lin'), (.20, dict(pel=(0, -1.0, .5), rot=(30, 14, 0), head=(-2, 0, 0), RA=A(24, -28, ext=.25, off=(-.05, 0, .3), blade=(-30, 2)), LA=A(70, -5, ext=.15), LF=(-.9, 0, 1.4, 12), RF=(.95, 0, -.9, 25)), 'lin'),    # low spinning sweep
          (.26, dict(pel=(-.05, -1.0, .7), rot=(32, 50, -4), head=(-2, 0, 0), RA=A(-24, -26, ext=.25, off=(-.1, 0, .4), blade=(-106, 2)), LA=A(70, -10, ext=.15), LF=(-.9, 0, 1.8, 12), RF=(.95, 0, -1.0, 25)), 'out'), (.5, {}, 'io'), (.9, SG, 'io')], marks=[(.20, 'Hit'), (.60, 'ComboEnd')], **s_)
SH = act('StaffHeavy', 1.0, [(0, SG), (.14, dict(pel=(0, -.85, -.3), rot=(20, -60, 4), RA=A(70, -30, ext=0, blade=(160, 20)), hilt=0, LA=A(-6, 10, off=(-.1, .1, .3)), RF=(.85, 0, -1.3, 50)), 'out'), (.26, dict(pel=(0, -.2, 0), rot=(-8, -30, 0), RA=A(150, 60, ext=.1, off=(-.1, .25, 0), blade=(176, -20)), LA=A(170, 76, off=(-.05, .2, 0))), 'io'),
          (.37, dict(pel=(0, .5, .5), rot=(-20, 0, 0), RA=A(180, 78, ext=.15, off=(-.2, .35, 0), blade=(180, -12)), LF=(-.6, .9, 1.2, 5), RF=(.7, .8, -.6, 15)), 'io'), (.41, dict(rot=(6, 0, 0), RA=A(0, 78, ext=.2, off=(-.3, .3, .2), blade=(0, 12)), LF=(-.65, .5, 1.7, 5), RF=(.75, .4, -.8, 20)), 'lin'),
          (.45, dict(pel=(0, -1.0, 1.25), rot=(44, 0, 0), head=(-10, 0, 0), RA=A(-6, 26, ext=.25, off=(-.25, .05, .4), blade=(0, -46)), LA=A(-20, 4, ext=.2, off=(-.2, .05, .4)), LF=(-.8, 0, 2.3, 10), RF=(.9, 0, -.9, 35)), 'lin'), (.51, dict(pel=(0, -1.06, 1.3), rot=(50, 0, 0), RA=A(-6, 22, ext=.25, off=(-.25, .05, .4), blade=(0, -50))), 'out'), (.72, {}, 'io'), (1.0, SG, 'io')], marks=[(.45, 'Hit'), (.70, 'ComboEnd')], **s_)

# KuraiGrip 2026-12-22: after a cut that ends far left the blade comes home over the front, not through the back
def home(an, t, **c):
    from rig import Track, QUAT
    for ch, v in c.items():
        tr = an.tr[ch]; i = int(np.searchsorted(tr.t, t)); rows = [(tr.t[k], tr.v[k], tr.e[k]) for k in range(len(tr.t))]; rows.insert(i, (t, an.conv(ch, v, t), 'io')); an.tr[ch] = Track(rows, ch in QUAT, an.loop)
home(H1, .74, RA=A(-14, -24, ext=.05, off=(-.1, .05, .5), blade=(0, 50)), LA=A(50, -34)); home(H1, .84, RA=A(40, -30, ext=0, off=(.05, .05, .1), blade=(100, 60)))
home(H5, .82, RA=A(-14, -24, ext=.05, off=(-.1, .05, .5), blade=(0, 50)), LA=A(50, -34)); home(H5, .94, RA=A(40, -30, ext=0, off=(.05, .05, .1), blade=(100, 60)))

ANIMS = [HI, H1, H2, H3, H4, H5, HH_, DI, D1, D2, D3, D4, D5, DH, SI_, S1, S2, S3, S4, S5, SH]
