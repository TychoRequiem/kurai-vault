import sys,importlib,numpy as np
import lib
S=importlib.import_module(sys.argv[1])
MN=['steel','brass','leather','cloth','mail','lacquer','cord','dark','cloth2','void','bone','edge_steel']
tot=0
for n in S.ORDER:
    q=lib.PIECES[n];v=np.array(q.v);t=sum(len(f)-2 for f in q.f);tot+=t*(2 if q.mirror else 1)
    assert len(q.uv)==len(q.f)==len(q.m) and np.isfinite(v).all(),n
    assert set(q.m)<=set(MN),set(q.m)
    P=np.random.default_rng(0).choice(v,3000)+0.001
    ids=np.random.default_rng(0).choice([MN.index(m) for m in set(q.m)],3000)
    o={k:np.zeros(3000,np.float32) for k in('h','black','gold','stitch','leatherize','paint_cord','paint_bone','edge','cav')};o['is']=lambda nm:(ids==MN.index(nm)).astype(float)
    for d in q.details:d(P,o)
    print(n,t,v.min(0).round(2),v.max(0).round(2))
print(sys.argv[1],'outfit',tot,'missing',set(lib.PIECES)-set(S.ORDER))