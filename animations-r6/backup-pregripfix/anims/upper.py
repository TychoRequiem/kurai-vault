"""Upper-body versions for states where the player can walk (the game lets you walk at full speed while blocking):
no leg poses, torso near standing height, so Walk/Idle legs show underneath. Arms and blade as in the full-body clips."""
from common import *
import guard_cast as gc, combat2 as c2

UP = ['RootJoint', 'Neck', 'Right Shoulder', 'Left Shoulder']
ST = dict(pel=(0, -.1, 0), LF=(-.6, 0, .4, 8), RF=(.6, 0, -.4, 20))

b0 = {**gc.BLK, **ST, 'rot': (8, -10, 0), 'head': (6, 2, 0)}
BU = Anim('BlockUpper', .8, [(0, b0), (.4, {**b0, 'rot': (10, -11, 0), 'LA': gc.BLA(2), 'RA': gc.BRA(2)}), (.8, b0)], loop=True, joints=UP)

k0 = {**c2.KB_, **ST, 'rot': (7, -14, 0)}
KU = Anim('KatanaBlockUpper', .8, [(0, k0), (.4, {**k0, 'rot': (9, -15, 0)}), (.8, k0)], loop=True, joints=UP, sword=True)

i0 = {**KGUARD, **ST, 'rot': (5, -16, 0)}
IU = Anim('KatanaIdleUpper', 1.6, [(0, i0, 'auto'), (.8, {**i0, 'rot': (6.5, -17, 0), 'RA': A(-24, -28, ext=-.12, off=(-.3, -.2, .3), blade=(-8, 60))}, 'auto'), (1.6, i0, 'auto')], prio='Idle', loop=True, joints=UP, sword=True)

ANIMS = [BU, KU, IU]