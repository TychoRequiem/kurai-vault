"""round 2 measurements on the world data of load3.py: A empty/oversized colliders, B walk-through objects, C z-fighting, D gaps under buildings, E poking through walls. usage: qa3.py [letters]"""
import json,sys,numpy as np
from scipy.spatial import cKDTree
S=r'C:\Users\matvo\AppData\Local\Temp\claude\s\295178654616\scratchpad\sand'; DO=sys.argv[1] if len(sys.argv)>1 else 'ABCDE'
J=json.load(open(S+'/inst.json')); V=np.fromfile(S+'/v.bin','<f4').reshape(-1,3);T=np.fromfile(S+'/t.bin','<i4').reshape(-1,3);H=np.fromfile(S+'/h.bin','<i4')
G=json.load(open(S+'/g.json'));ga=np.fromfile(S+'/ga.bin','<f4').reshape(G['a'][4],G['a'][3])
def ground(x,z):
    x0,z0,st,nx,nz=G['a']; i=np.clip(((np.asarray(x)-x0)/st),0,nx-1.01);j=np.clip(((np.asarray(z)-z0)/st),0,nz-1.01); a=i.astype(int);b=j.astype(int);u=i-a;v=j-b
    return (ga[b,a]*(1-u)+ga[b,a+1]*u)*(1-v)+(ga[b+1,a]*(1-u)+ga[b+1,a+1]*u)*v
P=J['parts']; rng=np.random.default_rng(1)
def tri(p):
    vo,vn,to,tn,_=J['idx'][p[5]]; w=(V[vo:vo+vn]*p[8])@np.array(p[7]).reshape(3,3).T+np.array(p[6]); return w[T[to:to+tn]],H[to:to+tn]
def name(p): return f'{p[1]}/{p[2]}/{p[3]}/{p[4]}'
def samp(t,d):
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); a=np.linalg.norm(n,axis=1)/2; k=np.maximum(1,np.ceil(a*d)).astype(int); i=np.repeat(np.arange(len(t)),k); r=rng.random((len(i),2)); m=r.sum(1)>1; r[m]=1-r[m]
    return t[i,0]+(t[i,1]-t[i,0])*r[:,:1]+(t[i,2]-t[i,0])*r[:,1:],i,n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
vis=[p for p in P if not p[10] and p[1] not in('Cliffs','Edge','BeyondExit')]; col=[p for p in P if p[10] and p[9] and p[1] in('Collision','DetailCollision')]
def f(v): return ','.join(f'{x:.1f}' for x in v)
if set(DO)&set('AB'):
    A=[];O=[];
    for k,p in enumerate(vis):
        t,_=tri(p); t=t[(t[:,:,1].min(1)<330)]
        if len(t)==0: continue
        q,_,_=samp(t,2.2); A.append(q.astype('f4')); O.append(np.full(len(q),k,'i4'))
    A=np.concatenate(A);O=np.concatenate(O); K=cKDTree(A); print('samples',len(A))
if 'A' in DO:
    for p in col:
        R=np.array(p[7]).reshape(3,3); s=np.array(p[8]); g=[np.linspace(-.5,.5,max(2,min(9,int(x/1.0)+1))) for x in s]; q=np.stack(np.meshgrid(*g,indexing='ij'),-1).reshape(-1,3)*s*.96@R.T+p[6]
        q=q[q[:,1]>ground(q[:,0],q[:,2])+.4]
        if len(q)==0: continue
        d,i=K.query(q,distance_upper_bound=30); c=(d<1.4).mean()
        if c<.55: near=sorted({name(vis[O[j]]) .rsplit('/',1)[0] for j,x in zip(i,d) if x<3})[:3]; print('A %.2f max %.1f'%(c,d.max()),p[0],p[1],p[2],f(p[6]),'sz',f(p[8]),near)
if 'B' in DO:
    C=[]
    for p in P:
        if p[9] and p[1] not in('Edge','Cliffs'):
            t,_=tri(p); t=t[(t[:,:,1].min(1)<325)]
            if len(t): q,_,_=samp(t,1.6); C.append(q.astype('f4'))
    KC=cKDTree(np.concatenate(C)); bx=[(np.array(p[6]),np.array(p[7]).reshape(3,3),np.array(p[8])/2+.35) for p in P if p[9] and p[5].startswith('Part')and p[1]!='Edge']
    bc=np.array([b[0] for b in bx]); br=np.array([np.linalg.norm(b[2]) for b in bx]); M={}
    for k,p in enumerate(vis): M.setdefault((p[1],p[2],p[3]),[]).append(k)
    order=np.argsort(O,kind='stable'); st=np.searchsorted(O[order],np.arange(len(vis)+1))
    for m,ks in M.items():
        q=np.concatenate([A[order[st[k]:st[k+1]]] for k in ks]) if ks else []
        if len(q)==0: continue
        gy=ground(q[:,0],q[:,2]); q=q[(q[:,1]>gy+1.3)&(q[:,1]<gy+5)]
        if len(q)<6: continue
        d,_=KC.query(q,distance_upper_bound=1.1); free=~np.isfinite(d)
        c=q.mean(0)
        for b in np.where(np.linalg.norm(bc-c,axis=1)<br+30)[0]:
            if not free.any(): break
            l=(q-bx[b][0])@bx[b][1]; free&=~(np.abs(l)<=bx[b][2]).all(1)
        if free.mean()>.35 and free.sum()>8:
            u=q[free]; e=np.ptp(u,axis=0)
            if min(e[0],e[2])>1.0 and e[1]>.7: print('B %.2f'%free.mean(),m,f(u.mean(0)),'ext',f(e))
if 'C' in DO:
    A=[];N=[];O=[]
    for k,p in enumerate(vis):
        t,_=tri(p); q,i,n=samp(t,1.0); a=n[i]; A.append(q.astype('f4'));N.append(a.astype('f4'));O.append(np.full(len(q),k,'i4'))
    A=np.concatenate(A);N=np.concatenate(N);O=np.concatenate(O);K=cKDTree(A);print('C samples',len(A)); Z={}
    for s in range(0,len(A),200000):
        d,i=K.query(A[s:s+200000],k=8,distance_upper_bound=.7)
        for c in range(1,8):
            ok=np.isfinite(d[:,c]); a=np.arange(s,min(s+200000,len(A)))[ok]; b=i[ok,c]; m=(O[a]!=O[b])&(np.einsum('ij,ij->i',N[a],N[b])>.9995)&(np.abs(np.einsum('ij,ij->i',A[b]-A[a],N[a]))<.012)
            for x,y in zip(a[m],b[m]): k=tuple(sorted((int(O[x]),int(O[y])))); Z.setdefault(k,[]).append(A[x])
    L=sorted(Z.items(),key=lambda z:-len(z[1])); T_={}
    for (a,b),v in L:
        if len(v)<5: continue
        ka=(vis[a][3]+'/'+vis[a][4],vis[b][3]+'/'+vis[b][4]); T_.setdefault(ka,[]).append((len(v),f(np.mean(v,axis=0)),vis[a][1],vis[b][1]))
    for k,v in sorted(T_.items(),key=lambda z:-sum(x[0] for x in z[1]))[:45]: print('C',k,'pairs',len(v),v[0])
if 'D' in DO:
    for p in vis:
        if p[1] not in('Buildings','Walls','Landmarks') or p[4] not in('adobe','adobe2','adobe3','trim','clayo','clayr','rim'): continue
        t,h=tri(p); w=t.reshape(-1,3); r=np.repeat(h,3); lo=w[:,1].min()
        if lo>306: continue
        # footprint cells: lowest vertex of the big shells
        c=np.floor(w[:,[0,2]]/2.5).astype(int); key=c[:,0]*100000+c[:,1]; o=np.lexsort((w[:,1],key)); k,ix=np.unique(key[o],return_index=True); b=w[o][ix]; g=b[:,1]-ground(b[:,0],b[:,2])
        m=(g>.06)&(g<1.2)&(b[:,1]<303)
        if m.sum(): j=np.argmax(np.where(m,g,-9)); print('D',name(p),'cells',int(m.sum()),'max %.2f'%g[j],f(b[j]))
if 'E' in DO:
    sys.path.insert(0,S); wall=[p for p in vis if p[1] in('Buildings','Walls','Landmarks') and p[4].startswith('adobe')]; W=[];NN=[];I=[]
    for k,p in enumerate(wall): t,_=tri(p); W.append(t.astype('f4')); I.append(np.full(len(t),k))
    W=np.concatenate(W);I=np.concatenate(I); c=W.mean(1); rad=np.linalg.norm(W-c[:,None],axis=2).max(1); KW=cKDTree(c); big=rad.max(); e1=W[:,1]-W[:,0];e2=W[:,2]-W[:,0]; R={}
    loose=[p for p in vis if p[1] in('Details','Details2','Details3','Details4','Props','Nature','Lines','ShopGoods','Bridges')]
    for p in loose:
        t,h=tri(p);
        for s in np.unique(h):
            u=t[h==s]; e=np.concatenate([u[:,[0,1]],u[:,[1,2]],u[:,[2,0]]]); lo=u.reshape(-1,3).min(0);hi=u.reshape(-1,3).max(0); r=np.linalg.norm(hi-lo)/2
            if r<.25: continue
            j=np.array(KW.query_ball_point((lo+hi)/2,r+8),int)
            if len(j)==0: continue
            j=j[np.linalg.norm(c[j]-(lo+hi)/2,axis=1)<r+rad[j]]
            if len(j)==0: continue
            hit=0; dep=0
            for a,b in e[:: max(1,len(e)//60)]:
                d=b-a; L=np.linalg.norm(d)
                if L<.05: continue
                hh=np.cross(d,e2[j]); den=(e1[j]*hh).sum(1); q=a-W[j,0]; fa=1/np.where(abs(den)<1e-9,1e9,den); uu=fa*(q*hh).sum(1); g=np.cross(q,e1[j]); vv=fa*(g@d); tt=fa*(e2[j]*g).sum(1); m=(uu>=0)&(vv>=0)&(uu+vv<=1)&(tt>.02)&(tt<.98)
                if m.any(): hit+=1; dep=max(dep,float((np.minimum(tt[m],1-tt[m])*L).max())); w=wall[I[j[np.where(m)[0][0]]]]
            if hit>=2 and dep>.18: R.setdefault((p[3],p[4],w[3]),[]).append((round(dep,2),f((lo+hi)/2),p[0]))
    for k,v in sorted(R.items(),key=lambda z:-len(z[1])): v.sort(reverse=True); print('E',k,len(v),v[:3])
