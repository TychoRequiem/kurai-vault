"""collision, lights and look of round two as one small png that Studio can read"""
import json, os, quays as Q
D = Q.D; d = json.load(open(D + '/exp/r2.json')); r = lambda v: [round(x, 2) if isinstance(x, float) else x for x in v]
Q.pack(D + '/exp/r2_data.png', dict(col={n: [r(c) for c in L] for n, L in d['col'].items()}, light={n: [r(p) for p in a.get('light', [])] for n, a in d['at'].items()}, pos={n: r(p[:3]) for n, p in d['pos'].items()}))
print({n: len(L) for n, L in d['col'].items()})
