"""prep: unique meshes (from glb) -> shells, instances -> binary for shells.js.  usage: prep.py <workdir>"""
import sys,os,pickle,json,re,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
S=sys.argv[1]; M=pickle.load(open(S+'/meshes.pkl','rb'))
V=[];T=[];H=[];idx={};vo=to=0
def add(key,P,F):
    global vo,to
    _,w=np.unique(P.round(3),axis=0,return_inverse=True); w=w.ravel(); F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])]; n=w.max()+1; a=w[F]
    g=coo_matrix((np.ones(len(F)*2),(np.r_[a[:,0],a[:,1]],np.r_[a[:,1],a[:,2]])),(n,n)); _,l=connected_components(g,directed=False); sh=l[a[:,0]]; u,sh=np.unique(sh,return_inverse=True); o=np.argsort(sh,kind='stable')
    V.append(P.astype('<f4'));T.append(F[o].astype('<i4'));H.append(sh[o].astype('<i4')); idx[key]=[vo,len(P),to,len(F),int(len(u))]; vo+=len(P);to+=len(F)
for i,(m,f,n,P,F) in M.items():
    e=np.ptp(P,axis=0); c=(P.max(0)+P.min(0))/2; add(i,(P-c)*[-1,1,-1]/np.where(e<1e-6,1,e),F)
B=np.array([[x,y,z] for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)]); Q=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
add('Part.Block',B,np.array([t for a,b,c,d in Q for t in((a,b,c),(a,c,d))]))
W=np.array([[x,y,z] for x in(-.5,.5) for y,z in((-.5,-.5),(-.5,.5),(.5,.5))]); add('WedgePart',W,np.array([(0,1,2),(3,5,4),(0,3,4),(0,4,1),(1,4,5),(1,5,2),(0,2,5),(0,5,3)]))
a=np.linspace(0,2*np.pi,25)[:-1]; C=np.array([[x,.5*np.cos(q),.5*np.sin(q)] for x in(-.5,.5) for q in a]+[[-.5,0,0],[.5,0,0]]); F=[]
for i in range(24): j=(i+1)%24; F+=[(i,j,24+j),(i,24+j,24+i),(48,j,i),(49,24+i,24+j)]
add('Part.Cylinder',C,np.array(F)); add('Part.Ball',C,np.array(F))
np.concatenate(V).tofile(S+'/v.bin');np.concatenate(T).tofile(S+'/t.bin');np.concatenate(H).tofile(S+'/h.bin')
R=[];last=None;bad={}
for i in range(1,30):
    p=f'{S}/parts_{i}.txt'
    if not os.path.exists(p): break
    for l in open(p,encoding='utf-8-sig'):
        q=l.rstrip('\n').split('|')
        if len(q)<12: continue
        r=last if q[7]=='~' else list(map(float,q[7].split(','))); last=r
        if q[5] not in idx: bad[q[5]]=bad.get(q[5],0)+1; continue
        R.append([int(q[0]),q[1],int(q[2]),q[3],q[4],q[5],list(map(float,q[6].split(','))),r,list(map(float,q[8].split(','))),int(q[9]),int(q[10]),q[11]])
json.dump(dict(idx=idx,parts=R),open(S+'/inst.json','w')); print('unique',len(idx),'verts',vo,'tris',to,'instances',len(R),'unknown',bad,'world tris',sum(idx[r[5]][3] for r in R if not r[10]),'shells',sum(idx[r[5]][4] for r in R if not r[10]))
A="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&()*+,-/:;<=>?@[]^_{}"; D={c:i for i,c in enumerate(A)}; N=len(A)
def grid(f):
    G=[]
    for l in open(f,encoding='utf-8-sig').read().split('\n'):
        if not l: continue
        r=[];i=0;q=None
        while i<len(l):
            c=l[i]
            if c=='.': r.append(np.nan);q=None
            elif c=='!': q=D[l[i+1]]*N+D[l[i+2]];i+=2;r.append(250+q/20)
            else: q+=D[c]-43;r.append(250+q/20)
            i+=1
        G.append(r)
    return np.array(G,dtype='<f4')
a=np.concatenate([grid(S+'/g_a.txt'),grid(S+'/g_b.txt')]);c=grid(S+'/g_c.txt');print('ground',a.shape,c.shape,np.isnan(a).sum()); a.tofile(S+'/ga.bin');c.tofile(S+'/gc.bin')
json.dump(dict(a=[2160,23610,2,a.shape[1],a.shape[0]],c=[1980,23430,6,c.shape[1],c.shape[0]]),open(S+'/g.json','w'))
