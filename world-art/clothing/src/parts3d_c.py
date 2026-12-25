"""Shoulder/upper-arm band with a blank plate; uses atlas A (headband cloth + plate). python parts3d_c.py"""
import os, numpy as np
from geo import *; from parts3d_a import *
from parts3d_a import ringgrid, legoff, LT
def armband():
    M = Mesh('ArmBand', 'Arm'); k = lambda t, o: legoff(t, o) * np.where((t % 4 > 2) & (t % 4 < 3), .55, 1)
    ro = [(.462, 0, 429), (.455, .034, 433), (.35, .042, 446), (.245, .034, 459), (.238, 0, 463)]
    ringgrid(M, .5, .5, LT, [(y, v) for y, _, v in ro], lambda t, y, j: k(t, ro[j][1]), lambda t: np.clip(t, 0, 4) * 160, None)
    M.box((.553, .35, 0), (.60, .245, .045), (844, 90, 176, 70), rot=rot_y(-90), taper=.95); return M.finish()
if __name__ == '__main__':
    R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); m = armband(); print(m.tris, [round(float(x), 4) for x in m.center]); glb([m], R + '/models/kurai_cloth_c.glb')