"""Smoke for 4 Smoke Step: a real lit volume, 16 pictures from burst to wisps, greyscale with alpha. Writes roblox/smoke_step/smoke.png (1024, 4x4) and a look on ground colour."""
import os,sys
import numpy as np
from scipy.ndimage import map_coordinates,gaussian_filter
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(os.path.dirname(HERE),"roblox","smoke_step"); C=256; D=72; r=np.random.default_rng(11); f32=np.float32
def field(s,n=96):
    a=gaussian_filter(r.standard_normal((n,n,n)),s,mode="wrap").astype(f32); return a/a.std()
warp=[field(9) for _ in range(3)]; big,mid,small=field(6.5),field(3.2),field(1.6)
y,x=np.mgrid[1:-1:C*1j,-1:1:C*1j].astype(f32); z=np.linspace(-1,1,D,dtype=f32)
X=np.broadcast_to(x,(D,C,C)); Y=np.broadcast_to(y,(D,C,C)); Z=np.broadcast_to(z[:,None,None],(D,C,C))
def at(F,a,b,c): return map_coordinates(F,[a.ravel()%96,b.ravel()%96,c.ravel()%96],order=1,mode="grid-wrap").reshape(a.shape)
def ss(a,b,v): v=np.clip((v-a)/(b-a),0,1); return v*v*(3-2*v)
sheet=np.zeros((4*C,4*C,4),f32)
for i in range(16):
    t=i/15; R=.38+.27*(1-(1-t)**2.4); k=30/R                                   # the noise grows with the puff, so lumps swell instead of sliding
    a,b,c=X*k+48,Y*k-10*t+48,Z*k+48; q=(1.6+5*t)
    wa,wb,wc=[q*at(w,a*.5,b*.5,c*.5) for w in warp]
    n=.62*(1.15*np.abs(at(big,a*.62+wa,b*.62+wb,c*.62+wc)))+.34*(1.15*np.abs(at(mid,a*.75+wa,b*.75+wb,c*.75+wc)))+.13*(1.15*np.abs(at(small,a+wa,b+wb,c+wc)))   # billows: round lumps, sharp folds
    rad=np.sqrt(X*X+(Y*1.08)**2+Z*Z)/R; s=1-rad+(.5+.12*t)*(n-.72)
    s-=.75*t**1.7                                                                # eats itself away from the folds
    den=np.clip(s/(.2+.55*t),0,1)*ss(.97,.72,np.sqrt(X*X+Y*Y))*(15*(1-t)**.8+1.2)
    d=den*(2/D); up=np.cumsum(den[:,::1,:],axis=1)*(2/C); side=np.cumsum(den,axis=2)*(2/C); front=np.cumsum(d[::-1],axis=0)[::-1]
    light=np.exp(-.55*up)*.62+np.exp(-.6*side)*.20+np.exp(-.9*np.clip(up-.25,0,None))*.0+.0
    lum=.50+.62*light
    T=np.exp(-1.6*(np.cumsum(d[::-1],axis=0)-d[::-1])); al=1-np.exp(-1.6*d[::-1]); w=T*al; A=w.sum(0); L=(w*lum[::-1]).sum(0)/np.maximum(A,1e-4)
    L=np.where(A>.004,L,.8); r0,c0=i//4*C,i%4*C; sheet[r0:r0+C,c0:c0+C,:3]=np.clip(L,0,1)[...,None]; sheet[r0:r0+C,c0:c0+C,3]=np.clip(A,0,1)
    print("DONE",i,round(float(A.max()),2),round(float(A[:4].max()),3),flush=True)
im=Image.fromarray((sheet*255+.5).astype(np.uint8)); im.save(os.path.join(OUT,"smoke.png"))
bg=np.array([.42,.36,.30]); v=sheet[...,:3]*np.array([.93,.91,.88])*sheet[...,3:]+bg*(1-sheet[...,3:]); Image.fromarray((v*255).astype(np.uint8)).save(os.path.join(HERE,"out","smoke_look.jpg"),quality=90)