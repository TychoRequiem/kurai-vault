"""python legs.py NAME...  leg-to-leg box overlap over one cycle (+ = studs of overlap, - = gap), thigh out of torso, leg angle"""
import sys, numpy as np, build, rig, r6, render
build.load() if False else None
def obb(M): R, p = M; return R, p
def depth(A, B, h=(.5, 1., .5)):                            # separating axis test: smallest push that parts the boxes; negative = real gap along the best axis
    (Ra, a), (Rb, b) = A, B; h = np.array(h); ax = [*Ra.T, *Rb.T] + [np.cross(u, v) for u in Ra.T for v in Rb.T]; best = 9
    for n in ax:
        l = np.linalg.norm(n)
        if l < 1e-6: continue
        n = n / l; best = min(best, (h * abs(Ra.T @ n)).sum() + (h * abs(Rb.T @ n)).sum() - abs((b - a) @ n))
    return best
for nm in sys.argv[1:]:
    c = render.clip(nm); N = 60; d = []; th = []; an = []
    for i in range(N):
        P = c.pose(c.length * i / N * .9999); W = r6.fk(P); d.append(depth(W['Right Leg'], W['Left Leg'])); th.append(rig.thigh(P))
        for l in ('Right Leg', 'Left Leg'): an.append(np.degrees(np.arccos(np.clip(W[l][0][1, 1], -1, 1))))
    d = np.array(d); print(f'{nm:12s} legs overlap max {d.max():+.3f} at {d.argmax() / N:.2f} of cycle, mean {d.mean():+.3f}, frames >0.05: {(d > .05).sum() * 100 // N}%   thigh out {max(th):.2f}   max leg angle {max(an):.0f}')
