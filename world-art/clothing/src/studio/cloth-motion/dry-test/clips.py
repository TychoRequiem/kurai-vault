"""Our real animation clips (animations-r6/export) as leg and torso places for the dry test: python clips.py <animations-r6> <out.json>. Places in the space of the HumanoidRootPart, 120 a second."""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[1]); import r6
out = {}
for name in ('Walk2', 'Sprint3', 'Sweep', 'LaunchKick', 'Jump2', 'Fall2'):
    c = r6.Clip(f'{sys.argv[1]}/export/{name}.rbxmx'); n = max(int(round(c.length * 120)), 1); fr = []
    for i in range(n + 1):
        w = r6.fk(c.pose(min(c.length * i / n, c.length - 1e-6)), root=(r6.I3, np.zeros(3)))
        fr.append({p: [round(float(v), 5) for v in list(w[p][1]) + list(w[p][0].T.reshape(-1))] for p in ('Torso', 'Right Leg', 'Left Leg')})
    out[name] = {'length': c.length, 'loop': c.loop, 'frames': fr}
    print(name, round(c.length, 3), c.loop)
json.dump(out, open(sys.argv[2], 'w'))
