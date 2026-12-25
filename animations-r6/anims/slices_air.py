"""Katana in the air, draw cut and spin slash as real slices (KuraiAirSlices 2026-12-23). Same rule as slices.py: the handle never moves in the fist, the arm and body carry the cut.
Air: contact 0.20, length 0.50, next cut from 0.45 on. No floor: legs hang and scissor, the blade may go lower than the feet."""
from common import *
import numpy as np
from slices import Cut, S, D, L, F1, F2, F3, F4, G4, F5


class Air(Cut):
    def state(self, t): s = super().state(t); s['wp'] = (); return s


def air(name, keys): return act(name, .5, keys, sword=True, lift=False, cls=Air)


# 1 - down from the right shoulder to the left hip, legs scissor under the turn
A1 = air('KatanaA1', [
    (0, KGUARD),
    (.05, dict(pel=(.03, -.15, -.05), rot=(0, -48, 5), RA=D((8, 14), (60, 74), off=(-.15, .05, .3)), LF=(-.5, .45, .8, 0), RF=(.62, .5, -.8, 10))),
    (.10, dict(pel=(.06, .05, -.1), rot=(-10, -62, 8), head=(6, 5, 0), hilt=0, RA=S(*F1, -138, off=(-.05, .15, .1)), LA=L(15, -22, f=.3), LF=(-.5, .95, .7, 0), RF=(.55, .6, -1.0, 0))),
    (.14, dict(rot=(0, -46, 6), RA=S(*F1, -114, off=(-.05, .15, .2)))),
    (.17, dict(rot=(15, -10, 0), RA=S(*F1, -67, ext=.1, off=(-.05, .1, .3)), LF=(-.5, .75, 0, 0), RF=(.55, .75, -.3, 0))),
    (.20, dict(pel=(-.03, .05, .2), rot=(26, 24, -5), head=(4, 0, 0), RA=S(*F1, -8, ext=.2, off=(-.05, .05, .4)), LA=L(75, -45), LF=(-.5, .7, -.9, 0), RF=(.55, 1.0, .5, 0))),
    (.235, dict(rot=(31, 46, -8), RA=S(*F1, 12, ext=.2, off=(-.1, .05, .45)))),
    (.29, dict(pel=(-.05, .02, .25), rot=(32, 56, -9), RA=D((-62, -62), (-66, -6), ext=.15, off=(-.1, .05, .45)), LA=L(120, -48), LF=(-.5, .85, -1.2, 0), RF=(.55, 1.1, .7, 0))),
    (.36, dict(rot=(29, 54, -8), RA=D((-56, -64), (-82, -2), ext=.1, off=(-.1, .05, .45)))),
    (.44, dict(pel=(0, -.2, .1), rot=(17, 4, 0), RA=D((-40, -40), (-42, 48), off=(-.2, 0, .4)), LA=L(48, -42), LF=(-.52, .45, -.2, 2), RF=(.6, .55, -.2, 20))), (.5, KGUARD)])

# 2 - flat backhand left to right, the body opens and the knees change over
A2 = air('KatanaA2', [
    (0, KGUARD),
    (.05, dict(pel=(-.02, -.15, 0), rot=(12, 14, 0), RA=D((-34, -34), (-66, 32), off=(-.2, .1, .4)), LF=(-.52, .5, .4, 0), RF=(.6, .5, -.6, 10))),
    (.10, dict(pel=(-.06, .05, -.05), rot=(18, 58, -8), head=(5, -4, 0), hilt=0, RA=S(*F2, -122, off=(-.2, .1, .35)), LA=L(95, -48), LF=(-.5, .75, -.8, 0), RF=(.55, 1.0, .6, 0))),
    (.14, dict(rot=(17, 40, -6), RA=S(*F2, -104, off=(-.2, .1, .35)))),
    (.17, dict(rot=(14, -8, 0), RA=S(*F2, -62, ext=.1, off=(-.1, .1, .35)), LF=(-.5, .8, 0, 0), RF=(.55, .8, .1, 0))),
    (.20, dict(pel=(.03, .08, .15), rot=(11, -38, 4), head=(2, 2, 0), RA=S(*F2, -17, ext=.15, off=(0, .1, .3)), LA=L(65, -52), LF=(-.5, 1.1, .7, 0), RF=(.55, .65, -.9, 0))),
    (.235, dict(rot=(8, -54, 7), RA=S(*F2, 34, ext=.25, off=(.05, .1, .1)))),
    (.29, dict(pel=(.05, .05, .2), rot=(7, -70, 9), RA=S(*F2, 66, ext=.2, off=(.05, .1, 0)), LA=L(40, -48), LF=(-.5, 1.15, .9, 0), RF=(.55, .7, -1.1, 0))),
    (.36, dict(rot=(8, -70, 7), RA=S(*F2, 70, ext=.12, off=(.05, .1, 0)))),
    (.44, dict(pel=(0, -.2, .1), rot=(11, -44, 2), RA=D((36, -30), (66, 50), off=(-.12, 0, .3)), LA=L(42, -44), LF=(-.52, .5, .5, 2), RF=(.6, .5, -.6, 20))), (.5, KGUARD)])

# 3 - forehand right to left at the waist, thrown out long
A3 = air('KatanaA3', [
    (0, KGUARD),
    (.05, dict(pel=(.02, -.15, 0), rot=(8, -56, 3), RA=D((26, -14), (74, 48), off=(-.1, .1, .25)), LF=(-.5, .5, .7, 0), RF=(.62, .5, -.7, 10))),
    (.10, dict(pel=(.06, .05, -.1), rot=(8, -78, 4), head=(4, 6, 0), hilt=0, RA=S(*F3, -128, off=(0, .1, .1)), LA=L(20, -28, f=.2), LF=(-.5, 1.1, .8, 0), RF=(.55, .7, -.9, 0))),
    (.14, dict(rot=(12, -64, 4), RA=S(*F3, -112, off=(0, .1, .15)))),
    (.17, dict(rot=(19, -22, 3), RA=S(*F3, -68, ext=.1, off=(0, .1, .3)), LF=(-.5, .8, .1, 0), RF=(.55, .8, -.1, 0))),
    (.20, dict(pel=(-.03, .05, .25), rot=(25, 30, 0), head=(-4, 0, 0), RA=S(*F3, -14, ext=.25, off=(-.05, .1, .5)), LA=L(85, -38), LF=(-.5, .65, -1.1, 0), RF=(.55, 1.15, .7, 0))),
    (.235, dict(rot=(27, 56, -3), RA=S(*F3, 14, ext=.25, off=(-.1, .1, .55)))),
    (.29, dict(pel=(-.05, .02, .3), rot=(27, 66, -4), RA=D((-80, -52), (-64, 6), ext=.2, off=(-.1, .1, .55)), LA=L(125, -50), LF=(-.5, .8, -1.3, 0), RF=(.55, 1.2, .9, 0))),
    (.36, dict(rot=(25, 62, -4), RA=D((-70, -58), (-84, 4), ext=.12, off=(-.1, .1, .52)))),
    (.44, dict(pel=(0, -.2, .1), rot=(16, 6, 0), RA=D((-42, -38), (-44, 48), off=(-.2, 0, .4)), LA=L(48, -42), LF=(-.52, .45, -.2, 2), RF=(.6, .55, -.1, 20))), (.5, KGUARD)])

# 4 - rising backhand from the left knee to over the right shoulder, the body stretches up
A4 = air('KatanaA4', [
    (0, KGUARD),
    (.05, dict(pel=(-.02, -.2, 0), rot=(18, 18, -2), RA=D((-44, -46), (-72, 12), off=(-.2, .05, .4)), LF=(-.52, .6, .3, 0), RF=(.58, .6, -.4, 10))),
    (.10, dict(pel=(-.06, -.1, 0), rot=(27, 62, -8), head=(-4, -4, 0), hilt=0, RA=S(*G4, -112, off=(-.15, 0, .4)), LA=L(100, -50), LF=(-.5, 1.0, .4, 0), RF=(.55, 1.05, .5, 0))),
    (.14, dict(rot=(23, 42, -5), RA=S(*G4, -88, ext=.05, off=(-.15, 0, .4)))),
    (.17, dict(rot=(13, -4, 1), RA=S((0, 6), (.8, .6), -46, ext=.1, off=(-.1, .1, .35)), LF=(-.5, .75, .4, 0), RF=(.55, .7, -.1, 0))),
    (.20, dict(pel=(.03, .2, .15), rot=(1, -32, 5), head=(-6, 0, 0), RA=S(*F4, -14, ext=.15, off=(0, .2, .25)), LA=L(75, -52), LF=(-.5, .7, .4, 0), RF=(.55, .5, -.8, 0))),
    (.235, dict(rot=(-8, -48, 9), RA=S(*F4, 32, ext=.3, off=(.05, .3, .1)))),
    (.29, dict(pel=(.05, .35, .15), rot=(-12, -60, 10), head=(-12, 4, 0), RA=S(*F4, 58, ext=.3, off=(.05, .35, 0)), LA=L(55, -58), LF=(-.5, .75, .6, 0), RF=(.55, .5, -1.1, 0))),
    (.36, dict(rot=(-9, -58, 8), RA=S(*F4, 62, ext=.2, off=(.05, .3, 0)))),
    (.44, dict(pel=(0, -.1, .05), rot=(5, -44, 2), head=(0, 2, 0), RA=D((30, 8), (58, 72), off=(-.12, .1, .2)), LA=L(42, -44), LF=(-.52, .5, .5, 2), RF=(.6, .45, -.7, 20))), (.5, KGUARD)])

# 5 - the last one: knees up, blade behind the head, the whole body folds into the long cut to the lower left
A5 = air('KatanaA5', [
    (0, KGUARD),
    (.05, dict(pel=(0, 0, 0), rot=(-4, -40, 4), RA=D((10, 34), (62, 84), off=(-.15, .2, .2)), LF=(-.5, .7, .6, 0), RF=(.6, .7, -.6, 10))),
    (.10, dict(pel=(0, .3, -.1), rot=(-18, -42, 6), head=(12, 0, 0), hilt=0, RA=S(*F5, -146, ext=.05, off=(-.2, .3, .1)), LA=L(18, -8, f=.25), LF=(-.5, 1.4, .7, 0), RF=(.55, 1.2, -.5, 0))),
    (.14, dict(rot=(-13, -34, 5), RA=S(*F5, -124, ext=.05, off=(-.2, .3, .15)))),
    (.17, dict(pel=(0, .2, .1), rot=(10, -6, 1), RA=S(*F5, -72, ext=.15, off=(-.2, .2, .35)), LF=(-.5, 1.1, 0, 0), RF=(.55, 1.1, -.1, 0))),
    (.20, dict(pel=(0, .05, .25), rot=(33, 24, -4), head=(-8, 0, 0), RA=S(*F5, -14, ext=.25, off=(-.2, .1, .45)), LA=L(70, -42), LF=(-.52, .75, -1.0, 0), RF=(.57, .95, -.2, 0))),
    (.235, dict(rot=(39, 48, -7), RA=S(*F5, 6, ext=.25, off=(-.2, .1, .5)))),
    (.29, dict(pel=(-.05, 0, .3), rot=(41, 60, -8), head=(-12, 0, 0), RA=D((-58, -62), (-58, -6), ext=.2, off=(-.15, .1, .5)), LA=L(118, -48), LF=(-.52, .9, -1.4, 0), RF=(.57, 1.05, -.4, 0))),
    (.37, dict(rot=(38, 60, -8), RA=D((-54, -64), (-80, -3), ext=.15, off=(-.15, .1, .5)))),
    (.445, dict(pel=(0, -.2, .1), rot=(20, 6, 0), head=(0, 3, 0), RA=D((-42, -42), (-46, 46), off=(-.2, 0, .4)), LA=L(48, -42), LF=(-.52, .45, -.3, 2), RF=(.6, .5, -.3, 20))), (.5, KGUARD)])

# draw cut - hand back to the left hip, blade trailing behind it; one flat backhand on the step through
FD = ((0, 3), (1, .16))
DS = act('KatanaDC', .7, [
    (0, KGUARD),
    (.035, dict(pel=(-.03, -.65, 0), rot=(20, 8, -1), hilt=0, RA=D((-42, -40), (-78, 22), off=(-.2, .05, .45)), LA=L(60, -44))),
    (.08, dict(pel=(-.06, -.95, 0), rot=(30, 52, -6), head=(-4, 0, 0), RA=S(*FD, -128, off=(-.2, .05, .4)), LA=L(98, -48), LF=(-.75, 0, .7, 10), RF=(.8, 0, -1.0, 30))),
    (.112, dict(pel=(-.05, -.95, .15), rot=(29, 46, -5), RA=S(*FD, -112, off=(-.2, .05, .4)), RF=(.8, .3, .1, 20), LF=(-.73, .12, .3, 13))),
    (.132, dict(pel=(0, -.88, .6), rot=(26, 8, -1), RA=S(*FD, -66, ext=.1, off=(-.1, .1, .4)), RF=(.8, .25, 1.0, 16), LF=(-.72, .15, .02, 17))),
    (.15, dict(pel=(.05, -.82, 1.0), rot=(22, -28, 4), head=(-2, 0, 0), RA=S(*FD, -16, ext=.2, off=(0, .1, .3)), LA=L(66, -52), RF=(.85, 0, 1.7, 15), LF=(-.7, .06, -.2, 20))),
    (.18, dict(rot=(20, -52, 6), RA=S(*FD, 36, ext=.3, off=(.05, .12, .1)), LF=(-.7, 0, -.4, 24))),
    (.22, dict(pel=(.12, -.86, 1.15), rot=(20, -70, 8), RA=S(*FD, 68, ext=.25, off=(.05, .12, 0)), LA=L(40, -48))),
    (.42, dict(pel=(.11, -.84, 1.1), rot=(20, -72, 7), RA=S(*FD, 74, ext=.18, off=(.05, .1, 0))), 'io'),
    (.55, dict(pel=(.04, -.6, .5), rot=(14, -46, 2), head=(2, 3, 0), RA=D((40, -32), (72, 48), off=(-.12, 0, .3)), LA=L(44, -44), RF=(.78, 0, .9, 24), LF=(-.6, .38, .2, 10))), (.61, dict(LF=(-.55, 0, .95, 5), RF=(.74, .28, 0, 32))), (.7, KGUARD)],
    marks=[(.15, 'Hit'), (.42, 'ComboEnd')], sword=True, cls=Cut)

# spin - one full turn to the left behind the shoulder, the blade trails flat on a straight arm and meets the front at .25
FS = ((0, 2), (-1, -.04)); SPB = dict(pel=(0, -.75, .1), rot=(18, 0, 3), head=(0, 6, 0), hilt=0, LA=L(80, -34), LF=(-.75, 0, .75, 10), RF=(.85, .25, -.75, 25))
def sp(yaw, blade, **kw):
    """body turned to yaw, blade (world angle, + = left) flat round the body"""
    d = turn({**SPB, **kw}, yaw); c, s = np.cos(np.radians(yaw)), np.sin(np.radians(yaw)); a = S(*FS, blade - yaw, ext=kw.get('e', .2), off=(0, .1, .2))
    a['R'] = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]) @ a['R']; d['RA'] = a; d.pop('e', None); return d
SP = act('KatanaSP', .85, [
    (0, KGUARD),
    (.04, dict(pel=(.04, -.6, 0), rot=(16, -52, 4), RA=D((24, -14), (72, 44), off=(-.1, .1, .25)), LA=L(35, -34, f=.2), hilt=0)),
    (.085, dict(pel=(.08, -.88, -.1), rot=(22, -74, 5), head=(4, -34, 0), RA=S(*FS, -124, off=(0, .1, .1)), RF=(.9, 0, -1.1, 50))),
    (.11, sp(-30, -88)), (.14, sp(56, -4)), (.17, sp(146, 88)), (.20, sp(232, 184)), (.225, sp(300, 268)),
    (.25, dict(pel=(0, -.85, .3), rot=(24, 14, 0), head=(0, 0, 0), RA=S(*FS, -12, ext=.3, off=(0, .1, .4)), LA=L(85, -38), LF=(-.8, 0, 1.2, 10), RF=(.9, 0, -.9, 25))),
    (.285, dict(rot=(28, 50, -5), RA=S(*FS, 24, ext=.25, off=(-.1, .1, .5)))),
    (.355, dict(pel=(-.05, -.9, .4), rot=(29, 64, -7), RA=D((-80, -46), (-68, 4), ext=.2, off=(-.1, .1, .55)), LA=L(125, -50))),
    (.54, dict(pel=(-.04, -.88, .38), rot=(28, 64, -6), RA=D((-72, -54), (-84, 4), ext=.15, off=(-.1, .1, .52))), 'io'),
    (.69, dict(pel=(0, -.62, .2), rot=(17, 10, 0), head=(2, 3, 0), RA=D((-42, -38), (-46, 48), off=(-.2, 0, .4)), LA=L(50, -42))), (.85, KGUARD)],
    marks=[(.25, 'Hit'), (.54, 'ComboEnd')], sword=True, cls=Cut)

ANIMS = [A1, A2, A3, A4, A5, DS, SP]