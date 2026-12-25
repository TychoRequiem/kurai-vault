"""Class moves. The jutsu ones (Fuinjutsu, Genjutsu, Medical) freeze from Release on, so the effect has a pose to come out of."""
from common import *
from releases import CHG
from move import sprint, pulse
S, C = np.sin, np.cos; TAU = 2 * np.pi
G3 = dict(RA=A(-30, -16, roll=20, ext=-.4, off=(-.1, 0, .6)), LA=A(-4, 10, roll=-20, ext=-.2, off=(-.2, 0, .3)))

# ================ Taijutsu
KK = act('Kick', .75, [                                     # knee up, heel straight through the target, planted down in front
    (0, GUARD), (.10, dict(pel=(-.15, -.3, .1), rot=(4, 20, -4), RF=(.4, 1.5, .7, 0), **G3), 'out'), (.15, dict(RF=(.4, 2.0, .9, 0)), 'io'),
    (.20, dict(pel=(-.2, -.15, .8), rot=(-24, 40, -6), head=(4, 0, 0), RF=(.25, 2.35, 3.4, 0), LF=(-.45, 0, .5, 40), RA=A(120, -30, ext=.1), LA=A(-10, 10, ext=-.1, off=(-.2, .1, .3))), 'in'),
    (.25, dict(pel=(-.2, -.12, .95), rot=(-28, 44, -7), RF=(.25, 2.45, 3.7, 0)), 'out'), (.37, {}, 'io'), (.48, dict(pel=(-.05, -.5, .8), rot=(12, 24, 0), RF=(.6, .6, 1.8, 10), **G3)), (.56, dict(pel=(0, -.65, .7), rot=(18, 10, 0), RF=(.75, 0, 1.4, 15))), (.75, GUARD)], marks=[(.20, 'Hit'), (.40, 'ComboEnd')])
def charge(t):                                              # sprint legs under a locked shoulder
    q = TAU * t / .4; d = sprint(t); d.update(pel=(d['pel'][0], d['pel'][1] - .12, 0), rot=(46 + 2 * C(2 * q), 42, -8), head=(8, 0, 0), RA=A(-20, -34, ext=-.2, off=(-.15, 0, .5), sp='t'), LA=A(-28, -30, ext=-.05, off=(-.2, 0, .5), sp='t')); return d
CH = Anim('Charge', .4, prio='Action', loop=True, fn=charge, speed=32, marks=[(0, 'Footstep'), (.2, 'Footstep')])
LK = act('LaunchKick', .75, [                               # drops low, then one leg fires straight up
    (0, GUARD), (.12, dict(pel=(0, -.9, .2), rot=(40, -30, 0), head=(-6, 0, 0), RA=A(30, -56, ext=.1), LA=A(10, -58, ext=.1), LF=(-.7, 0, 1.1, 10), RF=(.8, 0, -1.0, 35)), 'out'), (.16, {}, 'io'),
    (.20, dict(pel=(-.1, -.3, .5), rot=(-46, 26, -6), head=(-24, 0, 0), RF=(.25, 3.6, 1.9, 0), LF=(-.5, 0, .5, 20), LA=A(150, -40, ext=.3), RA=A(110, -10, ext=.2)), 'in'), (.25, dict(pel=(-.1, -.15, .55), rot=(-54, 30, -7), RF=(.25, 4.1, 1.5, 0)), 'out'), (.38, {}, 'io'),
    (.50, dict(pel=(0, -.5, .5), rot=(0, 10, 0), head=(-14, 0, 0), RF=(.6, 1.0, 1.4, 10), **G3)), (.58, dict(pel=(0, -.6, .4), rot=(14, 0, 0), RF=(.75, 0, 1.0, 15))), (.75, GUARD)], marks=[(.20, 'Hit'), (.45, 'ComboEnd')])
SWP = dict(pel=(-.1, -1.0, 0), rot=(34, 0, -10), head=(0, 0, 0), hilt=0, LA=A(20, -66, ext=.25, off=(0, 0, .2)), RA=A(90, 0, ext=.15), LF=(-.3, 0, 0, 20), RF=(2.5, .25, .3, 0))
SP_ = act('Sweep', .8, [                                    # full low circle on the left foot
    (0, GUARD), (.12, dict(pel=(0, -1.0, 0), rot=(36, -60, 0), head=(0, 0, 0), RA=A(70, -30), LA=A(10, -60, ext=.2), LF=(-.6, 0, .5, 12), RF=(1.0, 0, -1.2, 45)), 'out'), (.17, turn(SWP, -40), 'in'), (.21, turn(SWP, 30), 'lin'), (.25, turn(SWP, 90), 'lin'), (.30, turn(SWP, 180), 'lin'), (.35, turn(SWP, 265), 'lin'),
    (.42, dict(pel=(0, -1.0, 0), rot=(34, -30, 0), head=(0, 4, 0), RA=A(60, -40, ext=.05), LA=A(8, -62, ext=.2), LF=(-.8, 0, .9, 12), RF=(1.0, 0, -1.1, 45)), 'out'), (.52, {}, 'io'), (.8, GUARD, 'io')], marks=[(.25, 'Hit'), (.52, 'ComboEnd')])
GT = act('GrabThrow', 1.1, [                                # catch, haul onto the hip, over the shoulder into the ground
    (0, GUARD), (.12, dict(pel=(0, -.6, .1), rot=(12, -20, 0), RA=A(40, 0, ext=0), LA=A(40, 6, ext=0), LF=(-.6, .2, 1.4, 5)), 'out'), (.20, dict(pel=(0, -.7, .9), rot=(26, 0, 0), head=(-4, 0, 0), RA=A(-6, 8, ext=.3, off=(-.15, .1, .4)), LA=A(-6, 2, ext=.3, off=(-.15, .1, .4)), LF=(-.65, 0, 2.0, 5), RF=(.8, 0, -.9, 30)), 'in'),
    (.27, dict(pel=(0, -.65, .75), RA=A(-10, 6, ext=.1, off=(-.15, .1, .4)), LA=A(-10, 0, ext=.1, off=(-.15, .1, .4))), 'out'), (.46, dict(pel=(.05, -.95, .4), rot=(26, -70, 10), head=(6, -10, 0), RA=A(-30, 10, ext=0, off=(-.15, .1, .5)), LA=A(-10, 20, ext=.1, off=(-.1, .1, .4)), LF=(-.7, 0, 1.6, 0)), 'io'),
    (.58, dict(pel=(0, -.4, .4), rot=(-14, -40, 0), head=(-6, 0, 0), RA=A(-10, 76, ext=.2, off=(-.2, .3, .1)), LA=A(-10, 80, ext=.2, off=(-.2, .3, .1))), 'io'), (.65, dict(pel=(0, -1.0, .7), rot=(58, 10, 0), head=(20, 0, 0), RA=A(-4, -40, ext=.35, off=(-.25, .05, .4)), LA=A(-4, -40, ext=.35, off=(-.25, .05, .4)), LF=(-.85, 0, 1.8, 10), RF=(.95, 0, -.9, 32)), 'in'),
    (.71, dict(pel=(0, -1.06, .75), rot=(63, 12, 0)), 'out'), (.86, {}, 'io'), (1.1, GUARD, 'io')], marks=[(.20, 'Hit'), (.65, 'Release'), (.86, 'ComboEnd')])
GVV = act('GrabThrowVictim', 1.1, [                         # from the catch on: gripped, tipped over head first, slammed flat (game moves the root)
    (0, P()), (.05, dict(pel=(0, -.35, .1), rot=(20, 0, 0), head=(-10, 0, 0), RA=A(20, 20, ext=.1), LA=A(20, 14, ext=.1)), 'out'), (.26, dict(pel=(0, -.2, .1), rot=(34, 10, 6), head=(20, 0, 0), RA=A(50, -10), LA=A(50, -10), LF=(-.5, .1, .2, 5), RF=(.5, .2, -.8, 10)), 'io'),
    (.38, dict(pel=(0, .5, 0), rot=(100, 0, 8), head=(120, 0, 0), RA=A(40, 0, ext=.2), LA=A(40, 0, ext=.2), LF=(-.6, 1.8, -1.8, 0), RF=(.6, 2.2, -1.6, 0)), 'io'), (.45, dict(pel=(0, -1.2, .2), rot=(-70, 0, 0), head=(-50, 0, 0), RA=A(100, 20, ext=.2), LA=A(100, 26, ext=.2), LF=(-.7, .7, 2.2, 15), RF=(.6, .5, 2.4, 15)), 'lin'),
    (.51, dict(pel=(0, -1.4, .4), rot=(-80, 4, 0), LF=(-.75, .3, 2.3, 20), RF=(.6, .2, 2.4, 20)), 'out'), (.66, dict(pel=(0, -1.48, .55), rot=(-84, 6, 0), head=(-78, 24, 0), RA=A(112, -4, ext=.05), LA=A(60, -4, ext=.05), LF=(-.75, .02, 2.4, 20), RF=(.6, 0, 2.5, 20)), 'io'), (1.1, {}, 'io')], prio='Action2', marks=[(.45, 'Hit')], lift=False)
CSP = dict(pel=(0, -.75, -.1), rot=(12, -52, 0), head=(2, 0, 0), hilt=0, LA=A(-6, 14, ext=.2, off=(-.1, .05, .35)), RA=CR, LF=(-.75, 0, 1.2, 8), RF=(.9, 0, -1.15, 50))
CS = act('CounterStance', .75, [(0, GUARD), (.07, {**CSP, 'pel': (0, -.82, -.16)}, 'out'), (.14, CSP, 'io'), (.60, dict(pel=(0, -.79, -.12), rot=(14, -53, 0)), 'io'), (.75, GUARD, 'io')], marks=[(.05, 'Release'), (.60, 'ComboEnd')])

AIR = dict(pel=(0, .1, .05), rot=(24, -10, 0), head=(10, 0, 0), hilt=0, RA=A(70, 10, ext=.1), LA=A(60, 16, ext=.1), LF=(-.5, .5, -.6, 4), RF=(.5, .9, .4, 4))
AS = act('AirStrike', .6, [                                 # turns over in the air, heel driven through sideways
    (0, AIR), (.09, dict(pel=(0, .25, -.1), rot=(20, -64, 8), head=(6, 0, 0), RF=(.4, 1.6, .2, 0), LF=(-.4, .9, -.4, 0), RA=A(-10, -10, ext=-.2, off=(-.1, 0, .4)), LA=A(-10, 0, ext=-.1, off=(-.1, 0, .4))), 'out'),
    (.15, dict(pel=(0, .2, .4), rot=(-26, 50, -20), head=(4, 0, 0), RF=(.2, 2.6, 3.4, 0), LF=(-.4, 1.2, -.4, 0), RA=A(130, -20, ext=.2), LA=A(20, 20, ext=0)), 'in'), (.20, dict(rot=(-30, 56, -24), RF=(.2, 2.75, 3.6, 0)), 'out'), (.34, {}, 'io'), (.6, AIR, 'io')], marks=[(.15, 'Hit'), (.36, 'ComboEnd')], lift=False)
SK = act('AirSpike', .7, [                                  # both fists locked overhead, whole body folds downward
    (0, AIR), (.12, dict(pel=(0, .35, 0), rot=(-30, 0, 0), head=(4, 0, 0), RA=A(180, 74, ext=.2, off=(-.35, .3, 0), blade=(180, -16)), LA=A(180, 74, ext=.2, off=(-.35, .3, 0), blade=(180, -16)), LF=(-.45, .5, -1.3, 0), RF=(.45, .7, -1.2, 0)), 'out'), (.17, {}, 'io'), (.187, dict(RA=A(0, 40, ext=.3, off=(-.35, .2, .3), blade=(0, -50)), LA=A(0, 40, ext=.3, off=(-.35, .2, .3), blade=(0, -50)), rot=(16, 0, 0)), 'lin'),
    (.22, dict(pel=(0, .2, .1), rot=(62, 0, 0), head=(50, 0, 0), RA=A(0, -52, ext=.4, off=(-.35, 0, .4), blade=(180, -38)), LA=A(0, -52, ext=.4, off=(-.35, 0, .4), blade=(180, -38)), LF=(-.5, 1.2, -1.6, 0), RF=(.5, .9, -1.5, 0)), 'lin'), (.27, dict(rot=(70, 0, 0)), 'out'), (.44, {}, 'io'), (.7, AIR, 'io')], marks=[(.22, 'Hit'), (.46, 'ComboEnd')], lift=False)
def jab(tw, r, l): return dict(rot=(20, tw, -.06 * tw), RA=r, LA=l)
FB = dict(pel=(0, -.75, .3), head=(-2, 0, 0), hilt=0, LF=(-.75, 0, 1.4, 8), RF=(.85, 0, -.9, 30)); jr = lambda e: A(-8, e, ext=.4, off=(-.1, .05, .35)); jl = jr
FL = loop('Flurry', .4, [(0, {**FB, **jab(34, jr(12), CL)}), (.1, {**jab(-34, CR, jl(4)), 'pel': (0, -.78, .34)}), (.2, {**jab(34, jr(-10), CL), 'pel': (0, -.75, .3)}), (.3, {**jab(-34, CR, jl(16)), 'pel': (0, -.78, .34)})], marks=[(0, 'Hit'), (.1, 'Hit'), (.2, 'Hit'), (.3, 'Hit')])

# ================ Kenjutsu
SHE = dict(pel=(0, -.95, 0), rot=(32, 34, -4), head=(-4, 0, 0), hilt=0, RA=A(-62, -48, ext=-.05, off=(-.1, .05, .8), blade=(-138, 6)), LA=A(80, -30, ext=0, off=(.1, 0, 0)), LF=(-.75, 0, .7, 10), RF=(.8, 0, -1.0, 30))
DC = act('DrawCut', .7, [                                   # hand to the hip, gone, blade already out on the far side
    (0, KGUARD), (.035, dict(hilt=0, LA=A(70, -30, off=(.1, 0, 0)), RA=A(-40, -32, ext=0, off=(-.1, 0, .75), blade=(-70, 40))), 'out'), (.08, SHE, 'out'), (.115, {}, 'io'), (.132, dict(rot=(28, 6, 0), RA=A(-46, -26, ext=.15, off=(-.1, .05, .8), blade=(-52, 4))), 'lin'), (.15, dict(pel=(.05, -.8, 1.0), rot=(24, -24, 4), RA=A(-24, -6, ext=.35, off=(-.05, .05, .4), blade=(64, 2)), LA=A(30, -40, ext=.1), RF=(.85, 0, 1.7, 15), LF=(-.7, 0, -.7, 25)), 'in'),
    (.20, dict(pel=(.12, -.86, 1.15), rot=(24, -70, 8), RA=A(80, 8, ext=.4, off=(.05, .1, 0), blade=(166, 6)), LA=A(24, -34, ext=.1)), 'out'), (.42, {}, 'io'), (.7, KGUARD, 'io')], marks=[(.15, 'Hit'), (.42, 'ComboEnd')], sword=True)
SPK = dict(pel=(0, -.75, .1), rot=(20, 0, 4), head=(2, 0, 0), hilt=0, RA=A(54, 0, ext=.35, off=(.05, .05, .1), blade=(142, 2)), LA=A(64, -20, ext=.15), LF=(-.75, 0, .75, 10), RF=(.85, .25, -.75, 25))
SS = act('SpinSlash', .85, [(0, KGUARD), (.12, dict(pel=(.08, -.9, -.1), rot=(26, -72, 6), hilt=0, RA=A(82, -8, ext=.1, blade=(168, 4)), LA=A(-10, 0, ext=0, off=(-.1, 0, .3)), RF=(.9, 0, -1.1, 50)), 'out'), (.155, turn(SPK, 30), 'in'), (.19, turn(SPK, 140), 'lin'), (.22, turn(SPK, 250), 'lin'),
    (.25, dict(pel=(0, -.85, .3), rot=(24, -6, 0), head=(0, 0, 0), RA=A(34, -4, ext=.35, off=(0, .05, .2), blade=(-14, 2)), LA=A(66, -16, ext=.15), LF=(-.8, 0, 1.2, 10), RF=(.9, 0, -.9, 25)), 'lin'), (.31, dict(rot=(28, 58, -8), RA=A(-40, -8, ext=.35, off=(-.1, 0, .4), blade=(-128, 4))), 'out'), (.52, {}, 'io'), (.85, KGUARD, 'io')], marks=[(.25, 'Hit'), (.54, 'ComboEnd')], sword=True)
RSP = dict(pel=(0, -.75, -.25), rot=(8, -62, 0), head=(2, 0, 0), hilt=0, RA=A(70, 14, ext=-.05, off=(.05, .1, 0), blade=(-20, 14)), LA=A(-4, 14, ext=.2, off=(-.1, .05, .35)), LF=(-.7, 0, 1.0, 5), RF=(.9, 0, -1.35, 55))
RS = act('RiposteStance', .75, [(0, KGUARD), (.07, {**RSP, 'pel': (0, -.82, -.3)}, 'out'), (.14, RSP, 'io'), (.60, dict(pel=(0, -.79, -.27)), 'io'), (.75, KGUARD, 'io')], marks=[(.05, 'Release'), (.60, 'ComboEnd')], sword=True)

# ================ Fuinjutsu
PS = act('PlaceSeal', .85, [                                # tag drawn past the face, palm nailed to the ground
    (0, GUARD), (.13, dict(pel=(0, -.6, 0), rot=(12, -40, 0), RA=A(10, 62, ext=.1, off=(-.1, .2, .2)), LA=A(-30, 0, ext=-.1, off=(-.1, 0, .4))), 'out'), (.18, {}, 'io'), (.25, dict(pel=(0, -1.1, .4), rot=(60, 14, 0), head=(20, 0, 0), RA=A(0, -72, ext=.15, off=(-.3, 0, .4)), LA=A(120, 0, ext=.15), LF=(-.95, 0, 1.4, 14), RF=(.95, 0, -1.1, 35)), 'in'),
    (.30, dict(pel=(0, -1.16, .42), rot=(63, 16, 0), RA=A(0, -72, ext=.05, off=(-.3, 0, .4))), 'out'), (.55, dict(head=(4, 0, 0)), 'io'), (.85, GUARD, 'io')], marks=[(.25, 'Release'), (.55, 'ComboEnd')])
PA = act('PalmSeal', .65, [                                 # right palm on the target, left hand clamps the wrist
    (0, GUARD), (.09, dict(pel=(.05, -.65, -.2), rot=(8, -66, 4), RA=A(20, 0, ext=-.2, off=(.1, .1, -.3), sp='t'), LA=A(-10, 10, ext=0, off=(-.1, .1, .3)), RF=(.85, 0, -1.1, 48)), 'out'), (.15, dict(pel=(-.05, -.8, .85), rot=(22, 36, -4), head=(-2, 0, 0), RA=A(-10, 2, ext=.4, off=(-.15, .1, .4)), LA=A(-52, -6, ext=.4, off=(-.2, .1, .7)), LF=(-.65, 0, 2.0, 6), RF=(.85, 0, -1.0, 18)), 'in'),
    (.20, dict(pel=(-.05, -.86, .95), rot=(25, 40, -4)), 'out'), (.40, {}, 'io'), (.65, GUARD, 'io')], marks=[(.15, 'Release'), (.40, 'ComboEnd')])
OS = act('OpenScroll', 1.0, [                               # both fists at the left hip, then the scroll is ripped open across the body
    (0, GUARD), (.17, dict(pel=(-.1, -.8, 0), rot=(24, 44, -6), head=(12, 20, 0), RA=A(-64, -28, ext=0, off=(-.15, 0, .5)), LA=A(4, -40, ext=-.1, off=(0, 0, .1)), LF=(-.8, 0, .95, 12), RF=(.85, 0, -.95, 25)), 'out'), (.22, {}, 'io'),
    (.30, dict(pel=(.1, -.7, .1), rot=(4, -34, 6), head=(-4, 0, 0), RA=A(76, 34, ext=.4, off=(.05, .2, 0)), LA=A(34, -34, ext=.35, off=(0, 0, .2))), 'in'), (.36, dict(rot=(0, -44, 8), RA=A(82, 38, ext=.45, off=(.05, .2, 0))), 'out'), (.68, {}, 'io'), (1.0, GUARD, 'io')], marks=[(.30, 'Release'), (.68, 'ComboEnd')])

# ================ Genjutsu: almost still; the stare does the work
GL_ = act('Glare', .65, [
    (0, P()), (.08, dict(pel=(0, -.35, -.15), rot=(14, -24, 0), head=(26, 0, 0), RA=A(4, -56, ext=0), LA=A(4, -56, ext=0)), 'out'), (.15, dict(pel=(0, -.38, .25), rot=(22, -20, 0), head=(-4, 0, -9), RA=A(40, -52, ext=.15, off=(.05, 0, 0)), LA=A(34, -54, ext=.15, off=(.05, 0, 0))), 'in'),
    (.20, dict(pel=(0, -.4, .3), rot=(24, -20, 0)), 'out'), (.42, {}, 'io'), (.65, GUARD, 'io')], marks=[(.15, 'Release'), (.42, 'ComboEnd')])
IC = act('IllusionCast', .95, [                             # seal before the face, then one slow open hand toward the victim
    (0, GUARD), (.12, dict(pel=(0, -.5, -.1), rot=(14, 0, 0), head=(16, 0, 0), RA=A(-34, 34, ext=-.1, off=(-.3, 0, .55)), LA=A(-34, 34, ext=-.1, off=(-.3, 0, .55))), 'out'), (.18, {}, 'io'), (.25, dict(pel=(0, -.45, .3), rot=(6, 34, -4), head=(-6, 0, -6), RA=A(-4, 12, ext=.4, off=(-.1, .15, .3)), LA=A(-44, 40, ext=-.1, off=(-.3, 0, .6)), LF=(-.6, 0, 1.4, 5)), 'in'),
    (.32, dict(rot=(8, 40, -5), RA=A(-4, 16, ext=.45, off=(-.1, .15, .3))), 'out'), (.65, dict(RA=A(-6, 22, ext=.45, off=(-.1, .15, .3))), 'io'), (.95, GUARD, 'io')], marks=[(.25, 'Release'), (.65, 'ComboEnd')])
def mel(t):                                                 # flute held out to the right of the mouth, slow sway, fingers as small arm lifts
    q = TAU * t / 2.4; s = S(q); f = S(4 * q)
    return dict(pel=(.09 * s, -.16 - .03 * C(2 * q), 0), rot=(6 + 2 * C(2 * q), -14 + 4 * s, 3 * s), head=(12 + 2 * S(2 * q), -10, 6 + 2 * s), hilt=0, RA=A(16, 30 + 1.5 * f, ext=-.1, off=(.05, .1, .2), sp='t'), LA=A(-58, 10 - 1.5 * f, ext=0, off=(-.15, -.05, .75), sp='t'), LF=(-.62, 0, .5, 10), RF=(.62, 0, -.45, 26))
ME = Anim('Melody', 2.4, loop=True, fn=mel)
def vic(t):                                                 # hands clamped on the head, knees giving, uneven jerks
    q = TAU * t / 1.8; j = .6 * S(3 * q) + .4 * S(5 * q + 1)
    return dict(pel=(.14 * S(q), -.75 - .06 * S(2 * q), -.1), rot=(32 + 4 * S(q + 1), 12 * S(q), 7 * S(q)), head=(38 + 3 * j, 14 * S(q - .6), 8 * j), hilt=0, RA=A(-10, 74 + 2 * j, ext=-.1, off=(-.05, .1, .35), sp='t'), LA=A(-10, 74 - 2 * j, ext=-.1, off=(-.05, .1, .35), sp='t'), LF=(-.8, 0, .85, 0), RF=(.85, 0, -.8, 10))
VI = Anim('GenjutsuVictim', 1.8, loop=True, fn=vic)

# ================ Medical
def heal(t):                                                # both palms over the wound, weight behind them, breath held
    q = TAU * t / 1.6; b = S(q)
    return dict(pel=(0, -.72 - .03 * b, .1), rot=(26 + 1.5 * b, -8, 0), head=(18, 0, 0), hilt=0, RA=A(-12, -14 + 1.5 * b, ext=.25, off=(-.15, .03 * b, .4)), LA=A(-12, -20 + 1.5 * S(q - .5), ext=.25, off=(-.15, .03 * b, .4)), LF=(-.8, 0, 1.0, 10), RF=(.85, 0, -.95, 28))
HT = Anim('HealTouch', 1.6, loop=True, fn=heal)
def kneel(t):                                               # one knee down, arms locked over the body on the floor
    q = TAU * t / 1.6; b = S(q)
    return dict(pel=(0, -1.12 - .02 * b, -.1), rot=(46 + 2 * b, -4, 0), head=(44, 0, 0), hilt=0, RA=A(-8, -58, ext=.1, off=(-.3, .05 * b, .35)), LA=A(-14, -58, ext=.1, off=(-.3, .05 * b, .35)), LF=(-.85, 0, .95, 14), RF=(.85, 0, -1.25, 25))
KN = Anim('KneelHeal', 1.6, loop=True, fn=kneel)

ANIMS = [KK, CH, LK, SP_, GT, GVV, CS, AS, SK, FL, DC, SS, RS, PS, PA, OS, GL_, IC, ME, VI, HT, KN]
