import json,struct,numpy as np
d=open('exp/land.glb','rb').read(); n=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+n]); B=d[28+n:]
def acc(i):
    a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; t={5126:'f4',5123:'u2',5125:'u4',5121:'u1'}[a['componentType']]
    o=v.get('byteOffset',0)+a.get('byteOffset',0); return np.frombuffer(B,t,a['count']*c,o).reshape(-1,c)
tot=0;R=[]
for m in J['meshes']:
    for p in m['primitives']:
        if 'TEXCOORD_0' not in p['attributes']: continue
        P=acc(p['attributes']['POSITION']).astype(float); U=acc(p['attributes']['TEXCOORD_0']).astype(float); I=acc(p['indices']).reshape(-1,3)
        a,b,c=P[I[:,0]],P[I[:,1]],P[I[:,2]]; e1,e2=b-a,c-a; n=np.cross(e1,e2); A=np.linalg.norm(n,axis=1)+1e-9; x=e1/(np.linalg.norm(e1,axis=1)[:,None]+1e-9); y=np.cross(n/A[:,None],x)
        M=np.stack([np.stack([(e1*x).sum(1),(e2*x).sum(1)],1),np.stack([(e1*y).sum(1),(e2*y).sum(1)],1)],1); W=np.stack([U[I[:,1]]-U[I[:,0]],U[I[:,2]]-U[I[:,0]]],2)
        ok=A>1e-3; S=np.linalg.svd(W[ok]@np.linalg.inv(M[ok]),compute_uv=False); md=np.median(S[:,0]); r=S[:,0]/np.maximum(S[:,1],1e-9); lo=md/np.maximum(S[:,1],1e-9); bad=r>1.7; ar=A[ok]/2
        R.append((round(float(ar[bad].sum())),round(100*float(ar[bad].sum()/ar.sum()),1),m['name'],int(bad.sum()),len(I),round(float(md),4)))
R.sort(reverse=True); [print(*r) for r in R[:25]]


