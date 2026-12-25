"""Katana string as real slices (KuraiSlices 2026-12-23). The handle NEVER moves in the fist: blade square to the forearm, edge along the knuckles (Grip = identity).
So the arm carries the whole cut. Arm keys live in character space, which makes every stretch between two keys one clean arc of the tip.
  S(face, go, th)  cut plane: face = (az, el) where the blade points in the middle of the cut, go = (right, up) which way it travels, th = degrees past that middle
  D(arm, blade)    free: (az, el) of the forearm and of the blade; az 0 = ahead, + = right, - = left"""
from common import *
import rig, r6
from rig import vec, q_of, m_of, I3, Y


def frame_(a, b): b = b - (b @ a) * a; b = b / np.linalg.norm(b); return np.stack([np.cross(b, -a), -a, -b], 1)
def S(face, go, th, ext=0, off=(0, 0, 0)):
    f = vec(*face, 1); r = np.cross(f, Y); r /= np.linalg.norm(r); u = np.cross(r, f); g = go[0] * r + go[1] * u; g /= np.linalg.norm(g); t = np.radians(th)
    return dict(R=frame_(np.cos(t) * g - np.sin(t) * f, np.cos(t) * f + np.sin(t) * g), ext=ext, off=off)
def D(a, b, ext=0, off=(0, 0, 0)): return dict(R=frame_(vec(*a, 1), vec(*b, 1)), ext=ext, off=off)


def L(az, el, f=.1): return A(az, el, ext=0, off=(.05, 0, f), sp='t')      # the free arm, in torso space: 0 = ahead of the chest, 90 = out to the side


class Cut(Anim):
    fixed = True
    def conv(self, ch, v, t):
        if ch == 'RA':
            Rt = m_of(self.tr['rot'](t))
            if isinstance(v, np.ndarray): return np.r_[q_of(Rt @ m_of(v[:4])), v[4:7], 0]
            if 'R' not in v: v = dict(R=Rt @ rig.arm(v, 1, Rt)[0], ext=v['ext'], off=v['off'])
            o = v['off']; return np.r_[q_of(v['R']), o[0], o[1], -o[2], v['ext']]
        return super().conv(ch, v, t)
    def state(self, t):
        s = super().state(t); v = s['RA']; R = m_of(s['rot']).T @ m_of(v[:4]); s['RA'] = np.r_[q_of(R), v[4:7] + R @ np.array([0, -v[7], 0])]; s['wp'] = (5.3,); return s


MK = [(.20, 'Hit'), (.45, 'ComboEnd')]; END = 42 / 60

# 1 - from the right shoulder down to the left hip
F1 = ((-4, 6), (-.78, -.63))
N1 = Cut('KatanaS1', END, [
    (0, KGUARD),
    (.05, dict(RA=D((8, 14), (60, 74), off=(-.15, .05, .3)))),
    (.10, dict(pel=(.08, -.5, -.3), rot=(-4, -60, 8), head=(6, 5, 0), hilt=.5, RA=S(*F1, -138, off=(-.05, .15, .1)), LA=L(15, -22, f=.3), LF=(-.55, .28, 1.1, 5), RF=(.75, 0, -.95, 50))),
    (.14, dict(pel=(.06, -.52, -.05), rot=(4, -46, 6), RA=S(*F1, -116, off=(-.05, .15, .2)), LF=(-.52, .2, 1.4, 5))),
    (.17, dict(RA=S(*F1, -68, ext=.1, off=(-.05, .1, .3)), rot=(16, -10, 0))),
    (.20, dict(pel=(-.05, -.6, .65), rot=(24, 24, -5), head=(4, 0, 0), hilt=0, RA=S(*F1, -8, ext=.2, off=(-.05, .05, .4)), LA=L(75, -45), LF=(-.45, 0, 2.0, 5), RF=(.72, 0, -.95, 25))),
    (.235, dict(RA=S(*F1, 12, ext=.2, off=(-.1, .05, .45)), rot=(29, 46, -8))),
    (.30, dict(pel=(-.1, -.68, .8), rot=(30, 58, -9), RA=D((-62, -66), (-66, -6), ext=.15, off=(-.1, .05, .45)), LA=L(125, -50))),
    (.38, dict(pel=(-.1, -.66, .76), rot=(29, 60, -9), RA=D((-58, -70), (-82, -4), ext=.12, off=(-.1, .05, .45)))),
    (.45, dict(pel=(-.05, -.6, .55), rot=(24, 52, -6), RA=D((-52, -68), (-84, 2), ext=.05, off=(-.1, .05, .45)), LA=L(105, -48), LF=(-.45, 0, 2.0, 5), RF=(.72, 0, -.95, 25), hilt=0)),
    (.56, dict(rot=(16, 6, 0), RA=D((-40, -40), (-40, 50), off=(-.2, 0, .4)), LF=(-.5, .2, 1.4, 5), RF=(.7, .06, -.95, 36))), (END, KGUARD)], marks=MK, sword=True)

# 2 - one-hand backhand, flat, opening the body from left to right
F2 = ((0, 5), (1, .1))
N2 = Cut('KatanaS2', END, [
    (0, N1.state(.45)),
    (.05, dict(RA=D((-38, -42), (-112, 6), ext=0, off=(-.15, .1, .4)))),
    (.10, dict(hilt=0, pel=(-.15, -.7, .5), rot=(22, 62, -8), head=(5, -4, 0), RA=S(*F2, -122, off=(-.2, .1, .35)), LA=L(95, -48), RF=(.65, .2, -.7, 0))),
    (.14, dict(pel=(-.1, -.68, .7), rot=(21, 40, -6), RA=S(*F2, -104, off=(-.2, .1, .35)), RF=(.6, .25, .2, 0))),
    (.17, dict(RA=S(*F2, -62, ext=.1, off=(-.1, .1, .35)), rot=(18, -10, 0))),
    (.20, dict(pel=(.05, -.58, 1.1), rot=(15, -38, 4), head=(2, 2, 0), RA=S(*F2, -17, ext=.15, off=(0, .1, .3)), LA=L(65, -52), RF=(.75, 0, 1.0, 25), LF=(-.5, 0, 2.0, -8))),
    (.235, dict(RA=S(*F2, 34, ext=.25, off=(.05, .1, .1)), rot=(11, -54, 7))),
    (.28, dict(pel=(.14, -.62, 1.2), rot=(10, -72, 9), RA=S(*F2, 64, ext=.2, off=(.05, .1, 0)), LA=L(40, -48))),
    (.33, dict(pel=(.14, -.6, 1.15), rot=(10, -76, 8), RA=S(*F2, 74, ext=.15, off=(.05, .1, 0)))),
    (.45, dict(hilt=0, pel=(.08, -.56, .9), rot=(12, -66, 5), RA=D((112, -36), (94, 5), ext=.05, off=(0, .1, .05)), LA=L(38, -50), RF=(.75, 0, 1.0, 25), LF=(-.5, 0, 2.0, -8))),
    (.56, dict(pel=(.03, -.5, .45), rot=(12, -44, 2), RA=D((42, -34), (74, 48), off=(-.12, 0, .3)), RF=(.75, .25, 0, 35), LF=(-.52, 0, 2.0, 0))), (.62, dict(LF=(-.53, .15, 1.5, 3), RF=(.7, 0, -.95, 42))), (END, KGUARD)], marks=MK, sword=True)

# 3 - deep lunge, flat waist-high cut from right to left
F3 = ((0, 3), (-1, -.22))
N3 = Cut('KatanaS3', END, [
    (0, N2.state(.45)),
    (.05, dict(RA=D((62, -58), (106, 8), off=(0, .1, .1)))),
    (.10, dict(hilt=0, pel=(.1, -.62, .1), rot=(12, -80, 4), head=(4, 6, 0), RA=S(*F3, -128, ext=0, off=(0, .1, .1)), LA=L(20, -28, f=.2), LF=(-.5, .22, 1.8, 0), RF=(.8, .2, .1, 45))),
    (.14, dict(pel=(.08, -.66, .25), rot=(17, -66, 4), RA=S(*F3, -112, ext=0, off=(0, .1, .15)), LF=(-.5, .2, 1.95, 0), RF=(.8, 0, -.7, 48))),
    (.17, dict(RA=S(*F3, -68, ext=.1, off=(0, .1, .3)), rot=(25, -22, 3))),
    (.20, dict(pel=(-.05, -.74, 1.2), rot=(31, 30, 0), head=(-6, 0, 0), RA=S(*F3, -14, ext=.25, off=(-.05, .1, .5)), LA=L(85, -38), LF=(-.45, 0, 2.6, 5), RF=(.75, 0, -.7, 5))),
    (.235, dict(RA=S(*F3, 14, ext=.25, off=(-.1, .1, .55)), rot=(33, 58, -3))),
    (.28, dict(pel=(-.06, -.8, 1.4), rot=(33, 68, -4), RA=D((-84, -50), (-62, 6), ext=.2, off=(-.1, .1, .55)), LA=L(128, -50))),
    (.36, dict(pel=(-.06, -.78, 1.34), rot=(32, 70, -4), RA=D((-76, -62), (-84, 4), ext=.15, off=(-.1, .1, .55)))),
    (.45, dict(hilt=0, pel=(0, -.68, 1.0), rot=(26, 60, -3), head=(0, 2, 0), RA=D((-60, -60), (-94, 0), ext=.05, off=(-.1, .1, .5)), LA=L(110, -46), LF=(-.45, 0, 2.6, 5), RF=(.75, 0, -.7, 5))),
    (.55, dict(pel=(0, -.55, .5), rot=(16, 10, 0), RA=D((-42, -36), (-50, 52), off=(-.2, 0, .4)), LF=(-.5, .25, 1.7, 5), RF=(.75, 0, -.7, 15))), (.61, dict(LF=(-.55, 0, .95, 5), RF=(.72, .12, -.85, 30))), (END, KGUARD)], marks=MK, sword=True)

# 4 - rising backhand from low left to high right, stepping through and up on the toes
F4, G4 = ((0, 8), (.66, .75)), ((0, 2), (.94, .34))
N4 = Cut('KatanaS4', END, [
    (0, N3.state(.45)),
    (.09, dict(hilt=0, pel=(-.1, -.9, .85), rot=(31, 66, -8), head=(-4, -4, 0), RA=S(*G4, -112, ext=0, off=(-.15, 0, .4)), LA=L(100, -50), LF=(-.5, 0, 2.6, 0), RF=(.75, .2, -.4, 5))),
    (.14, dict(pel=(-.05, -.88, 1.0), rot=(27, 42, -5), RA=S(*G4, -88, ext=.05, off=(-.15, 0, .4)), RF=(.7, .3, .4, 0))),
    (.17, dict(RA=S((0, 6), (.8, .6), -46, ext=.1, off=(-.1, .1, .35)), rot=(17, -4, 1))),
    (.20, dict(pel=(.05, -.42, 1.45), rot=(5, -32, 5), head=(-6, 0, 0), RA=S(*F4, -14, ext=.15, off=(0, .2, .25)), LA=L(75, -52), RF=(.72, 0, 1.0, 20), LF=(-.5, 0, 2.45, -5))),
    (.235, dict(RA=S(*F4, 32, ext=.3, off=(.05, .3, .1)), rot=(-6, -48, 9))),
    (.28, dict(pel=(.1, -.12, 1.55), rot=(-10, -60, 10), head=(-12, 4, 0), RA=S(*F4, 58, ext=.3, off=(.05, .35, 0)), LA=L(55, -58), RF=(.72, .08, 1.0, 20), LF=(-.5, .1, 2.35, -5))),
    (.36, dict(pel=(.1, -.16, 1.5), rot=(-9, -62, 9), RA=S(*F4, 66, ext=.25, off=(.05, .35, 0)), LF=(-.5, .06, 2.35, -5), RF=(.72, .04, 1.0, 20))),
    (.45, dict(hilt=0, pel=(.06, -.4, 1.2), rot=(2, -54, 6), head=(-2, 0, 0), RA=D((98, 24), (50, 66), ext=.1, off=(0, .25, 0)), LA=L(42, -48), LF=(-.5, 0, 2.35, 0), RF=(.72, 0, 1.0, 22))),
    (.56, dict(pel=(0, -.52, .5), rot=(9, -40, 1), RA=D((14, 6), (60, 76), off=(-.2, .1, .3)), LF=(-.52, .2, 1.5, 5), RF=(.7, .22, 0, 34))), (.62, dict(LF=(-.55, 0, .95, 5), RF=(.7, .1, -.7, 40))), (END, KGUARD)], marks=MK, sword=True)

# 5 - finisher: a hop with the blade behind the head, then the long two-hand cut from high right to low left, held in a deep lunge
F5 = ((-2, 4), (-.5, -.87))
N5 = Cut('KatanaS5', 54 / 60, [
    (0, N4.state(.45)),
    (.07, dict(pel=(.03, -.1, .95), rot=(-10, -46, 4), head=(4, 0, 0), hilt=0, RA=D((52, 52), (140, 36), ext=.05, off=(-.1, .25, .1)), LA=L(18, -8, f=.25), LF=(-.5, .3, 1.5, 5), RF=(.7, .2, .2, 20))),
    (.13, dict(pel=(0, .3, 1.0), rot=(-16, -38, 5), head=(12, 0, 0), RA=S(*F5, -146, ext=.05, off=(-.2, .3, .1)), LF=(-.52, .7, 1.4, 5), RF=(.7, .45, -.5, 20))),
    (.155, dict(pel=(0, .15, 1.1), rot=(-4, -28, 3), RA=S(*F5, -116, ext=.05, off=(-.2, .3, .2)))),
    (.18, dict(pel=(0, -.35, 1.2), rot=(18, 0, 0), hilt=.4, RA=S(*F5, -62, ext=.15, off=(-.2, .2, .35)), LF=(-.6, .3, 2.0, 5), RF=(.76, .1, -.8, 28))),
    (.20, dict(pel=(0, -.78, 1.3), rot=(32, 22, -3), head=(-8, 0, 0), hilt=.8, RA=S(*F5, -14, ext=.25, off=(-.2, .1, .45)), LA=L(60, -40), LF=(-.65, 0, 2.5, 8), RF=(.8, 0, -.9, 35))),
    (.225, dict(RA=S(*F5, 3, ext=.25, off=(-.2, .1, .5)), rot=(37, 44, -6), hilt=.35)),
    (.27, dict(pel=(-.05, -.92, 1.45), rot=(38, 62, -8), head=(-12, 0, 0), hilt=0, RA=D((-58, -62), (-58, -6), ext=.2, off=(-.15, .1, .5)), LA=L(115, -48))),
    (.36, dict(hilt=0, pel=(-.05, -.9, 1.42), rot=(37, 67, -8), RA=D((-54, -66), (-84, -4), ext=.18, off=(-.15, .1, .5)), LA=L(128, -50))),
    (.50, dict(hilt=0, pel=(-.05, -.88, 1.36), rot=(35, 66, -7), RA=D((-52, -66), (-90, -2), ext=.15, off=(-.15, .1, .5)), LF=(-.65, 0, 2.5, 8), RF=(.8, 0, -.9, 35))),
    (.64, dict(pel=(0, -.72, .9), rot=(25, 26, -2), head=(0, 4, 0), RA=D((-46, -46), (-70, 30), off=(-.2, 0, .45)), LA=L(70, -48), LF=(-.62, 0, 2.5, 8), RF=(.8, 0, -.9, 38), hilt=.2)),
    (.76, dict(LF=(-.58, .22, 1.7, 6), RF=(.75, 0, -.92, 40), hilt=1)), (54 / 60, KGUARD)], marks=[(.20, 'Hit'), (.60, 'ComboEnd')], sword=True)

# heavy - long coil over the right shoulder, one full-body diagonal cut (body and feet of the old one)
FH = ((-3, 5), (-.62, -.78)); WIDE = dict(LF=(-.65, 0, 1.1, 8), RF=(.8, 0, -1.15, 38))
NH = act('KatanaSH', 1.0, [
    (0, KGUARD), (.07, dict(RA=D((18, 22), (70, 68), off=(-.1, .1, .2)))),
    (.15, dict(pel=(.1, -.55, -.4), rot=(2, -68, 8), hilt=0, RA=S(*FH, -140, off=(0, .2, 0)), LA=L(15, -22, f=.3), RF=(.8, 0, -1.4, 55))),
    (.36, dict(pel=(.14, -.78, -.62), rot=(4, -84, 11), RA=S(*FH, -154, off=(0, .25, 0)), LF=(-.55, 0, 1.2, 5)), 'io'), (.395, dict(pel=(.08, -.72, -.2), rot=(9, -62, 8), RA=S(*FH, -122, off=(0, .2, .1)), LF=(-.52, .25, 1.6, 5))),
    (.42, dict(pel=(.0, -.7, .45), rot=(20, -18, 0), RA=S(*FH, -72, ext=.1, off=(0, .15, .3)), LA=L(48, -36, f=.2), LF=(-.5, .22, 2.1, 5))),
    (.45, dict(pel=(-.06, -.7, 1.1), rot=(29, 24, -6), head=(-2, 0, 0), RA=S(*FH, -10, ext=.25, off=(-.05, .1, .45)), LA=L(80, -42), LF=(-.5, 0, 2.6, 8), RF=(.75, 0, -.62, 10))),
    (.485, dict(RA=S(*FH, 8, ext=.25, off=(-.1, .1, .5)), rot=(34, 50, -9))),
    (.55, dict(pel=(-.1, -.8, 1.3), rot=(35, 64, -11), RA=D((-62, -64), (-62, -6), ext=.2, off=(-.12, .1, .5)), LA=L(125, -50))), (.68, dict(pel=(-.1, -.78, 1.24), rot=(34, 64, -10), RA=D((-56, -68), (-84, -4), ext=.15, off=(-.12, .1, .5))), 'io'),
    (.82, dict(pel=(0, -.6, .7), rot=(20, 16, -3), RA=D((-42, -42), (-55, 42), off=(-.2, 0, .4)), LA=L(60, -48))), (1.0, KGUARD)], marks=[(.45, 'Hit'), (.70, 'ComboEnd')], sword=True, cls=Cut)

# answer after a parry - backhand out of the block, the blade already lies across the body
FC = ((0, 12), (1, .1)); KB_ = {**KGUARD, 'pel': (0, -.58, -.15), 'rot': (14, -22, 0), 'head': (6, 4, 0), 'hilt': 0, 'RA': A(4, 4, ext=.05, off=(-.1, 0, .45), blade=(-88, 24)), 'LA': A(-14, 22, ext=.1, off=(-.05, 0, .45)), **WIDE}
NC = act('KatanaSC', .45, [
    (0, KB_), (.05, dict(pel=(.05, -.6, .4), rot=(8, -10, 0), head=(2, 0, 0), RA=S(*FC, -8, ext=.2, off=(0, .15, .3)), LA=L(60, -45), LF=(-.55, 0, 1.4, 5))),
    (.10, dict(rot=(5, -40, 5), RA=S(*FC, 62, ext=.2, off=(.05, .15, .1)))), (.22, dict(rot=(6, -44, 5), RA=S(*FC, 68, ext=.15, off=(.05, .15, .1))), 'io'),
    (.34, dict(RA=D((20, -10), (60, 66), off=(-.15, 0, .3)))), (.45, KGUARD)], prio='Action2', marks=[(.05, 'Hit')], sword=True, cls=Cut)

ANIMS = [N1, N2, N3, N4, N5, NH, NC]

def report(a, every=False):
    """the blade measured on the exported file: along = stab share of the tip's movement, edge = slice share"""
    import render
    c = render.clip(a.name); n = round(c.length * 60); W = [r6.fk(c.pose(min(i / 60, c.length - 1e-6))) for i in range(n + 1)]; P = [w['Grip'][1] + w['Grip'][0] @ np.array([0, 0, -5.2]) for w in W]
    for i in range(0, n + 1) if every else range(5, 20):
        i0, i1 = max(0, i - 1), min(n, i + 1); v = (P[i1] - P[i0]) * 60 / (i1 - i0); s = np.linalg.norm(v); R = W[i]['Grip'][0]; b, e = -R[:, 2], -R[:, 1]; u = v / max(s, 1e-6)
        print(f'{i / 60:.3f} along {u @ b:+.2f} edge {u @ e:+.2f} sp {s:4.0f} tip {P[i][0]:5.1f} {P[i][1]:5.1f} {P[i][2]:5.1f}' + (' <- hit' if i == 12 else ''))
