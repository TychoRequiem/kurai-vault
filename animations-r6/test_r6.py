"""python test_r6.py  - proves the joint maths and that the file round-trips."""
import numpy as np, os, tempfile
import r6
from r6 import rx, ry, rz, I3
Z = np.zeros(3); near = lambda a, b, e=1e-4: np.allclose(a, b, atol=e)

# 1. identity = the standing R6 pose
w = r6.fk({})
for part, pos in {'Torso': (0, 3, 0), 'Head': (0, 4.5, 0), 'Right Arm': (1.5, 3, 0), 'Left Arm': (-1.5, 3, 0),
                  'Right Leg': (.5, 1, 0), 'Left Leg': (-.5, 1, 0)}.items():
    assert near(w[part][1], pos) and near(w[part][0], I3), part
# 2. known Roblox behaviour: +90 deg about the shoulder's own Z raises the RIGHT arm forward, -90 the LEFT
#    (the stock Animate script drives both shoulders and hips on that Z axis)
hand = lambda w, p: w[p][0] @ np.array([0, -1, 0]) + w[p][1]
assert near(hand(r6.fk({'Right Shoulder': (rz(90), Z)}), 'Right Arm')[2], -1.5)
assert near(hand(r6.fk({'Left Shoulder': (rz(-90), Z)}), 'Left Arm')[2], -1.5)
# 3. solving a wanted part placement gives that placement back, with a twisted torso underneath
torso = (rx(-20) @ ry(35), np.array([.2, 2.7, -.3])); base = r6.fk({})['HumanoidRootPart']
pose = {'RootJoint': r6.transform_for('RootJoint', base, torso)}; want = {'Torso': torso}
for j, (p0, p1, *_r) in r6.JOINTS.items():
    if j == 'RootJoint': continue
    want[p1] = r6.mul(torso, (rx(40) @ rz(25), np.array([.5, .4, -.6]))); pose[j] = r6.transform_for(j, torso, want[p1])
got = r6.fk(pose)
for p in [q for q in want if q in r6.PARTS]: assert near(got[p][0], want[p][0]) and near(got[p][1], want[p][1]), p
# 4. a forward lean really moves the head forward (-Z); a forward aim really points the arm forward
import rig
c = rig.solve(rig.rest() | {'rot': r6.q_of(rx(-30))}); assert r6.fk(c)['Head'][1][2] < -.5
R, _ = rig.arm(rig.A(0, 0), +1, I3); assert near(R @ [0, -1, 0], [0, 0, -1])
R, _ = rig.arm(rig.A(90, 0), +1, I3); assert near(R @ [0, -1, 0], [1, 0, 0])
R, _ = rig.arm(rig.A(90, 0), -1, I3); assert near(R @ [0, -1, 0], [-1, 0, 0])
# 5. write -> read -> same pose, markers, loop, priority, absent joints stay absent
path = os.path.join(tempfile.gettempdir(), 'r6test.rbxmx'); arm = {k: v for k, v in pose.items() if 'Shoulder' in k}
r6.write_rbxmx(path, 'T', [(0, pose, [], 'Linear'), (.5, pose, ['Hit'], 'Linear')], True, 'Action')
k = r6.Clip(path); assert k.loop and k.priority == 'Action' and k.marks == [(.5, 'Hit')] and k.length == .5
g = r6.fk(k.pose(.25))
for p in [q for q in want if q in r6.PARTS]: assert near(g[p][0], want[p][0], 1e-3) and near(g[p][1], want[p][1], 1e-3), p
r6.write_rbxmx(path, 'T', [(0, arm, [], 'Linear')], False, 'Action'); assert set(r6.Clip(path).tracks) == set(arm)
os.remove(path); print('all rig tests pass')
