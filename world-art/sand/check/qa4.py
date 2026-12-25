"""C2: real z-fighting (a sample of face A lies INSIDE a face of B, same plane, same direction). D2: slit under a house wall (low ray passes, ray 1.6 higher is stopped)."""
import sys,re
src=open(r'C:\Users\matvo\Documents\Claude Game\world-art\sand\check\qa3.py',encoding='utf8').read()
DO=''; head=src[:src.index("if 'A' in DO")] if "if 'A' in DO" in src else src[:src.index("if 'C' in DO")]
sys.argv=['qa3.py','-']; exec(head)
import numpy as np
from scipy.spatial import cKDTree
# --- C2
TT=[];NN=[];OO=[]
for k,p in enumerate(vis):
    t,_=tri(p); e=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); l=np.linalg.norm(e,axis=1); g=l>.02; TT.append(t[g].astype('f4')); NN.append((e[g]/l[g][:,None]).astype('f4')); OO.append(np.full(g.sum(),k,'i4'))
TT=np.concatenate(TT);NN=np.concatenate(NN);OO=np.concatenate(OO); print('tris',len(TT))
dd=np.round((TT[:,0]*NN).sum(1),2); rng=np.random.default_rng(1)
# group by quantised normal + plane distance (two shifts)
Z={}
nq=np.round(NN*200).astype(int)
for sh in (0,.5):
    key=np.char.add if 0 else None
    pd=np.floor(((TT[:,0]*NN).sum(1))/.03+sh).astype(np.int64); cell=np.floor(TT.mean(1)/6+sh).astype(np.int64)
    h=(nq[:,0]*73856093)^(nq[:,1]*19349663)^(nq[:,2]*83492791)^(pd*2654435761)
    o=np.argsort(h,kind='stable'); hs=h[o]; b=np.flatnonzero(np.r_[True,hs[1:]!=hs[:-1],True])
    for s,e in zip(b[:-1],b[1:]):
        if e-s<2 or e-s>4000: continue
        ix=o[s:e]
        if (OO[ix]==OO[ix[0]]).all(): continue
        c=TT[ix].mean(1); r=np.linalg.norm(TT[ix]-c[:,None],axis=2).max(1)
        for u in range(len(ix)):
            j=np.flatnonzero((OO[ix]!=OO[ix[u]])&(np.linalg.norm(c-c[u],axis=1)<r+r[u]))
            if len(j)==0: continue
            a=TT[ix[u]]; w=rng.dirichlet((1,1,1),12); P=w@a; n=NN[ix[u]]
            for v in j:
                t=TT[ix[v]]
                if abs(((t-a[0])@n)).max()>.012: continue
                s0=np.cross(t[1]-t[0],P-t[0])@n; s1=np.cross(t[2]-t[1],P-t[1])@n; s2=np.cross(t[0]-t[2],P-t[2])@n; m=((s0>1e-3)&(s1>1e-3)&(s2>1e-3))|((s0<-1e-3)&(s1<-1e-3)&(s2<-1e-3))
                if m.any():
                    ar=np.linalg.norm(np.cross(a[1]-a[0],a[2]-a[0]))/2*m.mean(); q=tuple(sorted((int(OO[ix[u]]),int(OO[ix[v]])))); Z.setdefault(q,{})[int(ix[u])]=(ar,P[m][0])
R={}
for (a,b),d in Z.items():
    ar=sum(x[0] for x in d.values()); k=(vis[a][3]+'/'+vis[a][4],vis[b][3]+'/'+vis[b][4]); bst=max(d.values(),key=lambda x:x[0]); R.setdefault(k,[]).append((round(float(ar),2),f(bst[1]),vis[a][1]))
for k,v in sorted(R.items(),key=lambda z:-sum(x[0] for x in z[1]))[:50]: print('C2',k,len(v),'area %.2f'%sum(x[0] for x in v),max(v)[:2])
# --- D2
import world,json
S=r'C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\sand'
W=world.World(S); keep=np.array([n.startswith(('Buildings/','Walls/','Landmarks/')) for n in W.n]); m=keep[W.i]; m&=(W.t[:,:,1].min(1)<306); W.t=W.t[m];W.i=W.i[m];W.e1=W.e1[m];W.e2=W.e2[m]; out=[]
for p in vis:
    if p[1] not in('Buildings','Walls') or not p[4].startswith('adobe') or p[3].startswith(('in_','lin_')): continue
    t,_=tri(p); v=t.reshape(-1,3)
    if v[:,1].min()>302: continue
    c=(v.min(0)+v.max(0))/2; rad=np.linalg.norm((v-c)[:,[0,2]],axis=1).max()+1; bad=[]
    for i in range(48):
        a=2*np.pi*i/48; d=np.array([-np.cos(a),0,-np.sin(a)]); s=c-d*rad
        hi=W.ray([s[0],302.6,s[2]],list(d),rad)
        if not hi: continue
        h=np.array(hi[1]); g=float(ground(np.array([h[0]]),np.array([h[2]]))[0])
        if not 298<g<302: continue
        back=h-d*2.0; lo=W.ray([back[0],g+.12,back[2]],list(d),6)
        if (not lo) or np.linalg.norm(np.array(lo[1])-np.array([back[0],g+.12,back[2]]))>4.2: bad.append(f(h))
    if bad: out.append((len(bad),p[3],bad[:3]))
for x in sorted(out,reverse=True,key=lambda z:z[0])[:40]: print('D2',x)
