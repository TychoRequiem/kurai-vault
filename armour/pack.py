import sys,os,struct,base64,json,collections
import numpy as np
src,out=sys.argv[1],sys.argv[2]
OUT=json.load(open(src.replace('.obj','.outward.json')))
V=[];groups=collections.OrderedDict();cur=None
for l in open(src):
    if l.startswith('v '): V.append(tuple(map(float,l.split()[1:4])))
    elif l[:2] in('o ','g '): cur=l[2:].strip(); groups.setdefault(cur,[])
    elif l.startswith('f '):
        ix=[int(t.split('/')[0])-1 for t in l.split()[1:]]
        for k in range(1,len(ix)-1): groups[cur].append((ix[0],ix[k],ix[k+1]))
V=np.array(V); merged=collections.OrderedDict(); tot0=tot1=0; info=[]
print('verts',len(V),'groups',len(groups),list(groups)[:4])
def norm(t): 
    n=np.cross(V[t[:,1]]-V[t[:,0]],V[t[:,2]]-V[t[:,0]]); return n
for g,f in groups.items():
    f=np.array(f); tot0+=len(f); 
    if len(f)==0: continue
    p=g.split('__'); limb,mat=p[0],p[1]
    lo=f.min(); ids=np.unique(f); half=lo+(ids.max()-lo+1)//2
    n=norm(f); c=V[f].mean(1)
    a=((f-lo)%2==0).all(1); b=((f-lo)%2==1).all(1)
    if g in OUT:
        vote=0
        for q,m in OUT[g]:
            q,m=np.array(q),np.array(m); d=np.linalg.norm(c-q,axis=1); s=(n@m)/(np.linalg.norm(n,axis=1)+1e-12)
            near=np.argsort(d+(s<.6)*9)[:3]
            vote+=sum(1 if a[i] else -1 if b[i] else 0 for i in near)
        assert vote!=0,g
        f=f[~b] if vote>0 else f[~a]; info.append((g,vote>0))
    tot1+=len(f); merged.setdefault((limb,mat),[]).append(f)
print('tris',tot0,'->',tot1,'sheets',len(info),'outer=first',sum(x[1] for x in info))
CREASE=np.cos(np.radians(38)); res={}; blob=bytearray(); index=[]
for (limb,mat),fs in merged.items():
    f=np.vstack(fs); n=norm(f); L=np.linalg.norm(n,axis=1); f=f[L>1e-9]; n=n[L>1e-9]; nu=n/np.linalg.norm(n,axis=1)[:,None]
    byv=collections.defaultdict(list)
    for i,t in enumerate(f):
        for k in range(3): byv[t[k]].append((i,k))
    verts=[];nf=np.zeros_like(f)
    for v,cs in byv.items():
        cl=[]
        for i,k in cs:
            for g in cl:
                if nu[i]@(g[0]/np.linalg.norm(g[0]))>CREASE: g[0]=g[0]+n[i]; nf[i,k]=g[1]; break
            else: cl.append([n[i].copy(),len(verts)]); nf[i,k]=len(verts); verts.append(v)
    P=V[verts]; P=np.c_[P[:,0],P[:,2],-P[:,1]]  # to Roblox
    assert len(P)<65536
    lo,hi=P.min(0),P.max(0); q=np.round((P-lo)/np.maximum(hi-lo,1e-9)*65535).astype('<u2')
    index.append([limb,mat,len(P),len(nf),[round(float(x),5) for x in lo],[round(float(x),5) for x in hi],len(blob)])
    blob+=q.tobytes()+nf.astype('<u2').tobytes()
name=sys.argv[3]
open(os.path.join(out,name+'.json'),'w').write(json.dumps(dict(index=index,data=base64.b64encode(bytes(blob)).decode())))
print('blob',len(blob),'b64',len(blob)*4//3,'verts',sum(i[2] for i in index))
for i in index: print(i[:4])