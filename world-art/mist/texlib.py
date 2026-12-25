"""Texture helpers for the Mist set (own copy of the first part of leaf/hd.py, cells() rewritten in strips).
python hd.py [names]  -> hd/<name>_{color,normal,roughness}.png + hd/_sheet.jpg (lit preview)"""
import os, sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree
W=os.path.dirname(os.path.abspath(__file__)); O=W+'/hd/'; os.makedirs(O,exist_ok=True)
N=2048; F=np.float32
Y,X=np.mgrid[0:N,0:N].astype(F)/N           # y grows downwards
k=np.fft.fftfreq(N)*N; KX=np.fft.rfftfreq(N)*N
def noise(seed,lo,hi,p=1.0,ax=1.,ay=1.):
    """periodic noise, frequencies lo..hi cycles per tile, ax/ay>1 = finer along that axis"""
    r=np.random.default_rng(seed); f=np.sqrt((KX[None,:]/ax)**2+(k[:,None]/ay)**2)
    a=np.where(f>0,np.maximum(f,lo)**-(p+1),0)*np.exp(-(f/hi)**4)*(1-np.exp(-(f/lo)**4))
    s=np.fft.irfft2(np.fft.rfft2(r.normal(size=(N,N)))*a,s=(N,N)); return (s/s.std()).astype(F)
def blur(a,s): return gaussian_filter(a,s,mode='wrap')
def warp(a,dx,dy): return map_coordinates(a,[(Y+dy)*N,(X+dx)*N],order=1,mode='grid-wrap').astype(F)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def cells(seed,nx,ny,jit=.8,dx=0,dy=0,brick=0):
    """periodic cells: id, F1, edge distance (tile units); done in strips to keep memory low"""
    r=np.random.default_rng(seed); g=np.array([((i+.5+brick*(j%2)+(r.random()-.5)*jit)/nx%1,(j+.5+(r.random()-.5)*jit)/ny%1) for j in range(ny) for i in range(nx)]); s=nx/ny; sc=np.array([1,1/s]); box=sc; t=cKDTree(g*sc,boxsize=sc)
    I=np.zeros((N,N),np.int32); D=np.zeros((N,N),F); E=np.zeros((N,N),F); st=256; P=g*sc
    DX=np.broadcast_to(np.asarray(dx,F),(N,N)); DY=np.broadcast_to(np.asarray(dy,F),(N,N))
    for a in range(0,N,st):
        q=np.stack([(X[a:a+st]+DX[a:a+st])%1,(Y[a:a+st]+DY[a:a+st])%1],-1).reshape(-1,2).astype(np.float64); q=np.where(q>=1,0,q); Q=q*sc; d,i=t.query(np.minimum(Q,box*(1-1e-9)),k=3,workers=2); e=np.full(len(Q),9.)
        for m in(1,2):
            A=P[i[:,0]]; B=P[i[:,m]]; ab=(B-A+box/2)%box-box/2; aq=(Q-A+box/2)%box-box/2; L=np.linalg.norm(ab,axis=1); e=np.minimum(e,L/2-(aq*ab).sum(1)/L)
        I[a:a+st]=i[:,0].reshape(-1,N); D[a:a+st]=d[:,0].reshape(-1,N); E[a:a+st]=e.reshape(-1,N)
    return I,D,E
def local(seed,nx,ny,jit,dx,dy,brick=0):
    # cells plus the offset from each cell centre, for tilted facets
    r=np.random.default_rng(seed); g=np.array([((i+.5+brick*(j%2)+(r.random()-.5)*jit)/nx%1,(j+.5+(r.random()-.5)*jit)/ny%1) for j in range(ny) for i in range(nx)],F)
    i,_,e=cells(seed,nx,ny,jit,dx,dy,brick); return i,e,((X+dx)-g[i,0]+.5)%1-.5,((Y+dy)-g[i,1]+.5)%1-.5
def rnd(ids,seed,lo=0,hi=1): return np.random.default_rng(seed).uniform(lo,hi,ids.max()+1).astype(F)[ids]
def ao(h,studs):
    """crevice darkening from the height field (h in studs)"""
    o=np.zeros_like(h)
    for r,w in((.04,.8),(.12,1),(.35,1)): s=r/studs*N; o+=w*np.clip((blur(h,s)-h)/r,0,1.2)
    return np.exp(-1.25*o)
def mix(a,b,t): return a+(np.asarray(b,F)-a)*t[...,None]
def flat(c): return np.ones((N,N,3),F)*np.asarray(c,F)
def out(name,col,h,rough,studs,strength=1.,size=1024):
    px=studs/N; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px)*strength; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px)*strength
    n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    f=N//size; dn=lambda a:a.reshape(size,f,size,f,-1).mean((1,3))
    c=dn(np.clip(col,0,1)**2.2)**(1/2.2); n=dn(n); n/=np.linalg.norm(n,axis=-1,keepdims=True); r=dn(np.clip(rough,.05,1))[...,0]
    sv=lambda a,s:Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save(f'{O}{name}_{s}.png',optimize=True)
    c=c*dict(tile=1.18,timber=1.12).get(name,1); sv(c,'color'); sv(n*.5+.5,'normal'); sv(r,'roughness'); print(name,'mean',c.mean((0,1)).round(3),'nz',n[...,2].mean().round(3),flush=True)

